# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KRSD\_hydrant\_tests\_and\_fire\_flow\_2026-05.xlsx

[Open the file](output/KRSD_hydrant_tests_and_fire_flow_2026-05.xlsx) · Excel workbook, 109 KB

**Sheet: 1 Summary**

| Kettle Ridge Sanitary District No. 1: hydrant tests and fire flow, May 2026 |   |
|---|---|
| Work behind the memo to the commission president. Prepared for the May 19, 2026 capital plan vote. |   |
| Finding |   |
| What holds the school down | A valve on the Kettle Ridge Rd 12-in. main between Front St and School Ave is nearly shut: V-124 or V-127. It dates from the main break repair of November 12, 2025. |
| School fire flow, gpm | Needs 3,500. Today 2,710. With the valve open 5,530 (forecast). |
| Ledge Rd | Replacing it would not fix the school: 2,940 with the valve as it is. It is not needed once the valve is open. |
| Both pumps, school today | 3,300 gpm. Still 200 short of the Chief's number. |
| Still short with the valve open | Depot St block (H-304) and Mill St storage (H-403). Cause: the Church St main does not connect to the 12-in. main, and the 6-in. cast iron is badly narrowed. |
| What would clear those two | Connect the mains at Church St, and replace one block of 6-in. (Mill St, Vine to Church, 1,218 ft, or Vine St, Depot to Mill, 1,015 ft). |
| How sure | That there is a restriction, and that it is between Front and School Ave: very. That it is a valve: nearly so; only the crew can confirm. School over 3,500 with it open: confident. The exact 5,530: give or take 10%. |
| Fit to the hydrant gauges | Typical miss 0.4 psi over 43 readings. The 2019 model missed by 9.0 psi on the same readings. |
| Guide to sheets |   |
| 2 Tests reduced | Pitot flows, gauge readings, pump and tank conditions, gauge error |
| 3 Field v model | Every reading against the 2019 model and the new one |
| 4 Fire flow | The ten sites, today and with the valve open; both pumps; how long the tank lasts |
| 5 Options | Ledge Rd, Church St connection, Depot St and Mill St |
| 6 Calibration | What was adjusted, where the restriction fits, how much the answer moves |
| 7 and 8 Station log | The November 12 change and the maximum day |
| 9 Crew check | Order of work and the readings to expect |
| 10 Records and assumptions | Errors found in the records, and what was assumed |
| Colors | Blue text = input from your records. Black = formula or note. Grey fill = model output, pasted as values. Change a grey number only by rerunning the model. |

**Sheet: 2 Tests reduced**

| Hydrant flow tests, April 21-23, 2026, reduced |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = read from the field sheets or SCADA. Black = formula. SCADA clock runs one hour behind the field clock; times below are matched. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Flow from each test |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Date | Flow hyd. | Location | Field flow on | SCADA flow on | Outlets | Dia., in. | Outlet type | Coeff. | Pitot, psi | Flow, gpm | Tank, ft | Pump on? | Station before, gpm | Station during, gpm |
| FF-01 | 4/21/26 | H-502 | Bittersweet Ln / Lilac St | 09:06 | 08:06 | 1 | 2.5 | round, smooth | 0.9 | 26.5 | 864.061 | 25.58 | No | 0 | 0 |
| FF-02 | 4/21/26 | H-202 | Kettle Ridge Rd / Lilac St | 10:12 | 09:12 | 2 | 2.5 | round, smooth | 0.9 | 33 | 1928.45 | 24.96 | Yes | 997.5 | 1472.33 |
| FF-03 | 4/21/26 | H-205 | Kettle Ridge Rd / Front St | 11:14 | 10:14 | 1 | 2.5 | round, smooth | 0.9 | 53.5 | 1227.72 | 26.58 | Yes | 974.5 | 1215.75 |
| FF-04 | 4/21/26 | H-106 | Ledge Rd / School Ave | 13:26 | 12:26 | 1 | 2.5 | round, smooth | 0.9 | 29.5 | 911.659 | 25.78 | No | 0 | 0 |
| FF-05 | 4/22/26 | H-304 | Depot St / Church St | 09:02 | 08:02 | 1 | 2.5 | round, smooth | 0.9 | 36.5 | 1014.07 | 24.82 | Yes | 996 | 1172 |
| FF-06 | 4/22/26 | H-404 | Mill St / Church St | 10:00 | 09:00 | 1 | 2.5 | square edge | 0.8 | 34.5 | 876.352 | 26.4 | Yes | 984 | 1123.67 |
| FF-07 | 4/22/26 | H-103 | Ledge Rd / Vine St | 11:04 | 10:04 | 1 | 2 | 2 in. smooth-bore tip | 0.97 | 38.5 | 718.391 | 27.79 | No | 0 | 0 |
| FF-08 | 4/22/26 | H-205 | Kettle Ridge Rd / Front St | 13:18 | 12:18 | 2 | 2.5 | round, smooth | 0.9 | 28 | 1776.36 | 24.67 | Yes | 973 | 1355.67 |
| FF-09 | 4/23/26 | H-208 | Kettle Ridge Rd / Escarpment Way | 09:14 | 08:14 | 1 | 2.5 | round, smooth | 0.9 | 47.5 | 1156.83 | 27.66 | Yes | 973 | 974.667 |
| FF-10 | 4/23/26 | H-283 | Talus Trl / Juniper Ct | 10:08 | 09:08 | 2 | 2.5 | round, smooth | 0.9 | 22.5 | 1592.36 | 27.17 | No | 0 | 0 |
| FF-11 | 4/23/26 | H-604 | Quarry Park Dr / Church St | 11:32 | 10:32 | 1 | 2.5 | round, smooth | 0.9 | 32.5 | 956.892 | 24.06 | Yes | 981 | 1180.67 |
| FF-12 | 4/23/26 | H-303 | Depot St / Vine St | 13:04 | 12:04 | 1 | 2 | 2 in. smooth-bore tip | 0.97 | 45 | 776.67 | 27.05 | Yes | 951.5 | 1093.67 |
| Flow = 29.84 x coefficient x diameter squared x square root of pitot x number of outlets. Coefficients: round smooth outlet 0.90, square edge 0.80, 2-in. smooth-bore tip 0.97 (standard values). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Column U checks column L a second way: change in station flow plus what left the tank (14,687 gal per foot). They agree within 6% on all twelve, so the pitot flows and the one-hour clock shift both hold. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Column W is the usual extrapolation, Q x ((static-20)/(static-residual))^0.54, on test-day conditions using the first gauge listed. It is a rough cross-check, not the maximum-day figure on sheet 4. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Pressure readings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Gauge | Read at | Location | Outlet elev., ft | Static, psi | Resid., psi | Drop, psi | Use in fit | Gauge corr., psi | Static corr., psi | Resid. corr., psi | Static head, ft | Resid. head, ft |   |   |
| FF-01 | G-1 | H-503 | Bittersweet Ln / Vine St | 684 | 69 | 30.5 | 38.5 | Yes | -0.3 | 68.7 | 30.2 | 842.47 | 753.662 |   |   |
| FF-01 | G-2 | H-901 | Kettle Ridge Rd, mid-block | 656.9 | 81.5 | 59 | 22.5 | Yes | 0.3 | 81.8 | 59.3 | 845.588 | 793.687 |   |   |
| FF-02 | G-3 | H-203 | Kettle Ridge Rd / Vine St | 680.1 | 88.5 | 65 | 23.5 | Yes | -5.2 | 83.3 | 59.8 | 872.248 | 818.041 |   |   |
| FF-02 | G-2 | H-201 | Kettle Ridge Rd / Station Rd | 663.6 | 90.5 | 71 | 19.5 | Yes | 0.3 | 90.8 | 71.3 | 873.048 | 828.068 |   |   |
| FF-03 | G-1 | H-204 | Kettle Ridge Rd / Church St | 684.1 | 82.5 | 68.5 | 14 | Yes | -0.3 | 82.2 | 68.2 | 873.711 | 841.417 |   |   |
| FF-03 | G-3 | H-203 | Kettle Ridge Rd / Vine St | 680.1 | 88.5 | 76.5 | 12 | Yes | -5.2 | 83.3 | 71.3 | 872.248 | 844.568 |   |   |
| FF-04 | G-3 | H-105 | Ledge Rd / Front St | 698.3 | 70 | 49 | 21 | Yes | -5.2 | 64.8 | 43.8 | 847.774 | 799.333 |   |   |
| FF-04 | G-4 | H-161 | Trillium Ct, end | 704.6 | 62.5 | 36 | 26.5 | Yes | -0.1 | 62.4 | 35.9 | 848.538 | 787.41 |   |   |
| FF-05 | G-1 | H-305 | Depot St / Front St | 686.9 | 74.5 | 52.5 | 22 | Yes | -0.3 | 74.2 | 52.2 | 858.057 | 807.31 |   |   |
| FF-05 | G-2 | H-303 | Depot St / Vine St | 677.8 | 79 | 52.5 | 26.5 | Yes | 0.3 | 79.3 | 52.8 | 860.721 | 799.594 |   |   |
| FF-06 | G-1 | H-403 | Mill St / Vine St | 678.2 | 79.5 | 51 | 28.5 | Yes | -0.3 | 79.2 | 50.7 | 860.891 | 795.15 |   |   |
| FF-06 | G-4 | H-405 | Mill St / Front St | 688.3 | 74.5 | 54.5 | 20 | Yes | -0.1 | 74.4 | 54.4 | 859.918 | 813.784 |   |   |
| FF-07 | G-3 | H-104 | Ledge Rd / Church St | 694.3 | 72.5 | 54 | 18.5 | Yes | -5.2 | 67.3 | 48.8 | 849.541 | 806.867 |   |   |
| FF-07 | G-2 | H-130 | Ledge Crest Ct / #14 | 714.3 | 58 | 31 | 27 | Yes | 0.3 | 58.3 | 31.3 | 848.781 | 786.5 |   |   |
| FF-08 | G-1 | H-204 | Kettle Ridge Rd / Church St | 684.1 | 81.5 | 58.5 | 23 | Yes | -0.3 | 81.2 | 58.2 | 871.404 | 818.35 |   |   |
| FF-08 | G-4 | H-304 | Depot St / Church St | 682.4 | 78 | 67.5 | 10.5 | Yes | -0.1 | 77.9 | 67.4 | 862.092 | 837.872 |   |   |
| FF-09 | G-2 | H-571 | Sedge Ct, end | 710.1 | 61.5 | 62 | -0.5 | Static and residual: yes. Does not see the test (south of the tank) | 0.3 | 61.8 | 62.3 | 852.654 | 853.807 |   |   |
| FF-10 | G-1 | H-282 | Escarpment Way / Talus Trl | 709.2 | 62.5 | 53 | 9.5 | Yes | -0.3 | 62.2 | 52.7 | 852.677 | 830.763 |   |   |
| FF-10 | G-3 | H-291 | Juniper Ct / Dolomite Dr | 745.2 | 52 | 44 | 8 | Yes | -5.2 | 46.8 | 38.8 | 853.154 | 834.7 |   |   |
| FF-11 | G-2 | H-605 | Quarry Park Dr / Front St | 698.1 | 70.5 | 40 | 30.5 | Yes | 0.3 | 70.8 | 40.3 | 861.414 | 791.06 |   |   |
| FF-11 | G-4 | H-505 | Bittersweet Ln / Front St | 692.9 | 73 | 45.5 | 27.5 | Yes | -0.1 | 72.9 | 45.4 | 861.058 | 797.624 |   |   |
| FF-12 | G-4 | H-303 | Depot St / Vine St | 677.8 | 81 | 46.5 | 34.5 | Static only. Gauge is on the flowing hydrant | -0.1 | 80.9 | 46.4 | 864.412 | 784.831 |   |   |
| C. Gauge error found from the fit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gauge | Reads high by, psi | What it means |   |   |   |   |   |   |   |   |   |   |   |   |   |
| G-1 | 0.3 | Good |   |   |   |   |   |   |   |   |   |   |   |   |   |
| G-2 | -0.3 | Good |   |   |   |   |   |   |   |   |   |   |   |   |   |
| G-3 | 5.2 | Reads about 5 psi high every time. With the pumps off it shows more head than the tank. Have it recalibrated or scrap it. Drops (static less residual) are not affected. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| G-4 | 0.1 | Good |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 3 Field v model**

