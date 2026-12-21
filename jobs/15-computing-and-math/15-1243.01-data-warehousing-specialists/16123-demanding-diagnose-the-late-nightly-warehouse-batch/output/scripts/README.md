# P_BUYDESK scripts

Reproduce every figure in the memo and workbook from the 12 supplied files. No database access, nothing is changed anywhere.

    pip install pandas numpy openpyxl matplotlib
    python run_all.py <folder with the input files> <folder for results>

About two minutes, nearly all of it the 1,000 noisy replays in step 3. For a quick run: `python 03_forecast.py <in> <out> 50`.

| Script | What it does |
|---|---|
| common.py | Loads the logs (UTC to local), replays the scheduler by runbook section 3, fits job lengths |
| 01_validate.py | Checks the logs against each other, replays all 90 nights, checks partitions, waits per GB and the six-slot trial |
| 02_causes.py | Splits each late night by cause; replays each change request on the ten late nights |
| 03_forecast.py | Forecasts 116 nights with and without the plan; tests the rebuild against each Sunday window |
| 04_workbook.py | Writes buydesk_figures.xlsx with live formulas |
| 05_chart.py | Draws the memo's chart |

The run should print these. If it does not, the inputs differ.

| Check | Expected |
|---|---|
| Job starts replayed / different from the log | 3,872 / 0 |
| Rows in the last partition less rows loaded since January 1 | -13 and -7 |
| Ten late nights: finish / finish with none of the causes | 04:09 / 03:20 |
| Shares: tempdb, data files, fleet, boundary, order file | +18.6, -18.1, +26.8, +17.2, +4.5 |
| Late mornings February 16 to June 30: do nothing / plan / plan and patching moved | 116 / 8 / 5 |
| Rebuild on February 22 and March 8, minutes (usable) | 238 (330) and 304 (270) |

## How it works, and where to argue with it

- Replay: lowest priority number first, then earliest release, then job ID; a job holds its slot through a retry; nothing is interrupted.
- Cause removed means: tempdb waits at the old seconds per GB; data-file waits at the old seconds per GB; fleet jobs absent; A_ITEM_DAY and A_FILL_RATE cut to February's share of rows; order file at its usual time; no retry time. Everything else on the night stays as logged.
- Shares are Shapley values: the average effect of a cause over every combination of the others. causes.csv also has each cause undone alone and the calendar-order split.
- Forecast job time = processor seconds (fitted to order lines, or to rows read for the two open-month jobs) + GB x seconds per GB + a fixed share for the rest.
- Plan dates are constants at the top of 03_forecast.py. Change one and rerun.
- The random seed is fixed, so the chances repeat. They depend on the numpy version only in the last digit or so.
