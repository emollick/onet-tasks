# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2614\_DrawdownModel.xlsx

[Open the file](output/2614_DrawdownModel.xlsx) · Excel workbook, 442 KB

**Sheet: Summary**

| 2614 BEETHOVEN STREET APARTMENTS: DEWATERING DRAWDOWN MODEL |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Centinela Groundwater Control, Inc.  Job 2614  Work order 26-0187  May 2026.  Levels are ft NAVD88 in the sand and gravel, design static El. +5.5. |   |   |   |   |   |   |   |   |
| Rates |   |   |   |   |   |   |   |   |
|   | Each well (gpm) | Total (gpm) | Total (MGD) | Permit 0.60 MGD | Skid 450 gpm | Governs | Needed (gpm) |   |
| Stage 1, until the pit is complete | 45 | 360 | 0.5184 | OK | OK | C-6 | 41.0009 |   |
| Stage 2, after the pit is complete | 40 | 320 | 0.4608 | OK | OK | C-2 | 35.3758 |   |
| Control points |   |   |   |   |   |   |   |   |
|   | C-1 | C-2 | C-3 | C-4 | C-5 | C-6 |   |   |
| Target level | -10 | -10 | -10 | -10 | -10 | -14 |   |   |
| Stage 1 steady level | -14.4413 | -14.2169 | -14.2416 | -14.2757 | -15.7691 | -15.902 |   |   |
| Hours from pumps-on to target | 3.603 | 3.8327 | 3.8064 | 3.7713 | 2.5997 | 8.1327 |   |   |
| Stage 2 steady level | -12.2256 | -12.0261 | -12.0481 | -12.0784 | -13.4058 | -13.524 |   |   |
| Neighbors, steady drawdown (ft) |   |   |   |   |   |   |   |   |
|   | N-1 | N-2 | N-3 | N-4 | N-5 |   |   |   |
| Stage 1 | 19.8393 | 18.9343 | 10.2458 | 19.4301 | 8.3029 |   |   |   |
| Markers and survey (more than 12 ft) | YES | YES | No | YES | No |   |   |   |
| Stage 2 | 17.6349 | 16.8305 | 9.1074 | 17.2712 | 7.3804 |   |   |   |
| One well out, stage 1 |   |   |   |   |   |   |   |   |
| Well out | DW-1 | DW-2 | DW-3 | DW-4 | DW-5 | DW-6 | DW-7 | DW-8 |
| C-6 level, others unchanged | -13.4852 | -12.5925 | -12.4663 | -12.8543 | -13.1951 | -13.6517 | -13.8161 | -13.7525 |
| Other seven needed (gpm) | 46.2202 | 48.5009 | 48.8414 | 47.809 | 46.9374 | 45.8183 | 45.4285 | 45.5785 |
| Run the other seven at (gpm) | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 50 |
| Total (gpm) | 350 | 350 | 350 | 350 | 350 | 350 | 350 | 350 |
| Worst well to lose: DW-3. With the other seven still at 45 gpm, C-6 settles at El. -12.5 against a target of -14.0. C-1 to C-5 stay at or below target with any one well out. |   |   |   |   |   |   |   |   |
| Power loss at steady stage 1 pumping |   |   |   |   |   |   |   |   |
| Minutes until C-6 is back at El. -12 | 8.8288 | Auto-start generator needed. C-6 passes the El. -14 target at 4.1 minutes. |   |   |   |   |   |   |
| Transmissivity 25% either side |   |   |   |   |   |   |   |   |
|   | T (ft²/day) | Stage 1 rate (gpm) | Total (gpm) | Permit | Worst well out: seven at | Total, seven (gpm) | Permit, seven |   |
| T 25% lower | 795 | 35 | 280 | OK | 40 | 280 | OK |   |
| Fitted T | 1060 | 45 | 360 | OK | 50 | 350 | OK |   |
| T 25% higher | 1325 | 50 | 400 | OK | 60 | 420 | OVER |   |
| Sheets |   |   |   |   |   |   |   |   |
| Field | For the trailer. Change rates and switch wells on or off in the yellow cells. |   |   |   |   |   |   |   |
| Runs | The five runs and the 25% transmissivity runs, in full. These stay at the design rates when Field is changed. |   |   |   |   |   |   |   |
| Test Fit | Fit of the April test, with plots |   |   |   |   |   |   |   |
| Method | Method, assumptions, and where each item of the criteria letter is answered |   |   |   |   |   |   |   |
| Inputs | Aquifer properties, limits, dates and coordinates |   |   |   |   |   |   |   |
| Calc\_ and Fit\_Data | Calculations behind the other sheets |   |   |   |   |   |   |   |

**Sheet: Field**

| FIELD SHEET: CHANGE RATES, SWITCH WELLS ON OR OFF |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change the yellow cells only. Levels, drawdown and checks update. These are steady numbers, where levels settle after a day or two at the rates shown. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stage (1 or 2) |   | 1 | Stage 1: pit not finished. Pit target El. -14 applies. |   |   |   |   |   |   |   |   |   |   |   |
| Well | ON / OFF | Rate (gpm) | Pumping (gpm) | Level outside well (ft) | Level in well, est. (ft) | Check | Point | Location | Level (ft) | Target (ft) | Below target (ft) | Status | On flag | Rate by point |
| DW-1 | ON | 45 | 45 | -19.9737 | -22.9418 | OK | C-1 | SW corner | -14.4413 | -10 | 4.4413 | AT TARGET | 1 | 34.9776 |
| DW-2 | ON | 45 | 45 | -19.9604 | -22.9286 | OK | C-2 | SE corner | -14.2169 | -10 | 4.2169 | AT TARGET | 1 | 35.3758 |
| DW-3 | ON | 45 | 45 | -20.0384 | -23.0065 | OK | C-3 | NE corner | -14.2416 | -10 | 4.2416 | AT TARGET | 1 | 35.3315 |
| DW-4 | ON | 45 | 45 | -20.051 | -23.0191 | OK | C-4 | NW corner | -14.2757 | -10 | 4.2757 | AT TARGET | 1 | 35.2705 |
| DW-5 | ON | 45 | 45 | -20.0085 | -22.9766 | OK | C-5 | Center of excavation | -15.7691 | -10 | 5.7691 | AT TARGET | 1 | 32.7941 |
| DW-6 | ON | 45 | 45 | -20.0278 | -22.996 | OK | C-6 | Center of elevator pit | -15.902 | -14 | 1.902 | AT TARGET | 1 | 41.0009 |
| DW-7 | ON | 45 | 45 | -20.1024 | -23.0705 | OK |   |   |   |   |   |   | 1 |   |
| DW-8 | ON | 45 | 45 | -20.1619 | -23.13 | OK |   |   |   |   |   |   | 1 |   |
|   |   |   |   |   |   |   | Point | Neighbor | Drawdown (ft) | Trigger (ft) | Over by (ft) | Status |   |   |
| Total discharge |   |   | Now | Limit | Room left | Status | N-1 | 2-story apartments | 19.8393 | 12 | 7.8393 | OVER 12 ft, markers |   |   |
| Permit (MGD, daily maximum) |   |   | 0.5184 | 0.6 | 0.0816 | OK | N-2 | Duplex, across alley | 18.9343 | 12 | 6.9343 | OVER 12 ft, markers |   |   |
| Permit as a steady rate (gpm) |   |   | 360 | 416.667 | 56.6667 | OK | N-3 | School classroom bldg | 10.2458 | 12 |   | 12 ft or less |   |   |
| Treatment skid (gpm) |   |   | 360 | 450 | 90 | OK | N-4 | 3-story condos | 19.4301 | 12 | 7.4301 | OVER 12 ft, markers |   |   |
| Wells on |   |   | 8 | 8 |   |   | N-5 | Warehouse | 8.3029 | 12 |   | 12 ft or less |   |   |
| Equal rate needed on the wells that are ON |   |   |   |   |   |   | Well | Check reading | Drawdown (ft) | Compare with a hand reading while these wells are still in. If the real drawdown is much less, call the office. |   |   |   |   |
| To just hold target (gpm) |   |   | 41.0009 | Total 360 gpm, inside the permit and the skid. |   |   | OW-1 | below static at pumps-on | 20.8437 |   |   |   |   |   |
| Set the wells to (gpm, next 5) |   |   | 45 |   |   |   | OW-2 | below static at pumps-on | 21.4873 |   |   |   |   |   |
|   |   |   |   |   |   |   | OW-3 | below static at pumps-on | 21.6075 |   |   |   |   |   |
| To get back to the design setup: stage 1, all 8 ON at 45 gpm. Sheet is protected without a password so the formulas do not get typed over. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Runs**

