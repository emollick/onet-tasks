# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Energy\_Tracker\_2026\_Nov.xlsx

[Open the file](output/Energy_Tracker_2026_Nov.xlsx) · Excel workbook, 172 KB

**Sheet: Method**

| Energy Tracker 2026 - Fort St. plant |   |
|---|---|
| Fort Street Healthcare Linen Cooperative \| kept by Energy, Plant Engineering \| method rev 4, Jan 2026 |   |
| Meters |   |
| E-1 | Main electric service, whole plant. kWh from the 15-min interval export. |
| E-2 | Compressed air submeter (AC-1 and AC-2). Downstream of E-1, so it is already in the E-1 total. Never add the two. |
| G-1 | Gas, boiler house (Boilers 1 and 2, process steam and hot water). |
| G-2 | Gas, dryers 1-6, direct fired. Shut off on non-operating days. |
| G-3 | Gas, make-up air units MAU-1 to MAU-4 (space heat). Setback runs from end of shift to 04:30 and all day on non-operating days; fans and burners cycle off in setback. |
| Daily tab |   |
| Day | Midnight to midnight, EST. Interval stamps are interval ending, so 00:00 belongs to the day before. |
| Operating day | Any day with production. Operating = 1, non-operating = 0. Make-up Sundays count as operating. |
| klb washed | All classes plus rewash, both shifts, in thousand lb. |
| klb dried | FD + SP only. FW goes to the ironers and GT to the garment tunnel, so neither counts here. Rewash is not split by class and is left out. |
| HDD55 / CDD65 | From (Tmax + Tmin)/2 at DTW, not rounded. Base 55 for heating because process heat carries the plant to about there. This is not the HDD65 the weather service prints. |
| therms | Ccf (pressure corrected) x heat content for the month in Btu/cf / 1,000. |
| Missing intervals | Gaps under 4 h: straight line between the readings either side, and say so in Notes on the Daily tab. Longer gaps: use the register reads. |
| Expected | From the line on the Baseline tab in force on that date. |
| Variance | Actual minus expected. Positive = used more than expected. CUSUM runs from Jan 1. |
| Flag | HIGH or LOW when the variance is more than 3 x the standard error of the line. |
| Exceptions tab |   |
| What gets logged | Every flagged day belongs to a line. Flagged days running together with one cause are one line (a non-operating day in between that is not flagged does not break it). |
| Excess | Sum of variance over the flagged days only, in the meter's unit. Cost = excess x rate. |
| E-1 and E-2 | If compressed air is what moved E-1, log it on E-2 and note the E-1 flag there. Do not log the same kWh twice. |
| Cause | Check against the work orders, the intervals and the production log. If there is nothing to support a cause, write "not found". |
| Status | Open or Closed as of month end. |
| Other tabs |   |
| Base load | From the intervals. Night = average kW 00:00-04:00 on operating days. Non-operating = average kW over the whole day, non-operating days. Peak = highest single 15-min interval x 4. |
| Plant KPI | kBtu/lb uses E-1 at 3.412 kBtu/kWh and gas at 100 kBtu/therm over lb washed. Net cost is E-1 + G-1 + G-2 + G-3 variance at the rates. The comment is for Mei: two or three plain sentences. |
| Re-baselining | When equipment changes, add a new rev to the Baseline tab with its effective date. Same form of line as the old one, least squares on operating days. Keep the old rev. SE = standard error of the regression (n - 2 for one driver). CV = SE / mean use. |

**Sheet: Rates**

| Rates for costing variance |   |   |   |   |
|---|---|---|---|---|
| Energy charge only. Demand, customer charges and the gas standing charge are left out because a variance does not move them one for one. |   |   |   |   |
| Fuel | Rate | Unit | In force | Set by |
| Electric | 0.078 | \$/kWh | Jan 1 2026 - Dec 31 2026 | T. OBrien, Finance |
| Gas | 0.71 | \$/therm | Jan 1 2026 - Dec 31 2026 | T. OBrien, Finance |

**Sheet: Baseline**

