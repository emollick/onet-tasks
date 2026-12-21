# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PPJSA\_storm\_observations\_22-23Sep2026.xlsx

[Open the file](output/PPJSA_storm_observations_22-23Sep2026.xlsx) · Excel workbook, 206 KB

**Sheet: README**

| PPJSA storm observation file, 22-23 September 2026 |   |
|---|---|
| Falls Bridge Hydromet, Job 26-114. To be read with the memorandum of 16 October 2026. |   |
| Sheet | Contents |
| Sewersheds\_15min | MODEL IMPORT. 96 rows, 7 sewersheds, area-average rain. No blanks or text. |
| Gauges\_15min | MODEL IMPORT. 96 rows, 14 gauges, final values. No blanks or text. |
| Gauge\_Flags | Code for each gauge value, same rows and columns as Gauges\_15min. |
| Sewershed\_Flags | Code for each sewershed value, same rows and columns as Sewersheds\_15min. |
| Gauge\_List | Every gauge value on its own row: recorded, final, changed Y/N, Measured or Estimated. Filter here. |
| Storm\_Stats | Totals and largest 15-minute, 60-minute and 6-hour amounts: sewersheds, gauges final, gauges as recorded. |
| Station\_Register | 14 gauges, 3 airports, 13 volunteer observers and 1 spotter, with reliance. |
| Soundings | Precipitable water and freezing level. |
| Adjustments | What was changed or set aside, and the grounds. |
| Recorded\_15min | Gauge values as recorded, summed to 15 minutes. Nothing corrected. |
| Recorded\_5min | Gauge file as received, 21 to 23 September, unaltered. |
| Radar\_Calibration | Multipliers, left-out tests, and effect of the hail limit. |
| Checks | Comparison with stations not used in the work. |
| Radar\_Grid | Adjusted radar rain by 1 km cell: total and largest hour. |
| Final\_5min | Final gauge and sewershed values at 5 minutes, from which the running maxima are taken. |
| Gauge code | Meaning |
| M  Measured | As recorded |
| T  Measured | Depth measured; clock ran on daylight time, moved 1 hour earlier |
| C  Measured | Depth measured; multiplied by 100/84 for tip calibration |
| D  Estimated | 0.78 in measured as one lump after a communications outage; spread over 16:55-18:20 by radar shape |
| E  Estimated | Screen blocked; replaced with adjusted radar at cell R03C06 (01:05-02:05 from other gauges) |
| Sewershed code | Meaning |
| R | Adjusted radar, area average |
| H | Adjusted radar, with the 53 dBZ hail limit acting on 10 % or more of the area in the interval. Less certain |
| G | All or part of the interval falls in the radar gap (01:05 to 02:05 EST); that part is from gauges |
| Convention |   |
| Time | Eastern Standard Time, end of interval. Add 1 hour for clock (daylight) time. |
| RG-11 as recorded | In Recorded\_5min, Recorded\_15min and the recorded\_in column of Gauge\_List, RG-11 keeps its own stamps, which are 1 hour late. |
| Storm | 12:00 EST 22 September to 12:00 EST 23 September 2026. The 0.04 to 0.09 in that fell on the evening of 21 September is outside it and is kept in Recorded\_5min. |
| Units | Inches. Recorded values are to 0.01; calculated values carry more places so that sums agree, not because they are that precise. |
| Sewershed average | Adjusted radar at each 1 km cell, weighted by the cell fractions in the Grid sheet of the gauge inventory, rev. 11. |

**Sheet: Sewersheds\_15min**

| time\_EST\_end | HB | WG | AB | RK | HV | SH | SB |
|---|---|---|---|---|---|---|---|
| 2026-09-22 12:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 12:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 12:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 13:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 13:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 13:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 13:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 14:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 14:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 14:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 14:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 15:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 15:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 15:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 15:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 16:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 16:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 16:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 16:45 | 0 | 0.0005 | 0.0008 | 0 | 0 | 0 | 0 |
| 2026-09-22 17:00 | 0.0804 | 0.2848 | 0.2845 | 0.1054 | 0.0287 | 0.0018 | 0.0037 |
| 2026-09-22 17:15 | 0.439 | 0.4093 | 0.3583 | 0.4681 | 0.4999 | 0.3901 | 0.4429 |
| 2026-09-22 17:30 | 0.1053 | 0.0887 | 0.0774 | 0.1144 | 0.3007 | 0.592 | 0.3701 |
| 2026-09-22 17:45 | 0.0592 | 0.0668 | 0.0581 | 0.0682 | 0.2378 | 0.3832 | 0.1058 |
| 2026-09-22 18:00 | 0.0316 | 0.025 | 0.0195 | 0.0321 | 0.2125 | 0.0916 | 0.0781 |
| 2026-09-22 18:15 | 0.0066 | 0.0035 | 0.0026 | 0.0053 | 0.1077 | 0.0308 | 0.0229 |
| 2026-09-22 18:30 | 0.0005 | 0.0002 | 0.0001 | 0.0005 | 0.0041 | 0.0025 | 0.0025 |
| 2026-09-22 18:45 | 0 | 0 | 0 | 0 | 0 | 0.0001 | 0.0001 |
| 2026-09-22 19:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 19:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 19:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 19:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 20:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 20:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 20:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 20:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 21:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 21:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 21:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0001 |
| 2026-09-22 21:45 | 0.0002 | 0.0001 | 0.0003 | 0.0007 | 0.0005 | 0.0005 | 0.001 |
| 2026-09-22 22:00 | 0.0015 | 0.0013 | 0.0024 | 0.0036 | 0.0029 | 0.003 | 0.0063 |
| 2026-09-22 22:15 | 0.0071 | 0.0067 | 0.0098 | 0.0132 | 0.0104 | 0.0114 | 0.0216 |
| 2026-09-22 22:30 | 0.0194 | 0.0195 | 0.0232 | 0.0297 | 0.0248 | 0.0271 | 0.042 |
| 2026-09-22 22:45 | 0.0284 | 0.0298 | 0.0324 | 0.0438 | 0.038 | 0.0412 | 0.0586 |
| 2026-09-22 23:00 | 0.0388 | 0.0421 | 0.0474 | 0.0729 | 0.0618 | 0.0645 | 0.0861 |
| 2026-09-22 23:15 | 0.0569 | 0.061 | 0.0673 | 0.1113 | 0.0984 | 0.1015 | 0.1124 |
| 2026-09-22 23:30 | 0.0768 | 0.0741 | 0.0918 | 0.1303 | 0.1205 | 0.1196 | 0.1183 |
| 2026-09-22 23:45 | 0.09 | 0.0871 | 0.1089 | 0.1243 | 0.1234 | 0.1172 | 0.1088 |
| 2026-09-23 | 0.0831 | 0.0781 | 0.0973 | 0.092 | 0.096 | 0.0897 | 0.0824 |
| 2026-09-23 00:15 | 0.0641 | 0.0603 | 0.0701 | 0.0593 | 0.0614 | 0.0613 | 0.0631 |
| 2026-09-23 00:30 | 0.0502 | 0.0489 | 0.0545 | 0.0472 | 0.0481 | 0.0477 | 0.0592 |
| 2026-09-23 00:45 | 0.0422 | 0.0441 | 0.0469 | 0.0487 | 0.0446 | 0.0483 | 0.0681 |
| 2026-09-23 01:00 | 0.0496 | 0.0537 | 0.0538 | 0.0743 | 0.0627 | 0.0663 | 0.0947 |
| 2026-09-23 01:15 | 0.0704 | 0.0736 | 0.0773 | 0.1055 | 0.0971 | 0.0983 | 0.1256 |
| 2026-09-23 01:30 | 0.0973 | 0.098 | 0.1084 | 0.1545 | 0.1371 | 0.1324 | 0.163 |
| 2026-09-23 01:45 | 0.1051 | 0.1009 | 0.1181 | 0.1586 | 0.1521 | 0.1522 | 0.174 |
| 2026-09-23 02:00 | 0.1032 | 0.0998 | 0.1193 | 0.1379 | 0.138 | 0.1437 | 0.1518 |
| 2026-09-23 02:15 | 0.0917 | 0.0849 | 0.1027 | 0.1017 | 0.1065 | 0.1065 | 0.0983 |
| 2026-09-23 02:30 | 0.0663 | 0.0609 | 0.0742 | 0.0681 | 0.0662 | 0.0634 | 0.0667 |
| 2026-09-23 02:45 | 0.0504 | 0.048 | 0.0537 | 0.0483 | 0.0477 | 0.0486 | 0.0626 |

… (37 more rows in the original file)

**Sheet: Gauges\_15min**

