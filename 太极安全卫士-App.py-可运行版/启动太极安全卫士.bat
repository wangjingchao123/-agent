@echo off
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
  py App.py
) else (
  python App.py
)
pause