| Baseline lines, daily |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Expected = intercept + slope x klb + slope x HDD55 + slope x CDD65. Operating and non-operating days have their own line. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Operating days |   |   |   |   |   |   | Non-operating days |   |   |   |   |
| Meter | Rev | In force from | klb driver | Intercept | per klb | per HDD55 | per CDD65 | Std error | R² | CV(RMSE) | Intercept | per HDD55 | per CDD65 | Std error | Unit |
| E-1 | A | 2026-01-01 | washed | 3900 | 88 | 0 | 46 | 230 | 0.981 | 0.019 | 2600 | 0 | 21 | 70 | kWh |
| E-2 | A | 2026-01-01 | washed | 700 | 14 | 0 | 0 | 50 | 0.964 | 0.026 | 190 | 0 | 0 | 12 | kWh |
| G-1 | A | 2026-01-01 | washed | 180 | 8.2 | 2.4 | 0 | 20 | 0.984 | 0.021 | 116 | 1.5 | 0 | 9 | therm |
| G-2 | A | 2026-01-01 | dried | 40 | 13 | 0 | 0 | 12 | 0.989 | 0.022 | 0 | 0 | 0 | 0 | therm |
| G-3 | A | 2026-01-01 | washed | 12 | 0 | 12.6 | 0 | 11 | 0.981 | 0.071 | 5 | 4.3 | 0 | 6 | therm |
| G-2 | B | 2026-09-01 | dried | 18.03 | 11 | 0 | 0 | 9.17 | 0.991 | 0.02 | 0 | 0 | 0 | 0 | therm |

… (more columns in the original file)

**Sheet: Daily**

