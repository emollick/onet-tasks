# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Dairy\_Road\_Air\_Report\_Calculations\_Dec2025-May2026.xlsx

[Open the file](output/Dairy_Road_Air_Report_Calculations_Dec2025-May2026.xlsx) · Excel workbook, 421 KB

**Sheet: Start here**

| Dairy Road Peaking Station: calculations behind the semiannual air report |   |
|---|---|
| December 1, 2025 to May 31, 2026. Permit 0251187-011-AV. All times are Eastern Standard Time (DAHS time) unless a column says plant clock. |   |
| To trace a number | Open Summary, find the figure, go to the sheet named in its last column. On the hourly sheets, column A gives the line number in the original DAHS file. |
| CT-1 hourly, CT-2 hourly | Each operating hour, the 4-hour average and its limit. Red rows are excess emissions. Grey rows have no valid reading. |
| CT-1 24-hour, CT-2 24-hour | One row per day: the block average, its limit and the hours left out. |
| CEMS downtime, Daily calibrations | Each outage, and a re-test of all 370 calibration checks. |
| Fuel oil hours, Fuel sulfur, Engine hours | Records behind Sections 1, 5 and 6 of the report. |
| Event evidence | The log entries behind each deviation, side by side in plant clock and DAHS time. |
| Checks | What changes if a different method is used, and what does not. |
| Judgments made | Yellow cells. Change one and everything downstream recalculates, except the text in column K of the 24-hour sheets and the checks marked fixed. |
| Valid hour | DAHS MODC 1 and no downtime code. Part 75 substitute values are never used. CT-1 from 05:00 on May 2 through 13:00 on May 4 is treated as invalid although the DAHS coded it valid. |
| NSPS 4-hour average | Average of this operating hour and the three before it, across shutdowns and across the November 30 boundary. Needs three valid hours. Startup, shutdown and malfunction hours are all in (40 CFR 60.4375(a)). |
| NSPS limit | Average of the four hourly limits. An hour that dips below 36.0 MW at any point (75% of 48.0 MW) takes the 96 ppm limit; otherwise 74 with any oil, 25 on gas alone. |
| 24-hour block | Average of valid hours, less up to two startup, shutdown or malfunction hours. The highest two are taken every day by the same rule. Limit is the average of the limits for the hours left in. |
| Event codes | SU startup, until the eLog shows base load (or, where that is not logged, until the lowest load in the hour is within 10% of base load). SD shutdown, from the eLog unloading entry to flame-out. MF malfunction. PREV preventable event: not excluded (FW.1, A.8). |
| Downtime codes | MON, OOC, NON, QA. Explained on the CEMS downtime sheet. |
| Hours with no fuel | Left out of the hourly sheets. They are blank in the DAHS files. |

**Sheet: Summary**

| Every figure in the report, and where it is calculated |   |   |   |   |
|---|---|---|---|---|
| Values are live formulas. Follow the last column to the rows behind each one. |   |   |   |   |
| Figure | CT-1 | CT-2 | Used in report | Calculated on |
| Turbines: operation and NSPS 4-hour averages |   |   |   |   |
| Operating hours | 710 | 606 | Sections 1, 2 | Hourly sheets, column Q |
| Excess emission hours (4-hour average above limit) | 5 | 4 | Sections 1, 2, 4 | Hourly sheets, columns V to Y (red rows) |
| Excess emissions, share of operating time | 0.007 | 0.0066 | Sections 1, 2 | This sheet |
| Highest 4-hour average in an excess period, ppm | 42.05 | 67.525 | Section 4 | Hourly sheets, column W |
| CEMS downtime, hours |   |   |   |   |
| a. Monitor equipment malfunctions | 32 | 6 | Section 2 | CEMS downtime; hourly sheets, column S |
| b. Non-monitor equipment malfunctions | 5 | 0 | Section 2 | CEMS downtime; hourly sheets, column S |
| c. Quality assurance calibration | 2 | 3 | Section 2 | CEMS downtime; hourly sheets, column S |
| Total downtime | 39 | 9 | Sections 1, 2, 4 | Hourly sheets, column T (grey rows) |
| Downtime, share of operating time | 0.0549 | 0.0149 | Sections 1, 2 | This sheet |
| Full report needed under 40 CFR 60.7(d)? | Yes | No | Section 4 | This sheet and Limits |
| 24-hour blocks, Condition A.4 |   |   |   |   |
| Days with fuel on | 59 | 51 | Section 1 | 24-hour sheets |
| Blocks with valid data | 57 | 51 | Section 1 | 24-hour sheets |
| Blocks above the limit | 1 | 2 | Sections 1, 3 | 24-hour sheets (red rows) |
| Hourly averages excluded under A.8 | 109 | 102 | Appendix A | Hourly sheets, column AC |
| February 10: 24-hour average, ppm (limit 20.0) |   | 24.825 | Sections 1, 3 | CT-2 24-hour, row 33 |
| February 10: average with nothing excluded, ppm |   | 32.0786 | Section 3 | CT-2 24-hour, row 33 |
| March 27: 24-hour average, ppm (limit 20.0) | 21.0875 |   | Sections 1, 3 | CT-1 24-hour, row 43 |
| March 27: average with nothing excluded, ppm | 21.0875 |   | Section 3 | CT-1 24-hour, row 43 |
| May 19: 24-hour average, ppm (limit 20.0) |   | 29.8222 | Sections 1, 3 | CT-2 24-hour, row 49 |
| May 19: average with nothing excluded, ppm |   | 30.4364 | Section 3 | CT-2 24-hour, row 49 |
| Fuel |   |   |   |   |
| Fuel oil hours in the period | 53 | 59 | Section 1 | Fuel oil hours |
| Highest 12-month oil hours, both turbines (limit 400) | 126 |   | Sections 1, 5 | Fuel oil hours |
| Highest gas sulfur, gr/100 scf (limit 2.0) | 0.24 |   | Section 5 | Fuel sulfur |
| Highest oil sulfur, ppm by weight (limit 15) | 8 |   | Section 5 | Fuel sulfur |
| Engines, hours | BSG-1 | FP-1 | Used in report | Calculated on |
| Testing and maintenance | 16 | 13 | Sections 1, 6 | Engine hours, rows 64 and 67 |
| Emergency | 6.2 | 0 | Sections 1, 6 | Engine hours, rows 65 and 68 |
| Peak shaving (not allowed) | 13.5 | 0 | Sections 1, 6 | Engine hours, rows 66 and 69 |
| Total | 35.7 | 13 | Sections 1, 6 | This sheet |
| Testing in calendar 2026 to May 31 (limit 100 a year) | 13 | 11 | Section 6 | Engine hours |

**Sheet: Limits**

| Limits and constants used by the formulas |   |   |   |
|---|---|---|---|
| Yellow cells feed every other sheet. |   |   |   |
| Item | Value | Unit | Source |
| Peak load (design capacity at ISO) | 48 | MW | Permit Section I; 40 CFR 60.4420, definition of peak load |
| Part-load cut-off | 0.75 | fraction | Permit A.5; 40 CFR 60 Subpart KKKK Table 1 |
| Part-load cut-off | 36 | MW | Calculated: 36.0 MW. DAHS LOAD\_PCT is NOT used: it is measured against base load at the inlet temperature, not peak load |
| NSPS limit, natural gas | 25 | ppmvd at 15% O2 | Permit A.5 |
| NSPS limit, other fuels | 74 | ppmvd at 15% O2 | Permit A.5 |
| NSPS limit, under 75% of peak load | 96 | ppmvd at 15% O2 | Permit A.5 |
| 24-hour limit, gas hour | 20 | ppmvd at 15% O2 | Permit A.4 |
| 24-hour limit, oil hour (any oil) | 42 | ppmvd at 15% O2 | Permit A.4 |
| Most hourly averages that may be excluded per turbine per block | 2 | hours | Permit A.8 |
| Valid hours needed for a 4-hour average | 3 | of 4 | 40 CFR 60.4380(b)(1) |
| O2 diluent cap | 19 | % O2 | 40 CFR 60.4350(b) |
| NOx daily calibration: out of control above | 10 | ppm difference | 40 CFR 75 App. B 2.1.4 (span 100 ppm). The 5% of span test gives the same result here |
| O2 daily calibration: out of control above | 1 | % O2 difference | 40 CFR 75 App. B 2.1.4 |
| Oil hours allowed in any 12 months, both turbines | 400 | hours | Permit A.2 |
| Full report trigger: excess emissions at or above | 0.01 | of operating time | 40 CFR 60.7(d) |
| Full report trigger: CMS downtime at or above | 0.05 | of operating time | 40 CFR 60.7(d) |
| Gas sulfur limit | 2 | gr/100 scf | Permit A.1 |
| Oil sulfur limit | 15 | ppm by weight (0.0015%) | Permit A.1 and B.4 |
| Emergency engine testing and maintenance | 100 | hours per calendar year | 40 CFR 60.4211(f)(2) |

**Sheet: CT-1 hourly**

| CT-1: hour by hour |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per clock hour with fuel on. White = DAHS export as received. Yellow = judgment made from the logs. Green = formula. The first rows are from November 29/30: they feed the first 4-hour averages only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CSV line | Date | Hour (EST) | OP\_TIME | GAS\_MIN | OIL\_MIN | MW\_AVG | MW\_MIN | LOAD\_PCT | INLET\_F | HI\_MMBTU | WFR | NOX\_PPM | O2\_PCT | NOX\_15 (DAHS) | MODC |
| 46 | 2025-11-29 | 15 | 0.8 | 48 | 0 | 22.8 | 0 | 52 | 76 | 196.6 | 0.41 | 27 | 16.7 | 37.9 | 1 |
| 47 | 2025-11-29 | 16 | 1 | 60 | 0 | 44 | 43.7 | 99 | 75 | 422.3 | 0.86 | 16.9 | 15 | 16.9 | 1 |
| 48 | 2025-11-29 | 17 | 1 | 60 | 0 | 44.1 | 43.7 | 99 | 75 | 423.5 | 0.86 | 17.5 | 15 | 17.5 | 1 |
| 49 | 2025-11-29 | 18 | 1 | 60 | 0 | 44.4 | 43.9 | 99 | 73 | 425.3 | 0.86 | 17.1 | 15 | 17.1 | 1 |
| 50 | 2025-11-29 | 19 | 1 | 60 | 0 | 44.6 | 44.2 | 99 | 72 | 427.4 | 0.86 | 16.8 | 15 | 16.8 | 1 |
| 51 | 2025-11-29 | 20 | 0.78 | 47 | 0 | 36.3 | 0 | 80 | 70 | 280.4 | 0.7 | 20.7 | 15.7 | 23.5 | 1 |
| 156 | 2025-12-04 | 5 | 0.45 | 27 | 0 | 9.4 | 0 | 20 | 64 | 59.9 | 0 | 26.3 | 17.8 | 50.1 | 1 |
| 157 | 2025-12-04 | 6 | 1 | 60 | 0 | 41.3 | 24.6 | 89 | 65 | 399.7 | 0.86 | 19.6 | 15.2 | 20.3 | 1 |
| 158 | 2025-12-04 | 7 | 1 | 60 | 0 | 44.1 | 43.6 | 96 | 66 | 422.8 | 0.86 | 17.2 | 15 | 17.2 | 1 |
| 159 | 2025-12-04 | 8 | 1 | 60 | 0 | 35.7 | 33.3 | 78 | 68 | 352.9 | 0.86 | 15.3 | 15.6 | 17 | 1 |
| 160 | 2025-12-04 | 9 | 1 | 60 | 0 | 33.6 | 33.2 | 74 | 70 | 335.7 | 0.86 | 15.1 | 15.8 | 17.5 | 1 |
| 161 | 2025-12-04 | 10 | 1 | 60 | 0 | 42.4 | 33.3 | 94 | 71 | 409 | 0.86 | 16.1 | 15.1 | 16.4 | 1 |
| 162 | 2025-12-04 | 11 | 1 | 60 | 0 | 43 | 42.5 | 96 | 73 | 413.9 | 0.86 | 16.8 | 15.1 | 17.1 | 1 |
| 163 | 2025-12-04 | 12 | 1 | 60 | 0 | 42.8 | 42.4 | 96 | 74 | 412.3 | 0.86 | 16.8 | 15.1 | 17.1 | 1 |
| 164 | 2025-12-04 | 13 | 1 | 60 | 0 | 42.6 | 42.3 | 96 | 75 | 411.1 | 0.86 | 16.9 | 15.1 | 17.2 | 1 |
| 165 | 2025-12-04 | 14 | 1 | 60 | 0 | 42.5 | 42.2 | 96 | 75 | 410.1 | 0.86 | 16.5 | 15.1 | 16.8 | 1 |
| 166 | 2025-12-04 | 15 | 1 | 60 | 0 | 42.5 | 42.1 | 96 | 75 | 410 | 0.86 | 16.5 | 15.1 | 16.8 | 1 |
| 167 | 2025-12-04 | 16 | 1 | 60 | 0 | 42.6 | 42.3 | 96 | 75 | 410.8 | 0.86 | 16.8 | 15.1 | 17.1 | 1 |
| 168 | 2025-12-04 | 17 | 0.87 | 52 | 0 | 34.5 | 0 | 77 | 74 | 297.3 | 0.71 | 19.1 | 15.8 | 22.1 | 1 |
| 252 | 2025-12-08 | 5 | 0.7 | 42 | 0 | 16.2 | 0 | 35 | 63 | 133.3 | 0.31 | 25.1 | 17.3 | 41.1 | 1 |
| 253 | 2025-12-08 | 6 | 1 | 60 | 0 | 44.7 | 42 | 96 | 64 | 428 | 0.86 | 15.6 | 15 | 15.6 | 1 |
| 254 | 2025-12-08 | 7 | 1 | 60 | 0 | 44.5 | 44.1 | 96 | 65 | 426.8 | 0.86 | 15.8 | 15 | 15.8 | 1 |
| 255 | 2025-12-08 | 8 | 1 | 60 | 0 | 44.2 | 43.8 | 96 | 67 | 424.4 | 0.86 | 15.9 | 15 | 15.9 | 1 |
| 256 | 2025-12-08 | 9 | 1 | 60 | 0 | 43.9 | 43.6 | 96 | 69 | 421.9 | 0.86 | 15.6 | 15 | 15.6 | 1 |
| 257 | 2025-12-08 | 10 | 1 | 60 | 0 | 43.7 | 43.2 | 96 | 70 | 419.9 | 0.86 | 15.5 | 15 | 15.5 | 1 |
| 258 | 2025-12-08 | 11 | 1 | 60 | 0 | 43.5 | 43 | 96 | 72 | 417.9 | 0.86 | 15.7 | 15 | 15.7 | 1 |
| 259 | 2025-12-08 | 12 | 1 | 60 | 0 | 43.2 | 42.8 | 96 | 73 | 416 | 0.86 | 15.3 | 15.1 | 15.6 | 1 |
| 260 | 2025-12-08 | 13 | 1 | 60 | 0 | 43.1 | 42.6 | 96 | 74 | 414.7 | 0.86 | 15.7 | 15.1 | 16 | 1 |
| 261 | 2025-12-08 | 14 | 1 | 60 | 0 | 43.1 | 42.7 | 96 | 74 | 414.5 | 0.86 | 15.3 | 15.1 | 15.6 | 1 |
| 262 | 2025-12-08 | 15 | 1 | 60 | 0 | 43 | 42.6 | 96 | 74 | 414.1 | 0.86 | 15.3 | 15.1 | 15.6 | 1 |
| 263 | 2025-12-08 | 16 | 1 | 60 | 0 | 43.1 | 42.7 | 96 | 74 | 414.6 | 0.86 | 15.5 | 15.1 | 15.8 | 1 |
| 264 | 2025-12-08 | 17 | 0.42 | 25 | 0 | 25.9 | 0 | 58 | 73 | 113 | 0.55 | 20.3 | 16.5 | 27.2 | 1 |
| 468 | 2025-12-17 | 5 | 0.67 | 40 | 0 | 15.7 | 0 | 33 | 59 | 124 | 0.28 | 26.3 | 17.3 | 43.1 | 1 |
| 469 | 2025-12-17 | 6 | 1 | 60 | 0 | 45.8 | 40.1 | 97 | 60 | 437 | 0.86 | 17.5 | 15 | 17.5 | 1 |
| 470 | 2025-12-17 | 7 | 1 | 60 | 0 | 45.8 | 45.4 | 98 | 62 | 437.7 | 0.86 | 17.3 | 15 | 17.3 | 1 |
| 471 | 2025-12-17 | 8 | 1 | 60 | 0 | 40.6 | 32.3 | 87 | 63 | 394.2 | 0.86 | 15.6 | 15.3 | 16.4 | 1 |
| 472 | 2025-12-17 | 9 | 1 | 60 | 0 | 32.5 | 32.1 | 70 | 65 | 326.6 | 0.86 | 14.9 | 15.8 | 17.2 | 1 |
| 473 | 2025-12-17 | 10 | 1 | 60 | 0 | 32.6 | 32.1 | 71 | 67 | 326.9 | 0.86 | 14.4 | 15.8 | 16.7 | 1 |
| 474 | 2025-12-17 | 11 | 1 | 60 | 0 | 43.3 | 32.4 | 95 | 68 | 416.7 | 0.86 | 16.5 | 15.1 | 16.8 | 1 |
| 475 | 2025-12-17 | 12 | 1 | 60 | 0 | 44.6 | 44.1 | 98 | 69 | 427 | 0.86 | 16.6 | 15 | 16.6 | 1 |
| 476 | 2025-12-17 | 13 | 1 | 60 | 0 | 44.4 | 44.1 | 98 | 70 | 426 | 0.86 | 17.1 | 15 | 17.1 | 1 |
| 477 | 2025-12-17 | 14 | 1 | 60 | 0 | 44.4 | 44 | 98 | 71 | 425.4 | 0.86 | 16.4 | 15 | 16.4 | 1 |
| 478 | 2025-12-17 | 15 | 1 | 60 | 0 | 44.4 | 44 | 98 | 71 | 425.3 | 0.86 | 16.8 | 15 | 16.8 | 1 |
| 479 | 2025-12-17 | 16 | 0.95 | 57 | 0 | 37 | 0 | 82 | 70 | 345.8 | 0.72 | 19.5 | 15.6 | 21.7 | 1 |
| 564 | 2025-12-21 | 5 | 0.77 | 46 | 0 | 19.5 | 0 | 42 | 64 | 167 | 0.37 | 25.7 | 17 | 38.9 | 1 |
| 565 | 2025-12-21 | 6 | 1 | 60 | 0 | 45.6 | 45.1 | 99 | 65 | 435.6 | 0.86 | 17.3 | 15 | 17.3 | 1 |
| 566 | 2025-12-21 | 7 | 1 | 60 | 0 | 45.3 | 44.8 | 99 | 67 | 433 | 0.86 | 17.1 | 15 | 17.1 | 1 |
| 567 | 2025-12-21 | 8 | 1 | 60 | 0 | 45 | 44.6 | 99 | 68 | 431.1 | 0.86 | 17.4 | 15 | 17.4 | 1 |
| 568 | 2025-12-21 | 9 | 1 | 60 | 0 | 44.7 | 44.3 | 99 | 70 | 428.5 | 0.86 | 16.9 | 15 | 16.9 | 1 |
| 569 | 2025-12-21 | 10 | 1 | 60 | 0 | 44.5 | 44 | 99 | 72 | 426.5 | 0.86 | 17.1 | 15 | 17.1 | 1 |
| 570 | 2025-12-21 | 11 | 1 | 60 | 0 | 44.2 | 43.8 | 99 | 73 | 424.2 | 0.86 | 16.5 | 15 | 16.5 | 1 |
| 571 | 2025-12-21 | 12 | 1 | 60 | 0 | 44 | 43.6 | 99 | 74 | 422.6 | 0.86 | 17.3 | 15 | 17.3 | 1 |
| 572 | 2025-12-21 | 13 | 1 | 60 | 0 | 43.9 | 43.4 | 99 | 75 | 421.4 | 0.86 | 17.2 | 15 | 17.2 | 1 |
| 573 | 2025-12-21 | 14 | 1 | 60 | 0 | 43.8 | 43.2 | 99 | 76 | 420.4 | 0.86 | 16.7 | 15 | 16.7 | 1 |
| 574 | 2025-12-21 | 15 | 0.88 | 53 | 0 | 35.5 | 0 | 80 | 76 | 310.3 | 0.71 | 20 | 15.7 | 22.7 | 1 |
| 613 | 2025-12-23 | 6 | 0.63 | 38 | 0 | 16.5 | 0 | 36 | 66 | 122.3 | 0.34 | 25.6 | 17.2 | 40.8 | 1 |
| 614 | 2025-12-23 | 7 | 1 | 60 | 0 | 43.7 | 39.7 | 95 | 67 | 420.1 | 0.86 | 17.9 | 15 | 17.9 | 1 |