| MODEL RUNS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Design static El. +5.5. Steady levels are ft NAVD88 in the sand and gravel. Drawdown is measured from the design static level. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Well rates, all 8 wells running |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | Location | Target level | Drawdown needed (ft) | Drawdown per gpm, 8 wells | Rate needed (gpm) | Stage 1 level | Below target (ft) | Stage 2 target | Stage 2 level | Below target (ft) |   |   |   |   |   |
| C-1 | SW corner | -10 | 15.5 | 0.4431 | 34.9776 | -14.4413 | 4.4413 | -10 | -12.2256 | 2.2256 |   |   |   |   |   |
| C-2 | SE corner | -10 | 15.5 | 0.4382 | 35.3758 | -14.2169 | 4.2169 | -10 | -12.0261 | 2.0261 |   |   |   |   |   |
| C-3 | NE corner | -10 | 15.5 | 0.4387 | 35.3315 | -14.2416 | 4.2416 | -10 | -12.0481 | 2.0481 |   |   |   |   |   |
| C-4 | NW corner | -10 | 15.5 | 0.4395 | 35.2705 | -14.2757 | 4.2757 | -10 | -12.0784 | 2.0784 |   |   |   |   |   |
| C-5 | Center of excavation | -10 | 15.5 | 0.4726 | 32.7941 | -15.7691 | 5.7691 | -10 | -13.4058 | 3.4058 |   |   |   |   |   |
| C-6 | Center of elevator pit | -14 | 19.5 | 0.4756 | 41.0009 | -15.902 | 1.902 | none | -13.524 | none |   |   |   |   |   |
| Result |   | Stage 1 | Stage 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Governing point |   | C-6 | C-2 |   | Stage 1 runs from pumps-on until the pit slab and walls reach strength. C-6 governs because the pit target is 4 ft lower.<br>Stage 2 starts after that. C-1 to C-5 govern and the pit has no target.<br>The lowest level outside a well stays above the top of the sand and gravel (El. -22) at the design … |   |   |   |   |   |   |   |   |   |   |
| Rate needed, each well (gpm) |   | 41.0009 | 35.3758 |   |   |   |   |   |   |   |   |   |   |   |   |
| Design rate, each well (gpm) |   | 45 | 40 |   |   |   |   |   |   |   |   |   |   |   |   |
| Total, 8 wells (gpm) |   | 360 | 320 |   |   |   |   |   |   |   |   |   |   |   |   |
| Total (MGD) |   | 0.5184 | 0.4608 |   |   |   |   |   |   |   |   |   |   |   |   |
| Permit, 0.60 MGD daily maximum |   | OK | OK |   |   |   |   |   |   |   |   |   |   |   |   |
| Treatment skid, 450 gpm |   | OK | OK |   |   |   |   |   |   |   |   |   |   |   |   |
| Pump, 65 gpm each |   | OK | OK |   |   |   |   |   |   |   |   |   |   |   |   |
| Permit room left (gpm) |   | 56.6667 | 96.6667 |   |   |   |   |   |   |   |   |   |   |   |   |
| Governing level one rate step lower |   | -13.524 | -9.8354 |   |   |   |   |   |   |   |   |   |   |   |   |
| misses target by (ft) |   | 0.476 | 0.1646 |   |   |   |   |   |   |   |   |   |   |   |   |
| Lowest level outside a well (ft NAVD88) |   | -20.1619 | -17.3106 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Time from pumps-on to target, stage 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | Location | Target level | Hours to target | Reached at | Hours before dig passes El. -2 |   |   |   |   |   |   |   |   |   |   |
| C-1 | SW corner | -10 | 3.603 | 2026-07-20 09:36 | 69.397 |   |   |   |   |   |   |   |   |   | hr |
| C-2 | SE corner | -10 | 3.8327 | 2026-07-20 09:49 | 69.1673 |   |   |   |   |   |   |   |   |   | 0.1 |
| C-3 | NE corner | -10 | 3.8064 | 2026-07-20 09:48 | 69.1936 |   |   |   |   |   |   |   |   |   | 100 |
| C-4 | NW corner | -10 | 3.7713 | 2026-07-20 09:46 | 69.2287 |   |   |   |   |   |   |   |   |   |   |
| C-5 | Center of excavation | -10 | 2.5997 | 2026-07-20 08:35 | 70.4003 |   |   |   |   |   |   |   |   |   |   |
| C-6 | Center of elevator pit | -14 | 8.1327 | 2026-07-20 14:07 | 64.8673 |   |   |   |   |   |   |   |   |   |   |
| All points at target |   |   | 8.1327 | 2026-07-20 14:07 | 64.8673 |   |   |   |   |   |   |   |   |   |   |
| The time available is 73 hours, Mon Jul 20 6:00 am to Thu Jul 23 7:00 am. All 8 pumps start together at the design rate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Steady drawdown at the neighbors |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | Structure | Stage 1 drawdown (ft) | Stage 1 level | More than 12 ft? | Stage 2 drawdown (ft) | More than 12 ft? | Passes 12 ft at (gpm each, 8 wells) |   |   |   |   |   |   |   |   |
| N-1 | 2-story apartments | 19.8393 | -14.3393 | YES, markers and survey | 17.6349 | YES | 27.2187 |   |   |   |   |   |   |   |   |
| N-2 | Duplex, across alley | 18.9343 | -13.4343 | YES, markers and survey | 16.8305 | YES | 28.5197 |   |   |   |   |   |   |   |   |
| N-3 | School classroom bldg | 10.2458 | -4.7458 | No | 9.1074 | No | 52.7046 |   |   |   |   |   |   |   |   |
| N-4 | 3-story condos | 19.4301 | -13.9301 | YES, markers and survey | 17.2712 | YES | 27.792 |   |   |   |   |   |   |   |   |
| N-5 | Warehouse | 8.3029 | -2.8029 | No | 7.3804 | No | 65.0372 |   |   |   |   |   |   |   |   |
| 4. Stage 1 with one well out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Other seven wells left at 45 gpm: steady levels |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well out | Location | C-1 | C-2 | C-3 | C-4 | C-5 | C-6 | C-6 rise (ft) | Points above target | Min until C-6 passes El. -14 | Rate needed, other seven (gpm) | Run the seven at (gpm) | Total (gpm) | Permit |   |
| DW-1 | E 45, N 6 | -10.5408 | -12.0711 | -12.5094 | -12.1567 | -13.065 | -13.4852 | 2.4168 | C-6 | 238.534 | 46.2202 | 50 | 350 | OK |   |
| DW-2 | E 140, N 6 | -12.2484 | -10.4936 | -12.1342 | -12.5211 | -13.0221 | -12.5925 | 3.3095 | C-6 | 46.3523 | 48.5009 | 50 | 350 | OK |   |
| DW-3 | E 184, N 45 | -12.6287 | -10.3164 | -11.6507 | -12.5939 | -13.188 | -12.4663 | 3.4356 | C-6 | 37.6734 | 48.8414 | 50 | 350 | OK |   |
| DW-4 | E 184, N 105 | -12.7595 | -11.626 | -10.3411 | -12.4631 | -13.188 | -12.8543 | 3.0477 | C-6 | 72.0572 | 47.809 | 50 | 350 | OK |   |
| DW-5 | E 140, N 144 | -12.6867 | -12.1095 | -10.5183 | -12.0828 | -13.0221 | -13.1951 | 2.7068 | C-6 | 132.735 | 46.9374 | 50 | 350 | OK |   |
| DW-6 | E 50, N 144 | -12.334 | -12.4623 | -12.0486 | -10.5525 | -13.0221 | -13.6517 | 2.2502 | C-6 | 354.629 | 45.8183 | 50 | 350 | OK |   |
| DW-7 | E 6, N 105 | -11.8505 | -12.535 | -12.429 | -10.3752 | -13.188 | -13.8161 | 2.0859 | C-6 | 583.082 | 45.4285 | 50 | 350 | OK |   |
| DW-8 | E 6, N 45 | -10.5408 | -12.4043 | -12.5597 | -11.6849 | -13.188 | -13.7525 | 2.1494 | C-6 | 471.483 | 45.5785 | 50 | 350 | OK |   |
| Worst well to lose |   | DW-3 | Highest C-6 level, El. -12.5. That is 0.5 ft below the pit bottom, where the criteria call for 2 ft. |   |   |   |   |   |   |   |   |   |   |   |   |
| Other seven wells raised to the rate above: steady levels and drawdown |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well out | Rate, each of seven (gpm) | C-1 | C-2 | C-3 | C-4 | C-5 | C-6 | N-1 dd (ft) | N-2 dd (ft) | N-3 dd (ft) | N-4 dd (ft) | N-5 dd (ft) | All at target? |   |   |
| DW-1 | 50 | -12.3231 | -14.0235 | -14.5105 | -14.1186 | -15.1278 | -15.5947 | 19.1633 | 19.0041 | 9.6249 | 19.5747 | 7.9577 | Yes |   |   |
| DW-2 | 50 | -14.2204 | -12.2707 | -14.0936 | -14.5235 | -15.0802 | -14.6027 | 19.99 | 19.0062 | 9.6098 | 18.713 | 8.2465 | Yes |   |   |
| DW-3 | 50 | -14.643 | -12.0737 | -13.5564 | -14.6043 | -15.2644 | -14.4626 | 20.2092 | 18.8763 | 9.8775 | 17.302 | 8.339 | Yes |   |   |
| DW-4 | 50 | -14.7883 | -13.5289 | -12.1012 | -14.459 | -15.2644 | -14.8936 | 20.2033 | 18.4379 | 10.1184 | 17.5927 | 8.3343 | Yes |   |   |
| DW-5 | 50 | -14.7074 | -14.0662 | -12.2981 | -14.0364 | -15.0802 | -15.2724 | 19.9706 | 17.4274 | 10.2222 | 18.8158 | 8.233 | Yes |   |   |
| DW-6 | 50 | -14.3155 | -14.4581 | -13.9985 | -12.3361 | -15.0802 | -15.7797 | 19.1459 | 17.2902 | 10.2248 | 19.5698 | 7.9514 | Yes |   |   |

