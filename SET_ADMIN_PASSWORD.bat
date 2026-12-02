@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist "venv\Scripts\python.exe" (
  echo ابتدا يک بار START.bat را اجرا کنيد تا محيط Python ساخته شود.
  pause
  exit /b 1
)
"venv\Scripts\python.exe" manage.py changepassword admin
pause