| Daily use against baseline |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = entered, black = formula. kWh for E meters, therms for G meters. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | E-1 Main electric, kWh |   |   |   |   | E-2 Compressed air, kWh |   |
| Date | Day | Operating | klb washed | klb dried | Tmax °F | Tmin °F | HDD55 | CDD65 | Actual | Expected | Variance | Flag | CUSUM | Actual | Expected |
| 2026-01-01 | Thu | 0 | 0 | 0 | 33 | 11 | 33 | 0 | 2562 | 2600 | -38 |   | -38 | 172 | 190 |
| 2026-01-02 | Fri | 1 | 90 | 38.5 | 40 | 22 | 24 | 0 | 11900 | 11820 | 80 |   | 42 | 2064 | 1960 |
| 2026-01-03 | Sat | 1 | 53.9 | 26 | 45 | 24 | 20.5 | 0 | 9052 | 8643.2 | 408.8 |   | 450.8 | 1414 | 1454.6 |
| 2026-01-04 | Sun | 1 | 53.3 | 22.9 | 36 | 20 | 27 | 0 | 8962 | 8590.4 | 371.6 |   | 822.4 | 1375 | 1446.2 |
| 2026-01-05 | Mon | 1 | 97.2 | 47 | 40 | 18 | 26 | 0 | 12827 | 12453.6 | 373.4 |   | 1195.8 | 2141 | 2060.8 |
| 2026-01-06 | Tue | 1 | 95.2 | 38.7 | 36 | 18 | 28 | 0 | 12646 | 12277.6 | 368.4 |   | 1564.2 | 2097 | 2032.8 |
| 2026-01-07 | Wed | 1 | 92.4 | 42.4 | 38 | 20 | 26 | 0 | 12020 | 12031.2 | -11.2 |   | 1553 | 2097 | 1993.6 |
| 2026-01-08 | Thu | 1 | 96.2 | 45.3 | 38 | 14 | 29 | 0 | 12743 | 12365.6 | 377.4 |   | 1930.4 | 2041 | 2046.8 |
| 2026-01-09 | Fri | 1 | 102.1 | 41.3 | 28 | 12 | 35 | 0 | 13116 | 12884.8 | 231.2 |   | 2161.6 | 2057 | 2129.4 |
| 2026-01-10 | Sat | 1 | 56.8 | 23.7 | 30 | 13 | 33.5 | 0 | 9215 | 8898.4 | 316.6 |   | 2478.2 | 1457 | 1495.2 |
| 2026-01-11 | Sun | 0 | 0 | 0 | 24 | 4 | 41 | 0 | 2727 | 2600 | 127 |   | 2605.2 | 196 | 190 |
| 2026-01-12 | Mon | 1 | 93.8 | 38.3 | 27 | 10 | 36.5 | 0 | 12357 | 12154.4 | 202.6 |   | 2807.8 | 2030 | 2013.2 |
| 2026-01-13 | Tue | 1 | 101.9 | 43 | 31 | 11 | 34 | 0 | 12830 | 12867.2 | -37.2 |   | 2770.6 | 2034 | 2126.6 |
| 2026-01-14 | Wed | 1 | 103.9 | 48 | 28 | 15 | 33.5 | 0 | 12876 | 13043.2 | -167.2 |   | 2603.4 | 2231 | 2154.6 |
| 2026-01-15 | Thu | 1 | 99.2 | 48.4 | 31 | 16 | 31.5 | 0 | 12505 | 12629.6 | -124.6 |   | 2478.8 | 2051 | 2088.8 |
| 2026-01-16 | Fri | 1 | 99.1 | 42.4 | 31 | 17 | 31 | 0 | 12477 | 12620.8 | -143.8 |   | 2335 | 2148 | 2087.4 |
| 2026-01-17 | Sat | 1 | 52.6 | 21.8 | 36 | 19 | 27.5 | 0 | 8422 | 8528.8 | -106.8 |   | 2228.2 | 1445 | 1436.4 |
| 2026-01-18 | Sun | 0 | 0 | 0 | 30 | 16 | 32 | 0 | 2562 | 2600 | -38 |   | 2190.2 | 193 | 190 |
| 2026-01-19 | Mon | 1 | 100.5 | 43.5 | 39 | 17 | 27 | 0 | 12904 | 12744 | 160 |   | 2350.2 | 2045 | 2107 |
| 2026-01-20 | Tue | 1 | 102.2 | 47 | 38 | 19 | 26.5 | 0 | 12659 | 12893.6 | -234.6 |   | 2115.6 | 2172 | 2130.8 |
| 2026-01-21 | Wed | 1 | 98.3 | 44.6 | 46 | 22 | 21 | 0 | 12800 | 12550.4 | 249.6 |   | 2365.2 | 1988 | 2076.2 |
| 2026-01-22 | Thu | 1 | 92.8 | 45 | 42 | 28 | 20 | 0 | 12040 | 12066.4 | -26.4 |   | 2338.8 | 1889 | 1999.2 |
| 2026-01-23 | Fri | 1 | 99.4 | 41 | 42 | 22 | 23 | 0 | 12560 | 12647.2 | -87.2 |   | 2251.6 | 2095 | 2091.6 |
| 2026-01-24 | Sat | 1 | 56.3 | 23.9 | 44 | 30 | 18 | 0 | 8920 | 8854.4 | 65.6 |   | 2317.2 | 1551 | 1488.2 |
| 2026-01-25 | Sun | 0 | 0 | 0 | 45 | 30 | 17.5 | 0 | 2544 | 2600 | -56 |   | 2261.2 | 216 | 190 |
| 2026-01-26 | Mon | 1 | 109 | 47.1 | 49 | 31 | 15 | 0 | 13668 | 13492 | 176 |   | 2437.2 | 2201 | 2226 |
| 2026-01-27 | Tue | 1 | 100.8 | 43.7 | 39 | 24 | 23.5 | 0 | 12804 | 12770.4 | 33.6 |   | 2470.8 | 2069 | 2111.2 |
| 2026-01-28 | Wed | 1 | 100.5 | 40.4 | 40 | 16 | 27 | 0 | 12502 | 12744 | -242 |   | 2228.8 | 2026 | 2107 |
| 2026-01-29 | Thu | 1 | 101.2 | 42.9 | 28 | 11 | 35.5 | 0 | 13094 | 12805.6 | 288.4 |   | 2517.2 | 2122 | 2116.8 |
| 2026-01-30 | Fri | 1 | 90.2 | 41.9 | 36 | 18 | 28 | 0 | 11954 | 11837.6 | 116.4 |   | 2633.6 | 1944 | 1962.8 |
| 2026-01-31 | Sat | 1 | 52 | 21.2 | 35 | 20 | 27.5 | 0 | 8841 | 8476 | 365 |   | 2998.6 | 1318 | 1428 |
| 2026-02-01 | Sun | 0 | 0 | 0 | 32 | 10 | 34 | 0 | 2572 | 2600 | -28 |   | 2970.6 | 182 | 190 |
| 2026-02-02 | Mon | 1 | 99.9 | 43.7 | 23 | 8 | 39.5 | 0 | 12577 | 12691.2 | -114.2 |   | 2856.4 | 2138 | 2098.6 |
| 2026-02-03 | Tue | 1 | 98.4 | 45.2 | 36 | 19 | 27.5 | 0 | 12211 | 12559.2 | -348.2 |   | 2508.2 | 1981 | 2077.6 |
| 2026-02-04 | Wed | 1 | 94.1 | 39.5 | 42 | 19 | 24.5 | 0 | 12294 | 12180.8 | 113.2 |   | 2621.4 | 1947 | 2017.4 |
| 2026-02-05 | Thu | 1 | 92.5 | 42.9 | 40 | 18 | 26 | 0 | 11833 | 12040 | -207 |   | 2414.4 | 1982 | 1995 |
| 2026-02-06 | Fri | 1 | 94.5 | 43.6 | 34 | 12 | 32 | 0 | 12355 | 12216 | 139 |   | 2553.4 | 1991 | 2023 |
| 2026-02-07 | Sat | 1 | 56.6 | 26.3 | 39 | 15 | 28 | 0 | 8375 | 8880.8 | -505.8 |   | 2047.6 | 1520 | 1492.4 |
| 2026-02-08 | Sun | 0 | 0 | 0 | 38 | 14 | 29 | 0 | 2618 | 2600 | 18 |   | 2065.6 | 194 | 190 |
| 2026-02-09 | Mon | 1 | 102.3 | 48 | 27 | 11 | 36 | 0 | 13189 | 12902.4 | 286.6 |   | 2352.2 | 2124 | 2132.2 |
| 2026-02-10 | Tue | 1 | 98.3 | 40.7 | 33 | 11 | 33 | 0 | 12299 | 12550.4 | -251.4 |   | 2100.8 | 2026 | 2076.2 |
| 2026-02-11 | Wed | 1 | 98.1 | 42.1 | 31 | 7 | 36 | 0 | 12574 | 12532.8 | 41.2 |   | 2142 | 2102 | 2073.4 |
| 2026-02-12 | Thu | 1 | 89.9 | 41.9 | 31 | 11 | 34 | 0 | 11632 | 11811.2 | -179.2 |   | 1962.8 | 1933 | 1958.6 |
| 2026-02-13 | Fri | 1 | 98 | 47.4 | 38 | 20 | 26 | 0 | 12018 | 12524 | -506 |   | 1456.8 | 1962 | 2072 |
| 2026-02-14 | Sat | 1 | 46.3 | 21.4 | 45 | 21 | 22 | 0 | 7915 | 7974.4 | -59.4 |   | 1397.4 | 1339 | 1348.2 |
| 2026-02-15 | Sun | 0 | 0 | 0 | 35 | 21 | 27 | 0 | 2626 | 2600 | 26 |   | 1423.4 | 204 | 190 |
| 2026-02-16 | Mon | 1 | 94.4 | 41.5 | 42 | 26 | 21 | 0 | 11743 | 12207.2 | -464.2 |   | 959.2 | 2048 | 2021.6 |
| 2026-02-17 | Tue | 1 | 88.9 | 36.4 | 45 | 26 | 19.5 | 0 | 11278 | 11723.2 | -445.2 |   | 514 | 1987 | 1944.6 |
| 2026-02-18 | Wed | 1 | 92.7 | 43 | 41 | 27 | 21 | 0 | 11928 | 12057.6 | -129.6 |   | 384.4 | 2046 | 1997.8 |
| 2026-02-19 | Thu | 1 | 95.7 | 43.4 | 38 | 24 | 24 | 0 | 12150 | 12321.6 | -171.6 |   | 212.8 | 2076 | 2039.8 |
| 2026-02-20 | Fri | 1 | 94.3 | 39.8 | 44 | 24 | 21 | 0 | 12244 | 12198.4 | 45.6 |   | 258.4 | 2022 | 2020.2 |
| 2026-02-21 | Sat | 1 | 47.9 | 20.4 | 33 | 18 | 29.5 | 0 | 8354 | 8115.2 | 238.8 |   | 497.2 | 1387 | 1370.6 |
| 2026-02-22 | Sun | 0 | 0 | 0 | 34 | 14 | 31 | 0 | 3324 | 2600 | 724 | HIGH | 1221.2 | 197 | 190 |
| 2026-02-23 | Mon | 1 | 107.5 | 44.6 | 41 | 22 | 23.5 | 0 | 13023 | 13360 | -337 |   | 884.2 | 2163 | 2205 |
| 2026-02-24 | Tue | 1 | 89.1 | 40.3 | 48 | 33 | 14.5 | 0 | 11788 | 11740.8 | 47.2 |   | 931.4 | 2018 | 1947.4 |
| 2026-02-25 | Wed | 1 | 93.6 | 38.8 | 45 | 21 | 22 | 0 | 12414 | 12136.8 | 277.2 |   | 1208.6 | 1965 | 2010.4 |

