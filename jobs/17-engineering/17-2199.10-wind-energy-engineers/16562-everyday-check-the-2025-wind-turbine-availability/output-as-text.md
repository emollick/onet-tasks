# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Maple\_Coulee\_2025\_availability\_check.xlsx

[Open the file](output/Maple_Coulee_2025_availability_check.xlsx) · Excel workbook, 713 KB

**Sheet: Summary**

| Maple Coulee Wind: 2025 availability under Exhibit F |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Check of the Northline statement dated January 26, 2026, received January 28, 2026. Written objection due by February 27, 2026 (F.9(b)). |   |   |   |   |   |   |
| Result | Our calculation | Northline statement | Difference | Exhibit F |   |   |
| Annual Availability | 0.9651 | 0.9723 | -0.72 | F.3 |   |   |
| Guaranteed Availability | 0.97 | 0.97 |   | F.2 |   |   |
| Contractor Downtime, 33 turbines (h) | 9765.8 | 7714.23 | 2051.57 | F.5 |   |   |
| Excluded Hours, 33 turbines (h) | 8653.28 | 10244 | -1590.7 | F.4 |   |   |
| Liquidated damages | 46729.7 | 0 | 46729.7 | F.7 |   |   |
| Turbines below 92.0% | 2 | 1 | 1 | F.8 |   |   |
| Below 92.0%: | T-09 at 91.54% and T-22 at 89.02% |   |   |   |   |   |
| What makes the difference |   |   |   |   |   |   |
| Issue | Events | Change in Contractor Downtime h | Effect on Annual Availability (points) | Exhibit F | Annual Availability if Northline wins this issue alone | Why we differ |
| 1. Lightning damage at T-27 | 1 | 344.65 | -0.1202 | F.4(g), F.4(e) | 0.9663 | The stroke was 87 kA. Force Majeure needs more than 200 kA. 8 stand-down hours at 12.0 m/s or more are still excluded. |
| 2. Low temperature stops | 16 | 263.8 | -0.0926 | F.4(d)(i) | 0.9661 | Five T-06 stops had no hour below -30.0 °C (sensor fault). Eleven others ran past the six-hour allowance. |
| 3. Grid alarms with no grid event logged | 9 | 217.5 | -0.0755 | F.4(a), F.6(f) | 0.9659 | 3101 and 3102 alarms at T-08, T-19 and T-30. The Operations Log has no grid event for them. |
| 4. Late restart after grid and Balance of Plant outages | 11 | 195.283 | -0.0683 | F.4(a), F.4(b) | 0.9658 | Eleven turbines came back more than four hours after grid or Balance of Plant power was restored. |
| 5. Manual stops by Northline | 16 | 361.583 | -0.1255 | F.4(c), F.5(a) | 0.9664 | 16 manual stops with no Owner request in the Operations Log. |
| 6. Weather holds below 12.0 m/s | 5 | 87.0001 | -0.029 | F.4(e) | 0.9654 | 87 of the 214 stand-down hours deducted had mean wind below 12.0 m/s. |
| 7. Power limits from turbine faults | 13 | 535.935 | -0.1915 | F.5(b) | 0.9671 | 13 periods at reduced output count for the lost share of output. |
| 8. Communication loss, energy counter not advancing | 3 | 81.5 | -0.0291 | F.6(d) | 0.9654 | T-05, T-21 and T-23: the energy counter did not move during the gap. |
| 9. Scheduled Maintenance above 60 h | 15 | 109.35 | -0.0377 | F.4(f), F.5(c) | 0.9655 | T-04, T-11, T-15, T-21, T-26, T-29 and T-32 went over 60 h. |
| 10. Owner and Balance of Plant stops counted as Contractor Downtime | 2 | -27.0833 | 0.0094 | F.4(b), F.4(c) | 0.965 | In Northline's favor. T-05 was our inspection stop; T-31 was our transformer. |
| 11. Overlapping events counted twice | 16 | -117.95 | 0.0426 | F.6(a) | 0.9647 | In Northline's favor. Two stops open at once count once. Also removes maintenance and curtailment hours inside longer stops. |
| Total | 107 | 2051.57 | -0.7175 |   |   |   |
| Effects are taken one after the other in the order shown, starting from the Northline figure. The order shifts single lines slightly, not the total. |   |   |   |   |   |   |
| Judgment calls |   |   |   |   |   |   |
| 1. T-14 and T-29, June 21: a battery fault and a hydraulic fault opened during the grid outage. We end the grid exclusion when the log closes the grid stop and count the fault hours after that. Running the exclusion to four hours after restoration instead would remove 6.1 h of Contractor Downtime … |   |   |   |   |   |   |
| 2. Maintenance at T-12, T-20, T-21 and T-22 during longer outages is counted under the outage and uses none of the 60 h allowance. This helps Northline at T-21, the only one of the four over 60 h. |   |   |   |   |   |   |
| 3. The 60 h allowance is applied in date order. The order decides which events carry the excess, not the total. |   |   |   |   |   |   |
| 4. Section F.5(b) counts limit hours at (1 - power limit) whatever the wind was. We followed it as written. |   |   |   |   |   |   |
| 5. Annual Availability is rounded to two decimals before it goes into the damages formula, as F.3(b) says. |   |   |   |   |   |   |
| 6. Table 2 on the Systems sheet uses the log remarks to assign causes. It does not affect availability. |   |   |   |   |   |   |
| Checks |   |   |   |   |   |   |
| Events in the log and in this workbook | 1545 | OK |   |   |   |   |
| Northline 97.23% reproduced from its event list | 0.9723 | OK |   |   |   |   |
| Schedule accounts for the full difference in Contractor Downtime (h left over) | -0.0004 | OK |   |   |   |   |
| Systems total equals turbine total (h left over) | -0 | OK |   |   |   |   |
| Table 2 total equals turbine total (h left over) | -0 | OK |   |   |   |   |
| Counted hours with no treatment | 0 | OK |   |   |   |   |
| Treatment codes on the Events sheet |   |   |   |   |   |   |
| CD: Contractor Downtime |   |   |   |   |   |   |
| LM: Contractor Downtime from a power limit, F.5(b) |   |   |   |   |   |   |
| GR: Grid, F.4(a) |   |   |   |   |   |   |
| BP: Balance of Plant, F.4(b) |   |   |   |   |   |   |
| OW: Owner-requested stop, F.4(c) |   |   |   |   |   |   |
| EN: Environmental, F.4(d) |   |   |   |   |   |   |
| SM: Scheduled Maintenance, F.4(f), excess counts as Contractor Downtime |   |   |   |   |   |   |
| NC: Not counted: in service, or a limit set by others |   |   |   |   |   |   |

**Sheet: Turbines**

| Availability by turbine, Contract Year 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A = 1 - CD / (PH - EH), Section F.3(a). Annual Availability is the mean of the 33 turbines, F.3(b). Red: below 92.0%, Section F.8. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Our calculation |   |   |   |   |   |   |   |   |   | Northline statement |   |   | Difference (ours - Northline) |
| Turbine | Period Hours | Contractor Downtime h | Grid h | Balance of Plant h | Owner stop h | Environ-mental h | Scheduled Maint. h | Weather hold h | Excluded Hours | Availability | Below 92.0% | Contractor Downtime h | Excluded Hours | Availability | Contractor Downtime h |
| T-01 | 8760 | 161.95 | 43.5333 | 18.2833 | 14.2667 | 188.217 | 44.3333 | 0 | 308.633 | 0.9808 |   | 142.45 | 328.133 | 0.9831 | 19.5001 |
| T-02 | 8760 | 190.683 | 47.7 | 16.8167 | 8.4833 | 96.2667 | 44.3167 | 0 | 213.583 | 0.9777 |   | 163.183 | 241.083 | 0.9808 | 27.5001 |
| T-03 | 8760 | 134.467 | 46.0833 | 18.0833 | 8.6833 | 95.25 | 40.7 | 0 | 208.8 | 0.9843 |   | 73.8835 | 233.7 | 0.9913 | 60.5832 |
| T-04 | 8760 | 355.3 | 42.5667 | 17.8167 | 0 | 171.95 | 60 | 5 | 297.333 | 0.958 |   | 316.383 | 336.25 | 0.9624 | 38.9166 |
| T-05 | 8760 | 175.467 | 44.55 | 16.95 | 11.4833 | 128.617 | 41.55 | 0 | 243.15 | 0.9794 |   | 154.467 | 247.067 | 0.9819 | 21.0001 |
| T-06 | 8760 | 187.95 | 43.6833 | 18.2167 | 8.4 | 133.833 | 43.2667 | 0 | 247.4 | 0.9779 |   | 107.15 | 328.2 | 0.9873 | 80.8 |
| T-07 | 8760 | 337.004 | 47.8333 | 16.2833 | 0 | 135.317 | 43.5 | 0 | 242.933 | 0.9604 |   | 270.334 | 293.833 | 0.9681 | 66.6707 |
| T-08 | 8760 | 224.5 | 42.7 | 17.6667 | 0 | 122.983 | 44.45 | 0 | 227.8 | 0.9737 |   | 169.65 | 300.6 | 0.9799 | 54.8498 |
| T-09 | 8760 | 714.435 | 50.2667 | 6.15 | 0 | 147.317 | 44.8667 | 64 | 312.6 | 0.9154 | Yes | 601.55 | 323.6 | 0.9287 | 112.885 |
| T-10 | 8760 | 246 | 48.5833 | 10.0833 | 0 | 86.35 | 41.6667 | 0 | 186.683 | 0.9713 |   | 160.6 | 272.084 | 0.9811 | 85.4002 |
| T-11 | 8760 | 222.05 | 48.5667 | 6.1833 | 0 | 65.25 | 60 | 0 | 180 | 0.9741 |   | 238.9 | 191.767 | 0.9721 | -16.85 |
| T-12 | 8760 | 139.642 | 49.3333 | 188.067 | 0 | 163.35 | 37 | 0 | 437.75 | 0.9832 |   | 105.217 | 457.233 | 0.9873 | 34.425 |
| T-13 | 8760 | 239.421 | 52.65 | 7.9167 | 0 | 131.333 | 43.15 | 0 | 235.05 | 0.9719 |   | 177.75 | 272.45 | 0.9791 | 61.6708 |
| T-14 | 8760 | 416.2 | 42.9 | 7.8333 | 4.4833 | 125.2 | 44.8167 | 3 | 228.233 | 0.9512 |   | 418.433 | 243.667 | 0.9509 | -2.2332 |
| T-15 | 8760 | 207.987 | 49.7167 | 7.8833 | 4.3333 | 140.15 | 60 | 0 | 262.083 | 0.9755 |   | 149.417 | 294.083 | 0.9824 | 58.5701 |
| T-16 | 8760 | 265.417 | 51.3167 | 6.7833 | 0 | 154.717 | 42.9167 | 0 | 255.733 | 0.9688 |   | 216.917 | 304.233 | 0.9743 | 48.4999 |
| T-17 | 8760 | 501.517 | 44.9667 | 69.6833 | 0 | 155.2 | 44.9 | 2 | 316.75 | 0.9406 |   | 482.517 | 335.75 | 0.9427 | 19.0001 |
| T-18 | 8760 | 248.83 | 45.55 | 69.95 | 3.6833 | 139.483 | 40.6833 | 0 | 299.35 | 0.9706 |   | 160.75 | 363.55 | 0.9809 | 88.0802 |
| T-19 | 8760 | 347.3 | 43.6667 | 69.2833 | 3.7833 | 124.5 | 44.6167 | 0 | 285.85 | 0.959 |   | 288.317 | 385.45 | 0.9656 | 58.983 |
| T-20 | 8760 | 281.218 | 45.0833 | 70.4333 | 0 | 136.667 | 40.7 | 0 | 292.883 | 0.9668 |   | 183.95 | 365.883 | 0.9781 | 97.2682 |
| T-21 | 8760 | 168.8 | 43.8167 | 69.8667 | 3.45 | 117.6 | 60 | 0 | 294.733 | 0.9801 |   | 125.3 | 318.833 | 0.9852 | 43.4999 |
| T-22 | 8760 | 921.75 | 42.85 | 67.7 | 0 | 157.033 | 44.3833 | 53 | 364.967 | 0.8902 | Yes | 892.75 | 401.667 | 0.8932 | 29 |
| T-23 | 8760 | 263.133 | 44.2 | 71.7 | 0 | 73.0333 | 43.95 | 0 | 232.883 | 0.9691 |   | 221.233 | 243.583 | 0.974 | 41.8999 |
| T-24 | 8760 | 286.317 | 47.0167 | 69.7 | 0 | 90.6 | 41.5667 | 0 | 248.883 | 0.9664 |   | 142.35 | 305.966 | 0.9832 | 143.967 |
| T-25 | 8760 | 186.417 | 43.8833 | 29.5333 | 14.3333 | 67.5333 | 42.4833 | 0 | 197.767 | 0.9782 |   | 186.417 | 197.767 | 0.9782 | 0.0002 |
| T-26 | 8760 | 219.683 | 43.7333 | 29.4667 | 14.0167 | 161.067 | 60 | 0 | 308.283 | 0.974 |   | 185.283 | 342.683 | 0.978 | 34.4 |
| T-27 | 8760 | 459.783 | 41.95 | 30.7667 | 14.2667 | 51.8833 | 43.3333 | 8 | 190.2 | 0.9463 |   | 115.133 | 534.85 | 0.986 | 344.65 |
| T-28 | 8760 | 235.312 | 45.7333 | 28.8667 | 14.2833 | 151.767 | 44.3 | 0 | 284.95 | 0.9722 |   | 149.417 | 324.75 | 0.9823 | 85.895 |
| T-29 | 8760 | 362.233 | 44.8667 | 29.95 | 5.85 | 97.2 | 60 | 0 | 237.867 | 0.9575 |   | 327.433 | 280.683 | 0.9614 | 34.7999 |
| T-30 | 8760 | 313.717 | 45.25 | 30.1333 | 7.6833 | 141.217 | 42.55 | 0 | 266.833 | 0.9631 |   | 216.216 | 364.334 | 0.9742 | 97.5003 |
| T-31 | 8760 | 196.7 | 44.7167 | 45.5833 | 7.2833 | 84.6333 | 44.1 | 0 | 226.317 | 0.977 |   | 212.3 | 210.717 | 0.9752 | -15.6003 |
| T-32 | 8760 | 371 | 44.45 | 30.8333 | 7.4333 | 98.9333 | 60 | 0 | 241.65 | 0.9564 |   | 247.55 | 293.683 | 0.9708 | 123.45 |
| T-33 | 8760 | 183.62 | 47.1 | 29.85 | 7.4333 | 148.2 | 42.7667 | 0 | 275.35 | 0.9784 |   | 111.033 | 305.85 | 0.9869 | 72.5866 |
| Total | 289080 | 9765.8 | 1510.82 | 1224.32 | 163.633 | 4082.65 | 1536.87 | 135 | 8653.28 |   |   | 7714.23 | 10244 |   | 2051.57 |
| Annual Availability |   |   |   |   |   |   |   |   |   | 0.9651 | 2 |   |   | 0.9723 |   |

