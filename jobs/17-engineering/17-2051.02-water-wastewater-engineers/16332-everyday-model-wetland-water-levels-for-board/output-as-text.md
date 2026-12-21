# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Kiln\_Run\_C2\_daily\_water\_budget.xlsx

[Open the file](output/Kiln_Run_C2_daily_water_budget.xlsx) · Excel workbook, 4.3 MB

**Sheet: Dashboard**

| Kiln Run Cell 2: daily water budget and stop log settings |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Type in the yellow cells. Everything else recalculates (about 18,000 model days, so allow a few seconds). |   |   |   |   |   |   |   |   |   |   |   |   |
| Site inputs |   |   |   |   |   |   |   |   |   |   |   |   |
| Input |   | Value | Plan |   | These inputs fit the 2025 logger. Best fit as delivered: CN 80 with 0.15 in/day, RMSE 0.032 ft. |   |   |   |   |   |   |   |
| Runoff curve number |   | 80 | 74 |   |   |   |   |   |   |   |   |   |
| Seepage through the bottom (in/day) |   | 0.15 | 0.034 |   |   |   |   |   |   |   |   |   |
| Average miss against the 2025 logger, RMSE (ft) |   | 0.0321 |   |   |   |   |   |   |   |   |   |   |
| Settings against the plan standards, 2016 to 2025 |   |   |   |   |   |   |   |   |   |   |   |   |
| Setting | Change at the structure | Crest (ft) | Shrub zone wet enough: MW-2 years met | Shrub zone flooded: years over limit | Emergent zone: MW-1 years met | Highest level (ft) | Result |   |   |   |   |   |
| A | Leave it alone | 540.5 | 0 | 0 | 10 | 540.857 | Fails: shrub zone too dry. |   |   |   |   |   |
| B | Swap a 5 in. for a 7 in. | 540.67 | 1 | 0 | 10 | 540.992 | Fails: shrub zone too dry. |   |   |   |   |   |
| C | Add one 5 in. | 540.92 | 7 | 0 | 10 | 541.184 | Meets all standards |   |   |   |   |   |
| D | Add two 5 in. | 541.33 | 8 | 3 | 10 | 541.475 | Fails: shrub zone flooded too long. |   |   |   |   |   |
| E | Your own (now: seven 5 in., no 7 in.) | 540.75 | 5 | 0 | 10 | 541.055 | Meets all standards, with no years to spare |   |   |   |   |   |
| Lowest of settings A to D that meets all the standards: 540.92 ft |   |   |   |   |   |   |   |   |   |   |   |   |
| Shrub zone, MW-2: longest run of days with water at or within 12 in. of the surface (green = 26 or more; need 5 of 10 years) |   |   |   |   |   |   |   |   |   |   |   |   |
| Setting | Crest (ft) | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | Years met |
| A | 540.5 | 11 | 16 | 13 | 2 | 17 | 0 | 14 | 5 | 10 | 8 | 0 |
| B | 540.67 | 31 | 22 | 22 | 21 | 17 | 0 | 22 | 8 | 15 | 15 | 1 |
| C | 540.92 | 32 | 56 | 36 | 33 | 17 | 0 | 34 | 8 | 37 | 33 | 7 |
| D | 541.33 | 32 | 56 | 67 | 50 | 28 | 0 | 52 | 8 | 37 | 42 | 8 |
| E | 540.75 | 32 | 56 | 29 | 24 | 17 | 0 | 28 | 8 | 20 | 29 | 5 |
| Shrub zone, lower edge: longest run of days under water (red = more than 14; no more than 2 of 10 years) |   |   |   |   |   |   |   |   |   |   |   |   |
| Setting | Crest (ft) | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | Years over |
| A | 540.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| B | 540.67 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C | 540.92 | 0 | 1 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 1 | 0 |
| D | 541.33 | 0 | 6 | 10 | 21 | 4 | 0 | 23 | 0 | 0 | 16 | 3 |
| E | 540.75 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Emergent zone, MW-1: longest run of days with water at or within 12 in. of the surface (green = 26 or more; need 5 of 10 years) |   |   |   |   |   |   |   |   |   |   |   |   |
| Setting | Crest (ft) | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | Years met |
| A | 540.5 | 63 | 56 | 87 | 48 | 87 | 30 | 60 | 36 | 51 | 50 | 10 |
| B | 540.67 | 81 | 56 | 96 | 53 | 88 | 30 | 88 | 37 | 56 | 56 | 10 |
| C | 540.92 | 87 | 56 | 140 | 64 | 90 | 32 | 93 | 37 | 89 | 98 | 10 |
| D | 541.33 | 87 | 56 | 210 | 111 | 95 | 32 | 153 | 37 | 89 | 169 | 10 |
| E | 540.75 | 84 | 56 | 140 | 59 | 89 | 31 | 89 | 37 | 59 | 91 | 10 |
| Lines drawn on the charts |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 26 days needed | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 |   |
|   | 14 days allowed | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 | 14 |   |

(2 charts on this sheet)

**Sheet: Notes**

| Notes |   |
|---|---|
| How to use it | Dashboard: change the curve number, seepage or any crest in yellow. Run E is a free slot for any crest you want to try. Inputs: everything else. If Excel opens the file in Protected View, click Enable Editing first. |
| Daily step | Storage at end of day = storage at start + (rain - ET - seepage) x pool area + runoff x (19.6 ac - pool area) - outflow. Pool area is the area at the end of the day before. |
| Why outflow is solved with a table | Half a foot of water over the boards would drain about four acre-feet in a day, several times what is stored above them. Using the start-of-day level would overshoot. The Rating sheet finds the end-of-day level that balances storage and outflow. |
| Runoff | NRCS curve number on each day's rain, Ia = 0.2 S. One curve number all year. Snow is treated as rain on the day it fell (melted depth). |
| Seepage | One rate over the whole pool at every stage. It is a fitted value, so it also takes up any error in ET and any other small loss. |
| Groundwater | No inflow (plan Section 5.1). MW-1 and MW-2 are set equal to the pool (plan Section 5.3); see Field checks. |
| Climate gaps | 113 trace days are zero rain. 9 days with missing temperature are interpolated. No rain is missing. |
| Calibration period | 3/4/2025 to 11/19/2025. Left out: 4/2 to 4/8 (trash grate plugged, so the boards were not controlling the level) and 8/12 to 8/19 (logger battery). The model restarts at the logger level on 4/9. 244 days are used. |
| Clean grate | All runs assume a clean trash grate. A plugged grate holds the pool higher than the model shows. |
| Outlet pipe | The 12 in. pipe behind the boards is not modeled. The weir is assumed to control, which holds for the shallow flows over the boards in these runs. |
| Longest run | Counted inside the growing season only, April 5 to October 31. A run already under way on April 5 starts counting that day. |
| Wet enough | Pool at or above 540.40 ft (MW-2 ground less 12 in.). Emergent zone: 539.70 ft. |
| Flooded | Pool above 541.00 ft. |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on yellow = typed value you can change. Curve number, seepage and crests are typed on the Dashboard, so each value lives in one place. |   |   |   |
| Retention S = 1000/CN - 10 (in) | 2.5 |   |   |
| Site and outlet |   |   |   |
| Input | Value | Units | Source or note |
| Drainage area, including the cell | 19.6 | ac | Mitigation Plan Table 5-1 |
| Weir clear length | 1.9 | ft | Table 5-1 and as-built Detail A |
| Weir coefficient | 3.1 |   | Table 5-1, sharp-crested weir, Q = C L h^1.5 |
| Emergency spillway crest | 542.5 | ft | Table 5-1 and as-built Sheet 4 |
| Emergency spillway width | 20 | ft | As-built Sheet 4 |
| Emergency spillway coefficient | 2.6 |   | Assumed broad-crested value. No run reaches the spillway. |
| Pool level at start of 1/1/2016 | 540.5 | ft | Assumed: as-built normal pool, same for every setting. Affects 2016 only; see Sensitivity. |
| Evapotranspiration |   |   |   |
| Input | Value | Units | Source or note |
| Latitude | 39.2 | deg N | Table 5-1 |
| ET multiplier | 1 |   | 1.00 = Hargreaves-Samani with no crop coefficient (Table 5-1). For testing only. |
| Performance standards (Mitigation Plan Section 7) |   |   |   |
| Input | Value | Units | Source or note |
| Growing season starts | 2025-04-05 |   | Section 7 (the year is ignored) |
| Growing season ends | 2025-10-31 |   | Section 7 (the year is ignored) |
| MW-1 ground (emergent zone) | 540.7 | ft | Table 7-1 |
| MW-2 ground (shrub zone, upper edge) | 541.4 | ft | Table 7-1 |
| Saturation depth below ground | 12 | in | Section 7.1 |
| Days in a row needed for saturation | 26 | days | Section 7.1 |
| Years of 10 that must reach it | 5 | years | Section 7.1 |
| Shrub zone lower edge | 541 | ft | Table 7-1 |
| Longest allowed time under water | 14 | days | Section 7.2 |
| Years of 10 allowed to exceed it | 2 | years | Section 7.2 |
| Lowest crest allowed without plan amendment | 540 | ft | Section 9.1 |
| Highest crest allowed without plan amendment | 541.5 | ft | Section 9.1 |
| Calibration run (2025) |   |   |   |
| Input | Value | Units | Source or note |
| Crest during 2025 | 540.5 | ft | As-built; checked with a level 3/31/2025 (field log) |
| Logger sensor elevation | 538.42 | ft | LL-07 file header |
| Leave out from | 2025-04-02 |   | Field log 4/8/2025: trash grate about 80% plugged after the 4/2 to 4/6 storm |
| Leave out through | 2025-04-08 |   | Grate raked 4/8/2025, 2:30 pm |
| Restart model at logger level on | 2025-04-09 |   | First full day with a clean grate. Keeps the backed-up water out of the fit. |
| Boards behind each setting (structure WCS-2) |   |   |   |
| Setting | 5 in. logs | 7 in. logs | Check |
| Setting A, crest typed on Dashboard: 540.50 ft | 5 | 1 | Stack 32 in., 0 in. from as-built = crest 540.50 ft. Matches the Dashboard. Logs on hand. |
| Setting B, crest typed on Dashboard: 540.67 ft | 4 | 2 | Stack 34 in., +2 in. from as-built = crest 540.67 ft. Matches the Dashboard. Logs on hand. |
| Setting C, crest typed on Dashboard: 540.92 ft | 6 | 1 | Stack 37 in., +5 in. from as-built = crest 540.92 ft. Matches the Dashboard. Logs on hand. |
| Setting D, crest typed on Dashboard: 541.33 ft | 7 | 1 | Stack 42 in., +10 in. from as-built = crest 541.33 ft. Matches the Dashboard. Logs on hand. |
| Setting E, crest typed on Dashboard: 540.75 ft | 7 | 0 | Stack 35 in., +3 in. from as-built = crest 540.75 ft. Matches the Dashboard. Logs on hand. |
| Structure floor (ft NAVD88) | 537.83 |   | As-built Detail A and field log, Boards tab. Check: 537.83 + 32 in. = 540.50 |
| Logs on hand: in the structure plus barn spares | 7 | 2 | Field log, Boards tab, checked 11/19/2025: 5 + 2 spare (5 in.), 1 + 1 spare (7 in.) |
| First and last growing-season row of each year (used by the Dashboard) |   |   |   |
| Year | First row | Last row |   |
| 2016 | 96 | 305 |   |
| 2017 | 461 | 670 |   |
| 2018 | 826 | 1035 |   |
| 2019 | 1191 | 1400 |   |
| 2020 | 1557 | 1766 |   |
| 2021 | 1922 | 2131 |   |
| 2022 | 2287 | 2496 |   |
| 2023 | 2652 | 2861 |   |
| 2024 | 3018 | 3227 |   |
| 2025 | 3383 | 3592 |   |

**Sheet: Calibration**

