@echo off
title Oakwater Yard flood forecast
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  echo Python is not on this computer. See HOW TO RUN.docx, step 0.
  pause
  exit /b 1
)
py -3 "model\run_forecast.py" --open
pause