… (659 more rows and more columns in the original file)

**Sheet: CT-1 24-hour**

| CT-1: 24-hour block averages, Condition A.4 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per day with fuel on, midnight to midnight standard time. Up to two startup, shutdown or malfunction hours are left out of each block: the highest ones (A.8). |   |   |   |   |   |   |   |   |   |   |   |
| Date | Operating hours | Valid hours | Oil hours (valid) | Average, all valid hours | Hours excluded | Hours in average | 24-hour average | Limit | Above limit? | Excluded hours (EST) and values, ppm | Above 42/20 limit with nothing excluded (1 = yes) |
| 2025-12-04 | 13 | 13 | 0 | 20.2077 | 2 | 11 | 17.3182 | 20 | no | 05:00 startup 50.1; 17:00 shutdown 22.1 | 1 |
| 2025-12-08 | 13 | 13 | 0 | 18.5385 | 2 | 11 | 15.7 | 20 | no | 05:00 startup 41.1; 17:00 shutdown 27.2 | 0 |
| 2025-12-17 | 12 | 12 | 0 | 19.4667 | 2 | 10 | 16.88 | 20 | no | 05:00 startup 43.1; 16:00 shutdown 21.7 | 0 |
| 2025-12-21 | 11 | 11 | 0 | 19.5545 | 2 | 9 | 17.0556 | 20 | no | 05:00 startup 38.9; 15:00 shutdown 22.7 | 0 |
| 2025-12-23 | 9 | 9 | 0 | 20.4333 | 2 | 7 | 17.1714 | 20 | no | 06:00 startup 40.8; 14:00 shutdown 22.9 | 1 |
| 2025-12-24 | 11 | 11 | 0 | 20.6727 | 2 | 9 | 16.9444 | 20 | no | 06:00 startup 48.5; 16:00 shutdown 26.4 | 1 |
| 2025-12-25 | 14 | 14 | 0 | 19.8357 | 2 | 12 | 17.5667 | 20 | no | 05:00 startup 39.5; 18:00 shutdown 27.4 | 0 |
| 2025-12-27 | 10 | 10 | 0 | 20.57 | 2 | 8 | 16.7875 | 20 | no | 05:00 startup 49.5; 14:00 shutdown 21.9 | 1 |
| 2025-12-28 | 15 | 15 | 0 | 19.16 | 2 | 13 | 16.4462 | 20 | no | 05:00 startup 41.3; 19:00 shutdown 32.3 | 0 |
| 2025-12-30 | 11 | 11 | 0 | 18.3182 | 2 | 9 | 16.3111 | 20 | no | 05:00 startup 33.4; 15:00 shutdown 21.3 | 0 |
| 2026-01-01 | 13 | 13 | 0 | 20.6077 | 2 | 11 | 17.2545 | 20 | no | 05:00 startup 48.7; 17:00 shutdown 29.4 | 1 |
| 2026-01-07 | 11 | 11 | 0 | 22.0455 | 2 | 9 | 18.2667 | 20 | no | 05:00 startup 44.1; 06:00 startup 34.0 | 1 |
| 2026-01-13 | 11 | 11 | 0 | 21.2091 | 2 | 9 | 16.6889 | 20 | no | 06:00 startup 51.0; 16:00 shutdown 32.1 | 1 |
| 2026-01-14 | 10 | 10 | 0 | 19.61 | 2 | 8 | 16.4125 | 20 | no | 06:00 startup 43.0; 15:00 shutdown 21.8 | 0 |
| 2026-01-20 | 13 | 13 | 0 | 19.0231 | 2 | 11 | 16.8273 | 20 | no | 06:00 startup 38.6; 18:00 shutdown 23.6 | 0 |
| 2026-01-22 | 10 | 4 | 0 | 27.025 | 2 | 2 | 16.85 | 20 | no | 05:00 startup 44.1; 06:00 startup 30.3 | 1 |
| 2026-01-23 | 9 | 3 | 0 | 18.8667 | 1 | 2 | 16.45 | 20 | no | 13:00 shutdown 23.7 | 0 |
| 2026-01-24 | 11 | 11 | 0 | 18.9091 | 2 | 9 | 16.2 | 20 | no | 05:00 startup 38.6; 15:00 shutdown 23.6 | 0 |
| 2026-01-25 | 14 | 14 | 0 | 20.4929 | 2 | 12 | 17.325 | 20 | no | 05:00 startup 44.1; 06:00 startup 34.9 | 1 |
| 2026-01-27 | 17 | 17 | 17 | 41.6882 | 2 | 15 | 38.7733 | 42 | no | 04:00 startup 70.2; 20:00 shutdown 56.9 | 0 |
| 2026-01-28 | 16 | 16 | 16 | 41.5938 | 2 | 14 | 38.9357 | 42 | no | 04:00 startup 77.1; 19:00 shutdown 43.3 | 0 |
| 2026-01-29 | 13 | 13 | 13 | 43.1231 | 2 | 11 | 39.4455 | 42 | no | 04:00 startup 69.9; 05:00 startup 56.8 | 1 |
| 2026-01-30 | 12 | 12 | 0 | 20.8917 | 2 | 10 | 17.6 | 20 | no | 05:00 startup 44.1; 06:00 startup 30.6 | 1 |
| 2026-02-01 | 16 | 16 | 7 | 27.6812 | 2 | 14 | 26.4286 | 31 | no | 05:00 startup 36.5; 20:00 shutdown 36.4 | 0 |
| 2026-02-02 | 14 | 14 | 0 | 20.4071 | 2 | 12 | 17.1833 | 20 | no | 06:00 startup 44.9; 19:00 shutdown 34.6 | 1 |
| 2026-02-06 | 13 | 13 | 0 | 20.9538 | 2 | 11 | 18.1273 | 20 | no | 05:00 startup 49.4; 06:00 startup 23.6 | 1 |
| 2026-02-08 | 15 | 15 | 0 | 21.4933 | 2 | 13 | 17.9462 | 20 | no | 05:00 startup 43.8; 19:00 shutdown 45.3 | 1 |
| 2026-02-09 | 11 | 11 | 0 | 22.0545 | 2 | 9 | 17.7 | 20 | no | 05:00 startup 49.8; 15:00 shutdown 33.5 | 1 |
| 2026-02-14 | 13 | 13 | 0 | 21.0692 | 2 | 11 | 17.4909 | 20 | no | 06:00 startup 33.6; 18:00 shutdown 47.9 | 1 |
| 2026-02-25 | 10 | 8 | 0 | 19.8 | 2 | 6 | 15.95 | 20 | no | 06:00 startup 33.6; 15:00 shutdown 29.1 | 0 |
| 2026-02-27 | 13 | 13 | 0 | 19.5308 | 2 | 11 | 17.7545 | 20 | no | 05:00 startup 34.0; 17:00 shutdown 24.6 | 0 |
| 2026-03-02 | 11 | 11 | 0 | 19.0091 | 2 | 9 | 16.5111 | 20 | no | 11:00 startup 36.9; 21:00 shutdown 23.6 | 0 |
| 2026-03-09 | 12 | 12 | 0 | 21.1583 | 2 | 10 | 17.82 | 20 | no | 12:00 startup 44.1; 13:00 startup 31.6 | 1 |
| 2026-03-12 | 10 | 10 | 0 | 22.68 | 2 | 8 | 17.525 | 20 | no | 12:00 startup 40.6; 21:00 shutdown 46.0 | 1 |
| 2026-03-13 | 9 | 9 | 0 | 20.8556 | 2 | 7 | 16.8286 | 20 | no | 11:00 startup 46.8; 19:00 shutdown 23.1 | 1 |
| 2026-03-20 | 11 | 11 | 0 | 21.0909 | 2 | 9 | 17.3778 | 20 | no | 11:00 startup 44.1; 12:00 startup 31.5 | 1 |
| 2026-03-22 | 10 | 10 | 0 | 24.1 | 2 | 8 | 18.8625 | 20 | no | 12:00 startup 44.1; 21:00 shutdown 46.0 | 1 |
| 2026-03-26 | 19 | 19 | 0 | 18.2895 | 2 | 17 | 16.9941 | 20 | no | 05:00 startup 41.6; 06:00 startup 17.0 | 0 |
| 2026-03-27 | 24 | 24 | 0 | 21.0875 | 0 | 24 | 21.0875 | 20 | ABOVE | none | 1 |
| 2026-03-28 | 22 | 22 | 0 | 16.9818 | 1 | 21 | 16.9667 | 20 | no | 21:00 shutdown 17.3 | 0 |
| 2026-03-30 | 11 | 11 | 0 | 24.0182 | 2 | 9 | 19.3444 | 20 | no | 12:00 startup 44.1; 22:00 shutdown 46.0 | 1 |
| 2026-04-02 | 11 | 6 | 0 | 26.4167 | 2 | 4 | 16.55 | 20 | no | 11:00 startup 44.0; 21:00 shutdown 48.3 | 1 |
| 2026-04-07 | 10 | 10 | 0 | 21.37 | 2 | 8 | 16.6125 | 20 | no | 11:00 startup 34.8; 20:00 shutdown 46.0 | 1 |
| 2026-04-09 | 10 | 10 | 0 | 19.34 | 2 | 8 | 16.6625 | 20 | no | 12:00 startup 33.3; 21:00 shutdown 26.8 | 0 |
| 2026-04-17 | 12 | 12 | 0 | 21.925 | 2 | 10 | 18.7 | 20 | no | 10:00 startup 44.1; 11:00 startup 32.0 | 1 |
| 2026-04-25 | 11 | 11 | 0 | 18.4455 | 2 | 9 | 16.3556 | 20 | no | 12:00 startup 33.3; 22:00 shutdown 22.4 | 0 |
| 2026-04-28 | 11 | 11 | 0 | 19.1636 | 2 | 9 | 16.4889 | 20 | no | 12:00 startup 38.7; 22:00 shutdown 23.7 | 0 |
| 2026-04-29 | 12 | 12 | 0 | 23.4583 | 2 | 10 | 19.14 | 20 | no | 12:00 startup 44.1; 23:00 shutdown 46.0 | 1 |
| 2026-04-30 | 10 | 10 | 0 | 20.44 | 2 | 8 | 16.9125 | 20 | no | 12:00 startup 45.0; 21:00 shutdown 24.1 | 1 |
| 2026-05-02 | 9 | 0 | 0 | no valid data | 0 | 0 | no valid data |   | not evaluated | none | 0 |
| 2026-05-03 | 9 | 0 | 0 | no valid data | 0 | 0 | no valid data |   | not evaluated | none | 0 |
| 2026-05-04 | 10 | 8 | 0 | 18.375 | 1 | 7 | 17.4143 | 20 | no | 21:00 shutdown 25.1 | 0 |
| 2026-05-05 | 11 | 11 | 0 | 21.3091 | 2 | 9 | 17.6333 | 20 | no | 11:00 startup 50.0; 21:00 shutdown 25.7 | 1 |
| 2026-05-09 | 9 | 9 | 0 | 20.5556 | 2 | 7 | 17.0857 | 20 | no | 12:00 startup 40.1; 20:00 shutdown 25.3 | 1 |
| 2026-05-15 | 12 | 12 | 0 | 23.4167 | 2 | 10 | 19.08 | 20 | no | 10:00 startup 44.1; 21:00 shutdown 46.1 | 1 |
| 2026-05-18 | 10 | 10 | 0 | 21.16 | 2 | 8 | 16.8 | 20 | no | 11:00 startup 49.2; 20:00 shutdown 28.0 | 1 |
| 2026-05-20 | 10 | 10 | 0 | 22.06 | 2 | 8 | 17.975 | 20 | no | 12:00 startup 44.1; 13:00 startup 32.7 | 1 |

