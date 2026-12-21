# Cobb Canyon PV model

Simulates each of the six inverters in 15-minute steps for a historian year and hourly steps for the typical year.
Needs Python 3.10 or later with numpy, pandas, scipy and openpyxl (`pip install -r requirements.txt`).

## Run it (about 3 minutes in all)
From this folder, with the District's files in one inputs folder:

    python 1_calibrate.py       ../../inputs      fits the model to the year's records, writes fitted_parameters.json
    python 2_year_2025.py       ../../inputs      modeled against measured, loss breakdown
    python 3_typical_year.py    ../../inputs      settings, washes, all option combinations
    python 4_build_workbook.py  ../../inputs results.xlsx

`cobb_pv.py` holds the physics. Open the new workbook in Excel once so the formulas calculate.

## To rerun for 2026
1. Export the historian with the same columns, plus TRK for each zone. The zones now turn differently.
2. `1_calibrate.py`: change the year in `clean_2025`, and update WASH, STRING_LOST and OUT from the O&M log.
3. `1_calibrate.py` and `2_year_2025.py`: the trackers changed on March 3, 2026. `light_by_inverter(..., settings=...)`
   takes gcr, slope, limit and backtracking for each zone. Run the days before and after the change with their own settings.
4. `3_typical_year.py`: update PRICE, BUDGET, CLOSED, HOLIDAYS, FIRST_WASH and the starting point. `PICK`, `FREE` and `BOOK`
   hold the settings and wash dates chosen by a person after reading the sweeps. `BOOK = {}` uses the search result.
5. `cobb_pv.py`, function `price`: update the $/kWh values and hours.
6. `4_build_workbook.py`: titles, dates and reasons are typed text. Update them.

## Sign conventions
Tracker rotation is + facing west. Slope is + where the ground RISES to the west (TC-400 guide), so Cobb Canyon slopes are negative.
pvlib uses the opposite sign for cross-axis slope. Do not copy values between them.

## Files written
`modeled_vs_measured_2025_15min.csv`: every interval, every inverter, kW. Blank measured values are the November gateway outage.
