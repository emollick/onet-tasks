# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Ellison\_Farm\_Capacity\_Calculations.xlsx

[Open the file](output/Ellison_Farm_Capacity_Calculations.xlsx) · Excel workbook, 156 KB

**Sheet: Summary**

| Ellison Farm downstream sewer capacity, summary of results |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every number on this sheet is a live link to the calculation sheets. Flows are peak gpm unless marked gpd. |   |   |   |   |   |   |   |
| 1. Phase by phase |   |   |   |   |   |   |   |
|   | Phase flow, gpd avg | Cumulative, gpd avg | Cumulative peak, gpm | Mains over limit | Station peak, gpm | Station room, gpm | Can the existing system take it? |
| Existing |   |   |   | 0 | 571.3 | 143.7 | Yes |
| Existing + committed |   |   |   | 0 | 632.967 | 82.0333 | Yes |
| Plus Phase 1 | 16320 | 16320 | 28.3333 | 0 | 661.3 | 53.7 | Yes |
| Plus Phases 1 and 2 | 23040 | 39360 | 68.3333 | 4 | 701.3 | 13.7 | No, mains over limit |
| Plus Phases 1, 2 and 3 | 16080 | 55440 | 96.25 | 5 | 729.217 | -14.2167 | No, mains and station |
| 2. Improvements |   |   |   |   |   |   |   |
| Improvement | From MH | To MH | Length, ft | Existing, in | New, in | Needed by phase | Needed before project flow passes, gpd avg |
| Lower run | BB-16 | BB-14 | 459 | 8 | 10 | 2 | 24978.5 |
| Upper run | BB-27 | BB-22 | 1441 | 8 | 10 | 2 | 34575.6 |
| Pump station firm capacity | Short at build-out, gpm: |   |   | 14.2167 |   | 3 | 47251.2 |
| Total pipe to replace, ft |   |   | 1900 |   |   |   |   |
| 3. How much can be built before any off-site work (5.5) |   |   |   |   |   |   |   |
| Project flow before first improvement, gpd avg | 24978.5 |   |   |   |   |   |   |
| What controls | BB-15 to BB-14 |   |   |   |   |   |   |
| Left after all of Phase 1, gpd avg | 8658.47 |   |   |   |   |   |   |
| as single-family lots in Phase 2 | 36 | One lot fewer if d/D 0.75 is computed directly (Q/Qfull 0.9119) instead of read from Table 5-2 (0.912). The memo says about 35. |   |   |   |   |   |
| or as townhouses in Phase 2 | 43 |   |   |   |   |   |   |
| Phase 3 flow the station can take once the mains are replaced, gpd avg | 7891.2 |   |   |   |   |   |   |
| as single-family lots | 32 |   |   |   |   |   |   |
| 4. Flows behind the result |   |   |   |   |   |   |   |
|   | M-1 (BB-23 to BB-22) | M-2 (BB-12 to BB-11) | M-3 (into station) |   |   |   |   |
| Average dry-weather flow, gpm | 42.3822 | 105.517 | 155.074 |   |   |   |   |
| Average dry-weather flow, gpd | 61030.3 | 151945 | 223306 |   |   |   |   |
| Highest hourly flow, gpm | 202.4 | 431.8 | 571.3 |   |   |   |   |
| Committed, not yet connected, gpd avg | 35520 |   |   |   |   |   |   |
| Workbook checks | All OK |   |   |   |   |   |   |
| Sheets |   |   |   |   |   |   |   |
| Inputs | Criteria, rates, field corrections |   |   |   |   |   |   |
| Project | Ellison Farm flow by phase |   |   |   |   |   |   |
| Committed | Ledger, with what was counted |   |   |   |   |   |   |
| Meters / DryWeather | Hourly data, dry days, peaks |   |   |   |   |   |   |
| GIS\_export | Pipes as exported, uncorrected |   |   |   |   |   |   |
| Loads | Flow entering at each manhole |   |   |   |   |   |   |
| Curve | Partly full flow table |   |   |   |   |   |   |
| Capacity | The main check, pipe by pipe |   |   |   |   |   |   |
| Replacement | New pipe sizes |   |   |   |   |   |   |
| PumpStation | Drawdown test and station check |   |   |   |   |   |   |
| Sensitivity | Meters 5 percent high or low; effect of the GIS errors |   |   |   |   |   |   |
| Checks | Arithmetic checks and assumptions |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs and criteria |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue = typed input with its source. Black = formula. Section numbers are the Town Utility Standards Manual, Section 5 (July 2024). |   |   |   |   |   |
| Hydraulic constants and criteria |   |   |   |   |   |
| Item | Value | Source |   |   |   |
| Manning n, all materials | 0.013 | 5.4.A |   |   |   |
| Manning unit constant (US units) | 1.486 | Standard US value |   |   |   |
| gpm per cfs | 448.831 | Unit conversion |   |   |   |
| Minutes per day | 1440 | Unit conversion |   |   |   |
| Peaking factor, committed and proposed | 2.5 | 5.3.E. Metered peaks are not peaked again |   |   |   |
| Existing main limit, d/D | 0.75 | 5.4.B |   |   |   |
| Q/Qfull at d/D 0.75 | 0.912 | Table 5-2 |   |   |   |
| Replacement main limit, d/D | 0.67 | 5.4.C |   |   |   |
| Q/Qfull at d/D 0.67 | 0.789 | Table 5-2 |   |   |   |
| Ellison Farm tie-in, trunk manhole number | 33 | Allocation request, 1/29/2026: BB-33 |   |   |   |
| Dry-day rain limit, inches | 0.05 | 5.3.A: that day and each of the two days before |   |   |   |
| Analysis date | 2026-02-18 | For the 12-month test age check |   |   |   |
| Table 5-3. Minimum slope, new and replacement mains |   |   |   |   |   |
| Diameter, in | Min slope, % |   |   |   |   |
| 8 | 0.4 |   |   |   |   |
| 10 | 0.28 |   |   |   |   |
| 12 | 0.22 |   |   |   |   |
| 15 | 0.15 |   |   |   |   |
| 18 | 0.12 |   |   |   |   |
| Table 5-1 rates used for Ellison Farm |   |   |   |   |   |
| Use | gpd per unit | Unit |   |   |   |
| Single-family detached dwelling | 240 | dwelling |   |   |   |
| Townhouse | 200 | dwelling |   |   |   |
| Pool or amenity center, no food service | 10 | person, design load |   |   |   |
| Day care | 15 | child or staff person |   |   |   |
| Field corrections to GIS (Delgado email, 2/4/2026). These override the export everywhere in this workbook. |   |   |   |   |   |
| Pipe | Field | GIS shows | Field value | Change | Note |
| SGM-1249 | DIAM\_IN | 10 | 8 | -2 | BB-16 to BB-15. Measured, 8-in clay |
| SGM-1246 | DIAM\_IN | 10 | 8 | -2 | BB-15 to BB-14. Measured, 8-in clay |
| SGM-1285 | INV\_DS | 249.47 | 248.91 | -0.56 | BB-28 to BB-27, invert in at BB-27. GPS rover, checked twice |
| SGM-1282 | INV\_US | 249.37 | 248.81 | -0.56 | BB-27 to BB-26, invert out at BB-27. GPS rover, checked twice |

**Sheet: Capacity**

