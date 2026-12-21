# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Harlow\_Fork\_2025\_creel\_calculations.xlsx

[Open the file](output/Harlow_Fork_2025_creel_calculations.xlsx) · Excel workbook, 356 KB

**Sheet: Read me**

| Harlow Fork Reservoir: 2025 creel survey and crappie tagging, calculations |   |
|---|---|
| How to follow a number |   |
| Path | Counts → Strata (hours) → Estimates ← Rates ← Interview days ← Ramp and Bank. Results and By season read from Estimates. Tags released and Tags returned → Exploitation → Limit 12. |
| Colors | Blue type is field data or a figure from a source document. Black is a formula. Yellow cells are my choices; change one on Settings and everything updates, except the Sensitivity sheet and the fixed columns on Checks. |
| Method |   |
| Hours | Each day: mean of the two counts × half the day length ÷ the probability of the shift worked. Averaged over sampled days in a group, times days in the group. Groups are month by weekday (WD) or weekend day and holiday (WE), with tournament days separate. |
| Boats to anglers | Clerks count every boat. Anglers fishing per boat on the water = angler-hours ÷ boat-hours over all boats met at the ramp, pleasure boats included. Using hours rather than a head count of boats matters, because a fishing boat is out almost three times as long as a pleasure boat and so is more … |
| Boat catch | Ramp trips are complete, so fish ÷ hours (ratio of sums). Worked directly as fish per boat-hour, so errors in the fishing share and the catch rate are not counted twice. |
| Bank catch | Bank anglers were still fishing, and a longer trip is more likely to be met on a walk. The right average is then the mean of individual rates, leaving out trips under half an hour (60 of 358). |
| Standard errors | Hours: day-to-day variance within groups. Rates: ratio variance with the day as the unit. Combined by the product formula, plus the covariance between boat and bank counts made on the same days. No finite-population discount is taken, because the day figures also carry the luck of which shift and … |
| Intervals | 95 percent, log-normal: estimate divided and multiplied by exp(1.96 × √ln(1+CV²)). Close to ± 1.96 SE when the SE is small, and never below zero for the rarer fish. With only 2 to 6 days in each group, season intervals are approximate. |
| Calls I made |   |
| 1. Summer shift odds | June to August use early 0.60, late 0.40 (May 27 email), not the protocol's 0.40 and 0.60. |
| 2. Lake closures | July 7 to 9, August 19 to 22 and Thanksgiving Day are out of the season: no one could fish. August 20 and 21 were sample days and go out with them. |
| 3. Ramp closure | October 13 to 24 carry no boat hours. Bank fishing was open and is counted. The two sample days in that stretch are used for bank only. |
| 4. Days missed for other reasons | March 19 (truck) and October 28 (flu) say nothing about the fishing, so they are dropped and the rest of the group stands in. |
| 5. Rained-out days | June 17, August 28 and September 19 are not dropped, because dropping them would replace storm days with fair ones. Each is entered at the rainy-day share seen on four days that were worked in rain (about 25 percent of usual boats, 34 percent of usual bank anglers). The log for June 17 says two … |
| 6. Tournaments | 10 were held (T25-07 was withdrawn; T25-10 moved to November 1). 6 of the 10 fell on sample days, against 30 of the 77 other weekend days and holidays open to fishing. Tournament boats are many, nearly all fish for bass and let them go. Left mixed in, they would raise hours and bass and shift the … |
| 7. Holidays | The seven on the lake calendar count as weekend days, as the protocol says. Veterans Day (November 11) was a sample day. Columbus Day is not on the calendar and counts as a weekday. |
| 8. Early zeros kept | Counts of zero at gate opening (March 1, November 1 and others) are real results of a random start time and stay in. |
| 9. Crappie tags | Result rests on the \$100 tags, assumed all reported. Fish under 8 inches at tagging are out (36 tagged, 6 returned), and so are fish caught in December 2025 (3) and fish released. A fish caught November 19 and reported December 3 is in. |
| Not known |   |
| Winter 2025 | No creel survey in January, February or December 2025. The tag result covers December 2024 to November 2025; the hours and catch do not. |
| Every second or third boat | When the ramp backed up clerks skipped boats, but the interval used was not recorded. Busy days therefore count for a little less in the rates than they should. |
| Catch by person | Boats give one total per party. This is why the saving from a lower limit is a range. |

**Sheet: Results**

| Harlow Fork Reservoir creel survey, March 1 to November 30, 2025 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every number on this sheet is a live link to the sheets behind it. |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Use and catch |   |   |   |   |   |   |   |   |   |   |   |   |
|   | BOAT |   |   |   | BANK AND PIER |   |   |   | COMBINED |   |   |   |
|   | Estimate | Standard error | 95% low | 95% high | Estimate | Standard error | 95% low | 95% high | Estimate | Standard error | 95% low | 95% high |
| Angler-hours | 44010 | 3555.39 | 37574.9 | 51547.2 | 16495.3 | 1116.8 | 14447.6 | 18833.2 | 60505.3 | 4232.7 | 52761.8 | 69385.3 |
| Largemouth bass caught | 6938.25 | 808.1 | 5526.42 | 8710.76 | 2449.04 | 403.325 | 1777.26 | 3374.75 | 9387.29 | 949.08 | 7703.72 | 11438.8 |
| Largemouth bass kept | 396.94 | 80.5419 | 267.762 | 588.438 | 385.234 | 106.716 | 226.085 | 656.413 | 782.174 | 136.759 | 556.666 | 1099.04 |
| Crappie caught | 20075.6 | 2417.07 | 15869.2 | 25397.1 | 4844.5 | 972.419 | 3281.52 | 7151.93 | 24920.1 | 2794.31 | 20017.1 | 31024 |
| Crappie kept | 13978 | 1665.26 | 11076.3 | 17639.9 | 2934.22 | 681.594 | 1872.22 | 4598.62 | 16912.3 | 1912.73 | 13559.3 | 21094.3 |
| Channel catfish caught | 3354.47 | 913.437 | 1985.95 | 5666.01 | 2908.63 | 414.761 | 2202.52 | 3841.11 | 6263.09 | 1027.8 | 4550.2 | 8620.79 |
| Channel catfish kept | 1933.78 | 561.329 | 1107.4 | 3376.84 | 1977.95 | 324.622 | 1436.95 | 2722.62 | 3911.73 | 663.162 | 2812.45 | 5440.69 |
| Caught = kept + released. Bass caught includes fish weighed in at tournaments and let go. The survey did not cover January, February or December. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Change since 2017 (March to November in both years) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 2017, corrected | Standard error | 2025 | Standard error | Change | 95% low | 95% high | Beyond chance? |   |   |   |   |
| Angler-hours | 64663.8 | 4600.46 | 60505.3 | 4232.7 | -0.0643 | -0.2303 | 0.1375 | No |   |   |   |   |
| Crappie kept | 24502.6 | 2508.51 | 16912.3 | 1912.73 | -0.3098 | -0.4877 | -0.07 | Yes |   |   |   |   |
| For crappie, other fair ways of making the comparison give a smaller or a larger drop, and not all of them are beyond chance. See Since 2017. |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Crappie: Resolution 2024-19 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Estimate | Standard error | 95% low | 95% high |   |   |   |   |   |   |   |   |
| Share of crappie 8 in. and longer caught and kept, Dec 1, 2024 to Nov 30, 2025 | 0.3889 | 0.0509 | 0.3012 | 0.5021 |   |   |   |   |   |   |   |   |
| Chance the true share is above 35 percent | 0.7905 |   |   |   |   |   |   |   |   |   |   |   |
| Cut in kept crappie needed to reach 35 percent | 0.1 |   |   |   |   |   |   |   |   |   |   |   |
| With a limit of 12 | Fewest fish saved | Most fish saved |   |   |   |   |   |   |   |   |   |   |
| Cut in kept crappie | 0.0572 | 0.1329 |   |   |   |   |   |   |   |   |   |   |
| Share taken afterward | 0.3666 | 0.3372 |   |   |   |   |   |   |   |   |   |   |
| Chance it ends at 35 percent or below | 0.362 | 0.6115 |   |   |   |   |   |   |   |   |   |   |

**Sheet: By season**