| Field against model, every reading |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Both models run at each test's own tank level, pump status, authority pressure, demand and hydrant flow. Grey = model output (values, not formulas). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Phase | Read at | Gauge | Field reading | Gauge corr. | Field, corrected | 2019 model | New model | 2019 less field | New less field | Used in fit | Unit | Note |
| FF-01 | Static | H-503 | G-1 | 69 | -0.3 | 68.7 | 71.1311 | 68.7476 | 2.4311 | 0.0476 | Yes | psi |   |
| FF-01 | Static | H-901 | G-2 | 81.5 | 0.3 | 81.8 | 83.6762 | 81.4103 | 1.8762 | -0.3897 | Yes | psi |   |
| FF-01 | Static | BPS-1 | SCADA Pdisch | 82.7 | 0 | 82.7 | 84.4999 | 82.2339 | 1.7999 | -0.4661 | Yes | psi |   |
| FF-01 | Flowing | H-503 | G-1 | 30.5 | -0.3 | 30.2 | 52.2157 | 29.8432 | 22.0157 | -0.3568 | Yes | psi |   |
| FF-01 | Flowing | H-901 | G-2 | 59 | 0.3 | 59.3 | 78.3759 | 58.6303 | 19.0759 | -0.6697 | Yes | psi |   |
| FF-01 | Flowing | BPS-1 | SCADA Pdisch | 60.35 | 0 | 60.35 | 79.1996 | 59.454 | 18.8496 | -0.896 | Yes | psi |   |
| FF-02 | Static | H-203 | G-3 | 88.5 | -5.2 | 83.3 | 76.4588 | 82.9468 | -6.8412 | -0.3532 | Yes | psi | G-3 reads 5.2 psi high |
| FF-02 | Static | H-201 | G-2 | 90.5 | 0.3 | 90.8 | 85.4262 | 90.9642 | -5.3738 | 0.1642 | Yes | psi |   |
| FF-02 | Static | BPS-1 | SCADA Pdisch | 96.95 | 0 | 96.95 | 91.7017 | 96.9515 | -5.2483 | 0.0015 | Yes | psi |   |
| FF-02 | Static | BPS-1 | SCADA flow | 997.5 | 0 | 997.5 | 1152.71 | 997.435 | 155.21 | -0.0654 | Yes | gpm |   |
| FF-02 | Flowing | H-203 | G-3 | 65 | -5.2 | 59.8 | 70.1967 | 59.8774 | 10.3967 | 0.0774 | Yes | psi | G-3 reads 5.2 psi high |
| FF-02 | Flowing | H-201 | G-2 | 71 | 0.3 | 71.3 | 78.7704 | 70.9703 | 7.4704 | -0.3297 | Yes | psi |   |
| FF-02 | Flowing | BPS-1 | SCADA Pdisch | 79.3667 | 0 | 79.3667 | 85.746 | 79.3525 | 6.3793 | -0.0141 | Yes | psi |   |
| FF-02 | Flowing | BPS-1 | SCADA flow | 1472.33 | 0 | 1472.33 | 1313.98 | 1472.89 | -158.348 | 0.5583 | Yes | gpm |   |
| FF-03 | Static | H-204 | G-1 | 82.5 | -0.3 | 82.2 | 74.8831 | 81.7036 | -7.3169 | -0.4964 | Yes | psi |   |
| FF-03 | Static | H-203 | G-3 | 88.5 | -5.2 | 83.3 | 77.1919 | 83.6705 | -6.1081 | 0.3705 | Yes | psi | G-3 reads 5.2 psi high |
| FF-03 | Static | BPS-1 | SCADA Pdisch | 97.55 | 0 | 97.55 | 92.3145 | 97.5658 | -5.2355 | 0.0158 | Yes | psi |   |
| FF-03 | Static | BPS-1 | SCADA flow | 974.5 | 0 | 974.5 | 1132.49 | 975.176 | 157.994 | 0.6758 | Yes | gpm |   |
| FF-03 | Flowing | H-204 | G-1 | 68.5 | -0.3 | 68.2 | 72.9493 | 68.437 | 4.7493 | 0.237 | Yes | psi |   |
| FF-03 | Flowing | H-203 | G-3 | 76.5 | -5.2 | 71.3 | 75.3244 | 71.5887 | 4.0244 | 0.2887 | Yes | psi | G-3 reads 5.2 psi high |
| FF-03 | Flowing | BPS-1 | SCADA Pdisch | 89.475 | 0 | 89.475 | 90.8147 | 89.4714 | 1.3397 | -0.0036 | Yes | psi |   |
| FF-03 | Flowing | BPS-1 | SCADA flow | 1215.75 | 0 | 1215.75 | 1174.07 | 1210.63 | -41.6751 | -5.1193 | Yes | gpm |   |
| FF-04 | Static | H-105 | G-3 | 70 | -5.2 | 64.8 | 66.1268 | 64.8126 | 1.3268 | 0.0126 | Yes | psi | G-3 reads 5.2 psi high |
| FF-04 | Static | H-161 | G-4 | 62.5 | -0.1 | 62.4 | 63.476 | 62.6412 | 1.076 | 0.2412 | Yes | psi |   |
| FF-04 | Static | BPS-1 | SCADA Pdisch | 83.15 | 0 | 83.15 | 84.7545 | 83.0355 | 1.6045 | -0.1145 | Yes | psi |   |
| FF-04 | Flowing | H-105 | G-3 | 49 | -5.2 | 43.8 | 57.4995 | 43.1193 | 13.6995 | -0.6807 | Yes | psi | G-3 reads 5.2 psi high |
| FF-04 | Flowing | H-161 | G-4 | 36 | -0.1 | 35.9 | 51.1078 | 35.8149 | 15.2078 | -0.0851 | Yes | psi |   |
| FF-04 | Flowing | BPS-1 | SCADA Pdisch | 72.2667 | 0 | 72.2667 | 82.1154 | 71.4694 | 9.8487 | -0.7972 | Yes | psi |   |
| FF-05 | Static | H-305 | G-1 | 74.5 | -0.3 | 74.2 | 72.3198 | 74.2315 | -1.8802 | 0.0315 | Yes | psi |   |
| FF-05 | Static | H-303 | G-2 | 79 | 0.3 | 79.3 | 76.6279 | 78.9334 | -2.6721 | -0.3666 | Yes | psi |   |
| FF-05 | Static | BPS-1 | SCADA Pdisch | 96.2 | 0 | 96.2 | 91.2987 | 96.1374 | -4.9013 | -0.0626 | Yes | psi |   |
| FF-05 | Static | BPS-1 | SCADA flow | 996 | 0 | 996 | 1145.73 | 1002.5 | 149.733 | 6.5037 | Yes | gpm |   |
| FF-05 | Flowing | H-305 | G-1 | 52.5 | -0.3 | 52.2 | 66.0413 | 52.3572 | 13.8413 | 0.1572 | Yes | psi |   |
| FF-05 | Flowing | H-303 | G-2 | 52.5 | 0.3 | 52.8 | 69.5712 | 52.7134 | 16.7712 | -0.0866 | Yes | psi |   |
| FF-05 | Flowing | BPS-1 | SCADA Pdisch | 90.4333 | 0 | 90.4333 | 89.3554 | 90.2828 | -1.0779 | -0.1506 | Yes | psi |   |
| FF-05 | Flowing | BPS-1 | SCADA flow | 1172 | 0 | 1172 | 1197.18 | 1170.99 | 25.1803 | -1.0065 | Yes | gpm |   |
| FF-06 | Static | H-403 | G-1 | 79.5 | -0.3 | 79.2 | 77.1139 | 79.4055 | -2.0861 | 0.2055 | Yes | psi |   |
| FF-06 | Static | H-405 | G-4 | 74.5 | -0.1 | 74.4 | 72.4914 | 74.6955 | -1.9086 | 0.2955 | Yes | psi |   |
| FF-06 | Static | BPS-1 | SCADA Pdisch | 96.8 | 0 | 96.8 | 91.9289 | 96.8042 | -4.8711 | 0.0042 | Yes | psi |   |
| FF-06 | Static | BPS-1 | SCADA flow | 984 | 0 | 984 | 1127.8 | 981.804 | 143.799 | -2.1959 | Yes | gpm |   |
| FF-06 | Flowing | H-403 | G-1 | 51 | -0.3 | 50.7 | 67.249 | 51.0438 | 16.549 | 0.3438 | Yes | psi |   |
| FF-06 | Flowing | H-405 | G-4 | 54.5 | -0.1 | 54.4 | 65.3185 | 53.8823 | 10.9185 | -0.5177 | Yes | psi |   |
| FF-06 | Flowing | BPS-1 | SCADA Pdisch | 91.9 | 0 | 91.9 | 90.0821 | 91.8929 | -1.8179 | -0.0071 | Yes | psi |   |
| FF-06 | Flowing | BPS-1 | SCADA flow | 1123.67 | 0 | 1123.67 | 1178.92 | 1127.41 | 55.2575 | 3.7434 | Yes | gpm |   |
| FF-07 | Static | H-104 | G-3 | 72.5 | -5.2 | 67.3 | 68.7719 | 67.4363 | 1.4719 | 0.1363 | Yes | psi | G-3 reads 5.2 psi high |
| FF-07 | Static | H-130 | G-2 | 58 | 0.3 | 58.3 | 60.0555 | 58.6721 | 1.7555 | 0.3721 | Yes | psi |   |
| FF-07 | Static | BPS-1 | SCADA Pdisch | 83.95 | 0 | 83.95 | 85.7174 | 84.295 | 1.7674 | 0.345 | Yes | psi |   |
| FF-07 | Flowing | H-104 | G-3 | 54 | -5.2 | 48.8 | 63.5795 | 49.5625 | 14.7795 | 0.7625 | Yes | psi | G-3 reads 5.2 psi high |
| FF-07 | Flowing | H-130 | G-2 | 31 | 0.3 | 31.3 | 51.0794 | 32.8547 | 19.7794 | 1.5547 | Yes | psi |   |
| FF-07 | Flowing | BPS-1 | SCADA Pdisch | 69 | 0 | 69 | 82.5103 | 69.793 | 13.5103 | 0.793 | Yes | psi |   |
| FF-08 | Static | H-204 | G-1 | 81.5 | -0.3 | 81.2 | 74.1171 | 81.1154 | -7.0829 | -0.0846 | Yes | psi |   |
| FF-08 | Static | H-304 | G-4 | 78 | -0.1 | 77.9 | 74.8324 | 77.5625 | -3.0676 | -0.3375 | Yes | psi |   |
| FF-08 | Static | BPS-1 | SCADA Pdisch | 97.2 | 0 | 97.2 | 91.6354 | 97.0276 | -5.5646 | -0.1724 | Yes | psi |   |
| FF-08 | Static | BPS-1 | SCADA flow | 973 | 0 | 973 | 1141.86 | 981.071 | 168.859 | 8.0711 | Yes | gpm |   |
| FF-08 | Flowing | H-204 | G-1 | 58.5 | -0.3 | 58.2 | 70.6622 | 57.9928 | 12.4622 | -0.2072 | Yes | psi |   |
| FF-08 | Flowing | H-304 | G-4 | 67.5 | -0.1 | 67.4 | 71.494 | 67.5406 | 4.094 | 0.1406 | Yes | psi |   |
| FF-08 | Flowing | BPS-1 | SCADA Pdisch | 83.8667 | 0 | 83.8667 | 89.0251 | 83.678 | 5.1584 | -0.1886 | Yes | psi |   |