| Trunk main capacity, BB-33 to Buckhorn Branch Pump Station (5.4, 5.6) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Listed in flow order. Peak flow in gpm. Red = over the d/D 0.75 limit. Yellow = size or invert corrected from field measurements. d/D above about 0.82 means flow is more than the pipe carries just full, so expect it to surcharge. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   | Existing |   | Existing + committed |   | Plus Phase 1 |
| Pipe | From MH | To MH | From MH no. | Diam., in | Length, ft | Invert up | Invert down | Slope, % | Full-flow capacity, gpm | Limit at d/D 0.75, gpm | Flow | d/D | Flow | d/D | Flow |
| SGM-1300 | BB-33 | BB-32 | 33 | 8 | 358 | 260.56 | 258.59 | 0.5503 | 402.337 | 366.931 | 11.3619 | 0.1155 | 11.3619 | 0.1155 | 39.6953 |
| SGM-1297 | BB-32 | BB-31 | 32 | 8 | 296 | 258.49 | 255.8 | 0.9088 | 517.045 | 471.545 | 13.767 | 0.1123 | 13.767 | 0.1123 | 42.1003 |
| SGM-1294 | BB-31 | BB-30 | 31 | 8 | 312 | 255.7 | 253.64 | 0.6603 | 440.712 | 401.929 | 16.7526 | 0.1332 | 16.7526 | 0.1332 | 45.086 |
| SGM-1291 | BB-30 | BB-29 | 30 | 8 | 168 | 253.54 | 252.3 | 0.7381 | 465.966 | 424.961 | 86.1682 | 0.2913 | 91.1682 | 0.2999 | 119.502 |
| SGM-1288 | BB-29 | BB-28 | 29 | 8 | 264 | 252.2 | 250.67 | 0.5795 | 412.897 | 376.562 | 87.5781 | 0.3127 | 92.5781 | 0.3218 | 120.912 |
| SGM-1285 | BB-28 | BB-27 | 28 | 8 | 268 | 250.57 | 248.91 | 0.6194 | 426.859 | 389.296 | 183.491 | 0.4581 | 196.824 | 0.4769 | 225.158 |
| SGM-1282 | BB-27 | BB-26 | 27 | 8 | 287 | 248.81 | 247.99 | 0.2857 | 289.911 | 264.399 | 185.938 | 0.5823 | 199.271 | 0.6091 | 227.604 |
| SGM-1279 | BB-26 | BB-25 | 26 | 8 | 259 | 247.89 | 247.15 | 0.2857 | 289.911 | 264.399 | 191.038 | 0.5925 | 204.371 | 0.6194 | 232.705 |
| SGM-1276 | BB-25 | BB-24 | 25 | 8 | 273 | 247.05 | 245.68 | 0.5018 | 384.217 | 350.406 | 194.812 | 0.5041 | 208.145 | 0.5244 | 236.478 |
| SGM-1273 | BB-24 | BB-23 | 24 | 8 | 264 | 245.58 | 244.63 | 0.3598 | 325.355 | 296.724 | 200.451 | 0.5676 | 213.784 | 0.5914 | 242.118 |
| SGM-1270 | BB-23 | BB-22 | 23 | 8 | 358 | 244.53 | 242.67 | 0.5196 | 390.943 | 356.54 | 202.4 | 0.5104 | 215.733 | 0.5303 | 244.067 |
| SGM-1267 | BB-22 | BB-21 | 22 | 10 | 372 | 242.57 | 241.23 | 0.3602 | 590.209 | 538.271 | 206.083 | 0.4079 | 219.417 | 0.4222 | 247.75 |
| SGM-1264 | BB-21 | BB-20 | 21 | 10 | 226 | 241.13 | 239.89 | 0.5487 | 728.419 | 664.318 | 208.71 | 0.3664 | 222.044 | 0.3788 | 250.377 |
| SGM-1261 | BB-20 | BB-19 | 20 | 10 | 312 | 239.79 | 238.42 | 0.4391 | 651.64 | 594.296 | 283.064 | 0.4609 | 298.897 | 0.4755 | 327.231 |
| SGM-1258 | BB-19 | BB-18 | 19 | 10 | 327 | 238.32 | 237.01 | 0.4006 | 622.424 | 567.651 | 285.434 | 0.4754 | 301.267 | 0.4906 | 329.601 |
| SGM-1255 | BB-18 | BB-17 | 18 | 10 | 296 | 236.91 | 235.37 | 0.5203 | 709.315 | 646.896 | 287.518 | 0.4431 | 303.352 | 0.4568 | 331.685 |
| SGM-1252 | BB-17 | BB-16 | 17 | 10 | 288 | 235.27 | 234.23 | 0.3611 | 590.943 | 538.94 | 290.06 | 0.4946 | 305.893 | 0.5104 | 334.226 |
| SGM-1249 | BB-16 | BB-15 | 16 | 8 | 195 | 234.13 | 233.11 | 0.5231 | 392.266 | 357.747 | 293.201 | 0.6446 | 309.034 | 0.6691 | 337.367 |
| SGM-1246 | BB-15 | BB-14 | 15 | 8 | 264 | 233.01 | 231.65 | 0.5152 | 389.283 | 355.026 | 295.827 | 0.6521 | 311.661 | 0.677 | 339.994 |
| SGM-1243 | BB-14 | BB-13 | 14 | 10 | 341 | 231.55 | 230.25 | 0.3812 | 607.183 | 553.751 | 296.713 | 0.4933 | 312.546 | 0.5087 | 340.879 |
| SGM-1240 | BB-13 | BB-12 | 13 | 10 | 372 | 230.15 | 228.59 | 0.4194 | 636.818 | 580.779 | 299.083 | 0.482 | 314.916 | 0.4968 | 343.249 |
| SGM-1237 | BB-12 | BB-11 | 12 | 12 | 195 | 228.49 | 227.83 | 0.3385 | 930.314 | 848.446 | 431.8 | 0.4787 | 466.383 | 0.5008 | 494.717 |
| SGM-1234 | BB-11 | BB-10 | 11 | 12 | 304 | 227.73 | 226.82 | 0.2993 | 874.901 | 797.909 | 433.916 | 0.4976 | 468.5 | 0.5208 | 496.833 |
| SGM-1231 | BB-10 | BB-09 | 10 | 12 | 195 | 226.72 | 226.02 | 0.359 | 958.091 | 873.779 | 434.737 | 0.4725 | 469.32 | 0.494 | 497.653 |
| SGM-1228 | BB-09 | BB-08 | 9 | 12 | 281 | 225.92 | 224.57 | 0.4804 | 1108.38 | 1010.84 | 437.329 | 0.4365 | 471.913 | 0.4556 | 500.246 |
| SGM-1225 | BB-08 | BB-07 | 8 | 12 | 327 | 224.47 | 223.39 | 0.3303 | 918.994 | 838.123 | 440.53 | 0.4878 | 475.114 | 0.51 | 503.447 |
| SGM-1222 | BB-07 | BB-06 | 7 | 12 | 304 | 223.29 | 222.04 | 0.4112 | 1025.4 | 935.164 | 526.193 | 0.5077 | 576.193 | 0.5362 | 604.527 |
| SGM-1219 | BB-06 | BB-05 | 6 | 12 | 264 | 221.94 | 221.02 | 0.3485 | 943.989 | 860.918 | 527.41 | 0.5343 | 577.41 | 0.565 | 605.744 |
| SGM-1216 | BB-05 | BB-04 | 5 | 12 | 281 | 220.92 | 219.68 | 0.4413 | 1062.26 | 968.785 | 527.41 | 0.4979 | 577.41 | 0.5255 | 605.744 |
| SGM-1213 | BB-04 | BB-03 | 4 | 12 | 195 | 219.58 | 218.84 | 0.3795 | 985.084 | 898.397 | 566.062 | 0.5436 | 627.729 | 0.5799 | 656.062 |
| SGM-1210 | BB-03 | BB-02 | 3 | 12 | 296 | 218.74 | 217.38 | 0.4595 | 1083.92 | 988.538 | 568.575 | 0.5144 | 630.242 | 0.5475 | 658.575 |
| SGM-1207 | BB-02 | BB-01 | 2 | 12 | 296 | 217.28 | 216.1 | 0.3986 | 1009.65 | 920.799 | 570.162 | 0.5378 | 631.829 | 0.5732 | 660.162 |
| SGM-1204 | BB-01 | BBPS | 1 | 12 | 327 | 216 | 214.3 | 0.5199 | 1152.99 | 1051.53 | 571.3 | 0.4973 | 632.967 | 0.5287 | 661.3 |

… (more columns in the original file)

**Sheet: Replacement**