… (278 more rows and more columns in the original file)

**Sheet: Monthly**

| Monthly totals by meter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sums from the Daily tab. Flagged = number of flagged days. Cost at the Rates tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | E-1 kWh |   |   |   |   |   | E-2 kWh |   |   |   |   |
| Month | Operating days | klb washed | klb dried | HDD55 | Actual | Expected | Variance | Variance % | Cost of variance | Flagged | Actual | Expected | Variance | Variance % | Cost of variance |
| 2026-01-01 | 27 | 2390.8 | 1049.9 | 858.5 | 329089 | 326090 | 2998.6 | 0.0092 | 233.891 | 0 | 52879 | 53131.2 | -252.2 | -0.0047 | -19.6716 |
| 2026-02-01 | 24 | 2124.5 | 949.4 | 705.5 | 289193 | 290956 | -1763 | -0.0061 | -137.514 | 1 | 47224 | 47303 | -79 | -0.0017 | -6.162 |
| 2026-03-01 | 26 | 2391.3 | 1048.8 | 415.5 | 325462 | 324834 | 627.6 | 0.0019 | 48.9528 | 0 | 52384 | 52628.2 | -244.2 | -0.0046 | -19.0476 |
| 2026-04-01 | 26 | 2360.8 | 1056.6 | 332.5 | 321387 | 319550 | 1836.6 | 0.0057 | 143.255 | 1 | 53118 | 52011.2 | 1106.8 | 0.0213 | 86.3304 |
| 2026-05-01 | 26 | 2226.5 | 992.5 | 36.5 | 311475 | 311480 | -5.5 | -0 | -0.429 | 0 | 51120 | 50321 | 799 | 0.0159 | 62.322 |
| 2026-06-01 | 26 | 2355.8 | 1056.3 | 0 | 332204 | 328265 | 3939.1 | 0.012 | 307.25 | 3 | 51968 | 51941.2 | 26.8 | 0.0005 | 2.0904 |
| 2026-07-01 | 27 | 2466.8 | 1088.1 | 0 | 342734 | 343874 | -1139.9 | -0.0033 | -88.9122 | 0 | 54389 | 54195.2 | 193.8 | 0.0036 | 15.1164 |
| 2026-08-01 | 26 | 2290.8 | 1011.1 | 0 | 337820 | 336210 | 1610.1 | 0.0048 | 125.588 | 0 | 51372 | 51221.2 | 150.8 | 0.0029 | 11.7624 |
| 2026-09-01 | 26 | 2291 | 1027.4 | 27.5 | 317067 | 315774 | 1293.5 | 0.0041 | 100.893 | 0 | 50954 | 51034 | -80 | -0.0016 | -6.24 |
| 2026-10-01 | 27 | 2382.1 | 1051.7 | 61.5 | 327367 | 326505 | 862.2 | 0.0026 | 67.2516 | 0 | 53516 | 53009.4 | 506.6 | 0.0096 | 39.5148 |
| 2026-11-01 | 25 | 2239.7 | 986 | 469.5 | 313331 | 307594 | 5737.4 | 0.0187 | 447.517 | 3 | 51498 | 49805.8 | 1692.2 | 0.034 | 131.992 |
| 2026-12-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| YTD | 286 | 25520.1 | 11317.8 | 2907 | 3547129 | 3,531,132.30 | 15996.7 | 0.0045 | 1247.74 | 8 | 570422 | 566601 | 3820.6 | 0.0067 | 298.007 |

