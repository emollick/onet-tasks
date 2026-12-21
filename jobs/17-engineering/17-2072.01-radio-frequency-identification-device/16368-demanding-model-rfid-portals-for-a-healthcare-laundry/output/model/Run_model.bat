@echo off
rem Double-click to run every case. First run on a new computer fetches two free add-ons and needs the internet.
cd /d "%~dp0"
where py >nul 2>nul && (set PY=py) || (set PY=python)
%PY% -c "import numpy, openpyxl" >nul 2>nul || %PY% -m pip install numpy openpyxl
%PY% rfid_model.py %*
pause