| Replacement main sizing (5.4.C) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sized for existing peak + committed + all three phases at d/D 0.67 or less, at the existing grade. The larger size carries downstream until it meets a main as large. "n/a" = existing grade is flatter than Table 5-3 allows for that size. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Capacity at d/D 0.67, gpm |   |   |   |   |   |   |   |
| Pipe | From MH | To MH | Length, ft | Slope, % | Existing diam., in | Design flow, gpm | First fails at | 8-in | 10-in | 12-in | 15-in | 18-in | Size needed if it fails, in | Size after carry-down, in | New limit at d/D 0.67, gpm |
| SGM-1300 | BB-33 | BB-32 | 358 | 0.5503 | 8 | 107.612 | OK | 317.444 | 575.564 | 935.93 | 1696.95 | 2759.43 |   | 8 |   |
| SGM-1297 | BB-32 | BB-31 | 296 | 0.9088 | 8 | 110.017 | OK | 407.949 | 739.66 | 1202.77 | 2180.76 | 3546.16 |   | 8 |   |
| SGM-1294 | BB-31 | BB-30 | 312 | 0.6603 | 8 | 113.003 | OK | 347.721 | 630.461 | 1025.2 | 1858.81 | 3022.63 |   | 8 |   |
| SGM-1291 | BB-30 | BB-29 | 168 | 0.7381 | 8 | 187.418 | OK | 367.647 | 666.589 | 1083.95 | 1965.33 | 3195.84 |   | 8 |   |
| SGM-1288 | BB-29 | BB-28 | 264 | 0.5795 | 8 | 188.828 | OK | 325.776 | 590.671 | 960.496 | 1741.5 | 2831.86 |   | 8 |   |
| SGM-1285 | BB-28 | BB-27 | 268 | 0.6194 | 8 | 293.074 | OK | 336.792 | 610.645 | 992.975 | 1800.38 | 2927.62 |   | 8 |   |
| SGM-1282 | BB-27 | BB-26 | 287 | 0.2857 | 8 | 295.521 | Phase 2 | n/a | 414.732 | 674.4 | 1222.77 | 1988.36 | 10 | 10 | 414.732 |
| SGM-1279 | BB-26 | BB-25 | 259 | 0.2857 | 8 | 300.621 | Phase 2 | n/a | 414.732 | 674.4 | 1222.77 | 1988.36 | 10 | 10 | 414.732 |
| SGM-1276 | BB-25 | BB-24 | 273 | 0.5018 | 8 | 304.395 | OK | 303.148 | 549.643 | 893.78 | 1620.53 | 2635.16 |   | 10 | 549.643 |
| SGM-1273 | BB-24 | BB-23 | 264 | 0.3598 | 8 | 310.034 | Phase 3 | n/a | 465.438 | 756.853 | 1372.27 | 2231.46 | 10 | 10 | 465.438 |
| SGM-1270 | BB-23 | BB-22 | 358 | 0.5196 | 8 | 311.983 | OK | 308.454 | 559.264 | 909.425 | 1648.9 | 2681.29 |   | 10 | 559.264 |
| SGM-1267 | BB-22 | BB-21 | 372 | 0.3602 | 10 | 315.667 | OK | n/a | 465.675 | 757.239 | 1372.97 | 2232.59 |   | 10 |   |
| SGM-1264 | BB-21 | BB-20 | 226 | 0.5487 | 10 | 318.294 | OK | 316.98 | 574.723 | 934.563 | 1694.48 | 2755.4 |   | 10 |   |
| SGM-1261 | BB-20 | BB-19 | 312 | 0.4391 | 10 | 395.147 | OK | 283.569 | 514.144 | 836.055 | 1515.87 | 2464.97 |   | 10 |   |
| SGM-1258 | BB-19 | BB-18 | 327 | 0.4006 | 10 | 397.517 | OK | 270.855 | 491.093 | 798.571 | 1447.91 | 2354.45 |   | 10 |   |
| SGM-1255 | BB-18 | BB-17 | 296 | 0.5203 | 10 | 399.602 | OK | 308.667 | 559.65 | 910.052 | 1650.03 | 2683.14 |   | 10 |   |
| SGM-1252 | BB-17 | BB-16 | 288 | 0.3611 | 10 | 402.143 | OK | n/a | 466.254 | 758.18 | 1374.67 | 2235.37 |   | 10 |   |
| SGM-1249 | BB-16 | BB-15 | 195 | 0.5231 | 8 | 405.284 | Phase 2 | 309.498 | 561.157 | 912.504 | 1654.48 | 2690.37 | 10 | 10 | 561.157 |
| SGM-1246 | BB-15 | BB-14 | 264 | 0.5152 | 8 | 407.911 | Phase 2 | 307.144 | 556.89 | 905.564 | 1641.9 | 2669.91 | 10 | 10 | 556.89 |
| SGM-1243 | BB-14 | BB-13 | 341 | 0.3812 | 10 | 408.796 | OK | n/a | 479.067 | 779.016 | 1412.45 | 2296.8 |   | 10 |   |
| SGM-1240 | BB-13 | BB-12 | 372 | 0.4194 | 10 | 411.166 | OK | 277.119 | 502.45 | 817.039 | 1481.39 | 2408.9 |   | 10 |   |
| SGM-1237 | BB-12 | BB-11 | 195 | 0.3385 | 12 | 562.633 | OK | n/a | 451.395 | 734.018 | 1330.86 | 2164.13 |   | 12 |   |
| SGM-1234 | BB-11 | BB-10 | 304 | 0.2993 | 12 | 564.75 | OK | n/a | 424.508 | 690.297 | 1251.59 | 2035.23 |   | 12 |   |
| SGM-1231 | BB-10 | BB-09 | 195 | 0.359 | 12 | 565.57 | OK | n/a | 464.872 | 755.933 | 1370.6 | 2228.74 |   | 12 |   |
| SGM-1228 | BB-09 | BB-08 | 281 | 0.4804 | 12 | 568.163 | OK | 296.612 | 537.794 | 874.512 | 1585.6 | 2578.35 |   | 12 |   |
| SGM-1225 | BB-08 | BB-07 | 327 | 0.3303 | 12 | 571.364 | OK | n/a | 445.902 | 725.087 | 1314.67 | 2137.8 |   | 12 |   |
| SGM-1222 | BB-07 | BB-06 | 304 | 0.4112 | 12 | 672.443 | OK | 274.406 | 497.531 | 809.04 | 1466.89 | 2385.32 |   | 12 |   |
| SGM-1219 | BB-06 | BB-05 | 264 | 0.3485 | 12 | 673.66 | OK | n/a | 458.03 | 744.807 | 1350.43 | 2195.94 |   | 12 |   |
| SGM-1216 | BB-05 | BB-04 | 281 | 0.4413 | 12 | 673.66 | OK | 284.271 | 515.418 | 838.126 | 1519.62 | 2471.08 |   | 12 |   |
| SGM-1213 | BB-04 | BB-03 | 195 | 0.3795 | 12 | 723.979 | OK | n/a | 477.97 | 777.231 | 1409.21 | 2291.54 |   | 12 |   |
| SGM-1210 | BB-03 | BB-02 | 296 | 0.4595 | 12 | 726.492 | OK | 290.067 | 525.927 | 855.215 | 1550.61 | 2521.46 |   | 12 |   |
| SGM-1207 | BB-02 | BB-01 | 296 | 0.3986 | 12 | 728.079 | OK | n/a | 489.888 | 796.612 | 1444.35 | 2348.68 |   | 12 |   |
| SGM-1204 | BB-01 | BBPS | 327 | 0.5199 | 12 | 729.217 | OK | 308.55 | 559.439 | 909.709 | 1649.41 | 2682.13 |   | 12 |   |

… (more columns in the original file)

**Sheet: PumpStation**

