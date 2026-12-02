@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"
set "URL=http://127.0.0.1:7000/"

REM اگر سامانه از قبل اجراست، فقط مرورگر را باز کن
netstat -ano | findstr /R /C:":7000 .*LISTENING" >nul 2>&1
if not errorlevel 1 (
  start "" "%URL%"
  exit /b 0
)

REM اجرای سرور در پنجره جداگانه و باز کردن مرورگر
if exist "RUN_FIXED.bat" (
  start "Padvish IT Server" /min cmd /c "call RUN_FIXED.bat"
) else if exist "START.bat" (
  start "Padvish IT Server" /min cmd /c "call START.bat"
) else (
  echo فایل RUN_FIXED.bat يا START.bat در اين پوشه پيدا نشد.
  pause
  exit /b 1
)
timeout /t 5 /nobreak >nul
start "" "%URL%"
exit /b 0