… (more columns in the original file)

**Sheet: Damages**

| Liquidated damages, Section F.7 |   |   |
|---|---|---|
| Month | Net energy delivered at RM-230-1 (MWh) |   |
| Jan 2025 | 29967.1 |   |
| Feb 2025 | 27254.7 |   |
| Mar 2025 | 28845.5 |   |
| Apr 2025 | 25935.7 |   |
| May 2025 | 20766.9 |   |
| Jun 2025 | 31417.5 |   |
| Jul 2025 | 25379.3 |   |
| Aug 2025 | 27579.3 |   |
| Sep 2025 | 29767.7 |   |
| Oct 2025 | 31406.7 |   |
| Nov 2025 | 38256.1 |   |
| Dec 2025 | 37417.8 |   |
| Total, E | 353994 |   |
| The meter sheet states that net delivered is already net of station service, so station service is not deducted again. |   |   |
| Step | Value | Exhibit F |
| Guaranteed Availability, GA | 0.97 | F.2 |
| Annual Availability, AA | 0.9651 | F.3(b) |
| Shortfall, GA - AA | 0.0049 |   |
| Net energy, E (MWh) | 353994 | F.7(a) |
| Rate | 26 | F.7(a) |
| (GA - AA) / AA x E x rate | 46729.7 | F.7(a) |
| Cap: 20% of the 2025 Annual Fee | 385440 | F.7(b) |
| Liquidated damages due | 46729.7 | F.7 |
| Northline statement | 0 |   |

**Sheet: Schedule**

| Schedule of events where our treatment differs from Northline |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Contractor Downtime (CD) and Excluded Hours (EH) as each side counts them. Grouped by issue, then by date. The same list is attached to the letter. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Issue | Issue description | Event no. | Turbine | Start (CST) | Code | Alarm text | Hours in 2025 | Northline treatment | Northline CD h | Northline EH h | Our treatment | Our CD h | Our EH h | Difference in CD h |
| 1 | 1 | Lightning damage at T-27 | E25-16469 | T-27 | 2025-07-21 03:14 | 1190 | Blade damage - locked by service | 352.65 | Excluded: Force Majeure | 0 | 352.65 | Contractor Downtime less weather hold | 344.65 | 8 | 344.65 |
| 2 | 2 | Low temperature stops | E25-00370 | T-06 | 2025-01-04 03:17 | 5001 | Low ambient temperature | 12.4 | Excluded: environmental | 0 | 12.4 | Contractor Downtime | 12.4 | 0 | 12.4 |
| 3 | 2 | Low temperature stops | E25-00903 | T-06 | 2025-01-12 22:51 | 5001 | Low ambient temperature | 17.8 | Excluded: environmental | 0 | 17.8 | Contractor Downtime | 17.8 | 0 | 17.8 |
| 4 | 2 | Low temperature stops | E25-01780 | T-12 | 2025-01-19 08:45 | 5001 | Low ambient temperature | 70.55 | Excluded: environmental | 0 | 70.55 | Excluded: environmental until the six-hour limit | 11.3 | 59.25 | 11.3 |
| 5 | 2 | Low temperature stops | E25-01796 | T-32 | 2025-01-19 09:31 | 5001 | Low ambient temperature | 77.0833 | Excluded: environmental | 0 | 77.0833 | Excluded: environmental until the six-hour limit | 18.6 | 58.4833 | 18.6 |
| 6 | 2 | Low temperature stops | E25-01871 | T-05 | 2025-01-19 10:29 | 5001 | Low ambient temperature | 72.9167 | Excluded: environmental | 0 | 72.9167 | Excluded: environmental until the six-hour limit | 15.4 | 57.5167 | 15.4 |
| 7 | 2 | Low temperature stops | E25-01948 | T-20 | 2025-01-19 11:11 | 5001 | Low ambient temperature | 81.6167 | Excluded: environmental | 0 | 81.6167 | Excluded: environmental until the six-hour limit | 24.8 | 56.8167 | 24.8 |
| 8 | 2 | Low temperature stops | E25-02050 | T-26 | 2025-01-19 11:48 | 5001 | Low ambient temperature | 64.4 | Excluded: environmental | 0 | 64.4 | Excluded: environmental until the six-hour limit | 8.2 | 56.2 | 8.2 |
| 9 | 2 | Low temperature stops | E25-02838 | T-06 | 2025-02-03 01:36 | 5001 | Low ambient temperature | 20.6 | Excluded: environmental | 0 | 20.6 | Contractor Downtime | 20.6 | 0 | 20.6 |
| 10 | 2 | Low temperature stops | E25-03510 | T-02 | 2025-02-17 05:51 | 5001 | Low ambient temperature | 76.85 | Excluded: environmental | 0 | 76.85 | Excluded: environmental until the six-hour limit | 13.7 | 63.15 | 13.7 |
| 11 | 2 | Low temperature stops | E25-03588 | T-28 | 2025-02-17 06:58 | 5001 | Low ambient temperature | 78.2333 | Excluded: environmental | 0 | 78.2333 | Excluded: environmental until the six-hour limit | 16.2 | 62.0333 | 16.2 |
| 12 | 2 | Low temperature stops | E25-03643 | T-33 | 2025-02-17 07:34 | 5001 | Low ambient temperature | 73.5333 | Excluded: environmental | 0 | 73.5333 | Excluded: environmental until the six-hour limit | 12.1 | 61.4333 | 12.1 |
| 13 | 2 | Low temperature stops | E25-03718 | T-10 | 2025-02-17 08:05 | 5001 | Low ambient temperature | 81.2167 | Excluded: environmental | 0 | 81.2167 | Excluded: environmental until the six-hour limit | 20.3 | 60.9167 | 20.3 |
| 14 | 2 | Low temperature stops | E25-03812 | T-20 | 2025-02-17 08:50 | 5001 | Low ambient temperature | 93.0667 | Excluded: environmental | 0 | 93.0667 | Excluded: environmental until the six-hour limit | 32.9 | 60.1667 | 32.9 |
| 15 | 2 | Low temperature stops | E25-03933 | T-15 | 2025-02-17 09:30 | 5001 | Low ambient temperature | 69 | Excluded: environmental | 0 | 69 | Excluded: environmental until the six-hour limit | 9.5 | 59.5 | 9.5 |
| 16 | 2 | Low temperature stops | E25-27861 | T-06 | 2025-12-06 02:12 | 5001 | Low ambient temperature | 15.1 | Excluded: environmental | 0 | 15.1 | Contractor Downtime | 15.1 | 0 | 15.1 |
| 17 | 2 | Low temperature stops | E25-28497 | T-06 | 2025-12-13 23:20 | 5001 | Low ambient temperature | 14.9 | Excluded: environmental | 0 | 14.9 | Contractor Downtime | 14.9 | 0 | 14.9 |
| 18 | 3 | Grid alarms with no grid event logged | E25-03188 | T-19 | 2025-02-09 17:26 | 3101 | Grid undervoltage L1/L2/L3 | 14.3 | Excluded: grid | 0 | 14.3 | Contractor Downtime | 14.3 | 0 | 14.3 |
| 19 | 3 | Grid alarms with no grid event logged | E25-07624 | T-19 | 2025-03-29 05:44 | 3101 | Grid undervoltage L1/L2/L3 | 28.7 | Excluded: grid | 0 | 28.7 | Contractor Downtime | 28.7 | 0 | 28.7 |
| 20 | 3 | Grid alarms with no grid event logged | E25-08668 | T-19 | 2025-04-11 02:13 | 3101 | Grid undervoltage L1/L2/L3 | 19.2 | Excluded: grid | 0 | 19.2 | Contractor Downtime | 19.2 | 0 | 19.2 |
| 21 | 3 | Grid alarms with no grid event logged | E25-11932 | T-30 | 2025-05-23 16:35 | 3102 | Grid frequency out of range | 21.8 | Excluded: grid | 0 | 21.8 | Contractor Downtime | 21.8 | 0 | 21.8 |
| 22 | 3 | Grid alarms with no grid event logged | E25-12760 | T-19 | 2025-06-08 21:57 | 3101 | Grid undervoltage L1/L2/L3 | 37.4 | Excluded: grid | 0 | 37.4 | Contractor Downtime | 37.4 | 0 | 37.4 |
| 23 | 3 | Grid alarms with no grid event logged | E25-17321 | T-30 | 2025-08-02 04:20 | 3102 | Grid frequency out of range | 33.1 | Excluded: grid | 0 | 33.1 | Contractor Downtime | 33.1 | 0 | 33.1 |
| 24 | 3 | Grid alarms with no grid event logged | E25-19692 | T-30 | 2025-09-06 23:09 | 3101 | Grid undervoltage L1/L2/L3 | 17.5 | Excluded: grid | 0 | 17.5 | Contractor Downtime | 17.5 | 0 | 17.5 |
| 25 | 3 | Grid alarms with no grid event logged | E25-23813 | T-08 | 2025-10-23 12:42 | 3101 | Grid undervoltage L1/L2/L3 | 15.9 | Excluded: grid | 0 | 15.9 | Contractor Downtime | 15.9 | 0 | 15.9 |
| 26 | 3 | Grid alarms with no grid event logged | E25-27625 | T-08 | 2025-11-30 01:31 | 3101 | Grid undervoltage L1/L2/L3 | 29.6 | Excluded: grid | 0 | 29.6 | Contractor Downtime | 29.6 | 0 | 29.6 |
| 27 | 4 | Late restart after grid and Balance of Plant outages | E25-04906 | T-03 | 2025-03-05 04:38 | 3110 | Grid loss | 23.5333 | Excluded: grid | 0 | 23.5333 | Excluded: grid until the four-hour limit | 15.3 | 8.2333 | 15.3 |
| 28 | 4 | Late restart after grid and Balance of Plant outages | E25-05243 | T-28 | 2025-03-05 04:39 | 3110 | Grid loss | 31.8167 | Excluded: grid | 0 | 31.8167 | Excluded: grid until the four-hour limit | 23.6 | 8.2167 | 23.6 |
| 29 | 4 | Late restart after grid and Balance of Plant outages | E25-13901 | T-33 | 2025-06-20 23:16 | 3110 | Grid loss | 41.2 | Excluded: grid | 0 | 41.2 | Excluded: grid until the four-hour limit | 18.4 | 22.8 | 18.4 |
| 30 | 4 | Late restart after grid and Balance of Plant outages | E25-13910 | T-07 | 2025-06-20 23:17 | 3110 | Grid loss | 31.9833 | Excluded: grid | 0 | 31.9833 | Excluded: grid until the four-hour limit | 9.2 | 22.7833 | 9.2 |
| 31 | 4 | Late restart after grid and Balance of Plant outages | E25-13984 | T-24 | 2025-06-20 23:17 | 3110 | Grid loss | 35.6667 | Excluded: grid | 0 | 35.6667 | Excluded: grid until the four-hour limit | 12.8833 | 22.7833 | 12.8833 |
| 32 | 4 | Late restart after grid and Balance of Plant outages | E25-14184 | T-18 | 2025-06-20 23:18 | 3110 | Grid loss | 60.2667 | Excluded: grid | 0 | 60.2667 | Excluded: grid until the four-hour limit | 37.5 | 22.7667 | 37.5 |
| 33 | 4 | Late restart after grid and Balance of Plant outages | E25-15516 | T-23 | 2025-07-08 13:21 | 3110 | Grid loss | 76.0167 | Excluded: Balance of Plant | 0 | 76.0167 | Excluded: Balance of Plant until the four-hour limit | 10.7 | 65.3167 | 10.7 |
| 34 | 4 | Late restart after grid and Balance of Plant outages | E25-20154 | T-10 | 2025-09-16 07:05 | 3110 | Grid loss | 32.2833 | Excluded: Balance of Plant | 0 | 32.2833 | Excluded: Balance of Plant until the four-hour limit | 22.2 | 10.0833 | 22.2 |
| 35 | 4 | Late restart after grid and Balance of Plant outages | E25-28968 | T-16 | 2025-12-18 11:47 | 3110 | Grid loss | 25.8 | Excluded: grid | 0 | 25.8 | Excluded: grid until the four-hour limit | 17.1 | 8.7 | 17.1 |
| 36 | 4 | Late restart after grid and Balance of Plant outages | E25-29334 | T-02 | 2025-12-18 11:49 | 3110 | Grid loss | 22.4667 | Excluded: grid | 0 | 22.4667 | Excluded: grid until the four-hour limit | 13.8 | 8.6667 | 13.8 |
| 37 | 4 | Late restart after grid and Balance of Plant outages | E25-29363 | T-13 | 2025-12-18 11:49 | 3110 | Grid loss | 23.2667 | Excluded: grid | 0 | 23.2667 | Excluded: grid until the four-hour limit | 14.6 | 8.6667 | 14.6 |
| 38 | 5 | Manual stops by Northline | E25-04420 | T-03 | 2025-02-25 10:12 | 8010 | Manual stop | 9.6 | Excluded: Owner stop | 0 | 9.6 | Contractor Downtime | 9.6 | 0 | 9.6 |
| 39 | 5 | Manual stops by Northline | E25-05853 | T-08 | 2025-03-11 09:04 | 8010 | Manual stop | 27.3 | Excluded: Owner stop | 0 | 27.3 | Contractor Downtime | 27.3 | 0 | 27.3 |
| 40 | 5 | Manual stops by Northline | E25-08038 | T-13 | 2025-04-02 13:41 | 8010 | Manual stop | 22.8 | Excluded: Owner stop | 0 | 22.8 | Contractor Downtime | 22.8 | 0 | 22.8 |
| 41 | 5 | Manual stops by Northline | E25-09656 | T-16 | 2025-04-24 08:26 | 8010 | Manual stop | 31.4 | Excluded: Owner stop | 0 | 31.4 | Contractor Downtime | 31.4 | 0 | 31.4 |
| 42 | 5 | Manual stops by Northline | E25-10756 | T-20 | 2025-05-07 10:55 | 8010 | Manual stop | 6.4 | Excluded: Owner stop | 0 | 6.4 | Contractor Downtime | 6.4 | 0 | 6.4 |
| 43 | 5 | Manual stops by Northline | E25-12101 | T-24 | 2025-05-29 14:18 | 8010 | Manual stop | 44.2 | Excluded: Owner stop | 0 | 44.2 | Contractor Downtime | 44.2 | 0 | 44.2 |
| 44 | 5 | Manual stops by Northline | E25-13190 | T-26 | 2025-06-12 09:37 | 8010 | Manual stop | 7.8 | Excluded: Owner stop | 0 | 7.8 | Contractor Downtime | 7.8 | 0 | 7.8 |
| 45 | 5 | Manual stops by Northline | E25-14911 | T-30 | 2025-06-26 11:29 | 8010 | Manual stop | 25.1 | Excluded: Owner stop | 0 | 25.1 | Contractor Downtime | 25.1 | 0 | 25.1 |
| 46 | 5 | Manual stops by Northline | E25-16085 | T-32 | 2025-07-17 08:48 | 8010 | Manual stop | 18.9 | Excluded: Owner stop | 0 | 18.9 | Contractor Downtime | 18.9 | 0 | 18.9 |
| 47 | 5 | Manual stops by Northline | E25-17253 | T-07 | 2025-07-31 15:06 | 8010 | Manual stop | 41.7 | Excluded: Owner stop | 0 | 41.7 | Contractor Downtime | 41.7 | 0 | 41.7 |
| 48 | 5 | Manual stops by Northline | E25-18440 | T-21 | 2025-08-20 09:22 | 8010 | Manual stop | 5.9 | Excluded: Owner stop | 0 | 5.9 | Contractor Downtime | 5.9 | 0 | 5.9 |
| 49 | 5 | Manual stops by Northline | E25-19880 | T-01 | 2025-09-10 13:15 | 8010 | Manual stop | 19.5 | Excluded: Owner stop | 0 | 19.5 | Contractor Downtime | 19.5 | 0 | 19.5 |
| 50 | 5 | Manual stops by Northline | E25-21715 | T-18 | 2025-09-30 10:40 | 8010 | Manual stop | 26.7 | Excluded: Owner stop | 0 | 26.7 | Contractor Downtime | 26.7 | 0 | 26.7 |
| 51 | 5 | Manual stops by Northline | E25-24752 | T-29 | 2025-10-29 09:51 | 8010 | Manual stop | 23.2 | Excluded: Owner stop | 0 | 23.2 | Contractor Downtime | 23.2 | 0 | 23.2 |
| 52 | 5 | Manual stops by Northline | E25-26768 | T-10 | 2025-11-20 14:33 | 8010 | Manual stop | 42.9 | Excluded: Owner stop | 0 | 42.9 | Contractor Downtime | 42.9 | 0 | 42.9 |
| 53 | 5 | Manual stops by Northline | E25-27766 | T-15 | 2025-12-03 10:07 | 8010 | Manual stop | 8.1833 | Excluded: Owner stop | 0 | 8.1833 | Contractor Downtime | 8.1833 | 0 | 8.1833 |
| 54 | 6 | Weather holds below 12.0 m/s | E25-06568 | T-22 | 2025-03-19 14:22 | 2120 | Main bearing temp high | 742.283 | Contractor Downtime less weather hold | 660.283 | 82 | Contractor Downtime less weather hold | 689.283 | 53 | 29 |
| 55 | 6 | Weather holds below 12.0 m/s | E25-11739 | T-17 | 2025-05-20 19:05 | 2501 | Generator bearing temp high | 283.433 | Contractor Downtime less weather hold | 262.433 | 21 | Contractor Downtime less weather hold | 281.433 | 2 | 19 |
| 56 | 6 | Weather holds below 12.0 m/s | E25-21088 | T-04 | 2025-09-22 10:31 | 1150 | Pitch bearing damage - locked by service | 246.133 | Contractor Downtime less weather hold | 223.133 | 23 | Contractor Downtime less weather hold | 241.133 | 5 | 18 |
| 57 | 6 | Weather holds below 12.0 m/s | E25-23645 | T-09 | 2025-10-20 06:48 | 2115 | Gearbox oil particle count high | 598.683 | Contractor Downtime less weather hold | 523.683 | 75 | Contractor Downtime less weather hold | 534.683 | 64 | 11 |

