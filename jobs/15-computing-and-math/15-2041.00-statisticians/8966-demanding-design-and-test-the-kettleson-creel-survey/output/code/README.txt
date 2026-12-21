Kettleson Lake 2026 creel survey: code
Python 3.10 or later, numpy, pandas. (openpyxl for check_workbook.py.)

  python kl_run.py schedule <folder with the 2025 files> results    a few seconds
  python kl_run.py restate  <folder with the 2025 files> results    a few seconds
  python kl_run.py test     <folder with the 2025 files> results    about 15 minutes
  python check_workbook.py  ../Kettleson_2026_creel_workbook.xlsx   crew and safety rules

kl_schedule.py   calendar, crew rules, allocation, exact draw and probabilities
kl_simulate.py   simulated seasons with known totals, and the field work on them
kl_estimate.py   2026 estimators and standard errors; the published 2025 method
kl_test.py       runs each method on each season and scores it; 2025 re-estimated
kl_run.py        seeds, stress cases, command line
results/         output of the three commands, as used in the plan and workbook

Seeds: schedule 20260509 (first draw kept), test 2026. Both are in kl_run.py.
The published 2025 method in kl_estimate.report_2025 returns the published 2025 figures
(30,831 boat-hours; 5,994 walleye; 9.9%) when given the 2025 files.
