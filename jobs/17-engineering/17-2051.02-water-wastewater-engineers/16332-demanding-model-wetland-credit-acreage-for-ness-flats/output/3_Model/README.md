# Ness Flats water-table model

Rebuilds every number, figure and table in the report and workbook from four raw files.

## Run it

1. Python 3.11 or newer. `pip install -r requirements.txt`
2. From this folder: `python run_all.py`

The full run takes about two hours on one processor core. To check only the reported acres and credits:

    python run_all.py calibrate cases        # about 20 minutes, prints acres and credits by case

Stages can be run singly, in this order: `calibrate`, `verify`, `cases`, `gridcheck`, `sensitivity`, `ensemble`, `report`.
Each writes to `results/`. `report` draws `figures/` and writes `2_Results_Workbook.xlsx` in the folder above.
The random seed for the ensemble is fixed, so results repeat.

**You have the right answer if** the `cases` stage prints, for `recommended`, 57.2 / 37.9 / 450.7 / 94.3 acres
in Classes 1 to 4 and 76.1 credits (76 rounded).

## Files

| File | What it does |
|---|---|
| `raw_data/` | Loggers, Stony Flats weather, survey data book, field log. Unaltered copies. |
| `nf_data.py` | Reads the raw files. Corrects the wells, fits the peat surface and ditch stages. Holds the numbers typed in from drawings and letters (plug schedule, JD-9 1919 grade, 0.47-ft datum shift), each with its source. |
| `nf_model.py` | The model: grid, layered soil, ditches and pools, daily step. Ditch layouts are in `layouts()`. |
| `nf_calibrate.py` | Starting values and the least-squares fit to wells and ditch flows. |
| `nf_cases.py` | 30-year runs, the PS-1 and technical-standard tests, class maps, acres. |
| `nf_verify.py` | Checks against exact solutions, and the north-line backwater calculation. |
| `nf_figures.py`, `nf_output.py` | Figures and workbook. |
| `results/class_grids.npz` | Class (1 to 4) and years passing PS-1 for each 5-ft cell. Arrays are [east, north] from the southwest corner. |

## How a day is computed

1. Rain plus snowmelt is added. Evapotranspiration is taken: factor x reference ET x (1 - depth / cutoff depth). Water ponded above the surface storage runs off.
2. Open ditches take a stage from the rain of the last 11 days. Plugged reaches keep a water balance capped at the crest. Hayes water (7,200 ft3/day) enters Lateral B at the north line.
3. Groundwater moves by the Boussinesq equation, implicit, east-west then north-south. Water volume is carried through the layered storage curve, so it is conserved.

## To try another layout

Add a line to `layouts()` in `nf_model.py`, add its name to `CASES` in `run_all.py`, and run `cases`.
A layout is a list of filled reaches and a list of pools (low end, high end, crest) for each lateral.

## Limits

- One water level per cell. Piezometer T2-3D supports this.
- Runoff leaves the model; it is not routed across the peat or into the plug pools. This slightly understates wetness.
- Hayes field tile is not modeled. Off-site results are changes from the no-project case.
- Frozen ground is not modeled. The test season starts May 12.
- The clay/sand line is a straight line at E 2640, midway between the last clay and first sand probes.