… (33 more rows in the original file)

**Sheet: 4 Fire flow**

| Fire flow at the Chief's ten sites, 2025 maximum day |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gallons per minute at 20 psi at the hydrant. Set-up from the 2019 report: tank 24.0 ft, authority grade 735 ft, one pump. Demand 788 gpm. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Hydrant | Place | Chief needs | 2019 report | Today | Today less need | Today | Valve open | Valve open less need | Valve open | Lowest pressure elsewhere at the needed flow: today, psi | Same, valve open, psi | Where |
| 1 | H-205 | Kettle Ridge Elementary School | 3500 | 6330 | 2710 | -790 | Short | 5530 | 2030 | Meets the need | -2.8299 | 34.4217 | H-131 / H-204 |
| 2 | H-203 | Hickory Commons Apartments | 3000 | 5620 | 3030 | 30 | Too close to call | 5000 | 2000 | Meets the need | 13.1305 | 32.6824 | H-131 |
| 3 | H-103 | St. Brendan Parish Hall | 1000 | 2110 | 1330 | 330 | Meets the need | 1330 | 330 | Meets the need | 14.7891 | 14.4645 | H-131 |
| 4 | H-106 | Ledge Rd Dental / offices | 1000 | 1940 | 1320 | 320 | Meets the need | 1310 | 310 | Meets the need | 37.2446 | 35.4253 | H-131 |
| 5 | H-131 | Ledge Crest Ct dwellings | 500 | 1070 | 780 | 280 | Meets the need | 760 | 260 | Meets the need | 40.2798 | 40.2836 | H-212 |
| 6 | H-304 | Depot St commercial block | 1750 | 2920 | 1370 | -380 | Short | 1370 | -380 | Short | 4.1772 | 5.8279 | H-441 |
| 7 | H-403 | Mill St storage (former cannery) | 1000 | 1470 | 870 | -130 | Short | 870 | -130 | Short | 5.8154 | 5.6149 | H-431 |
| 8 | H-502 | Wequiock Valley Cheese, Plant 2 | 1000 | 1800 | 1440 | 440 | Meets the need | 1460 | 460 | Meets the need | 36.1505 | 36.1478 | H-605 |
| 9 | H-505 | Bittersweet Ln dwellings | 1000 | 1650 | 1280 | 280 | Meets the need | 1290 | 290 | Meets the need | 33.9509 | 33.9247 | H-605 |
| 10 | H-209 | Escarpment Terrace Assisted Living | 2500 | 3030 | 2740 | 240 | Meets the need | 2750 | 250 | Meets the need | 14.7412 | 14.7996 | H-212 |
| "Valve open" means V-124 and V-127 both fully open and nothing else changed. It is a model forecast, not a measurement. Retest after the work. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Figures are rounded to 10 gpm. Likely error about 5% today. With the valve open, about 10% at sites 1 and 2 (the flow is nearly three times anything tested) and about 5% elsewhere. See sheet 6. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Too close to call" = within 3% of the need. The apartments (site 2) are there today: 3,030 against 3,000, and 3,000 even if measured at the hydrant outlet rather than the ground. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| These are what the main can supply near the hydrant, as in the 2019 report. One hydrant cannot pass 3,500 or 5,500 gpm. The engines would need to lay in to several. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns L to N go beyond the 2019 method, which looks only at the hydrant being flowed. They show the lowest pressure anywhere else while the Chief's needed flow is drawn. A negative figure means the flow cannot be had. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site 10: the assisted living home gets its 2,500, but the top of Overlook Ln (H-212) falls to about 15 psi while it does. Keeping H-212 at 20 psi limits site 10 to about 2,200 gpm. The valve makes no difference there. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sites 2 and 3: Ledge Crest Ct (H-131) falls to about 13 to 15 psi today at the needed flow. With the valve open that clears for site 2 but not for site 3. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Maximum day: 1.135 million gallons on July 17, 2025 = 788 gpm, pumped (sheet 7). November 12, 2025 (1.133) was the main break and is not a demand. 780 gpm with tank change taken out; the difference is under 10 gpm at every site. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Node elevations are ground, as in 2019. Using surveyed outlet elevations lowers every figure by 2% or less. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Today, at the school's 2,710 gpm, the model has PU-1 at about 1,800 gpm. The 2017 pump test stopped at 1,500 and the tests reached 1,476, so the curve is extended there. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| School (H-205): both pumps, and how long the water lasts |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Case | Chief needs | One pump | Both pumps | Both less need |   |   |   |   |   |   |   |
|   |   | Today | 3500 | 2710 | 3300 | -200 |   |   |   |   |   |   |   |
|   |   | Valve open | 3500 | 5530 | 6210 | 2710 |   |   |   |   |   |   |   |
|   |   | Minutes until tank is empty at 3,500 gpm, valve open |   | 130 | 170 |   |   |   |   |   |   |   |   |
|   |   | Starts from 24.0 ft on the maximum day. Rating bureaus commonly look for three hours (180 minutes) at 3,000 to 3,500 gpm; the Chief's list does not give a duration. Confirm with the bureau. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 5 Options**

| What else was tried |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Same set-up as sheet 4. Model output, rounded to 10 gpm. |   |   |   |   |   |   |   |   |   |   |   |
| Case | H-205 | H-203 | H-103 | H-106 | H-131 | H-304 | H-403 | H-502 | H-505 | H-209 | Note |
| Chief needs | 3500 | 3000 | 1000 | 1000 | 500 | 1750 | 1000 | 1000 | 1000 | 2500 |   |
| Today, one pump | 2710 | 3030 | 1330 | 1320 | 780 | 1370 | 870 | 1440 | 1280 | 2740 | Sheet 4 |
| Today, both pumps | 3300 | 3870 | 1410 | 1380 | 870 | 1450 | 920 | 1550 | 1390 | 2760 | School still about 200 short |
| Today + Ledge Rd 12-in. from Station Rd to Tower Dr | 2940 | 3370 | 2900 | 2750 | 1240 | 1460 | 890 | 1460 | 1300 | 2750 | School still short after \$2.9 million |
| Valve open, one pump | 5530 | 5000 | 1330 | 1310 | 760 | 1370 | 870 | 1460 | 1290 | 2750 | Sheet 4 |
| Valve open, both pumps | 6210 | 5870 | 1380 | 1350 | 820 | 1420 | 900 | 1520 | 1350 | 2760 |   |
| Valve open + Ledge Rd 12-in. | 5770 | 5340 | 3030 | 2830 | 1240 | 1470 | 880 | 1470 | 1310 | 2750 | Adds about 240 at the school, where there is already plenty |
| Valve open + connect the mains at Church St | 5690 | 5040 | 1450 | 1380 | 830 | 1980 | 950 | 1490 | 1330 | 2750 | Clears Depot St; Mill St 50 short |
| Valve still shut + connect the mains at Church St | 2940 | 3220 | 1420 | 1380 | 830 | 1830 | 950 | 1450 | 1300 | 2740 | For comparison |
| Valve open + Church St + 8-in. on Mill St, Vine to Church (1,218 ft) | 5690 | 5040 | 1450 | 1380 | 830 | 1980 | 1290 | 1490 | 1330 | 2750 | All ten sites meet the need |
| Valve open + Church St + 8-in. on Vine St, Depot to Mill (1,015 ft) | 5690 | 5040 | 1450 | 1380 | 830 | 1980 | 1240 | 1490 | 1330 | 2750 | All ten sites meet the need |
| Valve open + 8-in. on Mill St, Vine to Church only | 5530 | 5000 | 1330 | 1310 | 760 | 1370 | 1110 | 1460 | 1300 | 2750 | Clears Mill St, not Depot St |
| Valve open + 8-in. on all of Depot St (5,480 ft) | 5540 | 5030 | 1360 | 1330 | 770 | 1900 | 960 | 1500 | 1330 | 2750 | Clears Depot St, not Mill St |
| Valve open + 8-in. on all of Depot St and Mill St (9,438 ft) | 5540 | 5030 | 1360 | 1330 | 770 | 1980 | 1520 | 1630 | 1490 | 2750 | Clears both; far more pipe |
| V-124 or V-127 fully shut | 1880 | 2190 | 1310 | 1350 | 810 | 1350 | 890 | 1380 | 1250 | 2740 | If the valve were closed the rest of the way |
| Red = below the Chief's number. |   |   |   |   |   |   |   |   |   |   |   |
| Connection at Church St: the 8-in. main and the 12-in. main cross there 18 in. apart with no connection (1988 record drawing, sheet 5). Modeled as 20 ft of 8-in. pipe with fittings. Not priced. |   |   |   |   |   |   |   |   |   |   |   |
| New pipe modeled at C = 130. The choice between Mill St and Vine St is open; either works. |   |   |   |   |   |   |   |   |   |   |   |
| Rough cost of one block |   |   |   |   |   |   |   |   |   |   |   |
| Item | Feet | \$ per foot | Cost, \$ |   |   |   |   |   |   |   |   |
| Ledge Rd in the draft plan | 8600 | 340 | 2924000 |   |   |   |   |   |   |   |   |
| Mill St, Vine to Church, at the same unit price | 1218 | 340 | 414120 |   |   |   |   |   |   |   |   |
| Vine St, Depot to Mill, at the same unit price | 1015 | 340 | 345100 |   |   |   |   |   |   |   |   |
| The unit price is the draft plan's, for 12-in. pipe. 8-in. should cost less. For scale only, not an estimate. The model has Ledge Rd at 8,728 ft against 8,600 in the draft plan. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 6 Calibration**