| Buckhorn Branch Pump Station check (5.4.D) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Drawdown test 11/13/2025 by T. Bennett and R. Delgado. Pump rate = volume / fill time + volume / drawdown time. One pump at a time. |   |   |   |   |   |   |   |
| Test date | 2025-11-13 |   |   |   |   |   |   |
| Test band volume, gal | 940 |   |   |   |   |   |   |
| Pump and run | Fill min | Fill sec | Drawdown min | Drawdown sec | Influent, gpm | Pump rate, gpm | Reported, gpm |
| Pump 1, run 1 | 5 | 41 | 1 | 38 | 165.396 | 740.906 | 741 |
| Pump 1, run 2 | 5 | 52 | 1 | 37 | 160.227 | 741.671 | 742 |
| Pump 1, run 3 | 6 | 0 | 1 | 36 | 156.667 | 744.167 | 744 |
| Pump 2, run 1 | 5 | 49 | 1 | 42 | 161.605 | 714.546 | 715 |
| Pump 2, run 2 | 5 | 38 | 1 | 43 | 166.864 | 714.437 | 714 |
| Pump 2, run 3 | 5 | 55 | 1 | 41 | 158.873 | 717.289 | 717 |
| Pump 1 average, gpm |   |   |   |   |   | 742 | 742 |
| Pump 2 average, gpm |   |   |   |   |   | 715 | 715 |
| Firm capacity: largest pump (Pump 1) out, gpm |   |   |   |   |   | 715 |   |
| Not used: nameplate 800 gpm (not measured) and about 1,010 gpm with both pumps running (no pump out of service). |   |   |   |   |   |   |   |
| Peak flow at station, gpm | Existing | Existing + committed | Plus Phase 1 | Plus Phases 1-2 | Plus Phases 1-3 |   |   |
| Peak flow | 571.3 | 632.967 | 661.3 | 701.3 | 729.217 |   |   |
| Firm capacity | 715 | 715 | 715 | 715 | 715 |   |   |
| Room left (short if negative) | 143.7 | 82.0333 | 53.7 | 13.7 | -14.2167 |   |   |
| Result | OK | OK | OK | OK | Short |   |   |
| First short at | Phase 3 |   |   |   |   |   |   |
| Short at build-out, gpm | 14.2167 |   |   |   |   |   |   |
| Project flow the station can take, gpd average | 47251.2 |   |   |   |   |   |   |
| Finding (5.5) | Charged to project, Phase 3 |   |   |   |   |   |   |

**Sheet: Project**

| Proposed flow, Ellison Farm (5.3.D, 5.3.E) |   |   |   |   |   |
|---|---|---|---|---|---|
| Counts from the Dunning Ward request of 1/29/2026. Rates from Table 5-1. |   |   |   |   |   |
| Phase | Use | Quantity | gpd per unit | Average gpd |   |
| 1 | Single-family detached, lots | 68 | 240 | 16320 |   |
| 2 | Single-family detached, lots | 46 | 240 | 11040 |   |
| 2 | Townhouses, units | 60 | 200 | 12000 |   |
| 3 | Single-family detached, lots | 54 | 240 | 12960 |   |
| 3 | Amenity center with pool, persons | 120 | 10 | 1200 |   |
| 3 | Day care, 110 children + 18 staff | 128 | 15 | 1920 |   |
| Phase |   | Phase average, gpd | Phase peak, gpm | Cumulative average, gpd | Cumulative peak, gpm |
| 1 | Phase 1 | 16320 | 28.3333 | 16320 | 28.3333 |
| 2 | Phase 2 | 23040 | 40 | 39360 | 68.3333 |
| 3 | Phase 3 | 16080 | 27.9167 | 55440 | 96.25 |

**Sheet: Committed**

| Committed flow (5.3.C) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Town Sewer Flow Allocation Ledger, connected flow as of 2/1/2026, the day monitoring ended. Counted = Buckhorn Branch and Active: allocated less connected. |   |   |   |   |   |   |   |   |   |   |   |
| Alloc. No. | Project | Sewer basin | Tie-in MH | Units / use | Allocated gpd | Council approval | Status | Connected gpd | Counted? | Committed, gpd avg | Ledger note |
| FA-2021-05 | Tillery Commons | Buckhorn Branch | BB-C07 | 26 SFD | 6240 | 2021-05-18 | Closed | 6240 | No | 0 | Built out 2023 |
| FA-2021-09 | Sandy Run Estates Ph 3 | Sandy Run | SR-31 | 48 SFD | 11520 | 2021-09-21 | Closed | 11520 | No | 0 |   |
| FA-2022-02 | Old Gin Lot | Buckhorn Branch | BB-B05 | 18 TH | 3600 | 2022-02-15 | Expired | 0 | No | 0 | No permit in 24 mo. Lapsed 2/15/24, not renewed |
| FA-2022-06 | Town Branch Crossing | Town Branch | TB-12 | 84 apts | 15120 | 2022-06-21 | Active | 10080 | No | 0 | Bldg C under construction |
| FA-2022-11 | Weathers Glen | Buckhorn Branch | BB-D04 | 31 SFD | 7440 | 2022-11-15 | Active | 4560 | Yes | 2880 | 19 of 31 CO'd |
| FA-2023-01 | Sandy Run Medical | Sandy Run | SR-08 | 9,000 sf med office | 2250 | 2023-01-17 | Closed | 2250 | No | 0 |   |
| FA-2023-07 | Hadley Place | Buckhorn Branch | BB-C05 | 22 SFD | 5280 | 2023-07-18 | Active | 3840 | Yes | 1440 | 16 of 22 CO'd |
| FA-2023-10 | Peele Tract | Sandy Run | SR-40 | 110 SFD | 26400 | 2023-10-17 | Active | 7200 | No | 0 | 30 of 110 CO'd |
| FA-2024-03 | Mill Street Lofts | Buckhorn Branch | BB-A04 | 36 apts (2BR) | 6480 | 2024-03-19 | Active | 0 | Yes | 6480 | Permit extended, site work started Dec |
| FA-2024-05 | Harris Tire | Town Branch | TB-03 | 6 employees | 150 | 2024-05-21 | Closed | 150 | No | 0 |   |
| FA-2024-09 | Corbin Mill Elem. addition | Buckhorn Branch | BB-B07 | 150 students | 1800 | 2024-09-17 | Active | 0 | Yes | 1800 | Opens Aug 2026 |
| FA-2024-10 | Creekside Car Wash | Buckhorn Branch | BB-B11 | 1 tunnel | 4000 | 2024-10-15 | Withdrawn | 0 | No | 0 | Applicant letter 3/4/25, allocation released |
| FA-2025-01 | Buckhorn Senior Living Ph 2 | Buckhorn Branch | BB-E05 | 40 beds | 4800 | 2025-01-21 | Active | 0 | Yes | 4800 | Under construction |
| FA-2025-04 | Route 96 Retail | Buckhorn Branch | BB-B10 | 22,000 sf | 2200 | 2025-04-15 | Active | 0 | Yes | 2200 |   |
| FA-2025-06 | Piper Street Townhomes | Buckhorn Branch | BB-B04 | 44 TH | 8800 | 2025-06-17 | Active | 2000 | Yes | 6800 | 10 of 44 CO'd |
| FA-2025-07 | Town Branch Storage | Town Branch | TB-15 | 2 employees | 50 | 2025-07-15 | Active | 0 | No | 0 |   |
| FA-2025-08 | Fieldcrest | Buckhorn Branch | BB-F04 | 28 SFD | 6720 | 2025-08-19 | Active | 0 | Yes | 6720 | Permit rec'd 1/12/26 |
| FA-2025-10 | Depot Taproom | Buckhorn Branch | BB-A02 | 60 seats | 2400 | 2025-10-21 | Active | 0 | Yes | 2400 | Upfit permit issued |
| FA-2026-01 | Ellison Farm | Buckhorn Branch | BB-33 | see request | TBD |   | Pending | 0 | No | 0 | This is the one under review |
| Total committed, not yet connected |   |   |   |   |   |   |   |   |   | 35520 |   |
| Peak, gpm |   |   |   |   |   |   |   |   |   | 61.6667 |   |

**Sheet: Loads**

