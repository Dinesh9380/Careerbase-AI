@echo off
setlocal enabledelayedexpansion

echo.
echo ==============================================================================
echo         AI-Based Skill Assessment and Career Guidance System  v1.0
echo                     Aligned with UN SDG 4: Quality Education
echo ==============================================================================
echo.

:: Determine project root from the location of this script
set "PROJECT_ROOT=%~dp0"
set "BACKEND_DIR=%PROJECT_ROOT%backend"
set "FRONTEND_DIR=%PROJECT_ROOT%frontend"
set "DIST_DIR=%FRONTEND_DIR%\dist"

:: ── 1. Locate a compatible Python interpreter (with working FastAPI/NumPy) ────
set "PYTHON_EXE="
set "REQ_IMPORTS=import fastapi, uvicorn, sqlalchemy, passlib, jwt, numpy, joblib, pypdf, PIL, reportlab"

for %%P in (
    "%LOCALAPPDATA%\Programs\Python\Python313-arm64\python.exe"
    "python"
    "%PROJECT_ROOT%venv\Scripts\python.exe"
    "%BACKEND_DIR%\venv\Scripts\python.exe"
) do (
    if not defined PYTHON_EXE (
        %%~P --version >nul 2>&1
        if not errorlevel 1 (
            %%~P -c "%REQ_IMPORTS%" >nul 2>&1
            if not errorlevel 1 (
                set "PYTHON_EXE=%%~P"
            )
        )
    )
)

:: Fallback to PATH python if none pre-verified
if not defined PYTHON_EXE (
    python --version >nul 2>&1
    if errorlevel 1 (
        echo [ERROR] No compatible Python 3.10+ interpreter found.
        echo         Install Python 3.13 ARM64 from https://www.python.org/downloads/
        goto :error
    )
    set "PYTHON_EXE=python"
)

for /f "tokens=*" %%i in ('"%PYTHON_EXE%" --version 2^>^&1') do set "PY_VERSION=%%i"
echo [OK] Using %PY_VERSION% (%PYTHON_EXE%)

:: ── 2. Verify Python dependencies and backend app import ──────────────────────
echo.
echo [*] Verifying Python dependencies...
"%PYTHON_EXE%" -c "%REQ_IMPORTS%" >nul 2>&1
if errorlevel 1 (
    echo [*] Missing or blocked Python packages detected. Installing requirements...
    "%PYTHON_EXE%" -m pip install -r "%BACKEND_DIR%\requirements.txt" -q
    "%PYTHON_EXE%" -c "%REQ_IMPORTS%" >nul 2>&1
    if errorlevel 1 (
        echo [ERROR] Required Python packages could not be loaded.
        echo         If Windows Application Control blocked a compiled .pyd DLL, use Python 3.13 ARM64.
        goto :error
    )
)
echo [OK] Core Python dependencies verified.

:: ── 3. Check frontend production build ────────────────────────────────────────
echo.
if not exist "%DIST_DIR%\index.html" (
    echo [*] Frontend build not found. Building React frontend...
    node --version >nul 2>&1
    if errorlevel 1 (
        echo [ERROR] Node.js is required to build the frontend when dist\index.html is missing.
        goto :error
    )
    pushd "%FRONTEND_DIR%"
    if not exist "node_modules" (
        echo [*] Installing frontend npm dependencies...
        call npm install --prefer-offline --loglevel warn
        if errorlevel 1 (
            echo [ERROR] npm install failed.
            popd
            goto :error
        )
    )
    call npm run build
    if errorlevel 1 (
        echo [ERROR] Frontend build failed. Check errors above.
        popd
        goto :error
    )
    popd
    echo [OK] Frontend built successfully.
) else (
    echo [OK] Frontend build found at frontend\dist\index.html
)

:: ── 4. Stop any existing server listening on port 8000 ────────────────────────
echo.
echo [*] Checking port 8000...
for /f "tokens=5" %%a in ('netstat -ano 2^>nul ^| findstr /c:":8000 " ^| findstr /c:"LISTENING"') do (
    if not "%%a"=="" if not "%%a"=="0" (
        echo [*] Stopping existing listener on port 8000 ^(PID: %%a^)...
        taskkill /PID %%a /F >nul 2>&1
    )
)
timeout /t 1 /nobreak >nul

:: ── 5. Start the FastAPI backend (serves both API + frontend) ─────────────────
echo.
echo ==============================================================================
echo  Starting Application on http://localhost:8000
echo ==============================================================================
echo.
echo   Platform UI:      http://localhost:8000
echo   Swagger API Docs: http://localhost:8000/docs
echo   ReDoc API Docs:   http://localhost:8000/redoc
echo   Health Check:     http://localhost:8000/health
echo.
echo   Demo Accounts (password: Demo@123456):
echo     Student:    student@demo.com
echo     Counselor:  counselor@demo.com
echo     Admin:      admin@demo.com
echo.
echo   Press CTRL+C to stop the server.
echo ==============================================================================
echo.

pushd "%BACKEND_DIR%"
"%PYTHON_EXE%" -m uvicorn app.main:app --host 0.0.0.0 --port 8000
set "EXIT_CODE=%ERRORLEVEL%"
popd
if not "%EXIT_CODE%"=="0" goto :error

goto :eof

:error
echo.
echo ==============================================================================
echo  [FAILED] Could not start the application. See error messages above.
echo ==============================================================================
pause
exit /b 1