| How the model was fitted, and how firm the answer is |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| A. What was adjusted |   |   |   |   |   |   |
| Item | 2019 | Best fit | Plus or minus | Used in the file | Why it is believable |   |
| Cast iron 6-in., 1938-41: C | 100 | 65.83 | 0.6583 | 65 | Feb 2026 work order found the Depot St pipe down to about 4-1/2 in. of opening |   |
| Cast iron 8-in., 1956: C | 100 | 63.94 | 0.7673 | 65 | Unlined, 70 years old |   |
| Ductile iron 12-in., 1988: C | 130 | 119.81 | 0.9585 | 120 |   |   |
| Ductile iron 6- and 8-in.: C | 130 | 129.57 | 3.1097 | 130 | No change |   |
| PVC: C | 150 | 132.65 | 4.6428 | 135 | Carries fittings and hydrant leads the model leaves out |   |
| Loss at V-124/V-127: K (open valve is 0.2) | 0 | 1200.64 | 21.6115 | 1200 | A valve open roughly one to three turns of 38, estimated from the size of the loss |   |
| Church St joined to the 12-in. main | Yes |   |   | No | 1988 drawing, no valves logged there, and H-204 stood 10 ft of head above H-304 on April 22 (FF-08). Joined mains could not do that. |   |
| Plus or minus is one standard error. Pump curve was not adjusted: the log and SCADA fall on the 2017 curve before and after November 12, so the pumps are sound. |   |   |   |   |   |   |
| B. Where is the restriction? One extra loss tried in each place, everything else refitted |   |   |   |   |   |   |
| Place | Misfit (sum of squares) | Typical miss, psi |   |   |   |   |
| None | 1909.5 | 4.7965 |   |   |   |   |
| Kettle Ridge Rd, Lilac to Vine (V-119, V-123) | 1755.3 | 4.5987 |   |   |   |   |
| Kettle Ridge Rd, Vine to Church (V-122) | 1639.3 | 4.4442 |   |   |   |   |
| Kettle Ridge Rd, Church to Front (V-125) | 1729.6 | 4.5649 |   |   |   |   |
| Kettle Ridge Rd, Front to School Ave (V-124, V-127) | 11.9493 | 0.3794 |   |   |   |   |
| Kettle Ridge Rd, School Ave to Tower Dr (V-126, V-131) | 152.2 | 1.3542 |   |   |   |   |
| Tank lead | 1486.3 | 4.2317 |   |   |   |   |
| Front to School Ave, fully shut | 1204.8 | 3.8099 |   |   |   |   |
| Front to School Ave, with Church St still joined as in 2019 | 230.855 | 1.6677 |   |   |   |   |
| Only one place fits. The tests cannot say which of V-124 and V-127 it is, because no gauge was set between them. H-904 is between them (sheet 9). A blockage in the repaired stretch itself would look the same, but is much less likely. |   |   |   |   |   |   |
| V-119 (Lilac St) stopped at 19 turns last September. The tests show almost no loss there. The most that could hide is K = 10, which costs the school under 60 gpm. |   |   |   |   |   |   |
| C. Leave one test out and refit: does the answer move? |   |   |   |   |   |   |
| Left out | Valve loss K | School today | School, both pumps today | School, valve open | Depot St H-304, valve open | Mill St H-403, valve open |
| None (all tests) | 1201 | 2707 | 3294 | 5519 | 1374 | 875 |
| FF-01 | 1247 | 2694 | 3282 | 5527 | 1371 | 869 |
| FF-02 | 1204 | 2707 | 3294 | 5520 | 1374 | 875 |
| FF-03 | 1190 | 2705 | 3288 | 5493 | 1373 | 875 |
| FF-04 | 1173 | 2718 | 3311 | 5532 | 1369 | 888 |
| FF-05 | 1197 | 2709 | 3297 | 5522 | 1374 | 875 |
| FF-06 | 1211 | 2707 | 3294 | 5523 | 1380 | 882 |
| FF-07 | 1200 | 2708 | 3290 | 5511 | 1380 | 868 |
| FF-08 | 1190 | 2708 | 3293 | 5507 | 1374 | 875 |
| FF-09 | 1194 | 2713 | 3303 | 5535 | 1373 | 875 |
| FF-10 | 1202 | 2705 | 3289 | 5507 | 1373 | 879 |
| FF-11 | 1206 | 2703 | 3287 | 5505 | 1373 | 875 |
| FF-12 | 1198 | 2711 | 3299 | 5529 | 1374 | 875 |
| Lowest | 1173 | 2694 | 3282 | 5493 | 1369 | 868 |
| Highest | 1247 | 2718 | 3311 | 5535 | 1380 | 888 |
| These use best-fit values before rounding, so they differ from sheet 4 by 10 gpm or so. In every case: school short today with one pump and with two, and over 3,500 with the valve open. |   |   |   |   |   |   |
| D. School fire flow against how far the valve is open |   |   |   |   |   |   |
| Valve loss K | School, gpm |   |   |   |   |   |
| 0.2 | 5530 |   |   |   |   |   |
| 5 | 5390 |   |   |   |   |   |
| 20 | 5040 |   |   |   |   |   |
| 50 | 4580 |   |   |   |   |   |
| 100 | 4130 |   |   |   |   |   |
| 200 | 3660 |   |   |   |   |   |
| 260 | 3490 |   |   |   |   |   |
| 400 | 3230 |   |   |   |   |   |
| 800 | 2880 |   |   |   |   |   |
| 1200 | 2710 |   |   |   |   |   |
| 2000 | 2530 |   |   |   |   |   |
| The school clears 3,500 once the loss is below about K = 250. |   |   |   |   |   |   |
| E. Checks on the method |   |   |   |   |   |   |
| Hydrant (2019 report, Table 6-1) | 2019 report | Recomputed here |   |   |   |   |
| H-205 | 6330 | 6334 |   |   |   |   |
| H-203 | 5620 | 5623 |   |   |   |   |

… (13 more rows in the original file)

**Sheet: 7 Station log**

| What the pump station log shows |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Monthly figures are formulas on sheet 8. |   |   |   |   |   |   |
| Month | Flow while running, gpm | Discharge, psi | Days of 2 pumps | Average use, gpm | Highest day, gpm | kWh per MG |
| 2025-01-01 | 1095.58 | 93.2258 | 0 | 381.832 | 421.528 | 641.126 |
| 2025-02-01 | 1091.53 | 93.2857 | 0 | 389.509 | 434.028 | 641.261 |
| 2025-03-01 | 1096.72 | 93.1774 | 0 | 386.358 | 440.278 | 638.894 |
| 2025-04-01 | 1100.67 | 93.3433 | 0 | 387.222 | 415.972 | 639.287 |
| 2025-05-01 | 1098.34 | 93.0968 | 0 | 436.089 | 622.222 | 637.027 |
| 2025-06-01 | 1104.7 | 92.94 | 0 | 482.384 | 547.222 | 629.877 |
| 2025-07-01 | 1116.63 | 92.4484 | 0 | 568.369 | 788.194 | 621.118 |
| 2025-08-01 | 1103.69 | 92.9 | 0 | 477.375 | 540.278 | 630.924 |
| 2025-09-01 | 1098.96 | 93.2133 | 0 | 410.278 | 447.222 | 637.497 |
| 2025-10-01 | 1093.57 | 93.1742 | 0 | 389.068 | 442.361 | 642.734 |
| 2025-11-01 | 1012.99 | 95.9533 | 0 | 400.833 | 786.806 | 666.262 |
| 2025-12-01 | 956.181 | 97.6968 | 0 | 385.685 | 439.583 | 691.119 |
| 2026-01-01 | 953.296 | 97.7194 | 0 | 386.828 | 424.306 | 692.553 |
| 2026-02-01 | 957.812 | 97.7786 | 0 | 387.401 | 514.583 | 689.693 |
| 2026-03-01 | 958.545 | 97.8903 | 0 | 380.712 | 433.333 | 689.203 |
| 2026-04-01 | 958.776 | 97.6833 | 0 | 388.704 | 425.694 | 689.495 |
| May 2025 includes spring flushing. November 2025 includes the main break. |   |   |   |   |   |   |
| Maximum day |   |   |   |   |   |   |
| July 17, 2025 | 788.194 | gpm. Used on sheet 4. |   |   |   |   |
| Nov 12, 2025 | 786.806 | gpm. Main break, not used. |   |   |   |   |
| 2025 average | 424.92 | gpm. Base demand in the new model file. |   |   |   |   |
| Before and after the November 12 repair |   |   |   |   |   |   |
| Period | Flow while running, gpm | Discharge, psi | kWh per MG |   |   |   |
| To Nov 11 | 1100.76 | 93.0784 | 635.202 |   |   |   |
| From Nov 13 | 956.875 | 97.7692 | 690.361 |   |   |   |
| PU-1 and PU-2 both show the same drop across that date, so it is not pump wear. Less flow at more pressure means something downstream closed. |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: 8 Daily log data**

