"""NESTRA AI — FastAPI local backend orchestrating the standalone C++20 solver."""
from __future__ import annotations

import asyncio
import csv
import json
import os
import subprocess
import tempfile
import uuid
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

ROOT = Path(__file__).resolve().parent.parent
OFFICIAL_DIR = ROOT / "datasets" / "official" / "train"
SYNTH_DIR = ROOT / "datasets" / "synthetic"
SPLITS_FILE = ROOT / "benchmarks" / "splits.json"
RESULTS_DIR = ROOT / "results"

def resolve_packaged_executable(name: str) -> Path | None:
    for directory in (ROOT.parent / "bin", ROOT.parents[2] / "ultimate" / "bin"):
        candidate = directory / name
        if candidate.is_file():
            return candidate
    return None


def resolve_solver_executable() -> Path:
    env_path = os.environ.get("NESTRA_SOLVER_PATH")
    if env_path:
        p = Path(env_path)
        if p.exists():
            return p
    packaged = resolve_packaged_executable("dgqt_orig.exe")
    if packaged:
        return packaged
    candidates = [
        ROOT / "build" / "nestra_solver.exe",
        ROOT / "build" / "nestra_solver",
        ROOT / "build" / "Release" / "nestra_solver.exe",
        ROOT / "build" / "Release" / "nestra_solver",
    ]
    for c in candidates:
        if c.exists():
            return c
    return candidates[0]


SOLVER_EXE = resolve_solver_executable()