| time\_EST\_end | RG-01 | RG-02 | RG-03 | RG-04 | RG-05 | RG-06 | RG-07 | RG-08 | RG-09 | RG-10 | RG-11 | RG-12 | RG-13 | RG-14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-22 12:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 12:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 12:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 13:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 13:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 13:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 13:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 14:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 14:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 14:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 14:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 15:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 15:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 15:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 15:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 16:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 16:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 16:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 16:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 17:00 | 0.08 | 0 | 0.28 | 0.1846 | 0.38 | 0 | 0.0862 | 0.05 | 0.12 | 0 | 0.27 | 0.03 | 0.02 | 0.0357 |
| 2026-09-22 17:15 | 0.4 | 0.6 | 0.44 | 0.4623 | 0.37 | 0.49 | 0.3861 | 0.54 | 0.37 | 0.52 | 0.35 | 0.49 | 0.37 | 0.4048 |
| 2026-09-22 17:30 | 0.07 | 0.62 | 0.09 | 0.0821 | 0.08 | 0.25 | 0.0748 | 0.1 | 0.06 | 0.24 | 0.08 | 0.11 | 0.08 | 0.0952 |
| 2026-09-22 17:45 | 0.05 | 0.58 | 0.06 | 0.0567 | 0.06 | 0.09 | 0.0494 | 0.07 | 0.05 | 0.1 | 0.06 | 0.09 | 0.04 | 0.0476 |
| 2026-09-22 18:00 | 0.02 | 0.56 | 0.03 | 0.021 | 0.02 | 0.05 | 0.026 | 0.04 | 0.01 | 0.07 | 0.02 | 0.05 | 0.02 | 0.0238 |
| 2026-09-22 18:15 | 0.01 | 0.36 | 0 | 0.0032 | 0 | 0.02 | 0.0033 | 0 | 0.01 | 0.03 | 0 | 0.02 | 0.01 | 0.0119 |
| 2026-09-22 18:30 | 0 | 0.01 | 0 | 0.0002 | 0.01 | 0 | 0.0003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 18:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 19:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 19:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 19:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 19:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 20:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 20:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 20:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 20:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 21:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 21:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 21:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 21:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0006 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 22:00 | 0 | 0.01 | 0 | 0 | 0 | 0 | 0.0035 | 0.01 | 0 | 0 | 0 | 0.01 | 0 | 0 |
| 2026-09-22 22:15 | 0 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.0106 | 0.01 | 0.01 | 0.02 | 0.02 | 0.01 | 0.01 | 0.0119 |
| 2026-09-22 22:30 | 0.02 | 0.02 | 0.01 | 0.02 | 0.02 | 0.02 | 0.0258 | 0.03 | 0.02 | 0.03 | 0.02 | 0.02 | 0.01 | 0.0238 |
| 2026-09-22 22:45 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.0392 | 0.05 | 0.03 | 0.05 | 0.03 | 0.04 | 0.03 | 0.0476 |
| 2026-09-22 23:00 | 0.04 | 0.07 | 0.05 | 0.04 | 0.04 | 0.04 | 0.0669 | 0.09 | 0.05 | 0.08 | 0.04 | 0.06 | 0.04 | 0.0714 |
| 2026-09-22 23:15 | 0.05 | 0.09 | 0.05 | 0.06 | 0.06 | 0.08 | 0.116 | 0.12 | 0.07 | 0.12 | 0.08 | 0.1 | 0.05 | 0.1071 |
| 2026-09-22 23:30 | 0.07 | 0.14 | 0.08 | 0.08 | 0.08 | 0.11 | 0.1282 | 0.14 | 0.11 | 0.13 | 0.1 | 0.12 | 0.08 | 0.1429 |
| 2026-09-22 23:45 | 0.08 | 0.12 | 0.08 | 0.1 | 0.09 | 0.13 | 0.1345 | 0.12 | 0.13 | 0.13 | 0.13 | 0.15 | 0.09 | 0.131 |
| 2026-09-23 | 0.08 | 0.1 | 0.07 | 0.09 | 0.08 | 0.11 | 0.1049 | 0.09 | 0.11 | 0.09 | 0.1 | 0.12 | 0.09 | 0.0952 |
| 2026-09-23 00:15 | 0.06 | 0.06 | 0.07 | 0.08 | 0.07 | 0.07 | 0.0552 | 0.05 | 0.07 | 0.05 | 0.07 | 0.06 | 0.07 | 0.0595 |
| 2026-09-23 00:30 | 0.05 | 0.04 | 0.05 | 0.05 | 0.05 | 0.05 | 0.034 | 0.05 | 0.05 | 0.05 | 0.06 | 0.04 | 0.05 | 0.0476 |
| 2026-09-23 00:45 | 0.04 | 0.05 | 0.05 | 0.04 | 0.05 | 0.03 | 0.0463 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.0476 |
| 2026-09-23 01:00 | 0.06 | 0.06 | 0.05 | 0.06 | 0.05 | 0.05 | 0.065 | 0.09 | 0.05 | 0.08 | 0.05 | 0.06 | 0.05 | 0.0714 |
| 2026-09-23 01:15 | 0.07 | 0.1 | 0.08 | 0.07 | 0.08 | 0.08 | 0.0891 | 0.12 | 0.08 | 0.14 | 0.08 | 0.09 | 0.06 | 0.1071 |
| 2026-09-23 01:30 | 0.09 | 0.15 | 0.1 | 0.1 | 0.09 | 0.11 | 0.1422 | 0.18 | 0.11 | 0.15 | 0.11 | 0.14 | 0.09 | 0.1667 |
| 2026-09-23 01:45 | 0.09 | 0.17 | 0.1 | 0.1 | 0.09 | 0.14 | 0.1495 | 0.17 | 0.14 | 0.16 | 0.12 | 0.16 | 0.1 | 0.1667 |
| 2026-09-23 02:00 | 0.09 | 0.15 | 0.09 | 0.11 | 0.1 | 0.14 | 0.1336 | 0.13 | 0.13 | 0.13 | 0.13 | 0.15 | 0.1 | 0.1429 |
| 2026-09-23 02:15 | 0.08 | 0.11 | 0.08 | 0.09 | 0.09 | 0.11 | 0.1248 | 0.09 | 0.11 | 0.08 | 0.11 | 0.11 | 0.08 | 0.1071 |
| 2026-09-23 02:30 | 0.07 | 0.07 | 0.06 | 0.07 | 0.06 | 0.08 | 0.0702 | 0.06 | 0.07 | 0.06 | 0.08 | 0.07 | 0.07 | 0.0714 |
| 2026-09-23 02:45 | 0.05 | 0.05 | 0.06 | 0.05 | 0.06 | 0.05 | 0.0412 | 0.05 | 0.06 | 0.06 | 0.06 | 0.06 | 0.05 | 0.0476 |

… (37 more rows in the original file)

**Sheet: Gauge\_Flags**

| time\_EST\_end | RG-01 | RG-02 | RG-03 | RG-04 | RG-05 | RG-06 | RG-07 | RG-08 | RG-09 | RG-10 | RG-11 | RG-12 | RG-13 | RG-14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-22 12:15 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 12:30 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 12:45 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 13:00 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 13:15 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 13:30 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 13:45 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 14:00 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 14:15 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 14:30 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 14:45 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 15:00 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 15:15 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 15:30 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 15:45 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 16:00 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 16:15 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 16:30 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 16:45 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 17:00 | M | M | M | D | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 17:15 | M | M | M | D | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 17:30 | M | M | M | D | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 17:45 | M | M | M | D | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 18:00 | M | M | M | D | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 18:15 | M | M | M | D | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 18:30 | M | M | M | D | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 18:45 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 19:00 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 19:15 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 19:30 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 19:45 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 20:00 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 20:15 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 20:30 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 20:45 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 21:00 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 21:15 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 21:30 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 21:45 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 22:00 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 22:15 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 22:30 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 22:45 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 23:00 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 23:15 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 23:30 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-22 23:45 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-23 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-23 00:15 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-23 00:30 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-23 00:45 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-23 01:00 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-23 01:15 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-23 01:30 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-23 01:45 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-23 02:00 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-23 02:15 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-23 02:30 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |
| 2026-09-23 02:45 | M | M | M | M | M | M | E | M | M | M | T | M | M | C |

… (37 more rows in the original file)

**Sheet: Sewershed\_Flags**

