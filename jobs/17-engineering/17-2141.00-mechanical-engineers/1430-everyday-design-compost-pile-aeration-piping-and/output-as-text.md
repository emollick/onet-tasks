# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Pad2\_aeration\_calcs.xlsx

[Open the file](output/Pad2_aeration_calcs.xlsx) · Excel workbook, 77 KB

**Sheet: Summary**

| Pad 2 aeration: results |   |   |   |
|---|---|---|---|
| Grove Station Organics, Pad 2 aeration    Job 26-041    Reedy Shoals Engineering, LLC |   |   |   |
| Operator settings | Days 1 to 10 | Days 11 to 28 | Notes |
| Drive setting (Hz) | 57 | 32 | Same in every bay |
| Air needed per bay (cfm) | 1000 | 500 | Actual cfm at the blower inlet |
| Air delivered at the setting (cfm) | 1000 | 507.5 | 95°F day, settled pile |
| Blower static pressure (in. w.c.) | 4.7947 | 1.5252 |   |
| Expected reading at the header tap (in. w.c.) | 3.6397 | 1.2355 | A rising reading at the same Hz points to plugged holes or a wet pile |
| Design, each bay | Selection |   | Notes |
| Blower | HPB-12 |   | 2 hp, HVD-20-1P drive. Four blowers, one model |
| Spare static pressure at Days 1 to 10 | 0.1365 |   | At 60 Hz. 10% minimum |
| Perforated pipes | 4 x 6 in. DR 17 |   | P06-17, 52 ft 11 in. finished length with pulling cap |
| Holes | 1/2 in. at 12 in. |   | Two rows, 45° each side of bottom, 39 stations, 78 holes per pipe |
| Header | 8 in. DR 17 |   | P08-17, fed at the center |
| Flow spread along a pipe, worst | 0.0277 |   | 10% maximum |
| Flow spread pipe to pipe, worst | 0.0474 |   | 10% maximum |
| Velocity in perforated pipes | 1363.03 |   | 2,000 fpm maximum |
| Velocity in header | 1608.66 |   | 2,500 fpm maximum |
| Pressure budget (in. w.c.) | Days 1 to 10 | Days 11 to 28 | Notes |
| Pile: chips, mix and cover | 2.5012 | 0.9481 | Settled mix (specimen M-3) |
| Pipe and holes | 0.9343 | 0.2364 |   |
| Header and turn into pipe | 0.2675 | 0.0673 |   |
| Feed tee, elbow and coupling | 0.9529 | 0.2388 |   |
| Inlet hood | 0.1388 | 0.0347 |   |
| Total | 4.7947 | 1.5252 |   |
| All design checks | All OK |   |   |
| Prepared by: | \_\_\_\_\_\_\_\_\_\_\_\_\_\_ | Date: \_\_\_\_\_\_\_\_ |   |
| Checked by: | \_\_\_\_\_\_\_\_\_\_\_\_\_\_ | Date: \_\_\_\_\_\_\_\_ |   |

**Sheet: Checks**

| Design checks against the letter and the call notes |   |   |   |   |
|---|---|---|---|---|
| Grove Station Organics, Pad 2 aeration    Job 26-041    Reedy Shoals Engineering, LLC |   |   |   |   |
| Requirement | Design | Limit | Result | Source |
| Spare static pressure at Days 1 to 10 rate, 95°F | 0.1365 | 0.1 | OK | Johnston letter |
| Airflow spread, first hole to last, Days 1 to 10 | 0.0277 | 0.1 | OK | Johnston letter |
| Airflow spread, first hole to last, Days 11 to 28 | 0.0213 | 0.1 | OK | Johnston letter |
| Airflow spread, pipe to pipe, Days 1 to 10 | 0.0474 | 0.1 | OK | Johnston letter |
| Airflow spread, pipe to pipe, Days 11 to 28 | 0.0463 | 0.1 | OK | Johnston letter |
| Hole diameter (in.) | 0.5 | 0.375 | OK | Johnston letter |
| Hole spacing (in.) | 12 | 12 | OK | Johnston letter |
| Last hole to toe (ft) | 8 | 8 | OK | Johnston letter |
| Velocity in perforated pipes (fpm) | 1363.03 | 2000 | OK | Johnston letter |
| Velocity in the header (fpm) | 1608.66 | 2500 | OK | Johnston letter |
| Pipe past the toe (in.) | 20 | 18 | OK | Call notes |
| Pipe end inside bay walls, warm (ft from back wall) | 51.963 | 54 | OK | Call notes, C-1 |
| Pipe finished length (in.) | 635 | 636 | OK | Blue Ridge stock list |
| Coupling offset without shim (in.) | 1 | 1 | OK | Blue Ridge stock list |
| Clear walkway along fence (in.) | 50.5 | 30 | OK | Call notes |
| Motor size (hp) | 2 | 3 | OK | Call notes |
| Motor load, worst case (bhp) | 1.6687 | 2 | OK | Halvorsen bulletin |
| Drive input current x 1.25 (A) | 16.5 | 30 | OK | Call notes: 30 A two-pole space each |
| Days 1 to 10 setting (Hz) | 57 | 60 | OK | Halvorsen bulletin |
| Days 11 to 28 setting (Hz) | 32 | 15 | OK | Halvorsen bulletin |
| Air delivered at Days 1 to 10 setting (cfm) | 1000 | 1000 | OK | Johnston letter |
| Air delivered at Days 11 to 28 setting (cfm) | 507.5 | 500 | OK | Johnston letter |
| Blue Ridge items short of stock | 0 | 0 | OK | Blue Ridge stock list |
| Pipe load against buckling (psi) | 2.0877 | 3.6736 | OK | Half of the buckling pressure |
| The 8 in. feed between the blower and the header tee carries the full flow at about 3,200 fpm. It is treated as the blower connection, not the header. Its losses are in the pressure budget. |   |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |
|---|---|---|---|
| Yellow cells are inputs. Everything else in the workbook calculates from them. |   |   |   |
| Pile and air | Value | Unit | Source or basis |
| Mix per bay | 200 | cy | Johnston letter 8/6/2026 |
| Air rate, Days 1 to 10 | 5 | cfm/cy | Johnston letter. Actual cfm at the blower inlet |
| Air rate, Days 11 to 28 | 2.5 | cfm/cy | Johnston letter |
| Footprint for air flux | 900 | sf | Johnston letter (20 ft x 45 ft) |
| Mix depth | 6 | ft | Johnston letter |
| Cover depth | 1 | ft | Johnston letter |
| Chip base depth | 1 | ft | Johnston letter. Full depth is counted, although the pipes sit inside it |
| Minimum spare static pressure, Days 1 to 10 | 0.1 |   | Johnston letter |
| Air flow per bay, Days 1 to 10 | 1000 | cfm | Calculated |
| Air flow per bay, Days 11 to 28 | 500 | cfm | Calculated |
| Air density | Value | Unit | Source or basis |
| Design air temperature | 95 | °F | Johnston letter |
| Site elevation | 875.4 | ft | As-built C-1 spot elevations |
| Density factor, site air / standard air | 0.9251 |   | (530/(460+T)) x standard-atmosphere pressure ratio. Blower ratings are at 0.075 lb/cu ft |
| Air density at the blower inlet | 0.0694 | lb/cu ft | Calculated |
| Air viscosity | 0 | lb/ft-s | Air at 95°F |
| Aeration pipes (laterals) | Value | Unit | Source or basis |
| Pipes per bay | 4 |   | Call notes 8/12: one through each wall opening |
| Lateral inside diameter, P06-17 | 5.799 | in. | Blue Ridge stock list |
| Lateral outside diameter | 6.625 | in. | Blue Ridge stock list |
| Hole diameter | 0.5 | in. | SELECTED. Minimum 3/8 in. per Johnston letter. See Holes sheet |
| Rows of holes | 2 |   | Johnston letter |
| Hole spacing along the pipe | 12 | in. | SELECTED. Maximum 12 in. per Johnston letter |
| First hole from inside face of back wall | 4 | ft | Johnston letter |
| Toe from inside face of back wall | 50 | ft | Johnston letter |
| Last hole clear of the toe, minimum | 8 | ft | Johnston letter |
| Hole stations per pipe | 39 |   | Calculated |
| Holes per pipe | 78 |   | Calculated |
| Hole discharge coefficient | 0.62 |   | Sharp-edged hole. Tested from 0.60 to 0.80 on the Holes sheet |
| Static regain factor along the pipe | 1 |   | Full recovery of velocity pressure as air leaves the pipe. Tested from 0.5 to 1.4 (Holes sheet) |
| Pipe roughness | 0.0001 | ft | Ten times new smooth plastic, to allow for hole burrs and film |
| Header and feed | Value | Unit | Source or basis |
| Header and feed inside diameter, P08-17 | 7.549 | in. | Blue Ridge stock list |
| Header outside diameter | 8.625 | in. | Blue Ridge stock list |
| Pipe spacing | 5 | ft | As-built C-1 (openings 5 ft on center) |
| Feed tee loss coefficient | 1.1 |   | On feed velocity pressure. Feed enters the branch and splits both ways |
| 90° elbow loss coefficient | 0.42 |   | 30 pipe diameters equivalent, fully turbulent |
| Blower coupling loss coefficient | 0.05 |   | 8.00 in. stub to 7.55 in. bore |
| Feed pipe length | 1 | ft | Riser spool plus 6 in. horizontal piece |
| Inlet hood IH-8 drop at 1,000 cfm, standard air | 0.15 | in. w.c. | Halvorsen bulletin HPB-3500, page 3 |
| Velocity limit, perforated pipes | 2000 | fpm | Johnston letter |
| Velocity limit, header | 2500 | fpm | Johnston letter |
| Uniformity limit | 0.1 |   | Johnston letter. Applied as (highest - lowest) / average |
| Method: velocity pressure VP = (V/4005)^2 x density factor. Pipe friction by Darcy with the Swamee-Jain friction factor. Pile resistance by power-law fit of the column tests. Losses are added as total pressure. Blower inlet and outlet are the same size, so the sum equals the static pressure across … |   |   |   |