… (51 more rows and more columns in the original file)

**Sheet: Systems**

| Contractor Downtime by turbine system |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Table 1 follows the alarm code list. Table 2 moves manual stops, late restarts and sensor faults to the system named in the log remarks; that split is our reading. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Table 1. By alarm code list |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Turbine system | Contractor Downtime h | Share | Events | Of which stops h | Of which limits h | Largest event | Largest event h |   |   |   |   |   |   |
| Pitch | 1944.38 | 0.1991 | 199 | 1852.4 | 91.9833 | T-04 E25-21088 | 241.133 |   |   |   |   |   |   |
| Converter | 1424.42 | 0.1459 | 87 | 1301.55 | 122.871 | T-14 E25-25849 | 128.2 |   |   |   |   |   |   |
| Gearbox | 1157.82 | 0.1186 | 69 | 925.833 | 231.989 | T-09 E25-23645 | 534.683 |   |   |   |   |   |   |
| Generator | 1147.86 | 0.1175 | 59 | 1058.77 | 89.0917 | T-17 E25-11739 | 281.433 |   |   |   |   |   |   |
| Control and sensors | 727.283 | 0.0745 | 200 | 727.283 | 0 | T-23 E25-18128 | 31.2 |   |   |   |   |   |   |
| Yaw | 710.183 | 0.0727 | 65 | 710.183 | 0 | T-25 E25-18706 | 118.583 |   |   |   |   |   |   |
| Main shaft | 689.283 | 0.0706 | 1 | 689.283 | 0 | T-22 E25-06568 | 689.283 |   |   |   |   |   |   |
| Brake and hydraulics | 472.4 | 0.0484 | 71 | 472.4 | 0 | T-26 E25-05654 | 26.7167 |   |   |   |   |   |   |
| Service (manual stops, maintenance above 60 h) | 470.933 | 0.0482 | 31 | 470.933 | 0 | T-24 E25-12101 | 44.2 |   |   |   |   |   |   |
| Grid interface | 412.783 | 0.0423 | 20 | 412.783 | 0 | T-18 E25-14184 | 37.5 |   |   |   |   |   |   |
| Blades | 344.65 | 0.0353 | 1 | 344.65 | 0 | T-27 E25-16469 | 344.65 |   |   |   |   |   |   |
| Environment (low temperature) | 263.8 | 0.027 | 16 | 263.8 | 0 | T-20 E25-03812 | 32.9 |   |   |   |   |   |   |
| Total | 9765.8 | 1 | 819 | 9229.87 | 535.935 |   |   |   |   |   |   |   |   |
| Table 2. By system behind the stop |   |   |   |   |   |   |   |   |   |   |   |   |   |
| System or cause | Contractor Downtime h | Share | Events |   |   |   |   |   |   |   |   |   |   |
| Pitch | 2061.08 | 0.2111 | 203 |   |   |   |   |   |   |   |   |   |   |
| Converter | 1458.22 | 0.1493 | 90 |   |   |   |   |   |   |   |   |   |   |
| Generator | 1192.06 | 0.1221 | 60 |   |   |   |   |   |   |   |   |   |   |
| Gearbox | 1187.02 | 0.1215 | 71 |   |   |   |   |   |   |   |   |   |   |
| Control and sensors | 859.367 | 0.088 | 208 |   |   |   |   |   |   |   |   |   |   |
| Yaw | 759.983 | 0.0778 | 67 |   |   |   |   |   |   |   |   |   |   |
| Main shaft | 689.283 | 0.0706 | 1 |   |   |   |   |   |   |   |   |   |   |
| Brake and hydraulics | 563.6 | 0.0577 | 74 |   |   |   |   |   |   |   |   |   |   |
| Blades | 344.65 | 0.0353 | 1 |   |   |   |   |   |   |   |   |   |   |
| Grid interface (3101 and 3102 alarms, relay reset) | 234.6 | 0.024 | 10 |   |   |   |   |   |   |   |   |   |   |
| Site response and access | 120.283 | 0.0123 | 7 |   |   |   |   |   |   |   |   |   |   |
| Cold restart, gear oil and nacelle heating | 113.2 | 0.0116 | 8 |   |   |   |   |   |   |   |   |   |   |
| Scheduled maintenance above 60 h | 109.35 | 0.0112 | 15 |   |   |   |   |   |   |   |   |   |   |
| Manual stop, cause not logged | 73.1 | 0.0075 | 4 |   |   |   |   |   |   |   |   |   |   |
| Total | 9765.8 | 1 | 819 |   |   |   |   |   |   |   |   |   |   |
| Table 3. The fifteen largest events |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Alarm text | Contractor Downtime h | Share | Event no. | Turbine | Start (CST) | System | Log remark |   |   |   |   |   |   |
| Main bearing temp high | 689.283 | 0.0706 | E25-06568 | T-22 | 2025-03-19 14:22 | Main shaft | WO 25-0211 main brg replacement - crane on site 03-26, gearbox + shaft out |   |   |   |   |   |   |
| Gearbox oil particle count high | 534.683 | 0.0548 | E25-23645 | T-09 | 2025-10-20 06:48 | Gearbox | WO 25-0733 gearbox exchange, IMS brg spall confirmed by borescope |   |   |   |   |   |   |
| Blade damage - locked by service | 344.65 | 0.0353 | E25-16469 | T-27 | 2025-07-21 03:14 | Blades | Lightning, blade C tip / TE split. WO 25-0498 rope repair. LLS stroke 87 kA |   |   |   |   |   |   |
| Generator bearing temp high | 281.433 | 0.0288 | E25-11739 | T-17 | 2025-05-20 19:05 | Generator | WO 25-0349 generator swap (NDE brg) |   |   |   |   |   |   |
| Pitch bearing damage - locked by service | 241.133 | 0.0247 | E25-21088 | T-04 | 2025-09-22 10:31 | Pitch | WO 25-0668 blade B pitch brg replaced |   |   |   |   |   |   |
| Converter desaturation / IGBT fault | 128.2 | 0.0131 | E25-25849 | T-14 | 2025-11-12 22:40 | Converter | WO 25-0802 converter power stack, part air freight |   |   |   |   |   |   |
| Yaw motor protection tripped | 118.583 | 0.0121 | E25-18706 | T-25 | 2025-08-25 16:12 | Yaw | WO 25-0571 yaw drives 2+3 replaced |   |   |   |   |   |   |
| Pitch position deviation | 91.9833 | 0.0094 | E25-20866 | T-24 | 2025-09-19 12:26 | Pitch | Blade A pitch limited pending encoder |   |   |   |   |   |   |
| Pitch motor overcurrent | 78 | 0.008 | E25-08539 | T-26 | 2025-04-10 03:22 | Pitch |   |   |   |   |   |   |   |
| Pitch position deviation | 78 | 0.008 | E25-15806 | T-29 | 2025-07-12 04:30 | Pitch | Ax B limit sw adj, WO 25-0492 |   |   |   |   |   |   |
| Generator slip ring / brush wear | 78 | 0.008 | E25-29710 | T-30 | 2025-12-23 09:03 | Generator |   |   |   |   |   |   |   |
| Pitch motor overcurrent | 76.2167 | 0.0078 | E25-12651 | T-16 | 2025-06-08 12:34 | Pitch |   |   |   |   |   |   |   |
| Converter desaturation / IGBT fault | 71.65 | 0.0073 | E25-02662 | T-14 | 2025-01-29 07:39 | Converter | Reset x2, then tech |   |   |   |   |   |   |
| Converter temp high - power limit | 71.4167 | 0.0073 | E25-17753 | T-32 | 2025-08-08 12:48 | Converter | One conv fan out |   |   |   |   |   |   |
| Gearbox oil temp high - power limit | 66.48 | 0.0068 | E25-19102 | T-09 | 2025-08-29 10:40 | Gearbox | Cooler bypass valve sticking, part on order |   |   |   |   |   |   |
| Total of these fifteen | 2949.71 | 0.302 |   |   |   |   |   |   |   |   |   |   |   |
| Table 4. Contractor Downtime h by turbine and system (alarm code list) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Turbine | Pitch | Converter | Gearbox | Generator | Control and sensors | Yaw | Main shaft | Brake and hydraulics | Service | Grid interface | Blades | Environment | Total |
| T-01 | 60.9667 | 17.4 | 9.4833 | 18.1333 | 2.95 | 19.7333 | 0 | 13.7833 | 19.5 | 0 | 0 | 0 | 161.95 |
| T-02 | 18.6833 | 48.3667 | 3.1833 | 14.4833 | 43.3833 | 5.0833 | 0 | 30 | 0 | 13.8 | 0 | 13.7 | 190.683 |
| T-03 | 23.3333 | 41.2 | 0 | 3.85 | 12.4333 | 21.5667 | 0 | 7.1833 | 9.6 | 15.3 | 0 | 0 | 134.467 |
| T-04 | 275.333 | 0 | 4.7167 | 9.65 | 33.9 | 4.2333 | 0 | 6.55 | 20.9167 | 0 | 0 | 0 | 355.3 |
| T-05 | 66.6 | 15.9 | 12.1 | 0 | 27.6333 | 30.0167 | 0 | 7.8167 | 0 | 0 | 0 | 15.4 | 175.467 |
| T-06 | 15.8167 | 63.6833 | 5.1833 | 0 | 8.2333 | 1.5667 | 0 | 12.6667 | 0 | 0 | 0 | 80.8 | 187.95 |