| time\_EST\_end | HB | WG | AB | RK | HV | SH | SB |
|---|---|---|---|---|---|---|---|
| 2026-09-22 12:15 | R | R | R | R | R | R | R |
| 2026-09-22 12:30 | R | R | R | R | R | R | R |
| 2026-09-22 12:45 | R | R | R | R | R | R | R |
| 2026-09-22 13:00 | R | R | R | R | R | R | R |
| 2026-09-22 13:15 | R | R | R | R | R | R | R |
| 2026-09-22 13:30 | R | R | R | R | R | R | R |
| 2026-09-22 13:45 | R | R | R | R | R | R | R |
| 2026-09-22 14:00 | R | R | R | R | R | R | R |
| 2026-09-22 14:15 | R | R | R | R | R | R | R |
| 2026-09-22 14:30 | R | R | R | R | R | R | R |
| 2026-09-22 14:45 | R | R | R | R | R | R | R |
| 2026-09-22 15:00 | R | R | R | R | R | R | R |
| 2026-09-22 15:15 | R | R | R | R | R | R | R |
| 2026-09-22 15:30 | R | R | R | R | R | R | R |
| 2026-09-22 15:45 | R | R | R | R | R | R | R |
| 2026-09-22 16:00 | R | R | R | R | R | R | R |
| 2026-09-22 16:15 | R | R | R | R | R | R | R |
| 2026-09-22 16:30 | R | R | R | R | R | R | R |
| 2026-09-22 16:45 | R | R | R | R | R | R | R |
| 2026-09-22 17:00 | R | H | H | R | R | R | R |
| 2026-09-22 17:15 | H | H | H | H | H | H | H |
| 2026-09-22 17:30 | R | R | R | R | R | H | H |
| 2026-09-22 17:45 | R | R | R | R | R | H | R |
| 2026-09-22 18:00 | R | R | R | R | R | R | R |
| 2026-09-22 18:15 | R | R | R | R | R | R | R |
| 2026-09-22 18:30 | R | R | R | R | R | R | R |
| 2026-09-22 18:45 | R | R | R | R | R | R | R |
| 2026-09-22 19:00 | R | R | R | R | R | R | R |
| 2026-09-22 19:15 | R | R | R | R | R | R | R |
| 2026-09-22 19:30 | R | R | R | R | R | R | R |
| 2026-09-22 19:45 | R | R | R | R | R | R | R |
| 2026-09-22 20:00 | R | R | R | R | R | R | R |
| 2026-09-22 20:15 | R | R | R | R | R | R | R |
| 2026-09-22 20:30 | R | R | R | R | R | R | R |
| 2026-09-22 20:45 | R | R | R | R | R | R | R |
| 2026-09-22 21:00 | R | R | R | R | R | R | R |
| 2026-09-22 21:15 | R | R | R | R | R | R | R |
| 2026-09-22 21:30 | R | R | R | R | R | R | R |
| 2026-09-22 21:45 | R | R | R | R | R | R | R |
| 2026-09-22 22:00 | R | R | R | R | R | R | R |
| 2026-09-22 22:15 | R | R | R | R | R | R | R |
| 2026-09-22 22:30 | R | R | R | R | R | R | R |
| 2026-09-22 22:45 | R | R | R | R | R | R | R |
| 2026-09-22 23:00 | R | R | R | R | R | R | R |
| 2026-09-22 23:15 | R | R | R | R | R | R | R |
| 2026-09-22 23:30 | R | R | R | R | R | R | R |
| 2026-09-22 23:45 | R | R | R | R | R | R | R |
| 2026-09-23 | R | R | R | R | R | R | R |
| 2026-09-23 00:15 | R | R | R | R | R | R | R |
| 2026-09-23 00:30 | R | R | R | R | R | R | R |
| 2026-09-23 00:45 | R | R | R | R | R | R | R |
| 2026-09-23 01:00 | R | R | R | R | R | R | R |
| 2026-09-23 01:15 | G | G | G | G | G | G | G |
| 2026-09-23 01:30 | G | G | G | G | G | G | G |
| 2026-09-23 01:45 | G | G | G | G | G | G | G |
| 2026-09-23 02:00 | G | G | G | G | G | G | G |
| 2026-09-23 02:15 | G | G | G | G | G | G | G |
| 2026-09-23 02:30 | R | R | R | R | R | R | R |
| 2026-09-23 02:45 | R | R | R | R | R | R | R |

… (37 more rows in the original file)

**Sheet: Gauge\_List**

| time\_EST\_end | gauge | sewershed | recorded\_in | final\_in | changed | basis | code | reason |
|---|---|---|---|---|---|---|---|---|
| 2026-09-22 12:15 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 12:30 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 12:45 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 13:00 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 13:15 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 13:30 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 13:45 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 14:00 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 14:15 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 14:30 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 14:45 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 15:00 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 15:15 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 15:30 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 15:45 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 16:00 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 16:15 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 16:30 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 16:45 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 17:00 | RG-01 | HB | 0.08 | 0.08 | N | Measured | M | As recorded |
| 2026-09-22 17:15 | RG-01 | HB | 0.4 | 0.4 | N | Measured | M | As recorded |
| 2026-09-22 17:30 | RG-01 | HB | 0.07 | 0.07 | N | Measured | M | As recorded |
| 2026-09-22 17:45 | RG-01 | HB | 0.05 | 0.05 | N | Measured | M | As recorded |
| 2026-09-22 18:00 | RG-01 | HB | 0.02 | 0.02 | N | Measured | M | As recorded |
| 2026-09-22 18:15 | RG-01 | HB | 0.01 | 0.01 | N | Measured | M | As recorded |
| 2026-09-22 18:30 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 18:45 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 19:00 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 19:15 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 19:30 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 19:45 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 20:00 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 20:15 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 20:30 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 20:45 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 21:00 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 21:15 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 21:30 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 21:45 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 22:00 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 22:15 | RG-01 | HB | 0 | 0 | N | Measured | M | As recorded |
| 2026-09-22 22:30 | RG-01 | HB | 0.02 | 0.02 | N | Measured | M | As recorded |
| 2026-09-22 22:45 | RG-01 | HB | 0.03 | 0.03 | N | Measured | M | As recorded |
| 2026-09-22 23:00 | RG-01 | HB | 0.04 | 0.04 | N | Measured | M | As recorded |
| 2026-09-22 23:15 | RG-01 | HB | 0.05 | 0.05 | N | Measured | M | As recorded |
| 2026-09-22 23:30 | RG-01 | HB | 0.07 | 0.07 | N | Measured | M | As recorded |
| 2026-09-22 23:45 | RG-01 | HB | 0.08 | 0.08 | N | Measured | M | As recorded |
| 2026-09-23 | RG-01 | HB | 0.08 | 0.08 | N | Measured | M | As recorded |
| 2026-09-23 00:15 | RG-01 | HB | 0.06 | 0.06 | N | Measured | M | As recorded |
| 2026-09-23 00:30 | RG-01 | HB | 0.05 | 0.05 | N | Measured | M | As recorded |
| 2026-09-23 00:45 | RG-01 | HB | 0.04 | 0.04 | N | Measured | M | As recorded |
| 2026-09-23 01:00 | RG-01 | HB | 0.06 | 0.06 | N | Measured | M | As recorded |
| 2026-09-23 01:15 | RG-01 | HB | 0.07 | 0.07 | N | Measured | M | As recorded |
| 2026-09-23 01:30 | RG-01 | HB | 0.09 | 0.09 | N | Measured | M | As recorded |
| 2026-09-23 01:45 | RG-01 | HB | 0.09 | 0.09 | N | Measured | M | As recorded |
| 2026-09-23 02:00 | RG-01 | HB | 0.09 | 0.09 | N | Measured | M | As recorded |
| 2026-09-23 02:15 | RG-01 | HB | 0.08 | 0.08 | N | Measured | M | As recorded |
| 2026-09-23 02:30 | RG-01 | HB | 0.07 | 0.07 | N | Measured | M | As recorded |
| 2026-09-23 02:45 | RG-01 | HB | 0.05 | 0.05 | N | Measured | M | As recorded |

… (1,285 more rows in the original file)

**Sheet: Storm\_Stats**