**Sheet: Pile**

| Pile resistance from the June column tests |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Grove Station Organics, Pad 2 aeration    Job 26-041    Reedy Shoals Engineering, LLC |   |   |   |   |   |   |   |   |   |   |
| Material | Run | Flow (cfm) | P1 (in. w.c.) | P2 (in. w.c.) | Flux (fpm) | Drop (in. w.c. per ft) | ln flux | ln drop | Column area, sf | 3.1416 |
| Mix, surcharged (M-3) | 13 | 1.6 | 0.43 | 0.06 | 0.5093 | 0.1233 | -0.6747 | -2.0929 | Tap spacing, ft | 3 |
| Mix, surcharged (M-3) | 14 | 3.2 | 1.16 | 0.17 | 1.0186 | 0.33 | 0.0184 | -1.1087 |   |   |
| Mix, surcharged (M-3) | 15 | 4.6 | 1.92 | 0.27 | 1.4642 | 0.55 | 0.3813 | -0.5978 |   |   |
| Mix, surcharged (M-3) | 16 | 6.1 | 2.87 | 0.41 | 1.9417 | 0.82 | 0.6636 | -0.1985 |   |   |
| Mix, surcharged (M-3) | 17 | 9.5 | 5.35 | 0.76 | 3.0239 | 1.53 | 1.1066 | 0.4253 |   |   |
| Mix, surcharged (M-3) | 18 | 12.2 | 7.44 | 1.06 | 3.8834 | 2.1267 | 1.3567 | 0.7546 |   |   |
| Cover (C-1) | 19 | 1.6 | 0.31 | 0.04 | 0.5093 | 0.09 | -0.6747 | -2.4079 |   |   |
| Cover (C-1) | 20 | 3.1 | 0.77 | 0.11 | 0.9868 | 0.22 | -0.0133 | -1.5141 |   |   |
| Cover (C-1) | 21 | 4.8 | 1.36 | 0.19 | 1.5279 | 0.39 | 0.4239 | -0.9416 |   |   |
| Cover (C-1) | 22 | 6.1 | 1.9 | 0.27 | 1.9417 | 0.5433 | 0.6636 | -0.61 |   |   |
| Cover (C-1) | 23 | 9.4 | 3.4 | 0.49 | 2.9921 | 0.97 | 1.096 | -0.0305 |   |   |
| Chip base (W-1) | 24 | 6.3 | 0.13 | 0.02 | 2.0054 | 0.0367 | 0.6958 | -3.3059 |   |   |
| Chip base (W-1) | 25 | 9.2 | 0.23 | 0.03 | 2.9285 | 0.0667 | 1.0745 | -2.7081 |   |   |
| Chip base (W-1) | 26 | 12.5 | 0.39 | 0.06 | 3.9789 | 0.11 | 1.381 | -2.2073 |   |   |
| Chip base (W-1) | 27 | 18.8 | 0.74 | 0.11 | 5.9842 | 0.21 | 1.7891 | -1.5606 |   |   |
| Fit: drop per ft = a x flux^n | a | n | Depth (ft) | Drop at Days 1 to 10 (in. w.c.) | Drop at Days 11 to 28 (in. w.c.) | Worst fit error |   |   |   |   |
| Mix, surcharged (M-3) | 0.3206 | 1.4052 | 6 | 2.2305 | 0.8421 | 0.0145 |   |   |   |   |
| Cover (C-1) | 0.2227 | 1.3413 | 1 | 0.2565 | 0.1012 | 0.0082 |   |   |   |   |
| Chip base (W-1) | 0.012 | 1.599 | 1 | 0.0142 | 0.0047 | 0.0057 |   |   |   |   |
| Pile total |   |   |   | 2.5012 | 0.9481 |   |   |   |   |   |
| Air flux at Days 1 to 10 | 1.1111 | fpm |   |   |   |   |   |   |   |   |
| Air flux at Days 11 to 28 | 0.5556 | fpm |   |   |   |   |   |   |   |   |
| The surcharged specimen M-3 is used for both periods, as Ms. Johnston asks. Both design fluxes fall inside the tested range for the mix and the cover. The chip base was tested only above 2 fpm, so its drop is extrapolated, but it is under 0.02 in. w.c. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Laterals**

