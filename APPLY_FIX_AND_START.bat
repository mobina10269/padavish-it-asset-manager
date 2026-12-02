@echo off
setlocal
chcp 65001 >nul
set "PROJECT=C:\padvish_it_portal"
set "SOURCE=%~dp0portal\migrations\0004_merge_0003_normalize_operating_system_0003_system_management.py"
set "TARGET=%PROJECT%\portal\migrations\0004_merge_0003_normalize_operating_system_0003_system_management.py"
echo ================================================
echo   Padvish IT - Apply migration conflict fix
echo ================================================
if not exist "%PROJECT%\START.bat" (
  echo ERROR: Project folder not found: %PROJECT%
  echo Extract this patch and make sure your existing project is in C:\padvish_it_portal.
  pause
  exit /b 1
)
if not exist "%PROJECT%\portal\migrations" (
  echo ERROR: Migrations folder not found: %PROJECT%\portal\migrations
  pause
  exit /b 1
)
if not exist "%SOURCE%" (
  echo ERROR: Patch migration file is missing from this extracted patch.
  pause
  exit /b 1
)
copy /Y "%SOURCE%" "%TARGET%" >nul
if errorlevel 1 (
  echo ERROR: Could not copy migration file.
  pause
  exit /b 1
)
echo.
echo Migration merge file copied to the correct folder.
echo Starting Padvish IT...
echo.
call "%PROJECT%\START.bat"