| Calibration to the 2025 pool logger (LL-07) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Uses the Dashboard curve number and seepage with the 2025 crest. Gray rows are left out of the fit: the first day, the plugged-grate days, the restart day and the battery outage. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The model assumes a clean grate, so it runs below the logger from 4/3 to 4/8. The 4/2 to 4/8 and 4/9 dates are on the Inputs sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   | Fit |   |
| Date | Rain less ET and seepage on the pool (ac-ft) | Runoff (ac-ft) | Storage before outflow (ac-ft) | Rating table row | Fraction to next row | Model stage (ft) | Storage, end of day (ac-ft) | Pool area (ac) | Logger depth (ft) | Logger stage (ft) | Used in fit (1 = yes) | Model less logger (ft) | Days used | 244 |
| 2025-03-04 |   |   |   | 191 | 0 | 540.4 | 1.2066 | 1.698 | 1.98 | 540.4 | 0 | 0 | RMSE, average miss (ft) | 0.0321 |
| 2025-03-05 | -0.0367 | 0 | 1.1699 | 188 | 0.8166 | 540.378 | 1.1699 | 1.6626 | 1.95 | 540.37 | 1 | 0.0082 | Mean error, model less logger (ft) | -0.0021 |
| 2025-03-06 | -0.0328 | 0 | 1.1371 | 186 | 0.826 | 540.358 | 1.1371 | 1.6304 | 1.93 | 540.35 | 1 | 0.0083 | Largest miss on one day (ft) | 0.0877 |
| 2025-03-07 | -0.0276 | 0 | 1.1095 | 185 | 0.1183 | 540.341 | 1.1095 | 1.6027 | 1.9 | 540.32 | 1 | 0.0212 | Nash-Sutcliffe efficiency (1 = perfect) | 0.9922 |
| 2025-03-08 | -0.0213 | 0 | 1.0882 | 183 | 0.7788 | 540.328 | 1.0882 | 1.581 | 1.9 | 540.32 | 1 | 0.0078 | RMSE 3/5 to 7/15 (ft) | 0.0265 |
| 2025-03-09 | -0.0291 | 0 | 1.0591 | 181 | 0.9203 | 540.309 | 1.0591 | 1.5509 | 1.88 | 540.3 | 1 | 0.0092 | RMSE 7/16 to 11/19 (ft) | 0.0371 |
| 2025-03-10 | -0.0264 | 0 | 1.0327 | 180 | 0.2031 | 540.292 | 1.0327 | 1.5231 | 1.85 | 540.27 | 1 | 0.022 |   |   |
| 2025-03-11 | -0.0243 | 0 | 1.0084 | 178 | 0.5929 | 540.276 | 1.0084 | 1.497 | 1.86 | 540.28 | 1 | -0.0041 | To refit: run Solver on P7 (minimize) by changing Dashboard C6 and C7. The best fit is CN 80.1 and 0.148 in/day, rounded to 80 and 0.15. Check on unseen data: fitting only to data through 7/15 gives CN 80.5 and 0.145 in/day, and that pair then predicts 7/16 to 11/19 with an RMSE of 0.052 ft. |   |
| 2025-03-12 | -0.0037 | 0 | 1.0048 | 178 | 0.3484 | 540.274 | 1.0048 | 1.493 | 1.83 | 540.25 | 1 | 0.0235 |   |   |
| 2025-03-13 | -0.022 | 0 | 0.9828 | 176 | 0.8665 | 540.259 | 0.9828 | 1.469 | 1.82 | 540.24 | 1 | 0.0187 |   |   |
| 2025-03-14 | -0.0238 | 0 | 0.959 | 175 | 0.2321 | 540.242 | 0.959 | 1.4426 | 1.82 | 540.24 | 1 | 0.0023 |   |   |
| 2025-03-15 | 0.0014 | 0 | 0.9605 | 175 | 0.3321 | 540.243 | 0.9605 | 1.4442 | 1.8 | 540.22 | 1 | 0.0233 |   |   |
| 2025-03-16 | -0.0124 | 0 | 0.9481 | 174 | 0.4715 | 540.235 | 0.9481 | 1.4302 | 1.81 | 540.23 | 1 | 0.0047 |   |   |
| 2025-03-17 | -0.0047 | 0 | 0.9433 | 174 | 0.1398 | 540.231 | 0.9433 | 1.4249 | 1.81 | 540.23 | 1 | 0.0014 |   |   |
| 2025-03-18 | 0.2045 | 0.8244 | 1.9723 | 211 | 0.2983 | 540.603 | 1.5859 | 2.0412 | 2.23 | 540.65 | 1 | -0.047 |   |   |
| 2025-03-19 | 0.0103 | 0 | 1.5962 | 205 | 0.7421 | 540.547 | 1.4752 | 1.9435 | 2.11 | 540.53 | 1 | 0.0174 |   |   |
| 2025-03-20 | -0.0175 | 0 | 1.4577 | 203 | 0.0451 | 540.52 | 1.4234 | 1.896 | 2.09 | 540.51 | 1 | 0.0105 |   |   |
| 2025-03-21 | -0.0401 | 0 | 1.3833 | 200 | 0.9121 | 540.499 | 1.3833 | 1.8586 | 2.05 | 540.47 | 1 | 0.0291 |   |   |
| 2025-03-22 | -0.0502 | 0 | 1.3331 | 198 | 0.2019 | 540.472 | 1.3331 | 1.8147 | 2.05 | 540.47 | 1 | 0.002 |   |   |
| 2025-03-23 | -0.0099 | 0 | 1.3232 | 197 | 0.6554 | 540.467 | 1.3232 | 1.8058 | 2.02 | 540.44 | 1 | 0.0266 |   |   |
| 2025-03-24 | -0.0447 | 0 | 1.2785 | 195 | 0.1543 | 540.442 | 1.2785 | 1.7653 | 2 | 540.42 | 1 | 0.0215 |   |   |
| 2025-03-25 | -0.0409 | 0 | 1.2377 | 192 | 0.8139 | 540.418 | 1.2377 | 1.7274 | 1.99 | 540.41 | 1 | 0.0081 |   |   |
| 2025-03-26 | -0.0116 | 0 | 1.2261 | 192 | 0.1432 | 540.411 | 1.2261 | 1.7165 | 1.98 | 540.4 | 1 | 0.0114 |   |   |
| 2025-03-27 | -0.0311 | 0 | 1.195 | 190 | 0.315 | 540.393 | 1.195 | 1.6869 | 1.95 | 540.37 | 1 | 0.0232 |   |   |
| 2025-03-28 | -0.0397 | 0 | 1.1553 | 187 | 0.9355 | 540.369 | 1.1553 | 1.6484 | 1.91 | 540.33 | 1 | 0.0394 |   |   |
| 2025-03-29 | -0.0379 | 0 | 1.1174 | 185 | 0.6069 | 540.346 | 1.1174 | 1.6106 | 1.91 | 540.33 | 1 | 0.0161 |   |   |
| 2025-03-30 | -0.0341 | 0 | 1.0833 | 183 | 0.4647 | 540.325 | 1.0833 | 1.5759 | 1.88 | 540.3 | 1 | 0.0246 |   |   |
| 2025-03-31 | -0.0367 | 0 | 1.0466 | 181 | 0.1099 | 540.301 | 1.0466 | 1.5378 | 1.85 | 540.27 | 1 | 0.0311 |   |   |
| 2025-04-01 | -0.0364 | 0 | 1.0102 | 178 | 0.7125 | 540.277 | 1.0102 | 1.4989 | 1.84 | 540.26 | 1 | 0.0171 |   |   |
| 2025-04-02 | 0.1017 | 0.1858 | 1.2978 | 196 | 0.2379 | 540.452 | 1.2978 | 1.7829 | 2.04 | 540.46 | 0 | 0 |   |   |
| 2025-04-03 | 0.267 | 0.89 | 2.4547 | 217 | 0.0207 | 540.66 | 1.7056 | 2.142 | 2.68 | 541.1 | 0 | 0 |   |   |
| 2025-04-04 | 0.1239 | 0.0958 | 1.9253 | 210 | 0.6779 | 540.597 | 1.5733 | 2.0303 | 2.73 | 541.15 | 0 | 0 |   |   |
| 2025-04-05 | 0.1779 | 0.2902 | 2.0414 | 212 | 0.1868 | 540.612 | 1.6041 | 2.0569 | 2.9 | 541.32 | 0 | 0 |   |   |
| 2025-04-06 | 0.0166 | 0 | 1.6207 | 206 | 0.1633 | 540.552 | 1.4834 | 1.9509 | 2.92 | 541.34 | 0 | 0 |   |   |
| 2025-04-07 | -0.0486 | 0 | 1.4347 | 202 | 0.4818 | 540.515 | 1.4128 | 1.8861 | 2.9 | 541.32 | 0 | 0 |   |   |
| 2025-04-08 | -0.0463 | 0 | 1.3665 | 200 | 0.0266 | 540.49 | 1.3665 | 1.8442 | 2.86 | 541.28 | 0 | 0 |   |   |
| 2025-04-09 | -0.0414 | 0 | 1.325 | 207 | 0 | 540.56 | 1.4998 | 1.9656 | 2.14 | 540.56 | 0 | 0 |   |   |
| 2025-04-10 | -0.047 | 0 | 1.4528 | 202 | 0.9295 | 540.519 | 1.4212 | 1.894 | 2.1 | 540.52 | 1 | -0.0007 |   |   |
| 2025-04-11 | -0.0446 | 0 | 1.3766 | 200 | 0.5579 | 540.496 | 1.3766 | 1.8528 | 2.08 | 540.5 | 1 | -0.0044 |   |   |
| 2025-04-12 | -0.0316 | 0 | 1.345 | 198 | 0.856 | 540.479 | 1.345 | 1.8253 | 2.04 | 540.46 | 1 | 0.0186 |   |   |
| 2025-04-13 | -0.0403 | 0 | 1.3047 | 196 | 0.6262 | 540.456 | 1.3047 | 1.7891 | 2.01 | 540.43 | 1 | 0.0263 |   |   |
| 2025-04-14 | -0.0446 | 0 | 1.2602 | 194 | 0.1074 | 540.431 | 1.2602 | 1.7483 | 1.99 | 540.41 | 1 | 0.0211 |   |   |
| 2025-04-15 | -0.0392 | 0 | 1.2209 | 191 | 0.8408 | 540.408 | 1.2209 | 1.7116 | 1.97 | 540.39 | 1 | 0.0184 |   |   |
| 2025-04-16 | -0.0415 | 0 | 1.1794 | 189 | 0.3871 | 540.384 | 1.1794 | 1.6719 | 1.94 | 540.36 | 1 | 0.0239 |   |   |
| 2025-04-17 | -0.0362 | 0 | 1.1432 | 187 | 0.1964 | 540.362 | 1.1432 | 1.6364 | 1.9 | 540.32 | 1 | 0.042 |   |   |
| 2025-04-18 | -0.0416 | 0 | 1.1016 | 184 | 0.6193 | 540.336 | 1.1016 | 1.5946 | 1.88 | 540.3 | 1 | 0.0362 |   |   |
| 2025-04-19 | -0.0374 | 0 | 1.0642 | 182 | 0.248 | 540.312 | 1.0642 | 1.5562 | 1.87 | 540.29 | 1 | 0.0225 |   |   |
| 2025-04-20 | -0.0392 | 0 | 1.025 | 179 | 0.6937 | 540.287 | 1.025 | 1.5148 | 1.83 | 540.25 | 1 | 0.0369 |   |   |
| 2025-04-21 | -0.0386 | 0 | 0.9864 | 177 | 0.1086 | 540.261 | 0.9864 | 1.473 | 1.82 | 540.24 | 1 | 0.0211 |   |   |
| 2025-04-22 | -0.0339 | 0 | 0.9524 | 174 | 0.7743 | 540.238 | 0.9524 | 1.4351 | 1.79 | 540.21 | 1 | 0.0277 |   |   |
| 2025-04-23 | -0.0299 | 0 | 0.9226 | 172 | 0.6685 | 540.217 | 0.9226 | 1.401 | 1.78 | 540.2 | 1 | 0.0167 |   |   |
| 2025-04-24 | -0.0269 | 0 | 0.8956 | 170 | 0.7249 | 540.197 | 0.8956 | 1.3695 | 1.76 | 540.18 | 1 | 0.0172 |   |   |
| 2025-04-25 | -0.0369 | 0 | 0.8588 | 167 | 0.9906 | 540.17 | 0.8588 | 1.3252 | 1.74 | 540.16 | 1 | 0.0099 |   |   |
| 2025-04-26 | -0.0342 | 0 | 0.8246 | 165 | 0.3694 | 540.144 | 0.8246 | 1.2828 | 1.7 | 540.12 | 1 | 0.0237 |   |   |
| 2025-04-27 | -0.0318 | 0 | 0.7928 | 162 | 0.8527 | 540.119 | 0.7928 | 1.242 | 1.69 | 540.11 | 1 | 0.0085 |   |   |

… (206 more rows in the original file)

(1 chart on this sheet)

**Sheet: Field checks**