app = FastAPI(title="NESTRA AI API", version="1.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Active solver jobs keyed by job_id for safe cooperative cancellation preserving best incumbent
active_jobs: dict[str, dict[str, Any]] = {}
cancelled_jobs: set[str] = set()


class SolveRequest(BaseModel):
    input_data: dict[str, Any]
    mode: str = "fast"
    time_limit_sec: float | None = None
    clearance: float = 1.0001
    seed: int = 42


class ValidateRequest(BaseModel):
    input_data: dict[str, Any]
    output_data: dict[str, Any]


def _list_samples() -> dict[str, list[str]]:
    synthetic = sorted(p.name for p in SYNTH_DIR.glob("*.json")) if SYNTH_DIR.exists() else []
    dev: list[str] = []
    if SPLITS_FILE.exists():
        splits = json.loads(SPLITS_FILE.read_text(encoding="utf-8"))
        dev = splits.get("dev", [])
    elif OFFICIAL_DIR.exists():
        dev = sorted(p.name for p in OFFICIAL_DIR.glob("*.json"))[:20]
    holdout: list[str] = []
    if SPLITS_FILE.exists():
        splits = json.loads(SPLITS_FILE.read_text(encoding="utf-8"))
        holdout = splits.get("holdout", [])
    return {"synthetic": synthetic, "dev": dev, "holdout": holdout}


@app.get("/api/health")
def health() -> dict[str, Any]:
    solver_exe = resolve_solver_executable()
    samples = _list_samples()
    bench_count = len(list(RESULTS_DIR.glob("*_summary.json"))) if RESULTS_DIR.exists() else 0
    return {
        "status": "ok",
        "solver_ready": solver_exe.exists(),
        "solver_path": str(solver_exe),
        "samples_count": {k: len(v) for k, v in samples.items()},
        "benchmarks_count": bench_count,
    }


@app.get("/api/samples")
def list_samples() -> dict[str, list[str]]:
    return _list_samples()


@app.get("/api/samples/{group}/{name}")
def get_sample(group: str, name: str) -> dict[str, Any]:
    if ".." in name or "/" in name or "\\" in name:
        raise HTTPException(status_code=400, detail="Invalid filename")
    if group == "synthetic":
        path = SYNTH_DIR / name
    elif group in ("dev", "holdout", "official"):
        path = OFFICIAL_DIR / name
    else:
        raise HTTPException(status_code=404, detail="Unknown sample group")
    if not path.exists():
        raise HTTPException(status_code=404, detail="Sample not found")
    return json.loads(path.read_text(encoding="utf-8"))


@app.post("/api/validate")
def validate_endpoint(req: ValidateRequest) -> dict[str, Any]:
    solver_exe = resolve_solver_executable()
    if not solver_exe.exists():
        raise HTTPException(status_code=500, detail=f"Solver binary not found at {solver_exe}")
    with tempfile.TemporaryDirectory() as td:
        in_path = Path(td) / "in.json"
        out_path = Path(td) / "out.json"
        in_path.write_text(json.dumps(req.input_data), encoding="utf-8")
        out_path.write_text(json.dumps(req.output_data), encoding="utf-8")
        proc = subprocess.run(
            [str(solver_exe), "--validate", str(in_path), str(out_path)],
            capture_output=True,
            text=True,
            timeout=60,
        )
        if proc.stdout.strip():
            return json.loads(proc.stdout)
        raise HTTPException(status_code=500, detail=f"Validator failed: {proc.stderr[:400]}")


@app.post("/api/solve/{job_id}/stop")
def stop_job(job_id: str) -> dict[str, Any]:
    cancelled_jobs.add(job_id)
    job = active_jobs.get(job_id)
    if not job:
        return {"status": "not_running", "job_id": job_id}
    stop_path: Path = job["stop_path"]
    proc: subprocess.Popen[str] = job["proc"]
    if job["portfolio"] and proc.poll() is None:
        proc.terminate()  # Windows closes the supervisor's worker jobs on exit.
        return {"status": "stopping", "job_id": job_id}
    try:
        # Cooperative graceful stop: solver checks stop_file every 15ms and exits cleanly
        # while preserving its best atomically checkpointed incumbent.
        stop_path.write_text("stop\n", encoding="utf-8")
    except Exception:
        pass
    if proc.poll() is None:
        return {"status": "stopping_gracefully", "job_id": job_id}
    return {"status": "already_finished", "job_id": job_id}


@app.post("/api/solve/stream")
async def solve_stream(req: SolveRequest):
    solver_exe = resolve_solver_executable()
    if not solver_exe.exists():
        raise HTTPException(status_code=500, detail=f"Solver binary not found at {solver_exe}")

    job_id = str(uuid.uuid4())[:8]
    portfolio = (resolve_packaged_executable("nestra_ultimate.exe")
                 if req.mode == "competition" and req.clearance == 1.0001 and req.seed == 42 else None)

    async def event_gen():
        with tempfile.TemporaryDirectory() as td:
            in_path = Path(td) / "in.json"
            out_path = Path(td) / "out.json"
            stop_path = Path(td) / "stop.sentinel"
            in_path.write_text(json.dumps(req.input_data), encoding="utf-8")

            cmd = [
                str(solver_exe),
                str(in_path),
                str(out_path),
                "--mode",
                req.mode if req.mode in ("fast", "balanced", "competition", "custom") else "fast",
                "--clearance",
                str(req.clearance),
                "--seed",
                str(req.seed),
                "--checkpoint",
                str(out_path),
                "--stop-file",
                str(stop_path),
                "--telemetry",
            ]
            if req.time_limit_sec is not None:
                cmd += ["--time", str(max(0.2, min(118.0, req.time_limit_sec)))]
            if portfolio:
                budget = 100 if req.time_limit_sec is None else max(1, min(118, req.time_limit_sec))
                cmd = [str(portfolio), str(in_path), str(out_path), "--time", str(budget)]

            proc = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
            )
            active_jobs[job_id] = {"proc": proc, "stop_path": stop_path, "out_path": out_path,
                                   "portfolio": portfolio is not None}
            yield f"data: {json.dumps({'event': 'job', 'job_id': job_id})}\n\n"

            loop = asyncio.get_running_loop()

            def read_stderr_line():
                assert proc.stderr is not None
                return proc.stderr.readline()

            try:
                while True:
                    line = await loop.run_in_executor(None, read_stderr_line)
                    if not line:
                        if proc.poll() is not None:
                            break
                        await asyncio.sleep(0.02)
                        continue
                    s = line.strip()
                    if s.startswith("{") and s.endswith("}"):
                        yield f"data: {s}\n\n"
                    elif s.startswith("[RESULT]") or s.startswith("[WARN]") or s.startswith("[ERROR]"):
                        yield f"data: {json.dumps({'event': 'log', 'message': s})}\n\n"
                    elif portfolio and s:
                        yield f"data: {json.dumps({'event': 'log', 'message': s})}\n\n"
            finally:
                try:
                    proc.wait(timeout=3)
                except Exception:
                    proc.kill()
                active_jobs.pop(job_id, None)

            was_stopped = job_id in cancelled_jobs
            cancelled_jobs.discard(job_id)

            output_data: dict[str, Any] = {"placements": []}
            validation: dict[str, Any] | None = None
            if out_path.exists():
                try:
                    output_data = json.loads(out_path.read_text(encoding="utf-8"))
                    vproc = subprocess.run(
                        [str(solver_exe), "--validate", str(in_path), str(out_path)],
                        capture_output=True,
                        text=True,
                        timeout=60,
                    )
                    if vproc.stdout.strip():
                        validation = json.loads(vproc.stdout)
                except Exception as exc:
                    yield f"data: {json.dumps({'event': 'error', 'message': str(exc)})}\n\n"

            yield f"data: {json.dumps({'event': 'final', 'job_id': job_id, 'stopped': was_stopped, 'output': output_data, 'validation': validation})}\n\n"

    return StreamingResponse(
        event_gen(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


@app.get("/api/benchmarks")
def get_benchmarks() -> dict[str, Any]:
    summaries: list[dict[str, Any]] = []
    details: dict[str, list[dict[str, Any]]] = {}
    if RESULTS_DIR.exists():
        for sp in sorted(RESULTS_DIR.glob("*_summary.json")):
            try:
                data = json.loads(sp.read_text(encoding="utf-8"))
                summaries.append(data)
                key = f"{data.get('tag')}_{data.get('split')}"
                csv_path = RESULTS_DIR / f"{key}.csv"
                if csv_path.exists():
                    with csv_path.open("r", encoding="utf-8") as f:
                        details[key] = list(csv.DictReader(f))
            except Exception:
                continue
    return {"summaries": summaries, "details": details}


if (ROOT / "frontend" / "dist").is_dir():
    app.mount("/", StaticFiles(directory=ROOT / "frontend" / "dist", html=True), name="frontend")
