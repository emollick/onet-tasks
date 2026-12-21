# deckground: vegetation correction for Deck C lidar flights (RS-12 rev 2)

One command takes one delivered flight and the survey files and writes the four RS-12 grids, the station
rows and a run report. Nothing is typed in or drawn by hand. The same code and `settings.toml` are used
for every flight.

## Needs

Python 3.11 or later, with `numpy`, `scipy` and `openpyxl`:

    pip install numpy scipy openpyxl

Built and run on Python 3.13, numpy 2.5, scipy 1.18, openpyxl 3.1. A flight takes about 10 seconds.

## Run it

From the folder that holds `inputs/` and `output/`, each command on one line. Run flights in date order into
the same `--out` folder, so that the later one can be compared with the earlier one (RS-12 5.4).

18 March 2026:

    python output/routine/deckground.py --flight inputs/TM_DeckC_flight_2026-03-18.zip --rtk inputs/RTK_shots_DeckC_2026.csv --monuments inputs/DeckC_settlement_monuments.xlsx --stations inputs/DeckC_stations_2021.csv --settings output/routine/settings.toml --out output

9 July 2026:

    python output/routine/deckground.py --flight inputs/TM_DeckC_flight_2026-07-09.zip --rtk inputs/RTK_shots_DeckC_2026.csv --monuments inputs/DeckC_settlement_monuments.xlsx --stations inputs/DeckC_stations_2021.csv --settings output/routine/settings.toml --out output

Next flight: change only the `--flight` file. Add the new shots to the same RTK file and the new readings to
the same monument workbook. Keep the old rows: they become checks.

## What comes out

| File | Content |
|---|---|
| `grids/DeckC_<date>_elevation.asc` | corrected ground elevation, ft |
| `grids/DeckC_<date>_correction.asc` | correction removed, ft |
| `grids/DeckC_<date>_uncertainty.asc` | 95 percent uncertainty of the elevation, ft |
| `grids/DeckC_<date>_status.asc` | 1 accepted, 0 not accepted |
| `DeckC_results.csv` | one row per station per flight; a rerun replaces that flight's rows only |
| `diagnostics/DeckC_<date>_run_report.txt` | **read this first**: survey sessions adjusted or left out, fit, accuracy, RS-12 section 5, why stations were not accepted |
| `diagnostics/DeckC_<date>_checkpoints.csv` | every check point and its miss |
| `diagnostics/DeckC_<date>_cover.asc` | 1 pavement, 2 gravel and concrete, 3 bare soil, 4 grass, 5 turf, 6 ice plant, 7 wet growth, 8 brush, 9 open water, 10 unsurveyed cover |

Grids are Esri ASCII, 120 x 90 cells of 5 ft, NODATA -9999, each with a `.prj`.

- **Correction removed** is the delivered lidar surface minus the corrected ground. It includes the
  flight-line adjustment as well as the vegetation, so it is not quite zero on pavement and can be slightly negative.
- **No elevation is written where no correction could be supported** (brush, open water, unsurveyed cover).
  The grid has NODATA and the CSV has blanks. An uncorrected surface there would be mistaken for ground.
  Cells rejected only for high uncertainty keep their elevation, with status 0.
- **Station values** are interpolated (bilinear) between the four surrounding cell centres of the delivered
  grids. A station is accepted only if all four cells are. On the 3:1 slope the value of the single cell that
  holds the station can differ from the station by up to 0.8 ft, because the cell value is for the cell centre.
- **Over 1.00 ft** is `yes` or `no` only when settlement clears 1.00 ft by more than its 95 percent
  uncertainty, which combines the grid uncertainty with the 0.05 ft standard error of the 2021 survey.

## What the routine needs from the field crew

| Need | If it is missing |
|---|---|
| Shots within 14 days of the flight | the routine stops; it will not borrow an earlier flight's correction |
| Control check at start and end of every session | the session is left out, unless at least 4 gravel or pavement shots prove one steady shift |
| At least 5 shots in grass; in each separate patch of turf, ice plant and wet growth | that cover or patch is not accepted |
| Bare soil shots (8 or more) and gravel or pavement shots (15 or more) | they set the zero for grass and the level of each flight line |
| Shots in the tallest grass, not only the thin stands | tall stands get a high uncertainty or are rejected |

Field codes recognised: `EP`, `GR`, `GS BARE`, `GS GRASS`, `GS TURF`, `GS ICEPL`, `GS SEDGE` (cattail and
flatsedge, new), `CK` + control point. Code wet growth `GS SEDGE`, never `GS GRASS`, or the routine will
treat the two as the same plant. A code not in the list is reported and left out.

Brush is never corrected, even with shots in it: the laser does not reach the ground there. Cut it before the flight.

## Method in brief

1. Lines are tied to each other where they overlap on gravel and pavement.
2. Each 2 ft image pixel is matched to the surveyed cover it most resembles (colour, return strength).
   Pixels outside the range of this flight's shots are "unsurveyed". Brush is found from two-return pulses.
3. One least-squares fit to this flight's shots solves the line offsets and the vegetation depth together.
   Grass depth comes from how widely the laser points scatter and how green the pixel is. Turf, ice plant and
   wet growth get one depth per patch.
4. Each cell is a local plane through the points, less the fitted depth. A cell is accepted if its 95 percent
   uncertainty is within 1.96 times the RS-12 5.1 or 5.2 limit.
5. Accuracy is tested on blocks of shots left out of the fit, on shots from other dates, and on monuments.
   Monuments and other-date shots are never used in the fit.

The only coordinates in the settings are the grid corner that RS-12 4.1 fixes.
