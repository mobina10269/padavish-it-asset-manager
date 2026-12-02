@echo off
setlocal
cd /d C:\padvish_it_portal
if not exist manage.py (
  echo ERROR: manage.py not found in C:\padvish_it_portal
  pause
  exit /b 1
)
if not exist venv_run7000\Scripts\python.exe (
  echo Creating a fresh Python environment...
  py -3.12 -m venv venv_run7000
  if errorlevel 1 (
    echo ERROR: Python 3.12 launcher (py -3.12) was not found.
    pause
    exit /b 1
  )
)
echo Installing/checking required packages...
venv_run7000\Scripts\python.exe -m pip install --upgrade pip
venv_run7000\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 (
  echo ERROR: Dependency installation failed.
  pause
  exit /b 1
)
echo Applying database migrations...
venv_run7000\Scripts\python.exe manage.py migrate
if errorlevel 1 (
  echo ERROR: Migration failed. Database has not been intentionally deleted.
  pause
  exit /b 1
)
echo Starting Padvish IT Portal on port 7000...
venv_run7000\Scripts\python.exe manage.py runserver 7000
pause
