#!/bin/sh
# Mac or Linux. First time only: python3 -m pip install numpy openpyxl
cd "$(dirname "$0")"
python3 model/run_forecast.py --open
printf "Press Enter to close. "; read x