… (28 more rows in the original file)

(1 chart on this sheet)

**Sheet: Events**

| Every event in the 2025 log: treatment and hours |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue text: our reading of the log. Black hours: formulas. Contractor downtime = counted hours - excluded hours - weather hold; for a limit, counted hours x (1 - limit). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Event no. | Turbine | Code | Alarm text | State | Start (CST) | End (CST) | Limit % | Counter kWh | Start in 2025 | End in 2025 | Hours in 2025 | Overlaps earlier stop | Overlap h | Counted h | Treatment |
| E24-31877 | T-11 | 2604 | Converter cooling pressure low | STOP | 2024-12-30 15:37 | 2025-01-02 13:52 |   |   | 2025-01-01 | 2025-01-02 13:52 | 37.8667 |   | 0 | 37.8667 | CD |
| E25-00149 | T-29 | 3020 | Cable unwind | NORMAL | 2025-01-01 04:28 | 2025-01-01 04:48 |   |   | 2025-01-01 04:28 | 2025-01-01 04:48 | 0.3333 |   | 0 | 0.3333 | NC |
| E25-00183 | T-18 | 3005 | Yaw motor protection tripped | STOP | 2025-01-01 19:15 | 2025-01-01 23:27 |   |   | 2025-01-01 19:15 | 2025-01-01 23:27 | 4.2 |   | 0 | 4.2 | CD |
| E25-00214 | T-32 | 1104 | Pitch battery voltage low | STOP | 2025-01-02 12:45 | 2025-01-02 19:40 |   |   | 2025-01-02 12:45 | 2025-01-02 19:40 | 6.9167 |   | 0 | 6.9167 | CD |
| E25-00219 | T-30 | 4130 | Tower vibration high | STOP | 2025-01-02 19:32 | 2025-01-02 22:18 |   |   | 2025-01-02 19:32 | 2025-01-02 22:18 | 2.7667 |   | 0 | 2.7667 | CD |
| E25-00244 | T-12 | 4110 | Field bus communication fault | STOP | 2025-01-03 02:40 | 2025-01-03 04:32 |   |   | 2025-01-03 02:40 | 2025-01-03 04:32 | 1.8667 |   | 0 | 1.8667 | CD |
| E25-00260 | T-24 | 4130 | Tower vibration high | STOP | 2025-01-03 04:28 | 2025-01-03 04:44 |   |   | 2025-01-03 04:28 | 2025-01-03 04:44 | 0.2667 |   | 0 | 0.2667 | CD |
| E25-00296 | T-28 | 3020 | Cable unwind | NORMAL | 2025-01-03 05:33 | 2025-01-03 06:12 |   |   | 2025-01-03 05:33 | 2025-01-03 06:12 | 0.65 |   | 0 | 0.65 | NC |
| E25-00327 | T-19 | 1104 | Pitch battery voltage low | STOP | 2025-01-03 10:34 | 2025-01-03 13:28 |   |   | 2025-01-03 10:34 | 2025-01-03 13:28 | 2.9 |   | 0 | 2.9 | CD |
| E25-00349 | T-07 | 1112 | Pitch position deviation | STOP | 2025-01-03 20:28 | 2025-01-03 21:41 |   |   | 2025-01-03 20:28 | 2025-01-03 21:41 | 1.2167 |   | 0 | 1.2167 | CD |
| E25-00370 | T-06 | 5001 | Low ambient temperature | STOP | 2025-01-04 03:17 | 2025-01-04 15:41 |   |   | 2025-01-04 03:17 | 2025-01-04 15:41 | 12.4 |   | 0 | 12.4 | CD |
| E25-00381 | T-04 | 1104 | Pitch battery voltage low | STOP | 2025-01-04 07:04 | 2025-01-04 11:48 |   |   | 2025-01-04 07:04 | 2025-01-04 11:48 | 4.7333 |   | 0 | 4.7333 | CD |
| E25-00401 | T-21 | 1112 | Pitch position deviation | STOP | 2025-01-05 00:51 | 2025-01-06 04:37 |   |   | 2025-01-05 00:51 | 2025-01-06 04:37 | 27.7667 |   | 0 | 27.7667 | CD |
| E25-00415 | T-30 | 1112 | Pitch position deviation | STOP | 2025-01-05 05:27 | 2025-01-05 11:19 |   |   | 2025-01-05 05:27 | 2025-01-05 11:19 | 5.8667 |   | 0 | 5.8667 | CD |
| E25-00435 | T-31 | 2510 | Generator slip ring / brush wear | STOP | 2025-01-05 09:55 | 2025-01-05 16:52 |   |   | 2025-01-05 09:55 | 2025-01-05 16:52 | 6.95 |   | 0 | 6.95 | CD |
| E25-00470 | T-18 | 4120 | Safety chain open | STOP | 2025-01-05 18:52 | 2025-01-05 19:40 |   |   | 2025-01-05 18:52 | 2025-01-05 19:40 | 0.8 |   | 0 | 0.8 | CD |
| E25-00488 | T-05 | 1112 | Pitch position deviation | STOP | 2025-01-06 03:21 | 2025-01-06 08:06 |   |   | 2025-01-06 03:21 | 2025-01-06 08:06 | 4.75 |   | 0 | 4.75 | CD |
| E25-00500 | T-30 | 5005 | Ice detected | STOP | 2025-01-06 15:18 | 2025-01-07 00:22 |   |   | 2025-01-06 15:18 | 2025-01-07 00:22 | 9.0667 |   | 0 | 9.0667 | EN |
| E25-00530 | T-29 | 5005 | Ice detected | STOP | 2025-01-06 15:47 | 2025-01-07 07:57 |   |   | 2025-01-06 15:47 | 2025-01-07 07:57 | 16.1667 |   | 0 | 16.1667 | EN |
| E25-00549 | T-18 | 5005 | Ice detected | STOP | 2025-01-06 16:58 | 2025-01-07 03:21 |   |   | 2025-01-06 16:58 | 2025-01-07 03:21 | 10.3833 |   | 0 | 10.3833 | EN |
| E25-00554 | T-24 | 5005 | Ice detected | STOP | 2025-01-06 17:27 | 2025-01-07 00:07 |   |   | 2025-01-06 17:27 | 2025-01-07 00:07 | 6.6667 |   | 0 | 6.6667 | EN |
| E25-00561 | T-17 | 5005 | Ice detected | STOP | 2025-01-06 18:48 | 2025-01-07 11:40 |   |   | 2025-01-06 18:48 | 2025-01-07 11:40 | 16.8667 |   | 0 | 16.8667 | EN |
| E25-00578 | T-01 | 5005 | Ice detected | STOP | 2025-01-06 19:11 | 2025-01-07 11:17 |   |   | 2025-01-06 19:11 | 2025-01-07 11:17 | 16.1 |   | 0 | 16.1 | EN |
| E25-00603 | T-32 | 5005 | Ice detected | STOP | 2025-01-06 19:47 | 2025-01-07 12:29 |   |   | 2025-01-06 19:47 | 2025-01-07 12:29 | 16.7 |   | 0 | 16.7 | EN |
| E25-00640 | T-28 | 5005 | Ice detected | STOP | 2025-01-06 20:02 | 2025-01-07 17:37 |   |   | 2025-01-06 20:02 | 2025-01-07 17:37 | 21.5833 |   | 0 | 21.5833 | EN |
| E25-00667 | T-16 | 5005 | Ice detected | STOP | 2025-01-06 20:18 | 2025-01-07 16:35 |   |   | 2025-01-06 20:18 | 2025-01-07 16:35 | 20.2833 |   | 0 | 20.2833 | EN |
| E25-00693 | T-23 | 4101 | Wind sensor fault | STOP | 2025-01-07 14:39 | 2025-01-07 15:25 |   |   | 2025-01-07 14:39 | 2025-01-07 15:25 | 0.7667 |   | 0 | 0.7667 | CD |
| E25-00706 | T-21 | 4101 | Wind sensor fault | STOP | 2025-01-07 16:18 | 2025-01-08 00:07 |   |   | 2025-01-07 16:18 | 2025-01-08 00:07 | 7.8167 |   | 0 | 7.8167 | CD |
| E25-00741 | T-22 | 3005 | Yaw motor protection tripped | STOP | 2025-01-07 22:52 | 2025-01-08 06:56 |   |   | 2025-01-07 22:52 | 2025-01-08 06:56 | 8.0667 |   | 0 | 8.0667 | CD |
| E25-00772 | T-10 | 4101 | Wind sensor fault | STOP | 2025-01-08 13:47 | 2025-01-08 15:55 |   |   | 2025-01-08 13:47 | 2025-01-08 15:55 | 2.1333 |   | 0 | 2.1333 | CD |
| E25-00775 | T-23 | 4120 | Safety chain open | STOP | 2025-01-08 15:19 | 2025-01-08 17:11 |   |   | 2025-01-08 15:19 | 2025-01-08 17:11 | 1.8667 |   | 0 | 1.8667 | CD |
| E25-00792 | T-25 | 3020 | Cable unwind | NORMAL | 2025-01-09 12:36 | 2025-01-09 13:11 |   |   | 2025-01-09 12:36 | 2025-01-09 13:11 | 0.5833 |   | 0 | 0.5833 | NC |
| E25-00796 | T-32 | 3010 | Yaw brake pressure low | STOP | 2025-01-09 14:57 | 2025-01-09 18:27 |   |   | 2025-01-09 14:57 | 2025-01-09 18:27 | 3.5 |   | 0 | 3.5 | CD |
| E25-00803 | T-27 | 1112 | Pitch position deviation | STOP | 2025-01-11 04:58 | 2025-01-11 09:36 |   |   | 2025-01-11 04:58 | 2025-01-11 09:36 | 4.6333 |   | 0 | 4.6333 | CD |
| E25-00813 | T-24 | 2604 | Converter cooling pressure low | STOP | 2025-01-11 06:19 | 2025-01-11 18:33 |   |   | 2025-01-11 06:19 | 2025-01-11 18:33 | 12.2333 |   | 0 | 12.2333 | CD |
| E25-00840 | T-31 | 2110 | Gearbox oil temp high - stop | STOP | 2025-01-11 09:41 | 2025-01-11 12:17 |   |   | 2025-01-11 09:41 | 2025-01-11 12:17 | 2.6 |   | 0 | 2.6 | CD |
| E25-00855 | T-17 | 1112 | Pitch position deviation | STOP | 2025-01-11 18:11 | 2025-01-11 19:59 |   |   | 2025-01-11 18:11 | 2025-01-11 19:59 | 1.8 |   | 0 | 1.8 | CD |
| E25-00891 | T-18 | 3020 | Cable unwind | NORMAL | 2025-01-12 06:30 | 2025-01-12 07:09 |   |   | 2025-01-12 06:30 | 2025-01-12 07:09 | 0.65 |   | 0 | 0.65 | NC |
| E25-00892 | T-22 | 4120 | Safety chain open | STOP | 2025-01-12 13:38 | 2025-01-12 16:46 |   |   | 2025-01-12 13:38 | 2025-01-12 16:46 | 3.1333 |   | 0 | 3.1333 | CD |
| E25-00903 | T-06 | 5001 | Low ambient temperature | STOP | 2025-01-12 22:51 | 2025-01-13 16:39 |   |   | 2025-01-12 22:51 | 2025-01-13 16:39 | 17.8 |   | 0 | 17.8 | CD |
| E25-00937 | T-10 | 1112 | Pitch position deviation | STOP | 2025-01-12 23:31 | 2025-01-13 00:42 |   |   | 2025-01-12 23:31 | 2025-01-13 00:42 | 1.1833 |   | 0 | 1.1833 | CD |
| E25-00971 | T-01 | 2604 | Converter cooling pressure low | STOP | 2025-01-13 00:52 | 2025-01-13 03:01 |   |   | 2025-01-13 00:52 | 2025-01-13 03:01 | 2.15 |   | 0 | 2.15 | CD |
| E25-00992 | T-14 | 3010 | Yaw brake pressure low | STOP | 2025-01-13 09:16 | 2025-01-13 12:48 |   |   | 2025-01-13 09:16 | 2025-01-13 12:48 | 3.5333 |   | 0 | 3.5333 | CD |
| E25-01005 | T-06 | 1112 | Pitch position deviation | STOP | 2025-01-13 22:42 | 2025-01-14 00:53 |   |   | 2025-01-13 22:42 | 2025-01-14 00:53 | 2.1833 |   | 0 | 2.1833 | CD |
| E25-01034 | T-29 | 2604 | Converter cooling pressure low | STOP | 2025-01-14 16:33 | 2025-01-14 18:26 |   |   | 2025-01-14 16:33 | 2025-01-14 18:26 | 1.8833 |   | 0 | 1.8833 | CD |
| E25-01057 | T-27 | 4110 | Field bus communication fault | STOP | 2025-01-15 01:26 | 2025-01-15 02:37 |   |   | 2025-01-15 01:26 | 2025-01-15 02:37 | 1.1833 |   | 0 | 1.1833 | CD |
| E25-01081 | T-14 | 1120 | Pitch motor overcurrent | STOP | 2025-01-15 04:40 | 2025-01-15 13:24 |   |   | 2025-01-15 04:40 | 2025-01-15 13:24 | 8.7333 |   | 0 | 8.7333 | CD |
| E25-01087 | T-29 | 4120 | Safety chain open | STOP | 2025-01-15 08:50 | 2025-01-15 14:51 |   |   | 2025-01-15 08:50 | 2025-01-15 14:51 | 6.0167 |   | 0 | 6.0167 | CD |
| E25-01100 | T-11 | 2515 | Generator encoder fault | STOP | 2025-01-15 11:35 | 2025-01-15 15:41 |   |   | 2025-01-15 11:35 | 2025-01-15 15:41 | 4.1 |   | 0 | 4.1 | CD |
| E25-01128 | T-20 | 2601 | Converter desaturation / IGBT fault | STOP | 2025-01-16 01:06 | 2025-01-17 01:08 |   |   | 2025-01-16 01:06 | 2025-01-17 01:08 | 24.0333 |   | 0 | 24.0333 | CD |
| E25-01161 | T-31 | 4002 | Hydraulic pressure low | STOP | 2025-01-16 04:54 | 2025-01-16 11:58 |   |   | 2025-01-16 04:54 | 2025-01-16 11:58 | 7.0667 |   | 0 | 7.0667 | CD |
| E25-01185 | T-02 | 2515 | Generator encoder fault | STOP | 2025-01-16 06:36 | 2025-01-16 14:13 |   |   | 2025-01-16 06:36 | 2025-01-16 14:13 | 7.6167 |   | 0 | 7.6167 | CD |
| E25-01210 | T-01 | 5003 | Wind speed above cut-out | STOP | 2025-01-17 06:05 | 2025-01-17 07:17 |   |   | 2025-01-17 06:05 | 2025-01-17 07:17 | 1.2 |   | 0 | 1.2 | EN |
| E25-01227 | T-16 | 5003 | Wind speed above cut-out | STOP | 2025-01-17 06:05 | 2025-01-17 08:10 |   |   | 2025-01-17 06:05 | 2025-01-17 08:10 | 2.0833 |   | 0 | 2.0833 | EN |
| E25-01253 | T-15 | 5003 | Wind speed above cut-out | STOP | 2025-01-17 06:08 | 2025-01-17 08:54 |   |   | 2025-01-17 06:08 | 2025-01-17 08:54 | 2.7667 |   | 0 | 2.7667 | EN |
| E25-01272 | T-28 | 5003 | Wind speed above cut-out | STOP | 2025-01-17 06:08 | 2025-01-17 11:43 |   |   | 2025-01-17 06:08 | 2025-01-17 11:43 | 5.5833 |   | 0 | 5.5833 | EN |
| E25-01291 | T-02 | 5003 | Wind speed above cut-out | STOP | 2025-01-17 06:12 | 2025-01-17 11:41 |   |   | 2025-01-17 06:12 | 2025-01-17 11:41 | 5.4833 |   | 0 | 5.4833 | EN |