| Split by season |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spring = March to May, summer = June to August, fall = September to November. Season intervals are wide; treat differences between seasons with care. |   |   |   |   |   |   |   |   |   |   |   |   |
| Spring |   |   |   |   |   |   |   |   |   |   |   |   |
|   | BOAT |   |   |   | BANK AND PIER |   |   |   | COMBINED |   |   |   |
|   | Estimate | Standard error | 95% low | 95% high | Estimate | Standard error | 95% low | 95% high | Estimate | Standard error | 95% low | 95% high |
| Angler-hours | 18415.9 | 2071.67 | 14782.2 | 22942.8 | 5642.06 | 744.853 | 4360.62 | 7300.06 | 24058 | 2612.86 | 19457.3 | 29746.4 |
| Largemouth bass caught | 3040.08 | 459.08 | 2265.01 | 4080.38 | 804.585 | 231.212 | 463.233 | 1397.48 | 3844.67 | 549.882 | 2908.92 | 5081.43 |
| Largemouth bass kept | 129.673 | 31.5014 | 81.1006 | 207.336 | 55.5546 | 29.3127 | 21.0316 | 146.747 | 185.227 | 43.8722 | 117.176 | 292.801 |
| Crappie caught | 10921.6 | 1889.31 | 7800.49 | 15291.5 | 2242.23 | 831.36 | 1109.64 | 4530.81 | 13163.8 | 2246.81 | 9443.65 | 18349.5 |
| Crappie kept | 7484.09 | 1307.35 | 5327.99 | 10512.7 | 1369 | 593.402 | 607.029 | 3087.45 | 8853.09 | 1545.93 | 6303.37 | 12434.2 |
| Channel catfish caught | 883.944 | 209.99 | 558.447 | 1399.16 | 1090.03 | 266.663 | 679.546 | 1748.46 | 1973.97 | 372.979 | 1367.46 | 2849.48 |
| Channel catfish kept | 592.89 | 174.229 | 337.286 | 1042.2 | 717.658 | 210.387 | 408.796 | 1259.88 | 1310.55 | 289.315 | 854.621 | 2009.71 |
| Summer |   |   |   |   |   |   |   |   |   |   |   |   |
|   | BOAT |   |   |   | BANK AND PIER |   |   |   | COMBINED |   |   |   |
|   | Estimate | Standard error | 95% low | 95% high | Estimate | Standard error | 95% low | 95% high | Estimate | Standard error | 95% low | 95% high |
| Angler-hours | 11270.5 | 2121.58 | 7818.15 | 16247.3 | 6118.05 | 729.562 | 4846.94 | 7722.51 | 17388.6 | 2631.68 | 12946.9 | 23354 |
| Largemouth bass caught | 1756.27 | 336.672 | 1210.29 | 2548.56 | 1053.83 | 306.475 | 602.876 | 1842.08 | 2810.1 | 502.004 | 1985.42 | 3977.31 |
| Largemouth bass kept | 145.271 | 60.1343 | 66.6292 | 316.733 | 127.732 | 59.0631 | 53.9027 | 302.684 | 273.003 | 88.3108 | 147.11 | 506.632 |
| Crappie caught | 4834.77 | 1221.86 | 2968.78 | 7873.61 | 1394.72 | 383.456 | 821.703 | 2367.34 | 6229.5 | 1364.92 | 4075.04 | 9523.01 |
| Crappie kept | 3401.55 | 848.277 | 2101.83 | 5504.97 | 826.001 | 255.79 | 456.455 | 1494.73 | 4227.55 | 934.614 | 2755.17 | 6486.78 |
| Channel catfish caught | 899.849 | 400.638 | 391.012 | 2070.85 | 789.983 | 180.392 | 507.822 | 1228.92 | 1689.83 | 461.57 | 998.875 | 2858.75 |
| Channel catfish kept | 452.559 | 248.625 | 165.394 | 1238.31 | 558.157 | 182.02 | 299.333 | 1040.78 | 1010.72 | 321.005 | 550.496 | 1855.68 |
| Fall |   |   |   |   |   |   |   |   |   |   |   |   |
|   | BOAT |   |   |   | BANK AND PIER |   |   |   | COMBINED |   |   |   |
|   | Estimate | Standard error | 95% low | 95% high | Estimate | Standard error | 95% low | 95% high | Estimate | Standard error | 95% low | 95% high |
| Angler-hours | 14323.6 | 1273.22 | 12037.5 | 17043.8 | 4735.19 | 394.892 | 4022.3 | 5574.43 | 19058.8 | 1386.98 | 16528.4 | 21976.5 |
| Largemouth bass caught | 2141.89 | 331.03 | 1584.97 | 2894.51 | 590.632 | 115.317 | 404.275 | 862.894 | 2732.53 | 353.292 | 2123.08 | 3516.91 |
| Largemouth bass kept | 121.996 | 41.2293 | 64.0351 | 232.419 | 201.947 | 83.8369 | 92.4312 | 441.223 | 323.943 | 93.7456 | 185.813 | 564.757 |
| Crappie caught | 4319.24 | 852.506 | 2944.46 | 6335.93 | 1207.55 | 324.658 | 719.504 | 2026.63 | 5526.79 | 917.52 | 4000.57 | 7635.27 |
| Crappie kept | 3092.4 | 569.789 | 2161.55 | 4424.12 | 739.213 | 216.116 | 421.694 | 1295.81 | 3831.62 | 612.437 | 2806.63 | 5230.93 |
| Channel catfish caught | 1570.67 | 785.303 | 622.314 | 3964.26 | 1028.62 | 260.802 | 630.648 | 1677.72 | 2599.29 | 831.112 | 1410.21 | 4791.01 |
| Channel catfish kept | 888.332 | 465.933 | 338.028 | 2334.53 | 702.135 | 166.104 | 444.414 | 1109.31 | 1590.47 | 496.786 | 874.608 | 2892.25 |

**Sheet: Since 2017**

| Has use or crappie harvest changed since 2017? |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The 2017 totals cannot be set beside 2025 as printed: they cover twelve months and they count pleasure boats as fishing boats. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. 2017 report, Table 1 (typed in) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Boat | Bank | Total | SE | Crappie kept | SE | Season | Boat crappie | Bank crappie | In Mar-Nov |   |   |   |
| January | 1290 | 610 | 1900 | 460 | 1130 | 370 | Winter | 903 | 231.8 | 0 | 2017 Table 2 | Boat rate | Bank rate |
| February | 2740 | 1150 | 3890 | 780 | 2360 | 680 | Winter | 1918 | 437 | 0 | Winter | 0.7 | 0.38 |
| March | 5120 | 1490 | 6610 | 1260 | 3050 | 850 | Spring | 2560 | 491.7 | 1 | Spring | 0.5 | 0.33 |
| April | 10240 | 2480 | 12720 | 2160 | 5940 | 1540 | Spring | 5120 | 818.4 | 1 | Summer | 0.29 | 0.17 |
| May | 10870 | 2560 | 13430 | 2150 | 6280 | 1570 | Spring | 5435 | 844.8 | 1 | Fall | 0.41 | 0.23 |
| June | 9130 | 2210 | 11340 | 2040 | 3020 | 820 | Summer | 2647.7 | 375.7 | 1 |   |   |   |
| July | 8260 | 1870 | 10130 | 2030 | 2710 | 790 | Summer | 2395.4 | 317.9 | 1 |   |   |   |
| August | 7050 | 1700 | 8750 | 1840 | 2330 | 700 | Summer | 2044.5 | 289 | 1 |   |   |   |
| September | 6340 | 1460 | 7800 | 1480 | 2940 | 820 | Fall | 2599.4 | 335.8 | 1 |   |   |   |
| October | 5480 | 1430 | 6910 | 1240 | 2580 | 700 | Fall | 2246.8 | 328.9 | 1 |   |   |   |
| November | 2730 | 900 | 3630 | 830 | 1330 | 430 | Fall | 1119.3 | 207 | 1 |   |   |   |
| December | 1180 | 650 | 1830 | 480 | 1070 | 370 | Winter | 826 | 247 | 0 |   |   |   |
| Year | 70430 | 18510 | 88940 | 5292.55 | 34740 | 3070.67 |   | 29815.1 | 4925 |   |   |   |   |
| March to November | 65220 | 16100 | 81320 | 5192.37 | 30180 | 2948.36 |   | 26168.1 | 4009.2 |   |   |   |   |
| The report says months are independent, so standard errors combine as the root sum of squares. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Taking the pleasure boats out of 2017 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| In both years 63 percent of boats met at the ramp had been fishing. But fishing boats stay out longer than pleasure boats, so their share of boats on the water at any moment is higher than 63 percent. The 2025 interviews give that share; I apply it to 2017 season by season. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Boats fishing, 2025 | 0.6272 |   | Mean trip, fishing boats, h |   |   | 4.6695 |   |   |   |   |   |   |   |
| Boats fishing, 2017 | 0.6348 |   | Mean trip, other boats, h |   |   | 1.6722 |   |   |   |   |   |   |   |
| Season | 2025 boat-hours | 2025 boat angler-hours | 2017-way angler-hours, 2025 | Correction factor | CV of factor | 2017 boat hours, printed | 2017 boat hours, corrected | 2017 boat crappie, printed | 2017 boat crappie, corrected |   |   |   |   |
| Spring | 11239.3 | 18415.9 | 20801.9 | 0.8853 | 0.0473 | 26230 | 23221.4 | 13115 | 11610.7 |   |   |   |   |
| Summer | 11845.3 | 11270.5 | 21923.4 | 0.5141 | 0.1312 | 24440 | 12564.2 | 7087.6 | 3643.63 |   |   |   |   |
| Fall | 8812.18 | 14323.6 | 16309.7 | 0.8782 | 0.0346 | 14550 | 12778.2 | 5965.5 | 5239.05 |   |   |   |   |
| Total | 31896.8 | 44010 | 59035 |   |   | 65220 | 48563.8 | 26168.1 | 20493.4 |   |   |   |   |
| 3. Where the "down by a third" comes from |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Angler-hours | Note |   |   |   |   |   |   |   |   |   |   |   |
| 2017 as printed, January to December | 88940 | Twelve months, all boats counted as fishing boats |   |   |   |   |   |   |   |   |   |   |   |
| less January, February, December 2017 | -7620 | Not surveyed in 2025 |   |   |   |   |   |   |   |   |   |   |   |
| less pleasure boats counted as fishing boats | -16656.2 | Section 2 |   |   |   |   |   |   |   |   |   |   |   |
| 2017, corrected, March to November | 64663.8 | Comparable with 2025 |   |   |   |   |   |   |   |   |   |   |   |
| Difference left over | -4158.51 | This is the only part that could be a real change |   |   |   |   |   |   |   |   |   |   |   |
| 2025, March to November | 60505.3 | Estimates sheet |   |   |   |   |   |   |   |   |   |   |   |
| 4. The comparisons |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 2017 | SE | 2025 | SE | Change | 95% low | 95% high | Beyond chance? | How |   |   |   |   |
| Angler-hours (main) | 64663.8 | 4600.46 | 60505.3 | 4232.7 | -0.0643 | -0.2303 | 0.1375 | No | 2017 corrected with the 2025 factor, against the 2025 estimate |   |   |   |   |
| Crappie kept (main) | 24502.6 | 2508.51 | 16912.3 | 1912.73 | -0.3098 | -0.4877 | -0.07 | Yes | Same |   |   |   |   |
| 2025 the 2017 way |   | Rate | SE |   |   |   |   |   |   |   |   |   |   |
| Anglers per fishing party |   | 1.8508 | 0.0441 | 2017 report used 1.9 |   |   |   |   |   |   |   |   |   |
| Season |   | Boat crappie per angler-hour | SE |   | Bank crappie per hour | SE | Crappie kept, 2017 way | Variance | Boat rate, no tournaments | Crappie kept, 2017 way, no tournaments | Variance |   |   |
| Spring |   | 0.3554 | 0.0903 |   | 0.1778 | 0.0384 | 8395.33 | 4,232,536.38 | 0.4982 | 11366.7 | 3,301,853.42 |   |   |
| Summer |   | 0.2825 | 0.0509 |   | 0.1111 | 0.0258 | 6872.56 | 2,105,366.04 | 0.3239 | 7780.46 | 2,061,570.69 |   |   |
| Fall |   | 0.1896 | 0.0511 |   | 0.1034 | 0.0268 | 3582.36 | 780940 | 0.2739 | 4957 | 606727 |   |   |
| Checks on the main result | 2017 | SE | 2025 | SE | Change | 95% low | 95% high | Beyond chance? | How |   |   |   |   |
| Angler-hours, both years the 2017 way | 81320 | 5192.37 | 75530.3 | 5342.03 | -0.0712 | -0.2293 | 0.1193 | No | Pleasure boats left in, in both years |   |   |   |   |
| Crappie kept, both years the 2017 way | 30180 | 2948.36 | 18850.3 | 2668.12 | -0.3754 | -0.5535 | -0.1263 | Yes | Same |   |   |   |   |
| Angler-hours, 2017 cut to 63% of boats | 57499.8 | 3848.17 | 60505.3 | 4232.7 | 0.0523 | -0.1294 | 0.2719 | No | Simplest correction; takes too much off 2017, because fishing boats stay out longer |   |   |   |   |
| Crappie kept, 2017 cut to 63% of boats | 20619.9 | 2066.84 | 16912.3 | 1912.73 | -0.1798 | -0.3896 | 0.102 | No | Same |   |   |   |   |
| Crappie kept, 2017 way, tournament days out of 2025 rates | 30180 | 2948.36 | 24104.2 | 2443.39 | -0.2013 | -0.3935 | 0.0517 | No | 6 of 10 tournaments fell on sample days and they pull the 2025 rate down; taking them out gives a smaller drop |   |   |   |   |
| Not a fair comparison, shown only because it is being quoted: 2025 (nine months, fishing boats only) against 2017 as printed (twelve months, all boats). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Angler-hours |   |   |   |   | -0.3197 |   |   |   |   |   |   |   |   |
| Crappie kept |   |   |   |   | -0.5132 |   |   |   |   |   |   |   |   |
| Limits of the comparison: one survey in each year, so this is two snapshots and not a trend. It assumes fishing boats made up about the same share of time on the water in 2017 as in 2025. The main comparison uses the 2025 ramp interviews on both sides; the standard errors treat the two sides as … |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Exploitation**

