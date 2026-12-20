param(
    [Parameter(Mandatory = $true)][string]$InputFile,
    [Parameter(Mandatory = $true)][string]$OutputFile,
    [double]$Time = 100
)
$ErrorActionPreference = 'Stop'
& (Join-Path $PSScriptRoot 'bin/nestra_ultimate.exe') $InputFile $OutputFile --time (
    $Time.ToString([Globalization.CultureInfo]::InvariantCulture)
)
exit $LASTEXITCODE