| Storm totals and largest amounts, inches. 12:00 EST 22 Sep to 12:00 EST 23 Sep 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Quote columns C to K. Running maxima slide in 5-minute steps through Final\_5min (or Recorded\_5min). Columns L to N are the largest values obtainable from the 15-minute model rows; they are equal or slightly lower because the rows start on fixed quarter hours. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Sewersheds (area averages) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Name | Storm total | Largest 15 min | ends (EST) | Largest 60 min | ends (EST) | Largest 6 h | ends (EST) | Thunderstorm, to 20:00 22 Sep | Overnight, after 20:00 22 Sep | From 15-min rows: 15 min | 60 min | 6 h | Basis |
| HB | Hatboro | 3.1765 | 0.439 | 2026-09-22 17:15 | 0.6981 | 2026-09-22 17:50 | 1.6393 | 2026-09-23 05:40 | 0.7226 | 2.4539 | 0.439 | 0.684 | 1.6375 | Area average of adjusted radar |
| WG | Willow Grove | 3.319 | 0.5257 | 2026-09-22 17:10 | 0.8504 | 2026-09-22 17:50 | 1.6236 | 2026-09-23 06:05 | 0.8788 | 2.4402 | 0.4093 | 0.8496 | 1.6224 | Area average of adjusted radar |
| AB | Abington | 3.5388 | 0.4827 | 2026-09-22 17:10 | 0.7782 | 2026-09-22 17:45 | 1.8273 | 2026-09-23 05:35 | 0.8013 | 2.7376 | 0.3583 | 0.7782 | 1.8273 | Area average of adjusted radar |
| RK | Rockledge-Fox Chase | 4.0078 | 0.4681 | 2026-09-22 17:15 | 0.7703 | 2026-09-22 17:50 | 2.1782 | 2026-09-23 04:40 | 0.794 | 3.2138 | 0.4681 | 0.7561 | 2.1768 | Area average of adjusted radar |
| HV | Huntingdon Valley | 4.4191 | 0.506 | 2026-09-22 17:20 | 1.2509 | 2026-09-22 18:00 | 2.0497 | 2026-09-23 04:40 | 1.3914 | 3.0277 | 0.4999 | 1.2509 | 2.0497 | Area average of adjusted radar |
| SH | Southampton | 4.5664 | 0.6418 | 2026-09-22 17:25 | 1.4569 | 2026-09-22 18:00 | 2.0653 | 2026-09-23 04:40 | 1.4921 | 3.0743 | 0.592 | 1.4569 | 2.0633 | Area average of adjusted radar; hail limit applies. Range 4.4 to 4.8 total, 1.3 to 1.7 peak hour |
| SB | Somerton-Bustleton | 4.5466 | 0.5904 | 2026-09-22 17:20 | 0.9969 | 2026-09-22 18:00 | 2.3644 | 2026-09-23 06:05 | 1.0262 | 3.5204 | 0.4429 | 0.9969 | 2.3615 | Area average of adjusted radar; no Authority gauge in this sewershed |
| B. Gauges, final values |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Name | Storm total | Largest 15 min | ends (EST) | Largest 60 min | ends (EST) | Largest 6 h | ends (EST) | Thunderstorm, to 20:00 22 Sep | Overnight, after 20:00 22 Sep | From 15-min rows: 15 min | 60 min | 6 h | Basis |
| RG-01 | Hatboro Pump Station roof | 2.99 | 0.4 | 2026-09-22 17:10 | 0.61 | 2026-09-22 17:50 | 1.59 | 2026-09-23 05:50 | 0.63 | 2.36 | 0.4 | 0.6 | 1.59 | As recorded |
| RG-02 | Bryn Athyn treatment plant yard | 5.82 | 0.66 | 2026-09-22 17:20 | 2.45 | 2026-09-22 18:05 | 2.87 | 2026-09-22 23:00 | 2.73 | 3.09 | 0.62 | 2.36 | 2.87 | As recorded |
| RG-03 | Willow Grove Park &amp; Ride verge | 3.34 | 0.61 | 2026-09-22 17:10 | 0.88 | 2026-09-22 17:50 | 1.65 | 2026-09-23 06:00 | 0.9 | 2.44 | 0.44 | 0.87 | 1.65 | As recorded |
| RG-04 | Upper Moreland salt shed | 3.37 | 0.5334 | 2026-09-22 17:10 | 0.7954 | 2026-09-22 17:50 | 1.72 | 2026-09-23 05:30 | 0.81 | 2.56 | 0.4623 | 0.7857 | 1.72 | Total measured; evening timing and peaks estimated |
| RG-05 | Roslyn firehouse | 3.39 | 0.6 | 2026-09-22 17:05 | 0.89 | 2026-09-22 17:45 | 1.65 | 2026-09-23 05:35 | 0.92 | 2.47 | 0.38 | 0.89 | 1.65 | As recorded |
| RG-06 | County Line Road metering chamber | 3.67 | 0.58 | 2026-09-22 17:20 | 0.88 | 2026-09-22 18:00 | 1.91 | 2026-09-23 05:00 | 0.9 | 2.77 | 0.49 | 0.88 | 1.91 | As recorded |
| RG-07 | Rockledge Borough garage | 3.6648 | 0.3861 | 2026-09-22 17:15 | 0.6093 | 2026-09-22 17:50 | 2.1029 | 2026-09-23 04:45 | 0.6261 | 3.0387 | 0.3861 | 0.5965 | 2.1029 | Estimated from adjusted radar |
| RG-08 | Fox Chase rail lot | 4.13 | 0.54 | 2026-09-22 17:15 | 0.79 | 2026-09-22 17:55 | 2.26 | 2026-09-23 04:25 | 0.8 | 3.33 | 0.54 | 0.76 | 2.26 | As recorded |
| RG-09 | Abington Yard 2 | 3.42 | 0.41 | 2026-09-22 17:10 | 0.6 | 2026-09-22 17:45 | 1.92 | 2026-09-23 05:05 | 0.62 | 2.8 | 0.37 | 0.6 | 1.92 | As recorded |
| RG-10 | Pine Road metering vault | 4.25 | 0.6 | 2026-09-22 17:20 | 0.93 | 2026-09-22 18:00 | 2.23 | 2026-09-23 04:30 | 0.96 | 3.29 | 0.52 | 0.93 | 2.23 | As recorded |
| RG-11 | Jenkintown Creek diversion | 3.61 | 0.5 | 2026-09-22 17:10 | 0.76 | 2026-09-22 17:45 | 1.92 | 2026-09-23 05:05 | 0.78 | 2.83 | 0.35 | 0.76 | 1.91 | Measured; clock moved 1 hour earlier |
| RG-12 | Huntingdon Pike tank farm | 3.86 | 0.49 | 2026-09-22 17:15 | 0.76 | 2026-09-22 17:55 | 2.12 | 2026-09-23 04:40 | 0.79 | 3.07 | 0.49 | 0.74 | 2.11 | As recorded |
| RG-13 | Horsham Road lift station | 2.93 | 0.37 | 2026-09-22 17:15 | 0.53 | 2026-09-22 17:55 | 1.59 | 2026-09-23 05:25 | 0.54 | 2.39 | 0.37 | 0.51 | 1.59 | As recorded |
| RG-14 | Burholme comfort station roof | 3.8453 | 0.4048 | 2026-09-22 17:15 | 0.6071 | 2026-09-22 17:55 | 2.2143 | 2026-09-23 04:30 | 0.619 | 3.2262 | 0.4048 | 0.5833 | 2.2143 | Measured x 100/84 |
| C. Gauges, as recorded (for comparison only) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Name | Storm total | Largest 15 min | ends (EST) | Largest 60 min | ends (EST) | Largest 6 h | ends (EST) | Thunderstorm, to 20:00 22 Sep | Overnight, after 20:00 22 Sep | From 15-min rows: 15 min | 60 min | 6 h | Basis |
| RG-01 | Hatboro Pump Station roof | 2.99 | 0.4 | 2026-09-22 17:10 | 0.61 | 2026-09-22 17:50 | 1.59 | 2026-09-23 05:50 | 0.63 | 2.36 | 0.4 | 0.6 | 1.59 |   |
| RG-02 | Bryn Athyn treatment plant yard | 5.82 | 0.66 | 2026-09-22 17:20 | 2.45 | 2026-09-22 18:05 | 2.87 | 2026-09-22 23:00 | 2.73 | 3.09 | 0.62 | 2.36 | 2.87 |   |
| RG-03 | Willow Grove Park &amp; Ride verge | 3.34 | 0.61 | 2026-09-22 17:10 | 0.88 | 2026-09-22 17:50 | 1.65 | 2026-09-23 06:00 | 0.9 | 2.44 | 0.44 | 0.87 | 1.65 |   |
| RG-04 | Upper Moreland salt shed | 3.37 | 0.78 | 2026-09-22 18:20 | 0.78 | 2026-09-22 18:20 | 1.72 | 2026-09-23 05:30 | 0.81 | 2.56 | 0.78 | 0.78 | 1.72 | 0.78 is an outage lump, not a 5-minute fall |
| RG-05 | Roslyn firehouse | 3.39 | 0.6 | 2026-09-22 17:05 | 0.89 | 2026-09-22 17:45 | 1.65 | 2026-09-23 05:35 | 0.92 | 2.47 | 0.38 | 0.89 | 1.65 |   |
| RG-06 | County Line Road metering chamber | 3.67 | 0.58 | 2026-09-22 17:20 | 0.88 | 2026-09-22 18:00 | 1.91 | 2026-09-23 05:00 | 0.9 | 2.77 | 0.49 | 0.88 | 1.91 |   |
| RG-07 | Rockledge Borough garage | 3.55 | 0.08 | 2026-09-23 02:05 | 0.32 | 2026-09-23 02:55 | 1.81 | 2026-09-23 07:30 | 0.41 | 3.14 | 0.08 | 0.32 | 1.81 | Screen blocked; timing not valid. A further 0.17 in drained after noon |
| RG-08 | Fox Chase rail lot | 4.13 | 0.54 | 2026-09-22 17:15 | 0.79 | 2026-09-22 17:55 | 2.26 | 2026-09-23 04:25 | 0.8 | 3.33 | 0.54 | 0.76 | 2.26 |   |
| RG-09 | Abington Yard 2 | 3.42 | 0.41 | 2026-09-22 17:10 | 0.6 | 2026-09-22 17:45 | 1.92 | 2026-09-23 05:05 | 0.62 | 2.8 | 0.37 | 0.6 | 1.92 |   |
| RG-10 | Pine Road metering vault | 4.25 | 0.6 | 2026-09-22 17:20 | 0.93 | 2026-09-22 18:00 | 2.23 | 2026-09-23 04:30 | 0.96 | 3.29 | 0.52 | 0.93 | 2.23 |   |
| RG-11 | Jenkintown Creek diversion | 3.61 | 0.5 | 2026-09-22 18:10 | 0.76 | 2026-09-22 18:45 | 1.92 | 2026-09-23 06:05 | 0.78 | 2.83 | 0.35 | 0.76 | 1.91 | End times are 1 hour late |
| RG-12 | Huntingdon Pike tank farm | 3.86 | 0.49 | 2026-09-22 17:15 | 0.76 | 2026-09-22 17:55 | 2.12 | 2026-09-23 04:40 | 0.79 | 3.07 | 0.49 | 0.74 | 2.11 |   |
| RG-13 | Horsham Road lift station | 2.93 | 0.37 | 2026-09-22 17:15 | 0.53 | 2026-09-22 17:55 | 1.59 | 2026-09-23 05:25 | 0.54 | 2.39 | 0.37 | 0.51 | 1.59 |   |
| RG-14 | Burholme comfort station roof | 3.23 | 0.34 | 2026-09-22 17:15 | 0.51 | 2026-09-22 17:55 | 1.86 | 2026-09-23 04:30 | 0.52 | 2.71 | 0.34 | 0.49 | 1.86 | Reads about 16 % low |

