param([string]$Compiler = 'g++')
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$workspace = Split-Path $root -Parent
$dgqt = Join-Path $root 'engines/dgqt'
$hkt = Join-Path $root 'engines/hkt'
$it = Join-Path $root 'engines/it'
$itUpstream = $it
if (!(Test-Path "$dgqt/src/main.cpp")) {
    $dgqt = Join-Path $workspace 'references/DGQT/hackathon-dgqt/solver'
    $hkt = Join-Path $workspace 'references/HKT_Hoang/HKT_Hoang/solver'
    $itUpstream = Join-Path $workspace 'references/IT_Hackathon_2026/hackathon/solver'
}
$src = Join-Path $root 'src'
$bin = Join-Path $root 'bin'
New-Item -ItemType Directory -Force $bin | Out-Null

function Build([string]$Name, [string[]]$Flags) {
    & $Compiler @Flags -o (Join-Path $bin $Name)
    if ($LASTEXITCODE -ne 0) { throw "Build failed for $Name ($LASTEXITCODE)" }
}
Build 'nestra_ultimate.exe' @('-std=c++17', '-O2', '-static', '-municode', "$src/supervisor.cpp")
Build 'nestra_validate.exe' @('-std=c++17', '-O2', '-static', "$src/validate_main.cpp")
Build 'hkt_orig.exe' @('-std=c++17', '-O2', '-static', '-D_USE_MATH_DEFINES', "$hkt/main.cpp")
$clipper = @('engine', 'offset', 'rectclip') | ForEach-Object { "$itUpstream/clipper/clipper.$_.cpp" }
Build 'it_safe.exe' (@('-std=c++17', '-O3', '-static', '-pthread', '-D_USE_MATH_DEFINES',
    "-I$src", "-I$itUpstream", "-I$itUpstream/clipper", "$it/main.cpp") + $clipper)
$dgqtSources = @('main', 'geometry', 'spatial', 'io', 'validator', 'packing', 'solver') |
    ForEach-Object { "$dgqt/src/$_.cpp" }
Build 'dgqt_orig.exe' (@('-std=c++20', '-O3', '-DNDEBUG', '-static', '-pthread',
    "-I$dgqt/include", "-I$dgqt/third_party") + $dgqtSources)