| What share of the crappie did anglers take? |   |   |   |   |
|---|---|---|---|---|
| Crappie 8 inches and longer, December 1, 2024 to November 30, 2025, as Resolution 2024-19 defines it. |   |   |   |   |
| Step | \$100 tags | \$5 tags | Note |   |
| Tagged | 150 | 300 | Release list |   |
| Of these, 8 in. or longer | 138 | 276 | 36 shorter fish left out, and their 6 returns with them |   |
| Returned, all | 60 | 65 | Return list |   |
| Returned, 8 in. or longer, caught in the study year | 55 | 61 | 3 fish caught in December 2025 left out |   |
| of which kept | 46 | 51 | Counts as taken |   |
| of which released | 9 | 10 | Not taken |   |
| Share of tags sent in | 0.3986 | 0.221 |   |   |
| Share of \$5 tags reported |   | 0.5545 | Assumes every \$100 tag was reported. Nearly half the \$5 tags caught were never sent in, so \$5 tags alone would badly understate the take. |   |
| Corrections |   |   |   |   |
|   | Number | Out of | Share | Standard error |
| Lived through tagging (net pen, 10 days) | 60 | 63 | 0.9524 | 0.0268 |
| Kept the tag a full year (hatchery pond) | 54 | 60 | 0.9 | 0.0387 |
| Result, from the \$100 tags |   |   |   |   |
| Tagged fish 8 in. or longer | 138 |   |   |   |
| × lived through tagging | 0.9524 |   |   |   |
| × still carrying a tag | 0.9 |   |   |   |
| Tagged fish available | 118.286 |   |   |   |
| Kept | 46 |   |   |   |
| Share of crappie taken (annual exploitation) | 0.3889 |   | Kept ÷ available |   |
| Coefficient of variation | 0.1309 |   | Tag returns, pen survival and tag loss, independent |   |
| Standard error | 0.0509 |   |   |   |
| 95% low | 0.3012 |   | Log-normal interval |   |
| 95% high | 0.5021 |   |   |   |
| Chance the true share is above 35 percent | 0.7905 |   | From the same log-normal curve |   |
| Is the best estimate above 35 percent? | Yes |   |   |   |
| Is it above 35 percent with 95% confidence (one-sided)? | No |   |   |   |
| Other ways of working it |   |   |   |   |
|   | Share taken | Chance above 35% | CV | What it tells you |
| Both tag kinds, \$5 tags scaled up by their reporting rate | 0.3888 | 0.8035 | 0.1236 | Same answer, a little more precise. 46 of 55 and 51 of 61: both groups kept 84 percent. |
| Tags drop out steadily through the year instead of early | 0.3686 | 0.6543 | 0.1309 | The pond only tells us the year-end loss. If tags fell out evenly, fewer were gone by spring when most fish were caught. |
| No correction for deaths or lost tags | 0.3333 | 0.3421 | 0.1204 | Too low: some tagged fish were dead or had no tag to report. |
| Released fish had kept their tags (upper bound) | 0.4185 | 0.9148 | 0.1309 | Anglers clipped the tag before letting a fish go, so a later catch of that fish is invisible. This adds the most that could be missing. |
| If some \$100 tags also went unreported, the true share is higher than shown. Nothing in the file measures that. |   |   |   |   |

**Sheet: Limit 12**

| Would a limit of 12 bring the take to 35 percent or below? |   |   |   |   |
|---|---|---|---|---|
| Clerks wrote down each boat's fish, not each person's, so the saving is given as a range. |   |   |   |   |
| Fewest saved: the party shared its fish evenly, so only boats averaging more than the new limit lose any. Most saved: some anglers filled the old limit of 20 and the rest took little. The true saving is between the two. No bank angler had more than 4 crappie when interviewed, so no saving is … |   |   |   |   |
| Group | Boat-hours | Saved, fewest | Saved, most | Boat crappie kept |
| Spring WD | 4146.62 | 404.619 | 635.83 | 3901.69 |
| Spring WE | 4782.26 | 75.4054 | 425.819 | 3353.32 |
| Summer WD | 4095.18 | 245.885 | 307.356 | 1045.01 |
| Summer WE | 7288.02 | 114.898 | 510.656 | 2310.72 |
| Fall WD | 3628.22 | 0 | 158.15 | 1472.77 |
| Fall WE | 3335.62 | 126.595 | 209.369 | 1436.37 |
| All tournaments | 4620.83 | 0 | 0 | 458.154 |
| March to November | 31896.8 | 967.403 | 2247.18 | 13978 |
| Crappie kept, boat and bank |   |   |   | 16912.3 |
|   |   | Fewest saved | Most saved | Note |
| Cut in kept crappie |   | 0.0572 | 0.1329 | Share of all crappie kept, boat and bank |
| standard error |   | 0.0169 | 0.0146 | Day-to-day variation in the interviews |
| Cut needed to reach the threshold |   | 0.1 | 0.1 | 1 − 35% ÷ best estimate |
| Share taken afterward |   | 0.3666 | 0.3372 |   |
| log standard error |   | 0.1316 | 0.1314 |   |
| 95% low |   | 0.2833 | 0.2606 |   |
| 95% high |   | 0.4745 | 0.4363 |   |
| Chance it ends at the threshold or below |   | 0.362 | 0.6115 |   |
| What the interviews show about big catches |   |   |   |   |
| Fishing boats interviewed |   | 429 |   |   |
| with more than the proposed limit per angler on average |   | 10 |   |   |
| where someone could have been over the proposed limit |   | 26 |   |   |
| Most crappie per angler in any boat |   | 20 |   |   |
| Most crappie with any bank angler when interviewed |   | 4 |   |   |
| Assumes: winter bags look like March to November bags; nobody makes extra trips to make up for the lower limit; every fish put back lives. Extra trips or deaths after release would make the saving smaller. Bigger winter bags would make it larger. |   |   |   |   |
| Other limits (fixed values, made by changing the proposed limit on Settings) |   |   |   |   |
| Limit per person per day | Cut, fewest | Cut, most | Share afterward | Chance of 35% or below |
| 15 | 0.0222 | 0.0679 | 36% to 38% | 26% to 39% |
| 12 | 0.0572 | 0.1329 | 34% to 37% | 36% to 61% |
| 10 | 0.0921 | 0.1929 | 31% to 35% | 47% to 79% |
| 8 | 0.1445 | 0.265 | 29% to 33% | 65% to 94% |
| 6 | 0.2232 | 0.3566 | 25% to 30% | 86% to 99% |

**Sheet: Sensitivity**