| Daily station log, January 2025 to April 2026, with flow and demand worked out |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to I are the log as received. J to L are formulas. |   |   |   |   |   |   |   |   |   |   |   |
| Date | Pumped, MG | PU-1 hours | PU-2 hours | Discharge while running, psi | Suction, psi | Station kWh | Tank at midnight, ft | Remarks | Flow while running, gpm | Pumped, gpm over the day | Used, gpm (tank change out) |
| 2025-01-01 | 0.562 | 8.6 | 0 | 92.7 | 34.1 | 361 | 26.94 |   | 1089.15 | 390.278 | 388.34 |
| 2025-01-02 | 0.522 | 7.9 | 0 | 93.1 | 35.2 | 336 | 27.13 |   | 1101.27 | 362.5 | 380.655 |
| 2025-01-03 | 0.518 | 7.9 | 0 | 92.2 | 34.4 | 335 | 25.35 |   | 1092.83 | 359.722 | 361.558 |
| 2025-01-04 | 0.592 | 9 | 0 | 93.3 | 34.2 | 378 | 25.17 |   | 1096.3 | 411.111 | 385.409 |
| 2025-01-05 | 0.56 | 8.6 | 0 | 92.5 | 34.5 | 358 | 27.69 |   | 1085.27 | 388.889 | 395.824 |
| 2025-01-06 | 0.543 | 0 | 8.3 | 93.3 | 34.3 | 352 | 27.01 |   | 1090.36 | 377.083 | 371.576 |
| 2025-01-07 | 0.525 | 0 | 8 | 94 | 34.4 | 337 | 27.55 |   | 1093.75 | 364.583 | 384.472 |
| 2025-01-08 | 0.551 | 0 | 8.5 | 93.5 | 34 | 357 | 25.6 |   | 1080.39 | 382.639 | 370.4 |
| 2025-01-09 | 0.549 | 0 | 8.4 | 94.2 | 34.4 | 353 | 26.8 |   | 1089.29 | 381.25 | 381.352 |
| 2025-01-10 | 0.577 | 0 | 8.7 | 93 | 34.7 | 369 | 26.79 |   | 1105.36 | 400.694 | 410.486 |
| 2025-01-11 | 0.536 | 0 | 8.1 | 93.5 | 35 | 341 | 25.83 |   | 1102.88 | 372.222 | 386.399 |
| 2025-01-12 | 0.543 | 0 | 8.1 | 93.1 | 35.8 | 348 | 24.44 |   | 1117.28 | 377.083 | 377.899 |
| 2025-01-13 | 0.582 | 8.9 | 0 | 93.3 | 34.6 | 370 | 24.36 |   | 1089.89 | 404.167 | 380.3 |
| 2025-01-14 | 0.541 | 8.2 | 0 | 92.9 | 34.7 | 347 | 26.7 |   | 1099.59 | 375.694 | 368.759 |
| 2025-01-15 | 0.516 | 7.9 | 0 | 93.4 | 33.7 | 335 | 27.38 |   | 1088.61 | 358.333 | 371.185 |
| 2025-01-16 | 0.57 | 8.7 | 0 | 93.2 | 34.4 | 364 | 26.12 |   | 1091.95 | 395.833 | 382.37 |
| 2025-01-17 | 0.542 | 8.3 | 0 | 92.8 | 34.1 | 350 | 27.44 |   | 1088.35 | 376.389 | 389.342 |
| 2025-01-18 | 0.589 | 9.1 | 0 | 93.2 | 34 | 381 | 26.17 |   | 1078.75 | 409.028 | 414.229 |
| 2025-01-19 | 0.592 | 8.9 | 0 | 92.6 | 34.5 | 375 | 25.66 |   | 1108.61 | 411.111 | 408.969 |
| 2025-01-20 | 0.528 | 0 | 8 | 93.8 | 35.3 | 338 | 25.87 |   | 1100 | 366.667 | 369.93 |
| 2025-01-21 | 0.511 | 0 | 7.9 | 93.6 | 34.5 | 333 | 25.55 |   | 1078.06 | 354.861 | 365.06 |
| 2025-01-22 | 0.56 | 0 | 8.6 | 92.6 | 33.8 | 360 | 24.55 |   | 1085.27 | 388.889 | 387.155 |
| 2025-01-23 | 0.562 | 0 | 8.6 | 92.9 | 34.4 | 362 | 24.72 |   | 1089.15 | 390.278 | 387.728 |
| 2025-01-24 | 0.533 | 0 | 8 | 94.2 | 35.1 | 338 | 24.97 |   | 1110.42 | 370.139 | 360.755 |
| 2025-01-25 | 0.582 | 0 | 8.8 | 93.2 | 34.5 | 371 | 25.89 |   | 1102.27 | 404.167 | 386.216 |
| 2025-01-26 | 0.544 | 0 | 8.4 | 93.2 | 34 | 351 | 27.65 |   | 1079.37 | 377.778 | 383.795 |
| 2025-01-27 | 0.586 | 8.8 | 0 | 93.3 | 35.2 | 371 | 27.06 |   | 1109.85 | 406.944 | 402.763 |
| 2025-01-28 | 0.489 | 7.4 | 0 | 93.7 | 35.1 | 314 | 27.47 |   | 1101.35 | 339.583 | 366.815 |
| 2025-01-29 | 0.509 | 7.8 | 0 | 93.2 | 34.5 | 329 | 24.8 |   | 1087.61 | 353.472 | 356.634 |
| 2025-01-30 | 0.607 | 9 | 0 | 93.3 | 35.7 | 383 | 24.49 |   | 1124.07 | 421.528 | 401.231 |
| 2025-01-31 | 0.524 | 7.9 | 0 | 93.2 | 34.8 | 331 | 26.48 |   | 1105.49 | 363.889 | 367.867 |
| 2025-02-01 | 0.594 | 9 | 0 | 92.7 | 34.4 | 378 | 26.09 |   | 1100 | 412.5 | 415.152 |
| 2025-02-02 | 0.592 | 9 | 0 | 93.3 | 34.5 | 376 | 25.83 |   | 1096.3 | 411.111 | 407.031 |
| 2025-02-03 | 0.564 | 0 | 8.5 | 93.4 | 35.4 | 359 | 26.23 |   | 1105.88 | 391.667 | 382.385 |
| 2025-02-04 | 0.515 | 0 | 7.8 | 94.1 | 35.2 | 329 | 27.14 |   | 1100.43 | 357.639 | 381.607 |
| 2025-02-05 | 0.584 | 0 | 8.9 | 92.8 | 33.8 | 374 | 24.79 |   | 1093.63 | 405.556 | 384.953 |
| 2025-02-06 | 0.572 | 0 | 8.7 | 93.4 | 34 | 370 | 26.81 |   | 1095.79 | 397.222 | 389.471 |
| 2025-02-07 | 0.511 | 0 | 7.9 | 93.9 | 33.7 | 334 | 27.57 |   | 1078.06 | 354.861 | 369.956 |
| 2025-02-08 | 0.534 | 0 | 8.2 | 92.9 | 34.2 | 342 | 26.09 |   | 1085.37 | 370.833 | 380.523 |
| 2025-02-09 | 0.625 | 0 | 9.4 | 93 | 35 | 402 | 25.14 |   | 1108.16 | 434.028 | 409.243 |
| 2025-02-10 | 0.505 | 7.7 | 0 | 93.2 | 34.5 | 324 | 27.57 |   | 1093.07 | 350.694 | 384.046 |
| 2025-02-11 | 0.558 | 8.5 | 0 | 93.3 | 34.2 | 358 | 24.3 |   | 1094.12 | 387.5 | 384.338 |
| 2025-02-12 | 0.595 | 9.1 | 0 | 93.4 | 34.3 | 380 | 24.61 |   | 1089.74 | 413.194 | 393.816 |
| 2025-02-13 | 0.561 | 8.6 | 0 | 93.3 | 34 | 358 | 26.51 |   | 1087.21 | 389.583 | 381.118 |
| 2025-02-14 | 0.532 | 8.1 | 0 | 93.3 | 34.8 | 341 | 27.34 |   | 1094.65 | 369.444 | 386.171 |
| 2025-02-15 | 0.594 | 9.1 | 0 | 93.6 | 34.3 | 375 | 25.7 |   | 1087.91 | 412.5 | 393.019 |
| 2025-02-16 | 0.57 | 8.7 | 0 | 93.2 | 34.2 | 362 | 27.61 |   | 1091.95 | 395.833 | 429.185 |
| 2025-02-17 | 0.578 | 0 | 8.8 | 93.3 | 34.5 | 369 | 24.34 |   | 1094.7 | 401.389 | 385.988 |
| 2025-02-18 | 0.58 | 0 | 8.9 | 93 | 34.5 | 377 | 25.85 |   | 1086.14 | 402.778 | 394.924 |
| 2025-02-19 | 0.523 | 0 | 7.9 | 93.3 | 34.7 | 333 | 26.62 |   | 1103.38 | 363.194 | 379.513 |
| 2025-02-20 | 0.591 | 0 | 9.1 | 93.3 | 33.5 | 379 | 25.02 |   | 1082.42 | 410.417 | 391.242 |
| 2025-02-21 | 0.569 | 0 | 8.7 | 93.9 | 34.4 | 363 | 26.9 |   | 1090.04 | 395.139 | 389.937 |
| 2025-02-22 | 0.58 | 0 | 8.8 | 93.5 | 34.8 | 369 | 27.41 |   | 1098.48 | 402.778 | 413.283 |
| 2025-02-23 | 0.53 | 0 | 8.1 | 93.2 | 34.1 | 343 | 26.38 |   | 1090.54 | 368.056 | 381.519 |
| 2025-02-24 | 0.553 | 8.7 | 0 | 92.7 | 33.1 | 362 | 25.06 |   | 1059.39 | 384.028 | 386.782 |
| 2025-02-25 | 0.544 | 8.4 | 0 | 93.1 | 34.1 | 351 | 24.79 |   | 1079.37 | 377.778 | 381.45 |
| 2025-02-26 | 0.564 | 8.6 | 0 | 92.8 | 34.4 | 361 | 24.43 |   | 1093.02 | 391.667 | 383.303 |

… (428 more rows in the original file)

**Sheet: 9 Crew check**

| What the crew should do and read |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Predicted gauge readings are at the surveyed outlet elevations. Allow 1 to 2 psi either way. |   |   |   |   |   |   |
| A. Gauges with no hydrant flowing, one pump running, tank near 26 ft |   |   |   |   |   |   |
| Reading | Today, if V-124 is the one | Today, if V-127 is the one | After, both open | What it tells you |   |   |
| H-204, psi | 81.5 | 81.4 | 75.2 | Should fall by about 6. Lower is right: water is no longer backed up behind the valve |   |   |
| H-205 at the school, psi | 79.4 | 79.3 | 72.6 | Should fall by about 7 |   |   |
| H-904, between the two valves, psi (elevation not surveyed) | 70.4 | 78.1 | 71.1 | Read this first. About 70 = V-124 is nearly shut. About 78 = V-127 is nearly shut |   |   |
| H-206, psi | 68.8 | 68.8 | 69.2 | Should hardly move |   |   |
| Station discharge, psi | 97.3 | 97.3 | 93.1 | Should fall by about 4 |   |   |
| Station flow, gpm | 973.5 | 974.8 | 1101.9 | Should rise by about 130 |   |   |
| Read with a pump running. With the pumps off, these readings change by less than 2 psi and prove nothing. |   |   |   |   |   |   |
| B. Repeat of test FF-08: two 2-1/2 in. ports at H-205, gauge on H-204, one pump running |   |   |   |   |   |   |
| Reading | April 22, field | Model, same test | After, tank 24.5 ft | After, tank 26.0 ft | After, tank 27.5 ft | Pass if |
| H-204 before flowing, psi | 81.5 | 81.1 | 74.6 | 75.2 | 75.7 |   |
| H-204 while flowing, psi | 58.5 | 58 | 68.4 | 69 | 69.5 | 65 or higher |
| Pitot at each port, psi | 28 | 28 | 34.2 | 34.5 | 34.7 | 32 or higher |
| Flow, gpm | 1776 | 1776 | 1962.4 | 1970.5 | 1978.4 | 1,900 or more |
| H-304 while flowing, psi | 67.5 | 67.5 | 71.6 | 72.1 | 72.7 |   |
| Drop at H-204, psi | 23 | 23.1 | 6.2 | 6.2 | 6.2 | Under 10. This is the number to watch |
| C. Order of work |   |   |   |   |   |   |
| 1.  Give notice of brown water to the school, the cheese plant and nearby homes. Tell the Chief. Pick a time with one pump running and the tank between 24.5 and 27.5 ft. |   |   |   |   |   |   |
| 2.  Set gauges on H-205, H-904 and H-206. Do not use gauge G-3. Write down the readings, the station flow and the discharge pressure. |   |   |   |   |   |   |
| 3.  Open V-124, then V-127, slowly, counting turns. Both open left. Full travel is 38 turns at V-124 and 39 at V-127. Expect one to take close to its full count and the other to move little or not at all. |   |   |   |   |   |   |
| 4.  If a valve will not turn, stop. Do not force it. The Mill St valve nut slipped that way last June. |   |   |   |   |   |   |
| 5.  Flush at H-904 and H-205 until clear. Take the second set of readings and compare with table A. |   |   |   |   |   |   |
| 6.  Repeat FF-08 and compare with table B. |   |   |   |   |   |   |
| 7.  Write the turns and the date in the valve log the same day. Send the readings back so the model and the Chief's table can be confirmed. |   |   |   |   |   |   |
| 8.  Then find out why V-119 at Lilac St stops at 19 turns of about 38. |   |   |   |   |   |   |
| D. If the readings do not change |   |   |   |   |   |   |
| Both valves already fully open and nothing moves: the blockage is in the 1,520 ft between Front St and School Ave, most likely at the November repair. Excavate there before spending anything elsewhere. |   |   |   |   |   |   |

