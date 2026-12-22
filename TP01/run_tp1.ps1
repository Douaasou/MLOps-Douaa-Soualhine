$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$pythonTP = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"

& $pythonTP donnees.py
if ($LASTEXITCODE -ne 0) { throw "Echec de generation des donnees" }

foreach ($p in '100 4','200 8','300 12','500 16','600 24') {
    $a = $p.Split()
    & $pythonTP src/train.py $a[0] $a[1]
    if ($LASTEXITCODE -ne 0) { throw "Echec de l'entrainement $p" }
}

Write-Host "TP1 termine - consultez http://127.0.0.1:5000"