| Flow entering at each manhole |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Existing peak: each meter increment spread by winter average billed water use (5.3.B). Committed: entered at its tie-in, times the peaking factor (5.3.C, 5.3.E). |   |   |   |   |   |   |   |   |   |   |   |
| Manhole | Joins trunk at MH no. | Meter area | Winter avg water use, gpd | Share of meter area | Existing peak, gpm | Committed, gpd avg | Committed peak, gpm | Note | Branch | Joins trunk at MH | MH no. |
| BB-01 | 1 | M-3 | 430 | 0.0082 | 1.1376 | 0 | 0 |   | A | BB-07 | 7 |
| BB-02 | 2 | M-3 | 600 | 0.0114 | 1.5873 | 0 | 0 |   | B | BB-12 | 12 |
| BB-03 | 3 | M-3 | 950 | 0.018 | 2.5133 | 0 | 0 |   | C | BB-20 | 20 |
| BB-04 | 4 | M-3 | 440 | 0.0083 | 1.164 | 0 | 0 |   | D | BB-30 | 30 |
| BB-05 | 5 | M-3 | 0 | 0 | 0 | 0 | 0 |   | E | BB-28 | 28 |
| BB-06 | 6 | M-3 | 460 | 0.0087 | 1.217 | 0 | 0 |   | F | BB-04 | 4 |
| BB-07 | 7 | M-3 | 1320 | 0.025 | 3.4921 | 0 | 0 |   |   |   |   |
| BB-08 | 8 | M-3 | 1210 | 0.0229 | 3.2011 | 0 | 0 |   |   |   |   |
| BB-09 | 9 | M-3 | 980 | 0.0186 | 2.5926 | 0 | 0 | Park restroom |   |   |   |
| BB-10 | 10 | M-3 | 310 | 0.0059 | 0.8201 | 0 | 0 |   | Meter area | Water use, gpd | Increment, gpm |
| BB-11 | 11 | M-3 | 800 | 0.0152 | 2.1164 | 0 | 0 |   | M-1 | 48810 | 202.4 |
| BB-12 | 12 | M-2 | 0 | 0 | 0 | 0 | 0 |   | M-2 | 80340 | 229.4 |
| BB-13 | 13 | M-2 | 830 | 0.0103 | 2.37 | 0 | 0 |   | M-3 | 52730 | 139.5 |
| BB-14 | 14 | M-2 | 310 | 0.0039 | 0.8852 | 0 | 0 |   |   |   |   |
| BB-15 | 15 | M-2 | 920 | 0.0115 | 2.6269 | 0 | 0 |   | M-1 area: BB-23 and everything above it. |   |   |
| BB-16 | 16 | M-2 | 1100 | 0.0137 | 3.1409 | 0 | 0 |   | M-2 area: BB-12 to BB-22 and branches B, C. |   |   |
| BB-17 | 17 | M-2 | 890 | 0.0111 | 2.5413 | 0 | 0 |   | M-3 area: BB-01 to BB-11 and branches A, F. |   |   |
| BB-18 | 18 | M-2 | 730 | 0.0091 | 2.0844 | 0 | 0 |   |   |   |   |
| BB-19 | 19 | M-2 | 830 | 0.0103 | 2.37 | 0 | 0 |   |   |   |   |
| BB-20 | 20 | M-2 | 1160 | 0.0144 | 3.3122 | 0 | 0 |   |   |   |   |
| BB-21 | 21 | M-2 | 920 | 0.0115 | 2.6269 | 0 | 0 |   |   |   |   |
| BB-22 | 22 | M-2 | 1290 | 0.0161 | 3.6834 | 0 | 0 |   |   |   |   |
| BB-23 | 23 | M-1 | 470 | 0.0096 | 1.9489 | 0 | 0 |   |   |   |   |
| BB-24 | 24 | M-1 | 1360 | 0.0279 | 5.6395 | 0 | 0 |   |   |   |   |
| BB-25 | 25 | M-1 | 910 | 0.0186 | 3.7735 | 0 | 0 |   |   |   |   |
| BB-26 | 26 | M-1 | 1230 | 0.0252 | 5.1004 | 0 | 0 |   |   |   |   |
| BB-27 | 27 | M-1 | 590 | 0.0121 | 2.4465 | 0 | 0 |   |   |   |   |
| BB-28 | 28 | M-1 | 280 | 0.0057 | 1.1611 | 0 | 0 |   |   |   |   |
| BB-29 | 29 | M-1 | 340 | 0.007 | 1.4099 | 0 | 0 |   |   |   |   |
| BB-30 | 30 | M-1 | 600 | 0.0123 | 2.488 | 0 | 0 |   |   |   |   |
| BB-31 | 31 | M-1 | 720 | 0.0148 | 2.9856 | 0 | 0 |   |   |   |   |
| BB-32 | 32 | M-1 | 580 | 0.0119 | 2.4051 | 0 | 0 |   |   |   |   |
| BB-33 | 33 | M-1 | 790 | 0.0162 | 3.2759 | 0 | 0 |   |   |   |   |
| BB-34 | 34 | M-1 | 740 | 0.0152 | 3.0686 | 0 | 0 |   |   |   |   |
| BB-35 | 35 | M-1 | 1210 | 0.0248 | 5.0175 | 0 | 0 |   |   |   |   |
| BB-A01 | 7 | M-3 | 2710 | 0.0514 | 7.1694 | 0 | 0 |   |   |   |   |
| BB-A02 | 7 | M-3 | 8700 | 0.165 | 23.0163 | 2400 | 4.1667 | Mill St storefronts, 2 restaurants |   |   |   |
| BB-A03 | 7 | M-3 | 5240 | 0.0994 | 13.8627 | 0 | 0 | Mill St storefronts |   |   |   |
| BB-A04 | 7 | M-3 | 2900 | 0.055 | 7.6721 | 6480 | 11.25 |   |   |   |   |
| BB-A05 | 7 | M-3 | 2840 | 0.0539 | 7.5134 | 0 | 0 |   |   |   |   |
| BB-A06 | 7 | M-3 | 2430 | 0.0461 | 6.4287 | 0 | 0 |   |   |   |   |
| BB-A07 | 7 | M-3 | 3430 | 0.065 | 9.0742 | 0 | 0 |   |   |   |   |
| BB-A08 | 7 | M-3 | 2810 | 0.0533 | 7.434 | 0 | 0 |   |   |   |   |
| BB-B01 | 12 | M-2 | 2440 | 0.0304 | 6.9671 | 0 | 0 |   |   |   |   |
| BB-B02 | 12 | M-2 | 3570 | 0.0444 | 10.1937 | 0 | 0 |   |   |   |   |
| BB-B03 | 12 | M-2 | 6900 | 0.0859 | 19.702 | 0 | 0 | Laundromat + 2 retail |   |   |   |
| BB-B04 | 12 | M-2 | 2030 | 0.0253 | 5.7964 | 6800 | 11.8056 |   |   |   |   |
| BB-B05 | 12 | M-2 | 3600 | 0.0448 | 10.2793 | 0 | 0 |   |   |   |   |
| BB-B06 | 12 | M-2 | 3930 | 0.0489 | 11.2216 | 0 | 0 |   |   |   |   |
| BB-B07 | 12 | M-2 | 8170 | 0.1017 | 23.3283 | 1800 | 3.125 | Corbin Mill Elementary |   |   |   |
| BB-B08 | 12 | M-2 | 2880 | 0.0358 | 8.2235 | 0 | 0 |   |   |   |   |
| BB-B09 | 12 | M-2 | 1950 | 0.0243 | 5.568 | 0 | 0 |   |   |   |   |
| BB-B10 | 12 | M-2 | 6500 | 0.0809 | 18.5599 | 2200 | 3.8194 | Rt 96 grocery plaza |   |   |   |
| BB-B11 | 12 | M-2 | 2500 | 0.0311 | 7.1384 | 0 | 0 |   |   |   |   |
| BB-B12 | 12 | M-2 | 2010 | 0.025 | 5.7393 | 0 | 0 |   |   |   |   |
| BB-C01 | 20 | M-2 | 2070 | 0.0258 | 5.9106 | 0 | 0 |   |   |   |   |
| BB-C02 | 20 | M-2 | 4940 | 0.0615 | 14.1055 | 0 | 0 | Dental / vet office |   |   |   |

… (24 more rows in the original file)

**Sheet: DryWeather**

