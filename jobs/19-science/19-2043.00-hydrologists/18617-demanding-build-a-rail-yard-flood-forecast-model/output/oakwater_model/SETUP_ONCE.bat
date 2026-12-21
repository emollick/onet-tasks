@echo off
title Oakwater forecast - one-time set-up
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  echo Python is not on this computer. Ask IT to install Python 3 from python.org, then run this again.
  pause
  exit /b 1
)
py -3 -m pip install numpy openpyxl
if errorlevel 1 (
  echo Set-up did not finish. Ask IT to allow: py -3 -m pip install numpy openpyxl
) else (
  echo Set-up is done. You can now use RUN_FORECAST.
)
pause