| Flow along one perforated pipe |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grove Station Organics, Pad 2 aeration    Job 26-041    Reedy Shoals Engineering, LLC |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Days 1 to 10 |   |   |   |   |   |   |   | Days 11 to 28 |   |   |   |   |   |
| Station | From wall (ft) | Flow arriving (cfm) | Velocity (fpm) | VP (in. w.c.) | Re | f | Static vs first hole (in. w.c.) | Hole drop (in. w.c.) | Flow per hole (cfm) | Flow arriving (cfm) | Velocity (fpm) | VP (in. w.c.) | Re | f | Static vs first hole (in. w.c.) |
| 1 | 4 | 250 | 1363.03 | 0.1072 | 59648.6 | 0.0204 | 0 | 0.8034 | 3.1551 | 125 | 681.516 | 0.0268 | 29824.3 | 0.0237 | 0 |
| 2 | 5 | 243.59 | 1328.08 | 0.1017 | 58119.2 | 0.0205 | 0.0011 | 0.8045 | 3.1573 | 121.795 | 664.042 | 0.0254 | 29059.6 | 0.0239 | 0.0001 |
| 3 | 6 | 237.179 | 1293.13 | 0.0964 | 56589.7 | 0.0206 | 0.0023 | 0.8056 | 3.1596 | 118.59 | 646.567 | 0.0241 | 28294.9 | 0.024 | 0.0002 |
| 4 | 7 | 230.769 | 1258.18 | 0.0913 | 55060.3 | 0.0208 | 0.0035 | 0.8069 | 3.162 | 115.385 | 629.092 | 0.0228 | 27530.1 | 0.0242 | 0.0004 |
| 5 | 8 | 224.359 | 1223.23 | 0.0863 | 53530.8 | 0.0209 | 0.0048 | 0.8081 | 3.1645 | 112.18 | 611.617 | 0.0216 | 26765.4 | 0.0243 | 0.0005 |
| 6 | 9 | 217.949 | 1188.29 | 0.0814 | 52001.4 | 0.021 | 0.0061 | 0.8095 | 3.1671 | 108.974 | 594.143 | 0.0204 | 26000.7 | 0.0245 | 0.0007 |
| 7 | 10 | 211.538 | 1153.34 | 0.0767 | 50471.9 | 0.0211 | 0.0074 | 0.8108 | 3.1697 | 105.769 | 576.668 | 0.0192 | 25236 | 0.0247 | 0.0009 |
| 8 | 11 | 205.128 | 1118.39 | 0.0721 | 48942.5 | 0.0213 | 0.0089 | 0.8122 | 3.1725 | 102.564 | 559.193 | 0.018 | 24471.2 | 0.0248 | 0.0011 |
| 9 | 12 | 198.718 | 1083.44 | 0.0677 | 47413 | 0.0214 | 0.0103 | 0.8137 | 3.1753 | 99.359 | 541.718 | 0.0169 | 23706.5 | 0.025 | 0.0014 |
| 10 | 13 | 192.308 | 1048.49 | 0.0634 | 45883.6 | 0.0216 | 0.0118 | 0.8151 | 3.1781 | 96.1538 | 524.244 | 0.0159 | 22941.8 | 0.0252 | 0.0016 |
| 11 | 14 | 185.897 | 1013.54 | 0.0592 | 44354.1 | 0.0217 | 0.0132 | 0.8166 | 3.1811 | 92.9487 | 506.769 | 0.0148 | 22177 | 0.0254 | 0.0019 |
| 12 | 15 | 179.487 | 978.588 | 0.0552 | 42824.6 | 0.0219 | 0.0148 | 0.8181 | 3.184 | 89.7436 | 489.294 | 0.0138 | 21412.3 | 0.0256 | 0.0021 |
| 13 | 16 | 173.077 | 943.638 | 0.0514 | 41295.2 | 0.0221 | 0.0163 | 0.8197 | 3.187 | 86.5385 | 471.819 | 0.0128 | 20647.6 | 0.0259 | 0.0024 |
| 14 | 17 | 166.667 | 908.689 | 0.0476 | 39765.7 | 0.0222 | 0.0178 | 0.8212 | 3.19 | 83.3333 | 454.344 | 0.0119 | 19882.9 | 0.0261 | 0.0027 |
| 15 | 18 | 160.256 | 873.739 | 0.044 | 38236.3 | 0.0224 | 0.0194 | 0.8228 | 3.193 | 80.1282 | 436.87 | 0.011 | 19118.1 | 0.0264 | 0.003 |
| 16 | 19 | 153.846 | 838.79 | 0.0406 | 36706.8 | 0.0226 | 0.0209 | 0.8243 | 3.196 | 76.9231 | 419.395 | 0.0101 | 18353.4 | 0.0266 | 0.0033 |
| 17 | 20 | 147.436 | 803.84 | 0.0373 | 35177.4 | 0.0229 | 0.0225 | 0.8259 | 3.199 | 73.7179 | 401.92 | 0.0093 | 17588.7 | 0.0269 | 0.0036 |
| 18 | 21 | 141.026 | 768.89 | 0.0341 | 33647.9 | 0.0231 | 0.024 | 0.8274 | 3.202 | 70.5128 | 384.445 | 0.0085 | 16824 | 0.0272 | 0.0039 |
| 19 | 22 | 134.615 | 733.941 | 0.0311 | 32118.5 | 0.0233 | 0.0256 | 0.8289 | 3.2049 | 67.3077 | 366.97 | 0.0078 | 16059.2 | 0.0275 | 0.0043 |
| 20 | 23 | 128.205 | 698.991 | 0.0282 | 30589 | 0.0236 | 0.0271 | 0.8304 | 3.2079 | 64.1026 | 349.496 | 0.007 | 15294.5 | 0.0279 | 0.0046 |
| 21 | 24 | 121.795 | 664.042 | 0.0254 | 29059.6 | 0.0239 | 0.0286 | 0.8319 | 3.2107 | 60.8974 | 332.021 | 0.0064 | 14529.8 | 0.0282 | 0.0049 |
| 22 | 25 | 115.385 | 629.092 | 0.0228 | 27530.1 | 0.0242 | 0.03 | 0.8334 | 3.2136 | 57.6923 | 314.546 | 0.0057 | 13765.1 | 0.0286 | 0.0052 |
| 23 | 26 | 108.974 | 594.143 | 0.0204 | 26000.7 | 0.0245 | 0.0315 | 0.8348 | 3.2163 | 54.4872 | 297.071 | 0.0051 | 13000.3 | 0.0291 | 0.0055 |
| 24 | 27 | 102.564 | 559.193 | 0.018 | 24471.2 | 0.0248 | 0.0329 | 0.8362 | 3.219 | 51.2821 | 279.596 | 0.0045 | 12235.6 | 0.0295 | 0.0058 |
| 25 | 28 | 96.1538 | 524.244 | 0.0159 | 22941.8 | 0.0252 | 0.0342 | 0.8376 | 3.2216 | 48.0769 | 262.122 | 0.004 | 11470.9 | 0.03 | 0.0061 |
| 26 | 29 | 89.7436 | 489.294 | 0.0138 | 21412.3 | 0.0256 | 0.0355 | 0.8389 | 3.2241 | 44.8718 | 244.647 | 0.0035 | 10706.2 | 0.0306 | 0.0064 |
| 27 | 30 | 83.3333 | 454.344 | 0.0119 | 19882.9 | 0.0261 | 0.0368 | 0.8402 | 3.2266 | 41.6667 | 227.172 | 0.003 | 9941.44 | 0.0312 | 0.0067 |
| 28 | 31 | 76.9231 | 419.395 | 0.0101 | 18353.4 | 0.0266 | 0.038 | 0.8414 | 3.2289 | 38.4615 | 209.697 | 0.0025 | 9176.71 | 0.0319 | 0.007 |
| 29 | 32 | 70.5128 | 384.445 | 0.0085 | 16824 | 0.0272 | 0.0391 | 0.8425 | 3.2311 | 35.2564 | 192.223 | 0.0021 | 8411.98 | 0.0327 | 0.0072 |
| 30 | 33 | 64.1026 | 349.496 | 0.007 | 15294.5 | 0.0279 | 0.0402 | 0.8436 | 3.2331 | 32.0513 | 174.748 | 0.0018 | 7647.26 | 0.0336 | 0.0075 |
| 31 | 34 | 57.6923 | 314.546 | 0.0057 | 13765.1 | 0.0286 | 0.0412 | 0.8446 | 3.235 | 28.8462 | 157.273 | 0.0014 | 6882.53 | 0.0346 | 0.0077 |
| 32 | 35 | 51.2821 | 279.596 | 0.0045 | 12235.6 | 0.0295 | 0.0421 | 0.8455 | 3.2368 | 25.641 | 139.798 | 0.0011 | 6117.81 | 0.0358 | 0.0079 |
| 33 | 36 | 44.8718 | 244.647 | 0.0035 | 10706.2 | 0.0306 | 0.043 | 0.8463 | 3.2384 | 22.4359 | 122.323 | 0.0009 | 5353.08 | 0.0372 | 0.0081 |
| 34 | 37 | 38.4615 | 209.697 | 0.0025 | 9176.71 | 0.0319 | 0.0437 | 0.8471 | 3.2398 | 19.2308 | 104.849 | 0.0006 | 4588.35 | 0.039 | 0.0083 |
| 35 | 38 | 32.0513 | 174.748 | 0.0018 | 7647.26 | 0.0336 | 0.0444 | 0.8477 | 3.2411 | 16.0256 | 87.3739 | 0.0004 | 3823.63 | 0.0413 | 0.0085 |
| 36 | 39 | 25.641 | 139.798 | 0.0011 | 6117.81 | 0.0358 | 0.0449 | 0.8483 | 3.2421 | 12.8205 | 69.8991 | 0.0003 | 3058.9 | 0.0443 | 0.0086 |
| 37 | 40 | 19.2308 | 104.849 | 0.0006 | 4588.35 | 0.039 | 0.0454 | 0.8487 | 3.243 | 9.6154 | 52.4243 | 0.0002 | 2294.18 | 0.0279 | 0.0087 |
| 38 | 41 | 12.8205 | 69.8991 | 0.0003 | 3058.9 | 0.0443 | 0.0457 | 0.8491 | 3.2436 | 6.4103 | 34.9496 | 0.0001 | 1529.45 | 0.0418 | 0.0088 |
| 39 | 42 | 6.4103 | 34.9496 | 0.0001 | 1529.45 | 0.0418 | 0.0459 | 0.8493 | 3.244 | 3.2051 | 17.4748 | 0 | 764.726 | 0.0837 | 0.0088 |
| Average pressure drop through a hole (in. w.c.) |   |   |   |   |   |   |   | 0.829 |   |   |   |   |   |   |   |
| Total flow check: sum of holes / design flow |   |   |   |   |   |   |   | 1 |   |   |   |   |   |   |   |
| Hole flow spread along the pipe, (high - low) / average |   |   |   |   |   |   |   | 0.0277 |   |   |   |   |   |   |   |
| Friction, header tee to first hole (5.25 ft) |   |   |   |   |   |   |   | 0.0238 |   |   |   |   |   |   |   |
| Total pressure needed at the pipe inlet, above pile base (in. w.c.) |   |   |   |   |   |   |   | 0.9343 |   |   |   |   |   |   |   |
| Pressure rises toward the far end because air slows as it leaves (regain) and friction is small. Pressure in the chip base outside the pipe is taken as uniform. That is the severe case for uniformity, since pile resistance evens out the flow. "Flow arriving" assumes equal hole flow; an independent … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Losses**