… (1,488 more rows and more columns in the original file)

**Sheet: Weather holds**

| Weather stand-down hours tested against Met Mast M-1 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Section F.4(e): an hour is excluded only if it is in the stand-down log and the hourly mean wind speed was 12.0 m/s or more. |   |   |   |   |   |   |   |   |   |   |   |   |
| Stand-down no. | Event no. | Turbine | Hour starting (CST) | Hourly mean wind (m/s) | Excluded hours | Stand-down no. | Event no. | Turbine | Work stopped | Logged h | Excluded h | Not excluded h |
| SD-25-005 | E25-06568 | T-22 | 2025-03-27 07:00 | 18.3 | 1 | SD-25-005 | E25-06568 | T-22 | Crane assembly | 12 | 11 | 1 |
| SD-25-005 | E25-06568 | T-22 | 2025-03-27 08:00 | 15.7 | 1 | SD-25-007 | E25-06568 | T-22 | Crane assembly | 11 | 3 | 8 |
| SD-25-005 | E25-06568 | T-22 | 2025-03-27 09:00 | 15.5 | 1 | SD-25-009 | E25-06568 | T-22 | Crane assembly | 5 | 3 | 2 |
| SD-25-005 | E25-06568 | T-22 | 2025-03-27 10:00 | 17.1 | 1 | SD-25-012 | E25-06568 | T-22 | Crane - rotor lower | 3 | 1 | 2 |
| SD-25-005 | E25-06568 | T-22 | 2025-03-27 11:00 | 15.7 | 1 | SD-25-014 | E25-06568 | T-22 | Crane - rotor lower | 4 | 1 | 3 |
| SD-25-005 | E25-06568 | T-22 | 2025-03-27 12:00 | 12.9 | 1 | SD-25-015 | E25-06568 | T-22 | Crane - main shaft / brg lift | 6 | 5 | 1 |
| SD-25-005 | E25-06568 | T-22 | 2025-03-27 13:00 | 13.8 | 1 | SD-25-017 | E25-06568 | T-22 | Crane - main shaft / brg lift | 4 | 1 | 3 |
| SD-25-005 | E25-06568 | T-22 | 2025-03-27 14:00 | 12 | 1 | SD-25-020 | E25-06568 | T-22 | Crane - drivetrain set | 1 | 1 | 0 |
| SD-25-005 | E25-06568 | T-22 | 2025-03-27 15:00 | 16 | 1 | SD-25-021 | E25-06568 | T-22 | Crane - drivetrain set | 12 | 4 | 8 |
| SD-25-005 | E25-06568 | T-22 | 2025-03-27 16:00 | 16.4 | 1 | SD-25-023 | E25-06568 | T-22 | Crane - rotor hang | 12 | 12 | 0 |
| SD-25-005 | E25-06568 | T-22 | 2025-03-27 17:00 | 11.3 | 0 | SD-25-026 | E25-06568 | T-22 | Crane - rotor hang | 12 | 11 | 1 |
| SD-25-005 | E25-06568 | T-22 | 2025-03-27 18:00 | 15.3 | 1 | SD-25-028 | E25-11739 | T-17 | Crane assembly | 8 | 0 | 8 |
| SD-25-007 | E25-06568 | T-22 | 2025-03-28 08:00 | 10.1 | 0 | SD-25-030 | E25-11739 | T-17 | Crane assembly | 4 | 0 | 4 |
| SD-25-007 | E25-06568 | T-22 | 2025-03-28 09:00 | 12.2 | 1 | SD-25-032 | E25-11739 | T-17 | Crane - generator lift | 5 | 0 | 5 |
| SD-25-007 | E25-06568 | T-22 | 2025-03-28 10:00 | 11.1 | 0 | SD-25-034 | E25-11739 | T-17 | Crane - generator lift | 4 | 2 | 2 |
| SD-25-007 | E25-06568 | T-22 | 2025-03-28 11:00 | 10.4 | 0 | SD-25-035 | E25-16469 | T-27 | Rope access blade C | 7 | 5 | 2 |
| SD-25-007 | E25-06568 | T-22 | 2025-03-28 12:00 | 11.4 | 0 | SD-25-038 | E25-16469 | T-27 | Rope access blade C | 5 | 0 | 5 |
| SD-25-007 | E25-06568 | T-22 | 2025-03-28 13:00 | 12.3 | 1 | SD-25-040 | E25-16469 | T-27 | Rope access blade C | 4 | 0 | 4 |
| SD-25-007 | E25-06568 | T-22 | 2025-03-28 14:00 | 10.2 | 0 | SD-25-041 | E25-16469 | T-27 | Rope access blade C - laminate | 4 | 1 | 3 |
| SD-25-007 | E25-06568 | T-22 | 2025-03-28 15:00 | 11.3 | 0 | SD-25-043 | E25-16469 | T-27 | Rope access blade C - laminate | 4 | 2 | 2 |
| SD-25-007 | E25-06568 | T-22 | 2025-03-28 16:00 | 10.2 | 0 | SD-25-046 | E25-21088 | T-04 | Crane - blade lower | 5 | 0 | 5 |
| SD-25-007 | E25-06568 | T-22 | 2025-03-28 17:00 | 10.2 | 0 | SD-25-047 | E25-21088 | T-04 | Crane - blade lower | 4 | 0 | 4 |
| SD-25-007 | E25-06568 | T-22 | 2025-03-28 18:00 | 12.4 | 1 | SD-25-050 | E25-21088 | T-04 | Crane - blade re-hang | 7 | 5 | 2 |
| SD-25-009 | E25-06568 | T-22 | 2025-03-29 07:00 | 11.9 | 0 | SD-25-051 | E25-21088 | T-04 | Crane - blade re-hang | 7 | 0 | 7 |
| SD-25-009 | E25-06568 | T-22 | 2025-03-29 08:00 | 11 | 0 | SD-25-054 | E25-23645 | T-09 | Crane assembly | 7 | 5 | 2 |
| SD-25-009 | E25-06568 | T-22 | 2025-03-29 09:00 | 13.7 | 1 | SD-25-056 | E25-23645 | T-09 | Crane assembly | 12 | 10 | 2 |
| SD-25-009 | E25-06568 | T-22 | 2025-03-29 10:00 | 13.1 | 1 | SD-25-057 | E25-23645 | T-09 | Crane - rotor lower | 9 | 5 | 4 |
| SD-25-009 | E25-06568 | T-22 | 2025-03-29 11:00 | 13.7 | 1 | SD-25-059 | E25-23645 | T-09 | Crane - rotor lower | 12 | 11 | 1 |
| SD-25-012 | E25-06568 | T-22 | 2025-04-01 16:00 | 5.8 | 0 | SD-25-061 | E25-23645 | T-09 | Crane - gearbox lift | 12 | 10 | 2 |
| SD-25-012 | E25-06568 | T-22 | 2025-04-01 17:00 | 8.2 | 0 | SD-25-063 | E25-23645 | T-09 | Crane - gearbox lift | 11 | 11 | 0 |
| SD-25-012 | E25-06568 | T-22 | 2025-04-01 18:00 | 12.9 | 1 | SD-25-065 | E25-23645 | T-09 | Crane - rotor hang | 12 | 12 | 0 |
| SD-25-014 | E25-06568 | T-22 | 2025-04-02 09:00 | 6.6 | 0 | SD-25-067 | E25-25849 | T-14 | Hub/nacelle access | 5 | 3 | 2 |
| SD-25-014 | E25-06568 | T-22 | 2025-04-02 10:00 | 10.7 | 0 | SD-25-069 | E25-25849 | T-14 | Uptower hoist | 8 | 0 | 8 |
| SD-25-014 | E25-06568 | T-22 | 2025-04-02 11:00 | 12.4 | 1 | Total |   |   |   | 238 | 135 | 103 |
| SD-25-014 | E25-06568 | T-22 | 2025-04-02 12:00 | 9.4 | 0 |   |   |   |   |   |   |   |
| SD-25-015 | E25-06568 | T-22 | 2025-04-09 07:00 | 15.2 | 1 | Northline deducted 214 h. Its log also lists 24 h at T-27, which it did not deduct because it had excluded the whole event. |   |   |   |   |   |   |
| SD-25-015 | E25-06568 | T-22 | 2025-04-09 08:00 | 14.6 | 1 |   |   |   |   |   |   |   |
| SD-25-015 | E25-06568 | T-22 | 2025-04-09 09:00 | 12.8 | 1 |   |   |   |   |   |   |   |
| SD-25-015 | E25-06568 | T-22 | 2025-04-09 10:00 | 12 | 1 |   |   |   |   |   |   |   |
| SD-25-015 | E25-06568 | T-22 | 2025-04-09 11:00 | 12.1 | 1 |   |   |   |   |   |   |   |
| SD-25-015 | E25-06568 | T-22 | 2025-04-09 12:00 | 10.8 | 0 |   |   |   |   |   |   |   |
| SD-25-017 | E25-06568 | T-22 | 2025-04-11 07:00 | 12 | 1 |   |   |   |   |   |   |   |
| SD-25-017 | E25-06568 | T-22 | 2025-04-11 08:00 | 10.3 | 0 |   |   |   |   |   |   |   |
| SD-25-017 | E25-06568 | T-22 | 2025-04-11 09:00 | 7.5 | 0 |   |   |   |   |   |   |   |
| SD-25-017 | E25-06568 | T-22 | 2025-04-11 10:00 | 7.1 | 0 |   |   |   |   |   |   |   |
| SD-25-020 | E25-06568 | T-22 | 2025-04-13 08:00 | 12.3 | 1 |   |   |   |   |   |   |   |
| SD-25-021 | E25-06568 | T-22 | 2025-04-14 07:00 | 14.5 | 1 |   |   |   |   |   |   |   |
| SD-25-021 | E25-06568 | T-22 | 2025-04-14 08:00 | 11.3 | 0 |   |   |   |   |   |   |   |
| SD-25-021 | E25-06568 | T-22 | 2025-04-14 09:00 | 12.4 | 1 |   |   |   |   |   |   |   |
| SD-25-021 | E25-06568 | T-22 | 2025-04-14 10:00 | 11.4 | 0 |   |   |   |   |   |   |   |
| SD-25-021 | E25-06568 | T-22 | 2025-04-14 11:00 | 5.7 | 0 |   |   |   |   |   |   |   |
| SD-25-021 | E25-06568 | T-22 | 2025-04-14 12:00 | 7.8 | 0 |   |   |   |   |   |   |   |
| SD-25-021 | E25-06568 | T-22 | 2025-04-14 13:00 | 6.9 | 0 |   |   |   |   |   |   |   |
| SD-25-021 | E25-06568 | T-22 | 2025-04-14 14:00 | 5.6 | 0 |   |   |   |   |   |   |   |
| SD-25-021 | E25-06568 | T-22 | 2025-04-14 15:00 | 7 | 0 |   |   |   |   |   |   |   |
| SD-25-021 | E25-06568 | T-22 | 2025-04-14 16:00 | 8.7 | 0 |   |   |   |   |   |   |   |
| SD-25-021 | E25-06568 | T-22 | 2025-04-14 17:00 | 12.5 | 1 |   |   |   |   |   |   |   |

