@echo off
title Fleet utilization update
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
  py -3.12 build_fleet_tool.py
) else (
  python build_fleet_tool.py
)
echo.
pause