… (more columns in the original file)

**Sheet: Plant KPI**

| Plant KPI |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One row a month. Comment is for the GM. |   |   |   |   |   |   |   |   |
| Month | klb washed | kWh (E-1) | therms (all gas) | kWh/klb | therms/klb | kBtu/lb | Net cost of variance | Comment |
| 2026-01-01 | 2390.8 | 329089 | 52336 | 137.648 | 21.8906 | 2.6587 | 655.233 | Gas at the boilers ran high for four days mid-month from a stuck blowdown valve. Fixed Jan 16. Everything else on the line. |
| 2026-02-01 | 2124.5 | 289193 | 45601.6 | 136.123 | 21.4646 | 2.6109 | 87.698 | On the line. One heated Sunday (Feb 22) for the floor coating in soil sort, planned. |
| 2026-03-01 | 2391.3 | 325462 | 45693.9 | 136.102 | 19.1084 | 2.3752 | 176.284 | Quiet month, nothing to report. |
| 2026-04-01 | 2360.8 | 321387 | 44510.3 | 136.135 | 18.8539 | 2.3499 | 329.303 | Compressor left running over Easter Sunday, and a bad damper on Dryer 2 cost about three days of extra gas. Both fixed. |
| 2026-05-01 | 2226.5 | 311475 | 38219 | 139.894 | 17.1655 | 2.1939 | -40.402 | On the line apart from one high day on compressed air (May 14) that we could not explain. It has not come back. |
| 2026-06-01 | 2355.8 | 332204 | 39437.3 | 141.015 | 16.7405 | 2.1552 | 216.256 | Wastewater blower ran flat out for three days in June on a failed level switch. Fixed Jun 18. |
| 2026-07-01 | 2466.8 | 342734 | 41646.2 | 138.939 | 16.8827 | 2.1623 | 283.937 | Steam trap on Ironer 3 blew through for most of the last week. Replaced Jul 30. |
| 2026-08-01 | 2290.8 | 337820 | 38600.2 | 147.468 | 16.8501 | 2.1882 | 149.969 | Quiet month. Dryers 5 and 6 swapped over the last weekend, in production from Sep 1. |
| 2026-09-01 | 2291 | 317067 | 36370.2 | 138.397 | 15.8753 | 2.0597 | 93.5942 | On the line. New dryers 5 and 6 in production from Sep 1 and the dryer line now reset for them. Dryer gas is about 18% below what the old units would have used for the same load. |
| 2026-10-01 | 2382.1 | 327367 | 38683.6 | 137.428 | 16.2393 | 2.0928 | 428.62 | Boiler gas high Oct 12-14 from a leaking steam valve on the feedwater tank, fixed. Everything else on the line, with the dryers now measured on their new line. |
| 2026-11-01 | 2239.7 | 313331 | 44466.6 | 139.899 | 19.8538 | 2.4627 | 2604.22 | Still running: the make-up air units (building heat) have run all night and on closed days since their control panel lost power Nov 17. About \$1,200 by month end, roughly \$90 a day until it is fixed. Fixed: failed condensate pump, extra boiler gas Nov 10-19 (\$844); dryers 3 and 4 over-drying Nov … |
| 2026-12-01 |   |   |   |   |   |   |   |   |
| YTD | 25520.1 | 3547129 | 465565 | 138.994 | 18.2431 | 2.2986 | 4984.71 |   |