| Do the wells follow the pool? 2025 field readings |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| The plan (5.3) takes the water table at each well as equal to the pool level and asks for a yearly check against field readings. Gauge zero 538.00 ft; casing tops 543.15 (MW-1) and 544.02 (MW-2). |   |   |   |   |   |   |   |   |   |   |
| Date | SG-2 (ft) | MW-1 depth to water (ft) | MW-2 depth to water (ft) | Pool, staff gauge (ft) | Pool, logger (ft) | MW-1 level (ft) | MW-2 level (ft) | Logger less gauge (ft) | MW-1 less gauge (ft) | MW-2 less gauge (ft) |
| 2025-03-04 | 2.39 | 2.72 | 3.65 | 540.39 | 540.4 | 540.43 | 540.37 | 0.01 | 0.04 | -0.02 |
| 2025-03-18 | 2.64 | 2.5 | 3.29 | 540.64 | 540.65 | 540.65 | 540.73 | 0.01 | 0.01 | 0.09 |
| 2025-03-31 | 2.25 | 2.86 | 3.73 | 540.25 | 540.27 | 540.29 | 540.29 | 0.02 | 0.04 | 0.04 |
| 2025-04-08 | 3.27 | 1.85 | 2.73 | 541.27 | 541.28 | 541.3 | 541.29 | 0.01 | 0.03 | 0.02 |
| 2025-04-22 | 2.2 | 2.93 | 3.79 | 540.2 | 540.21 | 540.22 | 540.23 | 0.01 | 0.02 | 0.03 |
| 2025-05-06 | 1.91 | 3.22 | 4.04 | 539.91 | 539.92 | 539.93 | 539.98 | 0.01 | 0.02 | 0.07 |
| 2025-05-20 | 1.57 | 3.57 | 4.4 | 539.57 | 539.57 | 539.58 | 539.62 | 0 | 0.01 | 0.05 |
| 2025-06-03 | 1.25 | 3.89 | 4.7 | 539.25 | 539.25 | 539.26 | 539.32 | 0 | 0.01 | 0.07 |
| 2025-06-17 | 2.71 | 2.42 | 3.28 | 540.71 | 540.73 | 540.73 | 540.74 | 0.02 | 0.02 | 0.03 |
| 2025-07-01 | 2.19 | 2.96 | 3.77 | 540.19 | 540.18 | 540.19 | 540.25 | -0.01 | 0 | 0.06 |
| 2025-07-15 | 2.17 | 3 | 3.83 | 540.17 | 540.17 | 540.15 | 540.19 | 0 | -0.02 | 0.02 |
| 2025-07-29 | 1.82 | 3.31 | 4.25 | 539.82 | 539.81 | 539.84 | 539.77 | -0.01 | 0.02 | -0.05 |
| 2025-08-20 | 2.08 | 3.05 | 3.88 | 540.08 | 540.08 | 540.1 | 540.14 | 0 | 0.02 | 0.06 |
| 2025-09-03 | 1.76 | 3.37 | 4.25 | 539.76 | 539.76 | 539.78 | 539.77 | 0 | 0.02 | 0.01 |
| 2025-09-17 | 1.53 | 3.6 | 4.48 | 539.53 | 539.52 | 539.55 | 539.54 | -0.01 | 0.02 | 0.01 |
| 2025-10-01 | 1.26 | 3.85 | 4.81 | 539.26 | 539.26 | 539.3 | 539.21 | 0 | 0.04 | -0.05 |
| 2025-10-15 | 1.72 | 3.41 | 4.24 | 539.72 | 539.73 | 539.74 | 539.78 | 0.01 | 0.02 | 0.06 |
| 2025-10-29 | 1.92 | 3.21 | 4.1 | 539.92 | 539.92 | 539.94 | 539.92 | 0 | 0.02 | 0 |
| 2025-11-19 | 1.69 | 3.46 | 4.32 | 539.69 | 539.68 | 539.69 | 539.7 | -0.01 | 0 | 0.01 |
|   |   |   |   |   |   |   | Average | 0.0032 | 0.0179 | 0.0268 |
|   |   |   |   |   |   |   | Largest | 0.02 | 0.04 | 0.09 |
| The wells read close to the pool on every visit, so the model uses pool level for both wells. MW-2 averages 0.03 ft above the pool and differs by at most 0.09 ft. The Sensitivity sheet tests an offset of 0.05 ft each way. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sensitivity**

| How much the answer depends on the inputs |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| These are saved results. They do NOT update. To repeat a case, type its values on the Dashboard or Inputs sheet. |   |   |   |   |   |   |   |   |   |   |
| "Dry" = years of 10 that MW-2 meets the 26-day standard (need 5). "Flood" = years of 10 the shrub edge is under water more than 14 days (limit 2). |   |   |   |   |   |   |   |   |   |   |
| Case | Curve number | Seepage (in/day) | RMSE, 2025 (ft) | 540.67 Dry | 540.75 Dry | 540.92 Dry | 540.92 Flood | 541.33 Dry | 541.33 Flood | Cells to change |
| Calibrated model (used for the decision) | 80 | 0.15 | 0.032 | 1 | 5 | 7 | 0 | 8 | 3 | As delivered |
| Plan Table 5-1 design inputs, not calibrated | 74 | 0.034 | 0.26 | 8 | 9 | 9 | 0 | 9 | 8 | Curve number, seepage |
| Both inputs lower, still fits: CN 79, seepage 0.135 | 79 | 0.135 | 0.041 | 2 | 5 | 7 | 0 | 8 | 3 | Curve number, seepage |
| Both inputs higher, still fits: CN 81, seepage 0.165 | 81 | 0.165 | 0.045 | 1 | 5 | 7 | 0 | 7 | 3 | Curve number, seepage |
| One input alone: CN 80, seepage 0.17 | 80 | 0.17 | 0.073 | 0 | 3 | 5 | 0 | 5 | 1 | Curve number, seepage |
| One input alone: CN 80, seepage 0.175 | 80 | 0.175 | 0.086 | 0 | 3 | 4 | 0 | 5 | 1 | Curve number, seepage |
| One input alone: CN 80, seepage 0.13 | 80 | 0.13 | 0.062 | 4 | 6 | 7 | 0 | 8 | 4 | Curve number, seepage |
| One input alone: CN 76, seepage 0.15 | 76 | 0.15 | 0.162 | 0 | 1 | 5 | 0 | 5 | 0 | Curve number, seepage |
| One input alone: CN 75, seepage 0.15 | 75 | 0.15 | 0.201 | 0 | 1 | 3 | 0 | 4 | 0 | Curve number, seepage |
| One input alone: CN 82, seepage 0.15 | 82 | 0.15 | 0.079 | 3 | 5 | 7 | 0 | 8 | 6 | Curve number, seepage |
| ET -15%, refitted | 80.3 | 0.174 | 0.037 | 2 | 5 | 7 | 0 | 7 | 3 | ET multiplier |
| ET +15%, refitted | 79.8 | 0.122 | 0.029 | 1 | 5 | 7 | 0 | 8 | 3 | ET multiplier |
| Drainage area 17.64 ac (-10%), refitted | 81 | 0.148 | 0.028 | 1 | 5 | 7 | 0 | 8 | 3 | Drainage area |
| Drainage area 21.56 ac (+10%), refitted | 79.2 | 0.148 | 0.035 | 1 | 5 | 7 | 0 | 8 | 4 | Drainage area |
| Pool starts at 540.00 on 1/1/2016 | 80 | 0.15 | 0.032 | 0 | 4 | 6 | 0 | 7 | 3 | Starting level |
| Water at wells 0.05 ft lower than the pool | 80 | 0.15 | 0.032 | 0 | 2 | 5 | 0 | 5 | 3 | Saturation depth 11.4 in |
| Water at wells 0.05 ft higher than the pool | 80 | 0.15 | 0.032 | 4 | 7 | 7 | 0 | 8 | 3 | Saturation depth 12.6 in |
| Hourly time step, refitted | 79.4 | 0.15 | 0.034 | 1 | 5 | 7 | 0 | 8 | 3 | Separate hourly script; not in this workbook |
| Ground above 540.60 ft loses water 3 times as fast | 80 | 0.15 | - | 1 | 5 | 7 | 0 | 7 | 1 | Separate script; not in this workbook |
| RMSE against the 2025 logger (ft). Green = 0.06 or less. |   |   |   |   |   |   |   |   |   |   |
| Seepage (in/day) down, curve number across | 76 | 77 | 78 | 79 | 80 | 81 | 82 | 83 | 84 |   |
| 0.11 | 0.092 | 0.081 | 0.082 | 0.096 | 0.12 | 0.149 | 0.181 | 0.216 | 0.253 |   |
| 0.12 | 0.098 | 0.075 | 0.063 | 0.069 | 0.09 | 0.12 | 0.153 | 0.188 | 0.226 |   |
| 0.13 | 0.115 | 0.083 | 0.057 | 0.047 | 0.062 | 0.091 | 0.126 | 0.162 | 0.201 |   |
| 0.14 | 0.137 | 0.102 | 0.068 | 0.041 | 0.039 | 0.065 | 0.101 | 0.138 | 0.177 |   |
| 0.15 | 0.162 | 0.125 | 0.089 | 0.055 | 0.032 | 0.045 | 0.079 | 0.117 | 0.156 |   |
| 0.16 | 0.19 | 0.152 | 0.115 | 0.079 | 0.048 | 0.04 | 0.064 | 0.099 | 0.138 |   |
| 0.17 | 0.218 | 0.179 | 0.142 | 0.106 | 0.073 | 0.053 | 0.06 | 0.088 | 0.124 |   |
| 0.18 | 0.246 | 0.207 | 0.17 | 0.134 | 0.1 | 0.075 | 0.068 | 0.085 | 0.115 |   |
| 0.19 | 0.275 | 0.236 | 0.198 | 0.162 | 0.128 | 0.1 | 0.085 | 0.09 | 0.112 |   |
| Crest 540.92: years MW-2 meets the standard. Green = 5 or more. Bold border = fits the logger (RMSE 0.06 or less). |   |   |   |   |   |   |   |   |   |   |
| Seepage (in/day) down, curve number across | 76 | 77 | 78 | 79 | 80 | 81 | 82 | 83 | 84 |   |
| 0.11 | 6 | 6 | 7 | 8 | 8 | 8 | 8 | 9 | 10 |   |
| 0.12 | 6 | 6 | 6 | 7 | 8 | 8 | 8 | 8 | 10 |   |
| 0.13 | 5 | 5 | 6 | 7 | 7 | 8 | 8 | 8 | 9 |   |
| 0.14 | 5 | 5 | 5 | 6 | 7 | 7 | 8 | 8 | 8 |   |
| 0.15 | 5 | 5 | 5 | 5 | 7 | 7 | 7 | 8 | 8 |   |
| 0.16 | 3 | 4 | 5 | 5 | 6 | 7 | 7 | 7 | 8 |   |
| 0.17 | 3 | 4 | 4 | 4 | 5 | 7 | 7 | 7 | 7 |   |
| 0.18 | 3 | 3 | 4 | 4 | 4 | 6 | 7 | 7 | 7 |   |
| 0.19 | 2 | 3 | 4 | 4 | 4 | 5 | 6 | 7 | 7 |   |
| Crest 540.67: years MW-2 meets the standard. Green = 5 or more. |   |   |   |   |   |   |   |   |   |   |
| Seepage (in/day) down, curve number across | 76 | 77 | 78 | 79 | 80 | 81 | 82 | 83 | 84 |   |
| 0.11 | 3 | 3 | 3 | 4 | 6 | 6 | 7 | 7 | 7 |   |
| 0.12 | 3 | 3 | 3 | 3 | 5 | 5 | 7 | 7 | 7 |   |
| 0.13 | 0 | 1 | 2 | 3 | 4 | 5 | 5 | 7 | 7 |   |
| 0.14 | 0 | 0 | 0 | 1 | 1 | 4 | 4 | 6 | 7 |   |
| 0.15 | 0 | 0 | 0 | 0 | 1 | 2 | 3 | 3 | 4 |   |
| 0.16 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 3 | 4 |   |
| 0.17 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 3 | 3 |   |
| 0.18 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 3 |   |
| 0.19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 3 |   |
| Crest 541.33: years the shrub edge is under water more than 14 days. Red = more than 2. |   |   |   |   |   |   |   |   |   |   |
| Seepage (in/day) down, curve number across | 76 | 77 | 78 | 79 | 80 | 81 | 82 | 83 | 84 |   |
| 0.11 | 2 | 2 | 3 | 5 | 5 | 6 | 7 | 7 | 8 |   |
| 0.12 | 2 | 2 | 3 | 4 | 5 | 6 | 6 | 7 | 7 |   |

… (7 more rows in the original file)

**Sheet: Water balance**

| Water balance, 2016 to 2025 (ac-ft) |   |   |   |   |   |
|---|---|---|---|---|---|
| Shows where the water goes in each run and checks that nothing is lost in the arithmetic. |   |   |   |   |   |
| Item | 540.50 ft | 540.67 ft | 540.92 ft | 541.33 ft | 540.75 ft |
| Storage at start | 1.385 | 1.385 | 1.385 | 1.385 | 1.385 |
| Rain on the pool | 37.6957 | 41.6723 | 46.7164 | 52.708 | 43.3492 |
| Runoff into the pool | 60.8896 | 60.5697 | 60.1898 | 59.7708 | 60.439 |
| ET from the pool | -32.4848 | -35.9856 | -40.5385 | -46.2375 | -37.5089 |
| Seepage | -43.7765 | -48.4817 | -54.6753 | -61.7256 | -50.54 |
| Outflow over the boards | -22.5532 | -17.6772 | -11.3578 | -4.1454 | -15.4745 |
| Losses not met because the pool was dry | 0.0628 | 0.0527 | 0.0369 | 0.0187 | 0.0473 |
| Storage at end | 1.2185 | 1.5352 | 1.7566 | 1.774 | 1.6971 |
| Error (should be 0.000) | 0 | 0 | 0 | 0 | 0 |

