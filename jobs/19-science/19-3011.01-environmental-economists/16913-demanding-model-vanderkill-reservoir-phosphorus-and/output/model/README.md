# Vanderkill coupled phosphorus and cost model (RE-2026-0317)

Links farm soils, the two streams, the Tilford plant, the reservoir water, the sediment and the Company's
costs. Structure from SWS-26-041. Fitted to 1989-2025, run forward 2026-2066, costed 2027-2066 on the FS-14 basis.

## Run it
Needs Python 3.10+ with numpy, pandas, scipy, statsmodels, matplotlib and openpyxl. From the folder that holds
the twelve input files, with their names unchanged:

    python /path/to/model/run_all.py               full run, about 15 minutes on one core
    python /path/to/model/run_all.py --reuse-fit   uses the saved fit, about 10 minutes
    python /path/to/model/run_all.py --quick       small samples, about 4 minutes, to check that it runs

Results go to ./vanderkill_results (change with --out): Vanderkill_results.xlsx, two charts, results.pkl.
--quick figures are rough and should not be quoted.

## Files
| File | Does |
|---|---|
| vk_data.py | Reads and cleans the inputs. Every data decision is here. |
| vk_model.py | The two equations, the tipping load and the long-run states. |
| vk_fit.py | Fits s, m, q, the 1989 stocks and the grab-sample correction; r, phi and b keep their measured ranges. |
| vk_slates.py | Weather, farm, Tilford, alum, oxygenation, DAF rule and costs. All prices are in `ASSUME` at the top. |
| run_all.py | Runs everything in order. The slates are in `MAIN` at the top. |
| vk_report.py | Writes the workbook and charts. |
| posterior_draws*.csv | Saved fits: full record, and the two hold-out tests (to 2011, to 2015). |

## Try another slate
Add a line to `MAIN` in run_all.py and run with --reuse-fit. For example, Tilford in 2030 with the grant and
Zone 1 alum in 2028 and 2036:

    slate("X", "My slate", til=("grant", 2030), alum=[(2028, "z1"), (2036, "z1")]),

`til` is ("grant", year) or ("full", year). Alum zones are "z1", "z2" or "both". Also `oxy=True` and
`farm="core"` or `"full"`. Names must be unique. Keep A to H and the G variants: the memo figures use them.

## When the 2026 samples arrive
Add the 2026 rows to files 03 and 04, then move the end of the record from 2025 to 2026: YEARS in vk_data.py,
the `last=2025` defaults in vk_model.py and vk_fit.py, and Y0 in vk_slates.py. The tip-and-recover
section of run_all.py also starts from 2026. The fit must be redone. This update has not been tried yet, as there
are no 2026 data to try it on.

## Units
P ug/L. M g/m2 over 2.60 km2. Loads kg a year. Flow and volume million m3. Money million 2026 dollars.
1 kg in 1 million m3 is 1 ug/L; 1 g/m2 over 1 km2 is 1,000 kg.