**Sheet: Station\_Register**

| Register of gauges, airport stations and volunteer observers |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Storm total: 12:00 EST 22 Sep to 12:00 EST 23 Sep 2026, inches. Reliance: A = use as recorded; B = use with the stated correction; C = limited use as stated; D = not used as reported. "Our value at the cell" is the adjusted radar total at the 1 km cell holding the station. |   |   |   |   |   |   |   |   |   |   |   |
| Station | Name | Type | Sewershed | Cell | Latitude | Longitude | Total as reported | Storm total to use | Reliance | How far it may be relied on | Our value at the cell |
| RG-01 | Hatboro Pump Station roof | Authority gauge | HB | R11C05 | 40.168 | -75.1107 | 2.99 | 2.99 | A | Full record. Calibration 101 and 100 tips (100 expected). Agrees with radar in both parts of the storm. | 3.0933 |
| RG-02 | Bryn Athyn treatment plant yard | Authority gauge | HV | R07C09 | 40.1321 | -75.0591 | 5.82 | 5.82 | A | Full record, including the 2.45 in hour. The rain that held on here after it eased elsewhere is real: the radar stayed near 50 to 54 dBZ over this cell until about 18:08 EST, the Bryn Athyn observer 0.4 km away totals 5.71 in, and flash flooding was reported at Bryn Athyn at 6:55 pm EDT. | 5.7522 |
| RG-03 | Willow Grove Park &amp; Ride verge | Authority gauge | WG | R09C03 | 40.15 | -75.1318 | 3.34 | 3.34 | A | Full record. The 87-tip check on 6 October is not applied: a contractor hit the post on 1 October, after the storm. April check 100; second pour after re-levelling 100; storm ratio to radar is normal. | 3.2326 |
| RG-04 | Upper Moreland salt shed | Authority gauge | WG | R08C04 | 40.1347 | -75.1177 | 3.37 | 3.37 | C | Total is good (running counter, nothing lost). Times between 16:55 and 18:20 EST on 22 September are estimated, so the 15- and 60-minute peaks are estimates. Good as recorded at all other times. | 3.4166 |
| RG-05 | Roslyn firehouse | Authority gauge | AB | R06C02 | 40.1168 | -75.1377 | 3.39 | 3.39 | A | Full record. 102 to 103 tips for 824 mL is correct for its 200 mm funnel (103.3 expected), so no correction. | 3.4598 |
| RG-06 | County Line Road metering chamber | Authority gauge | SH | R11C09 | 40.1617 | -75.0579 | 3.67 | 3.67 | A | Full record, but it sits in the north-west corner of Southampton, outside the hail area. It does not represent the sewershed (3.67 in against a 4.57 in average). | 3.6067 |
| RG-07 | Rockledge Borough garage | Authority gauge | RK | R03C06 | 40.0934 | -75.0966 | 3.55 | 3.66 | D | Screen matted with leaves; the gauge let water through slowly and was still dripping at 20:10 EST on the 23rd. Timing not valid; series replaced by adjusted radar (3.66 in). The water it did pass, 3.55 in by noon and 0.17 in later (3.72 in), supports that total. | 3.6648 |
| RG-08 | Fox Chase rail lot | Authority gauge | RK | R02C08 | 40.0808 | -75.0767 | 4.13 | 4.13 | A | Full record. The lot flooded on the 23rd but Authority operations report the water did not reach the gauge. | 4.2017 |
| RG-09 | Abington Yard 2 | Authority gauge | AB | R05C05 | 40.1087 | -75.1084 | 3.42 | 3.42 | A | Full record. Leaves found on the screen on 29 September, but the record shows no delay or loss against radar. | 3.4712 |
| RG-10 | Pine Road metering vault | Authority gauge | HV | R05C10 | 40.1114 | -75.0473 | 4.25 | 4.25 | A | Full record. On the Huntingdon Valley / Somerton-Bustleton boundary. | 4.2005 |
| RG-11 | Jenkintown Creek diversion | Authority gauge | AB | R04C04 | 40.097 | -75.1248 | 3.61 | 3.61 | B | Depths good. New logger was set to daylight time on 3 September (phone 10:52, logger 10:52; every other logger reads one hour behind the phone). Moved 1 hour earlier. | 3.5639 |
| RG-12 | Huntingdon Pike tank farm | Authority gauge | HV | R06C07 | 40.115 | -75.079 | 3.86 | 3.86 | A | Full record. Wasp nest removed 5 October; no effect found. | 3.9181 |
| RG-13 | Horsham Road lift station | Authority gauge | HB | R12C06 | 40.1716 | -75.0908 | 2.93 | 2.93 | A | Full record. 473 mL for 100 tips is correct for its 6.06 in funnel. | 2.9173 |
| RG-14 | Burholme comfort station roof | Authority gauge | RK | R04C07 | 40.0979 | -75.0802 | 3.23 | 3.85 | B | Multiply by 100/84. Two pours gave 84 tips on 6 October, level and clean; April check was 100. Radar shows the loss was present through both parts of the storm (14 to 17 % low before correction, within 3 % after). | 3.7775 |
| KPNE | Northeast Philadelphia Airport | Airport (ASOS) | SB edge | R02C13 | 40.08 | -75.01 | 4.93 | 4.93 | A | Total from the 6-hour groups: 1.20 + 0.99 + 2.40 + 0.34. The 0654Z to 0854Z reports are missing; the 1154Z 6-hour group (2.40) and 24-hour group (4.59) cover them. Hourly amounts exist for all other hours. Used only as a check. Latitude and longitude as in the Weather Service statement; cell from … | 4.7529 |
| KPHL | Philadelphia International Airport | Airport (ASOS) | outside |   | 39.87 | -75.23 | 4.74 | 4.74 | A | Total from the 6-hour groups: 0.56 + 1.13 + 2.74 + 0.31; matches the daily climate reports (1.40 + 3.34). The 2254Z report appears twice (original and correction) and is counted once. Outside the radar extract and well south of the service area: context only. |   |
| KLOM | Wings Field | Airport (ASOS) | outside |   |   |   | 0.59 |   | D | No storm total. The rain sensor was out of service from 2226Z (17:26 EST) on the 22nd to the end of the file ("PNO"). 0.59 in fell in the hour to 16:53 EST; the last valid amount. Coordinates are not in the job folder. |   |
| PA-BU-112 | Feasterville 0.2 N | Volunteer (CoCoRaHS) | SH | R09C13 | 40.1437 | -75.0074 | 5.04 | 5.04 | A | Reports of the 23rd (4.60) and 24th (0.44) added. Good for the storm total. No timing. Main check on the hail limit used in Southampton. | 5.2083 |
| PA-BU-95 | Southampton 0.8 ESE | Volunteer (CoCoRaHS) | SH | R10C11 | 40.1563 | -75.0309 | 5.21 | 5.21 | A | Reports of the 23rd (4.71) and 24th (0.50) added. Good for the storm total. No timing. Main check on the hail limit used in Southampton. Hail may have cost some catch. | 5.0027 |
| PA-MG-131 | Willow Grove 0.9 WSW | Volunteer (CoCoRaHS) | WG | R08C03 | 40.1383 | -75.1354 | 3.48 | 3.48 | A | Reports of the 23rd (3.06) and 24th (0.42) added. Good for the storm total. No timing. | 3.4016 |
| PA-MG-163 | Huntingdon Valley 0.8 ESE | Volunteer (CoCoRaHS) | HV | R06C10 | 40.1168 | -75.052 | 1.49 |   | D | Set aside. 1.00 in on the 23rd, when every neighbor had 2.6 to 5.2 in. The inner tube of the standard 4-inch gauge holds exactly 1.00 in, so the overflow was probably not read. The observer's own note (storms, then rain all night, street flooded) does not fit 1.00 in. Weather Service statement … | 4.6189 |
| PA-MG-176 | Abington 0.3 S | Volunteer (CoCoRaHS) | AB | R06C04 | 40.1186 | -75.1201 | 3.53 | 3.47 | C | One reading for 21 to 24 September (3.53). 0.06 in taken off for the evening of 21 September, the typical amount at nearby stations (0.04 to 0.08). Good to about 0.02 in. Total only. | 3.6076 |
| PA-MG-188 | Willow Grove 1.1 WNW | Volunteer (CoCoRaHS) | WG | R09C03 | 40.1482 | -75.1295 | 3.36 | 3.36 | A | Reports of the 23rd (2.85) and 24th (0.51) added. Good for the storm total. No timing. | 3.2326 |
| PA-MG-209 | Jenkintown 1.0 ENE | Volunteer (CoCoRaHS) | AB | R04C03 | 40.1006 | -75.1271 | 3.58 | 3.58 | A | Reports of the 23rd (3.11) and 24th (0.47) added. Good for the storm total. No timing. | 3.5293 |
| PA-MG-214 | Hatboro 0.6 SSE | Volunteer (CoCoRaHS) | HB | R11C05 | 40.1617 | -75.1025 | 2.62 |   | C | No storm total: the report of the 24th is missing. 2.62 in to 7:00 am EDT on the 23rd is good for that period (ours at the cell to that hour: 2.69). | 3.0933 |
| PA-MG-240 | Bryn Athyn 0.4 E | Volunteer (CoCoRaHS) | HV | R07C09 | 40.1294 | -75.0626 | 5.71 | 5.71 | A | Reports of the 23rd (5.22) and 24th (0.49) added. Good for the storm total. No timing. | 5.7522 |
| PA-MG-57 | Rockledge 0.7 N | Volunteer (CoCoRaHS) | RK | R03C06 | 40.0907 | -75.0943 | 3.81 | 3.81 | A | Reports of the 23rd (3.31) and 24th (0.50) added. Good for the storm total. No timing. | 3.6648 |
| PA-PH-29 | Bustleton 0.8 N | Volunteer (CoCoRaHS) | SB | R03C12 | 40.0907 | -75.0262 | 4.79 | 4.79 | A | Reports of the 23rd (4.27) and 24th (0.52) added. Good for the storm total. No timing. | 4.6719 |
| PA-PH-33 | Somerton 0.5 WSW | Volunteer (CoCoRaHS) | SB | R06C13 | 40.1186 | -75.018 | 4.29 | 4.29 | A | Reports of the 23rd (3.80) and 24th (0.49) added. Good for the storm total. No timing. | 4.1732 |
| PA-PH-41 | Fox Chase 1.3 N | Volunteer (CoCoRaHS) | RK | R04C08 | 40.0997 | -75.0778 | 3.94 | 3.94 | A | Reports of the 23rd (3.43) and 24th (0.51) added. Good for the storm total. No timing. | 4.1115 |
| (none) | Bryn Athyn trained spotter | Spotter (Weather Service statement) | HV | R08C10 | 40.14 | -75.05 | 5.62 |   | C | 24-hour amount to 8:00 am EDT on the 23rd; misses the last hours of rain, so not a storm total. Location good to 0.01 degree only. Consistent with RG-02, which had 5.59 in by then. | 5.4788 |
| Volunteer reports are made about 7 am EDT, so the storm is split between two daily reports. The gauges show no rain from the morning of 22 September to noon EST, or from noon EST on 23 September to midnight, so two reports added together equal the storm total. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Soundings**