… (18 more rows and more columns in the original file)

(2 charts on this sheet)

**Sheet: Test Fit**

| PW-1 PUMPING TEST FIT |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 72-hour test at 45 gpm, April 14 to 17, 2026, with 24 hours of recovery. Leaky confined aquifer, Hantush-Jacob, one set of properties for all three observation wells. |   |   |   |   |   |   |   |
| Fitted properties |   |   |   |   |   |   |   |
| Property | Value | Units |   |   |   |   |   |
| Transmissivity, T | 1060 | ft²/day |   |   |   |   |   |
| Transmissivity, T | 7929.35 | gpd/ft |   |   |   |   |   |
| Storativity, S | 0.0014 | - |   |   |   |   |   |
| Leakance, K'/b' | 0.003 | 1/day |   |   |   |   |   |
| Leakage factor, B | 597.413 | ft |   |   |   |   |   |
| Quality of fit, all pumping and recovery readings |   |   |   |   |   |   |   |
| Well | Distance to PW-1 (ft) | Readings | RMS error (ft) | Mean error (ft) | Measured at 3,000 min | Computed at 3,000 min | Error, % of drawdown |
| OW-1 | 24.8453 | 184 | 0.0238 | 0.0209 | 4.3005 | 4.2817 | 0.0044 |
| OW-2 | 69.7711 | 184 | 0.0424 | -0.0346 | 2.9008 | 2.9521 | -0.0177 |
| OW-3 | 159.022 | 184 | 0.0223 | 0.0193 | 1.9638 | 1.9237 | 0.0204 |
| All three |   | 552 | 0.0309 |   |   |   |   |
| Pumped well |   |   |   |   |   |   |   |
| Item | Value | Units |   |   |   |   |   |
| PW-1 drawdown, average 44 to 71 hr | 12.3195 | ft |   |   |   |   |   |
| Computed in the aquifer at the bore wall | 9.3574 | ft |   |   |   |   |   |
| Well loss | 2.9621 | ft |   |   |   |   |   |
| Measured and computed drawdown at selected times (ft). All readings are on Fit\_Data. |   |   |   |   |   |   |   |
| Time | Elapsed (min) | OW-1 measured | OW-1 computed | OW-2 measured | OW-2 computed | OW-3 measured | OW-3 computed |
| 1 min | 1 | 0.6417 | 0.6055 | 0.0223 | 0.0203 | 0.0055 | 0 |
| 10 min | 10 | 1.9229 | 1.9239 | 0.7034 | 0.7116 | 0.1067 | 0.1007 |
| 1 hr | 60 | 3.0179 | 3.0128 | 1.6678 | 1.704 | 0.7616 | 0.7529 |
| 6 hr | 360 | 3.946 | 3.9256 | 2.5425 | 2.6017 | 1.5969 | 1.5822 |
| 24 hr | 1440 | 4.2926 | 4.2695 | 2.8932 | 2.9356 | 1.9263 | 1.904 |
| End of 14 min outage | 1896 | 2.1849 | 2.1513 | 2.0222 | 2.0684 | 1.7652 | 1.745 |
| 48 hr | 2880 | 4.3032 | 4.2808 | 2.8934 | 2.9512 | 1.9367 | 1.9228 |
| 71 hr | 4260 | 4.31 | 4.2845 | 2.9087 | 2.955 | 1.9631 | 1.9265 |
| 5 min after pump off | 4325 | 2.8156 | 2.7924 | 2.5253 | 2.5677 | 1.9389 | 1.9091 |
| 1 hr after pump off | 4380 | 1.2831 | 1.2631 | 1.2334 | 1.2467 | 1.1964 | 1.1723 |
| 6 hr after pump off | 4680 | 0.3613 | 0.346 | 0.3491 | 0.3449 | 0.3426 | 0.3393 |
| 24 hr after pump off | 5760 | 0.0296 | 0.0281 | 0.0283 | 0.0281 | 0.0326 | 0.0279 |
| How much the answer moves with the choice of data |   |   |   |   |   |   |   |
| Data fitted | T (ft²/day) | S | K'/b' (1/day) | B (ft) | RMS (ft) | Stage 1 rate needed | Stage 2 rate needed |
| All wells, pumping and recovery (used) | 1060 | 0.0014 | 0.003 | 598 | 0.031 | 40.9882 | 35.3645 |
| All wells, pumping only | 1057 | 0.0014 | 0.003 | 593 | 0.034 | 41.0319 | 35.4103 |
| All wells, recovery only | 1070 | 0.0014 | 0.0029 | 609 | 0.022 | 41.0122 | 35.3645 |
| OW-1 only | 1066 | 0.0014 | 0.0027 | 625 | 0.009 | 40.3954 | 34.8071 |
| OW-2 only | 1097 | 0.0014 | 0.0028 | 621 | 0.007 | 41.6785 | 35.9182 |
| OW-3 only | 1071 | 0.0014 | 0.0028 | 622 | 0.008 | 40.6371 | 35.0197 |
| Fixed values from separate fits. Stage 1 needs 40 to 42 gpm whichever data are used, so 45 holds for all of them. Stage 2 needs 34.8 to 35.9, right at 35, so 40 is the safe step. |   |   |   |   |   |   |   |
| What was done to the data |   |   |   |   |   |   |   |
| • Static is the average depth to water over the 72 hours of background, not one reading.<br>• The tide moves all the wells about 0.03 ft. It was fitted to the background (12.4 and 23.9 hour periods) and taken out.<br>• The rate comes from the totalizer, in six steps, including the first minutes … |   |   |   |   |   |   |   |