| Header, feed and system pressure |   |   |   |
|---|---|---|---|
| Grove Station Organics, Pad 2 aeration    Job 26-041    Reedy Shoals Engineering, LLC |   |   |   |
| Item | Days 1 to 10 | Days 11 to 28 | Basis |
| Velocities (fpm) |   |   |   |
| Perforated pipe at the inlet | 1363.03 | 681.516 | Limit 2,000 fpm |
| Header, each side of the feed tee | 1608.66 | 804.329 | Half the bay flow each way. Limit 2,500 fpm |
| Header, between the inner and outer pipes | 804.329 | 402.164 | One pipe |
| Blower feed, 8 in. riser into the tee | 3217.32 | 1608.66 | Full flow. Above 2,500 fpm, but this is the blower connection, not the header. The blower outlet is itself 8.00 in. The loss is counted below |
| Velocity pressures (in. w.c.) |   |   |   |
| Perforated pipe | 0.1072 | 0.0268 |   |
| Header, each side of the feed tee | 0.1493 | 0.0373 |   |
| Header, between the inner and outer pipes | 0.0373 | 0.0093 |   |
| Blower feed | 0.597 | 0.1493 |   |
| Friction factors |   |   |   |
| Header, each side of the feed tee | 0.0186 | 0.0215 | Swamee-Jain |
| Header, between the inner and outer pipes | 0.0215 | 0.0252 |   |
| Blower feed | 0.0165 | 0.0186 |   |
| Pressure budget (in. w.c.) |   |   |   |
| Inlet hood | 0.1388 | 0.0347 | Bulletin: varies with flow squared |
| Blower coupling, elbow and feed pipe | 0.2962 | 0.0746 |   |
| Feed tee | 0.6567 | 0.1642 |   |
| Header friction to the inner pipe | 0.0111 | 0.0032 | 2.5 ft |
| Turn from the header into the inner pipe | 0.2564 | 0.0641 | Header velocity pressure is lost, then the pipe velocity pressure is lost at the turn |
| Pipe and holes | 0.9343 | 0.2364 | Laterals sheet |
| Pile: chips, mix and cover | 2.5012 | 0.9481 | Pile sheet |
| Static pressure required across the blower | 4.7947 | 1.5252 | At site air density |
| Expected gauge reading at the header tap | 3.6397 | 1.2355 | Static in the header between the inner and outer pipes, pile settled, warm day |
| Pipe to pipe balance |   |   |   |
| Outer pipe: extra header loss (in. w.c.) | 0.0213 | 0.0056 | Run of inner tee plus 5 ft of header |
| Outer pipe: turn from the header (in. w.c.) | 0.1445 | 0.0361 | Slower header flow, so less is lost than at the inner pipe |
| Pressure advantage of the outer pipe (in. w.c.) | 0.0906 | 0.0224 |   |
| Pipe flow spread, (high - low) / average | 0.0474 | 0.0463 | Flow varies with the square root of pressure. Pile pressure taken as equal under all four pipes, the severe case |
| Highest to lowest hole anywhere in the bay | 0.0764 | 0.0686 | Pipe to pipe and along-the-pipe spreads combined |
| Higher of the two pipe paths is the inner pipe, so the budget follows it. The drop into each pipe uses the common dividing-tee relation, loss = header VP + branch VP. |   |   |   |

**Sheet: Holes**

| Hole size and pipe size options |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Grove Station Organics, Pad 2 aeration    Job 26-041    Reedy Shoals Engineering, LLC |   |   |   |   |   |   |
| Hole diameter | Hole drop, Days 1-10 (in. w.c.) | Spread along the pipe | Pipe to pipe spread | Blower SP needed (in. w.c.) | HPB-12 spare SP | Result |
| 0.375 | 2.6201 | 0.0088 | 0.0165 | 6.5858 | -0.1726 | No: less than 10% spare pressure |
| 0.4375 | 1.4143 | 0.0164 | 0.0294 | 5.38 | 0.0128 | No: less than 10% spare pressure |
| 0.5 | 0.829 | 0.0282 | 0.0474 | 4.7947 | 0.1365 | SELECTED |
| 0.5625 | 0.5176 | 0.0456 | 0.0703 | 4.4832 | 0.2154 | Meets both limits |
| 0.625 | 0.3396 | 0.0706 | 0.0972 | 4.3052 | 0.2657 | Meets both limits |
| 1/2 in. is selected. It leaves more than 10% spare pressure and keeps the flow even. 9/16 in. also meets the limits, with about 0.3 in. w.c. less blower pressure, but its spread can pass 10% if the holes flow better and the regain is stronger than assumed (last case below). 1/2 in. stays under 10% … |   |   |   |   |   |   |
| Sensitivity of the spread to the assumed coefficients (fixed values from a separate step-by-step solution, within 1% of the figures above) |   |   |   |   |   |   |
| Case, Days 1 to 10 | 1/2 in. along pipe | 1/2 in. pipe to pipe | 9/16 in. along pipe | 9/16 in. pipe to pipe | 1/2 in. spare SP | Note |
| Base case: hole coefficient 0.62, regain 1.0 | 0.024 | 0.043 | 0.038 | 0.062 | 0.1476 |   |
| Hole coefficient 0.60 | 0.023 | 0.041 | 0.036 | 0.059 | 0.134 |   |
| Hole coefficient 0.80 | 0.04 | 0.063 | 0.063 | 0.086 | 0.2334 |   |
| Regain 0.5 | 0.008 | 0.042 | 0.013 | 0.059 | 0.139 |   |
| Regain 1.4 | 0.049 | 0.045 | 0.078 | 0.064 | 0.1545 |   |
| Hole 0.80 and regain 1.4 together | 0.081 | 0.066 | 0.129 | 0.09 | 0.241 | 9/16 in. goes over 10% |
| Aeration pipe size |   |   |   |   |   |   |
| Blue Ridge part | Inside dia. (in.) | Velocity (fpm) | Sticks on hand | Sticks needed | Pulling caps on hand (16 needed) | Result |
| P04-17, 4 in. DR 17 | 3.939 | 2954.21 | 44 | 22 | 6 | No: too fast, and not enough pulling caps |
| P06-11, 6 in. DR 11 | 5.348 | 1602.62 | 12 | 22 | 20 | No: not enough in stock |
| P06-17, 6 in. DR 17 | 5.799 | 1363.03 | 38 | 22 | 20 | SELECTED |
| P06-26, 6 in. DR 26 | 6.085 | 1237.92 | 0 | 22 | 20 | No: 3 week lead time |
| P08-17, 8 in. DR 17 | 7.549 | 804.329 | 14 | 22 | 4 | No: not enough pipe or pulling caps |
| Header size and feed |   |   |   |   |   |   |
| Arrangement | Inside dia. (in.) | Highest header velocity (fpm) | Center height above slab (in.) | Offset from 6 in. pipe (in.) | Coupling limit (in.) | Result |
| 8 in., fed at one end | 7.549 | 3217.32 | 4.3125 | 1 | 1 | No: over 2,500 fpm |
| 8 in., fed at the center | 7.549 | 1608.66 | 4.3125 | 1 | 1 | SELECTED |
| 10 in., fed at the center | 9.409 | 1035.51 | 5.375 | 2.0625 | 1 | No: FC06 cannot take the offset without blocking up all 16 pipes |