| Precipitable water and freezing level from the balloon soundings |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Station | Nominal time (UTC) | Nominal time (EST) | Released (UTC) | Precipitable water (in) | Precipitable water (mm) | Freezing level (ft above sea level) | Freezing level (m above sea level) | Top of record (hPa) | Remarks |
| IAD Sterling VA | 2026-09-22 12:00 | 2026-09-22 07:00 | 11:03 | 1.2011 | 30.5073 | 12300 | 3760 | 100 |   |
| IAD Sterling VA | 2026-09-23 | 2026-09-22 19:00 | 23:04 | 1.6989 | 43.1523 | 13400 | 4100 | 100 |   |
| IAD Sterling VA | 2026-09-23 12:00 | 2026-09-23 07:00 | 11:03 | 2.196 | 55.7793 | 15500 | 4710 | 100 |   |
| OKX Upton NY | 2026-09-22 12:00 | 2026-09-22 07:00 | 11:06 | 0.977 | 24.8148 | 11700 | 3570 | 100 |   |
| OKX Upton NY | 2026-09-23 | 2026-09-22 19:00 | 23:01 | 1.4089 | 35.7871 | 12800 | 3890 | 100 |   |
| OKX Upton NY | 2026-09-23 12:00 | 2026-09-23 07:00 | 11:06 | more than 1.67 | more than 42 | above 12,300 | above 3,760 | 648 | Not determined. The record ends at 648 hPa (3,756 m) at +4.2 C. The figures are lower limits. At Sterling at the same hour, 24 % of the water lay above this level. |
| Precipitable water: specific humidity from the reported dew point (Bolton vapor pressure over water), integrated over pressure from the surface to the top of the record. |   |   |   |   |   |   |   |   |   |
| Freezing level: height where temperature first crosses 0 C, interpolated between reported levels. Each complete sounding crosses once. |   |   |   |   |   |   |   |   |   |
| Neither station is in the service area. Sterling is upstream to the south-west and Upton lies to the north-east; conditions over Philadelphia were probably between the two. |   |   |   |   |   |   |   |   |   |
| The 00Z soundings (19:00 EST 22 Sep) fall between the evening thunderstorms and the overnight rain. The 12Z soundings of 23 Sep fall near the end of the overnight rain. |   |   |   |   |   |   |   |   |   |

**Sheet: Adjustments**

| What was changed or set aside, and why |   |   |   |   |   |
|---|---|---|---|---|---|
| Item | Period (EST) | What was found | What was done | Grounds | Effect |
| RG-11 clock | Whole record from 3 Sep | Logger set to daylight time | Times moved 1 hour earlier | Field log 3 and 30 Sep: phone and logger read the same; all others differ by 1 hour. After the move, the evening burst matches its radar cell within 5 minutes. | Total unchanged, 3.61 in. Peak hour ends 17:45, not 18:45 |
| RG-14 tip size | Whole storm | 84 tips where 100 expected | Multiplied by 100/84 (1.190) | Field log 6 Oct: two pours of 84, level good, screen clean. April check 100. Gauge read 14 to 17 % below the radar in both parts of the storm. The date the fault began is not known; the storm record shows it was present. | 3.23 in becomes 3.85 in |
| RG-04 outage | 16:55 to 18:20, 22 Sep | No polls; 0.78 in stored in one 5-minute value at 18:20 | 0.78 in spread over the 17 intervals in proportion to radar at its cell | Carrier notice 88213: no service 5:57 to 7:16 pm EDT (16:57 to 18:16 EST). The gauge sends a running counter, so depth is kept and timing lost. Radar alone gives 0.84 in for the period. | Total unchanged, 3.37 in. False 0.78 in 5-minute peak removed |
| RG-07 screen | Whole storm | Slow release, peak 0.02 to 0.03 in per 5 min, dripping until 20:10 on the 23rd | Series replaced by adjusted radar at R03C06 | Field log 29 Sep: keys and leaf matted on screen, cleaned before the pour, so the 100-tip result does not describe the storm. Evening catch 0.41 in by 20:00, about two-thirds of the estimate. | 3.55 in recorded becomes 3.66 in estimated |
| Radar gap | 01:05 to 02:05, 23 Sep | Radar down 0609Z to 0702Z | Filled from 13 gauges: each gauge's rain in the gap as a share of its own overnight rain, interpolated (inverse distance squared) and applied to the overnight pattern | Weather Service outage message. This was a heavy hour; drawing a line between the scans either side would lose about a fifth of it. | 0.38 to 0.62 in per sewershed |
| Hail in the radar | about 17:05 to 17:45, 22 Sep | Up to 64.5 dBZ over Southampton | Reflectivity limited to 53 dBZ before conversion | Quarter-size hail reported 1 E Southampton and by PA-BU-95. Untreated, the radar would give PA-BU-95 7.9 in; it measured 5.21. With the limit we have 5.00 there and 5.21 at PA-BU-112, which measured 5.04. | Southampton average 4.57 in, not 5.9 |
| PA-MG-163 | 23 Sep report | 1.00 in | Set aside | Equals the capacity of the inner tube; contradicted by neighbors and by the observer's own note. | Not used |
| KLOM | From 17:26 EST 22 Sep | Rain sensor out (PNO) | No total given | Station's own flag | Not used |
| Looked at and NOT changed |   | RG-02 high evening rain; RG-03 87 tips on 6 Oct; RG-05 102 to 103 tips; RG-13 473 mL pour | None | See Station\_Register. RG-02 is confirmed by radar and a neighbor. RG-03 was struck after the storm. RG-05 and RG-13 have different funnel sizes and their counts are correct. | None |