| Average dry-weather flow and metered peaks (5.3.A, 5.3.B) |   |   |   |   |   |
|---|---|---|---|---|---|
| Dry day: under 0.05 in of rain that day and on each of the two days before. Days before monitoring began are taken as dry. |   |   |   |   |   |
| Date | Rain, in | Dry day? (1=yes) | M-1 daily mean, gpm | M-2 daily mean, gpm | M-3 daily mean, gpm |
| 2026-01-05 | 0 | 1 | 41.4625 | 105.042 | 153.029 |
| 2026-01-06 | 0 | 1 | 41.975 | 105.292 | 154.646 |
| 2026-01-07 | 0 | 1 | 42.2375 | 104.917 | 155.154 |
| 2026-01-08 | 0 | 1 | 41.9292 | 104.263 | 153.658 |
| 2026-01-09 | 0 | 1 | 42.2292 | 104.796 | 155.363 |
| 2026-01-10 | 2.31 | 0 | 112.796 | 245.717 | 325.525 |
| 2026-01-11 | 0 | 0 | 67.7125 | 157.363 | 224.988 |
| 2026-01-12 | 0 | 0 | 48.6292 | 118.854 | 173.075 |
| 2026-01-13 | 0 | 1 | 44.4042 | 109.675 | 159.067 |
| 2026-01-14 | 0 | 1 | 43.1708 | 105.946 | 156.529 |
| 2026-01-15 | 0 | 1 | 42.0292 | 105.617 | 153.55 |
| 2026-01-16 | 0 | 1 | 41.6333 | 104.508 | 153.354 |
| 2026-01-17 | 0.38 | 0 | 50.2125 | 120.8 | 172.363 |
| 2026-01-18 | 0 | 0 | 49.5333 | 120.312 | 175.358 |
| 2026-01-19 | 0 | 0 | 43.5083 | 108.575 | 157.908 |
| 2026-01-20 | 0 | 1 | 42.7542 | 104.787 | 157.133 |
| 2026-01-21 | 0 | 1 | 42.1792 | 104.783 | 155.662 |
| 2026-01-22 | 0 | 1 | 41.775 | 106.246 | 154.308 |
| 2026-01-23 | 0 | 1 | 42.0333 | 104.325 | 154.333 |
| 2026-01-24 | 0.38 | 0 | 44.4667 | 109.825 | 157.483 |
| 2026-01-25 | 0.45 | 0 | 68.4947 | 163.5 | 230.546 |
| 2026-01-26 | 0 | 0 | 46.7 | 113.304 | 165.029 |
| 2026-01-27 | 0 | 0 | 43.6667 | 109.183 | 158.875 |
| 2026-01-28 | 0 | 1 | 42.6042 | 106.067 | 155.963 |
| 2026-01-29 | 0.03 | 1 | 43.5333 | 107.633 | 155.8 |
| 2026-01-30 | 0 | 1 | 42.3375 | 104.446 | 155.104 |
| 2026-01-31 | 0 | 1 | 42.2625 | 105.487 | 154.012 |
| 2026-02-01 | 0 | 1 | 42.3292 | 105.479 | 154.662 |
| Result |   |   | M-1 | M-2 | M-3 |
| Dry days counted |   |   | 18 | 18 | 18 |
| Average dry-weather flow, gpm |   |   | 42.3822 | 105.517 | 155.074 |
| Average dry-weather flow, gpd |   |   | 61030.3 | 151945 | 223306 |
| Highest hourly flow, gpm |   |   | 202.4 | 431.8 | 571.3 |
| Hour of highest flow (beginning) |   |   | 2026-01-10 13:00 | 2026-01-10 14:00 | 2026-01-10 15:00 |
| Increment over next meter upstream, gpm |   |   | 202.4 | 229.4 | 139.5 |
| Monitoring length, days |   |   | 28 |   |   |
| Largest 24-hour rain, in |   |   | 2.31 |   |   |

**Sheet: Sensitivity**

| How firm are the close calls? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| For judgment only; Section 5 does not call for this. Field checks put the meters within 5 percent, so existing peaks are moved up and down 5 percent. |   |   |   |   |   |   |   |   |   |
| Element | Meter factor | Limit, gpm | Existing peak, gpm | Existing + committed | Plus Phase 1 | Plus Phases 1-2 | Plus Phases 1-3 | First fails at | Project flow it can take, gpd |
| BB-27 to BB-26 | 0.95 | 264.399 | 176.641 | 189.974 | 218.307 | 258.307 | 286.224 | Phase 3 | 42868.5 |
| BB-27 to BB-26 | 1 | 264.399 | 185.938 | 199.271 | 227.604 | 267.604 | 295.521 | Phase 2 | 37513.5 |
| BB-27 to BB-26 | 1.05 | 264.399 | 195.234 | 208.568 | 236.901 | 276.901 | 304.818 | Phase 2 | 32158.5 |
| BB-26 to BB-25 | 0.95 | 264.399 | 181.486 | 194.82 | 223.153 | 263.153 | 291.07 | Phase 3 | 40077.5 |
| BB-26 to BB-25 | 1 | 264.399 | 191.038 | 204.371 | 232.705 | 272.705 | 300.621 | Phase 2 | 34575.6 |
| BB-26 to BB-25 | 1.05 | 264.399 | 200.59 | 213.923 | 242.257 | 282.257 | 310.173 | Phase 2 | 29073.7 |
| BB-24 to BB-23 | 0.95 | 296.724 | 190.429 | 203.762 | 232.095 | 272.095 | 300.012 | Phase 3 | 53546.3 |
| BB-24 to BB-23 | 1 | 296.724 | 200.451 | 213.784 | 242.118 | 282.118 | 310.034 | Phase 3 | 47773.3 |
| BB-24 to BB-23 | 1.05 | 296.724 | 210.474 | 223.807 | 252.14 | 292.14 | 320.057 | Phase 3 | 42000.3 |
| BB-16 to BB-15 | 0.95 | 357.747 | 278.541 | 294.374 | 322.707 | 362.707 | 390.624 | Phase 2 | 36502.8 |
| BB-16 to BB-15 | 1 | 357.747 | 293.201 | 309.034 | 337.367 | 377.367 | 405.284 | Phase 2 | 28058.6 |
| BB-16 to BB-15 | 1.05 | 357.747 | 307.861 | 323.694 | 352.027 | 392.027 | 419.944 | Phase 2 | 19614.4 |
| BB-15 to BB-14 | 0.95 | 355.026 | 281.036 | 296.87 | 325.203 | 365.203 | 393.12 | Phase 2 | 33498.3 |
| BB-15 to BB-14 | 1 | 355.026 | 295.827 | 311.661 | 339.994 | 379.994 | 407.911 | Phase 2 | 24978.5 |
| BB-15 to BB-14 | 1.05 | 355.026 | 310.619 | 326.452 | 354.786 | 394.786 | 422.702 | Phase 2 | 16458.6 |
| Pump station | 0.95 | 715 | 542.735 | 604.402 | 632.735 | 672.735 | 700.652 | OK | 63704.6 |
| Pump station | 1 | 715 | 571.3 | 632.967 | 661.3 | 701.3 | 729.217 | Phase 3 | 47251.2 |
| Pump station | 1.05 | 715 | 599.865 | 661.532 | 689.865 | 729.865 | 757.782 | Phase 2 | 30797.8 |
| What the uncorrected GIS would have said |   |   |   |   |   |   |   |   |   |
| Pipe | Diam., in (GIS) | Slope, % (GIS) | Limit, gpm (GIS) |   | Build-out flow, gpm |   | Result with GIS | Result, corrected |   |
| BB-28 to BB-27 | 8 | 0.4104 | 316.9 |   | 293.074 |   | Passes | Passes |   |
| BB-27 to BB-26 | 8 | 0.4808 | 342.998 |   | 295.521 |   | Passes | Fails, Phase 2 |   |
| BB-16 to BB-15 | 10 | 0.5231 | 648.638 |   | 405.284 |   | Passes | Fails, Phase 2 |   |
| BB-15 to BB-14 | 10 | 0.5152 | 643.706 |   | 407.911 |   | Passes | Fails, Phase 2 |   |

**Sheet: Checks**