**Sheet: 10 Records and assumptions**

| Records that need correcting, and what was assumed |   |   |
|---|---|---|
| Record | What was found | What was done / what to do |
| SCADA clock | Runs one hour behind the field clock (standard time). All twelve tests show up in SCADA exactly one hour early. | Shifted one hour. Read unshifted, six of the twelve tests would carry the wrong pump status (FF-01, 03, 04, 06, 09, 12). Set the server to local time. |
| Valve log: V-124 and V-127 | Both were worked on November 12, 2025 (WO 25-0702). The log still shows September 11, 2024 as the last cycle. The work order gives no turns for either, and "Valve log updated" is blank. | Treated as the likely restriction. Log the turns when opened. |
| All four repair work orders | "Valve log updated" is blank on every one. | Add turns out and turns back to the form, and do not close the order without them. |
| V-119, Kettle Ridge Rd / Lilac St | Stopped hard at 19 turns on September 16, 2025; other 12-in. valves run 37 to 39. | Tests show little or no loss. Inspect after the main job. |
| V-109, V-111, V-142, V-147, V-152 | Also worked in the past year. V-109 cycled August 27; V-111, V-142 and V-147 have turn counts on the work orders; V-152 was replaced July 22. | No loss shows at any of them. No action. |
| GIS and 2019 model: Church St | Both draw the 8-in. Church St main joining the 12-in. main. The 1988 record drawing shows them crossing with no connection. | Corrected in the model. Correct the GIS. The 2019 fire flows on Depot St, Mill St and Ledge Rd were too high because of it. |
| Gauge G-3 | Reads about 5 psi high. | Corrected. Recalibrate or replace. |
| Test FF-09 | The gauge at H-571 is on a dead end south of the tank and did not move. It says nothing about the mains east of the tank. | Flow used, gauge used for level only. Site 10 rests on FF-10 alone. Leaving FF-10 out gives 2,550 instead of 2,750. |
| Test FF-12 | The gauge was on the flowing hydrant. | Static used, flowing pressure left out. It reads about 3 psi under the model, as expected for loss in the hydrant. |
| 2019 model file | Patterns are on, so the file opens at the midnight demand factor (0.54), not average day. Table 6-1 was run with them off. | Set flat in the new file. |
| Both pumps together | No day in the log, and no hour in SCADA, has both running. | Two-pump figures are from the pump curve only. Whether the controls, power and authority supply allow it is not known. |
| Assumed: demand | 2025 average day (425 gpm) and maximum day (788 gpm) spread the way 2018 billing was. Cheese plant scaled with the rest. No newer billing was supplied. | Update when billing is available. Sites 6, 7 and 8 are nearest the plant. |
| Assumed: authority grade | 735 ft for all fire flow runs, as in 2019. The three test days averaged 735 ft. | None. |
| Assumed: opened valve | K = 0.2 for a fully open 12-in. gate valve. | None. |

## KRSD\_water\_model\_2026-05\_recalibrated.inp

[Open the file](output/KRSD_water_model_2026-05_recalibrated.inp) · INP file, 15 KB

