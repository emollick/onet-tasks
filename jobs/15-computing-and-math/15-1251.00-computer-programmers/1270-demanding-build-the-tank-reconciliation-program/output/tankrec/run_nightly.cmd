@echo off
rem Set these two folders, then run this file from Task Scheduler.
set INCOMING=D:\tankrec\incoming
set REPORTS=D:\tankrec\reports

cd /d "%~dp0"
python tankrec.py nightly "%INCOMING%" --out "%REPORTS%"
exit /b %ERRORLEVEL%