… (2 more rows in the original file)

**Sheet: CT-2 hourly**

| CT-2: hour by hour |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per clock hour with fuel on. White = DAHS export as received. Yellow = judgment made from the logs. Green = formula. The first rows are from November 29/30: they feed the first 4-hour averages only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CSV line | Date | Hour (EST) | OP\_TIME | GAS\_MIN | OIL\_MIN | MW\_AVG | MW\_MIN | LOAD\_PCT | INLET\_F | HI\_MMBTU | WFR | NOX\_PPM | O2\_PCT | NOX\_15 (DAHS) | MODC |
| 70 | 2025-11-30 | 15 | 0.45 | 27 | 0 | 9.5 | 0 | 21 | 74 | 60.6 | 0.13 | 25.2 | 17.8 | 48 | 1 |
| 71 | 2025-11-30 | 16 | 1 | 60 | 0 | 41.3 | 24.9 | 92 | 74 | 399.6 | 0.86 | 17.7 | 15.2 | 18.3 | 1 |
| 72 | 2025-11-30 | 17 | 1 | 60 | 0 | 44.1 | 43.6 | 99 | 73 | 423.5 | 0.86 | 17.4 | 15 | 17.4 | 1 |
| 73 | 2025-11-30 | 18 | 1 | 60 | 0 | 44.3 | 43.8 | 98 | 72 | 424.9 | 0.86 | 16.7 | 15 | 16.7 | 1 |
| 74 | 2025-11-30 | 19 | 1 | 60 | 0 | 44.6 | 44.2 | 98 | 71 | 427 | 0.86 | 16.8 | 15 | 16.8 | 1 |
| 75 | 2025-11-30 | 20 | 1 | 60 | 0 | 43.5 | 20.4 | 95 | 69 | 417.9 | 0.85 | 17.2 | 15.1 | 17.5 | 1 |
| 76 | 2025-11-30 | 21 | 0.13 | 8 | 0 | 5.1 | 0 | 11 | 68 | 13.1 | 0 | 20.4 | 18.4 | 48.1 | 1 |
| 396 | 2025-12-14 | 5 | 0.13 | 8 | 0 | 0 | 0 | 0 | 61 | 7.3 | 0 | 14.2 | 19.3 | 44.1 | 1 |
| 397 | 2025-12-14 | 6 | 1 | 60 | 0 | 32.8 | 0 | 70 | 62 | 328.7 | 0.56 | 26.9 | 16 | 32.4 | 1 |
| 398 | 2025-12-14 | 7 | 1 | 60 | 0 | 46.1 | 45.7 | 99 | 64 | 440.2 | 0.86 | 17.3 | 15 | 17.3 | 1 |
| 399 | 2025-12-14 | 8 | 1 | 60 | 0 | 45.8 | 45.3 | 99 | 65 | 437.5 | 0.86 | 17 | 15 | 17 | 1 |
| 400 | 2025-12-14 | 9 | 1 | 60 | 0 | 45.5 | 45.1 | 99 | 67 | 435.1 | 0.86 | 16.7 | 15 | 16.7 | 1 |
| 401 | 2025-12-14 | 10 | 1 | 60 | 0 | 45.3 | 44.9 | 99 | 68 | 432.9 | 0.86 | 17 | 15 | 17 | 1 |
| 402 | 2025-12-14 | 11 | 1 | 60 | 0 | 45 | 44.5 | 99 | 70 | 430.8 | 0.86 | 17.5 | 15 | 17.5 | 1 |
| 403 | 2025-12-14 | 12 | 1 | 60 | 0 | 44.8 | 44.4 | 99 | 71 | 429 | 0.86 | 16.9 | 15 | 16.9 | 1 |
| 404 | 2025-12-14 | 13 | 1 | 60 | 0 | 44.6 | 44.2 | 99 | 72 | 427.5 | 0.86 | 17.4 | 15 | 17.4 | 1 |
| 405 | 2025-12-14 | 14 | 1 | 60 | 0 | 44.6 | 44.1 | 99 | 72 | 427.1 | 0.86 | 16.5 | 15 | 16.5 | 1 |
| 406 | 2025-12-14 | 15 | 0.8 | 48 | 0 | 36.2 | 0 | 81 | 72 | 285.9 | 0.7 | 20.6 | 15.7 | 23.4 | 1 |
| 444 | 2025-12-16 | 5 | 0.05 | 3 | 0 | 0 | 0 | 0 | 62 | 2.8 | 0 | 14.2 | 19.3 | 44.1 | 1 |
| 445 | 2025-12-16 | 6 | 1 | 60 | 0 | 28.4 | 0 | 61 | 62 | 292.4 | 0.54 | 25.7 | 16.2 | 32.3 | 1 |
| 446 | 2025-12-16 | 7 | 1 | 60 | 0 | 44.5 | 44.2 | 96 | 64 | 426.8 | 0.86 | 16.5 | 15 | 16.5 | 1 |
| 447 | 2025-12-16 | 8 | 1 | 60 | 0 | 44.2 | 43.6 | 96 | 65 | 424.2 | 0.86 | 16.9 | 15 | 16.9 | 1 |
| 448 | 2025-12-16 | 9 | 1 | 60 | 0 | 43.9 | 43.5 | 96 | 67 | 421.9 | 0.86 |   |   | 17 | 6 |
| 449 | 2025-12-16 | 10 | 1 | 60 | 0 | 31.1 | 30.3 | 68 | 69 | 314.9 | 0.86 |   |   | 17 | 6 |
| 450 | 2025-12-16 | 11 | 1 | 60 | 0 | 41.1 | 30.6 | 91 | 70 | 398.2 | 0.86 |   |   | 17 | 6 |
| 451 | 2025-12-16 | 12 | 1 | 60 | 0 | 43.2 | 42.8 | 96 | 71 | 416 | 0.86 | 16.8 | 15.1 | 17.1 | 1 |
| 452 | 2025-12-16 | 13 | 1 | 60 | 0 | 43.1 | 42.7 | 96 | 72 | 414.5 | 0.86 | 16.6 | 15.1 | 16.9 | 1 |
| 453 | 2025-12-16 | 14 | 1 | 60 | 0 | 43 | 42.5 | 96 | 73 | 414.2 | 0.86 | 16.5 | 15.1 | 16.8 | 1 |
| 454 | 2025-12-16 | 15 | 1 | 60 | 0 | 43 | 42.5 | 96 | 73 | 414.1 | 0.86 | 16.8 | 15.1 | 17.1 | 1 |
| 455 | 2025-12-16 | 16 | 0.3 | 18 | 0 | 21.5 | 0 | 48 | 72 | 70.4 | 0.43 | 22.3 | 16.9 | 32.9 | 1 |
| 517 | 2025-12-19 | 6 | 0.87 | 52 | 0 | 21.6 | 0 | 46 | 63 | 204.1 | 0.45 | 24.2 | 16.9 | 35.7 | 1 |
| 518 | 2025-12-19 | 7 | 1 | 60 | 0 | 44.7 | 44.4 | 97 | 65 | 428.2 | 0.86 | 17.3 | 15 | 17.3 | 1 |
| 519 | 2025-12-19 | 8 | 1 | 60 | 0 | 44.4 | 44 | 97 | 66 | 426 | 0.86 | 17.8 | 15 | 17.8 | 1 |
| 520 | 2025-12-19 | 9 | 1 | 60 | 0 | 44.1 | 43.8 | 96 | 68 | 423.3 | 0.86 | 18 | 15 | 18 | 1 |
| 521 | 2025-12-19 | 10 | 1 | 60 | 0 | 32.8 | 26.9 | 72 | 69 | 328.5 | 0.86 | 15.7 | 15.8 | 18.2 | 1 |
| 522 | 2025-12-19 | 11 | 1 | 60 | 0 | 27.1 | 26.7 | 60 | 71 | 281.6 | 0.86 | 14 | 16.2 | 17.6 | 1 |
| 523 | 2025-12-19 | 12 | 1 | 60 | 0 | 31.8 | 26.9 | 71 | 72 | 320.2 | 0.86 | 14.8 | 15.9 | 17.5 | 1 |
| 524 | 2025-12-19 | 13 | 1 | 60 | 0 | 43.3 | 42.9 | 96 | 73 | 416.2 | 0.86 | 17.2 | 15.1 | 17.5 | 1 |
| 525 | 2025-12-19 | 14 | 1 | 60 | 0 | 43.2 | 42.6 | 96 | 73 | 415.4 | 0.86 | 17.5 | 15.1 | 17.8 | 1 |
| 526 | 2025-12-19 | 15 | 1 | 60 | 0 | 43.2 | 42.7 | 96 | 73 | 415.6 | 0.86 | 17.8 | 15.1 | 18.1 | 1 |
| 527 | 2025-12-19 | 16 | 0.5 | 30 | 0 | 30.2 | 0 | 67 | 73 | 153.7 | 0.6 | 21.9 | 16.1 | 26.9 | 1 |
| 661 | 2025-12-25 | 6 | 0.63 | 38 | 0 | 17.3 | 0 | 38 | 67 | 126.4 | 0.29 | 27.1 | 17.2 | 43.2 | 1 |
| 662 | 2025-12-25 | 7 | 1 | 60 | 0 | 43.5 | 42.2 | 95 | 68 | 418.3 | 0.86 | 17.4 | 15 | 17.4 | 1 |
| 663 | 2025-12-25 | 8 | 1 | 60 | 0 | 43.3 | 42.9 | 95 | 70 | 416.5 | 0.86 | 16.8 | 15 | 16.8 | 1 |
| 664 | 2025-12-25 | 9 | 1 | 60 | 0 | 43.1 | 42.5 | 95 | 72 | 414.5 | 0.86 | 16.9 | 15.1 | 17.2 | 1 |
| 665 | 2025-12-25 | 10 | 1 | 60 | 0 | 42.8 | 42.4 | 95 | 73 | 412.2 | 0.86 | 17.2 | 15.1 | 17.5 | 1 |
| 666 | 2025-12-25 | 11 | 1 | 60 | 0 | 42.5 | 42 | 95 | 75 | 410 | 0.86 | 16.5 | 15.1 | 16.8 | 1 |
| 667 | 2025-12-25 | 12 | 1 | 60 | 0 | 42.3 | 41.7 | 95 | 76 | 408.2 | 0.86 | 16.8 | 15.1 | 17.1 | 1 |
| 668 | 2025-12-25 | 13 | 1 | 60 | 0 | 42.2 | 41.8 | 95 | 77 | 407.2 | 0.86 | 17.4 | 15.1 | 17.7 | 1 |
| 669 | 2025-12-25 | 14 | 1 | 60 | 0 | 42.1 | 41.6 | 95 | 77 | 406.1 | 0.86 | 16.3 | 15.1 | 16.6 | 1 |
| 670 | 2025-12-25 | 15 | 1 | 60 | 0 | 42.1 | 41.7 | 95 | 77 | 406.4 | 0.86 | 16.7 | 15.1 | 17 | 1 |
| 671 | 2025-12-25 | 16 | 1 | 60 | 0 | 42.1 | 41.8 | 95 | 77 | 406.9 | 0.86 | 17.4 | 15.1 | 17.7 | 1 |
| 672 | 2025-12-25 | 17 | 1 | 60 | 0 | 42.3 | 41.9 | 95 | 76 | 408 | 0.86 | 16.6 | 15.1 | 16.9 | 1 |
| 673 | 2025-12-25 | 18 | 1 | 60 | 0 | 42.5 | 42.1 | 95 | 75 | 409.8 | 0.86 | 17.3 | 15.1 | 17.6 | 1 |
| 674 | 2025-12-25 | 19 | 1 | 60 | 0 | 42.8 | 42.4 | 95 | 73 | 412.2 | 0.86 | 17.1 | 15.1 | 17.4 | 1 |
| 675 | 2025-12-25 | 20 | 0.53 | 32 | 0 | 30.1 | 0 | 67 | 72 | 163.5 | 0.62 | 20.9 | 16.1 | 25.7 | 1 |
| 732 | 2025-12-28 | 5 | 0.5 | 30 | 0 | 10.2 | 0 | 21 | 58 | 69.9 | 0.14 | 24.2 | 17.9 | 47.6 | 1 |

… (556 more rows and more columns in the original file)

**Sheet: CT-2 24-hour**