… (181 more rows in the original file)

**Sheet: Bridge**

| How each issue moves Annual Availability |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Working sheet for the Summary. Change in hours by turbine and issue, from the Schedule sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Change in Contractor Downtime h |   |   |   |   |   |   |   |   |   |   | Change in Excluded Hours |   |   |   |
| Turbine | Issue 1 | Issue 2 | Issue 3 | Issue 4 | Issue 5 | Issue 6 | Issue 7 | Issue 8 | Issue 9 | Issue 10 | Issue 11 | Issue 1 | Issue 2 | Issue 3 | Issue 4 |
| T-01 | 0 | 0 | 0 | 0 | 19.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| T-02 | 0 | 13.7 | 0 | 13.8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -13.7 | 0 | -13.8 |
| T-03 | 0 | 0 | 0 | 15.3 | 9.6 | 0 | 35.6833 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -15.3 |
| T-04 | 0 | 0 | 0 | 0 | 0 | 18 | 0 | 0 | 20.9167 | 0 | 0 | 0 | 0 | 0 | 0 |
| T-05 | 0 | 15.4 | 0 | 0 | 0 | 0 | 0 | 22.5 | 0 | -11.4833 | -5.4166 | 0 | -15.4 | 0 | 0 |
| T-06 | 0 | 80.8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -80.8 | 0 | 0 |
| T-07 | 0 | 0 | 0 | 9.2 | 41.7 | 0 | 15.7708 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -9.2 |
| T-08 | 0 | 0 | 45.5 | 0 | 27.3 | 0 | 0 | 0 | 0 | 0 | -17.9501 | 0 | 0 | -45.5 | 0 |
| T-09 | 0 | 0 | 0 | 0 | 0 | 11 | 101.885 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| T-10 | 0 | 20.3 | 0 | 22.2 | 42.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -20.3 | 0 | -22.2 |
| T-11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11.7667 | 0 | -28.6167 | 0 | 0 | 0 | 0 |
| T-12 | 0 | 11.3 | 0 | 0 | 0 | 0 | 23.125 | 0 | 0 | 0 | 0 | 0 | -11.3 | 0 | 0 |
| T-13 | 0 | 0 | 0 | 14.6 | 22.8 | 0 | 24.2708 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -14.6 |
| T-14 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | -12.2333 | 0 | 0 | 0 | 0 |
| T-15 | 0 | 9.5 | 0 | 0 | 8.1833 | 0 | 26.57 | 0 | 14.3167 | 0 | 0 | 0 | -9.5 | 0 | 0 |
| T-16 | 0 | 0 | 0 | 17.1 | 31.4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -17.1 |
| T-17 | 0 | 0 | 0 | 0 | 0 | 19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| T-18 | 0 | 0 | 0 | 37.5 | 26.7 | 0 | 23.88 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -37.5 |
| T-19 | 0 | 0 | 99.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -40.6167 | 0 | 0 | -99.6 | 0 |
| T-20 | 0 | 57.7 | 0 | 0 | 6.4 | 0 | 33.1683 | 0 | 0 | 0 | 0 | 0 | -57.7001 | 0 | 0 |
| T-21 | 0 | 0 | 0 | 0 | 5.9 | 0 | 0 | 27.8 | 9.8 | 0 | 0 | 0 | 0 | 0 | 0 |
| T-22 | 0 | 0 | 0 | 0 | 0 | 29 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| T-23 | 0 | 0 | 0 | 10.7 | 0 | 0 | 0 | 31.2 | 0 | 0 | 0 | 0 | 0 | 0 | -10.7 |
| T-24 | 0 | 0 | 0 | 12.8833 | 44.2 | 0 | 91.9833 | 0 | 0 | 0 | -5.1 | 0 | 0 | 0 | -12.8834 |
| T-25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| T-26 | 0 | 8.2 | 0 | 0 | 7.8 | 0 | 0 | 0 | 18.4 | 0 | 0 | 0 | -8.2 | 0 | 0 |
| T-27 | 344.65 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -344.65 | 0 | 0 | 0 |
| T-28 | 0 | 16.2 | 0 | 23.6 | 0 | 0 | 46.095 | 0 | 0 | 0 | 0 | 0 | -16.2 | 0 | -23.6 |
| T-29 | 0 | 0 | 0 | 0 | 23.2 | 0 | 0 | 0 | 19.6167 | 0 | -8.0166 | 0 | 0 | 0 | 0 |
| T-30 | 0 | 0 | 72.4 | 0 | 25.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -72.4 | 0 |
| T-31 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -15.6 | 0 | 0 | 0 | 0 | 0 |
| T-32 | 0 | 18.6 | 0 | 0 | 18.9 | 0 | 71.4167 | 0 | 14.5333 | 0 | 0 | 0 | -18.6 | 0 | 0 |
| T-33 | 0 | 12.1 | 0 | 18.4 | 0 | 0 | 42.0867 | 0 | 0 | 0 | 0 | 0 | -12.1 | 0 | -18.4 |
| Total or mean | 344.65 | 263.8 | 217.5 | 195.283 | 361.583 | 87.0001 | 535.935 | 81.5 | 109.35 | -27.0833 | -117.95 | -344.65 | -263.8 | -217.5 | -195.283 |

… (more columns in the original file)

**Sheet: Inputs**

| Exhibit F values used in the formulas |   |   |   |
|---|---|---|---|
| Change a value here and the whole workbook follows. |   |   |   |
| Item | Value | Unit | Exhibit F |
| Guaranteed Availability | 0.97 |   | F.2 |
| Period Hours | 8760 | h | F.1 |
| Start of Contract Year | 2025-01-01 | CST | F.1 |
| End of Contract Year | 2026-01-01 | CST (24:00 on December 31) | F.1 |
| Limit after grid, BOP or Owner release | 4 | h | F.4(a), (b), (c) |
| Low temperature threshold | -30 | °C, hourly mean, below | F.4(d)(i) |
| Allowance after last hour below threshold | 6 | h | F.4(d)(i) |
| Weather hold wind threshold | 12 | m/s, hourly mean, or more | F.4(e) |
| Scheduled Maintenance allowance | 60 | h per turbine | F.4(f) |
| Liquidated damages rate | 26 | \$ per MWh | F.7(a) |
| Annual Fee 2025 | 1927200 | \$ | Schedule F-2 |
| Damages cap, share of Annual Fee | 0.2 |   | F.7(b) |
| Individual turbine limit | 0.92 |   | F.8 |
| Sources |   |   |   |
| Exhibit F (conformed copy, Amendment 2). |   |   |   |
| Event log: MCW\_SCADA\_event\_log\_2025.csv, 1,545 events. Start and end times (whole minutes) are used, not the rounded Duration\_h column. |   |   |   |
| Northline figures: Northline\_2025\_Availability\_Statement.xlsx, sheets Events and Weather stand-downs. |   |   |   |
| Operations Log and revenue meter: SPPC\_operations\_log\_2025.xlsx. |   |   |   |
| Wind and temperature: MCW\_met\_mast\_M1\_hourly\_2025.csv, hourly means (not the hourly maximum). |   |   |   |
| Turbine systems: MCW\_alarm\_codes.xlsx. |   |   |   |

**Sheet: Ops log**