| Checks and assumptions |   |   |   |
|---|---|---|---|
| Check | This workbook | Should be | Result |
| Existing flow in pipe BB-23 to BB-22 equals the M-1 peak, gpm | 202.4 | 202.4 | OK |
| Existing flow in pipe BB-12 to BB-11 equals the M-2 peak, gpm | 431.8 | 431.8 | OK |
| Existing flow in pipe BB-01 to BBPS equals the M-3 peak, gpm | 571.3 | 571.3 | OK |
| Every counted ledger allocation lands on a manhole, gpd | 35520 | 35520 | OK |
| Winter average water use on Loads equals the export total, gpd | 181880 | 181880 | OK |
| Project build-out flow, gpd | 55440 | 55440 | OK |
| Pipes run end to end, BB-33 to BBPS (breaks found) | 0 | 0 | OK |
| Largest difference from Table 5-2, Q/Qfull | 0.0005 | 0 | OK |
| Monitoring period, days (5.3.B: at least 21) | 28 | 21 | OK |
| Largest 24-hour rain, in (5.3.B: at least 2.0) | 2.31 | 2 | OK |
| Drawdown test no more than 12 months old on the analysis date (5.4.D) | 2025-11-13 | 2025-02-18 | OK |
| Do the meters agree with Manning at n = 0.013? Depth at the metered peak hour |   |   |   |
| Meter and pipe | Metered depth, in | Calculated depth, in | Difference, in |
| M-1, BB-23 to BB-22 | 4.05 | 4.0833 | -0.0333 |
| M-2, BB-12 to BB-11 | 5.83 | 5.7449 | 0.0851 |
| M-3, BB-01 to BBPS | 5.92 | 5.9681 | -0.0481 |
| Assumptions and readings of Section 5 |   |   |   |
| The limit for existing mains is taken as 0.912 of full flow, the Table 5-2 value for d/D 0.75. The d/D columns are computed directly; both give the same pass or fail result. |   |   |   |
| Billed water use at BB-23 is in the M-1 area and at BB-12 in the M-2 area, because each meter sat in the pipe leaving that manhole. |   |   |   |
| Meter peaks fell one to two hours apart. No credit is taken for that (5.3.B). |   |   |   |
| Committed counts only Buckhorn Branch allocations shown Active. Old Gin Lot (expired) and Creekside Car Wash (withdrawn) are left out. |   |   |   |
| Trunk mains only, BB-33 to the station (5.2). Branch mains that carry committed flow to the trunk were not checked. |   |   |   |
| Lined pipe uses nominal diameter and n = 0.013 (5.4.A). |   |   |   |
| Normal depth does not capture sags, roots or grease. GIS notes a sag in BB-26 to BB-25. |   |   |   |
| BB-27 to BB-25 falls 0.286 percent against the 0.28 percent minimum for 10-in. That is about 0.2 inch of fall per pipe, so confirm inverts in design. The whole run BB-27 to BB-22 averages 0.43 percent, so it can be regraded if needed. |   |   |   |
| Manhole rim at BB-27 was not reshot. It may carry the same benchmark error as the old inverts; it is not used here. |   |   |   |
| Wastewater treatment plant capacity is reviewed separately and is not covered. |   |   |   |

**Sheet: Curve**

| Partly full flow, Manning, constant n (5.4.A) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Computed directly from circular geometry. The Capacity sheet reads d/D from this table by straight-line interpolation. Max Q/Qfull is near d/D 0.938. |   |   |   |   |   |   |   |
| d/D | Angle, rad | Area / full area | Q / Q full | d/D | Table 5-2 | This sheet | Difference |
| 0 | 0 | 0 | 0 | 0.3 | 0.196 | 0.1958 | -0.0002 |
| 0.005 | 0.2831 | 0.0006 | 0 | 0.4 | 0.337 | 0.337 | -0 |
| 0.01 | 0.4007 | 0.0017 | 0.0002 | 0.5 | 0.5 | 0.5 | 0 |
| 0.015 | 0.4911 | 0.0031 | 0.0004 | 0.6 | 0.672 | 0.6718 | -0.0002 |
| 0.02 | 0.5676 | 0.0048 | 0.0007 | 0.67 | 0.789 | 0.7893 | 0.0003 |
| 0.025 | 0.6351 | 0.0067 | 0.0011 | 0.7 | 0.837 | 0.8372 | 0.0002 |
| 0.03 | 0.6963 | 0.0087 | 0.0016 | 0.75 | 0.912 | 0.9119 | -0.0001 |
| 0.035 | 0.7528 | 0.011 | 0.0022 | 0.8 | 0.977 | 0.9775 | 0.0005 |
| 0.04 | 0.8054 | 0.0134 | 0.003 |   |   |   |   |
| 0.045 | 0.855 | 0.016 | 0.0038 |   |   |   |   |
| 0.05 | 0.9021 | 0.0187 | 0.0048 |   |   |   |   |
| 0.055 | 0.9469 | 0.0215 | 0.0059 |   |   |   |   |
| 0.06 | 0.9899 | 0.0245 | 0.0071 |   |   |   |   |
| 0.065 | 1.0312 | 0.0276 | 0.0084 |   |   |   |   |
| 0.07 | 1.0711 | 0.0308 | 0.0098 |   |   |   |   |
| 0.075 | 1.1096 | 0.0341 | 0.0114 |   |   |   |   |
| 0.08 | 1.147 | 0.0375 | 0.013 |   |   |   |   |
| 0.085 | 1.1834 | 0.041 | 0.0148 |   |   |   |   |
| 0.09 | 1.2188 | 0.0446 | 0.0167 |   |   |   |   |
| 0.095 | 1.2533 | 0.0483 | 0.0187 |   |   |   |   |
| 0.1 | 1.287 | 0.052 | 0.0209 |   |   |   |   |
| 0.105 | 1.32 | 0.0559 | 0.0231 |   |   |   |   |
| 0.11 | 1.3523 | 0.0598 | 0.0255 |   |   |   |   |
| 0.115 | 1.3839 | 0.0639 | 0.028 |   |   |   |   |
| 0.12 | 1.415 | 0.068 | 0.0306 |   |   |   |   |
| 0.125 | 1.4455 | 0.0721 | 0.0333 |   |   |   |   |
| 0.13 | 1.4755 | 0.0764 | 0.0361 |   |   |   |   |
| 0.135 | 1.5049 | 0.0807 | 0.0391 |   |   |   |   |
| 0.14 | 1.534 | 0.0851 | 0.0421 |   |   |   |   |
| 0.145 | 1.5626 | 0.0895 | 0.0453 |   |   |   |   |
| 0.15 | 1.5908 | 0.0941 | 0.0486 |   |   |   |   |
| 0.155 | 1.6186 | 0.0986 | 0.052 |   |   |   |   |
| 0.16 | 1.6461 | 0.1033 | 0.0555 |   |   |   |   |
| 0.165 | 1.6732 | 0.108 | 0.0591 |   |   |   |   |
| 0.17 | 1.7 | 0.1127 | 0.0629 |   |   |   |   |
| 0.175 | 1.7264 | 0.1175 | 0.0667 |   |   |   |   |
| 0.18 | 1.7526 | 0.1224 | 0.0707 |   |   |   |   |
| 0.185 | 1.7785 | 0.1273 | 0.0747 |   |   |   |   |
| 0.19 | 1.8041 | 0.1323 | 0.0789 |   |   |   |   |
| 0.195 | 1.8295 | 0.1373 | 0.0832 |   |   |   |   |
| 0.2 | 1.8546 | 0.1424 | 0.0876 |   |   |   |   |
| 0.205 | 1.8795 | 0.1475 | 0.0921 |   |   |   |   |
| 0.21 | 1.9041 | 0.1527 | 0.0966 |   |   |   |   |
| 0.215 | 1.9286 | 0.1579 | 0.1013 |   |   |   |   |
| 0.22 | 1.9528 | 0.1631 | 0.1061 |   |   |   |   |
| 0.225 | 1.9769 | 0.1684 | 0.111 |   |   |   |   |
| 0.23 | 2.0007 | 0.1738 | 0.116 |   |   |   |   |
| 0.235 | 2.0244 | 0.1791 | 0.1211 |   |   |   |   |
| 0.24 | 2.0479 | 0.1845 | 0.1263 |   |   |   |   |
| 0.245 | 2.0712 | 0.19 | 0.1316 |   |   |   |   |
| 0.25 | 2.0944 | 0.1955 | 0.137 |   |   |   |   |
| 0.255 | 2.1174 | 0.201 | 0.1425 |   |   |   |   |
| 0.26 | 2.1403 | 0.2066 | 0.148 |   |   |   |   |
| 0.265 | 2.163 | 0.2122 | 0.1537 |   |   |   |   |
| 0.27 | 2.1856 | 0.2178 | 0.1595 |   |   |   |   |
| 0.275 | 2.2081 | 0.2235 | 0.1653 |   |   |   |   |
| 0.28 | 2.2304 | 0.2292 | 0.1712 |   |   |   |   |

… (132 more rows in the original file)

… (2 more sheets in the original file: GIS\_export, Meters)

## Ellison\_Farm\_Capacity\_Memo.docx

