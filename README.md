# NESTRA Ultimate

Static Windows x64 solver for IT Hackathon 2026. The executable runs offline and writes the official JSON schema. Place all five executables in the same `bin` directory. The original HKT binary was built with native CPU tuning on an Intel i5-11400H. For an older x64 CPU, rebuild the package from source.

```powershell
.\bin\nestra_ultimate.exe .\examples\syn_06_exact_fit_tight.json .\output.json --time 100
.\bin\nestra_validate.exe .\examples\syn_06_exact_fit_tight.json .\output.json
```

The default budget is 100 seconds. Production uses HKT on ordinary inputs and DGQT on large inventories, all-circle inputs and near-exact bounding dimensions. DGQT and guarded IT can recover an ordinary input when HKT produces no validated sets. Use `--engine portfolio` to run all eligible engines and keep the best result. The supervisor runs one worker at a time. It publishes a valid empty layout first and atomically replaces it with better independently validated layouts. Diagnostics go to stderr. See `BENCHMARK.md` and the raw benchmark JSON for measured outcomes.

Build from source with a C++20-capable MinGW-w64 distribution, such as WinLibs. Use `-Compiler` to specify a path to `g++.exe` when it is outside PATH.

```powershell
powershell -ExecutionPolicy Bypass -File .\build.ps1
```

The demo serves its bundled frontend with FastAPI and Uvicorn. Start it from the package root with Python 3.10+ and those dependencies available.

```powershell
python -m uvicorn backend.main:app --app-dir demo --host 127.0.0.1 --port 8000
```

Open [the local demo](http://127.0.0.1:8000/). Import any official input JSON or select a sample. Competition mode with the default clearance and seed uses the packaged solver. Fast, balanced and custom modes use DGQT's original controls. The interface displays the layout and exports placements as JSON.