| CT-2: 24-hour block averages, Condition A.4 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per day with fuel on, midnight to midnight standard time. Up to two startup, shutdown or malfunction hours are left out of each block: the highest ones (A.8). |   |   |   |   |   |   |   |   |   |   |   |
| Date | Operating hours | Valid hours | Oil hours (valid) | Average, all valid hours | Hours excluded | Hours in average | 24-hour average | Limit | Above limit? | Excluded hours (EST) and values, ppm | Above 42/20 limit with nothing excluded (1 = yes) |
| 2025-12-14 | 11 | 11 | 0 | 21.4727 | 2 | 9 | 17.7444 | 20 | no | 05:00 startup 44.1; 06:00 startup 32.4 | 1 |
| 2025-12-16 | 12 | 9 | 0 | 23.4 | 2 | 7 | 19.0857 | 20 | no | 05:00 startup 44.1; 16:00 shutdown 32.9 | 1 |
| 2025-12-19 | 11 | 11 | 0 | 20.2182 | 2 | 9 | 17.7556 | 20 | no | 06:00 startup 35.7; 16:00 shutdown 26.9 | 1 |
| 2025-12-25 | 15 | 15 | 0 | 19.5067 | 2 | 13 | 17.2077 | 20 | no | 06:00 startup 43.2; 20:00 shutdown 25.7 | 0 |
| 2025-12-28 | 11 | 11 | 0 | 21.0182 | 2 | 9 | 17.5 | 20 | no | 05:00 startup 47.6; 15:00 shutdown 26.1 | 1 |
| 2026-01-02 | 11 | 11 | 0 | 21.2273 | 2 | 9 | 17.1 | 20 | no | 06:00 startup 41.2; 16:00 shutdown 38.4 | 1 |
| 2026-01-04 | 11 | 11 | 0 | 20.8455 | 2 | 9 | 17.2778 | 20 | no | 05:00 startup 44.1; 06:00 startup 29.7 | 1 |
| 2026-01-06 | 12 | 12 | 0 | 20.525 | 2 | 10 | 16.84 | 20 | no | 05:00 startup 43.9; 16:00 shutdown 34.0 | 1 |
| 2026-01-07 | 11 | 11 | 0 | 21.6 | 2 | 9 | 16.9222 | 20 | no | 05:00 startup 48.6; 15:00 shutdown 36.7 | 1 |
| 2026-01-08 | 13 | 13 | 0 | 22.3 | 2 | 11 | 17.4 | 20 | no | 05:00 startup 50.6; 17:00 shutdown 47.9 | 1 |
| 2026-01-09 | 14 | 14 | 0 | 19.8857 | 2 | 12 | 17.375 | 20 | no | 05:00 startup 45.9; 18:00 shutdown 24.0 | 0 |
| 2026-01-13 | 14 | 14 | 0 | 20.6 | 2 | 12 | 16.4417 | 20 | no | 05:00 startup 43.9; 18:00 shutdown 47.2 | 1 |
| 2026-01-16 | 11 | 11 | 0 | 20.4909 | 2 | 9 | 17.4111 | 20 | no | 05:00 startup 46.6; 15:00 shutdown 22.1 | 1 |
| 2026-01-18 | 14 | 14 | 0 | 18.4857 | 2 | 12 | 16.3667 | 20 | no | 05:00 startup 40.1; 18:00 shutdown 22.3 | 0 |
| 2026-01-19 | 11 | 11 | 0 | 19.5909 | 2 | 9 | 16.6889 | 20 | no | 05:00 startup 36.4; 15:00 shutdown 28.9 | 0 |
| 2026-01-20 | 12 | 12 | 0 | 19.575 | 2 | 10 | 17.03 | 20 | no | 06:00 startup 36.0; 17:00 shutdown 28.6 | 0 |
| 2026-01-23 | 15 | 15 | 0 | 20.5733 | 2 | 13 | 17.4462 | 20 | no | 06:00 startup 35.8; 20:00 shutdown 46.0 | 1 |
| 2026-01-25 | 11 | 11 | 0 | 19.4545 | 2 | 9 | 16.6222 | 20 | no | 06:00 startup 40.3; 16:00 shutdown 24.1 | 0 |
| 2026-01-26 | 9 | 9 | 0 | 20.8111 | 2 | 7 | 16.9571 | 20 | no | 06:00 startup 44.0; 14:00 shutdown 24.6 | 1 |
| 2026-01-27 | 17 | 17 | 17 | 41.4529 | 2 | 15 | 38.6067 | 42 | no | 04:00 startup 69.9; 05:00 startup 55.7 | 0 |
| 2026-01-28 | 16 | 16 | 16 | 39.4188 | 2 | 14 | 36.9357 | 42 | no | 04:00 startup 72.3; 05:00 startup 41.3 | 0 |
| 2026-01-29 | 16 | 16 | 8 | 29.1625 | 2 | 14 | 25.0429 | 29.4286 | no | 04:00 startup 71.1; 05:00 startup 44.9 | 0 |
| 2026-01-31 | 15 | 15 | 0 | 21.3867 | 2 | 13 | 17.2923 | 20 | no | 05:00 startup 49.6; 19:00 shutdown 46.4 | 1 |
| 2026-02-01 | 15 | 15 | 15 | 38.8867 | 2 | 13 | 36.8385 | 42 | no | 05:00 startup 62.2; 19:00 shutdown 42.2 | 0 |
| 2026-02-02 | 11 | 11 | 0 | 20.9545 | 2 | 9 | 17.3222 | 20 | no | 05:00 startup 49.7; 15:00 shutdown 24.9 | 1 |
| 2026-02-04 | 11 | 11 | 0 | 22.2455 | 2 | 9 | 18.4111 | 20 | no | 05:00 startup 45.6; 15:00 shutdown 33.4 | 1 |
| 2026-02-05 | 13 | 13 | 0 | 20.7846 | 2 | 11 | 17.7 | 20 | no | 05:00 startup 44.1; 17:00 shutdown 31.4 | 1 |
| 2026-02-09 | 13 | 13 | 0 | 20.0769 | 2 | 11 | 17.8636 | 20 | no | 05:00 startup 41.9; 17:00 shutdown 22.6 | 1 |
| 2026-02-10 | 14 | 14 | 0 | 32.0786 | 2 | 12 | 24.825 | 20 | ABOVE | 07:00 malfunction 77.9; 08:00 malfunction 73.3 | 1 |
| 2026-02-14 | 11 | 11 | 0 | 19.3273 | 2 | 9 | 17.4556 | 20 | no | 05:00 startup 32.9; 15:00 shutdown 22.6 | 0 |
| 2026-02-16 | 11 | 11 | 0 | 21.0182 | 2 | 9 | 17.3778 | 20 | no | 05:00 startup 44.6; 15:00 shutdown 30.2 | 1 |
| 2026-02-24 | 12 | 12 | 0 | 18.95 | 2 | 10 | 17.04 | 20 | no | 05:00 startup 32.3; 16:00 shutdown 24.7 | 0 |
| 2026-03-02 | 9 | 9 | 0 | 20.9111 | 2 | 7 | 17.3429 | 20 | no | 12:00 startup 39.5; 20:00 shutdown 27.3 | 1 |
| 2026-03-06 | 10 | 10 | 0 | 21.8 | 2 | 8 | 17.925 | 20 | no | 11:00 startup 48.3; 20:00 shutdown 26.3 | 1 |
| 2026-03-08 | 11 | 11 | 0 | 20.6364 | 2 | 9 | 17.0444 | 20 | no | 11:00 startup 44.1; 12:00 startup 29.5 | 1 |
| 2026-03-12 | 11 | 5 | 0 | 23.4 | 2 | 3 | 16.4 | 20 | no | 11:00 startup 39.8; 21:00 shutdown 28.0 | 1 |
| 2026-03-29 | 10 | 10 | 0 | 22.37 | 2 | 8 | 17.375 | 20 | no | 11:00 startup 44.1; 20:00 shutdown 40.6 | 1 |
| 2026-03-31 | 10 | 10 | 0 | 21.98 | 2 | 8 | 18.025 | 20 | no | 12:00 startup 44.1; 13:00 startup 31.5 | 1 |
| 2026-04-13 | 12 | 12 | 0 | 20.25 | 2 | 10 | 16.82 | 20 | no | 12:00 startup 45.8; 23:00 shutdown 29.0 | 1 |
| 2026-04-15 | 9 | 9 | 3 | 24.5111 | 2 | 7 | 22.7857 | 29.4286 | no | 10:00 startup 36.8; 18:00 shutdown 24.3 | 0 |
| 2026-04-19 | 11 | 11 | 0 | 19.7636 | 2 | 9 | 17.1333 | 20 | no | 11:00 startup 38.8; 21:00 shutdown 24.4 | 0 |
| 2026-04-24 | 10 | 10 | 0 | 19.32 | 2 | 8 | 16.8875 | 20 | no | 11:00 startup 33.7; 20:00 shutdown 24.4 | 0 |
| 2026-05-05 | 10 | 10 | 0 | 22.83 | 2 | 8 | 17.6375 | 20 | no | 12:00 startup 41.1; 21:00 shutdown 46.1 | 1 |
| 2026-05-17 | 11 | 11 | 0 | 18.9818 | 2 | 9 | 17.1556 | 20 | no | 12:00 startup 31.6; 22:00 shutdown 22.8 | 0 |
| 2026-05-19 | 11 | 11 | 0 | 30.4364 | 2 | 9 | 29.8222 | 20 | ABOVE | 11:00 startup 31.8; 21:00 shutdown 34.6 | 1 |
| 2026-05-20 | 12 | 12 | 0 | 22.2583 | 2 | 10 | 17.37 | 20 | no | 10:00 startup 46.5; 21:00 shutdown 46.9 | 1 |
| 2026-05-23 | 9 | 9 | 0 | 20.7222 | 2 | 7 | 17.2714 | 20 | no | 12:00 startup 41.3; 20:00 shutdown 24.3 | 1 |
| 2026-05-24 | 12 | 12 | 0 | 21.7083 | 2 | 10 | 18.2 | 20 | no | 10:00 startup 44.1; 11:00 startup 34.4 | 1 |
| 2026-05-25 | 12 | 12 | 0 | 20.6667 | 2 | 10 | 17.44 | 20 | no | 12:00 startup 34.8; 23:00 shutdown 38.8 | 1 |
| 2026-05-26 | 10 | 10 | 0 | 19.82 | 2 | 8 | 16.925 | 20 | no | 12:00 startup 37.2; 21:00 shutdown 25.6 | 0 |
| 2026-05-31 | 12 | 12 | 0 | 20.9833 | 2 | 10 | 17.6 | 20 | no | 12:00 startup 44.1; 23:00 shutdown 31.7 | 1 |

**Sheet: CEMS downtime**

| CEMS downtime, hour counts by event |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Operating hours with no valid NOx or O2 reading. Times from the CEMS log (DAHS time). |   |   |   |   |   |   |   |
| Turbine | From (EST) | To (EST) | Code | Category on the federal form | Operating hours lost | Cause and repair | Source |
| CT-1 | 2026-01-22 09:20 | 2026-01-23 10:43 | MON | a. Monitor equipment malfunctions | 12 | NOx analyzer ozone generator board failed. Board replaced, recalibrated. | CEMS log 1/22, 1/23; WO 26-0029; DAHS MODC 9 |
| CT-1 | 2026-02-25 10:00 | 2026-02-25 11:54 | QA | c. Quality assurance calibration | 2 | First quarter linearity check, unit on line. Passed. | CEMS log 2/25; WO 26-0075; DAHS MODC 6 |
| CT-1 | 2026-04-02 14:06 | 2026-04-02 18:54 | NON | b. Non-monitor equipment malfunctions | 5 | Shelter 1 lost power when the MCC-3 feeder tripped. Breaker bucket replaced, recalibrated. | CEMS log 4/2; WO 26-0121; DAHS MODC 6 |
| CT-1 | 2026-05-02 05:05 | 2026-05-04 13:58 | OOC | a. Monitor equipment malfunctions | 20 | Daily calibrations failed low (about 63 ppm on 80 ppm gas): sample orifice partly plugged. Cleaned, leak checked, recalibrated. DAHS wrongly coded these hours valid (MODC 1). | Calibration file; CEMS log 5/4; WO 26-0149, 26-0150 |
| CT-2 | 2025-12-16 09:00 | 2025-12-16 11:57 | QA | c. Quality assurance calibration | 3 | Fourth quarter linearity check and probe blowback, unit on line. Passed. | CEMS log 12/16; WO 25-1206; DAHS MODC 6 |
| CT-2 | 2026-03-12 13:05 | 2026-03-12 18:56 | MON | a. Monitor equipment malfunctions | 6 | O2 cell failed. Cell replaced, recalibrated. | CEMS log 3/12; WO 26-0097; DAHS MODC 6 |
| Codes: MON monitor failure. OOC monitor out of control after a failed daily calibration (counted with monitor failures). NON failure outside the monitor. QA linearity test. |   |   |   |   |   |   |   |

**Sheet: Daily calibrations**