```
[TITLE]
Kettle Ridge Sanitary District No. 1 - distribution system model
May 2026 recalibration to April 21-23, 2026 hydrant tests. Steady state, 2025 average day.
Based on 2019 update (W. Nguyen 3/8/2019). System as it stands today: see notes below.

;---------------------------------------------------------------------------
; HOW THIS FILE IS SET
;  As delivered: 2025 average day (425 gpm), PU-1 on, PU-2 off, tank 26.0 ft, authority grade 735 ft.
;  Opens and solves steady-state as it stands. Demand multipliers are flat (see [PATTERNS]).
; FIRE FLOW RUNS (2025 maximum day, 788 gpm, July 17, 2025; report 2019 section 6 set-up)
;  1. OPTIONS  Demand Multiplier = 1.8549   2. Tank T1 InitLevel = 24.0   3. Load the hydrant node to 20 psi.
; SYSTEM WITH THE VALVES PUT RIGHT
;  Change the setting of valve V-124 from 1200 to 0.2. Nothing else changes.
; BOTH PUMPS
;  In [STATUS] change PU-2 to Open. (The station log shows no day with both run; untested in the field.)
; CHANGES FROM THE 2019 FILE
;  a. V-124 and V-127 (Kettle Ridge Rd, Front St to School Ave) added as throttle valves. V-124 carries the
;     whole measured loss, K = 1200. The tests cannot tell which of the two valves is nearly shut.
;  b. Church St 8-in. main no longer joins the 12-in. main at J204. Record drawing 88-2 sheet 5 shows it
;     crossing over with no connection, and the April 2026 tests agree. New node J204X is the crossing point.
;  c. Roughness C set from the April 2026 tests: cast iron 100 to 65; 12-in. ductile iron 130 to 120;
;     8-in. and 6-in. ductile iron stay 130; PVC 150 to 135.
;  d. Demands scaled 379 to 425 gpm, 2025 average day, same spread as 2019.
;  e. Junction demand patterns set to FLAT. The 2019 file applied the midnight factor (0.54) at time zero,
;     so it did not solve at average day as its title says. Former pattern is in each junction's comment.
;  Pump curve, pipe lengths, diameters, elevations, tank and authority grade are as in 2019.
;---------------------------------------------------------------------------

[JUNCTIONS]
;ID              	Elev        	Demand      	Pattern
 J200            	650         	0           	FLAT	;DOM
 J201            	661         	2.02        	FLAT	;DOM
 J202            	670         	2.58        	FLAT	;DOM
 J203            	677         	4.93        	FLAT	;DOM
 J204            	682         	4.04        	FLAT	;DOM
 J205            	687         	12.34       	FLAT	;DOM
 J206            	693         	3.48        	FLAT	;DOM
 J207            	700         	3.59        	FLAT	;DOM
 J208            	710         	2.36        	FLAT	;DOM
 J209            	734         	4.6         	FLAT	;DOM
 J210            	746         	2.13        	FLAT	;DOM
 J101            	670         	3.25        	FLAT	;DOM
 J102            	679         	3.81        	FLAT	;DOM
 J103            	688         	3.36        	FLAT	;DOM
 J104            	691         	4.04        	FLAT	;DOM
 J105            	696         	4.71        	FLAT	;DOM
 J106            	702         	5.5         	FLAT	;DOM
 J107            	709         	2.8         	FLAT	;DOM
 J302            	668         	4.26        	FLAT	;DOM
 J303            	675         	4.49        	FLAT	;DOM
 J304            	680         	2.92        	FLAT	;DOM
 J305            	684         	1.68        	FLAT	;DOM
 J306            	691         	5.61        	FLAT	;DOM
 J403            	676         	2.92        	FLAT	;DOM
 J404            	681         	2.92        	FLAT	;DOM
 J405            	686         	5.27        	FLAT	;DOM
 J406            	692         	4.04        	FLAT	;DOM
 J501            	665         	3.59        	FLAT	;DOM
 J502            	674         	98.69       	FLAT	;DAIRY
 J503            	681         	1.79        	FLAT	;DOM
 J504            	686         	4.49        	FLAT	;DOM
 J505            	691         	3.14        	FLAT	;DOM
 J506            	697         	2.02        	FLAT	;DOM
 J602            	679         	20.19       	FLAT	;DOM
 J603            	686         	5.5         	FLAT	;DOM
 J604            	691         	2.47        	FLAT	;DOM
 J605            	696         	4.26        	FLAT	;DOM
 J507            	704         	2.92        	FLAT	;DOM
 J130            	712         	4.71        	FLAT	;DOM
 J131            	746         	4.6         	FLAT	;DOM
 J132            	726         	2.58        	FLAT	;DOM
 J151            	696         	5.05        	FLAT	;DOM
 J161            	702         	4.37        	FLAT	;DOM
 J111            	670         	4.49        	FLAT	;DOM
 J431            	673         	5.05        	FLAT	;DOM
 J441            	683         	3.36        	FLAT	;DOM
 J511            	669         	4.71        	FLAT	;DOM
 J561            	701         	5.27        	FLAT	;DOM
 J571            	708         	2.13        	FLAT	;DOM
 J281            	715         	5.16        	FLAT	;DOM
 J291            	743         	3.25        	FLAT	;DOM
 J282            	706         	3.59        	FLAT	;DOM
 J283            	719         	2.24        	FLAT	;DOM
 J212            	757         	4.49        	FLAT	;DOM
 J901            	655         	2.8         	FLAT	;DOM
 J902            	665         	5.16        	FLAT	;DOM
 J903            	674         	2.8         	FLAT	;DOM
 J904            	689         	3.93        	FLAT	;DOM
 J905            	696         	3.25        	FLAT	;DOM
 J906            	704         	4.15        	FLAT	;DOM
 J907            	721         	2.47        	FLAT	;DOM
 J908            	745         	2.36        	FLAT	;DOM
 J909            	674         	4.71        	FLAT	;DOM
 J910            	684         	4.71        	FLAT	;DOM
 J911            	699         	3.93        	FLAT	;DOM
 J912            	705         	5.38        	FLAT	;DOM
 J913            	672         	2.47        	FLAT	;DOM
 J914            	687         	5.16        	FLAT	;DOM
 J915            	688         	2.36        	FLAT	;DOM
 J916            	670         	5.61        	FLAT	;DOM
 J917            	678         	4.15        	FLAT	;DOM
 J918            	694         	4.15        	FLAT	;DOM
 J919            	683         	5.61        	FLAT	;DOM
 J920            	665         	4.82        	FLAT	;DOM
 J921            	659         	4.82        	FLAT	;DOM
 J922            	687         	1.91        	FLAT	;DOM
 J923            	694         	3.14        	FLAT	;DOM
 J924            	705         	2.02        	FLAT	;DOM
 J925            	698         	2.47        	FLAT	;DOM
 J926            	677         	2.58        	FLAT	;DOM
 J927            	694         	5.16        	FLAT	;DOM
 J928            	727         	2.24        	FLAT	;DOM
 J929            	712         	2.92        	FLAT	;DOM
 SUC             	652         	0           	FLAT	;DOM
 DIS             	652         	0           	FLAT	;DOM
 J204X           	682         	0           	FLAT	;Church St 8-in. CI crossing over 12-in., not connected
 J205E           	687         	0           	FLAT	;east face of V-124
 J206W           	693         	0           	FLAT	;west face of V-127

[RESERVOIRS]
;ID	Head	Pattern
 R1	735		;Authority 24-in. trunk, avg HGL

[TANKS]
;ID	Elevation	InitLevel	MinLevel	MaxLevel	Diameter	MinVol	VolCurve
 T1	826	26	0	34	50	0		;Tower Dr tank, 0.50 MG

[PIPES]
;ID	Node1	Node2	Length	Diameter	Roughness	MinorLoss	Status
 P-100	J200	J901	863	12	120	0	Open	;DI 1988 Kettle Ridge Rd
 P-101	J901	J201	863	12	120	0	Open	;DI 1988 Kettle Ridge Rd
 P-102	J201	J902	863	12	120	0	Open	;DI 1988 Kettle Ridge Rd
 P-103	J902	J202	863	12	120	0	Open	;DI 1988 Kettle Ridge Rd
 P-104	J202	J903	761	12	120	0	Open	;DI 1988 Kettle Ridge Rd
 P-105	J903	J203	761	12	120	0	Open	;DI 1988 Kettle Ridge Rd
 P-106	J203	J204	1218	12	120	0	Open	;DI 1988 Kettle Ridge Rd
 P-107	J204	J205	1218	12	120	0	Open	;DI 1988 Kettle Ridge Rd
 P-108	J205E	J904	761	12	120	0	Open	;DI 1988 Kettle Ridge Rd
 P-109	J904	J206W	761	12	120	0	Open	;DI 1988 Kettle Ridge Rd
 P-110	J206	J905	761	12	120	0	Open	;DI 1988 Kettle Ridge Rd
 P-111	J905	J207	761	12	120	0	Open	;DI 1988 Kettle Ridge Rd
 P-112	J207	J906	710	12	120	0	Open	;DI 1988 Kettle Ridge Rd
 P-113	J906	J208	710	12	120	0	Open	;DI 1988 Kettle Ridge Rd
 P-114	J208	J907	761	8	135	0	Open	;PVC 2004 Kettle Ridge Rd
 P-115	J907	J209	761	8	135	0	Open	;PVC 2004 Kettle Ridge Rd
 P-116	J209	J908	761	8	135	0	Open	;PVC 2004 Kettle Ridge Rd
 P-117	J908	J210	761	8	135	0	Open	;PVC 2004 Kettle Ridge Rd
 P-118	J101	J909	863	8	65	0	Open	;CI 1956 Ledge Rd
 P-119	J909	J102	863	8	65	0	Open	;CI 1956 Ledge Rd
 P-120	J102	J910	761	8	65	0	Open	;CI 1956 Ledge Rd
 P-121	J910	J103	761	8	65	0	Open	;CI 1956 Ledge Rd
 P-122	J103	J104	1218	8	65	0	Open	;CI 1956 Ledge Rd
 P-123	J104	J105	1218	8	65	0	Open	;CI 1956 Ledge Rd
 P-124	J105	J911	761	8	65	0	Open	;CI 1956 Ledge Rd
 P-125	J911	J106	761	8	65	0	Open	;CI 1956 Ledge Rd
 P-126	J106	J912	761	8	65	0	Open	;CI 1956 Ledge Rd
 P-127	J912	J107	761	8	65	0	Open	;CI 1956 Ledge Rd
 P-128	J302	J913	761	6	65	0	Open	;CI 1938 Depot St
 P-129	J913	J303	761	6	65	0	Open	;CI 1938 Depot St
 P-130	J303	J304	1218	6	65	0	Open	;CI 1938 Depot St
 P-131	J304	J305	1218	6	65	0	Open	;CI 1938 Depot St
 P-132	J305	J914	761	6	65	0	Open	;CI 1938 Depot St
 P-133	J914	J306	761	6	65	0	Open	;CI 1938 Depot St
 P-134	J403	J404	1218	6	65	0	Open	;CI 1941 Mill St
 P-135	J404	J405	1218	6	65	0	Open	;CI 1941 Mill St
 P-136	J405	J915	761	6	65	0	Open	;CI 1941 Mill St
 P-137	J915	J406	761	6	65	0	Open	;CI 1941 Mill St
 P-138	J501	J916	863	8	135	0	Open	;PVC 2003 Bittersweet Ln
 P-139	J916	J502	863	8	135	0	Open	;PVC 2003 Bittersweet Ln
 P-140	J502	J917	761	8	135	0	Open	;PVC 2003 Bittersweet Ln
 P-141	J917	J503	761	8	135	0	Open	;PVC 2003 Bittersweet Ln
 P-142	J503	J504	1218	8	135	0	Open	;PVC 2003 Bittersweet Ln
 P-143	J504	J505	1218	8	135	0	Open	;PVC 2003 Bittersweet Ln
 P-144	J505	J918	761	8	135	0	Open	;PVC 2003 Bittersweet Ln
 P-145	J918	J506	761	8	135	0	Open	;PVC 2003 Bittersweet Ln
 P-146	J602	J919	761	8	135	0	Open	;PVC 2009 Quarry Park Dr
 P-147	J919	J603	761	8	135	0	Open	;PVC 2009 Quarry Park Dr
 P-148	J603	J604	1218	8	135	0	Open	;PVC 2009 Quarry Park Dr
 P-149	J604	J605	1218	8	135	0	Open	;PVC 2009 Quarry Park Dr
 P-150	J201	J920	1319	8	130	0	Open	;DI 1979 Station Rd
 P-151	J920	J101	1319	8	130	0	Open	;DI 1979 Station Rd
 P-152	J201	J921	1928	8	130	0	Open	;DI 1979 Station Rd
 P-153	J921	J501	1928	8	130	0	Open	;DI 1979 Station Rd
 P-154	J202	J302	1218	6	65	0	Open	;CI 1938 Lilac St
 P-155	J303	J403	1015	6	65	0	Open	;CI 1941 Vine St
 P-156	J104	J922	1319	8	65	0	Open	;CI 1956 Church St
 P-157	J922	J204X	1319	8	65	0	Open	;CI 1956 Church St
 P-158	J204X	J304	1218	8	65	0	Open	;CI 1956 Church St
 P-159	J304	J404	1015	6	65	0	Open	;CI 1941 Church St
 P-160	J305	J405	1015	6	65	0	Open	;CI 1941 Front St
 P-161	J206	J306	1218	6	65	0	Open	;CI 1938 School Ave
 P-162	J306	J406	1015	6	65	0	Open	;CI 1941 School Ave
 P-163	J406	J923	812	8	130	0	Open	;DI 1979 School Ave
 P-164	J923	J506	812	8	130	0	Open	;DI 1979 School Ave
 P-165	J207	J924	1319	8	130	0	Open	;DI 1979 Tower Dr
 P-166	J924	J107	1319	8	130	0	Open	;DI 1979 Tower Dr
 P-167	J207	J925	1928	8	130	0	Open	;DI 1979 Tower Dr
 P-168	J925	J507	1928	8	130	0	Open	;DI 1979 Tower Dr
 P-169	J502	J926	710	8	135	0	Open	;PVC 2009 Dairy Ct
 P-170	J926	J602	710	8	135	0	Open	;PVC 2009 Dairy Ct
 P-171	J505	J927	710	8	135	0	Open	;PVC 2009 Quarry Park Dr
 P-172	J927	J605	710	8	135	0	Open	;PVC 2009 Quarry Park Dr
 P-173	J103	J130	609	8	130	0	Open	;DI 1992 Ledge Crest Ct
 P-174	J130	J131	609	8	130	0	Open	;DI 1992 Ledge Crest Ct
 P-175	J131	J132	617	6	130	0	Open	;DI 1992 Ledge Crest Ct
 P-176	J105	J151	913	6	65	0	Open	;CI 1956 Orchard Ct
 P-177	J106	J161	1116	6	135	0	Open	;PVC 1998 Trillium Ct
 P-178	J101	J111	1218	6	130	0	Open	;DI 1979 Station Rd N
 P-179	J403	J431	1000	6	65	0	Open	;CI 1941 Cannery Ln
 P-180	J404	J441	761	6	65	0	Open	;CI 1941 Church St S
 P-181	J501	J511	1218	6	135	0	Open	;PVC 1999 Heron Ct
 P-182	J506	J561	1218	8	135	0	Open	;PVC 2003 Cattail Ct
 P-183	J507	J571	1015	6	135	0	Open	;PVC 2003 Sedge Ct
 P-184	J208	J281	1116	8	135	0	Open	;PVC 2004 Escarpment Way
 P-185	J209	J291	1116	8	135	0	Open	;PVC 2004 Juniper Ct
 P-186	J281	J928	761	8	135	0	Open	;PVC 2004 Dolomite Dr
 P-187	J928	J291	761	8	135	0	Open	;PVC 2004 Dolomite Dr
 P-188	J208	J282	1116	8	135	0	Open	;PVC 2004 Escarpment Way
 P-189	J282	J929	761	8	135	0	Open	;PVC 2004 Talus Trl
 P-190	J929	J283	761	8	135	0	Open	;PVC 2004 Talus Trl
 P-191	J283	J209	1116	8	135	0	Open	;PVC 2004 Juniper Ct
 P-192	J210	J212	1015	6	135	0	Open	;PVC 2004 Overlook Ln
 P-TANK	J207	T1	140	12	120	0	Open	;DI 1988 Tank lead
 P-STA	DIS	J200	60	12	120	0	Open	;DI 1988 Station discharge
 P-SUC	R1	SUC	300	16	120	0	Open	;DI 1988 Authority supply

[PUMPS]
;ID	Node1	Node2	Parameters
 PU-1	SUC	DIS	HEAD PC1	;
 PU-2	SUC	DIS	HEAD PC1	;

[VALVES]
;ID	Node1	Node2	Diameter	Type	Setting	MinorLoss
 V-124	J205	J205E	12	TCV	1200	0.2	;TODAY 1200 (V-124 and V-127 combined). PUT RIGHT 0.2
 V-127	J206W	J206	12	TCV	0.2	0.2	;open value; see V-124

[STATUS]
 PU-2	Closed

[CURVES]
;PUMP: 900 gpm @ 150 ft, station test 2017
 PC1	0	188
 PC1	900	150
 PC1	1500	100

[PATTERNS]
;steady state
 FLAT	1.0
;domestic
 DOM	0.54	0.50	0.48	0.50	0.61	0.94
 DOM	1.39	1.49	1.34	1.19	1.11	1.07
 DOM	1.09	1.04	0.99	1.01	1.11	1.29
 DOM	1.39	1.34	1.19	0.99	0.79	0.64
;two-shift plant
 DAIRY	0.4	0.4	0.4	0.6	1.2	1.4
 DAIRY	1.4	1.4	1.4	1.4	1.4	1.4
 DAIRY	1.3	1.3	1.3	1.3	1.2	1.1
 DAIRY	0.9	0.7	0.4	0.4	0.4	0.3

[CONTROLS]
 LINK PU-1 OPEN IF NODE T1 BELOW 24
 LINK PU-1 CLOSED IF NODE T1 ABOVE 28

[TIMES]
 Duration	0
 Hydraulic Timestep	1:00
 Pattern Timestep	1:00

[OPTIONS]
 Units	GPM
 Headloss	H-W
 Specific Gravity	1
 Viscosity	1
 Trials	100
 Accuracy	0.0001
 Unbalanced	Continue 10
 Demand Multiplier	1.0

[COORDINATES]
;Node	X-Coord	Y-Coord
 J200	0	6000
 J201	1700	6000
 J202	3400	6000
 J203	4900	6000
 J204	6100	6000
 J205	7300	6000
 J206	8800	6000
 J207	10300	6000
 J208	11700	6000
 J209	13200	6000
 J210	14700	6000
 J101	1700	8600
 J102	3400	8600
 J103	4900	8600
 J104	6100	8600
 J105	7300	8600
 J106	8800	8600
 J107	10300	8600
 J302	3400	4800
 J303	4900	4800
 J304	6100	4800
 J305	7300	4800
 J306	8800	4800
 J403	4900	3800
 J404	6100	3800
 J405	7300	3800
 J406	8800	3800
 J501	1700	2200
 J502	3400	2200
 J503	4900	2200
 J504	6100	2200
 J505	7300	2200
 J506	8800	2200
 J602	3400	800
 J603	4900	800
 J604	6100	800
 J605	7300	800
 J507	10300	2200
 J130	4900	9200
 J131	4900	9800
 J132	5500	9900
 J151	7300	9500
 J161	8800	9700
 J111	1700	9800
 J431	4000	3400
 J441	6100	3050
 J511	1700	1000
 J561	8800	1000
 J571	10300	1200
 J281	11700	7100
 J291	13200	7100
 J282	11700	4900
 J283	13200	4900
 J212	14700	7000
 J901	850	6000
 J902	2550	6000
 J903	4150	6000
 J904	8050	6000
 J905	9550	6000
 J906	11000	6000
 J907	12450	6000
 J908	13950	6000
 J909	2550	8600
 J910	4150	8600
 J911	8050	8600
 J912	9550	8600
 J913	4150	4800
 J914	8050	4800
 J915	8050	3800
 J916	2550	2200
 J917	4150	2200
 J918	8050	2200
 J919	4150	800
 J920	1700	7300
 J921	1700	4100
 J922	6100	7300
 J923	8800	3000
 J924	10300	7300
 J925	10300	4100
 J926	3400	1500
 J927	7300	1500
 J928	12450	7100
 J929	12450	4900
 SUC	-260	6000
 J204X	6100	6150
 J205E	7420	6000
 J206W	8680	6000
 DIS	-130	6000
 R1	-520	6000
 T1	10300	6260

[END]
```