(5 charts on this sheet)

**Sheet: Method**

| METHOD AND ASSUMPTIONS |   |
|---|---|
| Item a of section 5 of the criteria letter. |   |
| Method | Hantush-Jacob solution for a leaky confined aquifer. Drawdown from each well is added (superposition). Steady drawdown is Q/(2πT) × K0(r/B), with B = √(T / (K'/b')). Drawdown with time uses the same solution integrated over time on Calc\_Time. Recovery after a power loss is the steady drawdown less … |
| Why leaky | In the test the drawdown leveled off after about a day, and all levels recovered after shutoff. SP-1 in the shallow sand fell about 0.1 ft while the sand and gravel next to it fell 4 ft. The boring logs show silt and clay with sand partings above the sand and gravel. |
| Aquifer | One layer, El. -22 to -52, the same in all directions. It stays under pressure: at the design rates the level outside the wells stays above El. -22. No stream or other boundary was seen in the test. |
| Wells | All 8 screen the full depth of the sand and gravel, as PW-1 does. Bore radius 0.5 ft. Well loss in the new wells is taken the same as in PW-1. It affects the level inside the casing only, not the control points. |
| Static level | El. +5.5 everywhere, flat, as the criteria letter requires. The test started from about El. 4.1. Starting from the test level, the same rate would leave levels about 1.4 ft lower than shown. |
| Shallow water | The level in the shallow sand is held constant. If it drops over months of pumping, less water leaks down. The site then needs less pumping, and the neighbors see more drawdown than shown if the rates are not cut back. At 45 gpm N-3 would reach 12 ft if leakance fell by about a third. |
| Control points | A grid check over the whole excavation and the whole pit found no level higher than C-2 in the general excavation, and none more than 0.1 ft higher than C-6 in the pit. The check used 8 wells at 45 and 40 gpm. |
| Wells out | A well that is off pumps nothing and the others hold their rates. |
| Excavation | The perched water that goes to sumps is not in the model or in the discharge totals. |
| Not included | Settlement. The model gives drawdown only. |
| Rates and levels | Rates are rounded up to the next 5 gpm. Levels shown to 0.1 ft. The test fits within about 0.07 ft, but the model at 8 times the test rate is only as good as the single-layer assumption. See the 25 percent runs. |
| Checking | The steady sheet, the time sheet and the test fit were checked against a separate calculation outside the workbook (Python, SciPy). The check row on Calc\_Time compares the end of each time curve with the steady solution. It should read 1.000. |
| Where the criteria letter section 5 items are |   |
| 5a | This sheet, Test Fit, and Fit\_Data for every reading |
| 5b | Runs, parts 1 and 3 |
| 5c | Runs, part 6 |
| 5d | Stage 1 level map, separate 11x17 PDF |
| Sources |   |
| Pumping test | 2614\_PW-1\_PumpTest\_Apr2026.xlsx |
| Criteria | Mesa Verdugo Geotechnical letter, April 28, 2026, Project 24-118 |
| Layout | Sheet D-1 Rev 2, 4/30/2026 |
| Logs | B-1, B-2 and PW-1 |
| Dates, permit, skid | Halvorsen Pacific Builders email, May 1, 2026 |

**Sheet: Inputs**

| INPUTS |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue = typed input. Everything else in the workbook calculates from this sheet. The Runs and Summary sheets follow these values, the Field sheet has its own rates. |   |   |   |   |   |
| Aquifer properties (fitted to the April 2026 test) |   |   |   |   |   |
| Property | Value | Units | Source |   |   |
| Transmissivity, T | 1060 | ft²/day | Least-squares fit, OW-1 to OW-3, pumping and recovery. See Test Fit. |   |   |
| Storativity, S | 0.0014 | - | Same fit |   |   |
| Leakance, K'/b' | 0.003 | 1/day | Same fit. Vertical conductivity over thickness of the confining layer. |   |   |
| Leakage factor, B = √(T / (K'/b')) | 597.413 | ft | Calculated |   |   |
| Transmissivity, T | 7929.35 | gpd/ft | Calculated |   |   |
| Conductivity, K = T / 30 ft | 35.3333 | ft/day | Calculated. 30 ft of sand and gravel, El. -22 to -52 (criteria letter, section 1). |   |   |
| Design levels and limits |   |   |   |   |   |
| Item | Value | Units | Source |   |   |
| Design static level | 5.5 | ft NAVD88 | Criteria letter 4/28/2026, section 2. Highest B-2 reading. Test static was about 4.1. |   |   |
| Neighbor drawdown trigger | 12 | ft | Criteria letter section 4. Markers and baseline survey where drawdown is more than this. |   |   |
| Discharge permit, daily maximum | 0.6 | MGD | Bowman email 5/1/2026 |   |   |
| Discharge permit as a steady rate | 416.667 | gpm | Calculated |   |   |
| Treatment skid rating | 450 | gpm | Bowman email 5/1/2026 |   |   |
| Pump maximum, each well | 65 | gpm | Sheet D-1 note 4, at design head |   |   |
| Pump intake | -42 | ft NAVD88 | Sheet D-1 note 4 |   |   |
| Top of sand and gravel | -22 | ft NAVD88 | Criteria letter section 1, logs B-1, B-2, PW-1 |   |   |
| Elevator pit bottom | -12 | ft NAVD88 | Sheet D-1, criteria letter section 3 |   |   |
| General excavation bottom | -8 | ft NAVD88 | Sheet D-1, criteria letter section 3 |   |   |
| Clearance below excavation | 2 | ft | Criteria letter section 3 |   |   |
| Rate step for rounding up | 5 | gpm | Work order 26-0187 |   |   |
| Well bore radius | 0.5 | ft | 12-in. bore, Sheet D-1 note 3 |   |   |
| Well loss in PW-1 at the test rate | 2.9621 | ft | Measured less computed, see Test Fit. Assumed the same for the new wells, growing with rate squared. |   |   |
| PW-1 test rate (late) | 44.9546 | gpm | Totalizer, 4/15 17:36 to 4/17 10:00 |   |   |
| Schedule (Bowman email 5/1/2026) |   |   |   |   |   |
| Event | Date and time |   |   |   |   |
| Pumps on, all 8 wells | 2026-07-20 06:00 |   |   |   |   |
| Dig goes below El. -2 | 2026-07-23 07:00 |   |   |   |   |
| Elevator pit at El. -12 | 2026-08-05 |   |   |   |   |
| Pit slab and walls at strength, stage 2 starts | 2026-08-28 |   |   |   |   |
| Expected release of pumping | 2026-12-11 |   |   |   |   |
| Coordinates (Sheet D-1 Rev 2, project grid, ft) |   |   |   |   |   |
| Point | East | North | Excav. bottom | Target level | Location |
| DW-1 | 45 | 6 |   |   | New |
| DW-2 | 140 | 6 |   |   | New |
| DW-3 | 184 | 45 |   |   | New |
| DW-4 | 184 | 105 |   |   | New |
| DW-5 | 140 | 144 |   |   | Existing, PW-1 |
| DW-6 | 50 | 144 |   |   | New |
| DW-7 | 6 | 105 |   |   | New |
| DW-8 | 6 | 45 |   |   | New |
| C-1 | 12 | 12 | -8 | -10 | SW corner |
| C-2 | 178 | 12 | -8 | -10 | SE corner |
| C-3 | 178 | 138 | -8 | -10 | NE corner |
| C-4 | 12 | 138 | -8 | -10 | NW corner |
| C-5 | 95 | 75 | -8 | -10 | Center of excavation |
| C-6 | 138 | 59 | -12 | -14 | Center of elevator pit |
| N-1 | -14 | 78 |   |   | 2-story apartments |
| N-2 | 92 | 172 |   |   | Duplex, across alley |
| N-3 | 98 | -200 |   |   | School classroom bldg |
| N-4 | 208 | 70 |   |   | 3-story condos |
| N-5 | -260 | 90 |   |   | Warehouse |
| OW-1 | 115.2 | 142.5 |   |   | Observation well |
| OW-2 | 172 | 82 |   |   | Observation well |
| OW-3 | 38 | 22 |   |   | Observation well |