| Owner's Operations Log 2025, as recorded |   |   |   |   |   |
|---|---|---|---|---|---|
| Log ref | Start | Released / restored | Type | Turbines affected | Entry |
| OL-25-002 | 2025-02-11 09:00 | 2025-02-11 11:30 | Info | None | Met mast M-1 data check, no turbines stopped. |
| OL-25-006 | 2025-03-05 04:38 | 2025-03-05 08:52 | Grid | All | 230 kV line tripped on galloping, blizzard. TO restored 08:52. |
| OL-25-011 | 2025-03-23 00:30 | 2025-03-23 06:10 | Curtailment | All | TO limit 40% of nameplate, all turbines held by plant controller. |
| OL-25-012 | 2025-04-06 01:10 | 2025-04-06 08:35 | Curtailment | Feeders A, B | Dispatch instruction from TO to zero output, congestion. |
| OL-25-017 | 2025-04-09 08:00 | 2025-04-09 17:00 | Info | None | Road grading at T-14 crane pad, no turbines stopped by SPPC. |
| OL-25-020 | 2025-04-14 10:20 | 2025-04-14 18:45 | Owner stop | T-25 to T-28 | Whooping crane sighting, 3 birds, N wetland. Stopped per site protocol. |
| OL-25-023 | 2025-04-19 22:40 | 2025-04-20 06:15 | Curtailment | Feeders C, D | Dispatch instruction from TO to zero output, congestion. |
| OL-25-027 | 2025-04-22 07:50 | 2025-04-22 15:05 | Owner stop | T-30 to T-33 | Whooping crane sighting, 2 birds. Biologist cleared 15:05. |
| OL-25-029 | 2025-05-04 00:25 | 2025-05-04 05:50 | Curtailment | Feeder B | Dispatch instruction from TO to zero output, congestion. |
| OL-25-034 | 2025-05-13 07:30 | 2025-05-13 16:45 | BOP | Feeder A | Planned outage, feeder A breaker relay replacement. |
| OL-25-035 | 2025-06-03 13:00 | 2025-06-03 14:30 | Info | None | Annual fire dept walkdown at O&amp;M building. |
| OL-25-037 | 2025-06-11 09:30 | 2025-06-11 12:10 | Owner stop | T-01 | SPPC board and member tour. |
| OL-25-039 | 2025-06-20 23:16 | 2025-06-21 18:04 | Grid | All | Storm damage to 230 kV line, two structures down. Backfeed restored by TO 18:04. |
| OL-25-042 | 2025-07-08 13:21 | 2025-07-11 02:40 | BOP | Feeder C | 34.5 kV cable splice failure between T-19 and T-20. Splice replaced, VLF tested, re-energized. |
| OL-25-045 | 2025-07-15 06:10 | 2025-07-15 10:25 | Owner stop | T-14, T-15 | Aerial spraying, landowner request. |
| OL-25-046 | 2025-07-29 06:30 | 2025-07-29 09:55 | Owner stop | T-18, T-19, T-21 | Aerial spraying, landowner request. |
| OL-25-047 | 2025-08-06 07:15 | 2025-08-06 18:20 | Owner stop | T-05 | Stopped for SPPC drone blade inspection and tower weld NDE by our consultant. |
| OL-25-048 | 2025-08-07 07:10 | 2025-08-07 15:30 | Owner stop | T-06 | Stopped for SPPC drone blade inspection and tower weld NDE by our consultant. |
| OL-25-049 | 2025-08-11 02:26 | 2025-08-18 15:10 | BOP | T-12 | Pad-mount transformer PMT-12 internal fault, spare unit set and terminated. |
| OL-25-050 | 2025-08-26 09:00 | 2025-08-26 15:00 | Info | None | Cap bank 1 inspection, out of service, no effect on turbines. |
| OL-25-055 | 2025-09-04 12:45 | 2025-09-04 15:20 | Owner stop | T-01 | Valley City high school science tour. |
| OL-25-056 | 2025-09-16 07:05 | 2025-09-16 13:10 | BOP | All | Main transformer oil sampling and 230 kV breaker timing test, site de-energized. |
| OL-25-060 | 2025-10-02 17:52 | 2025-10-03 15:34 | BOP | Feeder D | Junction box JB-D3 elbow failure, replaced. |
| OL-25-064 | 2025-10-11 02:05 | 2025-10-11 07:30 | Curtailment | Feeders A, C | Dispatch instruction from TO to zero output, congestion. |
| OL-25-066 | 2025-10-14 09:05 | 2025-10-14 17:30 | Owner stop | T-01, T-02, T-03 | Whooping crane sighting, 5 birds feeding in corn stubble. |
| OL-25-068 | 2025-10-17 08:15 | 2025-10-17 13:40 | Owner stop | T-25 to T-29 | Whooping crane sighting, 4 birds. |
| OL-25-071 | 2025-10-26 03:15 | 2025-10-26 09:40 | Curtailment | All | TO limit 50% of nameplate, all turbines held by plant controller. |
| OL-25-073 | 2025-11-04 21:43 | 2025-11-05 12:20 | BOP | T-31 | PMT-31 low oil level trip, topped up and gasket replaced by SPPC line crew. |
| OL-25-078 | 2025-11-16 23:20 | 2025-11-17 04:45 | Curtailment | Feeders B, D | Dispatch instruction from TO to zero output, congestion. |
| OL-25-079 | 2025-11-19 10:00 | 2025-11-19 12:00 | Info | None | SCADA historian patch, control not affected. |
| OL-25-084 | 2025-12-18 11:47 | 2025-12-18 16:29 | Grid | All | POI voltage collapse, TO reclosed 16:29. |

**Sheet: Met data**

| Met Mast M-1 hourly means |   |   |
|---|---|---|
| Each value applies to the clock hour that starts at its timestamp. |   |   |
| Hour starting (CST) | Wind speed 90 m, mean (m/s) | Temperature 87 m, mean (°C) |
| 2025-01-01 | 10.4 | -15.5 |
| 2025-01-01 01:00 | 10.1 | -16.1 |
| 2025-01-01 02:00 | 12.7 | -17.5 |
| 2025-01-01 03:00 | 10.3 | -18.9 |
| 2025-01-01 04:00 | 11.9 | -20.6 |
| 2025-01-01 05:00 | 12.5 | -19.8 |
| 2025-01-01 06:00 | 14.6 | -19.8 |
| 2025-01-01 07:00 | 14 | -18.8 |
| 2025-01-01 08:00 | 11 | -17.3 |
| 2025-01-01 09:00 | 11.2 | -15.9 |
| 2025-01-01 10:00 | 9.5 | -15.1 |
| 2025-01-01 11:00 | 13.5 | -13.7 |
| 2025-01-01 12:00 | 14.8 | -12.2 |
| 2025-01-01 13:00 | 13.9 | -10.8 |
| 2025-01-01 14:00 | 15.6 | -11.4 |
| 2025-01-01 15:00 | 18.3 | -11.5 |
| 2025-01-01 16:00 | 19.9 | -12.3 |
| 2025-01-01 17:00 | 16.5 | -10.3 |
| 2025-01-01 18:00 | 16.6 | -11.4 |
| 2025-01-01 19:00 | 18.9 | -10.8 |
| 2025-01-01 20:00 | 18 | -13.1 |
| 2025-01-01 21:00 | 20 | -14.4 |
| 2025-01-01 22:00 | 16.6 | -16.6 |
| 2025-01-01 23:00 | 18 | -16.6 |
| 2025-01-02 | 16.6 | -15.6 |
| 2025-01-02 01:00 | 18 | -17.4 |
| 2025-01-02 02:00 | 17.8 | -16.7 |
| 2025-01-02 03:00 | 18 | -16.3 |
| 2025-01-02 04:00 | 18.4 | -15.7 |
| 2025-01-02 05:00 | 21.5 | -16.2 |
| 2025-01-02 06:00 | 20.5 | -16.2 |
| 2025-01-02 07:00 | 21.1 | -15.4 |
| 2025-01-02 08:00 | 20.9 | -14 |
| 2025-01-02 09:00 | 20.2 | -12.9 |
| 2025-01-02 10:00 | 18.8 | -11.5 |
| 2025-01-02 11:00 | 15.3 | -11 |
| 2025-01-02 12:00 | 16 | -9.6 |
| 2025-01-02 13:00 | 12.4 | -8.4 |
| 2025-01-02 14:00 | 13.2 | -9.4 |
| 2025-01-02 15:00 | 14.7 | -9.5 |
| 2025-01-02 16:00 | 17.5 | -9.4 |
| 2025-01-02 17:00 | 19.5 | -8.8 |
| 2025-01-02 18:00 | 20.7 | -7.7 |
| 2025-01-02 19:00 | 17.6 | -10.8 |
| 2025-01-02 20:00 | 17.2 | -10.7 |
| 2025-01-02 21:00 | 19 | -13.7 |
| 2025-01-02 22:00 | 18.1 | -14.9 |
| 2025-01-02 23:00 | 18.9 | -18.3 |
| 2025-01-03 | 17 | -18.1 |
| 2025-01-03 01:00 | 16 | -19.4 |
| 2025-01-03 02:00 | 18.8 | -17.5 |
| 2025-01-03 03:00 | 16.9 | -17.4 |
| 2025-01-03 04:00 | 14.2 | -16.9 |
| 2025-01-03 05:00 | 15.5 | -16.1 |
| 2025-01-03 06:00 | 14 | -14.1 |
| 2025-01-03 07:00 | 12.4 | -13 |
| 2025-01-03 08:00 | 14 | -13 |

… (8,703 more rows in the original file)

## Northline\_F9\_objection\_letter\_2025.docx

[Open the file](output/Northline_F9_objection_letter_2025.docx) · Word document, 55 KB

**Sheyenne Prairie Power Cooperative**

4115 38th Street South, Fargo, ND 58104

February \_\_\_, 2026

Henry Garcia  
Contract Manager  
Northline Turbine Services, LLC  
2240 Industrial Park Road  
Jamestown, ND 58401

**Maple Coulee Wind: notice of objection to the 2025 availability statement (Section F.9) and notice of turbines below 92.0% (Section F.8)**  
Agreement MCW-SMA-2021-04, Exhibit F

Dear Mr. Garcia,

We received Northline's 2025 availability statement on January 28, 2026. Sheyenne Prairie Power Cooperative (SPPC) objects to it under Section F.9(b). By our calculation, Annual Availability for 2025 was **96.51%**, not 97.23%. That is below the Guaranteed Availability of 97.00%, and liquidated damages of **\$46,729.74** are due.

Section F.7(a): (97.00 - 96.51) / 96.51 x 353,994.3 MWh x \$26.00 per MWh = \$46,729.74. The energy is the 2025 net delivery at revenue meter RM-230-1. The amount is below the F.7(b) cap of \$385,440.

##### Items in dispute

Schedule 1 lists the 107 events we treat differently, with the hours on each side and the provision of Exhibit F we rely on. They fall into these groups:

| **Issue**                        | **Events** | **Change in Contractor Downtime (h)** | **Exhibit F**  | **Reason**                                                                                                   |
|----------------------------------|------------|---------------------------------------|----------------|--------------------------------------------------------------------------------------------------------------|
| Lightning damage at T-27         | 1          | +344.65                               | F.4(g), F.4(e) | The stroke was 87 kA. Force Majeure requires more than 200 kA.                                               |
| Low temperature stops            | 16         | +263.80                               | F.4(d)(i)      | Five stops at T-06 had no hour below -30.0 °C at Met Mast M-1. Eleven stops ran past the six-hour allowance. |
| Grid alarms, codes 3101 and 3102 | 9          | +217.50                               | F.4(a), F.6(f) | The Operations Log has no grid event for these alarms at T-08, T-19 and T-30.                                |
| Late restart after outages       | 11         | +195.28                               | F.4(a), F.4(b) | Returned to service more than four hours after restoration.                                                  |
| Manual stops by Northline        | 16         | +361.58                               | F.4(c), F.5(a) | Manual stops with no Owner request in the Operations Log.                                                    |
| Weather holds below 12.0 m/s     | 5          | +87.00                                | F.4(e)         | 87 of the 214 hours deducted had mean wind below 12.0 m/s.                                                   |
| Power limits                     | 13         | +535.94                               | F.5(b)         | A turbine held to reduced output by a fault counts for the lost share of output.                             |
| Communication loss               | 3          | +81.50                                | F.6(d)         | The energy counter at T-05, T-21 and T-23 did not advance.                                                   |
| Scheduled Maintenance above 60 h | 15         | +109.35                               | F.4(f), F.5(c) | Seven turbines exceeded the 60-hour allowance.                                                               |
| Owner and Balance of Plant stops | 2          | -27.08                                | F.4(b), F.4(c) | In your favor: we stopped T-05 for inspection, and our transformer took out T-31.                            |
| Overlapping events               | 16         | -117.95                               | F.6(a)         | In your favor: hours counted under two events at once.                                                       |
| **Total**                        | **107**    | **+2,051.57**                         | ** **          | ** **                                                                                                        |

With these corrections, Contractor Downtime for the 33 turbines is 9,765.80 hours against 7,714.23 in your statement, and Excluded Hours are 8,653.28 against 10,243.98. Schedule 2 gives the availability of each turbine.

**T-27 blade damage (E25-16469).** Your cover letter gives a peak current of 87 kA for the strike. The Turbines are designed for lightning protection level I, and Section F.4(g) makes a strike Force Majeure only above 200 kA. The stop is Contractor Downtime. We have excluded the 8 stand-down hours that meet the 12.0 m/s test in Section F.4(e), which leaves 344.65 hours.

