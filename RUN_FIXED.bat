@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"
set "ENV_DIR=venv_padvish"
set "PY=%ENV_DIR%\Scripts\python.exe"

echo ==========================================
echo   Padvish IT - Setup and start (Port 7000)
echo ==========================================

if exist "%PY%" (
  "%PY%" -c "import sys; print(sys.version)" >nul 2>&1
  if errorlevel 1 (
    echo Existing Python environment is broken. Rebuilding only %ENV_DIR%...
    rmdir /s /q "%ENV_DIR%"
  )
)

if not exist "%PY%" (
  echo Creating a fresh Python 3.12 environment...
  py -3.12 -m venv "%ENV_DIR%"
  if errorlevel 1 goto :failed
)

echo Installing/checking required packages...
"%PY%" -m pip install -r requirements.txt
if errorlevel 1 goto :failed

echo Applying database migrations...
"%PY%" manage.py migrate
if errorlevel 1 goto :failed

echo Starting Padvish IT on port 7000...
echo Open your browser at http://127.0.0.1:7000/
"%PY%" manage.py runserver 0.0.0.0:7000
goto :end

:failed
echo.
echo Setup or start failed. Please take a screenshot of this window.
pause
exit /b 1

:end
pause