**Sheet: Calc\_Steady**

| STEADY INFLUENCE COEFFICIENTS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Drawdown at each point per gpm from each well: 192.5 / (2π T) × K0(r/B). Multiply by rate and add over the wells. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ft³/day per gpm |   | 192.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   | Fitted T (ft per gpm) |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   | T × | 1 | T | 1060 | B (ft) |
|   |   |   | Distance to well, r (ft) |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | East | North | DW-1 | DW-2 | DW-3 | DW-4 | DW-5 | DW-6 | DW-7 | DW-8 | DW-1 | DW-2 | DW-3 | DW-4 | DW-5 |
| C-1 | 12 | 12 | 33.541 | 128.141 | 175.137 | 195.533 | 183.869 | 137.361 | 93.1933 | 33.541 | 0.0867 | 0.0487 | 0.0403 | 0.0374 | 0.039 |
| C-2 | 178 | 12 | 133.135 | 38.4708 | 33.541 | 93.1933 | 137.361 | 183.869 | 195.533 | 175.137 | 0.0477 | 0.0827 | 0.0867 | 0.0576 | 0.0468 |
| C-3 | 178 | 138 | 187.385 | 137.361 | 93.1933 | 33.541 | 38.4708 | 128.141 | 175.137 | 195.533 | 0.0385 | 0.0468 | 0.0576 | 0.0867 | 0.0827 |
| C-4 | 12 | 138 | 136.062 | 183.869 | 195.533 | 175.137 | 128.141 | 38.4708 | 33.541 | 93.1933 | 0.0471 | 0.039 | 0.0374 | 0.0403 | 0.0487 |
| C-5 | 95 | 75 | 85.2115 | 82.3772 | 93.9202 | 93.9202 | 82.3772 | 82.3772 | 93.9202 | 93.9202 | 0.0601 | 0.061 | 0.0574 | 0.0574 | 0.061 |
| C-6 | 138 | 59 | 107.042 | 53.0377 | 48.0833 | 65.0538 | 85.0235 | 122.348 | 139.786 | 132.74 | 0.0537 | 0.0735 | 0.0763 | 0.0677 | 0.0602 |
| N-1 | -14 | 78 | 93.086 | 170 | 200.731 | 199.832 | 167.547 | 91.9348 | 33.6006 | 38.5876 | 0.0576 | 0.0411 | 0.0367 | 0.0368 | 0.0415 |
| N-2 | 92 | 172 | 172.525 | 172.8 | 156.822 | 113.811 | 55.5698 | 50.4777 | 109.018 | 153.379 | 0.0407 | 0.0406 | 0.0432 | 0.052 | 0.0722 |
| N-3 | 98 | -200 | 212.709 | 210.238 | 259.656 | 316.893 | 346.555 | 347.333 | 318.573 | 261.704 | 0.0352 | 0.0355 | 0.0301 | 0.0253 | 0.0232 |
| N-4 | 208 | 70 | 175.114 | 93.3809 | 34.6554 | 42.4382 | 100.499 | 174.471 | 205.01 | 203.541 | 0.0403 | 0.0575 | 0.0857 | 0.0799 | 0.0555 |
| N-5 | -260 | 90 | 316.356 | 408.725 | 446.275 | 444.253 | 403.628 | 314.668 | 266.423 | 269.779 | 0.0254 | 0.0196 | 0.0177 | 0.0178 | 0.0198 |
| OW-1 | 115.2 | 142.5 | 153.494 | 138.735 | 119.33 | 78.3562 | 24.8453 | 65.2173 | 115.46 | 146.393 | 0.0438 | 0.0466 | 0.0507 | 0.0625 | 0.0953 |
| OW-2 | 172 | 82 | 148.003 | 82.4621 | 38.8973 | 25.9422 | 69.7711 | 136.85 | 167.586 | 170.073 | 0.0448 | 0.061 | 0.0824 | 0.0941 | 0.0657 |
| OW-3 | 38 | 22 | 17.4642 | 103.247 | 147.8 | 167.943 | 159.022 | 122.589 | 88.955 | 39.4081 | 0.1055 | 0.0547 | 0.0448 | 0.0414 | 0.0429 |
| DW-1 | 45 | 6 | 0.5 | 95 | 144.368 | 170.652 | 167.538 | 138.091 | 106.405 | 55.1543 | 0.2082 | 0.057 | 0.0455 | 0.041 | 0.0415 |
| DW-2 | 140 | 6 | 95 | 0.5 | 58.7963 | 108.337 | 138 | 164.754 | 166.604 | 139.56 | 0.057 | 0.2082 | 0.0706 | 0.0534 | 0.0467 |
| DW-3 | 184 | 45 | 144.368 | 58.7963 | 0.5 | 60 | 108.337 | 166.604 | 187.84 | 178 | 0.0455 | 0.0706 | 0.2082 | 0.07 | 0.0534 |
| DW-4 | 184 | 105 | 170.652 | 108.337 | 60 | 0.5 | 58.7963 | 139.56 | 178 | 187.84 | 0.041 | 0.0534 | 0.07 | 0.2082 | 0.0706 |
| DW-5 | 140 | 144 | 167.538 | 138 | 108.337 | 58.7963 | 0.5 | 90 | 139.56 | 166.604 | 0.0415 | 0.0467 | 0.0534 | 0.0706 | 0.2082 |
| DW-6 | 50 | 144 | 138.091 | 164.754 | 166.604 | 139.56 | 90 | 0.5 | 58.7963 | 108.337 | 0.0467 | 0.0419 | 0.0416 | 0.0464 | 0.0586 |
| DW-7 | 6 | 105 | 106.405 | 166.604 | 187.84 | 178 | 139.56 | 58.7963 | 0.5 | 60 | 0.0539 | 0.0416 | 0.0384 | 0.0399 | 0.0464 |
| DW-8 | 6 | 45 | 55.1543 | 139.56 | 178 | 187.84 | 166.604 | 108.337 | 60 | 0.5 | 0.0724 | 0.0464 | 0.0399 | 0.0384 | 0.0416 |

… (more columns in the original file)

**Sheet: Calc\_Time**