| CEMS calibration checks, all 370 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every check in the file re-tested against the out-of-control limits, because the DAHS stopped passing the failed-calibration flag after the April 21 patch. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Turbine | Date | Time (EST) | Type | NOx zero ref | NOx zero resp | NOx span ref | NOx span resp | O2 zero ref | O2 zero resp | O2 span ref | O2 span resp | NOx worst difference, ppm | O2 worst difference, % | Out of control? |
| CT-1 | 2025-12-01 | 05:05 | AUTO | 0 | 0.3 | 80 | 80 | 0 | 0.02 | 20.9 | 20.82 | 0.3 | 0.08 | ok |
| CT-1 | 2025-12-02 | 05:05 | AUTO | 0 | 0.1 | 80 | 79.6 | 0 | 0.04 | 20.9 | 20.93 | 0.4 | 0.04 | ok |
| CT-1 | 2025-12-03 | 05:05 | AUTO | 0 | 0.1 | 80 | 78.7 | 0 | 0.03 | 20.9 | 20.78 | 1.3 | 0.12 | ok |
| CT-1 | 2025-12-04 | 05:05 | AUTO | 0 | 0.2 | 80 | 79.1 | 0 | 0.05 | 20.9 | 20.85 | 0.9 | 0.05 | ok |
| CT-1 | 2025-12-05 | 05:05 | AUTO | 0 | 0 | 80 | 78.5 | 0 | 0.06 | 20.9 | 20.83 | 1.5 | 0.07 | ok |
| CT-1 | 2025-12-06 | 05:05 | AUTO | 0 | 0.2 | 80 | 78.9 | 0 | 0.01 | 20.9 | 20.91 | 1.1 | 0.01 | ok |
| CT-1 | 2025-12-07 | 05:05 | AUTO | 0 | 0.6 | 80 | 78.6 | 0 | 0.05 | 20.9 | 20.79 | 1.4 | 0.11 | ok |
| CT-1 | 2025-12-08 | 05:05 | AUTO | 0 | 0.3 | 80 | 78.9 | 0 | 0.07 | 20.9 | 20.84 | 1.1 | 0.07 | ok |
| CT-1 | 2025-12-09 | 05:05 | AUTO | 0 | 0.2 | 80 | 78.7 | 0 | 0.06 | 20.9 | 21 | 1.3 | 0.1 | ok |
| CT-1 | 2025-12-10 | 05:05 | AUTO | 0 | 0.2 | 80 | 78.6 | 0 | 0.07 | 20.9 | 20.96 | 1.4 | 0.07 | ok |
| CT-1 | 2025-12-11 | 05:05 | AUTO | 0 | 0.1 | 80 | 78.5 | 0 | 0.04 | 20.9 | 20.89 | 1.5 | 0.04 | ok |
| CT-1 | 2025-12-12 | 05:05 | AUTO | 0 | 0.3 | 80 | 79.7 | 0 | 0.03 | 20.9 | 20.96 | 0.3 | 0.06 | ok |
| CT-1 | 2025-12-13 | 05:05 | AUTO | 0 | 0.3 | 80 | 78.8 | 0 | 0.02 | 20.9 | 20.72 | 1.2 | 0.18 | ok |
| CT-1 | 2025-12-14 | 05:05 | AUTO | 0 | 0.1 | 80 | 78.4 | 0 | 0.04 | 20.9 | 20.94 | 1.6 | 0.04 | ok |
| CT-1 | 2025-12-15 | 05:05 | AUTO | 0 | 0.2 | 80 | 78 | 0 | 0.03 | 20.9 | 20.81 | 2 | 0.09 | ok |
| CT-1 | 2025-12-16 | 05:05 | AUTO | 0 | 0.1 | 80 | 78.4 | 0 | 0.03 | 20.9 | 20.72 | 1.6 | 0.18 | ok |
| CT-1 | 2025-12-17 | 05:05 | AUTO | 0 | 0.4 | 80 | 77.4 | 0 | 0 | 20.9 | 20.97 | 2.6 | 0.07 | ok |
| CT-1 | 2025-12-18 | 05:05 | AUTO | 0 | 0.1 | 80 | 77.9 | 0 | 0.03 | 20.9 | 20.81 | 2.1 | 0.09 | ok |
| CT-1 | 2025-12-19 | 05:05 | AUTO | 0 | 0.1 | 80 | 77.9 | 0 | 0.07 | 20.9 | 20.89 | 2.1 | 0.07 | ok |
| CT-1 | 2025-12-20 | 05:05 | AUTO | 0 | 0.2 | 80 | 77.9 | 0 | 0.02 | 20.9 | 20.87 | 2.1 | 0.03 | ok |
| CT-1 | 2025-12-21 | 05:05 | AUTO | 0 | 0.3 | 80 | 77.5 | 0 | 0.07 | 20.9 | 20.77 | 2.5 | 0.13 | ok |
| CT-1 | 2025-12-22 | 05:05 | AUTO | 0 | 0.2 | 80 | 78 | 0 | 0.01 | 20.9 | 20.94 | 2 | 0.04 | ok |
| CT-1 | 2025-12-23 | 05:05 | AUTO | 0 | 0.1 | 80 | 79.4 | 0 | 0.04 | 20.9 | 20.9 | 0.6 | 0.04 | ok |
| CT-1 | 2025-12-24 | 05:05 | AUTO | 0 | 0.2 | 80 | 79.4 | 0 | 0.07 | 20.9 | 20.96 | 0.6 | 0.07 | ok |
| CT-1 | 2025-12-25 | 05:05 | AUTO | 0 | 0.2 | 80 | 80.2 | 0 | 0.05 | 20.9 | 20.97 | 0.2 | 0.07 | ok |
| CT-1 | 2025-12-26 | 05:05 | AUTO | 0 | 0.4 | 80 | 79.3 | 0 | 0.04 | 20.9 | 20.98 | 0.7 | 0.08 | ok |
| CT-1 | 2025-12-27 | 05:05 | AUTO | 0 | 0 | 80 | 80 | 0 | 0.03 | 20.9 | 20.98 | 0 | 0.08 | ok |
| CT-1 | 2025-12-28 | 05:05 | AUTO | 0 | 0.2 | 80 | 79.8 | 0 | 0 | 20.9 | 20.76 | 0.2 | 0.14 | ok |
| CT-1 | 2025-12-29 | 05:05 | AUTO | 0 | 0.3 | 80 | 79.8 | 0 | 0 | 20.9 | 20.84 | 0.3 | 0.06 | ok |
| CT-1 | 2025-12-30 | 05:05 | AUTO | 0 | 0.3 | 80 | 80.1 | 0 | 0.09 | 20.9 | 20.77 | 0.3 | 0.13 | ok |
| CT-1 | 2025-12-31 | 05:05 | AUTO | 0 | 0.3 | 80 | 79.8 | 0 | 0.03 | 20.9 | 20.91 | 0.3 | 0.03 | ok |
| CT-1 | 2026-01-01 | 05:05 | AUTO | 0 | 0.2 | 80 | 79.3 | 0 | 0.07 | 20.9 | 20.85 | 0.7 | 0.07 | ok |
| CT-1 | 2026-01-02 | 05:05 | AUTO | 0 | 0.2 | 80 | 80.3 | 0 | 0.03 | 20.9 | 20.9 | 0.3 | 0.03 | ok |
| CT-1 | 2026-01-03 | 05:05 | AUTO | 0 | 0.3 | 80 | 79.4 | 0 | 0.01 | 20.9 | 21 | 0.6 | 0.1 | ok |
| CT-1 | 2026-01-04 | 05:05 | AUTO | 0 | 0.5 | 80 | 80.8 | 0 | 0.02 | 20.9 | 20.97 | 0.8 | 0.07 | ok |
| CT-1 | 2026-01-05 | 05:05 | AUTO | 0 | 0 | 80 | 80.7 | 0 | 0.02 | 20.9 | 20.88 | 0.7 | 0.02 | ok |
| CT-1 | 2026-01-06 | 05:05 | AUTO | 0 | 0.1 | 80 | 80.2 | 0 | 0.02 | 20.9 | 21.04 | 0.2 | 0.14 | ok |
| CT-1 | 2026-01-07 | 05:05 | AUTO | 0 | 0.1 | 80 | 80.3 | 0 | 0.02 | 20.9 | 20.9 | 0.3 | 0.02 | ok |
| CT-1 | 2026-01-08 | 05:05 | AUTO | 0 | 0.5 | 80 | 79.8 | 0 | 0.05 | 20.9 | 20.91 | 0.5 | 0.05 | ok |
| CT-1 | 2026-01-09 | 05:05 | AUTO | 0 | 0.2 | 80 | 79.5 | 0 | 0.02 | 20.9 | 20.91 | 0.5 | 0.02 | ok |
| CT-1 | 2026-01-10 | 05:05 | AUTO | 0 | 0.3 | 80 | 79 | 0 | 0.08 | 20.9 | 20.87 | 1 | 0.08 | ok |
| CT-1 | 2026-01-11 | 05:05 | AUTO | 0 | 0.6 | 80 | 79.6 | 0 | 0.02 | 20.9 | 20.88 | 0.6 | 0.02 | ok |
| CT-1 | 2026-01-12 | 05:05 | AUTO | 0 | 0 | 80 | 80.6 | 0 | 0.06 | 20.9 | 21.04 | 0.6 | 0.14 | ok |
| CT-1 | 2026-01-13 | 05:05 | AUTO | 0 | 0.1 | 80 | 80.1 | 0 | 0.03 | 20.9 | 21.03 | 0.1 | 0.13 | ok |
| CT-1 | 2026-01-14 | 05:05 | AUTO | 0 | 0.2 | 80 | 80.3 | 0 | 0.04 | 20.9 | 20.93 | 0.3 | 0.04 | ok |
| CT-1 | 2026-01-15 | 05:05 | AUTO | 0 | 0.6 | 80 | 80.6 | 0 | 0.05 | 20.9 | 20.91 | 0.6 | 0.05 | ok |
| CT-1 | 2026-01-16 | 05:05 | AUTO | 0 | 0.3 | 80 | 81.1 | 0 | 0.03 | 20.9 | 20.75 | 1.1 | 0.15 | ok |
| CT-1 | 2026-01-17 | 05:05 | AUTO | 0 | 0 | 80 | 81 | 0 | 0.01 | 20.9 | 20.89 | 1 | 0.01 | ok |
| CT-1 | 2026-01-18 | 05:05 | AUTO | 0 | 0.4 | 80 | 81.7 | 0 | 0.06 | 20.9 | 20.86 | 1.7 | 0.06 | ok |
| CT-1 | 2026-01-19 | 05:05 | AUTO | 0 | 0.1 | 80 | 80.4 | 0 | 0.05 | 20.9 | 20.88 | 0.4 | 0.05 | ok |
| CT-1 | 2026-01-20 | 05:05 | AUTO | 0 | 0.3 | 80 | 80.4 | 0 | 0.02 | 20.9 | 20.99 | 0.4 | 0.09 | ok |
| CT-1 | 2026-01-21 | 05:05 | AUTO | 0 | 0.2 | 80 | 80.7 | 0 | 0.07 | 20.9 | 20.95 | 0.7 | 0.07 | ok |
| CT-1 | 2026-01-22 | 05:05 | AUTO | 0 | 0.2 | 80 | 82.5 | 0 | 0.08 | 20.9 | 20.84 | 2.5 | 0.08 | ok |
| CT-1 | 2026-01-23 | 05:05 | AUTO | 0 | 0.1 | 80 | 2.9 | 0 | 0.04 | 20.9 | 20.81 | 77.1 | 0.09 | FAILED |
| CT-1 | 2026-01-23 | 10:43 | MANUAL | 0 | 0.2 | 80 | 79.4 | 0 | 0.02 | 20.9 | 20.87 | 0.6 | 0.03 | ok |
| CT-1 | 2026-01-24 | 05:05 | AUTO | 0 | 0.1 | 80 | 80.2 | 0 | 0 | 20.9 | 20.78 | 0.2 | 0.12 | ok |
| CT-1 | 2026-01-25 | 05:05 | AUTO | 0 | 0 | 80 | 79.7 | 0 | 0.06 | 20.9 | 20.85 | 0.3 | 0.06 | ok |

… (313 more rows in the original file)

**Sheet: Fuel oil hours**

| Fuel oil hours, Condition A.2 |   |   |   |   |   |
|---|---|---|---|---|---|
| Clock hours with any oil, each turbine counted separately. 2025 from the fuel records workbook; January to May 2026 counted from the hourly sheets. |   |   |   |   |   |
| Month | CT-1 | CT-2 | Both | 12 months ending this month | Source |
| 2025-01-01 | 33 | 28 | 61 |   | Fuel\_records.xlsx, Oil hours 2025 |
| 2025-02-01 | 5 | 7 | 12 |   | Fuel\_records.xlsx, Oil hours 2025 |
| 2025-03-01 | 0 | 0 | 0 |   | Fuel\_records.xlsx, Oil hours 2025 |
| 2025-04-01 | 2 | 2 | 4 |   | Fuel\_records.xlsx, Oil hours 2025 |
| 2025-05-01 | 0 | 0 | 0 |   | Fuel\_records.xlsx, Oil hours 2025 |
| 2025-06-01 | 0 | 0 | 0 |   | Fuel\_records.xlsx, Oil hours 2025 |
| 2025-07-01 | 0 | 3 | 3 |   | Fuel\_records.xlsx, Oil hours 2025 |
| 2025-08-01 | 3 | 3 | 6 |   | Fuel\_records.xlsx, Oil hours 2025 |
| 2025-09-01 | 0 | 0 | 0 |   | Fuel\_records.xlsx, Oil hours 2025 |
| 2025-10-01 | 2 | 2 | 4 |   | Fuel\_records.xlsx, Oil hours 2025 |
| 2025-11-01 | 0 | 0 | 0 |   | Fuel\_records.xlsx, Oil hours 2025 |
| 2025-12-01 | 0 | 0 | 0 | 90 | Fuel\_records.xlsx, Oil hours 2025 |
| 2026-01-01 | 46 | 41 | 87 | 116 | Counted from the hourly sheets |
| 2026-02-01 | 7 | 15 | 22 | 126 | Counted from the hourly sheets |
| 2026-03-01 | 0 | 0 | 0 | 126 | Counted from the hourly sheets |
| 2026-04-01 | 0 | 3 | 3 | 125 | Counted from the hourly sheets |
| 2026-05-01 | 0 | 0 | 0 | 125 | Counted from the hourly sheets |
| Oil hours in this period (Dec to May) | 53 | 59 | 112 |   |   |
| Highest 12-month total in this period |   |   |   | 126 |   |

**Sheet: Fuel sulfur**

| Fuel sulfur records, Conditions A.1, A.10 and B.4 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Date | Bill of lading | Terminal | Net gallons | Sulfur, ppm by weight | Supplier certificate on file | Delivered to | Month | Gas sulfur, gr/100 scf | Source |
| 2026-01-20 | BOL 48216 | Port Everglades Terminal 4 | 7363 | 8 | Yes | CT tank TK-1 | Dec 2025 | 0.21 | Pipeline monthly quality statement |
| 2026-01-20 | BOL 48225 | Port Everglades Terminal 4 | 7194 | 7 | Yes | CT tank TK-1 | Jan 2026 | 0.24 | Pipeline monthly quality statement |
| 2026-01-20 | BOL 48229 | Port Everglades Terminal 4 | 7206 | 6 | Yes | CT tank TK-1 | Feb 2026 | 0.22 | Pipeline monthly quality statement |
| 2026-01-28 | BOL 48231 | Port Everglades Terminal 4 | 7370 | 7 | Yes | CT tank TK-1 | Mar 2026 | 0.19 | Pipeline monthly quality statement |
| 2026-01-28 | BOL 48235 | Port Everglades Terminal 4 | 7374 | 7 | Yes | CT tank TK-1 | Apr 2026 | 0.2 | Pipeline monthly quality statement |
| 2026-01-28 | BOL 48237 | Port Everglades Terminal 4 | 7473 | 6 | Yes | CT tank TK-1 | May 2026 | 0.23 | Pipeline monthly quality statement |
| 2026-01-28 | BOL 48238 | Port Everglades Terminal 4 | 7290 | 7 | Yes | CT tank TK-1 |   |   |   |
| 2026-01-30 | BOL 48243 | Port Everglades Terminal 4 | 7273 | 7 | Yes | CT tank TK-1 |   |   |   |
| 2026-01-30 | BOL 48246 | Port Everglades Terminal 4 | 7216 | 6 | Yes | CT tank TK-1 | Highest gas sulfur | 0.24 |   |
| 2026-01-30 | BOL 48254 | Port Everglades Terminal 4 | 7244 | 6 | Yes | CT tank TK-1 | Highest oil sulfur, ppm | 8 |   |
| 2026-01-30 | BOL 48255 | Port Everglades Terminal 4 | 7182 | 6 | Yes | CT tank TK-1 | Oil deliveries | 30 |   |
| 2026-02-04 | BOL 48259 | Port Everglades Terminal 4 | 7264 | 6 | Yes | CT tank TK-1 | Deliveries without certificate | 0 |   |
| 2026-02-04 | BOL 48264 | Port Everglades Terminal 4 | 7340 | 6 | Yes | CT tank TK-1 | Gallons to TK-1 | 211924 |   |
| 2026-02-04 | BOL 48273 | Port Everglades Terminal 4 | 7284 | 6 | Yes | CT tank TK-1 |   |   |   |
| 2026-02-04 | BOL 48277 | Port Everglades Terminal 4 | 7376 | 6 | Yes | CT tank TK-1 |   |   |   |
| 2026-02-04 | BOL 48278 | Port Everglades Terminal 4 | 7364 | 7 | Yes | CT tank TK-1 |   |   |   |
| 2026-02-05 | BOL 48281 | Port Everglades Terminal 4 | 7254 | 6 | Yes | CT tank TK-1 |   |   |   |
| 2026-02-05 | BOL 48283 | Port Everglades Terminal 4 | 7349 | 6 | Yes | CT tank TK-1 |   |   |   |
| 2026-02-05 | BOL 48284 | Port Everglades Terminal 4 | 7485 | 8 | Yes | CT tank TK-1 |   |   |   |
| 2026-02-05 | BOL 48290 | Port Everglades Terminal 4 | 7213 | 6 | Yes | CT tank TK-1 |   |   |   |
| 2026-02-05 | BOL 48296 | Port Everglades Terminal 4 | 7336 | 7 | Yes | CT tank TK-1 |   |   |   |
| 2026-02-09 | BOL 48302 | Port Everglades Terminal 4 | 7274 | 7 | Yes | CT tank TK-1 |   |   |   |
| 2026-02-09 | BOL 48310 | Port Everglades Terminal 4 | 7270 | 5 | Yes | CT tank TK-1 |   |   |   |
| 2026-02-09 | BOL 48315 | Port Everglades Terminal 4 | 7191 | 8 | Yes | CT tank TK-1 |   |   |   |
| 2026-02-09 | BOL 48321 | Port Everglades Terminal 4 | 7386 | 5 | Yes | CT tank TK-1 |   |   |   |
| 2026-02-09 | BOL 48330 | Port Everglades Terminal 4 | 7394 | 6 | Yes | CT tank TK-1 |   |   |   |
| 2026-04-20 | BOL 48337 | Port Everglades Terminal 4 | 7476 | 5 | Yes | CT tank TK-1 |   |   |   |
| 2026-04-20 | BOL 48345 | Port Everglades Terminal 4 | 7203 | 8 | Yes | CT tank TK-1 |   |   |   |
| 2026-04-20 | BOL 48348 | Port Everglades Terminal 4 | 7280 | 5 | Yes | CT tank TK-1 |   |   |   |
| 2026-04-20 | BOL 48371 | Port Everglades Terminal 4 | 610 | 6 | Yes | BSG-1 and FP-1 day tanks |   |   |   |

**Sheet: Engine hours**