| How much do my choices matter? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Fixed values. Each row was produced by changing the named cell on the Settings sheet and recalculating this workbook. You can repeat any of them. |   |   |   |   |   |   |   |
| Choice changed | Angler-hours | SE | Change | Crappie kept | SE | Change | Comment |
| As reported | 60505.3 | 4232.7 | 0 | 16912.3 | 1912.73 | 0 | Settings as delivered. |
| Interview weights: 1 to 0 | 60774.5 | 4296.65 | 0.0044 | 16716.2 | 1860.73 | -0.0116 | Every interview day counts the same whatever shift it was. |
| Rained-out days: 1 to 2 (zero fishing) | 59910 | 4311.51 | -0.0098 | 16798.2 | 1910.97 | -0.0067 | Lowest reasonable reading of the three storm days. |
| Rained-out days: 1 to 3 (dropped) | 62065.9 | 4251.74 | 0.0258 | 17235.4 | 1940.2 | 0.0191 | Treats storm days as if they were like any other weekday. Too high. |
| Tournament days mixed in with other weekend days: 1 to 0 | 63349.2 | 4920.81 | 0.047 | 16804.2 | 2196.32 | -0.0064 | 6 of 10 tournaments fell on sample days, so mixing them in overstates hours and bass. |
| Shortest bank interview: 0.5 to 0 | 60505.3 | 4232.7 | 0 | 17553.6 | 1942.01 | 0.0379 | Keeps 60 anglers met in their first half hour. Hours do not change; bank catch does. |
| Summer P(early): 0.60 to 0.40 | 62172.3 | 4429.06 | 0.0276 | 17179.9 | 2007.09 | 0.0158 | What would happen if the May 27 schedule change were missed. This is an error, not an option. |

**Sheet: Checks**

| Checks |   |   |   |   |
|---|---|---|---|---|
| Check | Found | Expected | Result |   |
| Days in the season | 275 | 275 | OK |   |
| Days open to fishing (275 less 8 closed) | 267 | 267 | OK |   |
| Days open in the sample groups, bank | 267 | 267 | OK |   |
| Days open in the sample groups, boats (267 less 12 ramp-closed) | 255 | 255 | OK |   |
| Tournaments held | 10 | 10 | OK |   |
| Scheduled days | 81 | 81 | OK |   |
| Days with two counts | 74 | 74 | OK |   |
| Ramp interviews carried to day sums | 684 | 684 | OK |   |
| Bank interviews used | 298 | 298 | OK |   |
| Boats with more anglers than people aboard | 0 | 0 | OK |   |
| Ramp trips with zero or negative hours | 0 | 0 | OK |   |
| Boats over the legal limit of 20 crappie per angler | 0 | 0 | OK |   |
| Spring + summer + fall = March to November, angler-hours | 60505 | 60505 | OK |   |
| Spring + summer + fall = March to November, crappie kept | 16912 | 16912 | OK |   |
| 2017 table adds to printed year total, hours | 88940 | 88940 | OK |   |
| 2017 monthly SEs combine to printed SE | 5293 | 5293 | OK |   |
| 2017 table adds to printed year total, crappie | 34740 | 34740 | OK |   |
| 2017 Table 1 crappie rebuilt from Table 2 rates (within 1%) | 1 | 1 | OK |   |
| Return tags not on the release list, or wrong reward | 0 | 0 | OK |   |
| Tag numbers returned twice | 0 | 0 | OK |   |
| Second calculation, made outside this workbook (fixed values) |   |   |   |   |
| The same estimates were programmed separately. Standard errors were also found by a different route: leave out one sample day at a time and see how much the answer moves. |   |   |   |   |
| March to November, combined | This workbook | Separate program | SE, this workbook | SE, leave-one-day-out |
| Angler-hours | 60505.3 | 60505.3 | 4232.7 | 4177.58 |
| Largemouth bass caught | 9387.29 | 9387.29 | 949.08 | 972.818 |
| Largemouth bass kept | 782.174 | 782.174 | 136.759 | 119.596 |
| Crappie caught | 24920.1 | 24920.1 | 2794.31 | 2598.45 |
| Crappie kept | 16912.3 | 16912.3 | 1912.73 | 1797.12 |
| Channel catfish caught | 6263.09 | 6263.09 | 1027.8 | 963.141 |
| Channel catfish kept | 3911.73 | 3911.73 | 663.162 | 623.488 |
| Chance the crappie take is above 35% (simulation, 1 million draws) | 0.7905 | 0.8165 |   |   |

**Sheet: Estimates**