**Sheet: Recorded\_15min**

| time\_end\_as\_stamped | RG-01 | RG-02 | RG-03 | RG-04 | RG-05 | RG-06 | RG-07 | RG-08 | RG-09 | RG-10 | RG-11 | RG-12 | RG-13 | RG-14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-22 12:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 12:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 12:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 13:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 13:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 13:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 13:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 14:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 14:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 14:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 14:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 15:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 15:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 15:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 15:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 16:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 16:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 16:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 16:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 17:00 | 0.08 | 0 | 0.28 | 0.03 | 0.38 | 0 | 0.01 | 0.05 | 0.12 | 0 | 0 | 0.03 | 0.02 | 0.03 |
| 2026-09-22 17:15 | 0.4 | 0.6 | 0.44 | 0 | 0.37 | 0.49 | 0.03 | 0.54 | 0.37 | 0.52 | 0 | 0.49 | 0.37 | 0.34 |
| 2026-09-22 17:30 | 0.07 | 0.62 | 0.09 | 0 | 0.08 | 0.25 | 0.04 | 0.1 | 0.06 | 0.24 | 0 | 0.11 | 0.08 | 0.08 |
| 2026-09-22 17:45 | 0.05 | 0.58 | 0.06 | 0 | 0.06 | 0.09 | 0.05 | 0.07 | 0.05 | 0.1 | 0 | 0.09 | 0.04 | 0.04 |
| 2026-09-22 18:00 | 0.02 | 0.56 | 0.03 | 0 | 0.02 | 0.05 | 0.04 | 0.04 | 0.01 | 0.07 | 0.27 | 0.05 | 0.02 | 0.02 |
| 2026-09-22 18:15 | 0.01 | 0.36 | 0 | 0 | 0 | 0.02 | 0.04 | 0 | 0.01 | 0.03 | 0.35 | 0.02 | 0.01 | 0.01 |
| 2026-09-22 18:30 | 0 | 0.01 | 0 | 0.78 | 0.01 | 0 | 0.04 | 0 | 0 | 0 | 0.08 | 0 | 0 | 0 |
| 2026-09-22 18:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0.03 | 0 | 0 | 0 | 0.06 | 0 | 0 | 0 |
| 2026-09-22 19:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0.03 | 0 | 0 | 0 | 0.02 | 0 | 0 | 0 |
| 2026-09-22 19:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0.03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 19:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0.03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 19:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0.02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 20:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0.02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 20:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0.02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 20:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0.02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 20:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0.02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 21:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0.01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 21:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0.02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 21:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0.01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 21:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0.01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-22 22:00 | 0 | 0.01 | 0 | 0 | 0 | 0 | 0.01 | 0.01 | 0 | 0 | 0 | 0.01 | 0 | 0 |
| 2026-09-22 22:15 | 0 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.02 | 0 | 0.01 | 0.01 | 0.01 |
| 2026-09-22 22:30 | 0.02 | 0.02 | 0.01 | 0.02 | 0.02 | 0.02 | 0.01 | 0.03 | 0.02 | 0.03 | 0 | 0.02 | 0.01 | 0.02 |
| 2026-09-22 22:45 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.02 | 0.05 | 0.03 | 0.05 | 0 | 0.04 | 0.03 | 0.04 |
| 2026-09-22 23:00 | 0.04 | 0.07 | 0.05 | 0.04 | 0.04 | 0.04 | 0.01 | 0.09 | 0.05 | 0.08 | 0 | 0.06 | 0.04 | 0.06 |
| 2026-09-22 23:15 | 0.05 | 0.09 | 0.05 | 0.06 | 0.06 | 0.08 | 0.02 | 0.12 | 0.07 | 0.12 | 0.02 | 0.1 | 0.05 | 0.09 |
| 2026-09-22 23:30 | 0.07 | 0.14 | 0.08 | 0.08 | 0.08 | 0.11 | 0.03 | 0.14 | 0.11 | 0.13 | 0.02 | 0.12 | 0.08 | 0.12 |
| 2026-09-22 23:45 | 0.08 | 0.12 | 0.08 | 0.1 | 0.09 | 0.13 | 0.04 | 0.12 | 0.13 | 0.13 | 0.03 | 0.15 | 0.09 | 0.11 |
| 2026-09-23 | 0.08 | 0.1 | 0.07 | 0.09 | 0.08 | 0.11 | 0.05 | 0.09 | 0.11 | 0.09 | 0.04 | 0.12 | 0.09 | 0.08 |
| 2026-09-23 00:15 | 0.06 | 0.06 | 0.07 | 0.08 | 0.07 | 0.07 | 0.05 | 0.05 | 0.07 | 0.05 | 0.08 | 0.06 | 0.07 | 0.05 |
| 2026-09-23 00:30 | 0.05 | 0.04 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.1 | 0.04 | 0.05 | 0.04 |
| 2026-09-23 00:45 | 0.04 | 0.05 | 0.05 | 0.04 | 0.05 | 0.03 | 0.05 | 0.05 | 0.05 | 0.05 | 0.13 | 0.05 | 0.05 | 0.04 |
| 2026-09-23 01:00 | 0.06 | 0.06 | 0.05 | 0.06 | 0.05 | 0.05 | 0.05 | 0.09 | 0.05 | 0.08 | 0.1 | 0.06 | 0.05 | 0.06 |
| 2026-09-23 01:15 | 0.07 | 0.1 | 0.08 | 0.07 | 0.08 | 0.08 | 0.05 | 0.12 | 0.08 | 0.14 | 0.07 | 0.09 | 0.06 | 0.09 |
| 2026-09-23 01:30 | 0.09 | 0.15 | 0.1 | 0.1 | 0.09 | 0.11 | 0.06 | 0.18 | 0.11 | 0.15 | 0.06 | 0.14 | 0.09 | 0.14 |
| 2026-09-23 01:45 | 0.09 | 0.17 | 0.1 | 0.1 | 0.09 | 0.14 | 0.07 | 0.17 | 0.14 | 0.16 | 0.05 | 0.16 | 0.1 | 0.14 |
| 2026-09-23 02:00 | 0.09 | 0.15 | 0.09 | 0.11 | 0.1 | 0.14 | 0.07 | 0.13 | 0.13 | 0.13 | 0.05 | 0.15 | 0.1 | 0.12 |
| 2026-09-23 02:15 | 0.08 | 0.11 | 0.08 | 0.09 | 0.09 | 0.11 | 0.08 | 0.09 | 0.11 | 0.08 | 0.08 | 0.11 | 0.08 | 0.09 |
| 2026-09-23 02:30 | 0.07 | 0.07 | 0.06 | 0.07 | 0.06 | 0.08 | 0.08 | 0.06 | 0.07 | 0.06 | 0.11 | 0.07 | 0.07 | 0.06 |
| 2026-09-23 02:45 | 0.05 | 0.05 | 0.06 | 0.05 | 0.06 | 0.05 | 0.08 | 0.05 | 0.06 | 0.06 | 0.12 | 0.06 | 0.05 | 0.04 |

… (37 more rows in the original file)

**Sheet: Recorded\_5min**

| time\_end\_as\_stamped | RG-01 | RG-02 | RG-03 | RG-04 | RG-05 | RG-06 | RG-07 | RG-08 | RG-09 | RG-10 | RG-11 | RG-12 | RG-13 | RG-14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-21 00:05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 00:10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 00:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 00:20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 00:25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 00:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 00:35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 00:40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 00:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 00:50 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 00:55 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 01:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 01:05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 01:10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 01:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 01:20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 01:25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 01:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 01:35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 01:40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 01:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 01:50 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 01:55 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 02:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 02:05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 02:10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 02:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 02:20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 02:25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 02:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 02:35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 02:40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 02:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 02:50 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 02:55 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 03:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 03:05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 03:10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 03:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 03:20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 03:25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 03:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 03:35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 03:40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 03:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 03:50 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 03:55 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 04:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 04:05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 04:10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 04:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 04:20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 04:25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 04:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 04:35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 04:40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 04:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 04:50 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-21 04:55 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (805 more rows in the original file)

