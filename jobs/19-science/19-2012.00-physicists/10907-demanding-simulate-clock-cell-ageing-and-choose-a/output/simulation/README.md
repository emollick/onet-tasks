# OBN-4 cell gas simulation

Helium and neon dissolve in the two windows of the vapour cell and diffuse through them. The program fits
one set of glass properties to all 18 AGE-0412 cells, then predicts the timing error of Builds A, B and C
and of the recommended configuration.

## Run

Python 3.10 or later with numpy, scipy, pandas, openpyxl and matplotlib.

    cd simulation
    python run_all.py --inputs <folder with the supplied files>            # about 20 s, uses results/fit.json
    python run_all.py --inputs <folder with the supplied files> --refit    # about 10 min, repeats every fit

If `inputs/` sits beside `output/`, `--inputs` can be left out. Two supplied files are read: the frequency log
and the cell travellers. Dates from the e-log, the cell drawing, TN-031, SOP-118 and the schedule are typed in
as named constants, each with its source.

## Files

| File | What it does |
|---|---|
| `cellgas.py` | Constants, cell geometry, the diffusion solver, and the KBS-7715 straight-line residual |
| `ageing.py` | Reads the data, sets the gas around each cell from the e-log, fits the parameters |
| `deployment.py` | Builds A, B and C, the SOP-118 gas steps, and the deployment |
| `run_all.py` | Runs the fit, the checks, the predictions and the bound |
| `outputs.py` | Figures and workbook |
| `results/` | `fit.json`, `predictions.json` and four figures. A run also writes the workbook here |

## To try a different case

    import json, numpy as np
    from dataclasses import replace
    from deployment import BUILDS, Housing, simulate
    p = np.array(json.load(open("results/fit.json"))["p"])
    case = replace(BUILDS["C"], deploy=455, housing=Housing(purges=2, soaks=1))
    print(simulate(case, p)["peak"], "ms")

`purges` is the number of evacuate and nitrogen-refill cycles added after SOP-118 step 4.6. `soaks` is the
number of helium holds (3 means two reworks). `he_extra` is helium given off inside the sealed housing, in Torr.

## Conventions

- Gas amounts are in Torr at the 0 °C reference, as P0 in TN-031. Lengths in mm, time in days, D in mm²/day.
- Windows are slabs with the open cavity area. `geometry="3d"` also lets gas spread sideways in the glass; it
  fits the helium-tracer cells about 25 times worse and is kept only as a check.
- The start-up day is left out of the fit. The day of the controller restart (flag R) is used.
- Each channel has a free offset and a small free drift, held near the limit quoted in TN-031.
- Day 0 of the deployment is the launch sync.