**Sheet: Blower**

| Blower selection and speed settings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grove Station Organics, Pad 2 aeration    Job 26-041    Reedy Shoals Engineering, LLC |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Blower | Motor hp | Drive input | Input amps | SP at Days 1-10 flow, standard air | SP at site density | SP required | Spare | Result |   |   |   |   |   |   |   |
| HPB-10 | 1 | 230 V, 1-ph | 7.2 | 2.65 | 2.4516 | 4.7947 | -0.4887 | No: pressure |   |   |   |   |   |   |   |
| HPB-11 | 1.5 | 230 V, 1-ph | 10 | 3.96 | 3.6635 | 4.7947 | -0.2359 | No: pressure |   |   |   |   |   |   |   |
| HPB-12 | 2 | 230 V, 1-ph | 13.2 | 5.89 | 5.449 | 4.7947 | 0.1365 | SELECTED |   |   |   |   |   |   |   |
| HPB-14 | 3 | 230 V, 1-ph | 19.6 | 8.03 | 7.4288 | 4.7947 | 0.5494 | Works, oversize |   |   |   |   |   |   |   |
| HPB-15 | 5 | 230 V, 3-ph | 16.1 | 9.45 | 8.7425 | 4.7947 | 0.8234 | No: over 3 hp, 3-ph |   |   |   |   |   |   |   |
| HPB-12 is the smallest blower that holds the Days 1 to 10 rate on a 95°F day with at least 10% spare. All limits: 240 V single-phase panel, 30 A two-pole spaces, nothing over 3 hp. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Speed settings for HPB-12 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Flow (cfm) | SP required (in. w.c.) | Setting (Hz) | SP available at setting | SP one Hz lower | Speed (rpm) | Motor load (bhp) | Flow delivered at setting (cfm) |   |   |   |   |   |   |   |
| Days 1 to 10 | 1000 | 4.7947 | 57 | 4.8167 | 4.6143 | 3325 | 1.171 | 1000 |   |   |   |   |   |   |   |
| Days 11 to 28 | 500 | 1.5252 | 32 | 1.5828 | 1.4705 | 1866.67 | 0.1991 | 507.5 |   |   |   |   |   |   |   |
| Highest motor load on the HPB-12 curve at 60 Hz, 20°F air (bhp) |   |   |   |   |   | 1.6687 | under the 2 hp motor rating |   |   |   |   |   |   |   |   |
| Spare static pressure at Days 1 to 10, drive at 60 Hz |   |   |   |   |   | 0.1365 |   |   |   |   |   |   |   |   |   |
| The setting is the lowest whole Hz that gives the required pressure at the design flow. Fan laws: flow varies with speed, pressure with speed squared and density, power with speed cubed and density. 60 Hz is 3,500 rpm. Drive range is 15 to 60 Hz. The settings are for a settled pile on a 95°F day. A … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Days 1 to 10 |   |   |   | Days 11 to 28 |   |   |   |   |   | Flow delivered at the setting (cfm) |   |   |   |   |
| Hz | Equiv. flow at 60 Hz | Standard SP | SP available | Hz if enough | Equiv. flow at 60 Hz | Standard SP | SP available | Hz if enough |   |   | Flow tried | If blower holds it | SP needed | SP available | Flow tried |
| 15 | 4000 | off curve | 0 |   | 2000 | 2.36 | 0.1365 |   |   |   | 960 | 960 | 4.476 | 4.8975 | 480 |
| 16 | 3750 | off curve | 0 |   | 1875 | 2.9425 | 0.1936 |   |   |   | 965 | 965 | 4.5153 | 4.8874 | 482.5 |
| 17 | 3529.41 | off curve | 0 |   | 1764.71 | 3.4282 | 0.2546 |   |   |   | 970 | 970 | 4.5548 | 4.8773 | 485 |
| 18 | 3333.33 | off curve | 0 |   | 1666.67 | 3.8333 | 0.3192 |   |   |   | 975 | 975 | 4.5944 | 4.8672 | 487.5 |
| 19 | 3157.89 | off curve | 0 |   | 1578.95 | 4.1758 | 0.3874 |   |   |   | 980 | 980 | 4.6341 | 4.8571 | 490 |
| 20 | 3000 | off curve | 0 |   | 1500 | 4.46 | 0.4585 |   |   |   | 985 | 985 | 4.6741 | 4.847 | 492.5 |
| 21 | 2857.14 | off curve | 0 |   | 1428.57 | 4.7029 | 0.533 |   |   |   | 990 | 990 | 4.7141 | 4.8369 | 495 |
| 22 | 2727.27 | off curve | 0 |   | 1363.64 | 4.9164 | 0.6115 |   |   |   | 995 | 995 | 4.7543 | 4.8268 | 497.5 |
| 23 | 2608.7 | off curve | 0 |   | 1304.35 | 5.1061 | 0.6941 |   |   |   | 1000 | 1000 | 4.7947 | 4.8167 | 500 |
| 24 | 2500 | off curve | 0 |   | 1250 | 5.26 | 0.7786 |   |   |   | 1005 |   | 4.8352 | 4.8066 | 502.5 |
| 25 | 2400 | off curve | 0 |   | 1200 | 5.4 | 0.8673 |   |   |   | 1010 |   | 4.8759 | 4.7965 | 505 |
| 26 | 2307.69 | off curve | 0 |   | 1153.85 | 5.52 | 0.9589 |   |   |   | 1015 |   | 4.9167 | 4.7863 | 507.5 |
| 27 | 2222.22 | off curve | 0 |   | 1111.11 | 5.6311 | 1.0549 |   |   |   | 1020 |   | 4.9577 | 4.7762 | 510 |
| 28 | 2142.86 | 1.6229 | 0.327 |   | 1071.43 | 5.7257 | 1.1536 |   |   |   | 1025 |   | 4.9988 | 4.7661 | 512.5 |
| 29 | 2068.97 | 2.0083 | 0.434 |   | 1034.48 | 5.8107 | 1.2558 |   |   |   | 1030 |   | 5.04 | 4.756 | 515 |
| 30 | 2000 | 2.36 | 0.5458 |   | 1000 | 5.89 | 1.3623 |   |   |   | 1035 |   | 5.0815 | 4.7459 | 517.5 |
| 31 | 1935.48 | 2.6632 | 0.6577 |   | 967.742 | 5.9545 | 1.4705 |   |   |   | 1040 |   | 5.123 | 4.7358 | 520 |
| 32 | 1875 | 2.9425 | 0.7743 |   | 937.5 | 6.015 | 1.5828 | 32 |   |   | 1045 |   | 5.1647 | 4.7257 | 522.5 |
| 33 | 1818.18 | 3.1982 | 0.895 |   | 909.091 | 6.0718 | 1.6992 | 33 |   |   | 1050 |   | 5.2066 | 4.7143 | 525 |
| 34 | 1764.71 | 3.4282 | 1.0184 |   | 882.353 | 6.1218 | 1.8186 | 34 |   |   | 1055 |   | 5.2486 | 4.7029 | 527.5 |
| 35 | 1714.29 | 3.64 | 1.1459 |   | 857.143 | 6.1671 | 1.9414 | 35 |   |   | 1060 |   | 5.2907 | 4.6914 | 530 |
| 36 | 1666.67 | 3.8333 | 1.2767 |   | 833.333 | 6.21 | 2.0682 | 36 |   |   | 1065 |   | 5.333 | 4.68 | 532.5 |
| 37 | 1621.62 | 4.0135 | 1.412 |   | 810.811 | 6.2505 | 2.199 | 37 |   |   | 1070 |   | 5.3755 | 4.6686 | 535 |
| 38 | 1578.95 | 4.1758 | 1.5496 |   | 789.474 | 6.2858 | 2.3325 | 38 |   |   | 1075 |   | 5.4181 | 4.6572 | 537.5 |
| 39 | 1538.46 | 4.3215 | 1.6891 |   | 769.231 | 6.3162 | 2.4688 | 39 |   |   | 1080 |   | 5.4608 | 4.6457 | 540 |
| 40 | 1500 | 4.46 | 1.8338 |   | 750 | 6.345 | 2.6089 | 40 |   |   | 1085 |   | 5.5037 | 4.6343 | 542.5 |
| 41 | 1463.41 | 4.5844 | 1.9804 |   | 731.707 | 6.3724 | 2.7528 | 41 |   |   | 1090 |   | 5.5468 | 4.6229 | 545 |
| 42 | 1428.57 | 4.7029 | 2.1319 |   | 714.286 | 6.3986 | 2.9006 | 42 |   |   | 1095 |   | 5.59 | 4.6115 | 547.5 |
| 43 | 1395.35 | 4.8149 | 2.2878 |   | 697.674 | 6.4228 | 3.0518 | 43 |   |   | 1100 |   | 5.6333 | 4.6 | 550 |
| 44 | 1363.64 | 4.9164 | 2.446 |   | 681.818 | 6.4418 | 3.2049 | 44 |   |   | 1105 |   | 5.6768 | 4.5886 | 552.5 |
| 45 | 1333.33 | 5.0133 | 2.6089 |   | 666.667 | 6.46 | 3.3617 | 45 |   |   | 1110 |   | 5.7205 | 4.5772 | 555 |
| 46 | 1304.35 | 5.1061 | 2.7765 |   | 652.174 | 6.4774 | 3.5222 | 46 |   |   | 1115 |   | 5.7642 | 4.5658 | 557.5 |
| 47 | 1276.6 | 5.1855 | 2.9437 |   | 638.298 | 6.494 | 3.6865 | 47 |   |   | 1120 |   | 5.8082 | 4.5543 | 560 |
| 48 | 1250 | 5.26 | 3.1144 |   | 625 | 6.51 | 3.8545 | 48 |   |   | 1125 |   | 5.8522 | 4.5429 | 562.5 |
| 49 | 1224.49 | 5.3314 | 3.2895 |   | 612.245 | 6.5253 | 4.0262 | 49 |   |   | 1130 |   | 5.8965 | 4.5315 | 565 |
| 50 | 1200 | 5.4 | 3.4692 |   | 600 | 6.54 | 4.2016 | 50 |   |   | 1135 |   | 5.9408 | 4.52 | 567.5 |
| 51 | 1176.47 | 5.4612 | 3.6503 |   | 588.235 | 6.5518 | 4.3792 | 51 |   |   | 1140 |   | 5.9854 | 4.5086 | 570 |
| 52 | 1153.85 | 5.52 | 3.8357 |   | 576.923 | 6.5631 | 4.5605 | 52 |   |   | 1145 |   | 6.03 | 4.4963 | 572.5 |
| 53 | 1132.08 | 5.5766 | 4.0255 |   | 566.038 | 6.574 | 4.7455 | 53 |   |   | 1150 |   | 6.0748 | 4.484 | 575 |
| 54 | 1111.11 | 5.6311 | 4.2197 |   | 555.556 | 6.5844 | 4.9341 | 54 |   |   | 1155 |   | 6.1198 | 4.4717 | 577.5 |
| 55 | 1090.91 | 5.6809 | 4.4161 |   | 545.455 | 6.5945 | 5.1264 | 55 |   |   | 1160 |   | 6.1649 | 4.4594 | 580 |
| 56 | 1071.43 | 5.7257 | 4.6143 |   | 535.714 | 6.6043 | 5.3223 | 56 |   |   |   |   |   |   |   |

