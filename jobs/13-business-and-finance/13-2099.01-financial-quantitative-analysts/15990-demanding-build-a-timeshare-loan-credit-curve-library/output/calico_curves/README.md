# calico_curves

Default and prepayment curves for timeshare notes, estimated from our own tape (QL-07).
Python 3.11 or later with numpy, pandas, scipy, statsmodels, openpyxl, matplotlib and pytest.

## Build the results workbook

From this folder:

    python -m calico_curves --inputs <folder with the July files> --config config/run_2026Q3.json --out curves_2026Q3.xlsx

About 90 seconds on one core, no network. Add `--figures <folder>` for the two charts in the model note.
Dates, file names, reference notes, trigger levels, scenarios and the simulation seed are in the config file.
For another pool or quarter, copy the config and change them.

## Run the tests

    python -m pytest                                  # 27 tests on simulated tapes with known answers
    CALICO_INPUTS=<folder> python -m pytest           # adds 6 checks on the July 2026 files

The simulated tapes have late purchase, buy-backs, the old 180-day charge-off policy and a step at one developer.
The tests check that the fit recovers the rates used to make them, and that projections match hand arithmetic and a
brute-force walk of 60,000 notes.

## The four calls

```python
import pandas as pd
import calico_curves as cc

tape  = cc.load_tape("loan_tape_20260731.csv")      # raises cc.TapeError, listing every problem
model = cc.fit(tape, "2026-07-31")                  # model.params, model.events, model.shifts

# Pricing: a new note, cumulative probability by month on book
model.curve(pd.DataFrame([dict(DEV_CD="MCV", FICO_ORIG=725, DOWN_PCT=10, TERM_MOS=120)]), horizon=120)

# Capital Markets: a closed pool. Pass tape rows, so that payment status is known
pool = pd.read_csv("pool_2026B_cutoff.csv")
p = model.project(tape[tape.LOAN_ID.isin(pool.LOAN_ID)], "2026-07-31")      # horizon defaults to last maturity
p.total          # one row per month
p.by_note        # one row per note and month
p.lifetime("DEV_CD")

# Finance: everything on the book
b = model.project(tape, "2026-07-31")
b.total.attrs["already_defaulted_balance"]   # notes past 120 days earlier and still on the book
```

Things to know before using the numbers:

* `project` gives no credit for developer buy-backs. `buyback=True` applies each developer's historical share.
* A note that defaulted before `asof` and is still on the book has no further gross default. Its balance is reported
  separately in `total.attrs`. A reserve has to add it.
* `fit` looks for a lasting step in each developer's missed-payment rate. Read `model.shifts` and `model.scan_log`
  after every quarterly fit. `shifts=None` turns it off, `shifts=[("LMV", "2024-01")]` fixes it.
* Other scenario options: `shift_path={"LMV": ("end", 0)}` or `("fade", 24)`, `miss_mult=1.25`, `prepay_mult=0.75`.
* An unknown developer code raises an error. To price a new developer, choose a fitted one as the stand-in.
* `fit(tape, asof)` with an earlier `asof` rolls the tape back first. Nothing later is used.

## Layout

| File | Content |
|---|---|
| `tape.py` | load and check, roll back to a date, one outcome per note, monthly status moves |
| `hazards.py` | monthly hazard regression, age spline, step statistic |
| `model.py` | `fit`, `CurveModel.curve`, `CurveModel.project` |
| `simulate.py` | prediction interval |
| `bridge.py` | the current tool reproduced, and the bridge from it |
| `backtest.py`, `evidence.py` | out-of-time test, step-or-vintage tests, buy-back use |
| `workbook.py`, `figures.py`, `__main__.py` | workbook, charts, command line |
