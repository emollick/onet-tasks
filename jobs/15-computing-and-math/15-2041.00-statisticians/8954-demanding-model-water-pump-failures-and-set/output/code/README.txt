COOLANT PUMP STUDY: HOW TO RERUN

1. Keep this layout:   <folder>/inputs/        the data pulls and Bryan's cost sheet
                       <folder>/output/code/   these scripts
2. Open config.py. Change the file names, EXTRACT (posted-through date), PROGRAM_START and
   PROGRAM_END, and the trade mileage, slots a month or rule if they have changed.
3. From output/code run:   python run_all.py
   It takes about 8 minutes and rewrites the modeling file, the workbook and the charts.
   Intermediate files go to <folder>/build and can be deleted.

Needs Python 3.11 or later with pandas, numpy, scipy, openpyxl and matplotlib (requirements.txt).
LibreOffice is optional; it stores calculated values in the workbook.

01_build_modeling_file.py   Ties records to VINs, repairs odometers, finds pump changes, matches tows to
                            shop repairs, sets the last complete month, writes pump_modeling_file.csv
02_fit_model.py             Pump-life curves, checks on other factors, three-year back-test
03_policy_and_forecast.py   Mileage comparison, reman vs new, the unit list, the forecast simulation
04_charts.py                Council charts
05_workbook.py              Excel workbook
pumplib.py                  Shared functions
config.py                   Settings

WHEN YOU RERUN
- The script stops with an error if a record matches no truck, a pump work order does not net to one
  pump, a tow has no repair within 7 days (check late March tows), or an odometer drops with no ECM job.
- New pump part numbers must be added to NEW_PARTS or REMAN_PARTS in config.py.
- Once the program is running, planned pump changes need their own reason code. If shops book them as
  PF or UR they will be counted as failures. A new code needs one line in 01_build_modeling_file.py,
  next to CM and WA.
- A few chart and workbook headings name the 200,000-mile rule and the dates. Check them if the answer moves.
- The memo is not produced by the code.