| Emergency engine hours, Conditions B.2 and B.3 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run log as received (plant clock), with the use re-sorted in the yellow column against the control room eLog. |   |   |   |   |   |   |   |   |   |   |   |   |
| Engine | Date | Start | Stop | Meter start | Meter stop | Hours (log) | Log code | Reason in log | Opr | Hours from meter | Use for this report | Why changed |
| BSG-1 | 2025-12-03 | 10:35 | 11:35 | 412.6 | 413.6 | 1 | T | Monthly loaded test | AB | 1 | Testing |   |
| BSG-1 | 2025-12-10 | 10:21 | 10:51 | 413.6 | 414.1 | 0.5 | T | Weekly test, no load | CD | 0.5 | Testing |   |
| BSG-1 | 2025-12-17 | 10:22 | 10:52 | 414.1 | 414.6 | 0.5 | T | Weekly test, no load | CD | 0.5 | Testing |   |
| BSG-1 | 2025-12-24 | 10:24 | 10:54 | 414.6 | 415.1 | 0.5 | T | Weekly test, no load | KG | 0.5 | Testing |   |
| BSG-1 | 2025-12-31 | 10:08 | 10:38 | 415.1 | 415.6 | 0.5 | T | Weekly test, no load | KG | 0.5 | Testing |   |
| BSG-1 | 2026-01-07 | 10:16 | 11:16 | 415.6 | 416.6 | 1 | T | Monthly loaded test | GL | 1 | Testing |   |
| BSG-1 | 2026-01-14 | 10:06 | 10:36 | 416.6 | 417.1 | 0.5 | T | Weekly test, no load | KG | 0.5 | Testing |   |
| BSG-1 | 2026-01-21 | 10:20 | 10:50 | 417.1 | 417.6 | 0.5 | T | Weekly test, no load | AB | 0.5 | Testing |   |
| BSG-1 | 2026-01-28 | 10:11 | 10:41 | 417.6 | 418.1 | 0.5 | T | Weekly test, no load | CD | 0.5 | Testing |   |
| BSG-1 | 2026-02-04 | 10:32 | 11:32 | 418.1 | 419.1 | 1 | T | Monthly loaded test | CD | 1 | Testing |   |
| BSG-1 | 2026-02-11 | 10:35 | 11:05 | 419.1 | 419.6 | 0.5 | T | Weekly test, no load | AB | 0.5 | Testing |   |
| BSG-1 | 2026-02-18 | 10:04 | 10:34 | 419.6 | 420.1 | 0.5 | T | Weekly test, no load | KG | 0.5 | Testing |   |
| BSG-1 | 2026-02-25 | 10:19 | 10:49 | 420.1 | 420.6 | 0.5 | T | Weekly test, no load | GL | 0.5 | Testing |   |
| BSG-1 | 2026-03-04 | 10:14 | 11:14 | 420.6 | 421.6 | 1 | T | Monthly loaded test | KG | 1 | Testing |   |
| BSG-1 | 2026-03-11 | 10:07 | 10:37 | 421.6 | 422.1 | 0.5 | T | Weekly test, no load | KG | 0.5 | Testing |   |
| BSG-1 | 2026-03-17 | 16:12 | 22:25 | 422.1 | 428.3 | 6.2 | E | Loss of station service, 138 kV trip | CD | 6.2 | Emergency |   |
| BSG-1 | 2026-03-18 | 10:34 | 11:04 | 428.3 | 428.8 | 0.5 | T | Weekly test, no load | CD | 0.5 | Testing |   |
| BSG-1 | 2026-03-25 | 10:21 | 10:51 | 428.8 | 429.3 | 0.5 | T | Weekly test, no load | CD | 0.5 | Testing |   |
| BSG-1 | 2026-04-01 | 10:26 | 11:26 | 429.3 | 430.3 | 1 | T | Monthly loaded test | AB | 1 | Testing |   |
| BSG-1 | 2026-04-08 | 10:02 | 10:32 | 430.3 | 430.8 | 0.5 | T | Weekly test, no load | CD | 0.5 | Testing |   |
| BSG-1 | 2026-04-15 | 10:38 | 11:08 | 430.8 | 431.3 | 0.5 | T | Weekly test, no load | GL | 0.5 | Testing |   |
| BSG-1 | 2026-04-22 | 10:37 | 11:07 | 431.3 | 431.8 | 0.5 | T | Weekly test, no load | KG | 0.5 | Testing |   |
| BSG-1 | 2026-04-29 | 10:27 | 10:57 | 431.8 | 432.3 | 0.5 | T | Weekly test, no load | KG | 0.5 | Testing |   |
| BSG-1 | 2026-05-06 | 10:14 | 11:14 | 432.3 | 433.3 | 1 | T | Monthly loaded test | GL | 1 | Testing |   |
| BSG-1 | 2026-05-12 | 15:01 | 19:37 | 433.3 | 437.9 | 4.6 | T | Extended load run | CD | 4.6 | Peak shaving | eLog 5/12 to 5/14: house load moved off the tie 1500 to 1930 because the import demand charge is set on the monthly peak |
| BSG-1 | 2026-05-13 | 10:34 | 11:04 | 437.9 | 438.4 | 0.5 | T | Weekly test, no load | CD | 0.5 | Testing |   |
| BSG-1 | 2026-05-13 | 15:00 | 19:30 | 438.4 | 442.9 | 4.5 | T | Extended load run | CD | 4.5 | Peak shaving | eLog 5/12 to 5/14: house load moved off the tie 1500 to 1930 because the import demand charge is set on the monthly peak |
| BSG-1 | 2026-05-14 | 15:02 | 19:26 | 442.9 | 447.3 | 4.4 | T | Extended load run | KG | 4.4 | Peak shaving | eLog 5/12 to 5/14: house load moved off the tie 1500 to 1930 because the import demand charge is set on the monthly peak |
| BSG-1 | 2026-05-20 | 10:24 | 10:54 | 447.3 | 447.8 | 0.5 | T | Weekly test, no load | AB | 0.5 | Testing |   |
| BSG-1 | 2026-05-27 | 10:14 | 10:44 | 447.8 | 448.3 | 0.5 | T | Weekly test, no load | CD | 0.5 | Testing |   |
| FP-1 | 2025-12-05 | 13:11 | 13:41 | 233.1 | 233.6 | 0.5 | T | Weekly churn test | KG | 0.5 | Testing |   |
| FP-1 | 2025-12-12 | 13:02 | 13:32 | 233.6 | 234.1 | 0.5 | T | Weekly churn test | CD | 0.5 | Testing |   |
| FP-1 | 2025-12-19 | 13:26 | 13:56 | 234.1 | 234.6 | 0.5 | T | Weekly churn test | CD | 0.5 | Testing |   |
| FP-1 | 2025-12-26 | 13:02 | 13:32 | 234.6 | 235.1 | 0.5 | T | Weekly churn test | AB | 0.5 | Testing |   |
| FP-1 | 2026-01-02 | 13:34 | 14:04 | 235.1 | 235.6 | 0.5 | T | Weekly churn test | CD | 0.5 | Testing |   |
| FP-1 | 2026-01-09 | 13:11 | 13:41 | 235.6 | 236.1 | 0.5 | T | Weekly churn test | GL | 0.5 | Testing |   |
| FP-1 | 2026-01-16 | 13:18 | 13:48 | 236.1 | 236.6 | 0.5 | T | Weekly churn test | KG | 0.5 | Testing |   |
| FP-1 | 2026-01-23 | 13:35 | 14:05 | 236.6 | 237.1 | 0.5 | T | Weekly churn test | KG | 0.5 | Testing |   |
| FP-1 | 2026-01-30 | 13:03 | 13:33 | 237.1 | 237.6 | 0.5 | T | Weekly churn test | GL | 0.5 | Testing |   |
| FP-1 | 2026-02-06 | 13:11 | 13:41 | 237.6 | 238.1 | 0.5 | T | Weekly churn test | CD | 0.5 | Testing |   |
| FP-1 | 2026-02-13 | 13:39 | 14:09 | 238.1 | 238.6 | 0.5 | T | Weekly churn test | AB | 0.5 | Testing |   |
| FP-1 | 2026-02-20 | 13:03 | 13:33 | 238.6 | 239.1 | 0.5 | T | Weekly churn test | CD | 0.5 | Testing |   |
| FP-1 | 2026-02-27 | 13:21 | 13:51 | 239.1 | 239.6 | 0.5 | T | Weekly churn test | CD | 0.5 | Testing |   |
| FP-1 | 2026-03-06 | 13:39 | 14:09 | 239.6 | 240.1 | 0.5 | T | Weekly churn test | KG | 0.5 | Testing |   |
| FP-1 | 2026-03-13 | 13:10 | 13:40 | 240.1 | 240.6 | 0.5 | T | Weekly churn test | KG | 0.5 | Testing |   |
| FP-1 | 2026-03-20 | 13:33 | 14:03 | 240.6 | 241.1 | 0.5 | T | Weekly churn test | GL | 0.5 | Testing |   |
| FP-1 | 2026-03-27 | 13:15 | 13:45 | 241.1 | 241.6 | 0.5 | T | Weekly churn test | KG | 0.5 | Testing |   |
| FP-1 | 2026-04-03 | 13:02 | 13:32 | 241.6 | 242.1 | 0.5 | T | Weekly churn test | AB | 0.5 | Testing |   |
| FP-1 | 2026-04-10 | 13:09 | 13:39 | 242.1 | 242.6 | 0.5 | T | Weekly churn test | CD | 0.5 | Testing |   |
| FP-1 | 2026-04-17 | 13:34 | 14:04 | 242.6 | 243.1 | 0.5 | T | Weekly churn test | CD | 0.5 | Testing |   |
| FP-1 | 2026-04-24 | 13:29 | 13:59 | 243.1 | 243.6 | 0.5 | T | Weekly churn test | AB | 0.5 | Testing |   |
| FP-1 | 2026-05-01 | 13:24 | 13:54 | 243.6 | 244.1 | 0.5 | T | Weekly churn test | KG | 0.5 | Testing |   |
| FP-1 | 2026-05-08 | 13:31 | 14:01 | 244.1 | 244.6 | 0.5 | T | Weekly churn test | GL | 0.5 | Testing |   |
| FP-1 | 2026-05-15 | 13:31 | 14:01 | 244.6 | 245.1 | 0.5 | T | Weekly churn test | KG | 0.5 | Testing |   |
| FP-1 | 2026-05-22 | 13:14 | 13:44 | 245.1 | 245.6 | 0.5 | T | Weekly churn test | KG | 0.5 | Testing |   |
| FP-1 | 2026-05-29 | 13:34 | 14:04 | 245.6 | 246.1 | 0.5 | T | Weekly churn test | CD | 0.5 | Testing |   |
| Engine | Use | Dec 2025 | Jan to May 2026 | Whole period |   |   |   |   |   |   |   |   |

… (7 more rows in the original file)

… (2 more sheets in the original file: Event evidence, Checks)

## Dairy\_Road\_Semiannual\_Air\_Report\_Dec2025-May2026.docx

[Open the file](output/Dairy_Road_Semiannual_Air_Report_Dec2025-May2026.docx) · Word document, 50 KB

**Gold Coast Joint Power Agency**

2600 Ponce de Leon Boulevard, Suite 710, Coral Gables, FL 33134

June \_\_\_\_, 2026

Miami-Dade County RER, Division of Environmental Resources Management (DERM)  
Air Quality Management  
701 NW 1st Court  
Miami, FL 33136

**Semiannual Monitoring and Excess Emissions Report, December 1, 2025 to May 31, 2026  
Dairy Road Peaking Station, Facility ID 0251187, Permit No. 0251187-011-AV**

To the Air Quality Management staff:

Enclosed is the signed original of our semiannual report under Conditions FW.3 and A.9. It covers combustion turbines CT-1 and CT-2 and emergency engines BSG-1 and FP-1. A copy is going to U.S. EPA Region 4.

The report identifies six deviations:

- NOx was above the 24-hour limit on three days: CT-2 on February 10, CT-1 on March 27 (your reference AQ-26-0418) and CT-2 on May 19. The February and March events also produced nine hours of excess emissions under 40 CFR Part 60, Subpart KKKK.

- We have found no record that DERM was notified of the February 10 event.

- The black start engine, BSG-1, ran 13.5 hours on May 12 to 14 to hold down purchased power demand. Condition B.2 does not allow that use.

- The CT-1 NOx monitor was out of control for 20 operating hours on May 2 to 4, and the data system recorded those hours as valid. This report treats them as monitor downtime.

The water injection pump trip behind the March 27 event could reasonably have been prevented. We have therefore left every hour of that day in the 24-hour average. The same is true of the reduced water injection on May 19.

CT-1 monitor downtime was 5.5 percent of operating time. That is above the 5 percent level in 40 CFR 60.7(d), so the filing contains the full excess emissions report as well as the summary forms.

Please direct questions to Beverly Baker, Environmental and Regulatory Affairs Manager, at bbaker@goldcoastjpa.org.

Sincerely,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Otis King  
General Manager and Responsible Official  
Gold Coast Joint Power Agency

Enclosure  
cc: U.S. EPA Region 4, Air Enforcement Branch, 61 Forsyth Street SW, Atlanta, GA 30303

Semiannual Monitoring and Excess Emissions Report

Dairy Road Peaking Station, 11875 NW Dairy Road, Miami, FL 33178. Facility ID 0251187, Permit No. 0251187-011-AV  
Reporting period December 1, 2025 to May 31, 2026  
Prepared by Gabriel Long, Coral Rock Operating Services, Inc., for Gold Coast Joint Power Agency

#### 1. Summary

Both turbines met the 24-hour NOx limit on 105 of the 108 turbine-days that could be evaluated. Three days were above it. Six deviations are reported. Fuel oil hours and fuel sulfur were well inside their limits.

| **Turbines**                                                              | **CT-1**      | **CT-2**      |
|---------------------------------------------------------------------------|---------------|---------------|
| Operating hours (clock hours with fuel on)                                | 710           | 606           |
| Days with fuel on / days with valid NOx data                              | 59 / 57       | 51 / 51       |
| Days above the 24-hour NOx limit (A.4)                                    | **1**         | **2**         |
| Excess emissions, 4-hour average (A.5), hours and share of operating time | **5** (0.70%) | **4** (0.66%) |
| CEMS downtime, hours and share of operating time                          | **39** (5.5%) | 9 (1.5%)      |
| Fuel oil hours in the period                                              | 53            | 59            |
| Highest 12-month fuel oil total, both turbines (limit 400)                | 126           |               |

| **Engine hours by use**          | **BSG-1** | **FP-1** |
|----------------------------------|-----------|----------|
| Testing and maintenance          | 16.0      | 13.0     |
| Emergency                        | 6.2       | 0.0      |
| Peak shaving, not allowed by B.2 | **13.5**  | 0.0      |
| Total on the hour meter          | 35.7      | 13.0     |

| **No.** | **Date**     | **Unit** | **What happened**                                                                                                    | **Conditions**      |
|---------|--------------|----------|----------------------------------------------------------------------------------------------------------------------|---------------------|
| **D-1** | Feb 10       | CT-2     | Water injection valve failed. 24-hour NOx 24.8 ppm against 20.0; 4 hours above the NSPS limit.                       | A.3, A.4, A.5       |
| **D-2** | Mar 27       | CT-1     | Water injection pump tripped on a plugged strainer. 24-hour NOx 21.1 ppm against 20.0; 5 hours above the NSPS limit. | FW.1, A.3, A.4, A.5 |
| **D-3** | May 19       | CT-2     | Water injection cut back to save demineralized water. 24-hour NOx 29.8 ppm against 20.0.                             | FW.1, A.4           |
| **D-4** | May 12 to 14 | BSG-1    | Emergency engine used for peak shaving, 13.5 hours.                                                                  | B.2, B.3            |
| **D-5** | May 2 to 4   | CT-1     | NOx monitor out of control for 20 operating hours; data recorded as valid.                                           | A.6                 |
| **D-6** | Feb 11       | CT-2     | No record that DERM was notified of D-1 within one working day.                                                      | FW.2                |

