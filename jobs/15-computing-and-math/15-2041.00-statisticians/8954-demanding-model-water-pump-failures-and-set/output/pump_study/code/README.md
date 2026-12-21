# Coolant pump study: rerun notes

    pip install -r requirements.txt
    python run_all.py --inputs ../../../inputs --output ..

Takes a few minutes. It writes `pump_modeling_file.csv`, `pump_analysis.xlsx` and `pump_charts.pdf`. The memo is not generated. LibreOffice is optional; if present it stores calculated values in the workbook.

## Next quarter
1. Put the new pulls in the inputs folder.
2. In `config.py`, change the file names and `EXTRACT`. Change `FY_START` when the budget year changes.
3. Run. It stops with a message if a vendor invoice took longer than `MAX_LAG` to post, if a record has no tractor, or if an odometer still runs backwards.

Planned pump changes will start to show up in the next pull. Before rerunning, decide how the shops will code them. They must not be counted as failures: add the new code next to CM and WA (any reason other than BD, UR or PF is treated as "pump was still good"). Do not let the shops use PF for a scheduled change.

The forecast starts from the extract date, so a mid-year rerun needs `FY_START` at or after `EXTRACT`.

## Files
| File | Does |
|---|---|
| `config.py` | Dates, rule, trade point, slots, part numbers |
| `common.py` | Loading, VIN matching, odometer repair, pump histories, life model, costs |
| `step1_model_file.py` | Modeling file |
| `step2_fit.py` | Pump life, reman comparison, checks |
| `step3_interval.py` | Cost by change interval, what-ifs, shop load |
| `step4_forecast.py` | FY forecast, unit list, back-tests |
| `step5_charts.py`, `step6_workbook.py` | Charts, workbook |

`RULE` in `config.py` is a choice, not an output. If step 3 shows a cheaper interval that fits the slots, change it there and rerun. Some chart titles and a few workbook notes are fixed text: reread them after a rerun.