… (31 more rows and more columns in the original file)

**Sheet: Curve**

| HPB-12 against the Pad 2 system |   |   |   |
|---|---|---|---|
| Site air, 95°F and 875 ft |   |   |   |
| Operating points |   |   |   |
|   | Hz | cfm | in. w.c. |
| Days 1 to 10 | 57 | 1000 | 4.7947 |
| Days 11 to 28 | 32 | 507.5 | 1.5252 |

(1 chart on this sheet)

**Sheet: Layout**

| Lengths, heights and clearances |   |   |   |
|---|---|---|---|
| Grove Station Organics, Pad 2 aeration    Job 26-041    Reedy Shoals Engineering, LLC |   |   |   |
| Item | Value | Unit | Basis |
| Perforated pipe |   |   |   |
| Back wall thickness | 10 | in. | As-built C-1 |
| Pipe end north of the wall | 5 | in. | SELECTED. Leaves about 2 in. between the wall and the coupling |
| Finished length including pulling cap | 635 | in. | SELECTED: 52 ft 11 in. |
| Longest length Blue Ridge can truck | 636 | in. | Stock list note: 53 ft |
| Sticks out past the toe | 20 | in. | Call notes: at least 18 in. |
| South end from inside face of back wall | 51.6667 | ft | Bay walls end at 54 ft |
| Growth if the pipe warms 70°F | 3.556 | in. | HDPE expansion 8 x 10^-5 per °F. The front end is free. A 20°F morning shortens it about 2.5 in. until the pile warms |
| Pulling cap PH06 length | 7 | in. | Stock list |
| Pipe cut length | 628 | in. | One 40 ft piece plus one short piece |
| Short piece | 148 | in. |   |
| Short pieces per 40 ft stick | 3 |   | 1 in. per piece allowed for saw cut and fusion |
| Sticks of P06-17, all four bays | 22 | sticks | 16 long pieces plus short pieces |
| Fusion joint from the north end | 480 | in. | Long piece goes to the north |
| First hole from the north end of the pipe | 63 | in. | 5 ft 3 in. |
| Last hole from inside face of back wall | 42 | ft | At least 8 ft from the toe |
| Nearest hole to the fusion joint | 3 | in. | Clear of the fusion bead |
| Bottom centerline to each row of holes, around the pipe | 2.6016 | in. | 45° each side of the bottom. 2-5/8 in. on a tape |
| Water depth left when the end drain is open | 1.0998 | in. | Drain 30° below horizontal at the low end |
| That water reaches back | 5.7639 | ft | Slab falls 1.59% by the as-built elevations (875.41 to 874.60 in 50.9 ft). The last hole is 9.7 ft from the end |
| Header and blower, measured from the north face of the back wall |   |   |   |
| Header centerline | 13.5 | in. | 1/2 in. gap in the coupling, then 8 in. branch of RT0806 |
| Header center above slab | 4.3125 | in. | Header strapped down on the slab |
| Offset between header and pipe centers, pipe flat on slab | 1 | in. | FC06 takes up to 1 in. |
| Offset with a 3/4 in. plywood shim under the pipe | 0.28 | in. | Leaves room for side-to-side error. Plywood is 0.72 in. actual |
| Discharge center height, HPB-12, TH | 25.8 | in. | 4 in. pad plus bulletin dimension F |
| Riser spool between tee and elbow | 4.9875 | in. | T08 branch 8 in., E90-08 8.5 in. |
| Blower outlet face | 28.5 | in. | Elbow, 6 in. spool, 1/2 in. gap |
| Back of blower housing | 51.5 | in. | Bulletin dimension B |
| Pad north edge | 57.5 | in. | 30 in. deep pad starting 27-1/2 in. from the wall |
| Clear from pad to fence | 50.5 | in. | Strip is 9 ft. Call notes: keep 30 in. |
| Pad center east of bay centerline | 4.5 | in. | Blower base sits toward the motor. Scaled from the bulletin figure, so the pad is oversize |
| Drive center east of bay centerline | 42 | in. | SELECTED. 30 in. wide working space in front stays clear of the blower |
| Header overall length | 206 | in. | Outer tees plus end caps. 17 ft 2 in. |
| 8 in. pipe per bay | 126.987 | in. | Two 44 in., two 14 in., riser spool, 6 in. spool |
| Sticks of P08-17, all four bays | 2 | sticks | 1 in. per piece allowed |
| Pipe strength |   |   |   |
| Load on the pipe | 2.0877 | psi | Column test densities |
| Buckling pressure of DR 17 at 140°F | 7.3472 | psi | Long-term modulus 12,000 psi |