All NOx values are ppmvd at 15 percent O2. All times are Eastern Standard Time, as the CEMS data system records them. From March 8 local clock time is one hour later.

#### 2. Summary reports, gaseous excess emissions and monitoring system performance

Form of 40 CFR 60.7(d), Figure 1. Pollutant: NOx. Company: Gold Coast Joint Power Agency, 2600 Ponce de Leon Boulevard, Suite 710, Coral Gables, FL 33134.

##### CT-1 (EU 001)

| **Item**                      | **Value**                                                                                                              |
|-------------------------------|------------------------------------------------------------------------------------------------------------------------|
| Reporting period              | December 1, 2025 to May 31, 2026                                                                                       |
| Process unit                  | Simple cycle combustion turbine, 48.0 MW at ISO conditions, natural gas and ultra low sulfur fuel oil, water injection |
| Emission limitation           | 25 ppmvd at 15% O2 on gas, 74 on oil, 96 below 75% of peak load; 4-hour rolling average                                |
| Monitor                       | Thermo 42iQ-LS NOx, s/n 1180512207; Servomex 1440 O2, s/n 01440D-3318                                                  |
| Latest certification or audit | RATA November 13, 2025, passed. Linearity May 27, 2026, passed.                                                        |
| Total source operating time   | 710 hours                                                                                                              |

| **Excess emissions**           | **Hours** | **CMS downtime**                       | **Hours** |
|--------------------------------|-----------|----------------------------------------|-----------|
| a\. Startup/shutdown           | 0         | a\. Monitor equipment malfunctions     | 32        |
| b\. Control equipment problems | 5         | b\. Non-monitor equipment malfunctions | 5         |
| c\. Process problems           | 0         | c\. Quality assurance calibration      | 2         |
| d\. Other known causes         | 0         | d\. Other known causes                 | 0         |
| e\. Unknown causes             | 0         | e\. Unknown causes                     | 0         |
| **Total duration**             | **5**     | **Total CMS downtime**                 | **39**    |
| Percent of operating time      | 0.70      | Percent of operating time              | 5.5       |

##### CT-2 (EU 002)

| **Item**                      | **Value**                                                                                                              |
|-------------------------------|------------------------------------------------------------------------------------------------------------------------|
| Reporting period              | December 1, 2025 to May 31, 2026                                                                                       |
| Process unit                  | Simple cycle combustion turbine, 48.0 MW at ISO conditions, natural gas and ultra low sulfur fuel oil, water injection |
| Emission limitation           | 25 ppmvd at 15% O2 on gas, 74 on oil, 96 below 75% of peak load; 4-hour rolling average                                |
| Monitor                       | Thermo 42iQ-LS NOx, s/n 1180512211; Servomex 1440 O2, s/n 01440D-3321                                                  |
| Latest certification or audit | RATA November 14, 2025, passed. Linearity May 14, 2026, passed.                                                        |
| Total source operating time   | 606 hours                                                                                                              |

| **Excess emissions**           | **Hours** | **CMS downtime**                       | **Hours** |
|--------------------------------|-----------|----------------------------------------|-----------|
| a\. Startup/shutdown           | 0         | a\. Monitor equipment malfunctions     | 6         |
| b\. Control equipment problems | 4         | b\. Non-monitor equipment malfunctions | 0         |
| c\. Process problems           | 0         | c\. Quality assurance calibration      | 3         |
| d\. Other known causes         | 0         | d\. Other known causes                 | 0         |
| e\. Unknown causes             | 0         | e\. Unknown causes                     | 0         |
| **Total duration**             | **4**     | **Total CMS downtime**                 | **9**     |
| Percent of operating time      | 0.66      | Percent of operating time              | 1.5       |

##### Changes in the CMS, process or controls since the last report

- CMS: CT-1 NOx analyzer ozone generator board replaced January 23. CT-2 O2 cell replaced March 12. Data system (DAHS) software updated to version 7.3.1 on both units April 21.

- Controls: solenoid coil replaced on CT-2 water injection valve FV-2210, February 10. Water injection strainer pressure drop added to the daily rounds of both turbines, with element change required at 15 psid, April 8.

- Process: none.

#### 3. Deviations, causes and corrective actions

##### D-1. CT-2, February 10: water injection valve failure

| **Measured**                | 24-hour average **24.8 ppm**, limit 20.0, after excluding the two highest hours (07:00 and 08:00) under Condition A.8. With nothing excluded it is 32.1 ppm. Hourly NOx peaked at 77.9 ppm. The 4-hour average was above the NSPS limit for 4 hours (Section 4). |
|-----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Without water injection** | 06:06, when the load permissive was met, to 08:52: 2 hours 46 minutes. Dispatch was short of generation and asked for the unit to stay at load, about 45 MW.                                                                                                     |
| **Cause**                   | Solenoid coil on valve FV-2210 failed open circuit. The valve and coil had passed the annual stroke and resistance check on January 14, and the coil was 3 years into a 10-year life. The permittee considers this a malfunction.                                |
| **Corrective action**       | New coil fitted the same morning, valve stroked 12 times, water flowing at 08:52, NOx 17 ppm by 09:05. No further preventive measure is on record.                                                                                                               |

##### D-2. CT-1, March 27: water injection pump trip (DERM reference AQ-26-0418)

| **Measured**                | 24-hour average **21.1 ppm**, limit 20.0, on all 24 hours. Hourly NOx peaked at 74.6 ppm. The 4-hour average was above the NSPS limit for 5 hours (Section 4).                                                                                                                                                                                                                                                                             |
|-----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Without water injection** | 16:20 to 17:55: 1 hour 35 minutes (17:20 to 18:55 local time). Dispatch declined a load reduction because a 138 kV tie line was out of service. The unit held about 43 MW.                                                                                                                                                                                                                                                                 |
| **Cause**                   | Pump A tripped on low suction pressure. Its suction strainer was 80 percent blocked with resin fines from a cracked resin trap in the rented demineralizer trailer. Standby pump B had been out of service since February 19 with a leaking seal.                                                                                                                                                                                          |
| **Why it was preventable**  | The strainer alarm first came in on March 9 at 12 psid. Pressure drop reached the manufacturer’s 15 psid change-out point on March 13 and 18 psid on March 26. Two spare elements were in stores from March 9. The work was due March 16, then moved to the April outage, although CT-1 was off line March 14 to 19. Once the pump tripped, the change took about an hour. Condition FW.1 therefore applies and no hour has been excluded. |
| **Corrective action**       | Element replaced and pump restarted the same day. Strainer pressure drop is now on the daily round sheet for both turbines with 15 psid as a hard limit (April 8). Trailer replaced April 10. Pump B returned to service April 21.                                                                                                                                                                                                         |
| **Notice**                  | Telephoned to DERM March 30 at 09:35 local time, the next working day.                                                                                                                                                                                                                                                                                                                                                                     |

##### D-3. CT-2, May 19: reduced water injection

| **Measured**          | 24-hour average **29.8 ppm**, limit 20.0, after excluding the startup and shutdown hours. With nothing excluded it is 30.4 ppm. Hourly NOx was 26.7 to 31.1 ppm between them.                                            |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **What happened**     | Demineralized water was down to 30 percent of the tank. At 12:14 the water-to-fuel ratio was cut from the normal 0.86 to 0.55 to make the water last, with the unit near 35 MW. It ran that way until shutdown at 21:38. |
| **NSPS**              | No excess emissions. Load stayed below 36.0 MW, 75 percent of peak load, where the limit is 96 ppm.                                                                                                                      |
| **Cause**             | The demineralizer trailer exchange was due May 18, but the purchase order did not reach the vendor until that afternoon. This could have been prevented, so no malfunction is claimed.                                   |
| **Corrective action** | Trailer arrived that evening and the tank was refilled overnight. A standing order for trailer exchanges is in progress with purchasing (work order 26-0163, open).                                                      |

##### D-4. BSG-1, May 12 to 14: emergency engine used for peak shaving

| **What happened**     | The engine carried station house load for **13.5 hours**: 4.6 on May 12, 4.5 on May 13 and 4.4 on May 14. The purpose was to lower the monthly peak on which the Agency’s import demand charge is set. There was no emergency.                                                                                                                                         |
|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Requirement**       | 40 CFR 60.4211(f)(3) does not allow an emergency engine’s non-emergency hours to be used for peak shaving. Under 60.4211(f), an engine not operated within paragraphs (f)(1) to (3) is not considered an emergency engine and must meet the requirements for non-emergency engines. This report does not settle that question for BSG-1, which is certified to Tier 2. |
| **Records**           | The run log entered these runs as testing, “extended load run”. They are reported here by their actual use (B.3).                                                                                                                                                                                                                                                      |
| **Corrective action** | The runs ended May 14. The log shows only weekly tests from then through May 31.                                                                                                                                                                                                                                                                                       |

##### D-5. CT-1, May 2 to 4: NOx monitor out of control

| **What happened**     | Daily calibrations on May 2, 3 and 4 read about 63 ppm on 80 ppm gas. The monitor was out of control under 40 CFR Part 75 from 05:05 on May 2 to 13:58 on May 4, which covers **20 operating hours**. The DAHS did not flag the failures and coded the hours valid.                                                      |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Effect**            | The readings were low by about one fifth. None of them is used in this report. May 2 and May 3 have no valid NOx data, so their 24-hour averages cannot be evaluated. The water-to-fuel ratio was normal whenever the unit was at load.                                                                                  |
| **Cause**             | Partly plugged sample orifice. The calibration status tag stopped passing through the DAHS after the April 21 software update.                                                                                                                                                                                           |
| **Corrective action** | Orifice cleaned, leak check done, calibration passed at 79.7 ppm. Orifice cleaning added to the monthly maintenance. The DAHS fault is still open with the vendor (ticket 88213, work order 26-0150). All 370 calibration checks in the period were re-tested for this report, and no other unflagged failure was found. |

##### D-6. CT-2, February 11: notice of the February 10 malfunction

| **What happened**     | Condition FW.2 requires notice within one working day of excess emissions from a malfunction. The control room log has no entry showing that DERM was told of D-1. |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Corrective action** | This report gives the nature, extent, duration, cause and correction of the event.                                                                                 |

#### 4. Excess emissions and monitor downtime detail

This section is the report required by 40 CFR 60.7(c). CT-1 needs it because its monitor downtime was above 5 percent of operating time. CT-2 is included for completeness.

##### How the averages were made

- **4-hour average.** The operating hour and the three operating hours before it, with at least three valid. Startup, shutdown and malfunction hours are included, as 40 CFR 60.4375(a) requires. No average could be formed for 43 CT-1 hours and 11 CT-2 hours.

- **Limit on the 4-hour average.** The average of the four hourly limits (60.4380(b)(3)). An hour that fell below 36.0 MW at any point, 75 percent of the 48.0 MW peak load, takes the 96 ppm limit. Other hours take 74 ppm with any oil and 25 ppm on gas alone.

- **24-hour average.** All valid hours in the day, less up to two startup, shutdown or malfunction hours (A.8). The highest two are taken out every day by the same rule. Appendix A lists each one.

- **Missing data.** Part 75 substitute values are not used in any average.

##### Excess emissions by hour

| **Unit** | **Date** | **Hour beginning** | **Gross MW** | **Hourly NOx** | **4-hour average** | **Limit** | **Cause**          |
|----------|----------|--------------------|--------------|----------------|--------------------|-----------|--------------------|
| CT-2     | Feb 10   | 08:00              | 44.8         | 73.3           | 67.5               | 60.5      | D-1, valve failure |
| CT-2     | Feb 10   | 09:00              | 44.8         | 17.9           | 60.5               | 42.8      | D-1, valve failure |
| CT-2     | Feb 10   | 10:00              | 44.9         | 17.4           | 46.6               | 25.0      | D-1, valve failure |
| CT-2     | Feb 10   | 11:00              | 44.8         | 17.2           | 31.5               | 25.0      | D-1, valve failure |
| CT-1     | Mar 27   | 16:00              | 43.4         | 57.4           | 27.4               | 25.0      | D-2, pump trip     |
| CT-1     | Mar 27   | 17:00              | 43.5         | 74.6           | 41.8               | 25.0      | D-2, pump trip     |
| CT-1     | Mar 27   | 18:00              | 43.7         | 18.1           | 42.1               | 25.0      | D-2, pump trip     |
| CT-1     | Mar 27   | 19:00              | 44.0         | 17.0           | 41.8               | 25.0      | D-2, pump trip     |
| CT-1     | Mar 27   | 20:00              | 44.3         | 16.7           | 31.6               | 25.0      | D-2, pump trip     |

CT-2 excess emissions began February 10 at 08:00 and ended at 12:00. CT-1 excess emissions began March 27 at 16:00 and ended at 21:00. Both came from control equipment problems. No excess emissions came from startup or shutdown.

##### Monitor downtime by event

| **Unit** | **From**      | **To**        | **Operating hours** | **Cause and repair**                                                                                                                                                           |
|----------|---------------|---------------|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CT-1     | Jan 22, 09:20 | Jan 23, 10:43 | 12                  | NOx analyzer ozone generator board failed. Board replaced, recalibrated.                                                                                                       |
| CT-1     | Feb 25, 10:00 | Feb 25, 11:54 | 2                   | First quarter linearity check, unit on line. Passed.                                                                                                                           |
| CT-1     | Apr 2, 14:06  | Apr 2, 18:54  | 5                   | Shelter 1 lost power when the MCC-3 feeder tripped. Breaker bucket replaced, recalibrated.                                                                                     |
| CT-1     | May 2, 05:05  | May 4, 13:58  | 20                  | Daily calibrations failed low (about 63 ppm on 80 ppm gas): sample orifice partly plugged. Cleaned, leak checked, recalibrated. DAHS wrongly coded these hours valid (MODC 1). |
| CT-2     | Dec 16, 09:00 | Dec 16, 11:57 | 3                   | Fourth quarter linearity check and probe blowback, unit on line. Passed.                                                                                                       |
| CT-2     | Mar 12, 13:05 | Mar 12, 18:56 | 6                   | O2 cell failed. Cell replaced, recalibrated.                                                                                                                                   |

#### 5. Permit condition status

| **Condition**                                   | **Status for the period**                                                                                                           |
|-------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| **FW.1 General prohibition**                    | **Deviation**, D-2 and D-3.                                                                                                         |
| **FW.2 Malfunction notification**               | D-2: notice given in time. D-1: **deviation**, see D-6. D-3 is not claimed as a malfunction, and no separate notice is logged.      |
| **FW.3, FW.4 Semiannual report, certification** | This report. Due June 30, 2026.                                                                                                     |
| **A.1 Fuels**                                   | In compliance. Highest gas sulfur 0.24 gr/100 scf (limit 2.0). Highest fuel oil sulfur 8 ppm (limit 15).                            |
| **A.2 Fuel oil hours**                          | In compliance. Highest 12-month total 126 hours, for the 12 months ending February and March 2026 (limit 400).                      |
| **A.3 Water injection**                         | **Deviation**, D-1 and D-2. On May 19 (D-3) water injection was in service at a reduced ratio.                                      |
| **A.4 NOx, 24-hour block**                      | **Deviation** on three days: D-1, D-2, D-3. Met on the other 105 days with valid data. Not evaluated for CT-1 on May 2 and 3.       |
| **A.5 NOx, NSPS**                               | **Excess emissions**, 5 hours on CT-1 and 4 hours on CT-2: D-2, D-1.                                                                |
| **A.6 CEMS**                                    | **Deviation**, D-5. Quarterly linearity checks passed on both units. All other downtime is listed in Section 4.                     |
| **A.7, A.8 Averages and exclusions**            | Applied as described in Section 4. 211 hourly averages excluded, listed in Appendix A.                                              |
| **A.9 NSPS report**                             | Sections 2 and 4.                                                                                                                   |
| **A.10 Fuel records**                           | In compliance. Supplier certificates on file for all 30 fuel oil deliveries. Pipeline sulfur statements on file for all six months. |
| **B.1, B.2 Engine operation**                   | BSG-1: **deviation**, D-4. FP-1: in compliance.                                                                                     |
| **B.3 Engine hour records**                     | Meter readings complete. Reason recorded wrongly for three BSG-1 runs (D-4).                                                        |
| **B.4 Engine fuel**                             | In compliance. One delivery to the engine tanks, 6 ppm sulfur.                                                                      |