**Sheet: Climate**

| Daily climate, station DFT-1, 2016 to 2025 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns B to D are the record as received. T (trace) is used as zero. Orange rows: temperature missing (M, 9 days), filled on a straight line between the days on each side. |   |   |   |   |   |   |   |   |   |   |   |   |
| ET is Hargreaves-Samani with FAO-56 extraterrestrial radiation. Runoff is the NRCS curve number equation, Ia = 0.2 S, applied to each day's rain. |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Rain, record (in) | Tmax, record (F) | Tmin, record (F) | Rain used (in) | Tmax used (F) | Tmin used (F) | Solar declination (rad) | Sunset hour angle (rad) | Ra (mm/day water) | ET (in/day) | Runoff depth (in) | Growing season (1 = yes) |
| 2016-01-01 | 0 | 39 | 19 | 0 | 39 | 19 | -0.401 | 1.2177 | 5.8458 | 0.0285 | 0 | 0 |
| 2016-01-02 | 0 | 47 | 28 | 0 | 47 | 28 | -0.3996 | 1.2192 | 5.8685 | 0.036 | 0 | 0 |
| 2016-01-03 | 0.12 | 38 | 21 | 0.12 | 38 | 21 | -0.398 | 1.2208 | 5.8929 | 0.0269 | 0 | 0 |
| 2016-01-04 | 0.32 | 38 | 24 | 0.32 | 38 | 24 | -0.3963 | 1.2225 | 5.9192 | 0.0258 | 0 | 0 |
| 2016-01-05 | 0.01 | 32 | 20 | 0.01 | 32 | 20 | -0.3945 | 1.2243 | 5.9472 | 0.0201 | 0 | 0 |
| 2016-01-06 | 0.03 | 22 | 13 | 0.03 | 22 | 13 | -0.3926 | 1.2263 | 5.9771 | 0.0118 | 0 | 0 |
| 2016-01-07 | 0.05 | 41 | 24 | 0.05 | 41 | 24 | -0.3906 | 1.2283 | 6.0088 | 0.0302 | 0 | 0 |
| 2016-01-08 | 0 | 42 | 24 | 0 | 42 | 24 | -0.3884 | 1.2305 | 6.0422 | 0.0318 | 0 | 0 |
| 2016-01-09 | 1.32 | 38 | 27 | 1.32 | 38 | 27 | -0.3862 | 1.2328 | 6.0774 | 0.0246 | 0.2025 | 0 |
| 2016-01-10 | 0.01 | 39 | 23 | 0.01 | 39 | 23 | -0.3838 | 1.2352 | 6.1144 | 0.0285 | 0 | 0 |
| 2016-01-11 | 0.07 | 47 | 37 | 0.07 | 47 | 37 | -0.3813 | 1.2377 | 6.1532 | 0.0307 | 0 | 0 |
| 2016-01-12 | 0 | 43 | 19 | 0 | 43 | 19 | -0.3787 | 1.2403 | 6.1937 | 0.0353 | 0 | 0 |
| 2016-01-13 | 0 | 35 | 18 | 0 | 35 | 18 | -0.376 | 1.243 | 6.2359 | 0.0256 | 0 | 0 |
| 2016-01-14 | 0 | 26 | 12 | 0 | 26 | 12 | -0.3732 | 1.2458 | 6.2799 | 0.0168 | 0 | 0 |
| 2016-01-15 | 0.19 | 20 | 10 | 0.19 | 20 | 10 | -0.3702 | 1.2487 | 6.3256 | 0.0113 | 0 | 0 |
| 2016-01-16 | 0.03 | 37 | 27 | 0.03 | 37 | 27 | -0.3672 | 1.2517 | 6.373 | 0.0242 | 0 | 0 |
| 2016-01-17 | 0 | 48 | 29 | 0 | 48 | 29 | -0.364 | 1.2548 | 6.4221 | 0.0405 | 0 | 0 |
| 2016-01-18 | 0 | 45 | 26 | 0 | 45 | 26 | -0.3607 | 1.258 | 6.4729 | 0.0376 | 0 | 0 |
| 2016-01-19 | 0 | 47 | 28 | 0 | 47 | 28 | -0.3574 | 1.2613 | 6.5253 | 0.04 | 0 | 0 |
| 2016-01-20 | 0 | 43 | 24 | 0 | 43 | 24 | -0.3539 | 1.2647 | 6.5794 | 0.0361 | 0 | 0 |
| 2016-01-21 | 0 | 31 | 12 | 0 | 31 | 12 | -0.3503 | 1.2682 | 6.6351 | 0.0234 | 0 | 0 |
| 2016-01-22 | 0 | 35 | 16 | 0 | 35 | 16 | -0.3466 | 1.2718 | 6.6925 | 0.0279 | 0 | 0 |
| 2016-01-23 | 0 | 32 | 14 | 0 | 32 | 14 | -0.3428 | 1.2754 | 6.7514 | 0.0247 | 0 | 0 |
| 2016-01-24 | 0 | 29 | 16 | 0 | 29 | 16 | -0.339 | 1.2791 | 6.8119 | 0.0208 | 0 | 0 |
| 2016-01-25 | 0 | 29 | 8 | 0 | 29 | 8 | -0.335 | 1.2829 | 6.874 | 0.0219 | 0 | 0 |
| 2016-01-26 | 0 | 17 | 8 | 0 | 17 | 8 | -0.3309 | 1.2868 | 6.9377 | 0.0098 | 0 | 0 |
| 2016-01-27 | 0.37 | 17 | 8 | 0.37 | 17 | 8 | -0.3267 | 1.2908 | 7.0028 | 0.0099 | 0 | 0 |
| 2016-01-28 | 0 | 42 | 18 | 0 | 42 | 18 | -0.3224 | 1.2949 | 7.0695 | 0.039 | 0 | 0 |
| 2016-01-29 | T | 37 | 18 | 0 | 37 | 18 | -0.318 | 1.299 | 7.1377 | 0.0321 | 0 | 0 |
| 2016-01-30 | 0 | 29 | 13 | 0 | 29 | 13 | -0.3136 | 1.3032 | 7.2073 | 0.0227 | 0 | 0 |
| 2016-01-31 | 0 | 28 | 12 | 0 | 28 | 12 | -0.309 | 1.3074 | 7.2784 | 0.0219 | 0 | 0 |
| 2016-02-01 | T | 40 | 18 | 0 | 40 | 18 | -0.3043 | 1.3117 | 7.3508 | 0.0375 | 0 | 0 |
| 2016-02-02 | 0 | 41 | 21 | 0 | 41 | 21 | -0.2996 | 1.3161 | 7.4247 | 0.0386 | 0 | 0 |
| 2016-02-03 | 0.17 | 26 | 18 | 0.17 | 26 | 18 | -0.2947 | 1.3206 | 7.5 | 0.0175 | 0 | 0 |
| 2016-02-04 | 0 | 40 | 23 | 0 | 40 | 23 | -0.2898 | 1.3251 | 7.5765 | 0.0369 | 0 | 0 |
| 2016-02-05 | 0 | 45 | 20 | 0 | 45 | 20 | -0.2848 | 1.3297 | 7.6544 | 0.0467 | 0 | 0 |
| 2016-02-06 | 0 | 55 | 32 | 0 | 55 | 32 | -0.2797 | 1.3343 | 7.7336 | 0.0606 | 0 | 0 |
| 2016-02-07 | 0 | 45 | 25 | 0 | 45 | 25 | -0.2745 | 1.339 | 7.8141 | 0.0459 | 0 | 0 |
| 2016-02-08 | 0.07 | 30 | 17 | 0.07 | 30 | 17 | -0.2693 | 1.3438 | 7.8957 | 0.0251 | 0 | 0 |
| 2016-02-09 | 0.02 | 32 | 21 | 0.02 | 32 | 21 | -0.2639 | 1.3486 | 7.9786 | 0.0263 | 0 | 0 |
| 2016-02-10 | 0.28 | 28 | 19 | 0.28 | 28 | 19 | -0.2585 | 1.3534 | 8.0627 | 0.0213 | 0 | 0 |
| 2016-02-11 | 0 | 34 | 10 | 0 | 34 | 10 | -0.253 | 1.3583 | 8.1478 | 0.033 | 0 | 0 |
| 2016-02-12 | 0 | 39 | 16 | 0 | 39 | 16 | -0.2475 | 1.3633 | 8.2341 | 0.0408 | 0 | 0 |
| 2016-02-13 | 0.15 | 43 | 28 | 0.15 | 43 | 28 | -0.2418 | 1.3683 | 8.3215 | 0.0429 | 0 | 0 |
| 2016-02-14 | 0 | 35 | 19 | 0 | 35 | 19 | -0.2361 | 1.3733 | 8.4099 | 0.0341 | 0 | 0 |
| 2016-02-15 | 0 | 37 | 18 | 0 | 37 | 18 | -0.2303 | 1.3784 | 8.4994 | 0.0383 | 0 | 0 |
| 2016-02-16 | 0 | 44 | 24 | 0 | 44 | 24 | -0.2245 | 1.3835 | 8.5898 | 0.049 | 0 | 0 |
| 2016-02-17 | 0.06 | 44 | 26 | 0.06 | 44 | 26 | -0.2185 | 1.3887 | 8.6811 | 0.0484 | 0 | 0 |
| 2016-02-18 | 0.07 | 43 | 27 | 0.07 | 43 | 27 | -0.2126 | 1.3939 | 8.7734 | 0.0461 | 0 | 0 |
| 2016-02-19 | 0.05 | 43 | 32 | 0.05 | 43 | 32 | -0.2065 | 1.3991 | 8.8665 | 0.0414 | 0 | 0 |
| 2016-02-20 | 0.19 | 36 | 21 | 0.19 | 36 | 21 | -0.2004 | 1.4044 | 8.9605 | 0.0371 | 0 | 0 |
| 2016-02-21 | 0.01 | 37 | 22 | 0.01 | 37 | 22 | -0.1942 | 1.4097 | 9.0553 | 0.0388 | 0 | 0 |
| 2016-02-22 | 0.14 | 34 | 17 | 0.14 | 34 | 17 | -0.188 | 1.415 | 9.1508 | 0.0361 | 0 | 0 |
| 2016-02-23 | 0.87 | 36 | 20 | 0.87 | 36 | 20 | -0.1817 | 1.4204 | 9.2471 | 0.0389 | 0.0477 | 0 |
| 2016-02-24 | 0.08 | 38 | 24 | 0.08 | 38 | 24 | -0.1754 | 1.4258 | 9.344 | 0.0407 | 0 | 0 |
| 2016-02-25 | 0.04 | 38 | 23 | 0.04 | 38 | 23 | -0.169 | 1.4312 | 9.4416 | 0.0419 | 0 | 0 |

… (3,597 more rows in the original file)

**Sheet: Rating**