… (4 more sheets in the original file: Radar\_Calibration, Checks, Radar\_Grid, Final\_5min)

## PPJSA\_storm\_rainfall\_memo.docx

[Open the file](output/PPJSA_storm_rainfall_memo.docx) · Word document, 109 KB

**To:** Ingrid Stone, Principal

**Copy:** Lars Moore, P.E., Hydraulic Modeling

**From:** Logan Gonzales, Staff Meteorologist

**Date:** 16 October 2026

**Subject:** Job 26-114. Rainfall for the PPJSA storm report, 22-23 September 2026

#### 1. The rainfall we are standing behind

**Rain averaged 4.0 inches over the service area between noon EST on 22 September and noon EST on 23 September 2026.** Sewershed averages ran from 3.2 inches in Hatboro to 4.6 inches in Southampton. The rain came in two parts. Thunderstorms from about 4:45 to 6:20 pm EST gave the heaviest hour. Steady, often heavy rain from about 10 pm to 9 am gave three-quarters of the volume.

**Table 1. Sewershed average rainfall, inches**

| **Sewershed**            | **Storm total** | **Evening storms** | **Overnight rain** | **Largest 15 min** | **Largest 60 min** | **60 min ends (EST, 22 Sep)** | **Largest 6 hr** |
|--------------------------|-----------------|--------------------|--------------------|--------------------|--------------------|-------------------------------|------------------|
| Hatboro (HB)             | **3.18**        | 0.72               | 2.45               | 0.44               | 0.70               | 5:50 pm                       | 1.64             |
| Willow Grove (WG)        | **3.32**        | 0.88               | 2.44               | 0.53               | 0.85               | 5:50 pm                       | 1.62             |
| Abington (AB)            | **3.54**        | 0.80               | 2.74               | 0.48               | 0.78               | 5:45 pm                       | 1.83             |
| Rockledge-Fox Chase (RK) | **4.01**        | 0.79               | 3.21               | 0.47               | 0.77               | 5:50 pm                       | 2.18             |
| Huntingdon Valley (HV)   | **4.42**        | 1.39               | 3.03               | 0.51               | 1.25               | 6:00 pm                       | 2.05             |
| Southampton (SH)         | **4.57**        | 1.49               | 3.07               | 0.64               | 1.46               | 6:00 pm                       | 2.07             |
| Somerton-Bustleton (SB)  | **4.55**        | 1.03               | 3.52               | 0.59               | 1.00               | 6:00 pm                       | 2.36             |

Totals are good to about 5 percent and peak hours to about 10 percent. Southampton is less certain because of hail: 4.4 to 4.8 inches for the storm and 1.3 to 1.7 inches for the peak hour. Gauge totals, from 2.93 inches (RG-13) to 5.82 inches (RG-02), are in the workbook.

#### 2. Ms. Bell’s question: the heaviest hour

**The heaviest hour of rain measured in the service area was 2.45 inches, between 5:05 and 6:05 pm EST (6:05 and 7:05 pm by the clock) on 22 September, at gauge RG-02, the Bryn Athyn treatment plant yard in the Huntingdon Valley sewershed.** The next highest gauge hour was 0.93 inch, at RG-10.

The reading is sound. The storm stayed over Bryn Athyn after it had moved off elsewhere, and the radar shows this. The volunteer observer 0.4 km away measured 5.71 inches for the storm against 5.82 at the gauge. The fire department reported flash flooding at Bryn Athyn at 6:55 pm clock time. It is a figure for one place: the Huntingdon Valley average for its heaviest hour was 1.25 inches.

Taken at face value, the radar would put the heaviest hour near Southampton, at about 7 inches. That is hail, not rain. Our estimate for the wettest square kilometer there is 1.9 inches. The observer in that area measured 5.21 inches for the whole storm, which leaves about 2.0 inches for the entire evening. No Authority gauge stands in the hail area, so the report should say “heaviest measured.”

(picture)

**Figure 1.** Adjusted radar rainfall by 1 km cell. Circles are gauges. Sewershed lines follow the cells and are approximate.

#### 3. How the sewershed figures were obtained

Each figure is an area average, not a nearest-gauge value. Radar reflectivity was converted to rain in every 1 km cell, scaled to the gauges, and averaged using the share of each cell that lies in the sewershed. The two parts of the storm needed different treatment.

- **Evening thunderstorms:** Z = 300R¹·⁴, reflectivity limited to 53 dBZ to remove hail, **gauge-to-radar multiplier 0.73.**

- **Overnight rain:** Z = 250R¹·², the relation for warm, very moist air, **multiplier 0.97.** The soundings support it: at Sterling, precipitable water rose from 1.20 to 2.20 inches and the freezing level from 12,300 to 15,500 feet in 24 hours.

- **Radar outage, 1:05 to 2:05 am EST on the 23rd:** filled from 13 gauges. This was a heavy hour, and joining the scans on either side would lose about a fifth of it.

**For the model log, please enter both multipliers with their relations.** A single value for the storm would be 1.19, close to June’s 1.21. It would overstate the peak hour by about 63 percent and understate the overnight volume by about 18 percent.

Twelve stations that played no part in setting these values (eleven volunteer observers and Northeast Philadelphia Airport) all agree with our storm totals within 5 percent. The airport measured 4.93 inches; we have 4.75.

#### 4. What was adjusted or set aside

Every recorded value is kept in the workbook beside the value we use. Ten of the fourteen gauges are used exactly as recorded, and RG-04 is changed only between 4:55 and 6:20 pm EST on the 22nd.

**Table 2. Changes and grounds**

| **Record**          | **What we did**                                                             | **Grounds**                                                                                                                                                                    |
|---------------------|-----------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| RG-11               | Moved 1 hour earlier. Total unchanged, 3.61 in.                             | Logger was set to daylight time on 3 September. The field log shows it and the phone reading the same; every other logger is an hour behind. Once moved, it matches the radar. |
| RG-14               | Multiplied by 100/84. 3.23 in becomes 3.85 in.                              | On 6 October two test pours gave 84 tips, not 100, with the gauge level and clean. It also read 14 to 17 percent below the radar through both parts of the storm.              |
| RG-04               | 0.78 in spread over 4:55 to 6:20 pm EST by radar. Total unchanged, 3.37 in. | Cellular outage. The counter kept the depth but the timing was lost; the file shows it all in one 5-minute value.                                                              |
| RG-07               | Replaced by adjusted radar. 3.55 in becomes 3.66 in.                        | Screen matted with leaves. Water drained slowly, and was still dripping that evening. The storm’s timing is lost. All the water it passed, 3.72 in, supports the new total.    |
| Observer PA-MG-163  | Set aside.                                                                  | Reported exactly 1.00 in, the capacity of the inner tube; the overflow was probably not read. Neighbors had 2.6 to 5.2 in that day.                                            |
| Wings Field Airport | No total given.                                                             | Rain sensor reported out of service from 5:26 pm EST, early in the storm.                                                                                                      |

**Left alone on purpose.** RG-03 gave 87 tips on 6 October, but a contractor had hit its post on 1 October, after the storm. RG-05 (103 tips) and RG-13 (a smaller pour) have different funnel sizes, and their checks are correct. RG-02 is discussed in section 2.

#### 5. Limits for the report and the model

- **Southampton.** RG-06 caught 3.67 inches, but it stands outside the hail area and should not represent the sewershed. Please test the calibration across the range given in section 1.

- **Somerton-Bustleton.** There is no Authority gauge. The total is well supported by two observers and the airport. The hour of the radar outage rests on gauges outside the sewershed; over the three hours that contain it, the airport measured 1.37 inches and we have 1.43.

- **Estimated gauge values.** All of RG-07, and RG-04 from 4:45 to 6:30 pm EST, are estimates and are flagged. They should not count as gauge evidence in the calibration.

- **RG-14.** We do not know when the fault began, only that it was present in this storm. Earlier 2026 storms at this gauge should be checked.

- **RG-02.** Its 2.45 inches should not be applied to the whole of Huntingdon Valley.

- **Peaks in the model rows.** Largest amounts here slide in 5-minute steps. Fixed quarter hours give slightly less: 2.36 inches for the RG-02 hour.

- **Earlier rain.** Between 0.04 and 0.09 inch fell on the evening of 21 September. It is outside the storm period and not in these totals, but it is in the recorded data if the model needs wet starting conditions.

- **Not covered.** We have not assigned a return period; the job folder holds no frequency table. The multipliers apply to this storm only.

Attached: PPJSA_storm_observations_22-23Sep2026.xlsx