[Open the file](output/Ellison_Farm_Capacity_Memo.docx) · Word document, 414 KB

| **To**      | Olga Rivera, Public Works Director, Town of Corbin Mill                                                    |
|-------------|------------------------------------------------------------------------------------------------------------|
| **From**    | Keisha Bell, Penrose Water Operations, Inc.                                                                |
| **Cc**      | Bradley Ramirez, PE                                                                                        |
| **Date**    | February 18, 2026                                                                                          |
| **Subject** | Ellison Farm downstream sewer capacity, manhole BB-33 to Buckhorn Branch Pump Station (Town case ZC-25-14) |

#### The short answer

**The Town’s sewer can take Phase 1 as it stands. Phases 2 and 3 need off-site work first.** Phase 2 needs two stretches of 8-inch sewer, 1,900 feet in all, replaced with 10-inch pipe. Phase 3 also needs more capacity at the Buckhorn Branch Pump Station, which would be short by 14 gallons per minute (gpm).

With today’s flow plus everything Council has already approved, every pipe on the route and the pump station pass. There is no existing Town deficiency, so under Section 5.5 of the Utility Standards this work is charged to the project. The treatment plant is being reviewed separately and is not covered here.

| **Phase** | **What is built**                   | **Average flow added, gallons per day (gpd)** | **Can the sewer take it as it stands?** | **What must be working first**                         |
|-----------|-------------------------------------|-----------------------------------------------|-----------------------------------------|--------------------------------------------------------|
| 1         | 68 houses                           | 16,320                                        | **Yes**                                 | Nothing                                                |
| 2         | 46 houses, 60 townhouses            | 23,040                                        | **No**, pipes too small                 | Both pipe replacements                                 |
| 3         | 54 houses, amenity center, day care | 16,080                                        | **No**, pipes and pump station          | Both pipe replacements and added pump station capacity |
| Total     |                                     | 55,440                                        |                                         |                                                        |

#### What has to be fixed

| **Improvement**                         | **Length** | **Pipe now** | **New pipe**   | **Triggered by** | **In service before Ellison Farm flow passes** |
|-----------------------------------------|------------|--------------|----------------|------------------|------------------------------------------------|
| **Lower run**, BB-16 to BB-14 (2 pipes) | 459 ft     | 8 in         | **10 in**      | Phase 2          | 24,900 gpd                                     |
| **Upper run**, BB-27 to BB-22 (5 pipes) | 1,441 ft   | 8 in         | **10 in**      | Phase 2          | 34,500 gpd                                     |
| **Pump station**, firm capacity         |            | 715 gpm      | 729 gpm needed | Phase 3          | 47,200 gpd                                     |

In the upper run, two pipes (BB-27 to BB-25) go over the limit with Phase 2 and one (BB-24 to BB-23) with Phase 3. The other two pass, but the Town’s standard does not let a larger pipe empty into a smaller one, so 10-inch has to continue to BB-22, where the existing 10-inch begins. The new pipe is sized for all three phases. The map on the last page shows both runs.

#### How much can be built before any off-site work

By the Town’s standard, about **24,900 gpd** on average. That is all of Phase 1 plus about 35 houses or 43 townhouses from Phase 2. The limit is the pipe from BB-15 to BB-14.

**We recommend writing the agreement around Phase 1 alone.** The flow meters are good to about 5 percent. If they read 5 percent low, the room left covers Phase 1 and almost nothing more. We also suggest tying each improvement to occupancy permits, so that it is in service before the homes that need it are connected.

#### Pump station

The station’s firm capacity, meaning what it can pump with its larger pump out of service, is **715 gpm**, measured November 13, 2025. The peak flow reaching it would be:

|                | **Today** | **With approved projects** | **With Phase 1** | **With Phases 1 and 2** | **With all three** |
|----------------|-----------|----------------------------|------------------|-------------------------|--------------------|
| Peak flow, gpm | 571       | 633                        | 661              | 701                     | **729**            |
| Room left, gpm | 144       | 82                         | 54               | 14                      | **Short 14**       |

Once the pipes are replaced, the station could take Phases 1 and 2 and about 32 of the Phase 3 houses. This is a close call: 14 gpm is 2 percent of the flow. With existing flow 5 percent higher, the station would come up short during Phase 2; with it 5 percent lower, it would pass at full build-out. Plan on the station being at its limit by the end of Phase 2.

#### How we got there

We followed Section 5 of the Utility Standards Manual (July 2024) and checked all 33 trunk pipes from BB-33 to the station. An existing pipe passes if peak flow fills it no deeper than three-quarters of its diameter (d/D of 0.75). Replacement pipe is sized to a tighter 0.67.

- **Existing flow** is the highest hour at each of three meters, January 5 to February 1, 2026. All three peaked on January 10, when 2.31 inches of rain fell.

- **Approved but not yet connected** flow is 35,520 gpd from nine active projects in the Town’s ledger. Expired and withdrawn allocations are left out.

- **Ellison Farm** flow is the counts in Dunning Ward’s January 29 request times the Town’s Table 5-1 rates. Approved and proposed average flows are multiplied by 2.5 to get peaks.

| **Meter**                  | **Average dry-weather flow** | **Highest hour** |
|----------------------------|------------------------------|------------------|
| M-1, BB-23 to BB-22        | 42.4 gpm (61,000 gpd)        | 202.4 gpm        |
| M-2, BB-12 to BB-11        | 105.5 gpm (151,900 gpd)      | 431.8 gpm        |
| M-3, into the pump station | 155.1 gpm (223,300 gpd)      | 571.3 gpm        |

Peak flow in gpm, with depth as a share of pipe diameter (d/D) in parentheses. Shaded is over the limit.

| **Pipes over the limit** | **Limit, gpm** | **Today**  | **With approved projects** | **Phase 1** | **Phases 1 and 2** | **All three phases** |
|--------------------------|----------------|------------|----------------------------|-------------|--------------------|----------------------|
| BB-27 to BB-26           | 264            | 186 (0.58) | 199 (0.61)                 | 228 (0.67)  | 268 (0.76)         | 296 (0.84)           |
| BB-26 to BB-25           | 264            | 191 (0.59) | 204 (0.62)                 | 233 (0.68)  | 273 (0.77)         | 301 (0.86)           |
| BB-24 to BB-23           | 297            | 200 (0.57) | 214 (0.59)                 | 242 (0.64)  | 282 (0.72)         | 310 (0.78)           |
| BB-16 to BB-15           | 358            | 293 (0.64) | 309 (0.67)                 | 337 (0.71)  | 377 (0.79)         | 405 (0.85)           |
| BB-15 to BB-14           | 355            | 296 (0.65) | 312 (0.68)                 | 340 (0.72)  | 380 (0.80)         | 408 (0.87)           |

#### What to keep in mind

- **The GIS errors changed the answer.** We used Reggie Delgado’s field measurements. With the uncorrected GIS, three of the five pipes above would have passed. GIS should be fixed before anyone designs from it.

- **The upper run is also a close call.** With existing flow 5 percent lower, it would not be needed until Phase 3. The lower run is needed for Phase 2 either way.

- **Confirm the grade before design.** BB-27 to BB-25 is barely steeper than the minimum for 10-inch pipe (0.286 percent against 0.28), and GIS notes a sag in BB-26 to BB-25. There is enough fall over the whole run to regrade it if needed.

- **Bigger storms will bring more flow.** The January 10 storm meets the standard’s 2.0-inch minimum. The standard does not call for scaling up to a larger storm, and we did not.

- **These numbers have a shelf life.** They assume the ledger as of February 1; new allocations upstream use up the same room. The pump test is good for this purpose until November 13, 2026, so the station should be retested before Phase 3.

The full calculations are in the attached workbook, Ellison_Farm_Capacity_Calculations.xlsx.

[TABLE]

#### Map. Buckhorn Branch trunk sewer: pipes and station that need work for Ellison Farm

(picture: Map of the Buckhorn Branch trunk sewer. Upper run BB-27 to BB-22 and lower run BB-16 to BB-14 are marked for 10-inch replacement with Phase 2; the pump station is marked short with Phase 3.)

Drawn from Town GIS coordinates exported 2/4/2026, with pipe sizes corrected by field measurement. NC State Plane NAD83, US ft. Not a survey.