| Stage, area, storage and outflow |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Left: as-built survey table. Right: the same table every 0.01 ft. Area is linear between surveyed stages; storage is by average end area. |   |   |   |   |   |   |   |   |   |   |   |   |
| The last six columns are storage plus one full day of outflow at that stage. The daily step finds the end-of-day stage in them. 1 cfs for a day = 1.9835 ac-ft. |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | Crest (ft) &gt; | 540.5 | 540.67 | 540.92 | 541.33 | 540.75 | 540.5 |
| Stage (ft) | Area (ac) | Storage (ac-ft) | Stage (ft) | Survey row | Area (ac) | Storage (ac-ft) | Run A | Run B | Run C | Run D | Run E | 2025 calibration |
| 538.5 | 0.06 | 0 | 538.5 | 1 | 0.06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 539 | 0.24 | 0.075 | 538.51 | 1 | 0.0636 | 0.0006 | 0.0006 | 0.0006 | 0.0006 | 0.0006 | 0.0006 | 0.0006 |
| 539.5 | 0.52 | 0.265 | 538.52 | 1 | 0.0672 | 0.0013 | 0.0013 | 0.0013 | 0.0013 | 0.0013 | 0.0013 | 0.0013 |
| 540 | 1.05 | 0.657 | 538.53 | 1 | 0.0708 | 0.002 | 0.002 | 0.002 | 0.002 | 0.002 | 0.002 | 0.002 |
| 540.5 | 1.86 | 1.385 | 538.54 | 1 | 0.0744 | 0.0027 | 0.0027 | 0.0027 | 0.0027 | 0.0027 | 0.0027 | 0.0027 |
| 541 | 2.74 | 2.535 | 538.55 | 1 | 0.078 | 0.0034 | 0.0034 | 0.0034 | 0.0034 | 0.0034 | 0.0034 | 0.0034 |
| 541.5 | 3.48 | 4.09 | 538.56 | 1 | 0.0816 | 0.0042 | 0.0042 | 0.0042 | 0.0042 | 0.0042 | 0.0042 | 0.0042 |
| 542 | 4.02 | 5.965 | 538.57 | 1 | 0.0852 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 | 0.0051 |
| 542.5 | 4.38 | 8.065 | 538.58 | 1 | 0.0888 | 0.006 | 0.006 | 0.006 | 0.006 | 0.006 | 0.006 | 0.006 |
| 543 | 4.65 | 10.322 | 538.59 | 1 | 0.0924 | 0.0069 | 0.0069 | 0.0069 | 0.0069 | 0.0069 | 0.0069 | 0.0069 |
|   |   |   | 538.6 | 1 | 0.096 | 0.0078 | 0.0078 | 0.0078 | 0.0078 | 0.0078 | 0.0078 | 0.0078 |
|   |   |   | 538.61 | 1 | 0.0996 | 0.0088 | 0.0088 | 0.0088 | 0.0088 | 0.0088 | 0.0088 | 0.0088 |
|   |   |   | 538.62 | 1 | 0.1032 | 0.0098 | 0.0098 | 0.0098 | 0.0098 | 0.0098 | 0.0098 | 0.0098 |
|   |   |   | 538.63 | 1 | 0.1068 | 0.0108 | 0.0108 | 0.0108 | 0.0108 | 0.0108 | 0.0108 | 0.0108 |
|   |   |   | 538.64 | 1 | 0.1104 | 0.0119 | 0.0119 | 0.0119 | 0.0119 | 0.0119 | 0.0119 | 0.0119 |
|   |   |   | 538.65 | 1 | 0.114 | 0.013 | 0.013 | 0.013 | 0.013 | 0.013 | 0.013 | 0.013 |
|   |   |   | 538.66 | 1 | 0.1176 | 0.0142 | 0.0142 | 0.0142 | 0.0142 | 0.0142 | 0.0142 | 0.0142 |
|   |   |   | 538.67 | 1 | 0.1212 | 0.0154 | 0.0154 | 0.0154 | 0.0154 | 0.0154 | 0.0154 | 0.0154 |
|   |   |   | 538.68 | 1 | 0.1248 | 0.0166 | 0.0166 | 0.0166 | 0.0166 | 0.0166 | 0.0166 | 0.0166 |
|   |   |   | 538.69 | 1 | 0.1284 | 0.0179 | 0.0179 | 0.0179 | 0.0179 | 0.0179 | 0.0179 | 0.0179 |
|   |   |   | 538.7 | 1 | 0.132 | 0.0192 | 0.0192 | 0.0192 | 0.0192 | 0.0192 | 0.0192 | 0.0192 |
|   |   |   | 538.71 | 1 | 0.1356 | 0.0205 | 0.0205 | 0.0205 | 0.0205 | 0.0205 | 0.0205 | 0.0205 |
|   |   |   | 538.72 | 1 | 0.1392 | 0.0219 | 0.0219 | 0.0219 | 0.0219 | 0.0219 | 0.0219 | 0.0219 |
|   |   |   | 538.73 | 1 | 0.1428 | 0.0233 | 0.0233 | 0.0233 | 0.0233 | 0.0233 | 0.0233 | 0.0233 |
|   |   |   | 538.74 | 1 | 0.1464 | 0.0248 | 0.0248 | 0.0248 | 0.0248 | 0.0248 | 0.0248 | 0.0248 |
|   |   |   | 538.75 | 1 | 0.15 | 0.0262 | 0.0262 | 0.0262 | 0.0262 | 0.0262 | 0.0262 | 0.0262 |
|   |   |   | 538.76 | 1 | 0.1536 | 0.0278 | 0.0278 | 0.0278 | 0.0278 | 0.0278 | 0.0278 | 0.0278 |
|   |   |   | 538.77 | 1 | 0.1572 | 0.0293 | 0.0293 | 0.0293 | 0.0293 | 0.0293 | 0.0293 | 0.0293 |
|   |   |   | 538.78 | 1 | 0.1608 | 0.0309 | 0.0309 | 0.0309 | 0.0309 | 0.0309 | 0.0309 | 0.0309 |
|   |   |   | 538.79 | 1 | 0.1644 | 0.0325 | 0.0325 | 0.0325 | 0.0325 | 0.0325 | 0.0325 | 0.0325 |
|   |   |   | 538.8 | 1 | 0.168 | 0.0342 | 0.0342 | 0.0342 | 0.0342 | 0.0342 | 0.0342 | 0.0342 |
|   |   |   | 538.81 | 1 | 0.1716 | 0.0359 | 0.0359 | 0.0359 | 0.0359 | 0.0359 | 0.0359 | 0.0359 |
|   |   |   | 538.82 | 1 | 0.1752 | 0.0376 | 0.0376 | 0.0376 | 0.0376 | 0.0376 | 0.0376 | 0.0376 |
|   |   |   | 538.83 | 1 | 0.1788 | 0.0394 | 0.0394 | 0.0394 | 0.0394 | 0.0394 | 0.0394 | 0.0394 |
|   |   |   | 538.84 | 1 | 0.1824 | 0.0412 | 0.0412 | 0.0412 | 0.0412 | 0.0412 | 0.0412 | 0.0412 |
|   |   |   | 538.85 | 1 | 0.186 | 0.0431 | 0.0431 | 0.0431 | 0.0431 | 0.0431 | 0.0431 | 0.0431 |
|   |   |   | 538.86 | 1 | 0.1896 | 0.0449 | 0.0449 | 0.0449 | 0.0449 | 0.0449 | 0.0449 | 0.0449 |
|   |   |   | 538.87 | 1 | 0.1932 | 0.0468 | 0.0468 | 0.0468 | 0.0468 | 0.0468 | 0.0468 | 0.0468 |
|   |   |   | 538.88 | 1 | 0.1968 | 0.0488 | 0.0488 | 0.0488 | 0.0488 | 0.0488 | 0.0488 | 0.0488 |
|   |   |   | 538.89 | 1 | 0.2004 | 0.0508 | 0.0508 | 0.0508 | 0.0508 | 0.0508 | 0.0508 | 0.0508 |
|   |   |   | 538.9 | 1 | 0.204 | 0.0528 | 0.0528 | 0.0528 | 0.0528 | 0.0528 | 0.0528 | 0.0528 |
|   |   |   | 538.91 | 1 | 0.2076 | 0.0549 | 0.0549 | 0.0549 | 0.0549 | 0.0549 | 0.0549 | 0.0549 |
|   |   |   | 538.92 | 1 | 0.2112 | 0.057 | 0.057 | 0.057 | 0.057 | 0.057 | 0.057 | 0.057 |
|   |   |   | 538.93 | 1 | 0.2148 | 0.0591 | 0.0591 | 0.0591 | 0.0591 | 0.0591 | 0.0591 | 0.0591 |
|   |   |   | 538.94 | 1 | 0.2184 | 0.0612 | 0.0612 | 0.0612 | 0.0612 | 0.0612 | 0.0612 | 0.0612 |
|   |   |   | 538.95 | 1 | 0.222 | 0.0635 | 0.0635 | 0.0635 | 0.0635 | 0.0635 | 0.0635 | 0.0635 |
|   |   |   | 538.96 | 1 | 0.2256 | 0.0657 | 0.0657 | 0.0657 | 0.0657 | 0.0657 | 0.0657 | 0.0657 |
|   |   |   | 538.97 | 1 | 0.2292 | 0.068 | 0.068 | 0.068 | 0.068 | 0.068 | 0.068 | 0.068 |
|   |   |   | 538.98 | 1 | 0.2328 | 0.0703 | 0.0703 | 0.0703 | 0.0703 | 0.0703 | 0.0703 | 0.0703 |
|   |   |   | 538.99 | 1 | 0.2364 | 0.0726 | 0.0726 | 0.0726 | 0.0726 | 0.0726 | 0.0726 | 0.0726 |
|   |   |   | 539 | 2 | 0.24 | 0.075 | 0.075 | 0.075 | 0.075 | 0.075 | 0.075 | 0.075 |
|   |   |   | 539.01 | 2 | 0.2456 | 0.0774 | 0.0774 | 0.0774 | 0.0774 | 0.0774 | 0.0774 | 0.0774 |
|   |   |   | 539.02 | 2 | 0.2512 | 0.0799 | 0.0799 | 0.0799 | 0.0799 | 0.0799 | 0.0799 | 0.0799 |
|   |   |   | 539.03 | 2 | 0.2568 | 0.0825 | 0.0825 | 0.0825 | 0.0825 | 0.0825 | 0.0825 | 0.0825 |
|   |   |   | 539.04 | 2 | 0.2624 | 0.085 | 0.085 | 0.085 | 0.085 | 0.085 | 0.085 | 0.085 |

… (396 more rows in the original file)

**Sheet: Run A**

