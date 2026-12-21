# Line 4 coating dryer model

Predicts web temperature, residual MEK, exhaust solvent concentration and blister index
through the dryer, for any coat weight, recipe and line speed. Calibrated to trials
TR-26-07 (17-18 March 2026).

Needs Python 3.10 or later with numpy, scipy, pandas, openpyxl (and matplotlib for charts).

## Run another coat weight, recipe or speed

1. Open `cases.csv` in Excel. Each row is one case. Edit or add rows; save as CSV.
2. `python run_case.py` (add `--plot` for a chart per case). One case takes about a second.
3. Read the screen or `results.csv`. The `limits` column says ALL MET or names each limit broken.
   `outside_trial_range` says where the case goes beyond the March trials.

Units are those of the plant: g/m2, m/min, deg C, and exhaust in acfm at zone air temperature as
the flow stations read. The total is also given in scfm (70 F, 14.696 psia) for EE-26-019.
`solids_wt_frac` is 0.32 for 32%. Base is 178 um for 7 mil, 127 um for 5 mil.

For a sixth zone fill in `zone6_ft, air6_C, exh6_acfm` (last row of `cases.csv` is an example). It is
given Zone 5's heat transfer unless you add a column `h6_btu`. `exhaust_limit_scfm` sets the Line 4
exhaust allocation for that row; blank means 6,500 scfm (EE-26-019 mode A).

## Find the fastest recipe

    python optimise.py --coat 26.2 --solids 0.31 --exhaust 6500
    python optimise.py --coat 26.2 --solids 0.31 --exhaust 8500 --zone6 40

Enter the top of the coat weight range and the bottom of the solids range, so that all
product inside the specification passes. Design limits (residual 225 mg/m2, blister index 0.90,
web 99 C, Zone 1 air 59 C, 39.5 / 25% LFL) are in `class Limits` in `optimise.py`. It
searches from four start points, polishes the best, and takes one to two minutes. The search uses a
coarser grid than `run_case.py`, so an exhaust limit can come out 0.1 to 0.3% LFL over. Round the
recipe, raise that zone's exhaust slightly, and check it in `run_case.py` before using it.

## Recalibrate after new trials

Replace the two files in `data/` (same layout), check `trials.py` (averaging window, blistered
runs, T06 Zone 5 rule), then `python calibrate.py`. It rewrites `calibration.json`.
Recalibrate when the first PF-2240 production data arrive, and after any change to fans,
nozzles or coating solids.

## Files

| File | Purpose |
|---|---|
| `dryer_model.py` | The model, with all plant and material data at the top |
| `run_case.py`, `cases.csv`, `results.csv` | Run cases and check limits |
| `optimise.py` | Fastest recipe within the limits |
| `trials.py`, `calibrate.py`, `calibration.json`, `data/` | Trial reduction and calibration |
| `memo_numbers.py`, `memo_numbers.json` | Every model number in the memorandum |

## Limits of validity

- Trials covered 12-22 g/m2 on 5 mil base, 26-70 m/min and air up to 96 C.
- Blister index = highest MEK vapour pressure in the coating / site air pressure. Runs at 0.91 and
  below were clear; runs at 1.05 and above blistered.
- Once a coating blisters the residual prediction no longer applies.
- Steady running only: no start-up, splice or speed-change transients.
- The exhaust limits assume EE-26-019 mode A (Lines 2 and 4 both coating). For mode B enter
  11500 in `exhaust_limit_scfm`.