| Hours × rates = catch, by group |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Boat total = boat-hours × rate per boat-hour. Bank total = bank hours × rate. Variance of a product (Goodman): B²·V(u) + u²·V(B) − V(u)·V(B). Combined adds twice the covariance, because boats and bank were counted on the same days. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quantity | Group | Boat-hours | V(boat-hours) | Rate per boat-hour | V(rate) | BOAT total | V(boat total) | Bank hours | V(bank hours) | Rate per bank hour | V(rate) | BANK total | V(bank total) | Covariance of totals | COMBINED |
| Angler-hours | Spring WD | 4146.62 | 256306 | 1.6342 | 0.0098 | 6776.41 | 849772 | 2989 | 132806 | 1 | 0 | 2989 | 132806 | 142950 | 9765.41 |
| Angler-hours | Spring WE | 4782.26 | 867359 | 1.5719 | 0.0154 | 7517.18 | 2,482,211.91 | 2306.18 | 420177 | 1 | 0 | 2306.18 | 420177 | 845504 | 9823.36 |
| Angler-hours | Spring tournaments | 2310.42 | 287945 | 1.7842 | 0.0085 | 4122.33 | 959834 | 346.875 | 1822.92 | 1 | 0 | 346.875 | 1822.92 | 1760.62 | 4469.2 |
| Angler-hours | Summer WD | 4095.18 | 707480 | 0.9531 | 0.0333 | 3903.26 | 1,177,914.08 | 2639.09 | 236926 | 1 | 0 | 2639.09 | 236926 | 255648 | 6542.35 |
| Angler-hours | Summer WE | 7288.02 | 2,230,707.81 | 0.8977 | 0.0292 | 6542.78 | 3,284,806.07 | 3409.58 | 295262 | 1 | 0 | 3409.58 | 295262 | 690469 | 9952.37 |
| Angler-hours | Summer tournaments | 462.083 | 11517.8 | 1.7842 | 0.0085 | 824.465 | 38393.4 | 69.375 | 72.9167 | 1 | 0 | 69.375 | 72.9167 | 70.4246 | 893.84 |
| Angler-hours | Fall WD | 3628.22 | 251702 | 1.7354 | 0.005 | 6296.35 | 822382 | 1784.92 | 86595.8 | 1 | 0 | 1784.92 | 86595.8 | 56563.9 | 8081.26 |
| Angler-hours | Fall WE | 3335.62 | 75000.6 | 1.4178 | 0.003 | 4729.39 | 184411 | 2672.78 | 68177 | 1 | 0 | 2672.78 | 68177 | 15653.6 | 7402.17 |
| Angler-hours | Fall tournaments | 1848.33 | 184285 | 1.7842 | 0.0085 | 3297.86 | 614294 | 277.5 | 1166.67 | 1 | 0 | 277.5 | 1166.67 | 1126.79 | 3575.36 |
| Angler-hours | All tournaments | 4620.83 | 1,151,781.25 | 1.7842 | 0.0085 | 8244.65 | 3,839,335.43 | 693.75 | 7291.67 | 1 | 0 | 693.75 | 7291.67 | 7042.46 | 8938.4 |
| Angler-hours | Spring |   |   |   |   | 18415.9 | 4,291,817.53 |   |   |   |   | 5642.06 | 554806 | 990215 | 24058 |
| Angler-hours | Summer |   |   |   |   | 11270.5 | 4,501,113.50 |   |   |   |   | 6118.05 | 532260 | 946187 | 17388.6 |
| Angler-hours | Fall |   |   |   |   | 14323.6 | 1,621,086.18 |   |   |   |   | 4735.19 | 155939 | 73344.3 | 19058.8 |
| Angler-hours | March to November |   |   |   |   | 44010 | 12,640,831.77 |   |   |   |   | 16495.3 | 1,247,234.64 | 2,013,830.71 | 60505.3 |
| Largemouth bass caught | Spring WD | 4146.62 | 256306 | 0.2091 | 0.0033 | 867.041 | 67453.9 | 2989 | 132806 | 0.1436 | 0.0031 | 429.159 | 30275.2 | 2626.13 | 1296.2 |
| Largemouth bass caught | Spring WE | 4782.26 | 867359 | 0.2059 | 0.0005 | 984.706 | 48756.3 | 2306.18 | 420177 | 0.1481 | 0.0027 | 341.54 | 22327 | 16402.7 | 1326.25 |
| Largemouth bass caught | Spring tournaments | 2310.42 | 287945 | 0.5143 | 0.0036 | 1188.34 | 94544 | 346.875 | 1822.92 | 0.0977 | 0.0071 | 33.8864 | 856.729 | 49.5809 | 1222.22 |
| Largemouth bass caught | Summer WD | 4095.18 | 707480 | 0.1526 | 0.002 | 624.958 | 49091.5 | 2639.09 | 236926 | 0.2057 | 0.0042 | 542.929 | 38229.9 | 8420.83 | 1167.89 |
| Largemouth bass caught | Summer WE | 7288.02 | 2,230,707.81 | 0.1226 | 0.0005 | 893.648 | 60474.9 | 3409.58 | 295262 | 0.1479 | 0.0043 | 504.118 | 55662.5 | 13943.7 | 1397.77 |
| Largemouth bass caught | Summer tournaments | 462.083 | 11517.8 | 0.5143 | 0.0036 | 237.667 | 3781.76 | 69.375 | 72.9167 | 0.0977 | 0.0071 | 6.7773 | 34.2692 | 1.9832 | 244.445 |
| Largemouth bass caught | Fall WD | 3628.22 | 251702 | 0.1498 | 0.0016 | 543.641 | 26354.8 | 1784.92 | 86595.8 | 0.1404 | 0.002 | 250.518 | 7862.75 | 685.463 | 794.159 |
| Largemouth bass caught | Fall WE | 3335.62 | 75000.6 | 0.1941 | 0.0018 | 647.584 | 22717.9 | 2672.78 | 68177 | 0.1171 | 0.0006 | 313.004 | 4887.08 | 251.012 | 960.588 |
| Largemouth bass caught | Fall tournaments | 1848.33 | 184285 | 0.5143 | 0.0036 | 950.67 | 60508.1 | 277.5 | 1166.67 | 0.0977 | 0.0071 | 27.1091 | 548.307 | 31.7318 | 977.779 |
| Largemouth bass caught | All tournaments | 4620.83 | 1,151,781.25 | 0.5143 | 0.0036 | 2376.67 | 378176 | 693.75 | 7291.67 | 0.0977 | 0.0071 | 67.7728 | 3426.92 | 198.324 | 2444.45 |
| Largemouth bass caught | Spring |   |   |   |   | 3040.08 | 210754 |   |   |   |   | 804.585 | 53459 | 19078.4 | 3844.67 |
| Largemouth bass caught | Summer |   |   |   |   | 1756.27 | 113348 |   |   |   |   | 1053.83 | 93926.7 | 22366.6 | 2810.1 |
| Largemouth bass caught | Fall |   |   |   |   | 2141.89 | 109581 |   |   |   |   | 590.632 | 13298.1 | 968.206 | 2732.53 |
| Largemouth bass caught | March to November |   |   |   |   | 6938.25 | 653025 |   |   |   |   | 2449.04 | 162671 | 42528.2 | 9387.29 |
| Largemouth bass kept | Spring WD | 4146.62 | 256306 | 0.0174 | 0 | 72.2534 | 524.362 | 2989 | 132806 | 0.015 | 0.0001 | 44.7186 | 812.294 | 22.8037 | 116.972 |
| Largemouth bass kept | Spring WE | 4782.26 | 867359 | 0.0083 | 0 | 39.9205 | 390.966 | 2306.18 | 420177 | 0.0031 | 0 | 7.0428 | 41.7334 | 13.7124 | 46.9634 |
| Largemouth bass kept | Spring tournaments | 2310.42 | 287945 | 0.0076 | 0 | 17.4989 | 77.0121 | 346.875 | 1822.92 | 0.0109 | 0 | 3.7932 | 5.208 | 0.0817 | 21.2921 |
| Largemouth bass kept | Summer WD | 4095.18 | 707480 | 0.005 | 0 | 20.4904 | 476.544 | 2639.09 | 236926 | 0.0151 | 0.0001 | 39.9132 | 834.199 | 20.2969 | 60.4037 |
| Largemouth bass kept | Summer WE | 7288.02 | 2,230,707.81 | 0.0166 | 0 | 121.281 | 3136.51 | 3409.58 | 295262 | 0.0255 | 0.0002 | 87.0602 | 2654.04 | 326.808 | 208.341 |
| Largemouth bass kept | Summer tournaments | 462.083 | 11517.8 | 0.0076 | 0 | 3.4998 | 3.0805 | 69.375 | 72.9167 | 0.0109 | 0 | 0.7586 | 0.2083 | 0.0033 | 4.2584 |
| Largemouth bass kept | Fall WD | 3628.22 | 251702 | 0.0163 | 0.0001 | 59.3063 | 837.199 | 1784.92 | 86595.8 | 0.0419 | 0.0004 | 74.8552 | 1288.61 | 22.3437 | 134.161 |
| Largemouth bass kept | Fall WE | 3335.62 | 75000.6 | 0.0146 | 0.0001 | 48.6905 | 813.366 | 2672.78 | 68177 | 0.0464 | 0.0008 | 124.058 | 5736.68 | 7.4802 | 172.748 |
| Largemouth bass kept | Fall tournaments | 1848.33 | 184285 | 0.0076 | 0 | 13.9992 | 49.2878 | 277.5 | 1166.67 | 0.0109 | 0 | 3.0345 | 3.3331 | 0.0523 | 17.0337 |
| Largemouth bass kept | All tournaments | 4620.83 | 1,151,781.25 | 0.0076 | 0 | 34.9979 | 308.048 | 693.75 | 7291.67 | 0.0109 | 0 | 7.5863 | 20.832 | 0.3269 | 42.5842 |
| Largemouth bass kept | Spring |   |   |   |   | 129.673 | 992.34 |   |   |   |   | 55.5546 | 859.235 | 36.5977 | 185.227 |
| Largemouth bass kept | Summer |   |   |   |   | 145.271 | 3616.13 |   |   |   |   | 127.732 | 3488.45 | 347.108 | 273.003 |
| Largemouth bass kept | Fall |   |   |   |   | 121.996 | 1699.85 |   |   |   |   | 201.947 | 7028.62 | 29.8762 | 323.943 |
| Largemouth bass kept | March to November |   |   |   |   | 396.94 | 6486.99 |   |   |   |   | 385.234 | 11388.4 | 413.771 | 782.174 |
| Crappie caught | Spring WD | 4146.62 | 256306 | 1.3643 | 0.0728 | 5657.44 | 1,710,337.77 | 2989 | 132806 | 0.2098 | 0.0029 | 626.971 | 31126.9 | 25033.8 | 6284.42 |
| Crappie caught | Spring WE | 4782.26 | 867359 | 1.0203 | 0.0424 | 4879.18 | 1,836,304.15 | 2306.18 | 420177 | 0.6718 | 0.0959 | 1549.33 | 659170 | 368687 | 6428.51 |
| Crappie caught | Spring tournaments | 2310.42 | 287945 | 0.1666 | 0.0029 | 384.977 | 22861.5 | 346.875 | 1822.92 | 0.1901 | 0.0067 | 65.9266 | 861.634 | 31.2496 | 450.903 |
| Crappie caught | Summer WD | 4095.18 | 707480 | 0.3778 | 0.0271 | 1547.03 | 536696 | 2639.09 | 236926 | 0.1602 | 0.0022 | 422.811 | 20963 | 16233.2 | 1969.84 |
| Crappie caught | Summer WE | 7288.02 | 2,230,707.81 | 0.4406 | 0.0103 | 3210.75 | 955332 | 3409.58 | 295262 | 0.2812 | 0.0091 | 958.727 | 126041 | 95275.6 | 4169.48 |
| Crappie caught | Summer tournaments | 462.083 | 11517.8 | 0.1666 | 0.0029 | 76.9953 | 914.46 | 69.375 | 72.9167 | 0.1901 | 0.0067 | 13.1853 | 34.4654 | 1.25 | 90.1807 |
| Crappie caught | Fall WD | 3628.22 | 251702 | 0.5285 | 0.031 | 1917.57 | 470443 | 1784.92 | 86595.8 | 0.1447 | 0.003 | 258.249 | 11255.5 | 2492.43 | 2175.82 |
| Crappie caught | Fall WE | 3335.62 | 75000.6 | 0.6277 | 0.0192 | 2093.69 | 241693 | 2672.78 | 68177 | 0.3354 | 0.0121 | 896.556 | 93595.5 | 2324.54 | 2990.25 |
| Crappie caught | Fall tournaments | 1848.33 | 184285 | 0.1666 | 0.0029 | 307.981 | 14631.4 | 277.5 | 1166.67 | 0.1901 | 0.0067 | 52.7413 | 551.446 | 19.9997 | 360.723 |
| Crappie caught | All tournaments | 4620.83 | 1,151,781.25 | 0.1666 | 0.0029 | 769.953 | 91446 | 693.75 | 7291.67 | 0.1901 | 0.0067 | 131.853 | 3446.54 | 124.998 | 901.807 |
| Crappie caught | Spring |   |   |   |   | 10921.6 | 3,569,503.42 |   |   |   |   | 2242.23 | 691159 | 393752 | 13163.8 |
| Crappie caught | Summer |   |   |   |   | 4834.77 | 1,492,942.44 |   |   |   |   | 1394.72 | 147038 | 111510 | 6229.5 |
| Crappie caught | Fall |   |   |   |   | 4319.24 | 726767 |   |   |   |   | 1207.55 | 105402 | 4836.97 | 5526.79 |
| Crappie caught | March to November |   |   |   |   | 20075.6 | 5,842,251.37 |   |   |   |   | 4844.5 | 945598 | 510172 | 24920.1 |
| Crappie kept | Spring WD | 4146.62 | 256306 | 0.9409 | 0.0328 | 3901.69 | 782432 | 2989 | 132806 | 0.1359 | 0.0013 | 406.139 | 14118 | 11183.7 | 4307.83 |

… (41 more rows and more columns in the original file)

**Sheet: Strata**