| Run A: crest 540.50 ft, 2016 to 2025 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each day: yesterday's storage + rain, ET and seepage on the pool + runoff = storage before outflow. The rating table then gives the stage that leaves exactly that much after a day of outflow. |   |   |   |   |   |   |   |   |   |   |   |   |
| Run counts reset outside the growing season. |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Rain less ET and seepage on the pool (ac-ft) | Runoff from the rest of the drainage area (ac-ft) | Storage before outflow (ac-ft) | Rating table row | Fraction to next row | Stage, end of day (ft) | Storage, end of day (ac-ft) | Pool area, end of day (ac) | Outflow over the boards (ac-ft) | Days in a row MW-2 saturated | Days in a row shrub edge under water | Days in a row MW-1 saturated |
| Start |   |   |   | 201 | 0 | 540.5 | 1.385 | 1.86 |   | 0 | 0 | 0 |
| 2016-01-01 | -0.0277 | 0 | 1.3573 | 199 | 0.5291 | 540.485 | 1.3573 | 1.8362 | 0 | 0 | 0 | 0 |
| 2016-01-02 | -0.0285 | 0 | 1.3289 | 197 | 0.9693 | 540.47 | 1.3289 | 1.8109 | 0 | 0 | 0 | 0 |
| 2016-01-03 | -0.0086 | 0 | 1.3203 | 197 | 0.4931 | 540.465 | 1.3203 | 1.8032 | 0 | 0 | 0 | 0 |
| 2016-01-04 | 0.0217 | 0 | 1.342 | 198 | 0.6887 | 540.477 | 1.342 | 1.8226 | 0 | 0 | 0 | 0 |
| 2016-01-05 | -0.0243 | 0 | 1.3176 | 197 | 0.3463 | 540.463 | 1.3176 | 1.8008 | 0 | 0 | 0 | 0 |
| 2016-01-06 | -0.0198 | 0 | 1.2979 | 196 | 0.2427 | 540.452 | 1.2979 | 1.7829 | 0 | 0 | 0 | 0 |
| 2016-01-07 | -0.0193 | 0 | 1.2785 | 195 | 0.1523 | 540.442 | 1.2785 | 1.7653 | 0 | 0 | 0 | 0 |
| 2016-01-08 | -0.0267 | 0 | 1.2518 | 193 | 0.6265 | 540.426 | 1.2518 | 1.7405 | 0 | 0 | 0 | 0 |
| 2016-01-09 | 0.1661 | 0.3014 | 1.7193 | 207 | 0.7432 | 540.567 | 1.5144 | 1.9787 | 0.2049 | 0 | 0 | 0 |
| 2016-01-10 | -0.0278 | 0 | 1.4867 | 203 | 0.6652 | 540.527 | 1.4352 | 1.9069 | 0.0514 | 0 | 0 | 0 |
| 2016-01-11 | -0.0176 | 0 | 1.4176 | 202 | 0.0562 | 540.511 | 1.4047 | 1.8786 | 0.0129 | 0 | 0 | 0 |
| 2016-01-12 | -0.029 | 0 | 1.3757 | 200 | 0.513 | 540.495 | 1.3757 | 1.8521 | 0 | 0 | 0 | 0 |
| 2016-01-13 | -0.0271 | 0 | 1.3486 | 199 | 0.0552 | 540.481 | 1.3486 | 1.8285 | 0 | 0 | 0 | 0 |
| 2016-01-14 | -0.0254 | 0 | 1.3232 | 197 | 0.6559 | 540.467 | 1.3232 | 1.8058 | 0 | 0 | 0 | 0 |
| 2016-01-15 | 0.0043 | 0 | 1.3275 | 197 | 0.8956 | 540.469 | 1.3275 | 1.8097 | 0 | 0 | 0 | 0 |
| 2016-01-16 | -0.0217 | 0 | 1.3058 | 196 | 0.6867 | 540.457 | 1.3058 | 1.7901 | 0 | 0 | 0 | 0 |
| 2016-01-17 | -0.0284 | 0 | 1.2774 | 195 | 0.0887 | 540.441 | 1.2774 | 1.7642 | 0 | 0 | 0 | 0 |
| 2016-01-18 | -0.0276 | 0 | 1.2498 | 193 | 0.5132 | 540.425 | 1.2498 | 1.7387 | 0 | 0 | 0 | 0 |
| 2016-01-19 | -0.0275 | 0 | 1.2223 | 191 | 0.9185 | 540.409 | 1.2223 | 1.7129 | 0 | 0 | 0 | 0 |
| 2016-01-20 | -0.0266 | 0 | 1.1957 | 190 | 0.3557 | 540.394 | 1.1957 | 1.6876 | 0 | 0 | 0 | 0 |
| 2016-01-21 | -0.0244 | 0 | 1.1713 | 188 | 0.9016 | 540.379 | 1.1713 | 1.664 | 0 | 0 | 0 | 0 |
| 2016-01-22 | -0.0247 | 0 | 1.1467 | 187 | 0.4071 | 540.364 | 1.1467 | 1.6398 | 0 | 0 | 0 | 0 |
| 2016-01-23 | -0.0239 | 0 | 1.1228 | 185 | 0.9412 | 540.349 | 1.1228 | 1.616 | 0 | 0 | 0 | 0 |
| 2016-01-24 | -0.023 | 0 | 1.0998 | 184 | 0.507 | 540.335 | 1.0998 | 1.5928 | 0 | 0 | 0 | 0 |
| 2016-01-25 | -0.0228 | 0 | 1.077 | 183 | 0.0649 | 540.321 | 1.077 | 1.5695 | 0 | 0 | 0 | 0 |
| 2016-01-26 | -0.0209 | 0 | 1.0561 | 181 | 0.7233 | 540.307 | 1.0561 | 1.5477 | 0 | 0 | 0 | 0 |
| 2016-01-27 | 0.0271 | 0 | 1.0832 | 183 | 0.4583 | 540.325 | 1.0832 | 1.5758 | 0 | 0 | 0 | 0 |
| 2016-01-28 | -0.0248 | 0 | 1.0583 | 181 | 0.871 | 540.309 | 1.0583 | 1.5501 | 0 | 0 | 0 | 0 |
| 2016-01-29 | -0.0235 | 0 | 1.0348 | 180 | 0.3404 | 540.293 | 1.0348 | 1.5253 | 0 | 0 | 0 | 0 |
| 2016-01-30 | -0.022 | 0 | 1.0129 | 178 | 0.8904 | 540.279 | 1.0129 | 1.5018 | 0 | 0 | 0 | 0 |
| 2016-01-31 | -0.0215 | 0 | 0.9914 | 177 | 0.446 | 540.264 | 0.9914 | 1.4784 | 0 | 0 | 0 | 0 |
| 2016-02-01 | -0.0231 | 0 | 0.9682 | 175 | 0.8703 | 540.249 | 0.9682 | 1.4529 | 0 | 0 | 0 | 0 |
| 2016-02-02 | -0.0228 | 0 | 0.9454 | 174 | 0.2837 | 540.233 | 0.9454 | 1.4272 | 0 | 0 | 0 | 0 |
| 2016-02-03 | 0.0003 | 0 | 0.9457 | 174 | 0.3042 | 540.233 | 0.9457 | 1.4275 | 0 | 0 | 0 | 0 |
| 2016-02-04 | -0.0222 | 0 | 0.9235 | 172 | 0.7324 | 540.217 | 0.9235 | 1.4021 | 0 | 0 | 0 | 0 |
| 2016-02-05 | -0.023 | 0 | 0.9005 | 171 | 0.0782 | 540.201 | 0.9005 | 1.3753 | 0 | 0 | 0 | 0 |
| 2016-02-06 | -0.0241 | 0 | 0.8764 | 169 | 0.3043 | 540.183 | 0.8764 | 1.3465 | 0 | 0 | 0 | 0 |
| 2016-02-07 | -0.022 | 0 | 0.8544 | 167 | 0.6552 | 540.167 | 0.8544 | 1.3198 | 0 | 0 | 0 | 0 |
| 2016-02-08 | -0.0116 | 0 | 0.8428 | 166 | 0.7747 | 540.158 | 0.8428 | 1.3055 | 0 | 0 | 0 | 0 |
| 2016-02-09 | -0.017 | 0 | 0.8258 | 165 | 0.4607 | 540.145 | 0.8258 | 1.2843 | 0 | 0 | 0 | 0 |
| 2016-02-10 | 0.0116 | 0 | 0.8374 | 166 | 0.3612 | 540.154 | 0.8374 | 1.2989 | 0 | 0 | 0 | 0 |
| 2016-02-11 | -0.0198 | 0 | 0.8176 | 164 | 0.822 | 540.138 | 0.8176 | 1.2739 | 0 | 0 | 0 | 0 |
| 2016-02-12 | -0.0203 | 0 | 0.7974 | 163 | 0.2156 | 540.122 | 0.7974 | 1.2479 | 0 | 0 | 0 | 0 |
| 2016-02-13 | -0.0045 | 0 | 0.7929 | 162 | 0.8572 | 540.119 | 0.7929 | 1.2421 | 0 | 0 | 0 | 0 |
| 2016-02-14 | -0.0191 | 0 | 0.7738 | 161 | 0.3067 | 540.103 | 0.7738 | 1.217 | 0 | 0 | 0 | 0 |
| 2016-02-15 | -0.0191 | 0 | 0.7548 | 159 | 0.7213 | 540.087 | 0.7548 | 1.1913 | 0 | 0 | 0 | 0 |
| 2016-02-16 | -0.0198 | 0 | 0.735 | 158 | 0.0446 | 540.07 | 0.735 | 1.1641 | 0 | 0 | 0 | 0 |
| 2016-02-17 | -0.0134 | 0 | 0.7216 | 156 | 0.8815 | 540.059 | 0.7216 | 1.1453 | 0 | 0 | 0 | 0 |
| 2016-02-18 | -0.012 | 0 | 0.7095 | 155 | 0.8224 | 540.048 | 0.7095 | 1.1281 | 0 | 0 | 0 | 0 |
| 2016-02-19 | -0.0133 | 0 | 0.6962 | 154 | 0.6334 | 540.036 | 0.6962 | 1.1089 | 0 | 0 | 0 | 0 |
| 2016-02-20 | 0.0003 | 0 | 0.6965 | 154 | 0.6572 | 540.037 | 0.6965 | 1.1092 | 0 | 0 | 0 | 0 |
| 2016-02-21 | -0.0165 | 0 | 0.68 | 153 | 0.151 | 540.021 | 0.68 | 1.0848 | 0 | 0 | 0 | 0 |
| 2016-02-22 | -0.0042 | 0 | 0.6758 | 152 | 0.7651 | 540.018 | 0.6758 | 1.0786 | 0 | 0 | 0 | 0 |
| 2016-02-23 | 0.0612 | 0.0736 | 0.8106 | 164 | 0.2723 | 540.133 | 0.8106 | 1.265 | 0 | 0 | 0 | 0 |
| 2016-02-24 | -0.0117 | 0 | 0.799 | 163 | 0.3442 | 540.123 | 0.799 | 1.25 | 0 | 0 | 0 | 0 |

… (3,598 more rows in the original file)

**Sheet: Run B**