| TIME RESPONSE (HANTUSH-JACOB) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Drawdown per gpm after time t is the running integral over ln τ of 192.5/(4πT) × exp(-(K'/b')τ/S) × Σ exp(-r²S/(4Tτ)). Trapezoid, 40 steps per log cycle. 'k' = kernel, 's' = drawdown per gpm. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step, ln | 0.0576 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | C-1 |   | C-2 |   | C-3 |   | C-4 |   | C-5 |   | C-6 |   | OW-1 from PW-1 |   |
| Check | s at end / K0 |   | 1 |   | 1 |   | 1 |   | 1 |   | 1 |   | 1 |   | 1 |
| t (min) | t (hr) | k | s (ft/gpm) | k | s (ft/gpm) | k | s (ft/gpm) | k | s (ft/gpm) | k | s (ft/gpm) | k | s (ft/gpm) | k | s (ft/gpm) |
| 0.01 | 0.0002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0106 | 0.0002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0112 | 0.0002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0119 | 0.0002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0126 | 0.0002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0133 | 0.0002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0141 | 0.0002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.015 | 0.0002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0158 | 0.0003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0168 | 0.0003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0178 | 0.0003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0188 | 0.0003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.02 | 0.0003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0211 | 0.0004 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0224 | 0.0004 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0237 | 0.0004 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0251 | 0.0004 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0266 | 0.0004 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0282 | 0.0005 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0299 | 0.0005 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0316 | 0.0005 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0335 | 0.0006 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0355 | 0.0006 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0376 | 0.0006 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0398 | 0.0007 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0422 | 0.0007 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0447 | 0.0007 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0473 | 0.0008 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0501 | 0.0008 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.0531 | 0.0009 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0001 | 0 |
| 0.0562 | 0.0009 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0001 | 0 |
| 0.0596 | 0.001 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0001 | 0 |
| 0.0631 | 0.0011 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0001 | 0 |
| 0.0668 | 0.0011 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0002 | 0 |
| 0.0708 | 0.0012 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0002 | 0 |
| 0.075 | 0.0012 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0003 | 0.0001 |
| 0.0794 | 0.0013 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0003 | 0.0001 |
| 0.0841 | 0.0014 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0004 | 0.0001 |
| 0.0891 | 0.0015 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0005 | 0.0001 |
| 0.0944 | 0.0016 | 0.0001 | 0 | 0.0001 | 0 | 0.0001 | 0 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0.0006 | 0.0002 |
| 0.1 | 0.0017 | 0.0001 | 0 | 0.0001 | 0 | 0.0001 | 0 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0.0007 | 0.0002 |
| 0.1059 | 0.0018 | 0.0002 | 0 | 0.0001 | 0 | 0.0001 | 0 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0.0009 | 0.0002 |
| 0.1122 | 0.0019 | 0.0002 | 0 | 0.0001 | 0 | 0.0001 | 0 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0.001 | 0.0003 |
| 0.1189 | 0.002 | 0.0003 | 0.0001 | 0.0002 | 0 | 0.0002 | 0 | 0.0002 | 0 | 0 | 0 | 0 | 0 | 0.0012 | 0.0004 |
| 0.1259 | 0.0021 | 0.0004 | 0.0001 | 0.0002 | 0 | 0.0002 | 0 | 0.0002 | 0 | 0 | 0 | 0 | 0 | 0.0014 | 0.0004 |
| 0.1334 | 0.0022 | 0.0005 | 0.0001 | 0.0003 | 0.0001 | 0.0003 | 0.0001 | 0.0003 | 0.0001 | 0 | 0 | 0 | 0 | 0.0015 | 0.0005 |
| 0.1413 | 0.0024 | 0.0006 | 0.0001 | 0.0004 | 0.0001 | 0.0004 | 0.0001 | 0.0004 | 0.0001 | 0 | 0 | 0 | 0 | 0.0018 | 0.0006 |
| 0.1496 | 0.0025 | 0.0008 | 0.0002 | 0.0005 | 0.0001 | 0.0005 | 0.0001 | 0.0005 | 0.0001 | 0 | 0 | 0 | 0 | 0.002 | 0.0007 |
| 0.1585 | 0.0026 | 0.0009 | 0.0002 | 0.0006 | 0.0001 | 0.0006 | 0.0001 | 0.0006 | 0.0001 | 0 | 0 | 0 | 0 | 0.0022 | 0.0008 |
| 0.1679 | 0.0028 | 0.0011 | 0.0003 | 0.0008 | 0.0002 | 0.0008 | 0.0002 | 0.0008 | 0.0002 | 0 | 0 | 0 | 0 | 0.0025 | 0.001 |
| 0.1778 | 0.003 | 0.0014 | 0.0004 | 0.0009 | 0.0002 | 0.0009 | 0.0002 | 0.0009 | 0.0002 | 0 | 0 | 0 | 0 | 0.0027 | 0.0011 |
| 0.1884 | 0.0031 | 0.0016 | 0.0004 | 0.0011 | 0.0003 | 0.0011 | 0.0003 | 0.0011 | 0.0003 | 0 | 0 | 0 | 0 | 0.003 | 0.0013 |
| 0.1995 | 0.0033 | 0.0019 | 0.0005 | 0.0014 | 0.0004 | 0.0014 | 0.0004 | 0.0014 | 0.0004 | 0 | 0 | 0.0001 | 0 | 0.0032 | 0.0015 |
| 0.2113 | 0.0035 | 0.0022 | 0.0007 | 0.0016 | 0.0004 | 0.0016 | 0.0004 | 0.0016 | 0.0004 | 0 | 0 | 0.0001 | 0 | 0.0035 | 0.0017 |

… (227 more rows and more columns in the original file)

**Sheet: Fit\_Data**