##### Notice under Section F.8

Two turbines were below 92.0% in 2025: **T-09 at 91.54%** and **T-22 at 89.02%**. This letter is our notice for both. Please deliver a written root cause analysis and corrective action plan for each turbine within 45 days of this notice.

You have already said you will send an analysis for T-22, which had its main bearing replaced. Your statement shows T-09 at 92.87%. The difference comes mainly from two gearbox oil temperature limits (E25-15258 and E25-19102, 101.89 hours together) that you did not count. Please cover both limits in the T-09 analysis, along with the gearbox exchange (E25-23645, 534.68 hours).

##### Next steps

Section F.9(d) requires us to meet within 15 days after this notice to settle the disputed items. Please send me dates that work for you. Once the amount is agreed we will issue an invoice, payable within 45 days.

Sincerely,

Kimberly Cole  
Generation Engineering Manager  
Sheyenne Prairie Power Cooperative  
k.cole@sheyenneprairiepower.coop

Enclosures: Schedule 1, Disputed events. Schedule 2, Availability by turbine. Schedule 3, Weather stand-down hours.

#### Schedule 1: Disputed events, Contract Year 2025

CD is Contractor Downtime and EH is Excluded Hours, in hours. Weather holds are part of EH. A plus sign means more Contractor Downtime than in the Northline statement. Groups 10 and 11 are corrections in Northline's favor. Times are Central Standard Time.

[TABLE]

#### Schedule 2: Availability by turbine, Contract Year 2025

A = 1 - CD / (8,760 - EH), Section F.3(a). Annual Availability is the mean of the 33 turbines, Section F.3(b).

| **Turbine**             | **SPPC CD (h)** | **SPPC EH (h)** | **SPPC availability** | **Northline CD (h)** | **Northline EH (h)** | **Northline availability** | **Difference (points)** | **Section F.8** |
|-------------------------|-----------------|-----------------|-----------------------|----------------------|----------------------|----------------------------|-------------------------|-----------------|
| T-01                    | 161.95          | 308.63          | 98.08%                | 142.45               | 328.13               | 98.31%                     | -0.23                   |                 |
| T-02                    | 190.68          | 213.58          | 97.77%                | 163.18               | 241.08               | 98.08%                     | -0.32                   |                 |
| T-03                    | 134.47          | 208.80          | 98.43%                | 73.88                | 233.70               | 99.13%                     | -0.71                   |                 |
| T-04                    | 355.30          | 297.33          | 95.80%                | 316.38               | 336.25               | 96.24%                     | -0.44                   |                 |
| T-05                    | 175.47          | 243.15          | 97.94%                | 154.47               | 247.07               | 98.19%                     | -0.25                   |                 |
| T-06                    | 187.95          | 247.40          | 97.79%                | 107.15               | 328.20               | 98.73%                     | -0.94                   |                 |
| T-07                    | 337.00          | 242.93          | 96.04%                | 270.33               | 293.83               | 96.81%                     | -0.76                   |                 |
| T-08                    | 224.50          | 227.80          | 97.37%                | 169.65               | 300.60               | 97.99%                     | -0.63                   |                 |
| **T-09**                | **714.44**      | **312.60**      | **91.54%**            | **601.55**           | **323.60**           | **92.87%**                 | **-1.33**               | **Below 92.0%** |
| T-10                    | 246.00          | 186.68          | 97.13%                | 160.60               | 272.08               | 98.11%                     | -0.98                   |                 |
| T-11                    | 222.05          | 180.00          | 97.41%                | 238.90               | 191.77               | 97.21%                     | +0.20                   |                 |
| T-12                    | 139.64          | 437.75          | 98.32%                | 105.22               | 457.23               | 98.73%                     | -0.41                   |                 |
| T-13                    | 239.42          | 235.05          | 97.19%                | 177.75               | 272.45               | 97.91%                     | -0.71                   |                 |
| T-14                    | 416.20          | 228.23          | 95.12%                | 418.43               | 243.67               | 95.09%                     | +0.04                   |                 |
| T-15                    | 207.99          | 262.08          | 97.55%                | 149.42               | 294.08               | 98.24%                     | -0.68                   |                 |
| T-16                    | 265.42          | 255.73          | 96.88%                | 216.92               | 304.23               | 97.43%                     | -0.56                   |                 |
| T-17                    | 501.52          | 316.75          | 94.06%                | 482.52               | 335.75               | 94.27%                     | -0.21                   |                 |
| T-18                    | 248.83          | 299.35          | 97.06%                | 160.75               | 363.55               | 98.09%                     | -1.03                   |                 |
| T-19                    | 347.30          | 285.85          | 95.90%                | 288.32               | 385.45               | 96.56%                     | -0.66                   |                 |
| T-20                    | 281.22          | 292.88          | 96.68%                | 183.95               | 365.88               | 97.81%                     | -1.13                   |                 |
| T-21                    | 168.80          | 294.73          | 98.01%                | 125.30               | 318.83               | 98.52%                     | -0.51                   |                 |
| **T-22**                | **921.75**      | **364.97**      | **89.02%**            | **892.75**           | **401.67**           | **89.32%**                 | **-0.30**               | **Below 92.0%** |
| T-23                    | 263.13          | 232.88          | 96.91%                | 221.23               | 243.58               | 97.40%                     | -0.49                   |                 |
| T-24                    | 286.32          | 248.88          | 96.64%                | 142.35               | 305.97               | 98.32%                     | -1.68                   |                 |
| T-25                    | 186.42          | 197.77          | 97.82%                | 186.42               | 197.77               | 97.82%                     | 0.00                    |                 |
| T-26                    | 219.68          | 308.28          | 97.40%                | 185.28               | 342.68               | 97.80%                     | -0.40                   |                 |
| T-27                    | 459.78          | 190.20          | 94.63%                | 115.13               | 534.85               | 98.60%                     | -3.97                   |                 |
| T-28                    | 235.31          | 284.95          | 97.22%                | 149.42               | 324.75               | 98.23%                     | -1.01                   |                 |
| T-29                    | 362.23          | 237.87          | 95.75%                | 327.43               | 280.68               | 96.14%                     | -0.39                   |                 |
| T-30                    | 313.72          | 266.83          | 96.31%                | 216.22               | 364.33               | 97.42%                     | -1.12                   |                 |
| T-31                    | 196.70          | 226.32          | 97.70%                | 212.30               | 210.72               | 97.52%                     | +0.18                   |                 |
| T-32                    | 371.00          | 241.65          | 95.64%                | 247.55               | 293.68               | 97.08%                     | -1.43                   |                 |
| T-33                    | 183.62          | 275.35          | 97.84%                | 111.03               | 305.85               | 98.69%                     | -0.85                   |                 |
| **Total**               | **9,765.80**    | **8,653.28**    | ** **                 | **7,714.23**         | **10,243.98**        | ** **                      | ** **                   | ** **           |
| **Annual Availability** | ** **           | ** **           | **96.51%**            | ** **                | ** **                | **97.23%**                 | **-0.72**               | ** **           |

#### Schedule 3: Weather stand-down hours, Section F.4(e)

Hours are excluded where the Met Mast M-1 hourly mean wind speed was 12.0 m/s or more. The other hours remain Contractor Downtime. Northline listed the T-27 entries but did not deduct them, because it had excluded the whole event.

| **Stand-down** | **Event no.** | **Turbine** | **Date** | **Logged (CST)** | **Logged h** | **Excluded h** | **Not excluded h** | **Hours excluded**                    |
|----------------|---------------|-------------|----------|------------------|--------------|----------------|--------------------|---------------------------------------|
| SD-25-005      | E25-06568     | T-22        | Mar 27   | 07:00-19:00      | 12           | 11             | 1                  | 07:00-17:00, 18:00-19:00              |
| SD-25-007      | E25-06568     | T-22        | Mar 28   | 08:00-19:00      | 11           | 3              | 8                  | 09:00-10:00, 13:00-14:00, 18:00-19:00 |
| SD-25-009      | E25-06568     | T-22        | Mar 29   | 07:00-12:00      | 5            | 3              | 2                  | 09:00-12:00                           |
| SD-25-012      | E25-06568     | T-22        | Apr 1    | 16:00-19:00      | 3            | 1              | 2                  | 18:00-19:00                           |
| SD-25-014      | E25-06568     | T-22        | Apr 2    | 09:00-13:00      | 4            | 1              | 3                  | 11:00-12:00                           |
| SD-25-015      | E25-06568     | T-22        | Apr 9    | 07:00-13:00      | 6            | 5              | 1                  | 07:00-12:00                           |
| SD-25-017      | E25-06568     | T-22        | Apr 11   | 07:00-11:00      | 4            | 1              | 3                  | 07:00-08:00                           |
| SD-25-020      | E25-06568     | T-22        | Apr 13   | 08:00-09:00      | 1            | 1              | 0                  | 08:00-09:00                           |
| SD-25-021      | E25-06568     | T-22        | Apr 14   | 07:00-19:00      | 12           | 4              | 8                  | 07:00-08:00, 09:00-10:00, 17:00-19:00 |
| SD-25-023      | E25-06568     | T-22        | Apr 15   | 07:00-19:00      | 12           | 12             | 0                  | 07:00-19:00                           |
| SD-25-026      | E25-06568     | T-22        | Apr 16   | 07:00-19:00      | 12           | 11             | 1                  | 07:00-13:00, 14:00-19:00              |
| SD-25-028      | E25-11739     | T-17        | May 28   | 07:00-15:00      | 8            | 0              | 8                  | None                                  |
| SD-25-030      | E25-11739     | T-17        | May 29   | 07:00-11:00      | 4            | 0              | 4                  | None                                  |
| SD-25-032      | E25-11739     | T-17        | May 30   | 08:00-13:00      | 5            | 0              | 5                  | None                                  |
| SD-25-034      | E25-11739     | T-17        | May 31   | 15:00-19:00      | 4            | 2              | 2                  | 15:00-16:00, 18:00-19:00              |
| SD-25-035      | E25-16469     | T-27        | Jul 31   | 07:00-14:00      | 7            | 5              | 2                  | 07:00-08:00, 10:00-14:00              |
| SD-25-038      | E25-16469     | T-27        | Aug 1    | 09:00-14:00      | 5            | 0              | 5                  | None                                  |
| SD-25-040      | E25-16469     | T-27        | Aug 2    | 08:00-12:00      | 4            | 0              | 4                  | None                                  |
| SD-25-041      | E25-16469     | T-27        | Aug 3    | 12:00-16:00      | 4            | 1              | 3                  | 14:00-15:00                           |
| SD-25-043      | E25-16469     | T-27        | Aug 4    | 12:00-16:00      | 4            | 2              | 2                  | 14:00-16:00                           |
| SD-25-046      | E25-21088     | T-04        | Sep 28   | 07:00-12:00      | 5            | 0              | 5                  | None                                  |
| SD-25-047      | E25-21088     | T-04        | Sep 29   | 08:00-12:00      | 4            | 0              | 4                  | None                                  |
| SD-25-050      | E25-21088     | T-04        | Sep 30   | 10:00-17:00      | 7            | 5              | 2                  | 11:00-15:00, 16:00-17:00              |
| SD-25-051      | E25-21088     | T-04        | Oct 1    | 08:00-15:00      | 7            | 0              | 7                  | None                                  |
| SD-25-054      | E25-23645     | T-09        | Oct 28   | 07:00-14:00      | 7            | 5              | 2                  | 07:00-12:00                           |
| SD-25-056      | E25-23645     | T-09        | Nov 3    | 07:00-19:00      | 12           | 10             | 2                  | 07:00-11:00, 13:00-19:00              |
| SD-25-057      | E25-23645     | T-09        | Nov 4    | 07:00-16:00      | 9            | 5              | 4                  | 07:00-10:00, 11:00-12:00, 14:00-15:00 |
| SD-25-059      | E25-23645     | T-09        | Nov 5    | 07:00-19:00      | 12           | 11             | 1                  | 07:00-13:00, 14:00-19:00              |
| SD-25-061      | E25-23645     | T-09        | Nov 6    | 07:00-19:00      | 12           | 10             | 2                  | 07:00-17:00                           |
| SD-25-063      | E25-23645     | T-09        | Nov 8    | 08:00-19:00      | 11           | 11             | 0                  | 08:00-19:00                           |
| SD-25-065      | E25-23645     | T-09        | Nov 11   | 07:00-19:00      | 12           | 12             | 0                  | 07:00-19:00                           |
| SD-25-067      | E25-25849     | T-14        | Nov 16   | 10:00-15:00      | 5            | 3              | 2                  | 11:00-13:00, 14:00-15:00              |
| SD-25-069      | E25-25849     | T-14        | Nov 17   | 09:00-17:00      | 8            | 0              | 8                  | None                                  |
| **Total**      | ** **         | ** **       | ** **    | ** **            | **238**      | **135**        | **103**            | ** **                                 |