**Sheet: Parts**

| Parts list and stock check, all four bays |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Grove Station Organics, Pad 2 aeration    Job 26-041    Reedy Shoals Engineering, LLC |   |   |   |   |   |   |   |
| Part no. | Description | Unit | Per bay | All four bays | On hand | Left over | Use |
| Blue Ridge Pipe &amp; Fusion Supply |   |   |   |   |   |   |   |
| P06-17 | 6 in. IPS HDPE pipe, PE4710, black, plain end, 40 ft | stick | by sticks | 22 | 38 | 16 | Perforated pipe. 16 sticks full length, 6 cut into 12 ft 4 in. pieces |
| P08-17 | 8 in. IPS HDPE pipe, PE4710, black, plain end, 40 ft | stick | by sticks | 2 | 14 | 12 | Header, riser and blower connection |
| RT0806 | Reducing tee, butt fusion, 8 x 8 x 6 in. | ea | 4 | 16 | 22 | 6 | Header, one per pipe |
| T08 | Tee, molded, butt fusion, 8 in. | ea | 1 | 4 | 8 | 4 | Header feed tee, branch up |
| E90-08 | 90 deg elbow, molded, butt fusion, 8 in. | ea | 1 | 4 | 16 | 12 | Riser to blower |
| C08 | End cap, butt fusion, 8 in. | ea | 2 | 8 | 12 | 4 | Header ends |
| PH06 | Pulling cap, butt fusion, 6 in., with 3/4 in. steel eye bolt | ea | 4 | 16 | 20 | 4 | South end of each pipe |
| FC06 | Flexible coupling, rubber, two band clamps, 6 in. IPS x 6 in. IPS | ea | 4 | 16 | 40 | 24 | Pipe to header. This is the joint Vernon unclamps |
| FC0808D | Flexible coupling, rubber, 8 in. IPS x 8 in. duct (8.00 in. OD) | ea | 1 | 4 | 7 | 3 | Blower outlet to 6 in. spool |
| SF0075 | Sidewall fusion outlet, 3/4 in. FNPT, for 4 in. and larger pipe | ea | 6 | 24 | 60 | 36 | 4 pipe drains, 1 header drain, 1 manometer tap |
| PL0075 | Plug, 3/4 in. MNPT, PVC | ea | 5 | 20 | 120 | 100 | Drain plugs |
| BB0075 | Barbed tap, 3/4 in. MNPT x 1/4 in. tube, with cap | ea | 1 | 4 | 34 | 30 | Manometer tap with cap |
| PS08 | Pipe strap, galvanized, with two 3/8 x 3 in. wedge anchors, 8 in. IPS | ea | 4 | 16 | 30 | 14 | Header hold-down |
| Halvorsen Blower Co. |   |   |   |   |   |   |   |
| HPB-12 | Pressure blower, 2 hp, 145TC, 230/460 V 3-ph TEFC. TH discharge, counterclockwise seen from the motor side | ea | 1 | 4 | not listed |   | One per bay |
| HVD-20-1P | Drive, NEMA 4X, 230 V 1-ph input, keypad | ea | 1 | 4 | not listed |   | One per blower |
| IH-8 | Inlet weather hood with 1/2 in. bird screen, 8 in. | ea | 1 | 4 | not listed |   | Blower inlet |
| MC-1 | Motor rain cover | ea | 1 | 4 | not listed |   | Outdoor motor |
| By Grove Station (hardware store items) |   |   |   |   |   |   |   |
| - | Wedge anchor, 3/8 x 3 in., galvanized | ea | 4 | 16 |   |   | Blower base to pad |
| - | Shim, 3/4 in. treated plywood, 6 x 10 in. | ea | 4 | 16 |   |   | Under each pipe at the wall opening |
| - | Closure plate, 3/4 in. treated plywood, 18 x 15 in., with four 1/4 in. masonry screws | ea | 4 | 16 |   |   | Closes the gap around each pipe at the wall |
| - | Concrete, 3,000 psi, for 2 ft 6 in. x 3 ft 0 in. x 4 in. pad | ea | 1 | 4 |   |   | Blower pad |
| Blue Ridge shop work, all four bays |   |   |   |   |   |   |   |
|   | Butt fusion joints, 6 in. (2 per pipe) |   |   | 32 |   |   |   |
|   | Butt fusion joints, 8 in. (13 per header) |   |   | 52 |   |   |   |
|   | Sidewall outlets SF0075 installed |   |   | 24 |   |   |   |
|   | Finished assemblies: pipes / headers |   |   | 16 / 4 |   |   |   |
| Counts are from the stock list of 8/3/2026. No spares are included. No nipples are needed: PL0075 and BB0075 thread straight into SF0075. |   |   |   |   |   |   |   |

## Pad2\_aeration\_drawings\_M-1\_M-2.pdf

[Open the file](output/Pad2_aeration_drawings_M-1_M-2.pdf) · PDF, 92 KB

