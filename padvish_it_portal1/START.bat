@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist "venv\Scripts\python.exe" (
  echo Creating Python virtual environment...
  py -3 -m venv venv
)
if not exist "venv\Scripts\python.exe" (
  echo Python virtual environment could not be created.
  pause
  exit /b 1
)
"venv\Scripts\python.exe" -m pip install -r requirements.txt
"venv\Scripts\python.exe" manage.py migrate
"venv\Scripts\python.exe" manage.py shell -c "from portal.models import Asset; import sys; sys.exit(0 if Asset.objects.exists() else 1)"
if errorlevel 1 "venv\Scripts\python.exe" manage.py import_excel data\پادویش.xlsx
"venv\Scripts\python.exe" manage.py runserver 127.0.0.1:7000
pause