**Sheet: Base load**

| Base load and peak, average kW from intervals |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Definitions on the Method tab. |   |   |   |   |   |   |
| Month | E-1 night | E-1 non-operating | E-2 night | E-2 non-operating | E-1 peak 15-min | Notes |
| 2026-01-01 | 107.1 | 108.3 | 7.8 | 8.1 | 845 |   |
| 2026-02-01 | 108.5 | 116 | 8.3 | 8.1 | 849 | Feb 22 in the E-1 non-operating figure (MAUs held occupied) |
| 2026-03-01 | 107.4 | 109.6 | 7.9 | 8.1 | 857 |   |
| 2026-04-01 | 109.8 | 119.2 | 8.2 | 19.8 | 833 | Apr 5 in both non-operating figures (AC-1 left running) |
| 2026-05-01 | 107.7 | 109.1 | 8.4 | 8 | 855 |   |
| 2026-06-01 | 112.2 | 114.1 | 8.1 | 8.1 | 870 |   |
| 2026-07-01 | 114.1 | 111.6 | 8 | 7.6 | 879 |   |
| 2026-08-01 | 121.8 | 122.2 | 8.1 | 7.8 | 918 |   |
| 2026-09-01 | 110 | 109.9 | 8.3 | 7.9 | 838 |   |
| 2026-10-01 | 108.5 | 112.2 | 7.9 | 8.1 | 851 |   |
| 2026-11-01 | 124.1 | 130.3 | 9.9 | 17.5 | 876 | MAUs not setting back: E-1 night 108 before Nov 17, 141 after; Nov 22 and 26 in E-1 non-operating. AC-2 in HAND: Nov 8 in both non-operating figures, Nov 9 in both night figures. |
| 2026-12-01 |   |   |   |   |   |   |

**Sheet: Exceptions**