```
--- page 1 of 2 ---
REEDY SHOALS ENGINEERING, LLC
Greenville, SC
GROVE STATION ORGANICS, PAD 2 AERATION
LAYOUT, HEADER AND BLOWER, PARTS LIST
JOB
26-041
DATE
8/21/2026
REV
0
DRAWN BY
CHECKED BY
Dimensions in feet and inches. Walls, openings and slab from as-built C-1 (7/16/2026). 11 x 17.
SHEET
M-1
CHAIN LINK FENCE
BAY 1
blower B-1
20'-0"
BAY 2
blower B-2
20'-0"
BAY 3
blower B-3
20'-0"
BAY 4
blower B-4
20'-0"
PILE TOE
TRENCH DRAIN TO LEACHATE TANK
LP-2
12'-0"
22'-0"
22'-0"
22'-0"
12'-0"
BLOWER AND BAY CENTERLINES
90'-0"
54'-0"
16'-0"
9'-0"
N
SLAB
FALLS
1.5%
PLAN OF PAD 2
1/16" = 1'-0"      All four bays are built the same.
OPERATOR SETTINGS, EVERY BAY
Batch age
Days 1 to 10
Days 11 to 28
Keypad setting
57 Hz
32 Hz
Air per bay
1,000 cfm
500 cfm
Header gauge, about
3.6 in. w.c.
1.2 in. w.c.
Gauge readings are for a settled pile on a 95°F day.
MOTOR AND DRIVE, EACH OF FOUR (WILLIE)
Item
Value
Blower
HPB-12
Motor
2 hp, TEFC, 145TC, 2-pole
Motor voltage
230 V, 3-phase (230/460)
Motor amps
5.6 A at 230 V
Drive
HVD-20-1P, NEMA 4X
Drive input
230 V, 1-phase
Drive input amps
13.2 A
Source
LP-2, one 30 A 2-pole space
Speed range to set
15 Hz min., 60 Hz max.
Drive input for all four is 52.8 A. Conduit, wire and breakers by Willie,
sized from drive input amps.
Bump each motor and check that the wheel turns counterclockwise
seen from the motor side.
INSTALLATION NOTES
1.
Set and strap the header first, tight to the slab, no shims under it.
Pour the pads next.
2.
Couple the blower to the header, then mark and drill the anchors.
The bulletin does not dimension the base from the outlet, so the pad
is oversize.
3.
No isolators (VP-4). They would raise the discharge 1-3/4 in. out of
line.
4.
Blue Ridge does all fusion and installs the 3/4 in. outlets. Nothing is
fused on site.
CHOICES MADE HERE, NOT COVERED ON THE CALL
1.
1/2 in. holes at 12 in., 45° from the bottom.
2.
Pipe joint 5 in. north of the wall.
3.
Pad size and position, and drive position on the wall. Willie may
move the drive if he keeps 36 in. clear in front.
4.
Plug drains, plywood shims and closure plates.
EAST
WEST
MOTOR
HOOD
HPB-12
DRIVE
HVD-20-1P
BAY CENTERLINE
3'-6"
4'-6"
Gauge tap on top: SF0075 + BB0075,
4'-0" west of centerline
Header drain, low on
north side: SF0075 +
PL0075, 4'-0" east
PS08 straps, 4 per header:
1'-3" and 5'-0" each side of centerline
RT0806
RT0806 tee,
branch to pipe
C08 cap
1'-1"
1'-1"
5'-0"
2'-6"
2'-6"
5'-0"
1'-10 1/2"
1'-1 1/2"
PAD, 3'-0" WIDE
17'-2" HEADER, ONE PIECE FROM BLUE RIDGE
4"
HEADER AND BLOWER, LOOKING SOUTH AT THE BACK WALL
1/2" = 1'-0"      Pipe branches point away from you.
FENCE
MOTOR
DRIVE
PILE
CHIPS
E90-08
FC0808D
HPB-12, TH discharge,
motor side shown (east).
Turns counterclockwise
from this side.
FC06
Closure plate
2'-1 3/4"
Header shop notes:
riser is T08 branch, 5 in.
spool, then E90-08.
1'-9 1/2" from header
center to outlet center.
6 in. straight pipe
after the elbow.
to center of
discharge
1'-1 1/2"
1'-3"
2'-3 1/2"
2'-6" PAD
4'-2 1/2" CLEAR (30 IN. MIN.)
10"
SECTION AT BLOWER, LOOKING WEST
1/2" = 1'-0"
PARTS LIST, ALL FOUR BAYS
Mark
Part no.
Description
Unit
Qty
BLUE RIDGE PIPE & FUSION SUPPLY (Richard Henderson). In stock on the 8/3/2026 list.
1
P06-17
Pipe, 6 in. IPS DR 17 HDPE, 40 ft stick
stick
22
2
P08-17
Pipe, 8 in. IPS DR 17 HDPE, 40 ft stick
stick
2
3
RT0806
Reducing tee, 8 x 8 x 6 in., butt fusion
ea
16
4
T08
Tee, 8 in., butt fusion
ea
4
5
E90-08
90° elbow, 8 in., butt fusion
ea
4
6
C08
End cap, 8 in., butt fusion
ea
8
7
PH06
Pulling cap, 6 in., 3/4 in. eye bolt
ea
16
8
FC06
Flexible coupling, 6 in. IPS x 6 in. IPS
ea
16
9
FC0808D
Flexible coupling, 8 in. IPS x 8.00 in. duct
ea
4
10
SF0075
Sidewall fusion outlet, 3/4 in. FNPT, shop installed
ea
24
11
PL0075
Plug, 3/4 in. MNPT
ea
20
12
BB0075
Barbed gauge tap with cap, 3/4 in. MNPT
ea
4
13
PS08
Pipe strap with two 3/8 x 3 in. anchors, 8 in. IPS
ea
16
HALVORSEN BLOWER CO.
14
HPB-12
Blower, 2 hp, TH discharge, CCW from motor side
ea
4
15
HVD-20-1P
Drive, 230 V 1-phase input, NEMA 4X, keypad
ea
4
16
IH-8
Inlet weather hood with bird screen, 8 in.
ea
4
17
MC-1
Motor rain cover
ea
4
BY GROVE STATION (hardware store)
18
-
Wedge anchor, 3/8 x 3 in., galvanized, blower base
ea
16
19
-
Shim, 3/4 in. treated plywood, 6 x 10 in.
ea
16
20
-
Closure plate, 3/4 in. treated plywood, 18 x 15 in.
ea
16
21
-
Concrete pad, 3,000 psi, 2'-6" x 3'-0" x 4 in.
ea
4
No spares are in these counts. Blue Ridge delivers 16 finished pipes and 4 finished headers made from marks 1 to 7 and 10.

--- page 2 of 2 ---
REEDY SHOALS ENGINEERING, LLC
Greenville, SC
GROVE STATION ORGANICS, PAD 2 AERATION
TYPICAL BAY, PILE SECTION AND PIPE DETAILS
JOB
26-041
DATE
8/21/2026
REV
0
DRAWN BY
CHECKED BY
Dimensions in feet and inches. Walls, openings and slab from as-built C-1 (7/16/2026). 11 x 17.
SHEET
M-2
FENCE
DRIVE
BLOWER
AND PAD
HEADER
PERFORATED PIPE, MARK 1, 4 PER BAY. HOLES FACE DOWN.
AREA UNDER PILE
PILE TOE
CREST
Shop fusion joint
End drain on east side of each pipe
DIVIDER WALL, 2 FT THICK
DIVIDER WALL, 2 FT THICK
2'-6"
5'-0"
5'-0"
5'-0"
2'-6"
20'-0" CLEAR
4'-0"
38'-0"   39 HOLE STATIONS AT 12 IN.
8'-0"
1'-8"
54'-0" DIVIDER WALLS
9'-0"
N
TYPICAL BAY PLAN
3/16" = 1'-0"      North is to the left. Blower location dimensions are on M-1.
FENCE
COVER, 12 IN. UNSCREENED FINISHED COMPOST
MIX, 6 FT (200 CY)
Chip base, 12 in. of 2 in. minus wood chips, around the pipe
1:1 SLOPE
PH06
8'-0"
42'-0" LAST HOLES AND CREST
8'-0"
1'-8"
SLAB FALLS 1.5% TO THE SOUTH (RIGHT)
SECTION THROUGH THE PILE, LOOKING EAST
3/16" = 1'-0"      Cut along one pipe.
40'-0" FULL STICK
12'-4" SHORT PIECE
7"
1'-3"
4'-0"
38'-0"   39 STATIONS AT 12 IN., 2 HOLES EACH = 78 HOLES, 1/2 IN.
8'-8"
1'-0"
5'-3" FIRST HOLES
52'-11" FINISHED LENGTH, +/- 1 IN. (53'-0" IS THE TRUCK LIMIT)
WALL LINE
NORTH
PIPE ASSEMBLY, SIDE VIEW. MAKE 16
Not to scale. Blue Ridge fuses and caps. Vernon drills.
45°
45°
TOP
1/2 in. hole,
both sides,
same station.
Deburr.
6 in. DR 17,
6 5/8 in. OD
HOLE DRILLING
Bottom center to hole: 2 5/8 in. around the outside.
No holes at the bottom. Section looks along the pipe.
78 holes per pipe, 312 per bay, 1,248 in all.
One hole size and one spacing for every pipe.
SOUTH END AND DRAIN
PILE TOE
8"
1'-0"
1'-8" (18 IN. MIN.)
SF0075 + PL0075 drain on east
side, 30° below center
PH06 pulling cap
WALL OPENING, FROM NORTH SIDE
Closure plate, mark 20, with
7 1/4 in. wide slot, on north
face. Four 1/4 in. screws.
12 x 12 in. opening (dashed)
Shim, mark 19
NOTES
1.
Paint TOP and the wall line on each pipe. Set the wall line at the
inside face of the wall.
2.
The shim lines the pipe up with the header. The plate keeps air from
blowing back out of the opening.
3.
Open each end drain weekly with the blower on, and before pulling.
4.
Teardown: stop and lock out the blower, loosen the pipe-side clamp
on each FC06, then pull straight south.
5.
Do not drive on the pipes. Cover with chips first.
6.
Leave the front end free. A hot pipe grows about 3 1/2 in.
```