| Run B: crest 540.67 ft, 2016 to 2025 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each day: yesterday's storage + rain, ET and seepage on the pool + runoff = storage before outflow. The rating table then gives the stage that leaves exactly that much after a day of outflow. |   |   |   |   |   |   |   |   |   |   |   |   |
| Run counts reset outside the growing season. |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Rain less ET and seepage on the pool (ac-ft) | Runoff from the rest of the drainage area (ac-ft) | Storage before outflow (ac-ft) | Rating table row | Fraction to next row | Stage, end of day (ft) | Storage, end of day (ac-ft) | Pool area, end of day (ac) | Outflow over the boards (ac-ft) | Days in a row MW-2 saturated | Days in a row shrub edge under water | Days in a row MW-1 saturated |
| Start |   |   |   | 201 | 0 | 540.5 | 1.385 | 1.86 |   | 0 | 0 | 0 |
| 2016-01-01 | -0.0277 | 0 | 1.3573 | 199 | 0.5291 | 540.485 | 1.3573 | 1.8362 | 0 | 0 | 0 | 0 |
| 2016-01-02 | -0.0285 | 0 | 1.3289 | 197 | 0.9693 | 540.47 | 1.3289 | 1.8109 | 0 | 0 | 0 | 0 |
| 2016-01-03 | -0.0086 | 0 | 1.3203 | 197 | 0.4931 | 540.465 | 1.3203 | 1.8032 | 0 | 0 | 0 | 0 |
| 2016-01-04 | 0.0217 | 0 | 1.342 | 198 | 0.6887 | 540.477 | 1.342 | 1.8226 | 0 | 0 | 0 | 0 |
| 2016-01-05 | -0.0243 | 0 | 1.3176 | 197 | 0.3463 | 540.463 | 1.3176 | 1.8008 | 0 | 0 | 0 | 0 |
| 2016-01-06 | -0.0198 | 0 | 1.2979 | 196 | 0.2427 | 540.452 | 1.2979 | 1.7829 | 0 | 0 | 0 | 0 |
| 2016-01-07 | -0.0193 | 0 | 1.2785 | 195 | 0.1523 | 540.442 | 1.2785 | 1.7653 | 0 | 0 | 0 | 0 |
| 2016-01-08 | -0.0267 | 0 | 1.2518 | 193 | 0.6265 | 540.426 | 1.2518 | 1.7405 | 0 | 0 | 0 | 0 |
| 2016-01-09 | 0.1661 | 0.3014 | 1.7193 | 217 | 0.6607 | 540.667 | 1.7193 | 2.1532 | 0 | 0 | 0 | 0 |
| 2016-01-10 | -0.0302 | 0 | 1.6891 | 216 | 0.2488 | 540.653 | 1.6891 | 2.1284 | 0 | 0 | 0 | 0 |
| 2016-01-11 | -0.0196 | 0 | 1.6695 | 215 | 0.3229 | 540.643 | 1.6695 | 2.1121 | 0 | 0 | 0 | 0 |
| 2016-01-12 | -0.0326 | 0 | 1.6369 | 213 | 0.7687 | 540.628 | 1.6369 | 2.0847 | 0 | 0 | 0 | 0 |
| 2016-01-13 | -0.0305 | 0 | 1.6064 | 212 | 0.2962 | 540.613 | 1.6064 | 2.0588 | 0 | 0 | 0 | 0 |
| 2016-01-14 | -0.0286 | 0 | 1.5777 | 210 | 0.8985 | 540.599 | 1.5777 | 2.0342 | 0 | 0 | 0 | 0 |
| 2016-01-15 | 0.0049 | 0 | 1.5826 | 211 | 0.1375 | 540.601 | 1.5826 | 2.0384 | 0 | 0 | 0 | 0 |
| 2016-01-16 | -0.0245 | 0 | 1.5581 | 209 | 0.9297 | 540.589 | 1.5581 | 2.0172 | 0 | 0 | 0 | 0 |
| 2016-01-17 | -0.032 | 0 | 1.5261 | 208 | 0.3307 | 540.573 | 1.5261 | 1.989 | 0 | 0 | 0 | 0 |
| 2016-01-18 | -0.0311 | 0 | 1.495 | 206 | 0.7566 | 540.558 | 1.495 | 1.9613 | 0 | 0 | 0 | 0 |
| 2016-01-19 | -0.0311 | 0 | 1.4639 | 205 | 0.1618 | 540.542 | 1.4639 | 1.9332 | 0 | 0 | 0 | 0 |
| 2016-01-20 | -0.03 | 0 | 1.434 | 203 | 0.5996 | 540.526 | 1.434 | 1.9058 | 0 | 0 | 0 | 0 |
| 2016-01-21 | -0.0275 | 0 | 1.4064 | 202 | 0.1457 | 540.511 | 1.4064 | 1.8802 | 0 | 0 | 0 | 0 |
| 2016-01-22 | -0.0279 | 0 | 1.3786 | 200 | 0.6613 | 540.497 | 1.3786 | 1.8545 | 0 | 0 | 0 | 0 |
| 2016-01-23 | -0.027 | 0 | 1.3516 | 199 | 0.214 | 540.482 | 1.3516 | 1.8311 | 0 | 0 | 0 | 0 |
| 2016-01-24 | -0.0261 | 0 | 1.3255 | 197 | 0.7819 | 540.468 | 1.3255 | 1.8079 | 0 | 0 | 0 | 0 |
| 2016-01-25 | -0.0259 | 0 | 1.2996 | 196 | 0.3399 | 540.453 | 1.2996 | 1.7845 | 0 | 0 | 0 | 0 |
| 2016-01-26 | -0.0238 | 0 | 1.2758 | 195 | 0.0012 | 540.44 | 1.2758 | 1.7628 | 0 | 0 | 0 | 0 |
| 2016-01-27 | 0.0309 | 0 | 1.3067 | 196 | 0.7375 | 540.457 | 1.3067 | 1.7909 | 0 | 0 | 0 | 0 |
| 2016-01-28 | -0.0282 | 0 | 1.2785 | 195 | 0.1513 | 540.442 | 1.2785 | 1.7653 | 0 | 0 | 0 | 0 |
| 2016-01-29 | -0.0268 | 0 | 1.2517 | 193 | 0.6224 | 540.426 | 1.2517 | 1.7405 | 0 | 0 | 0 | 0 |
| 2016-01-30 | -0.0251 | 0 | 1.2266 | 192 | 0.1735 | 540.412 | 1.2266 | 1.717 | 0 | 0 | 0 | 0 |
| 2016-01-31 | -0.0246 | 0 | 1.2021 | 190 | 0.7311 | 540.397 | 1.2021 | 1.6936 | 0 | 0 | 0 | 0 |
| 2016-02-01 | -0.0265 | 0 | 1.1756 | 189 | 0.1567 | 540.382 | 1.1756 | 1.6681 | 0 | 0 | 0 | 0 |
| 2016-02-02 | -0.0262 | 0 | 1.1494 | 187 | 0.5719 | 540.366 | 1.1494 | 1.6425 | 0 | 0 | 0 | 0 |
| 2016-02-03 | 0.0003 | 0 | 1.1497 | 187 | 0.5925 | 540.366 | 1.1497 | 1.6428 | 0 | 0 | 0 | 0 |
| 2016-02-04 | -0.0256 | 0 | 1.1241 | 186 | 0.0236 | 540.35 | 1.1241 | 1.6174 | 0 | 0 | 0 | 0 |
| 2016-02-05 | -0.0265 | 0 | 1.0976 | 184 | 0.3697 | 540.334 | 1.0976 | 1.5906 | 0 | 0 | 0 | 0 |
| 2016-02-06 | -0.0279 | 0 | 1.0697 | 182 | 0.5991 | 540.316 | 1.0697 | 1.5619 | 0 | 0 | 0 | 0 |
| 2016-02-07 | -0.0255 | 0 | 1.0442 | 180 | 0.9535 | 540.299 | 1.0442 | 1.5352 | 0 | 0 | 0 | 0 |
| 2016-02-08 | -0.0134 | 0 | 1.0307 | 180 | 0.0732 | 540.291 | 1.0307 | 1.521 | 0 | 0 | 0 | 0 |
| 2016-02-09 | -0.0198 | 0 | 1.0109 | 178 | 0.7606 | 540.278 | 1.0109 | 1.4997 | 0 | 0 | 0 | 0 |
| 2016-02-10 | 0.0136 | 0 | 1.0245 | 179 | 0.6615 | 540.287 | 1.0245 | 1.5143 | 0 | 0 | 0 | 0 |
| 2016-02-11 | -0.0231 | 0 | 1.0014 | 178 | 0.1245 | 540.271 | 1.0014 | 1.4894 | 0 | 0 | 0 | 0 |
| 2016-02-12 | -0.0237 | 0 | 0.9777 | 176 | 0.52 | 540.255 | 0.9777 | 1.4634 | 0 | 0 | 0 | 0 |
| 2016-02-13 | -0.0052 | 0 | 0.9725 | 176 | 0.162 | 540.252 | 0.9725 | 1.4576 | 0 | 0 | 0 | 0 |
| 2016-02-14 | -0.0224 | 0 | 0.9501 | 174 | 0.6139 | 540.236 | 0.9501 | 1.4325 | 0 | 0 | 0 | 0 |
| 2016-02-15 | -0.0225 | 0 | 0.9277 | 173 | 0.0321 | 540.22 | 0.9277 | 1.4069 | 0 | 0 | 0 | 0 |
| 2016-02-16 | -0.0233 | 0 | 0.9043 | 171 | 0.3562 | 540.204 | 0.9043 | 1.3798 | 0 | 0 | 0 | 0 |
| 2016-02-17 | -0.0159 | 0 | 0.8884 | 170 | 0.1954 | 540.192 | 0.8884 | 1.361 | 0 | 0 | 0 | 0 |
| 2016-02-18 | -0.0143 | 0 | 0.8741 | 169 | 0.1381 | 540.181 | 0.8741 | 1.3438 | 0 | 0 | 0 | 0 |
| 2016-02-19 | -0.0158 | 0 | 0.8583 | 167 | 0.9518 | 540.169 | 0.8583 | 1.3246 | 0 | 0 | 0 | 0 |
| 2016-02-20 | 0.0003 | 0 | 0.8586 | 167 | 0.9758 | 540.17 | 0.8586 | 1.325 | 0 | 0 | 0 | 0 |
| 2016-02-21 | -0.0197 | 0 | 0.8388 | 166 | 0.4701 | 540.155 | 0.8388 | 1.3006 | 0 | 0 | 0 | 0 |
| 2016-02-22 | -0.005 | 0 | 0.8338 | 166 | 0.0859 | 540.151 | 0.8338 | 1.2944 | 0 | 0 | 0 | 0 |
| 2016-02-23 | 0.0735 | 0.0728 | 0.9801 | 176 | 0.6801 | 540.257 | 0.9801 | 1.466 | 0 | 0 | 0 | 0 |
| 2016-02-24 | -0.0135 | 0 | 0.9666 | 175 | 0.7531 | 540.247 | 0.9666 | 1.451 | 0 | 0 | 0 | 0 |

… (3,598 more rows in the original file)

**Sheet: Run C**

| Run C: crest 540.92 ft, 2016 to 2025 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each day: yesterday's storage + rain, ET and seepage on the pool + runoff = storage before outflow. The rating table then gives the stage that leaves exactly that much after a day of outflow. |   |   |   |   |   |   |   |   |   |   |   |   |
| Run counts reset outside the growing season. |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Rain less ET and seepage on the pool (ac-ft) | Runoff from the rest of the drainage area (ac-ft) | Storage before outflow (ac-ft) | Rating table row | Fraction to next row | Stage, end of day (ft) | Storage, end of day (ac-ft) | Pool area, end of day (ac) | Outflow over the boards (ac-ft) | Days in a row MW-2 saturated | Days in a row shrub edge under water | Days in a row MW-1 saturated |
| Start |   |   |   | 201 | 0 | 540.5 | 1.385 | 1.86 |   | 0 | 0 | 0 |
| 2016-01-01 | -0.0277 | 0 | 1.3573 | 199 | 0.5291 | 540.485 | 1.3573 | 1.8362 | 0 | 0 | 0 | 0 |
| 2016-01-02 | -0.0285 | 0 | 1.3289 | 197 | 0.9693 | 540.47 | 1.3289 | 1.8109 | 0 | 0 | 0 | 0 |
| 2016-01-03 | -0.0086 | 0 | 1.3203 | 197 | 0.4931 | 540.465 | 1.3203 | 1.8032 | 0 | 0 | 0 | 0 |
| 2016-01-04 | 0.0217 | 0 | 1.342 | 198 | 0.6887 | 540.477 | 1.342 | 1.8226 | 0 | 0 | 0 | 0 |
| 2016-01-05 | -0.0243 | 0 | 1.3176 | 197 | 0.3463 | 540.463 | 1.3176 | 1.8008 | 0 | 0 | 0 | 0 |
| 2016-01-06 | -0.0198 | 0 | 1.2979 | 196 | 0.2427 | 540.452 | 1.2979 | 1.7829 | 0 | 0 | 0 | 0 |
| 2016-01-07 | -0.0193 | 0 | 1.2785 | 195 | 0.1523 | 540.442 | 1.2785 | 1.7653 | 0 | 0 | 0 | 0 |
| 2016-01-08 | -0.0267 | 0 | 1.2518 | 193 | 0.6265 | 540.426 | 1.2518 | 1.7405 | 0 | 0 | 0 | 0 |
| 2016-01-09 | 0.1661 | 0.3014 | 1.7193 | 217 | 0.6607 | 540.667 | 1.7193 | 2.1532 | 0 | 0 | 0 | 0 |
| 2016-01-10 | -0.0302 | 0 | 1.6891 | 216 | 0.2488 | 540.653 | 1.6891 | 2.1284 | 0 | 0 | 0 | 0 |
| 2016-01-11 | -0.0196 | 0 | 1.6695 | 215 | 0.3229 | 540.643 | 1.6695 | 2.1121 | 0 | 0 | 0 | 0 |
| 2016-01-12 | -0.0326 | 0 | 1.6369 | 213 | 0.7687 | 540.628 | 1.6369 | 2.0847 | 0 | 0 | 0 | 0 |
| 2016-01-13 | -0.0305 | 0 | 1.6064 | 212 | 0.2962 | 540.613 | 1.6064 | 2.0588 | 0 | 0 | 0 | 0 |
| 2016-01-14 | -0.0286 | 0 | 1.5777 | 210 | 0.8985 | 540.599 | 1.5777 | 2.0342 | 0 | 0 | 0 | 0 |
| 2016-01-15 | 0.0049 | 0 | 1.5826 | 211 | 0.1375 | 540.601 | 1.5826 | 2.0384 | 0 | 0 | 0 | 0 |
| 2016-01-16 | -0.0245 | 0 | 1.5581 | 209 | 0.9297 | 540.589 | 1.5581 | 2.0172 | 0 | 0 | 0 | 0 |
| 2016-01-17 | -0.032 | 0 | 1.5261 | 208 | 0.3307 | 540.573 | 1.5261 | 1.989 | 0 | 0 | 0 | 0 |
| 2016-01-18 | -0.0311 | 0 | 1.495 | 206 | 0.7566 | 540.558 | 1.495 | 1.9613 | 0 | 0 | 0 | 0 |
| 2016-01-19 | -0.0311 | 0 | 1.4639 | 205 | 0.1618 | 540.542 | 1.4639 | 1.9332 | 0 | 0 | 0 | 0 |
| 2016-01-20 | -0.03 | 0 | 1.434 | 203 | 0.5996 | 540.526 | 1.434 | 1.9058 | 0 | 0 | 0 | 0 |
| 2016-01-21 | -0.0275 | 0 | 1.4064 | 202 | 0.1457 | 540.511 | 1.4064 | 1.8802 | 0 | 0 | 0 | 0 |
| 2016-01-22 | -0.0279 | 0 | 1.3786 | 200 | 0.6613 | 540.497 | 1.3786 | 1.8545 | 0 | 0 | 0 | 0 |
| 2016-01-23 | -0.027 | 0 | 1.3516 | 199 | 0.214 | 540.482 | 1.3516 | 1.8311 | 0 | 0 | 0 | 0 |
| 2016-01-24 | -0.0261 | 0 | 1.3255 | 197 | 0.7819 | 540.468 | 1.3255 | 1.8079 | 0 | 0 | 0 | 0 |
| 2016-01-25 | -0.0259 | 0 | 1.2996 | 196 | 0.3399 | 540.453 | 1.2996 | 1.7845 | 0 | 0 | 0 | 0 |
| 2016-01-26 | -0.0238 | 0 | 1.2758 | 195 | 0.0012 | 540.44 | 1.2758 | 1.7628 | 0 | 0 | 0 | 0 |
| 2016-01-27 | 0.0309 | 0 | 1.3067 | 196 | 0.7375 | 540.457 | 1.3067 | 1.7909 | 0 | 0 | 0 | 0 |
| 2016-01-28 | -0.0282 | 0 | 1.2785 | 195 | 0.1513 | 540.442 | 1.2785 | 1.7653 | 0 | 0 | 0 | 0 |
| 2016-01-29 | -0.0268 | 0 | 1.2517 | 193 | 0.6224 | 540.426 | 1.2517 | 1.7405 | 0 | 0 | 0 | 0 |
| 2016-01-30 | -0.0251 | 0 | 1.2266 | 192 | 0.1735 | 540.412 | 1.2266 | 1.717 | 0 | 0 | 0 | 0 |
| 2016-01-31 | -0.0246 | 0 | 1.2021 | 190 | 0.7311 | 540.397 | 1.2021 | 1.6936 | 0 | 0 | 0 | 0 |
| 2016-02-01 | -0.0265 | 0 | 1.1756 | 189 | 0.1567 | 540.382 | 1.1756 | 1.6681 | 0 | 0 | 0 | 0 |
| 2016-02-02 | -0.0262 | 0 | 1.1494 | 187 | 0.5719 | 540.366 | 1.1494 | 1.6425 | 0 | 0 | 0 | 0 |
| 2016-02-03 | 0.0003 | 0 | 1.1497 | 187 | 0.5925 | 540.366 | 1.1497 | 1.6428 | 0 | 0 | 0 | 0 |
| 2016-02-04 | -0.0256 | 0 | 1.1241 | 186 | 0.0236 | 540.35 | 1.1241 | 1.6174 | 0 | 0 | 0 | 0 |
| 2016-02-05 | -0.0265 | 0 | 1.0976 | 184 | 0.3697 | 540.334 | 1.0976 | 1.5906 | 0 | 0 | 0 | 0 |
| 2016-02-06 | -0.0279 | 0 | 1.0697 | 182 | 0.5991 | 540.316 | 1.0697 | 1.5619 | 0 | 0 | 0 | 0 |
| 2016-02-07 | -0.0255 | 0 | 1.0442 | 180 | 0.9535 | 540.299 | 1.0442 | 1.5352 | 0 | 0 | 0 | 0 |
| 2016-02-08 | -0.0134 | 0 | 1.0307 | 180 | 0.0732 | 540.291 | 1.0307 | 1.521 | 0 | 0 | 0 | 0 |
| 2016-02-09 | -0.0198 | 0 | 1.0109 | 178 | 0.7606 | 540.278 | 1.0109 | 1.4997 | 0 | 0 | 0 | 0 |
| 2016-02-10 | 0.0136 | 0 | 1.0245 | 179 | 0.6615 | 540.287 | 1.0245 | 1.5143 | 0 | 0 | 0 | 0 |
| 2016-02-11 | -0.0231 | 0 | 1.0014 | 178 | 0.1245 | 540.271 | 1.0014 | 1.4894 | 0 | 0 | 0 | 0 |
| 2016-02-12 | -0.0237 | 0 | 0.9777 | 176 | 0.52 | 540.255 | 0.9777 | 1.4634 | 0 | 0 | 0 | 0 |
| 2016-02-13 | -0.0052 | 0 | 0.9725 | 176 | 0.162 | 540.252 | 0.9725 | 1.4576 | 0 | 0 | 0 | 0 |
| 2016-02-14 | -0.0224 | 0 | 0.9501 | 174 | 0.6139 | 540.236 | 0.9501 | 1.4325 | 0 | 0 | 0 | 0 |
| 2016-02-15 | -0.0225 | 0 | 0.9277 | 173 | 0.0321 | 540.22 | 0.9277 | 1.4069 | 0 | 0 | 0 | 0 |
| 2016-02-16 | -0.0233 | 0 | 0.9043 | 171 | 0.3562 | 540.204 | 0.9043 | 1.3798 | 0 | 0 | 0 | 0 |
| 2016-02-17 | -0.0159 | 0 | 0.8884 | 170 | 0.1954 | 540.192 | 0.8884 | 1.361 | 0 | 0 | 0 | 0 |
| 2016-02-18 | -0.0143 | 0 | 0.8741 | 169 | 0.1381 | 540.181 | 0.8741 | 1.3438 | 0 | 0 | 0 | 0 |
| 2016-02-19 | -0.0158 | 0 | 0.8583 | 167 | 0.9518 | 540.169 | 0.8583 | 1.3246 | 0 | 0 | 0 | 0 |
| 2016-02-20 | 0.0003 | 0 | 0.8586 | 167 | 0.9758 | 540.17 | 0.8586 | 1.325 | 0 | 0 | 0 | 0 |
| 2016-02-21 | -0.0197 | 0 | 0.8388 | 166 | 0.4701 | 540.155 | 0.8388 | 1.3006 | 0 | 0 | 0 | 0 |
| 2016-02-22 | -0.005 | 0 | 0.8338 | 166 | 0.0859 | 540.151 | 0.8338 | 1.2944 | 0 | 0 | 0 | 0 |
| 2016-02-23 | 0.0735 | 0.0728 | 0.9801 | 176 | 0.6801 | 540.257 | 0.9801 | 1.466 | 0 | 0 | 0 | 0 |
| 2016-02-24 | -0.0135 | 0 | 0.9666 | 175 | 0.7531 | 540.247 | 0.9666 | 1.451 | 0 | 0 | 0 | 0 |