| From daily counts to boat-hours and bank angler-hours |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Total = days in the group × mean of the daily figures. Variance = N² s² / n, with no finite-population discount (see Read me). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | BOATS |   |   |   |   |   | BANK |   |   |   |   |   |   |
| Sample group | Season | Day type | Days N | Days sampled n | Mean boat-hours per day | Variance s² | Boat-hours | Variance of total | Days N | Days sampled n | Mean bank-hours per day | Variance s² | Bank angler-hours | Variance of total | Covariance, boat with bank |
| Mar WD | Spring | WD | 21 | 4 | 55 | 966.319 | 1155 | 106537 | 21 | 4 | 27.5 | 126.042 | 577.5 | 13896.1 | 16212.1 |
| Mar WE | Spring | WE | 8 | 3 | 110 | 4301.17 | 880 | 91758.3 | 8 | 3 | 71.0417 | 2473.57 | 568.333 | 52769.4 | 59491.7 |
| Apr WD | Spring | WD | 21 | 5 | 79.0833 | 1332.78 | 1660.75 | 117551 | 21 | 5 | 57.9583 | 952.092 | 1217.12 | 83974.5 | 50235.9 |
| Apr WE | Spring | WE | 7 | 3 | 301.528 | 36685.1 | 2110.69 | 599190 | 7 | 3 | 126.389 | 15376.8 | 884.722 | 251154 | 370760 |
| May WD | Spring | WD | 21 | 5 | 63.375 | 365.286 | 1330.88 | 32218.3 | 21 | 5 | 56.875 | 396.094 | 1194.38 | 34935.5 | 21026 |
| May WE | Spring | WE | 9 | 4 | 199.062 | 8711.62 | 1791.56 | 176410 | 9 | 4 | 94.7917 | 5740.91 | 853.125 | 116254 | 107638 |
| Jun WD | Summer | WD | 20 | 5 | 88.5274 | 5885.66 | 1770.55 | 470853 | 20 | 5 | 61.9798 | 1370.09 | 1239.6 | 109607 | 212730 |
| Jun WE | Summer | WE | 9 | 3 | 384.028 | 45276.8 | 3456.25 | 1,222,473.44 | 9 | 3 | 152.639 | 4307.35 | 1373.75 | 116298 | 365586 |
| Jul WD | Summer | WD | 19 | 5 | 67.6667 | 1541.46 | 1285.67 | 111293 | 19 | 5 | 43.1667 | 469.583 | 820.167 | 33903.9 | -16706.3 |
| Jul WE | Summer | WE | 9 | 4 | 280.729 | 34404.2 | 2526.56 | 696685 | 9 | 4 | 137.083 | 5410.42 | 1233.75 | 109561 | 266036 |
| Aug WD | Summer | WD | 17 | 3 | 61.1158 | 1301.04 | 1038.97 | 125334 | 17 | 3 | 34.078 | 969.703 | 579.327 | 93414.7 | 72194.7 |
| Aug WE | Summer | WE | 10 | 4 | 130.521 | 12462 | 1305.21 | 311549 | 10 | 4 | 80.2083 | 2776.1 | 802.083 | 69402.5 | 137493 |
| Sep WD | Fall | WD | 21 | 5 | 68.4075 | 1533.54 | 1436.56 | 135259 | 21 | 5 | 40.5218 | 439.112 | 850.957 | 38729.7 | 13554.6 |
| Sep WE | Fall | WE | 8 | 3 | 146.25 | 1085.59 | 1170 | 23159.3 | 8 | 3 | 93.8889 | 1007.35 | 751.111 | 21490.1 | -5946.3 |
| Oct WD | Fall | WD | 13 | 3 | 96.6667 | 108.333 | 1256.67 | 6102.78 | 23 | 4 | 28.75 | 322.917 | 661.25 | 42705.7 | -311.458 |
| Oct WE | Fall | WE | 5 | 3 | 146.667 | 3558.33 | 733.333 | 29652.8 | 7 | 4 | 99.375 | 3543.23 | 695.625 | 43404.6 | 25520.8 |
| Nov WD | Fall | WD | 17 | 5 | 55 | 1909.01 | 935 | 110341 | 17 | 5 | 16.0417 | 89.2795 | 272.708 | 5160.36 | 19351.3 |
| Nov WE | Fall | WE | 10 | 2 | 143.229 | 443.772 | 1432.29 | 22188.6 | 10 | 2 | 122.604 | 65.6467 | 1226.04 | 3282.34 | -8534.07 |
| Tournament | All | T | 10 | 6 | 462.083 | 69106.9 | 4620.83 | 1,151,781.25 | 10 | 6 | 69.375 | 437.5 | 693.75 | 7291.67 | 3947.05 |
| Season total |   |   | 255 | 75 |   |   | 31896.8 | 5,540,337.10 | 267 | 77 |   |   | 16495.3 | 1,247,234.64 | 1,710,279.34 |
| How empty is the lake on a rainy day? Used only for the three rained-out days |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rainy day worked | Sample group | Mean boats, rain | Mean boats, dry days in group | Boat share | Mean bank, rain | Mean bank, dry days in group | Bank share |   |   |   |   |   |   |   |   |
| 2025-05-31 | May WE | 7 | 22.1667 | 0.3158 | 1 | 11.3333 | 0.0882 |   |   |   |   |   |   |   |   |
| 2025-08-02 | Aug WE | 3.5 | 15 | 0.2333 | 4 | 7.5 | 0.5333 |   |   |   |   |   |   |   |   |
| 2025-08-31 | Aug WE | 3.5 | 15 | 0.2333 | 4 | 7.5 | 0.5333 |   |   |   |   |   |   |   |   |
| 2025-11-14 | Nov WD | 0.5 | 7 | 0.0714 | 0.5 | 1.875 | 0.2667 |   |   |   |   |   |   |   |   |
| All four days |   | 14.5 | 59.1667 | 0.2451 | 9.5 | 28.2083 | 0.3368 |   |   |   |   |   |   |   |   |
| Left out of this table: March 29 (rain, but a tournament) and October 19 and 24 (rain, ramp chained). A rained-out day is entered as this share times the dry-day mean of its own group. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group totals carried to the Estimates sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | Season | Rate group | Boat-hours | Variance | Bank angler-hours | Variance | Covariance |   |   |   |   |   |   |   |   |
| Spring WD | Spring | Spring WD | 4146.62 | 256306 | 2989 | 132806 | 87474 |   |   |   |   |   |   |   |   |
| Spring WE | Spring | Spring WE | 4782.26 | 867359 | 2306.18 | 420177 | 537890 |   |   |   |   |   |   |   |   |
| Spring tournaments | Spring | Tournament | 2310.42 | 287945 | 346.875 | 1822.92 | 986.762 |   |   |   |   |   |   |   |   |
| Summer WD | Summer | Summer WD | 4095.18 | 707480 | 2639.09 | 236926 | 268218 |   |   |   |   |   |   |   |   |
| Summer WE | Summer | Summer WE | 7288.02 | 2,230,707.81 | 3409.58 | 295262 | 769115 |   |   |   |   |   |   |   |   |
| Summer tournaments | Summer | Tournament | 462.083 | 11517.8 | 69.375 | 72.9167 | 39.4705 |   |   |   |   |   |   |   |   |
| Fall WD | Fall | Fall WD | 3628.22 | 251702 | 1784.92 | 86595.8 | 32594.5 |   |   |   |   |   |   |   |   |
| Fall WE | Fall | Fall WE | 3335.62 | 75000.6 | 2672.78 | 68177 | 11040.5 |   |   |   |   |   |   |   |   |
| Fall tournaments | Fall | Tournament | 1848.33 | 184285 | 277.5 | 1166.67 | 631.528 |   |   |   |   |   |   |   |   |
| All tournaments | All | Tournament | 4620.83 | 1,151,781.25 | 693.75 | 7291.67 | 3947.05 |   |   |   |   |   |   |   |   |
| Tournament days are few, so all six sampled ones share one mean; each season gets its own number of tournaments (5, 1, 4). Season variances for tournaments therefore do not add to the year variance, and the year uses the last row. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Rates**