| Exception log 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One line per event. Excess = sum of variance over flagged days. Negative = used less than expected. |   |   |   |   |   |   |   |   |   |   |
| No. | Meter | First day | Last day | Flagged days | Excess | Unit | Cost | Cause | Work order | Status |
| 26-01 | G-1 | 2026-01-13 | 2026-01-16 | 4 | 515 | therm | 365.65 | Boiler 2 surface blowdown valve stuck part open. Cleared by valve replacement on the 16th. | 26-0067 | Closed |
| 26-02 | G-3 | 2026-02-22 | 2026-02-22 | 1 | 348 | therm | 247.08 | MAUs held in occupied all Sunday for floor coating in soil sort. Planned. | 26-0288 | Closed |
| 26-03 | E-1 | 2026-02-22 | 2026-02-22 | 1 | 724 | kWh | 56.472 | Same event as 26-02: MAU fans ran all Sunday. | 26-0288 | Closed |
| 26-04 | E-2 | 2026-04-05 | 2026-04-05 | 1 | 1107 | kWh | 86.346 | AC-1 left running after Saturday shift, Easter Sunday. E-1 flagged the same day, same kWh, not logged again. | 26-0561 | Closed |
| 26-05 | G-2 | 2026-04-21 | 2026-04-23 | 3 | 244 | therm | 173.24 | Dryer 2 exhaust damper stuck open. Linkage replaced. | 26-0644 | Closed |
| 26-06 | E-2 | 2026-05-14 | 2026-05-14 | 1 | 245 | kWh | 19.11 | Not found. Nothing in the work orders, production normal. | - | Closed |
| 26-07 | E-1 | 2026-06-16 | 2026-06-18 | 3 | 3354 | kWh | 261.612 | Wastewater EQ tank blower at full speed, level switch failed. Switch replaced. | 26-0958 | Closed |
| 26-08 | G-1 | 2026-07-27 | 2026-07-30 | 4 | 409 | therm | 290.39 | Ironer 3 steam trap blowing through to return. Trap replaced. | 26-1204 | Closed |
| 26-09 | G-2 | 2026-09-01 | 2026-10-31 | 0 | 0 | therm | 0 | New dryers 5 and 6 in service Sep 1, read low against the old units' line. Rev B in force from Sep 1 and no flagged days left on it. Was 53 days, -5,322 therm on rev A. | 26-1391 | Closed |
| 26-10 | G-1 | 2026-10-12 | 2026-10-14 | 3 | 384 | therm | 272.64 | Steam heating valve on feedwater tank leaking by. Valve rebuilt. | 26-1702 | Closed |
| 26-11 | E-2 | 2026-11-07 | 2026-11-09 | 3 | 1837.8 | kWh | 143.348 | AC-2 left in HAND after 4,000 h service Sat Nov 7 (26-1847), ran until put back to AUTO 04:45 Mon. E-1 flagged Nov 8, same kWh, not logged again. | 26-1850 | Closed |
| 26-12 | G-1 | 2026-11-10 | 2026-11-19 | 9 | 1189.36 | therm | 844.446 | Condensate pump 7A motor burned up, return lost to floor drain, boilers on cold make-up water. Motor replaced Nov 19, boilers back on the line Nov 20. Pump 7B still out for rewind since Sep 14 (26-1466), so 7A has no standby. | 26-1855 | Closed |
| 26-13 | G-3 | 2026-11-18 | 2026-11-30 | 13 | 1520.95 | therm | 1079.87 | Not fixed. MAU night setback has been off since the BAS panel lost power Nov 17: fans came back on and have run every night and closed day since. After-shift plant load went from 108 to 140 kW that night and stayed there; crew reports it hot at 05:00 (26-1888, closed, no fault found). Read from the … | 26-1873 | Open |
| 26-14 | G-2 | 2026-11-20 | 2026-11-24 | 4 | 239.88 | therm | 170.315 | Dryers 3 and 4 on fixed timer and over-drying, shared moisture sensor card failed. Card replaced, auto-dry back Nov 24. | 26-1882 | Closed |
| 26-15 | E-1 | 2026-11-22 | 2026-11-22 | 1 | 776 | kWh | 60.528 | Same event as 26-13: MAU fans ran all Sunday. | 26-1873 | Open |
| 26-16 | E-1 | 2026-11-26 | 2026-11-26 | 1 | 729 | kWh | 56.862 | Same event as 26-13: MAU fans ran all Thanksgiving Day. | 26-1873 | Open |