… (3,598 more rows in the original file)

… (2 more sheets in the original file: Run D, Run E)

## Kiln\_Run\_C2\_stop\_log\_memo.docx

[Open the file](output/Kiln_Run_C2_stop_log_memo.docx) · Word document, 208 KB

**To:** Margaret Herrera, for the Interagency Review Team

**From:** Noah Willis, Water Resources, Dry Fork Land & Water Trust

**Copy:** Jose Hansen, Stewardship

**Date:** February 2026

**Subject:** Kiln Run Wetland Mitigation Site, Cell 2: raising the stop log crest to 540.92 ft (DA No. LRL-2021-00417)

#### Recommendation

We recommend adding one 5-inch stop log at Cell 2, which raises the crest from 540.50 to **540.92 ft**. The shrub zone is too dry: MW-2 missed the 26-day saturation standard in 2023, 2024 and 2025. A calibrated daily water budget, run on 2016 to 2025 weather, shows that 540.92 ft is the lowest of the four settings considered that meets both shrub zone standards:

- **Wet enough (Standard 7.1).** MW-2 reaches 26 days in a row in 7 of 10 years; 5 are required. At the next setting down, 540.67 ft, it does so in 1 year.

- **Not flooded (Standard 7.2).** The lower edge of the shrub zone is never under water more than 2 days in a row; the limit is 14. At the next setting up, 541.33 ft, it stays under longer than 14 days in 3 years; only 2 are allowed.

The emergent zone (MW-1) meets its standard every year at every setting. The new crest is within the 540.0 to 541.5 ft range in Section 9.1, so the plan does not need amending, and the log is on hand. We plan to change the boards after this notice is sent and before the growing season starts on April 5.

**Dry years will still miss.** At 540.92 ft, MW-2 falls short in the weather of 2020, 2021 and 2023. In 2021 and 2023 it falls short at every setting, because too little water reaches the pool.

#### How the model was built

The model tracks water stored in the cell one day at a time, using the inputs in Section 5.2 of the plan. Rain, evapotranspiration (ET) and seepage act on the pool surface at its current level. Runoff from the rest of the 19.6-acre drainage area comes from the NRCS curve number method. Outflow is a sharp-crested weir at the stop logs. ET is Hargreaves-Samani with no crop coefficient. Storage and area come from the 2022 as-built survey. Because the weir can drain the water above the boards within a day, the model solves for the end-of-day level at which storage and outflow balance.

Weather is from station DFT-1, 0.4 mile from the site. Trace rain counts as zero, and nine days without temperature were interpolated. The wells are taken as equal to the pool, as the plan directs. The 19 field visits in 2025 support that: MW-2 read within 0.09 ft of the staff gauge every time, and 0.03 ft above it on average.

The workbook that goes with this memo, Kiln_Run_C2_daily_water_budget.xlsx, holds the daily calculations, the calibration and the full set of sensitivity runs.

#### Calibration to 2025

We adjusted two inputs, curve number and seepage, until the model matched the 2025 pool logger. The fit uses 244 days from March 5 to November 19.

| **Input**                                  | **Plan Table 5-1** | **Calibrated** |
|--------------------------------------------|--------------------|----------------|
| Runoff curve number                        | 74                 | 80             |
| Seepage (in/day)                           | 0.034              | 0.15           |
| Typical miss against the logger (RMSE, ft) | 0.26               | 0.03           |

**The April storm was left out.** The trash grate was found about 80% plugged on April 8, and a neighbor photographed water backed up over the boards on April 3. The logger (Figure 1) shows the pool held up to 0.84 ft above the crest until the grate was raked. The boards were not controlling the level, so April 2 to 8 is excluded and the model restarts from the logger on April 9. A logger battery failure on August 12 to 19 is also excluded.

(picture: Line chart of 2025 pool level: logger and model nearly overlap except April 2 to 8, when a plugged grate held the pool up.)

Figure 1. Cell 2 pool level in 2025, logger and calibrated model.

**A check on data the fit had not seen.** Fitting only through July 15 gave nearly the same inputs (80.5 and 0.145 in/day) and predicted the rest of the season with a typical miss of 0.05 ft. The logger’s longest run at the MW-2 threshold in the 2025 growing season was 10 days, April 5 to 14, partly behind the plugged grate. The model, with a clean grate, gives 8.

**Seepage is about four times the design value.** The fitted rate also absorbs error in ET, but raising ET by 15% only lowers it to 0.12 in/day. The cell is probably losing more water than the compaction specification intended. The cause is not known. The difference matters here: with the uncalibrated plan inputs, MW-2 would appear to meet the standard at 540.67 ft in 8 of 10 years, and we would have chosen too low a setting.

#### Results for each setting

Table 1. Longest run of days in each growing season (April 5 to October 31), clean grate

| **Crest (ft)**                                                                            | **2016** | **2017** | **2018** | **2019** | **2020** | **2021** | **2022** | **2023** | **2024** | **2025** | **Yrs met or over** |
|-------------------------------------------------------------------------------------------|----------|----------|----------|----------|----------|----------|----------|----------|----------|----------|---------------------|
| **Shrub zone, MW-2 saturated. Need 26 days in at least 5 years (green = met)**            |          |          |          |          |          |          |          |          |          |          |                     |
| 540.50                                                                                    | 11       | 16       | 13       | 2        | 17       | 0        | 14       | 5        | 10       | 8        | 0                   |
| 540.67                                                                                    | 31       | 22       | 22       | 21       | 17       | 0        | 22       | 8        | 15       | 15       | 1                   |
| **540.92**                                                                                | **32**   | **56**   | **36**   | **33**   | **17**   | **0**    | **34**   | **8**    | **37**   | **33**   | **7**               |
| 541.33                                                                                    | 32       | 56       | 67       | 50       | 28       | 0        | 52       | 8        | 37       | 42       | 8                   |
| **Shrub zone, lower edge under water. Over 14 days in no more than 2 years (red = over)** |          |          |          |          |          |          |          |          |          |          |                     |
| 540.50                                                                                    | 0        | 0        | 0        | 0        | 0        | 0        | 0        | 0        | 0        | 0        | 0                   |
| 540.67                                                                                    | 0        | 0        | 0        | 0        | 0        | 0        | 0        | 0        | 0        | 0        | 0                   |
| **540.92**                                                                                | **0**    | **1**    | **1**    | **0**    | **0**    | **0**    | **2**    | **0**    | **0**    | **1**    | **0**               |
| 541.33                                                                                    | 0        | 6        | 10       | 21       | 4        | 0        | 23       | 0        | 0        | 16       | 3                   |
| **Emergent zone, MW-1 saturated. Need 26 days in at least 5 years (green = met)**         |          |          |          |          |          |          |          |          |          |          |                     |
| 540.50                                                                                    | 63       | 56       | 87       | 48       | 87       | 30       | 60       | 36       | 51       | 50       | 10                  |
| 540.67                                                                                    | 81       | 56       | 96       | 53       | 88       | 30       | 88       | 37       | 56       | 56       | 10                  |
| **540.92**                                                                                | **87**   | **56**   | **140**  | **64**   | **90**   | **32**   | **93**   | **37**   | **89**   | **98**   | **10**              |
| 541.33                                                                                    | 87       | 56       | 210      | 111      | 95       | 32       | 153      | 37       | 89       | 169      | 10                  |

**A fifth setting, 540.75 ft, is possible but too close to call.** Seven 5-inch logs with no 7-inch log would give that crest. The model has it meeting the standard in exactly 5 years, three of them by only 2 or 3 days. If water at the wells stood 0.05 ft lower than modeled, it would meet in 2. Section 9.2 asks for the smallest adjustment that brings the zone into compliance. We do not think 540.75 ft does so dependably.

(picture: Bar charts by year of MW-2 longest saturated run and shrub edge longest run under water for four crests.)

Figure 2. Shrub zone results by year for the four settings.

#### How sensitive the answer is

Table 2. Years of 10 under each test

[TABLE]

540.92 ft meets both standards in every test above, and 540.67 ft fails in every one. The flooding result at 541.33 ft is less certain, since two of the tests bring it within the limit. That does not change the choice, because 540.92 ft is lower and passes. The main risk to 540.92 ft is seepage. With the curve number held at 80, it passes up to about 0.17 in/day and drops to 4 years at 0.175, although the model then no longer fits the 2025 logger.

#### Limits and follow-up

- **One season of calibration.** In 2025 the pool rarely stood above 540.7 ft with a clean grate. The logger should stay in through 2026, and the model should be checked against it at the new level before the next monitoring report.

- **Keep the grate clear.** Every run assumes a clean grate. In April 2025 a plugged one kept the shrub edge under water for 6 days at the present crest, and higher boards would make the same blockage deeper. We recommend checking the grate within two days of any storm of 1 inch or more. That is about seven storms a growing season.

- **Look for the extra loss.** We recommend walking the berm during spring high water, including the muskrat run packed with clay near Sta 2+00 last October.