| Fishing share and catch rates by season and day type |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Boats: sums over sums, per hour a boat spends on the water, all boats included. Bank: average of each angler's fish per hour (they were still fishing when met). |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Boats: rates per boat-hour (all boats, fishing or not) |   |   |   |   |   |   |   |   |   |   |   |   |
| Rate group | Days with interviews | Boats interviewed | Boat-hours (weighted) | Anglers fishing per boat on the water | Bass caught per boat-hour | Bass kept per boat-hour | Crappie caught per boat-hour | Crappie kept per boat-hour | Catfish caught per boat-hour | Catfish kept per boat-hour | Fewest saved per boat-hour | Most saved per boat-hour |
| Spring WD | 13 | 73 | 478.25 | 1.6342 | 0.2091 | 0.0174 | 1.3643 | 0.9409 | 0.068 | 0.0558 | 0.0976 | 0.1533 |
| Spring WE | 8 | 137 | 898.458 | 1.5719 | 0.2059 | 0.0083 | 1.0203 | 0.7012 | 0.0853 | 0.051 | 0.0158 | 0.089 |
| Summer WD | 9 | 54 | 333.097 | 0.9531 | 0.1526 | 0.005 | 0.3778 | 0.2552 | 0.045 | 0.005 | 0.06 | 0.0751 |
| Summer WE | 10 | 157 | 951.458 | 0.8977 | 0.1226 | 0.0166 | 0.4406 | 0.3171 | 0.0928 | 0.0561 | 0.0158 | 0.0701 |
| Fall WD | 9 | 45 | 305.889 | 1.7354 | 0.1498 | 0.0163 | 0.5285 | 0.4059 | 0.3351 | 0.1907 | 0 | 0.0436 |
| Fall WE | 7 | 95 | 570.889 | 1.4178 | 0.1941 | 0.0146 | 0.6277 | 0.4306 | 0.0598 | 0.0307 | 0.038 | 0.0628 |
| Tournament | 5 | 123 | 1210.29 | 1.7842 | 0.5143 | 0.0076 | 0.1666 | 0.0991 | 0.084 | 0.051 | 0 | 0 |
| 2. Boats: variances of table 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| Rate group |   |   |   | Anglers per boat | Bass caught | Bass kept | Crappie caught | Crappie kept | Catfish caught | Catfish kept | Fewest saved\* | Most saved\* |
| Spring WD |   |   |   | 0.0098 | 0.0033 | 0 | 0.0728 | 0.0328 | 0.0015 | 0.0013 | 0.0021 | 0.001 |
| Spring WE |   |   |   | 0.0154 | 0.0005 | 0 | 0.0424 | 0.0224 | 0.0002 | 0.0001 | 0.0001 | 0.0001 |
| Summer WD |   |   |   | 0.0333 | 0.002 | 0 | 0.0271 | 0.012 | 0.0003 | 0 | 0.0014 | 0.0007 |
| Summer WE |   |   |   | 0.0292 | 0.0005 | 0 | 0.0103 | 0.005 | 0.0026 | 0.0011 | 0.0002 | 0.0002 |
| Fall WD |   |   |   | 0.005 | 0.0016 | 0.0001 | 0.031 | 0.016 | 0.0449 | 0.0158 | 0.0001 | 0.0012 |
| Fall WE |   |   |   | 0.003 | 0.0018 | 0.0001 | 0.0192 | 0.0051 | 0.0005 | 0.0002 | 0.0008 | 0.0004 |
| Tournament |   |   |   | 0.0085 | 0.0036 | 0 | 0.0029 | 0.0011 | 0.0007 | 0.0003 | 0 | 0 |
| \* Variance of (fish saved − share saved × fish kept), used for the standard error of the share on the Limit 12 sheet. |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Bank: mean of individual rates, fish per angler-hour |   |   |   |   |   |   |   |   |   |   |   |   |
| Rate group | Days with interviews | Anglers used | Bass caught | Bass kept | Crappie caught | Crappie kept | Catfish caught | Catfish kept |   |   |   |   |
| Spring WD | 13 | 44 | 0.1436 | 0.015 | 0.2098 | 0.1359 | 0.1695 | 0.1198 |   |   |   |   |
| Spring WE | 8 | 48 | 0.1481 | 0.0031 | 0.6718 | 0.406 | 0.2383 | 0.1441 |   |   |   |   |
| Summer WD | 11 | 38 | 0.2057 | 0.0151 | 0.1602 | 0.1201 | 0.1483 | 0.0918 |   |   |   |   |
| Summer WE | 11 | 63 | 0.1479 | 0.0255 | 0.2812 | 0.1478 | 0.1149 | 0.0911 |   |   |   |   |
| Fall WD | 10 | 27 | 0.1404 | 0.0419 | 0.1447 | 0.0572 | 0.2635 | 0.1616 |   |   |   |   |
| Fall WE | 9 | 55 | 0.1171 | 0.0464 | 0.3354 | 0.2304 | 0.1988 | 0.1466 |   |   |   |   |
| Tournament | 6 | 23 | 0.0977 | 0.0109 | 0.1901 | 0.0769 | 0.0975 | 0.0789 |   |   |   |   |
| 4. Bank: variances of table 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| Rate group |   |   | Bass caught | Bass kept | Crappie caught | Crappie kept | Catfish caught | Catfish kept |   |   |   |   |
| Spring WD |   |   | 0.0031 | 0.0001 | 0.0029 | 0.0013 | 0.0023 | 0.0032 |   |   |   |   |
| Spring WE |   |   | 0.0027 | 0 | 0.0959 | 0.0548 | 0.0046 | 0.001 |   |   |   |   |
| Summer WD |   |   | 0.0042 | 0.0001 | 0.0022 | 0.0024 | 0.002 | 0.0023 |   |   |   |   |
| Summer WE |   |   | 0.0043 | 0.0002 | 0.0091 | 0.0035 | 0.0009 | 0.0012 |   |   |   |   |
| Fall WD |   |   | 0.002 | 0.0004 | 0.003 | 0.001 | 0.0125 | 0.0042 |   |   |   |   |
| Fall WE |   |   | 0.0006 | 0.0008 | 0.0121 | 0.0056 | 0.0029 | 0.0015 |   |   |   |   |
| Tournament |   |   | 0.0071 | 0 | 0.0067 | 0.001 | 0.0012 | 0.0013 |   |   |   |   |
| 5. For the reader: fish per angler-hour from boats (table 1 divided by anglers per boat) |   |   |   |   |   |   |   |   |   |   |   |   |
| Rate group | Bass caught | Bass kept | Crappie caught | Crappie kept | Catfish caught | Catfish kept |   |   |   |   |   |   |
| Spring WD | 0.1279 | 0.0107 | 0.8349 | 0.5758 | 0.0416 | 0.0341 |   |   |   |   |   |   |
| Spring WE | 0.131 | 0.0053 | 0.6491 | 0.4461 | 0.0543 | 0.0325 |   |   |   |   |   |   |
| Summer WD | 0.1601 | 0.0052 | 0.3963 | 0.2677 | 0.0472 | 0.0052 |   |   |   |   |   |   |
| Summer WE | 0.1366 | 0.0185 | 0.4907 | 0.3532 | 0.1034 | 0.0624 |   |   |   |   |   |   |
| Fall WD | 0.0863 | 0.0094 | 0.3046 | 0.2339 | 0.1931 | 0.1099 |   |   |   |   |   |   |
| Fall WE | 0.1369 | 0.0103 | 0.4427 | 0.3037 | 0.0422 | 0.0216 |   |   |   |   |   |   |
| Tournament | 0.2883 | 0.0042 | 0.0934 | 0.0556 | 0.0471 | 0.0286 |   |   |   |   |   |   |

**Sheet: Interview days**

| Interviews added up by day, then each day's distance from its group rate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Anglers on the same day have the same weather and the same bite, so the day, not the interview, is the unit for standard errors. All sums carry the day weight. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Shift | Rate group | Day weight | Boats interviewed | Has ramp | Boat-hours | Angler-hours | Bass caught | Bass kept | Crappie caught | Crappie kept | Catfish caught | Catfish kept | Fewest saved | Most saved |
| 2025-03-01 | Early | Spring WE | 2.5 | 9 | 1 | 78.4167 | 146.792 | 12.5 | 0 | 235 | 165 | 10 | 2.5 | 2.5 | 22.5 |
| 2025-03-05 | Early | Spring WD | 2.5 | 5 | 1 | 22.25 | 27.25 | 0 | 0 | 30 | 17.5 | 0 | 0 | 0 | 0 |
| 2025-03-07 | Late | Spring WD | 1.6667 | 2 | 1 | 13.1111 | 31.1944 | 3.3333 | 0 | 25 | 13.3333 | 0 | 0 | 0 | 0 |
| 2025-03-17 | Late | Spring WD | 1.6667 | 9 | 1 | 75.3056 | 152.556 | 21.6667 | 1.6667 | 176.667 | 111.667 | 20 | 18.3333 | 6.6667 | 18.3333 |
| 2025-03-20 | Late | Spring WD | 1.6667 | 7 | 1 | 43.6944 | 77.8333 | 20 | 1.6667 | 16.6667 | 13.3333 | 6.6667 | 6.6667 | 0 | 0 |
| 2025-03-23 | Early | Spring WE | 2.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025-03-29 | Late | Tournament | 1.6667 | 24 | 1 | 247.389 | 471.306 | 166.667 | 0 | 6.6667 | 3.3333 | 8.3333 | 3.3333 | 0 | 0 |
| 2025-03-30 | Early | Spring WE | 2.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025-04-03 | Late | Spring WD | 1.6667 | 3 | 1 | 24.9722 | 30.3056 | 10 | 1.6667 | 1.6667 | 1.6667 | 0 | 0 | 0 | 0 |
| 2025-04-12 | Early | Tournament | 2.5 | 25 | 1 | 291.5 | 580.5 | 172.5 | 5 | 52.5 | 32.5 | 22.5 | 10 | 0 | 0 |
| 2025-04-14 | Early | Spring WD | 2.5 | 7 | 1 | 58.7083 | 112.583 | 2.5 | 0 | 47.5 | 32.5 | 0 | 0 | 0 | 0 |
| 2025-04-16 | Early | Spring WD | 2.5 | 2 | 1 | 6.5417 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025-04-18 | Early | Spring WE | 2.5 | 16 | 1 | 123.875 | 259.583 | 32.5 | 0 | 117.5 | 77.5 | 15 | 10 | 0 | 7.5 |
| 2025-04-20 | Early | Spring WE | 2.5 | 12 | 1 | 85.8333 | 133.958 | 25 | 2.5 | 27.5 | 17.5 | 5 | 5 | 0 | 0 |
| 2025-04-22 | Late | Spring WD | 1.6667 | 5 | 1 | 50.4167 | 85.9722 | 0 | 0 | 120 | 88.3333 | 0 | 0 | 25 | 25 |
| 2025-04-27 | Late | Spring WE | 1.6667 | 16 | 1 | 89.9722 | 166.75 | 5 | 0 | 65 | 45 | 6.6667 | 3.3333 | 0 | 0 |
| 2025-04-29 | Early | Spring WD | 2.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025-05-03 | Late | Spring WE | 1.6667 | 25 | 1 | 157.722 | 254.083 | 26.6667 | 0 | 133.333 | 88.3333 | 21.6667 | 15 | 0 | 13.3333 |
| 2025-05-07 | Late | Spring WD | 1.6667 | 14 | 1 | 72.8889 | 108.5 | 30 | 1.6667 | 128.333 | 91.6667 | 0 | 0 | 15 | 16.6667 |
| 2025-05-09 | Late | Spring WD | 1.6667 | 7 | 1 | 54.6944 | 76.9167 | 3.3333 | 1.6667 | 96.6667 | 71.6667 | 0 | 0 | 0 | 13.3333 |
| 2025-05-12 | Late | Spring WD | 1.6667 | 5 | 1 | 21.5 | 22.5 | 1.6667 | 0 | 6.6667 | 5 | 3.3333 | 1.6667 | 0 | 0 |
| 2025-05-18 | Late | Spring WE | 1.6667 | 26 | 1 | 143.278 | 193 | 33.3333 | 1.6667 | 151.667 | 118.333 | 5 | 1.6667 | 6.6667 | 18.3333 |
| 2025-05-26 | Late | Spring WE | 1.6667 | 26 | 1 | 181.306 | 223.639 | 43.3333 | 3.3333 | 171.667 | 108.333 | 13.3333 | 8.3333 | 5 | 18.3333 |
| 2025-05-27 | Early | Spring WD | 2.5 | 1 | 1 | 5.1667 | 10.3333 | 2.5 | 0 | 0 | 0 | 2.5 | 0 | 0 | 0 |
| 2025-05-30 | Late | Spring WD | 1.6667 | 6 | 1 | 29 | 35.6111 | 5 | 0 | 3.3333 | 3.3333 | 0 | 0 | 0 | 0 |
| 2025-05-31 | Late | Spring WE | 1.6667 | 7 | 1 | 38.0556 | 34.4722 | 6.6667 | 0 | 15 | 10 | 0 | 0 | 0 | 0 |
| 2025-06-07 | Late | Tournament | 2.5 | 23 | 1 | 253.875 | 386.167 | 90 | 2.5 | 87.5 | 52.5 | 22.5 | 20 | 0 | 0 |
| 2025-06-10 | Late | Summer WD | 2.5 | 15 | 1 | 136.833 | 126.167 | 15 | 0 | 82.5 | 55 | 10 | 0 | 20 | 20 |
| 2025-06-11 | Early | Summer WD | 1.6667 | 5 | 1 | 18.6944 | 26.8333 | 1.6667 | 0 | 36.6667 | 25 | 1.6667 | 1.6667 | 0 | 5 |
| 2025-06-14 | Late | Summer WE | 2.5 | 23 | 1 | 180.25 | 204.083 | 7.5 | 0 | 102.5 | 65 | 52.5 | 32.5 | 0 | 15 |
| 2025-06-22 | Late | Summer WE | 2.5 | 25 | 1 | 226.917 | 228.375 | 30 | 7.5 | 92.5 | 77.5 | 7.5 | 2.5 | 15 | 20 |
| 2025-06-23 | Early | Summer WD | 1.6667 | 9 | 1 | 27.0833 | 26.3333 | 5 | 0 | 1.6667 | 0 | 0 | 0 | 0 | 0 |
| 2025-06-27 | Late | Summer WD | 2.5 | 6 | 1 | 53.2917 | 64.7917 | 17.5 | 0 | 5 | 5 | 0 | 0 | 0 | 0 |
| 2025-06-28 | Early | Summer WE | 1.6667 | 2 | 1 | 8.75 | 12.75 | 10 | 1.6667 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025-07-02 | Early | Summer WD | 1.6667 | 1 | 1 | 4.7778 | 4.7778 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025-07-04 | Late | Summer WE | 2.5 | 25 | 1 | 135.083 | 34.5 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025-07-05 | Early | Summer WE | 1.6667 | 25 | 1 | 104.028 | 196.361 | 16.6667 | 1.6667 | 103.333 | 75 | 26.6667 | 16.6667 | 0 | 11.6667 |
| 2025-07-18 | Early | Summer WD | 1.6667 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025-07-23 | Early | Summer WD | 1.6667 | 1 | 1 | 4.4167 | 4.4167 | 1.6667 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025-07-25 | Early | Summer WD | 1.6667 | 1 | 1 | 1.6944 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025-07-26 | Late | Summer WE | 2.5 | 13 | 1 | 79.0417 | 27.9583 | 2.5 | 0 | 15 | 15 | 0 | 0 | 0 | 0 |
| 2025-07-27 | Early | Summer WE | 1.6667 | 4 | 1 | 8.1389 | 14.6667 | 0 | 0 | 3.3333 | 1.6667 | 0 | 0 | 0 | 0 |
| 2025-07-31 | Early | Summer WD | 1.6667 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025-08-02 | Early | Summer WE | 1.6667 | 1 | 1 | 1.0278 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025-08-05 | Early | Summer WD | 1.6667 | 7 | 1 | 37.3889 | 64.1667 | 10 | 1.6667 | 0 | 0 | 3.3333 | 0 | 0 | 0 |
| 2025-08-08 | Late | Summer WD | 2.5 | 9 | 1 | 48.9167 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025-08-16 | Late | Summer WE | 2.5 | 18 | 1 | 140.583 | 96.5833 | 25 | 5 | 82.5 | 57.5 | 0 | 0 | 0 | 20 |
| 2025-08-24 | Early | Summer WE | 1.6667 | 21 | 1 | 67.6389 | 38.8889 | 10 | 0 | 20 | 10 | 1.6667 | 1.6667 | 0 | 0 |
| 2025-08-31 | Early | Summer WE | 1.6667 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025-09-07 | Early | Fall WE | 2.5 | 14 | 1 | 94.375 | 141.167 | 20 | 0 | 45 | 35 | 7.5 | 2.5 | 0 | 2.5 |
| 2025-09-08 | Late | Fall WD | 1.6667 | 5 | 1 | 16.9167 | 29.5556 | 0 | 0 | 1.6667 | 1.6667 | 0 | 0 | 0 | 0 |
| 2025-09-11 | Early | Fall WD | 2.5 | 7 | 1 | 38.0417 | 78.75 | 12.5 | 0 | 35 | 27.5 | 67.5 | 40 | 0 | 0 |
| 2025-09-13 | Late | Tournament | 1.6667 | 25 | 1 | 204.306 | 371.944 | 81.6667 | 0 | 20 | 10 | 6.6667 | 3.3333 | 0 | 0 |
| 2025-09-14 | Late | Fall WE | 1.6667 | 25 | 1 | 127.444 | 180.333 | 13.3333 | 0 | 65 | 50 | 5 | 1.6667 | 0 | 11.6667 |
| 2025-09-16 | Early | Fall WD | 2.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025-09-26 | Late | Fall WD | 1.6667 | 7 | 1 | 61.4167 | 106 | 13.3333 | 1.6667 | 25 | 20 | 1.6667 | 0 | 0 | 0 |
| 2025-09-28 | Late | Fall WE | 1.6667 | 20 | 1 | 100.917 | 117.083 | 6.6667 | 0 | 20 | 16.6667 | 0 | 0 | 0 | 0 |