## Memo\_school\_fire\_flow\_and\_Ledge\_Road\_2026-05-13.docx

[Open the file](output/Memo_school_fire_flow_and_Ledge_Road_2026-05-13.docx) · Word document, 164 KB

**To:** Jeanette Wilson, Commission President, Kettle Ridge Sanitary District No. 1

**From:** Charlotte Abebe, Lower Bay Utility Services Cooperative

**Copy:** Brandon Adams

**Date:** May 13, 2026

**Subject:** The school’s fire flow, and whether Ledge Road is the right job

**Ledge Road is not the right job for the school.** The evidence points to a valve on the 12-inch main just east of the school that is almost shut. It looks to have been left that way after the main break last November 12. The Chief needs 3,500 gallons a minute (gpm) at the school. He can get about 2,700 today. With the valve open, I expect about 5,500.

I recommend that the commission, on May 19:

1.  Take the \$2,924,000 Ledge Road project out of 2027, and not file the June 30 loan application for it.

2.  Ask Tariq to price a smaller job on Church, Depot and Mill Streets to take its place. Those are the streets that will still be short.

Opening the valve needs no vote. Ben’s crew should do it before the 19th if they can, so you vote with the result in hand.

##### 1. What is holding the flow down at the school, and where?

The pump station feeds the Kettle Ridge Road main from the west, and the tank feeds it from the east. The school sits between them. The blockage is between Front Street and School Avenue, so little of the tank’s water reaches the school. Three things point there:

- **The hydrant tests.** In the computer model we tried a blockage in each stretch of the main. Only this stretch matches what the crew’s gauges read.

- **The pump log.** One pump delivered about 1,100 gpm until November 12. Since November 13 it has delivered about 960, pushing harder. Both pumps show the same drop, so it is not the pumps.

- **The November 12 work order.** Two valves, V-124 and V-127, were shut there to fix the break. One side was “cracked open” to refill the main. The crew was then called to an alarm. Nobody wrote down that either valve was fully reopened.

(picture: Map of the water mains showing the nearly shut valve just east of the school, and a chart of pump flow dropping from about 1,100 to about 960 gallons per minute on November 12, 2025.)

##### 2. Does Ledge Road stay in the plan for 2027? If not, where should we look?

**No.** With a new Ledge Road main and the valve still shut, the school would get about 2,900 gpm, still short. With the valve open, the school does not need Ledge Road. The three places on and above Ledge Road on the Chief’s list already have what he asks for. Ledge Road has had two breaks in ten years; Depot and Mill Streets have had eleven. The loan gives 15 points for fixing a documented fire flow shortage, and I do not see one on Ledge Road to claim.

**Look at Depot and Mill Streets.** They are short today, and opening the valve will not help them. There are two causes. The old pipe is badly rusted inside. And at Church Street the old 8-inch main crosses the 12-inch main without being joined to it. The 1988 drawings show this; our map and the 2019 model have it wrong. Joining the two there would bring the Depot Street block from about 1,370 to 1,980 gpm, which clears its 1,750. Mill Street would reach 950, just under its 1,000. Replacing one block of Mill Street pipe, about 1,200 feet from Vine to Church, would finish the job.

At the draft plan’s price per foot, that block is roughly \$0.4 million. The connection has not been priced. This shortage is real and documented, so it may earn the loan points if Tariq can price it by June 30. It should be done before the Town paves Depot Street in 2030.

##### 3. Can dispatch call to start both pumps for a structure fire? Does that get the Chief his number?

**It does not get him his number.** On a peak summer day, both pumps give the school about 3,300 gpm, still 200 short. They also do almost nothing for Depot or Mill Street. The log shows no day since January 2025 when both ran, so that figure is untested.

Brandon can use it as a stopgap until the valve is open, with three conditions. He tries both pumps together first. He uses it only for a confirmed fire. And someone shuts the second pump off afterward, because on a quiet night the tank could overflow in about an hour and a half.

Once the valve is open, the second pump is worth having for a different reason: it makes the water last. At 3,500 gpm the tank would be empty in a little over two hours with one pump, and a little under three with both. Rating bureaus commonly look for three hours at that flow. The Chief should ask what they will want in October.

##### 4. What should Ben’s crew do first, and what should the gauges read if it worked?

**Open V-124 and V-127 all the way, slowly, counting turns.** Full travel is 38 or 39 turns. Take these readings before and after, with one pump running:

| **Reading**                                                       | **Now**       | **If it worked** |
|-------------------------------------------------------------------|---------------|------------------|
| Pressure at hydrant H-204, nothing flowing                        | about 81 psi  | about 75 psi     |
| Pressure leaving the pump station                                 | about 97 psi  | about 93 psi     |
| Flow leaving the pump station                                     | about 970 gpm | about 1,100 gpm  |
| Pressure drop at H-204 with both ports open at the school (H-205) | 23 psi        | about 6 psi      |
| Pitot gauge at each of those two ports                            | 28 psi        | about 34 psi     |

**The pressure at H-204 should go down, not up.** Water is backed up behind that valve now, the way it stands behind a closed gate. The sign of success is how little the pressure drops when the hydrant is opened.

Before touching anything, put a gauge on H-904, which sits between the two valves. About 70 psi means V-124 is the one; about 78 means V-127. Leave gauge G-3 in the truck; it reads 5 psi high. If both valves prove fully open and nothing changes, the blockage is in the pipe between them, and that is where to dig. The full steps are in the workbook, sheet 9.

##### The Chief’s ten sites

Gallons per minute each place can get on the busiest day of 2025, with one pump running. This is what the mains can supply; it takes several hydrants to draw the larger flows.

| **Place**                               | **Chief needs** | **Today** | **Valve open** | **After the valve is open** |
|-----------------------------------------|-----------------|-----------|----------------|-----------------------------|
| 1\. Kettle Ridge Elementary School      | 3,500           | **2,710** | 5,530          | Has what he needs           |
| 2\. Hickory Commons Apartments          | 3,000           | **3,030** | 5,000          | Has what he needs           |
| 3\. St. Brendan Parish Hall             | 1,000           | 1,330     | 1,330          | Has what he needs           |
| 4\. Ledge Rd Dental / offices           | 1,000           | 1,320     | 1,310          | Has what he needs           |
| 5\. Ledge Crest Ct homes                | 500             | 780       | 760            | Has what he needs           |
| 6\. Depot St commercial block           | 1,750           | **1,370** | **1,370**      | **Short**                   |
| 7\. Mill St storage (former cannery)    | 1,000           | **870**   | **870**        | **Short**                   |
| 8\. Wequiock Valley Cheese, Plant 2     | 1,000           | 1,440     | 1,460          | Has what he needs           |
| 9\. Bittersweet Ln homes                | 1,000           | 1,280     | 1,290          | Has what he needs           |
| 10\. Escarpment Terrace Assisted Living | 2,500           | 2,740     | 2,750          | Has what he needs           |

Red is short of the Chief’s number. Yellow is too close to call.

##### How sure I am

**Very sure** that something is choking the main between Front Street and School Avenue. **Nearly as sure** that it is one of the two valves; only the crew can prove that. **Sure** that opening it puts the school over 3,500. The 5,500 is a forecast and could be off by 10 percent either way. Today’s figures are good to about 5 percent.

One caution on the assisted living home. It has its 2,500, but the margin is thin and rests on one nearby test. While it draws that much, the top of Overlook Lane falls to about 15 psi; 20 is the usual floor. The valve does not change that.

Nobody has been back in the field since April. After the valve is open, we will repeat the school test and send you and the Chief the measured number. All four repair work orders from the past year have the “valve log updated” line blank. That is how a valve gets left like this, and we need to close that gap.