| PUMPING TEST DATA AND FIT, ALL READINGS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Measured drawdown = depth to water less background mean less tide. Computed drawdown = Hantush-Jacob with the rate history at right. Readings from 2614\_PW-1\_PumpTest\_Apr2026.xlsx. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Depth to water (ft btoc) |   |   |   | Tide (ft) |   |   | Measured drawdown (ft) |   |   | Computed drawdown (ft) |   |   |
| Date/time | Elapsed (min) | Phase | PW-1 | OW-1 | OW-2 | OW-3 | OW-1 | OW-2 | OW-3 | OW-1 | OW-2 | OW-3 | OW-1 | OW-2 | OW-3 |
| RMS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-14 10:00 | 0 | Pumping | 12.76 | 13.29 | 12.98 | 12.48 | -0.022 | -0.0232 | -0.0239 | -0.0084 | 0.0022 | 0.0054 | 0 | 0 | 0 |
| 2026-04-14 10:00 | 0.25 | Pumping | 20.95 | 13.41 | 12.98 | 12.47 | -0.022 | -0.0233 | -0.024 | 0.1116 | 0.0022 | -0.0046 | 0.1069 | 0 | 0 |
| 2026-04-14 10:00 | 0.5 | Pumping | 21.5 | 13.62 | 12.98 | 12.47 | -0.0221 | -0.0233 | -0.024 | 0.3216 | 0.0022 | -0.0045 | 0.3048 | 0.0011 | 0 |
| 2026-04-14 10:00 | 0.75 | Pumping | 21.77 | 13.8 | 12.98 | 12.47 | -0.0221 | -0.0233 | -0.024 | 0.5017 | 0.0023 | -0.0045 | 0.4701 | 0.0074 | 0 |
| 2026-04-14 10:01 | 1 | Pumping | 21.92 | 13.94 | 13 | 12.48 | -0.0221 | -0.0234 | -0.0241 | 0.6417 | 0.0223 | 0.0055 | 0.6055 | 0.0203 | 0 |
| 2026-04-14 10:01 | 1.5 | Pumping | 22.14 | 14.15 | 13.04 | 12.48 | -0.0222 | -0.0234 | -0.0241 | 0.8518 | 0.0624 | 0.0056 | 0.8162 | 0.0604 | 0 |
| 2026-04-14 10:02 | 2 | Pumping | 22.19 | 14.33 | 13.09 | 12.48 | -0.0223 | -0.0235 | -0.0242 | 1.0318 | 0.1124 | 0.0057 | 0.9767 | 0.1096 | 0.0002 |
| 2026-04-14 10:02 | 2.5 | Pumping | 22.21 | 14.45 | 13.15 | 12.48 | -0.0224 | -0.0236 | -0.0243 | 1.1519 | 0.1725 | 0.0057 | 1.1061 | 0.1614 | 0.0009 |
| 2026-04-14 10:03 | 3 | Pumping | 22.35 | 14.55 | 13.19 | 12.49 | -0.0224 | -0.0236 | -0.0243 | 1.252 | 0.2125 | 0.0158 | 1.2144 | 0.2126 | 0.0023 |
| 2026-04-14 10:04 | 4 | Pumping | 22.49 | 14.72 | 13.29 | 12.5 | -0.0226 | -0.0238 | -0.0245 | 1.4221 | 0.3127 | 0.0259 | 1.389 | 0.3092 | 0.0082 |
| 2026-04-14 10:05 | 5 | Pumping | 22.46 | 14.84 | 13.39 | 12.49 | -0.0227 | -0.0239 | -0.0246 | 1.5423 | 0.4128 | 0.0161 | 1.5268 | 0.3963 | 0.0179 |
| 2026-04-14 10:06 | 6 | Pumping | 22.4 | 14.95 | 13.47 | 12.51 | -0.0228 | -0.024 | -0.0247 | 1.6524 | 0.4929 | 0.0362 | 1.625 | 0.4741 | 0.031 |
| 2026-04-14 10:07 | 7 | Pumping | 22.46 | 15.03 | 13.51 | 12.52 | -0.023 | -0.0241 | -0.0249 | 1.7325 | 0.5331 | 0.0463 | 1.7123 | 0.5424 | 0.0465 |
| 2026-04-14 10:08 | 8 | Pumping | 22.51 | 15.11 | 13.58 | 12.55 | -0.0231 | -0.0243 | -0.025 | 1.8127 | 0.6032 | 0.0765 | 1.7905 | 0.6038 | 0.0636 |
| 2026-04-14 10:09 | 9 | Pumping | 22.61 | 15.17 | 13.63 | 12.55 | -0.0232 | -0.0244 | -0.0251 | 1.8728 | 0.6533 | 0.0766 | 1.8606 | 0.66 | 0.0819 |
| 2026-04-14 10:10 | 10 | Pumping | 22.68 | 15.22 | 13.68 | 12.58 | -0.0234 | -0.0245 | -0.0253 | 1.9229 | 0.7034 | 0.1067 | 1.9239 | 0.7116 | 0.1007 |
| 2026-04-14 10:12 | 12 | Pumping | 22.8 | 15.34 | 13.78 | 12.62 | -0.0236 | -0.0248 | -0.0255 | 2.0432 | 0.8037 | 0.147 | 2.0346 | 0.804 | 0.1392 |
| 2026-04-14 10:14 | 14 | Pumping | 22.85 | 15.44 | 13.85 | 12.67 | -0.0239 | -0.025 | -0.0258 | 2.1434 | 0.8739 | 0.1973 | 2.1287 | 0.8847 | 0.1775 |
| 2026-04-14 10:16 | 16 | Pumping | 22.98 | 15.53 | 13.93 | 12.69 | -0.0241 | -0.0252 | -0.026 | 2.2337 | 0.9542 | 0.2175 | 2.2105 | 0.9562 | 0.2149 |
| 2026-04-14 10:18 | 18 | Pumping | 23.08 | 15.6 | 13.98 | 12.74 | -0.0244 | -0.0255 | -0.0263 | 2.3039 | 1.0044 | 0.2677 | 2.2828 | 1.0204 | 0.2511 |
| 2026-04-14 10:20 | 20 | Pumping | 23.1 | 15.66 | 14.03 | 12.77 | -0.0246 | -0.0257 | -0.0265 | 2.3642 | 1.0546 | 0.298 | 2.3475 | 1.0786 | 0.2859 |
| 2026-04-14 10:25 | 25 | Pumping | 23.27 | 15.8 | 14.16 | 12.86 | -0.0252 | -0.0262 | -0.0271 | 2.5048 | 1.1851 | 0.3886 | 2.4844 | 1.2036 | 0.3667 |
| 2026-04-14 10:30 | 30 | Pumping | 23.39 | 15.9 | 14.26 | 12.92 | -0.0258 | -0.0267 | -0.0276 | 2.6053 | 1.2856 | 0.4491 | 2.596 | 1.3071 | 0.4391 |
| 2026-04-14 10:35 | 35 | Pumping | 23.42 | 16 | 14.33 | 12.98 | -0.0263 | -0.0272 | -0.0281 | 2.7058 | 1.3561 | 0.5096 | 2.6898 | 1.3952 | 0.5042 |
| 2026-04-14 10:40 | 40 | Pumping | 23.54 | 16.08 | 14.42 | 13.05 | -0.0268 | -0.0276 | -0.0286 | 2.7863 | 1.4465 | 0.5801 | 2.7707 | 1.4718 | 0.5631 |
| 2026-04-14 10:45 | 45 | Pumping | 23.58 | 16.16 | 14.48 | 13.1 | -0.0272 | -0.028 | -0.0291 | 2.8668 | 1.5069 | 0.6305 | 2.8416 | 1.5394 | 0.6168 |
| 2026-04-14 10:50 | 50 | Pumping | 23.67 | 16.21 | 14.54 | 13.15 | -0.0276 | -0.0283 | -0.0294 | 2.9172 | 1.5673 | 0.6809 | 2.9047 | 1.5998 | 0.6659 |
| 2026-04-14 10:55 | 55 | Pumping | 23.69 | 16.26 | 14.59 | 13.19 | -0.028 | -0.0286 | -0.0298 | 2.9676 | 1.6176 | 0.7213 | 2.9614 | 1.6543 | 0.7111 |
| 2026-04-14 11:00 | 60 | Pumping | 23.8 | 16.31 | 14.64 | 13.23 | -0.0284 | -0.0289 | -0.0301 | 3.0179 | 1.6678 | 0.7616 | 3.0128 | 1.704 | 0.7529 |
| 2026-04-14 11:10 | 70 | Pumping | 23.87 | 16.42 | 14.73 | 13.31 | -0.0289 | -0.0293 | -0.0306 | 3.1285 | 1.7583 | 0.8421 | 3.103 | 1.7914 | 0.828 |
| 2026-04-14 11:20 | 80 | Pumping | 23.95 | 16.48 | 14.8 | 13.36 | -0.0293 | -0.0296 | -0.031 | 3.1889 | 1.8285 | 0.8925 | 3.1801 | 1.8663 | 0.8938 |
| 2026-04-14 11:30 | 90 | Pumping | 24.01 | 16.55 | 14.86 | 13.43 | -0.0296 | -0.0297 | -0.0312 | 3.2591 | 1.8886 | 0.9627 | 3.2471 | 1.9318 | 0.952 |
| 2026-04-14 11:40 | 100 | Pumping | 24.02 | 16.62 | 14.91 | 13.49 | -0.0297 | -0.0296 | -0.0312 | 3.3292 | 1.9385 | 1.0227 | 3.3063 | 1.9897 | 1.0042 |
| 2026-04-14 11:50 | 110 | Pumping | 24.09 | 16.66 | 14.96 | 13.54 | -0.0296 | -0.0293 | -0.031 | 3.3691 | 1.9882 | 1.0725 | 3.359 | 2.0414 | 1.0513 |
| 2026-04-14 12:00 | 120 | Pumping | 24.2 | 16.72 | 15.02 | 13.59 | -0.0293 | -0.0289 | -0.0307 | 3.4289 | 2.0478 | 1.1222 | 3.4065 | 2.0881 | 1.0941 |
| 2026-04-14 12:20 | 140 | Pumping | 24.23 | 16.79 | 15.08 | 13.64 | -0.0283 | -0.0274 | -0.0295 | 3.4978 | 2.1064 | 1.171 | 3.4889 | 2.1691 | 1.1693 |
| 2026-04-14 12:40 | 160 | Pumping | 24.31 | 16.85 | 15.16 | 13.73 | -0.0266 | -0.0254 | -0.0276 | 3.5561 | 2.1843 | 1.2591 | 3.5582 | 2.2375 | 1.2333 |
| 2026-04-14 13:00 | 180 | Pumping | 24.38 | 16.92 | 15.22 | 13.78 | -0.0242 | -0.0227 | -0.0251 | 3.6238 | 2.2416 | 1.3065 | 3.6176 | 2.2962 | 1.2887 |
| 2026-04-14 13:30 | 210 | Pumping | 24.46 | 17.02 | 15.3 | 13.86 | -0.0196 | -0.0175 | -0.0201 | 3.7192 | 2.3165 | 1.3816 | 3.6927 | 2.3705 | 1.3593 |
| 2026-04-14 14:00 | 240 | Pumping | 24.48 | 17.07 | 15.36 | 13.93 | -0.0139 | -0.0114 | -0.0141 | 3.7634 | 2.3703 | 1.4455 | 3.7549 | 2.4322 | 1.4183 |
| 2026-04-14 14:30 | 270 | Pumping | 24.65 | 17.14 | 15.43 | 13.97 | -0.0073 | -0.0046 | -0.0072 | 3.8269 | 2.4335 | 1.4787 | 3.8075 | 2.4843 | 1.4685 |
| 2026-04-14 15:00 | 300 | Pumping | 24.65 | 17.19 | 15.48 | 14.04 | -0.0003 | 0.0026 | 0.0001 | 3.8699 | 2.4763 | 1.5413 | 3.8526 | 2.5291 | 1.5117 |
| 2026-04-14 15:30 | 330 | Pumping | 24.69 | 17.23 | 15.52 | 14.08 | 0.0068 | 0.0097 | 0.0075 | 3.9028 | 2.5092 | 1.5739 | 3.8916 | 2.5678 | 1.5492 |
| 2026-04-14 16:00 | 360 | Pumping | 24.76 | 17.28 | 15.56 | 14.11 | 0.0136 | 0.0164 | 0.0146 | 3.946 | 2.5425 | 1.5969 | 3.9256 | 2.6017 | 1.5822 |
| 2026-04-14 17:00 | 420 | Pumping | 24.83 | 17.36 | 15.62 | 14.18 | 0.0249 | 0.027 | 0.0263 | 4.0147 | 2.5919 | 1.6551 | 3.9823 | 2.6581 | 1.6371 |
| 2026-04-14 18:00 | 480 | Pumping | 24.83 | 17.4 | 15.67 | 14.22 | 0.0313 | 0.0322 | 0.0329 | 4.0483 | 2.6367 | 1.6885 | 4.0273 | 2.7028 | 1.6809 |
| 2026-04-14 19:00 | 540 | Pumping | 24.88 | 17.44 | 15.72 | 14.25 | 0.0315 | 0.0311 | 0.0332 | 4.088 | 2.6879 | 1.7183 | 4.0636 | 2.739 | 1.7164 |
| 2026-04-14 20:00 | 600 | Pumping | 24.96 | 17.47 | 15.73 | 14.3 | 0.0259 | 0.024 | 0.0274 | 4.1237 | 2.7049 | 1.7741 | 4.0935 | 2.7687 | 1.7456 |
| 2026-04-14 21:00 | 660 | Pumping | 24.92 | 17.47 | 15.76 | 14.31 | 0.0158 | 0.013 | 0.017 | 4.1337 | 2.7459 | 1.7944 | 4.1182 | 2.7934 | 1.7699 |
| 2026-04-14 22:00 | 720 | Pumping | 24.95 | 17.48 | 15.77 | 14.3 | 0.0039 | 0.0007 | 0.0049 | 4.1556 | 2.7682 | 1.7966 | 4.1388 | 2.814 | 1.7902 |
| 2026-04-14 23:00 | 780 | Pumping | 24.98 | 17.49 | 15.76 | 14.31 | -0.007 | -0.01 | -0.0063 | 4.1765 | 2.7689 | 1.8178 | 4.1563 | 2.8314 | 1.8073 |
| 2026-04-15 | 840 | Pumping | 24.97 | 17.5 | 15.78 | 14.34 | -0.0145 | -0.0167 | -0.014 | 4.194 | 2.7956 | 1.8555 | 4.1711 | 2.8462 | 1.822 |
| 2026-04-15 01:00 | 900 | Pumping | 24.99 | 17.5 | 15.8 | 14.34 | -0.017 | -0.0182 | -0.0168 | 4.1966 | 2.8171 | 1.8582 | 4.1837 | 2.8587 | 1.8344 |
| 2026-04-15 02:00 | 960 | Pumping | 25.06 | 17.54 | 15.8 | 14.35 | -0.0145 | -0.0145 | -0.0144 | 4.2341 | 2.8134 | 1.8659 | 4.2145 | 2.8808 | 1.8501 |