… (17 more rows and more columns in the original file)

… (8 more sheets in the original file: Days 2017 way, Settings, Calendar, Counts, Ramp, Bank, Tags released, Tags returned)

## Harlow\_Fork\_2025\_creel\_letter.docx

[Open the file](output/Harlow_Fork_2025_creel_letter.docx) · Word document, 39 KB

**Crabtree Biometrics LLC**

Raleigh, NC

January 21, 2026

Lauren Richardson, Lake Manager  
Harlow Fork Reservoir Authority  
Chatham County, NC

**Re: 2025 creel survey and crappie tagging, for the January 27 Board meeting**

Dear Lauren,

The short answers:

- **Use and catch.** Anglers fished about 60,500 hours from March through November 2025 and kept about 16,900 crappie.

- **Since 2017.** Please do not say that fishing is down by a third. Compared fairly, we find no clear change in hours fished. Crappie kept is probably lower, but by how much is not settled.

- **Crappie.** Our best estimate is that anglers took 39 percent, and there are about 4 chances in 5 that the true figure is above 35. Going from 20 to 12 per person might bring it to 35 or below, but that is close to a coin toss.

#### 1. Hours and fish, March through November 2025

[TABLE]

Rounded to the nearest 10. “Caught” includes fish put back. SE, the standard error, is the usual size of the error that comes from surveying some days and not all. The smaller line is the 95 percent range: ranges made this way take in the true figure about 19 times in 20. Figures by spring, summer and fall are in the workbook.

#### 2. Has fishing changed since 2017?

Setting 60,500 hours beside the 88,940 in the 2017 report does look like a drop of a third. Most of that gap is in how the two numbers were made:

- About 7,600 hours are January, February and December, which we did not survey in 2025.

- About 16,700 hours are pleasure boats. The 2017 report counted every boat as a fishing boat. We did not. (We took the same share of pleasure boats out of 2017 as we found in 2025. In both years 63 percent of the boats met at the ramp had been fishing.)

- That leaves about 4,200 hours, or 6 percent. The range runs from 23 percent down to 14 percent up, so it could be nothing at all.

Crappie kept is a different story. On the same footing, 2017 comes to about 24,500 and 2025 to 16,900, down 31 percent (range 7 to 49 percent down). I worked it four reasonable ways. All four show a drop, from 18 to 38 percent, but two of them cannot rule out no change.

**You can say:** “From March through November, hours fished in 2025 were about the same as in 2017, as far as these surveys can tell. Anglers probably kept fewer crappie.”

**You cannot say:** that fishing is down by a third; that it has not changed at all; that the crappie harvest is down by any exact amount; why it is down; or anything about winter fishing in 2025. Two surveys eight years apart do not make a trend.

#### 3. Crappie and Resolution 2024-19

**Did anglers take more than 35 percent?** Probably. Of the crappie 8 inches and longer, we estimate anglers caught and kept 39 percent between December 1, 2024 and November 30, 2025 (SE 5 points, range 30 to 50 percent). This comes from the \$100 tags: 46 of 138 were on fish that were kept, and we allowed for tagged fish that died or lost their tags.

**How sure are we?** About 4 chances in 5 that the true share is above 35 percent. Other reasonable ways of allowing for lost tags and released fish put the share between 37 and 42 percent, and the chance between 65 and 91 percent. So it is likely but not proven. The resolution does not say how sure the Board must be. That is for the Board to decide. Since the best estimate is over the line, I suggest the Board take up the limit as paragraph 3 describes.

**Would 12 per person get us to 35 or below?** We cannot promise it. Reaching 35 would take a 10 percent cut in crappie kept. A limit of 12 would cut it by about 6 to 13 percent, because few anglers bring home more than 12: only 10 of the 429 fishing boats we met averaged more than that per angler. The share taken would fall to somewhere near 34 to 37 percent. The chance of ending at 35 or below is between 36 and 61 percent, and lower if people make extra trips. As a comparison, a limit of 8 would have a 65 to 94 percent chance.

#### Calls I made

I used the summer shift odds in Marvin’s May 27 email, not the ones in the protocol. I left out the eight days the gate was closed, and counted no boats while the ramp was closed October 13 to 24. Three sample days were rained out; I entered them as slow days, based on other rainy days, instead of skipping them. The ten tournament days are figured on their own, so they do not distort the ordinary weekends. I assumed every \$100 tag caught was reported. If some were not, the share taken is higher than 39 percent. None of the calls on the creel survey moves hours or crappie kept by more than about 5 percent. The workbook shows each one, so Lorraine Petrov can check or change it.

Sincerely,

Deepa Carpenter  
Crabtree Biometrics LLC

cc: Marvin Myers
