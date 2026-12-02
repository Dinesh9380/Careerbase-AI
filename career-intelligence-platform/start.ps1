$ErrorActionPreference = "Stop"

Write-Host "==============================================================================" -ForegroundColor Cyan
Write-Host "       AI-Based Skill Assessment and Career Guidance System (SDG 4)          " -ForegroundColor Cyan
Write-Host "==============================================================================" -ForegroundColor Cyan
Write-Host ""

$ProjectRoot = $PSScriptRoot
$BackendDir = Join-Path $ProjectRoot "backend"
$FrontendDist = Join-Path $ProjectRoot "frontend\dist\index.html"

$ReqImports = "import fastapi, uvicorn, sqlalchemy, passlib, jwt, numpy, joblib, pypdf, PIL, reportlab"
$Candidates = @(
    "$env:LOCALAPPDATA\Programs\Python\Python313-arm64\python.exe",
    "python",
    (Join-Path $ProjectRoot "venv\Scripts\python.exe"),
    (Join-Path $BackendDir "venv\Scripts\python.exe")
)

$PythonExe = $null
foreach ($c in $Candidates) {
    try {
        & $c --version *> $null
        if ($LASTEXITCODE -eq 0) {
            & $c -c $ReqImports *> $null
            if ($LASTEXITCODE -eq 0) {
                $PythonExe = $c
                break
            }
        }
    } catch {}
}

if (-not $PythonExe) {
    Write-Host "[ERROR] No compatible Python interpreter with required packages was found." -ForegroundColor Red
    exit 1
}

Write-Host "[OK] Using Python: $PythonExe" -ForegroundColor Green

if (-not (Test-Path $FrontendDist)) {
    Write-Host "[*] Building frontend..." -ForegroundColor Yellow
    Push-Location (Join-Path $ProjectRoot "frontend")
    npm run build
    Pop-Location
}

# Stop existing listener on port 8000
$existingPids = netstat -ano | Select-String ":8000 " | Select-String "LISTENING" | ForEach-Object { ($_ -split "\s+")[-1] } | Select-Object -Unique
foreach ($p in $existingPids) {
    if ($p -and $p -ne "0") {
        Write-Host "[*] Stopping existing server on port 8000 (PID: $p)..." -ForegroundColor Yellow
        taskkill /PID $p /F *> $null
    }
}

Write-Host ""
Write-Host "Platform UI:      http://localhost:8000" -ForegroundColor Yellow
Write-Host "Swagger API Docs: http://localhost:8000/docs" -ForegroundColor Yellow
Write-Host "Health Check:     http://localhost:8000/health" -ForegroundColor Yellow
Write-Host ""
Write-Host "Demo Accounts (password: Demo@123456):" -ForegroundColor Magenta
Write-Host "  - Student:   student@demo.com" -ForegroundColor White
Write-Host "  - Counselor: counselor@demo.com" -ForegroundColor White
Write-Host "  - Admin:     admin@demo.com" -ForegroundColor White
Write-Host ""

Set-Location $BackendDir
& $PythonExe -m uvicorn app.main:app --host 0.0.0.0 --port 8000