For information: hourly heat input was above the maximum listed for the turbines in permit Section I (462 MMBtu/hour on gas, 455 on oil) in 31 cold-weather hours between January 28 and February 2. The highest was 467.9. Section III sets no heat input limit, so this is not reported as a deviation.

#### 6. Emergency engines

| **Hours**                                                                  | **BSG-1** | **FP-1** |
|----------------------------------------------------------------------------|-----------|----------|
| Hour meter, start of first run in the period                               | 412.6     | 233.1    |
| Hour meter, end of last run in the period                                  | 448.3     | 246.1    |
| Testing and maintenance, December 2025                                     | 3.0       | 2.0      |
| Testing and maintenance, January to May 2026 (limit 100 per calendar year) | 13.0      | 11.0     |
| Emergency: loss of station service, March 17                               | 6.2       | 0.0      |
| Peak shaving, May 12 to 14                                                 | 13.5      | 0.0      |

#### 7. Certification by the Responsible Official

I certify that, based on information and belief formed after reasonable inquiry, the statements and information in this document are true, accurate and complete.

Signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Otis King, General Manager, Gold Coast Joint Power Agency  
Responsible Official, Permit No. 0251187-011-AV

#### Appendix A. 24-hour averages and data excluded under Condition A.8

One row per day with fuel on. Hours shown are hour beginning, Eastern Standard Time. SU startup, SD shutdown, MF malfunction. Shaded rows are above the limit.

##### CT-1

| **Date**     | **Valid / operating hours** | **24-hour average** | **Limit** | **Hourly averages excluded, ppm** |
|--------------|-----------------------------|---------------------|-----------|-----------------------------------|
| Dec 4, 2025  | 13 / 13                     | 17.3                | 20.0      | 05:00 SU 50.1; 17:00 SD 22.1      |
| Dec 8, 2025  | 13 / 13                     | 15.7                | 20.0      | 05:00 SU 41.1; 17:00 SD 27.2      |
| Dec 17, 2025 | 12 / 12                     | 16.9                | 20.0      | 05:00 SU 43.1; 16:00 SD 21.7      |
| Dec 21, 2025 | 11 / 11                     | 17.1                | 20.0      | 05:00 SU 38.9; 15:00 SD 22.7      |
| Dec 23, 2025 | 9 / 9                       | 17.2                | 20.0      | 06:00 SU 40.8; 14:00 SD 22.9      |
| Dec 24, 2025 | 11 / 11                     | 16.9                | 20.0      | 06:00 SU 48.5; 16:00 SD 26.4      |
| Dec 25, 2025 | 14 / 14                     | 17.6                | 20.0      | 05:00 SU 39.5; 18:00 SD 27.4      |
| Dec 27, 2025 | 10 / 10                     | 16.8                | 20.0      | 05:00 SU 49.5; 14:00 SD 21.9      |
| Dec 28, 2025 | 15 / 15                     | 16.4                | 20.0      | 05:00 SU 41.3; 19:00 SD 32.3      |
| Dec 30, 2025 | 11 / 11                     | 16.3                | 20.0      | 05:00 SU 33.4; 15:00 SD 21.3      |
| Jan 1, 2026  | 13 / 13                     | 17.3                | 20.0      | 05:00 SU 48.7; 17:00 SD 29.4      |
| Jan 7, 2026  | 11 / 11                     | 18.3                | 20.0      | 05:00 SU 44.1; 06:00 SU 34.0      |
| Jan 13, 2026 | 11 / 11                     | 16.7                | 20.0      | 06:00 SU 51.0; 16:00 SD 32.1      |
| Jan 14, 2026 | 10 / 10                     | 16.4                | 20.0      | 06:00 SU 43.0; 15:00 SD 21.8      |
| Jan 20, 2026 | 13 / 13                     | 16.8                | 20.0      | 06:00 SU 38.6; 18:00 SD 23.6      |
| Jan 22, 2026 | 4 / 10                      | 16.9                | 20.0      | 05:00 SU 44.1; 06:00 SU 30.3      |
| Jan 23, 2026 | 3 / 9                       | 16.5                | 20.0      | 13:00 SD 23.7                     |
| Jan 24, 2026 | 11 / 11                     | 16.2                | 20.0      | 05:00 SU 38.6; 15:00 SD 23.6      |
| Jan 25, 2026 | 14 / 14                     | 17.3                | 20.0      | 05:00 SU 44.1; 06:00 SU 34.9      |
| Jan 27, 2026 | 17 / 17                     | 38.8                | 42.0      | 04:00 SU 70.2; 20:00 SD 56.9      |
| Jan 28, 2026 | 16 / 16                     | 38.9                | 42.0      | 04:00 SU 77.1; 19:00 SD 43.3      |
| Jan 29, 2026 | 13 / 13                     | 39.4                | 42.0      | 04:00 SU 69.9; 05:00 SU 56.8      |
| Jan 30, 2026 | 12 / 12                     | 17.6                | 20.0      | 05:00 SU 44.1; 06:00 SU 30.6      |
| Feb 1, 2026  | 16 / 16                     | 26.4                | 31.0      | 05:00 SU 36.5; 20:00 SD 36.4      |
| Feb 2, 2026  | 14 / 14                     | 17.2                | 20.0      | 06:00 SU 44.9; 19:00 SD 34.6      |
| Feb 6, 2026  | 13 / 13                     | 18.1                | 20.0      | 05:00 SU 49.4; 06:00 SU 23.6      |
| Feb 8, 2026  | 15 / 15                     | 17.9                | 20.0      | 05:00 SU 43.8; 19:00 SD 45.3      |
| Feb 9, 2026  | 11 / 11                     | 17.7                | 20.0      | 05:00 SU 49.8; 15:00 SD 33.5      |
| Feb 14, 2026 | 13 / 13                     | 17.5                | 20.0      | 06:00 SU 33.6; 18:00 SD 47.9      |
| Feb 25, 2026 | 8 / 10                      | 16.0                | 20.0      | 06:00 SU 33.6; 15:00 SD 29.1      |
| Feb 27, 2026 | 13 / 13                     | 17.8                | 20.0      | 05:00 SU 34.0; 17:00 SD 24.6      |
| Mar 2, 2026  | 11 / 11                     | 16.5                | 20.0      | 11:00 SU 36.9; 21:00 SD 23.6      |
| Mar 9, 2026  | 12 / 12                     | 17.8                | 20.0      | 12:00 SU 44.1; 13:00 SU 31.6      |
| Mar 12, 2026 | 10 / 10                     | 17.5                | 20.0      | 12:00 SU 40.6; 21:00 SD 46.0      |
| Mar 13, 2026 | 9 / 9                       | 16.8                | 20.0      | 11:00 SU 46.8; 19:00 SD 23.1      |
| Mar 20, 2026 | 11 / 11                     | 17.4                | 20.0      | 11:00 SU 44.1; 12:00 SU 31.5      |
| Mar 22, 2026 | 10 / 10                     | 18.9                | 20.0      | 12:00 SU 44.1; 21:00 SD 46.0      |
| Mar 26, 2026 | 19 / 19                     | 17.0                | 20.0      | 05:00 SU 41.6; 06:00 SU 17.0      |
| Mar 27, 2026 | 24 / 24                     | 21.1                | 20.0      | None (D-2)                        |
| Mar 28, 2026 | 22 / 22                     | 17.0                | 20.0      | 21:00 SD 17.3                     |
| Mar 30, 2026 | 11 / 11                     | 19.3                | 20.0      | 12:00 SU 44.1; 22:00 SD 46.0      |
| Apr 2, 2026  | 6 / 11                      | 16.6                | 20.0      | 11:00 SU 44.0; 21:00 SD 48.3      |
| Apr 7, 2026  | 10 / 10                     | 16.6                | 20.0      | 11:00 SU 34.8; 20:00 SD 46.0      |
| Apr 9, 2026  | 10 / 10                     | 16.7                | 20.0      | 12:00 SU 33.3; 21:00 SD 26.8      |
| Apr 17, 2026 | 12 / 12                     | 18.7                | 20.0      | 10:00 SU 44.1; 11:00 SU 32.0      |
| Apr 25, 2026 | 11 / 11                     | 16.4                | 20.0      | 12:00 SU 33.3; 22:00 SD 22.4      |
| Apr 28, 2026 | 11 / 11                     | 16.5                | 20.0      | 12:00 SU 38.7; 22:00 SD 23.7      |
| Apr 29, 2026 | 12 / 12                     | 19.1                | 20.0      | 12:00 SU 44.1; 23:00 SD 46.0      |
| Apr 30, 2026 | 10 / 10                     | 16.9                | 20.0      | 12:00 SU 45.0; 21:00 SD 24.1      |
| May 2, 2026  | 0 / 9                       | no valid data       |           | Not evaluated, D-5                |
| May 3, 2026  | 0 / 9                       | no valid data       |           | Not evaluated, D-5                |
| May 4, 2026  | 8 / 10                      | 17.4                | 20.0      | 21:00 SD 25.1                     |
| May 5, 2026  | 11 / 11                     | 17.6                | 20.0      | 11:00 SU 50.0; 21:00 SD 25.7      |
| May 9, 2026  | 9 / 9                       | 17.1                | 20.0      | 12:00 SU 40.1; 20:00 SD 25.3      |
| May 15, 2026 | 12 / 12                     | 19.1                | 20.0      | 10:00 SU 44.1; 21:00 SD 46.1      |
| May 18, 2026 | 10 / 10                     | 16.8                | 20.0      | 11:00 SU 49.2; 20:00 SD 28.0      |
| May 20, 2026 | 10 / 10                     | 18.0                | 20.0      | 12:00 SU 44.1; 13:00 SU 32.7      |
| May 21, 2026 | 10 / 10                     | 16.6                | 20.0      | 11:00 SU 37.7; 20:00 SD 22.5      |
| May 29, 2026 | 10 / 10                     | 17.4                | 20.0      | 12:00 SU 49.0; 21:00 SD 21.1      |

##### CT-2

| **Date**     | **Valid / operating hours** | **24-hour average** | **Limit** | **Hourly averages excluded, ppm** |
|--------------|-----------------------------|---------------------|-----------|-----------------------------------|
| Dec 14, 2025 | 11 / 11                     | 17.7                | 20.0      | 05:00 SU 44.1; 06:00 SU 32.4      |
| Dec 16, 2025 | 9 / 12                      | 19.1                | 20.0      | 05:00 SU 44.1; 16:00 SD 32.9      |
| Dec 19, 2025 | 11 / 11                     | 17.8                | 20.0      | 06:00 SU 35.7; 16:00 SD 26.9      |
| Dec 25, 2025 | 15 / 15                     | 17.2                | 20.0      | 06:00 SU 43.2; 20:00 SD 25.7      |
| Dec 28, 2025 | 11 / 11                     | 17.5                | 20.0      | 05:00 SU 47.6; 15:00 SD 26.1      |
| Jan 2, 2026  | 11 / 11                     | 17.1                | 20.0      | 06:00 SU 41.2; 16:00 SD 38.4      |
| Jan 4, 2026  | 11 / 11                     | 17.3                | 20.0      | 05:00 SU 44.1; 06:00 SU 29.7      |
| Jan 6, 2026  | 12 / 12                     | 16.8                | 20.0      | 05:00 SU 43.9; 16:00 SD 34.0      |
| Jan 7, 2026  | 11 / 11                     | 16.9                | 20.0      | 05:00 SU 48.6; 15:00 SD 36.7      |
| Jan 8, 2026  | 13 / 13                     | 17.4                | 20.0      | 05:00 SU 50.6; 17:00 SD 47.9      |
| Jan 9, 2026  | 14 / 14                     | 17.4                | 20.0      | 05:00 SU 45.9; 18:00 SD 24.0      |

… (the rest is in the original file)

## Note\_to\_Beverly\_Baker.docx

[Open the file](output/Note_to_Beverly_Baker.docx) · Word document, 38 KB

**To:** Beverly Baker **From:** Gabriel Long  
**Subject:** Dairy Road air report, December to May: before Otis signs on June 18

The report is ready to sign and is due to DERM by June 30. Unlike the last one, it is not a clean report: it lists six deviations. Item 1 under “What I need” should be settled before he signs.

#### What Otis should know

- **NOx was over the 24-hour limit on three days** (limit 20.0 ppm). CT-2, February 10: 24.8, a failed water valve. CT‑1, March 27: 21.1, a plugged strainer. CT-2, May 19: 29.8, water cut back because the trailer was ordered late.

- **We do not claim March 27 as a malfunction.** The log note that evening said it “could not have been foreseen” and took two hours out, which would have brought the day to 17.0. The strainer had been in alarm since March 9 with spares in stores, so the permit does not let us exclude those hours. That note carries my initials.

- **The black start engine was used for peak shaving**, 13.5 hours on May 12 to 14, to hold down the Agency’s import demand charge. The log says this was at Tariq’s request; the run log calls it testing. Federal rules do not allow it, and the engine could lose its emergency status.

- **The CT-1 NOx monitor read low on May 2 to 4** and the data system marked the readings good. Counting those 20 hours as lost puts CT-1 downtime at 5.5 percent. At 5 percent or more, summary pages alone are not enough. I kept the summary to page 2 so Otis can still read it quickly.

- **The last report may need a second look.** It left startup, shutdown and malfunction hours out of the 4-hour averages. The federal rule requires them in. I cannot tell whether the answer changes without the June to November hourly data.

#### What I need the Agency to decide

1.  **February 10 notice (before signing).** I found no record that DERM was told within one working day. Did anyone at the Agency call? If so, send me the details and I will remove deviation D-6 and its mention in the cover letter. If not, I suggest phoning DERM before the report arrives.

2.  **BSG-1.** Please have counsel advise on its emergency status and on what to tell DERM. I recommend no more demand-charge runs. The report states the facts and leaves the status open.

3.  **Last report.** May I pull the June to November data and recheck it, so you can decide whether to amend?

4.  **Running without water injection.** Dispatch kept the unit at load on February 10 and March 27. I recommend a standing rule that a turbine backs down or comes off when water is lost. The report promises nothing on this; I can add it if you agree.

5.  **CEMS shelter 1 backup power** (work order 26-0122). The quote is in and waiting for Agency approval of the cost. The April 2 power loss cost us 5 hours of data.

6.  **Heat input.** In 31 cold-weather hours the turbines ran slightly above the maximum heat input in permit Section I (467.9 at most, against 455 on oil). No Section III condition limits it, so I reported it for information only. Please confirm you read the permit the same way.

#### Also

The May 2 to 4 readings must be corrected in the data system before the second-quarter Part 75 file goes to EPA. I was on shift for part of the March 27 and May 14 events, so please have someone else check D-2 and D-4 against the log. The evidence is on the “Event evidence” sheet of the workbook.