… (130 more rows and more columns in the original file)

## 2614\_Stage1\_LevelMap.pdf

[Open the file](output/2614_Stage1_LevelMap.pdf) · PDF, 336 KB

```
-14
-14
-14
-14
-12
-12
-11
-12
-13
-13
-15
-15
-16
-16
-16
-16
C-1  El. -14.4
C-2  El. -14.2
C-3  El. -14.2
C-4  El. -14.3
C-5  El. -15.8
C-6  El. -15.9
N-1  19.8 ft drawdown
N-2  18.9 ft drawdown
N-4  19.4 ft drawdown
STAGE 1 STEADY LEVELS
Water level in the sand and gravel, ft NAVD88
8 wells at 45 gpm each, 360 gpm total. Static level El. +5.5.
Stage 1 lasts from pumps-on until the elevator pit slab
and walls reach strength.
Control points
Point
Location
Level
Target
Below target
C-1
SW corner
-14.4
-10.0
4.4 ft
C-2
SE corner
-14.2
-10.0
4.2 ft
C-3
NE corner
-14.2
-10.0
4.2 ft
C-4
NW corner
-14.3
-10.0
4.3 ft
C-5
Center of dig
-15.8
-10.0
5.8 ft
C-6
Elevator pit
-15.9
-14.0
1.9 ft
Neighbors
Point
Structure
Drawdown
Over 12 ft?
N-1
2-story apts
19.8 ft
YES
N-2
Duplex
18.9 ft
YES
N-3
School
10.2 ft
No
N-4
3-story condos
19.4 ft
YES
N-5
Warehouse
8.3 ft
No
Over 12 ft: settlement markers and baseline survey before pumping.
Area map: steady drawdown, ft below El. +5.5
Level contour, 1 ft (thin: 0.5 ft)
El. -14, pit target. All of the dig is inside it.
Area map: 12 ft drawdown
Well
Control point
Neighbor point
1. Computed levels, not measured. Leaky confined (Hantush-Jacob) model fitted
    to the April 2026 PW-1 test: T 1,060 ft²/day, S 0.00142, leakance 0.00297/day.
2. Not the perched water in the shallow sand. That goes to sumps.
3. Levels next to a well are lower than the last contour, about El. -20.
4. Base: Sheet D-1 Rev 2, 4/30/2026. Criteria: Mesa Verdugo letter, 4/28/2026.
CENTINELA GROUNDWATER CONTROL, INC.
2614 Beethoven Street Apartments, Del Rey, Los Angeles, CA
STAGE 1 LEVEL MAP
Job 2614      May 2026      Project grid, ft      NAVD88
Scale: 1 in. = 20 ft (11x17)
Drawn:                              Checked:
BEETHOVEN ST
100 ft
SITE
```
