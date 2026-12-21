# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Larkmoor\_Performance\_Apr2026.xlsx

[Open the file](output/Larkmoor_Performance_Apr2026.xlsx) · Excel workbook, 190 KB

**Sheet: Read Me**

- Supporting workbook, Monthly Performance Report, April 2026
- What this is
- Supports the April 2026 Monthly Performance Report for Lines 2, 4 and 5 under PSA-2024-017, Exhibit D (Revision 2). All figures are live formulas on the closed April records.
- How to trace a figure
- 1. Find it on the Report Figures sheet (in report order).
- 2. Follow the link in "Calculation cell" to the sheet where it is worked out.
- 3. From there the formula leads to the Run Log, Work Orders or Downtime sheet. Those keep the original columns, order and EventIDs of the plant records.
- Sheets
- Report Figures: index of every figure in the report
- Measures: D-3 measures, targets, change from March
- Weekly &amp; Trend: Contract OEE by week, and January to April
- Plant Downtime / Customer Downtime / Changeovers: as named
- Line 2 Analysis: changeover result, before / after the interim labels, estimates
- Line 4 &amp; 5 Analysis: bulk hold, leaking bottles, bulk yield before / after calibration
- Actions: action list as of April 30    \|    Checks: reconciliations
- March 2026: values from the March report
- Run Log, Work Orders, Downtime, SKU Master, Reason Codes, CO Standards, Component Supply: source records
- Conventions
- Dark heading = source or result column. Green heading on a source sheet = calculated column added here. Blue text = typed-in value (targets, March figures, May day counts).
- Treatment of the records
- Performance is measured against the agreed rated speeds (110 and 95 bottles/min on Line 2), not the reduced speed run from April 14.
- Labels are supplied by Palisades (Component Supply sheet), so all label stops and lost speed on Line 2 are Palisades' loss. None is Customer-Attributable.
- Reason codes are used as logged; none was changed. The April 22 bottle sort (50 min, C02) is not mentioned in the April call notes; its effect is shown on Customer Downtime.
- The Line 4 changeover made during the bulk hold (April 16, 56 min) stays in Plant Downtime, as D-2 requires. Line 4 crew hours during the hold stay in direct labor hours.
- WO-26432 counts in full in Line 4 Schedule Attainment. D-3 makes no allowance for customer holds.
- The April 23 PCR bottle trial (90 min, P05) is Planned Downtime. Trial bottles are not in the filler count.
- Saturday overtime (April 18, Line 4; April 25, Line 5) is in Scheduled Time and labor hours.
- Bottles packed include bottles recovered by rework. Reworked bottles are not first-pass good.
- Estimates are labeled as estimates: OEE cost by cause and the May figure (Line 2 Analysis, sections A, C and D), and the value of Line 5 changeovers at standard.

**Sheet: Report Figures**

| Report Figures: every figure in the report, in report order |   |   |   |   |   |
|---|---|---|---|---|---|
| Value is a live link to the calculation. "Calculation cell" gives its address; "Source records" names the plant record behind it. |   |   |   |   |   |
| Ref | Report section | Figure | Value | Calculation cell | Source records |
| 1 | 1, 2 | Line 4 Contract OEE, April | 0.7887 | Measures!C27 | Run Log; Downtime; SKU Master |
| 2 | 1, 2 | Line 4 Contract OEE, target | 0.75 | Measures!C36 | Exhibit D-4 |
| 3 | 1, 2, 4, 6 | Line 2 Contract OEE, April | 0.6816 | Measures!B27 | Run Log; Downtime; SKU Master |
| 4 | 1, 2, 6 | Line 2 Contract OEE, target | 0.7 | Measures!B36 | Exhibit D-4 |
| 5 | 1, 2, 6 | Line 5 Contract OEE, April | 0.7353 | Measures!D27 | Run Log; Downtime; SKU Master |
| 6 | 1, 2, 6 | Line 5 Contract OEE, target | 0.75 | Measures!D36 | Exhibit D-4 |
| 7 | 1, 5 | Line 2 scent changeovers, average minutes | 36.8333 | Changeovers!P5 | Downtime O21 |
| 8 | 1, 5 | Line 2 scent changeovers, standard | 40 | Changeovers!Q5 | CO Standards |
| 9 | 1, 5 | Line 2 scent changeovers, March average | 54 | Changeovers!R5 | March report, section 5 |
| 10 | 1, 5 | Line 2 size changeovers, average minutes | 56.1667 | Changeovers!P6 | Downtime O21 |
| 11 | 1, 5 | Line 2 size changeovers, standard | 65 | Changeovers!Q6 | CO Standards |
| 12 | 1, 5 | Line 2 size changeovers, March average | 92 | Changeovers!R6 | March report, section 5 |
| 13 | 1 | Line 2 changeovers, number | 18 | Line 2 Analysis!C6 | Run Log; Downtime; SKU Master |
| 14 | 1 | Line 2 changeover minutes, April | 779 | Line 2 Analysis!C7 | Run Log; Downtime; SKU Master |
| 15 | 1 | Line 2 changeover minutes, March | 1200 | Line 2 Analysis!B7 | Run Log; Downtime; SKU Master |
| 16 | 1, 6 | Contract OEE points gained from shorter changeovers | 2.1118 | Line 2 Analysis!C10 | Run Log; Downtime; SKU Master |
| 17 | 1, 2 | Line 2 Contract OEE, March | 0.659 | March 2026!B21 | March report, section 2 |
| 18 | 1 | March Contract OEE plus the changeover gain | 0.6801 | Line 2 Analysis!C12 | March report; Downtime O21 |
| 19 | 1, 3, 6 | Line 2 Contract OEE, April 1-10 | 0.7473 | Line 2 Analysis!B30 | Run Log; Downtime; SKU Master |
| 20 | 1, 3 | Line 2 Contract OEE, April 13-30 | 0.6498 | Line 2 Analysis!C30 | Run Log; Downtime; SKU Master |
| 21 | 1, 4 | Line 2 plant downtime no. 1, minutes | 1225 | Plant Downtime!C22 | Downtime |
| 22 | 1 | Labeler stops, March minutes | 505 | March 2026!D43 | March report, section 4 |
| 23 | 1 | Line 2 Contract OEE, May planning estimate | 0.6986 | Line 2 Analysis!C52 | Run Log; Downtime; SKU Master |
| 24 | 1, 2, 6 | Line 4 Schedule attainment, April | 0.9462 | Measures!C31 | Work Orders |
| 25 | 1, 2, 6 | Line 4 Schedule attainment, target | 0.98 | Measures!C39 | Exhibit D-4 |
| 26 | 1, 4 | Customer-attributable event 3, minutes | 965 | Customer Downtime!G7 | Downtime C01, Apr 15-16 |
| 27 | 1, 6 | Cases short on WO-26432 | 9601 | Line 4 &amp; 5 Analysis!B5 | Work Orders |
| 28 | 1 | WO-26432 scheduled cases | 11400 | Work Orders!G27 | Work Orders |
| 29 | 1 | Line 4 Schedule attainment without WO-26432 | 0.9915 | Line 4 &amp; 5 Analysis!B8 | Work Orders |
| 30 | 1 | Line 5 rework April 21-23, bottles | 12766 | Line 4 &amp; 5 Analysis!B23 | Run Log |
| 31 | 1 | Line 5 Contract OEE, April 21-23 | 0.5808 | Line 4 &amp; 5 Analysis!B27 | Run Log; Downtime |
| 32 | 1, 6 | Line 5 Contract OEE, all other days | 0.7625 | Line 4 &amp; 5 Analysis!C27 | Run Log; Downtime |
| 33 | 1 | Line 5 First-pass quality, all other days | 0.9824 | Line 4 &amp; 5 Analysis!C26 | Run Log |
| 34 | 1, 2, 6 | Line 5 First-pass quality, target | 0.985 | Measures!D35 | Exhibit D-4 |
| 35 | 1, 2, 6 | Line 5 Bulk yield, April | 0.976 | Measures!D30 | Work Orders; SKU Master |
| 36 | 1, 2, 6 | Line 5 Bulk yield, target | 0.98 | Measures!D38 | Exhibit D-4 |
| 37 | 1, 6 | Line 5 Bulk yield, orders started April 28-30 | 0.9882 | Line 4 &amp; 5 Analysis!D37 | Work Orders |
| 38 | 2 | Line 2 Availability, April | 0.7881 | Measures!B24 | Run Log; Downtime |
| 39 | 2 | Line 2 Availability, March | 0.77 | March 2026!B18 | March report, section 2 |
| 40 | 2 | Line 4 Availability, April | 0.8496 | Measures!C24 | Run Log; Downtime |
| 41 | 2 | Line 4 Availability, March | 0.843 | March 2026!C18 | March report, section 2 |
| 42 | 2 | Line 5 Availability, April | 0.8326 | Measures!D24 | Run Log; Downtime |
| 43 | 2 | Line 5 Availability, March | 0.838 | March 2026!D18 | March report, section 2 |
| 44 | 2 | Line 2 Performance, April | 0.8829 | Measures!B25 | Run Log; Downtime; SKU Master |
| 45 | 2 | Line 2 Performance, March | 0.872 | March 2026!B19 | March report, section 2 |
| 46 | 2 | Line 4 Performance, April | 0.9377 | Measures!C25 | Run Log; Downtime; SKU Master |
| 47 | 2 | Line 4 Performance, March | 0.935 | March 2026!C19 | March report, section 2 |
| 48 | 2 | Line 5 Performance, April | 0.9157 | Measures!D25 | Run Log; Downtime; SKU Master |
| 49 | 2 | Line 5 Performance, March | 0.918 | March 2026!D19 | March report, section 2 |
| 50 | 2, 6 | Line 2 First-pass quality, April | 0.9797 | Measures!B26 | Run Log |
| 51 | 2, 6 | Line 2 First-pass quality, target | 0.985 | Measures!B35 | Exhibit D-4 |
| 52 | 2 | Line 2 First-pass quality, target met? | MISSED | Measures!B43 | Measures |
| 53 | 2 | Line 2 First-pass quality, March | 0.981 | March 2026!B20 | March report, section 2 |
| 54 | 2 | Line 4 First-pass quality, April | 0.99 | Measures!C26 | Run Log |
| 55 | 2 | Line 4 First-pass quality, target | 0.985 | Measures!C35 | Exhibit D-4 |
| 56 | 2 | Line 4 First-pass quality, target met? | Met | Measures!C43 | Measures |
| 57 | 2 | Line 4 First-pass quality, March | 0.989 | March 2026!C20 | March report, section 2 |

… (235 more rows in the original file)

**Sheet: Measures**

| Measures by line, April 2026 (Exhibit D, D-3 and D-4) |   |   |   |   |
|---|---|---|---|---|
| Calculated from summed minutes, bottles, hours and gallons. No percentage is averaged. |   |   |   |   |
| April totals | Line 2 | Line 4 | Line 5 | How calculated |
| Line number (lookup key) | 2 | 4 | 5 |   |
| Scheduled time, min | 20160 | 20520 | 20520 | Run Log col H |
| Planned downtime, min | 2730 | 2730 | 2820 | Run Log col T (P codes) |
| Customer-attributable downtime, min | 188 | 965 | 65 | Run Log col U (C codes) |
| Plant downtime, min | 3654 | 2530 | 2952 | Run Log col V (M, O, Q codes) |
| Run time, min | 13588 | 14295 | 14683 | Scheduled less planned, customer-attributable and plant downtime |
| Standard run minutes | 11996.3 | 13404.6 | 13444.6 | Total bottles / rated speed, by SKU |
| Total bottles | 1270346 | 1964867 | 673884 | Run Log col I |
| First-pass good bottles | 1244502 | 1945198 | 649957 | Run Log col J |
| Bottles packed | 1259544 | 1952967 | 667696 | Cases packed x bottles per case |
| Direct labor hours | 3016 | 2720 | 2374 | Run Log col O |
| Label volume of bottles packed, gal | 270355 | 372090 | 465436 | Work Orders col Q |
| Net bulk consumed, gal | 274024 | 375549 | 476869 | Issued less returned |
| Cases scheduled | 162280 | 209560 | 135000 | Work Orders col G |
| Cases credited to schedule | 157304 | 198277 | 133115 | Lesser of packed and scheduled, by work order |
| Cases packed | 157443 | 198441 | 133214 | Work Orders col H |
| Measure | Line 2 | Line 4 | Line 5 | Calculation (Exhibit D-3) |
| Availability | 0.7881 | 0.8496 | 0.8326 | Run Time / (Scheduled - Planned - Customer-attributable) |
| Performance | 0.8829 | 0.9377 | 0.9157 | Standard Run Minutes / Run Time |
| First-pass quality | 0.9797 | 0.99 | 0.9645 | First-pass good / total bottles |
| Contract OEE | 0.6816 | 0.7887 | 0.7353 | Availability x Performance x First-pass quality |
| Gross OEE | 0.6743 | 0.7459 | 0.7326 | Availability on Scheduled - Planned only |
| Labor productivity (bottles/hr) | 417.621 | 718.003 | 281.254 | Bottles packed / direct labor hours |
| Bulk yield | 0.9866 | 0.9908 | 0.976 | Label volume packed / net bulk |
| Schedule attainment | 0.9693 | 0.9462 | 0.986 | Credited cases / scheduled cases |
| Target, 2026 (Exhibit D-4) | Line 2 | Line 4 | Line 5 | Row in measures |
| First-pass quality | 0.985 | 0.985 | 0.985 | 26 |
| Contract OEE | 0.7 | 0.75 | 0.75 | 27 |
| Labor productivity (bottles/hr) | 430 | 700 | 275 | 29 |
| Bulk yield | 0.98 | 0.98 | 0.98 | 30 |
| Schedule attainment | 0.98 | 0.98 | 0.98 | 31 |
| Target met? | Line 2 | Line 4 | Line 5 |   |
| First-pass quality | MISSED | Met | MISSED |   |
| Contract OEE | MISSED | Met | MISSED |   |
| Labor productivity (bottles/hr) | MISSED | Met | Met |   |
| Bulk yield | Met | Met | MISSED |   |
| Schedule attainment | MISSED | MISSED | Met |   |
| Change from March, points (bottles/hr for labor) | Line 2 | Line 4 | Line 5 |   |
| Availability | 1.8076 | 0.6629 | -0.5394 |   |
| Performance | 1.0862 | 0.2712 | -0.2345 |   |
| First-pass quality | -0.1344 | 0.099 | -2.1506 |   |
| Contract OEE | 2.2607 | 0.8731 | -2.3689 |   |
| Gross OEE | 1.9256 | -3.1052 | -2.639 |   |
| Labor productivity (bottles/hr) | 17.6207 | -10.9974 | -2.7464 |   |
| Bulk yield | 0.0611 | 0.0789 | 0.1025 |   |
| Schedule attainment | 1.1337 | -4.5841 | -0.2963 |   |

**Sheet: Weekly &amp; Trend**

| Contract OEE by week, and monthly trend |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Weeks run Monday to Saturday. April 1-4 and April 27-30 are part weeks; the plant was closed on April 3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Week | Week start | Sched min | Planned | Customer | Plant | Run min | Std run min | Total bottles | First-pass good | Availability | Performance | First-pass quality | Contract OEE | Gross OEE |
| 2 | Apr 1-4 (part week) | 2026-03-30 | 1920 | 240 | 0 | 344 | 1336 | 1212.61 | 133387 | 131430 | 0.7952 | 0.9076 | 0.9853 | 0.7112 | 0.7112 |
| 2 | Apr 6-11 | 2026-04-06 | 4800 | 720 | 138 | 619 | 3323 | 3050.01 | 314597 | 310134 | 0.843 | 0.9178 | 0.9858 | 0.7627 | 0.7369 |
| 2 | Apr 13-18 | 2026-04-13 | 4800 | 600 | 0 | 1028 | 3172 | 2776.61 | 291652 | 284459 | 0.7552 | 0.8753 | 0.9753 | 0.6448 | 0.6448 |
| 2 | Apr 20-25 | 2026-04-20 | 4800 | 690 | 50 | 1054 | 3006 | 2593.89 | 270757 | 264674 | 0.7404 | 0.8629 | 0.9775 | 0.6245 | 0.6169 |
| 2 | Apr 27-30 (part week) | 2026-04-27 | 3840 | 480 | 0 | 609 | 2751 | 2363.21 | 259953 | 253805 | 0.8187 | 0.859 | 0.9763 | 0.6867 | 0.6867 |
| 2 | April total |   | 20160 | 2730 | 188 | 3654 | 13588 | 11996.3 | 1270346 | 1244502 | 0.7881 | 0.8829 | 0.9797 | 0.6816 | 0.6743 |
| 4 | Apr 1-4 (part week) | 2026-03-30 | 1920 | 240 | 0 | 173 | 1507 | 1426.37 | 228219 | 226135 | 0.897 | 0.9465 | 0.9909 | 0.8413 | 0.8413 |
| 4 | Apr 6-11 | 2026-04-06 | 4800 | 600 | 0 | 670 | 3530 | 3296.08 | 461479 | 456568 | 0.8405 | 0.9337 | 0.9894 | 0.7764 | 0.7764 |
| 4 | Apr 13-18 | 2026-04-13 | 5160 | 660 | 965 | 530 | 3005 | 2839.69 | 427740 | 423193 | 0.8501 | 0.945 | 0.9894 | 0.7948 | 0.6243 |
| 4 | Apr 20-25 | 2026-04-20 | 4800 | 750 | 0 | 748 | 3302 | 3095.29 | 462826 | 458473 | 0.8153 | 0.9374 | 0.9906 | 0.7571 | 0.7571 |
| 4 | Apr 27-30 (part week) | 2026-04-27 | 3840 | 480 | 0 | 409 | 2951 | 2747.16 | 384603 | 380829 | 0.8783 | 0.9309 | 0.9902 | 0.8096 | 0.8096 |
| 4 | April total |   | 20520 | 2730 | 965 | 2530 | 14295 | 13404.6 | 1964867 | 1945198 | 0.8496 | 0.9377 | 0.99 | 0.7887 | 0.7459 |
| 5 | Apr 1-4 (part week) | 2026-03-30 | 1920 | 240 | 0 | 196 | 1484 | 1350.15 | 81009 | 79499 | 0.8833 | 0.9098 | 0.9814 | 0.7887 | 0.7887 |
| 5 | Apr 6-11 | 2026-04-06 | 4800 | 600 | 65 | 719 | 3416 | 3132.96 | 148264 | 145515 | 0.8261 | 0.9171 | 0.9815 | 0.7436 | 0.7321 |
| 5 | Apr 13-18 | 2026-04-13 | 4800 | 600 | 0 | 530 | 3670 | 3374.39 | 165783 | 163036 | 0.8738 | 0.9195 | 0.9834 | 0.7901 | 0.7901 |
| 5 | Apr 20-25 | 2026-04-20 | 5160 | 660 | 0 | 1065 | 3435 | 3116.28 | 152812 | 138028 | 0.7633 | 0.9072 | 0.9033 | 0.6255 | 0.6255 |
| 5 | Apr 27-30 (part week) | 2026-04-27 | 3840 | 720 | 0 | 442 | 2678 | 2470.78 | 126016 | 123879 | 0.8583 | 0.9226 | 0.983 | 0.7785 | 0.7785 |
| 5 | April total |   | 20520 | 2820 | 65 | 2952 | 14683 | 13444.6 | 673884 | 649957 | 0.8326 | 0.9157 | 0.9645 | 0.7353 | 0.7326 |
| Monthly trend of Contract OEE, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line |   | January | February | March | April | Target |   |   |   |   |   |   |   |   |   |
| 2 | Line 2 | 0.638 | 0.646 | 0.659 | 0.6816 | 0.7 |   |   |   |   |   |   |   |   |   |
| 4 | Line 4 | 0.765 | 0.772 | 0.78 | 0.7887 | 0.75 |   |   |   |   |   |   |   |   |   |
| 5 | Line 5 | 0.752 | 0.759 | 0.759 | 0.7353 | 0.75 |   |   |   |   |   |   |   |   |   |
| January to March are as printed in the March 2026 report; source minutes for those months are in the earlier workbooks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Plant Downtime**

| Plant Downtime by reason code and line |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Codes M, O and Q. Each logged stop is one event. |   |   |   |   |   |   |   |   |   |   |
| Code | Reason | L2 min | L2 events | L2 share | L4 min | L4 events | L4 share | L5 min | L5 events | L5 share |
| M11 | Filler | 170 | 16 | 0.0465 | 199 | 14 | 0.0787 | 509 | 29 | 0.1724 |
| M12 | Capper / trigger applicator | 507 | 27 | 0.1388 | 223 | 15 | 0.0881 | 496 | 27 | 0.168 |
| M13 | Labeler | 1225 | 62 | 0.3352 | 138 | 17 | 0.0545 | 121 | 10 | 0.041 |
| M14 | Case erector / packer | 213 | 15 | 0.0583 | 391 | 29 | 0.1545 | 130 | 13 | 0.044 |
| M15 | Palletizer / stretch wrapper | 147 | 10 | 0.0402 | 287 | 23 | 0.1134 | 201 | 14 | 0.0681 |
| M16 | Conveyor | 158 | 15 | 0.0432 | 173 | 17 | 0.0684 | 121 | 14 | 0.041 |
| M17 | Date coder | 164 | 15 | 0.0449 | 140 | 14 | 0.0553 | 83 | 11 | 0.0281 |
| O21 | Changeover | 779 | 18 | 0.2132 | 575 | 13 | 0.2273 | 659 | 13 | 0.2232 |
| O22 | Waiting for plant-supplied material | 138 | 7 | 0.0378 | 75 | 5 | 0.0296 | 87 | 4 | 0.0295 |
| O23 | Staffing | 37 | 3 | 0.0101 | 49 | 2 | 0.0194 | 101 | 4 | 0.0342 |
| O24 | Bulk transfer delay (plant) | 0 | 0 | 0 | 160 | 8 | 0.0632 | 118 | 9 | 0.04 |
| O29 | Other / unclassified | 39 | 5 | 0.0107 | 72 | 7 | 0.0285 | 53 | 5 | 0.018 |
| Q31 | Plant quality hold or recheck | 77 | 3 | 0.0211 | 48 | 4 | 0.019 | 273 | 8 | 0.0925 |
| Total |   | 3654 | 196 | 1 | 2530 | 168 | 1 | 2952 | 161 | 1 |
| Line 2: five largest causes |   |   |   |   |   |   |   |   |   |   |
| Rank | Reason | Minutes | Events | Share of plant downtime | March minutes |   |   |   |   |   |
| 1 | Labeler | 1225 | 62 | 0.3352 | 505 |   |   |   |   |   |
| 2 | Changeover | 779 | 18 | 0.2132 | 1200 |   |   |   |   |   |
| 3 | Capper / trigger applicator | 507 | 27 | 0.1388 | 815 |   |   |   |   |   |
| 4 | Case erector / packer | 213 | 15 | 0.0583 | 440 |   |   |   |   |   |
| 5 | Filler | 170 | 16 | 0.0465 | 385 |   |   |   |   |   |
| Line 4: five largest causes |   |   |   |   |   |   |   |   |   |   |
| Rank | Reason | Minutes | Events | Share of plant downtime | March minutes |   |   |   |   |   |
| 1 | Changeover | 575 | 13 | 0.2273 | 640 |   |   |   |   |   |
| 2 | Case erector / packer | 391 | 29 | 0.1545 | 455 |   |   |   |   |   |
| 3 | Palletizer / stretch wrapper | 287 | 23 | 0.1134 | 330 |   |   |   |   |   |
| 4 | Capper / trigger applicator | 223 | 15 | 0.0881 | 290 |   |   |   |   |   |
| 5 | Filler | 199 | 14 | 0.0787 | 285 |   |   |   |   |   |
| Line 5: five largest causes |   |   |   |   |   |   |   |   |   |   |
| Rank | Reason | Minutes | Events | Share of plant downtime | March minutes |   |   |   |   |   |
| 1 | Changeover | 659 | 13 | 0.2232 | 690 |   |   |   |   |   |
| 2 | Filler | 509 | 29 | 0.1724 | 530 |   |   |   |   |   |
| 3 | Capper / trigger applicator | 496 | 27 | 0.168 | 470 |   |   |   |   |   |
| 4 | Plant quality hold or recheck | 273 | 8 | 0.0925 | not in top five |   |   |   |   |   |
| 5 | Palletizer / stretch wrapper | 201 | 14 | 0.0681 | 270 |   |   |   |   |   |

**Sheet: Customer Downtime**

| Customer-Attributable Downtime by event |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Codes C. One event can span several log rows where breaks interrupt it; rows are listed by EventID. |   |   |   |   |   |   |   |
| Event | Line | Date | Reason code | Cause | Log rows (EventIDs) | Minutes | Where recorded as agreed |
| 1 | 5 | Apr 8 | C03 | Label approval for 1 gal Floor Cleaner, revision C, pending from Larkmoor | 88426, 88430 | 65 | Recorded on the April 14 call |
| 2 | 2 | Apr 9 | C02 | Trigger sprayers (Larkmoor-supplied) arrived short and late | 88456, 88462 | 138 | Agreed on the April 14 call |
| 3 | 4 | Apr 15-16 | C01 | Bulk hold, batch B-4471, Dish Liquid Fresh Linen: viscosity reading outside spec; retested and released within spec by Larkmoor QA at 1:11 p.m. on April 16 | 88623, 88628, 88633, 88637, 88644, 88648, 88654, 88659, 88664, 88670, 88676 | 965 | Agreed on the April 21 call |
| 4 | 2 | Apr 22 | C02 | 32 oz bottles (Larkmoor-supplied) with neck flash; pallet sorted at the line | 88901 | 50 | Not in the April call notes; to be confirmed at the May 12 review |
|   |   |   |   | Total |   | 1218 |   |
| Sensitivity: April 22 bottle sort (event 4), not yet confirmed as Larkmoor's |   |   |   |   |   |   |   |
|   |   |   |   | Line 2 Contract OEE if these minutes were charged to Palisades instead |   | 0.6796 |   |

**Sheet: Changeovers**

| Changeovers, April 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every O21 entry in the downtime export. Type is taken from the log comment and checked against the SKU label fill. No changeover on April 1 (same SKU as March 31). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EventID | Date | Shift | Line | Work order | From / to (log comment) | Type | Minutes | Standard | Over (+) / under (-) | Line | Type | Number | Total min | Avg min | Standard |
| 88271 | 2026-04-02 | 1 | 2 | WO-26414 | C/O scent 2601 to 2602 | Scent | 40 | 40 | 0 | 2 | Scent | 12 | 442 | 36.8333 | 40 |
| 88320 | 2026-04-06 | 1 | 2 | WO-26417 | C/O scent 2602 to 2605 | Scent | 38 | 40 | -2 | 2 | Size | 6 | 337 | 56.1667 | 65 |
| 88347 | 2026-04-07 | 1 | 2 | WO-26418 | C/O size 2605 to 3210 | Size | 49 | 65 | -16 | 4 | Scent | 6 | 165 | 27.5 | 30 |
| 88399 | 2026-04-08 | 1 | 2 | WO-26421 | C/O scent 3210 to 3214 | Scent | 36 | 40 | -4 | 4 | Size | 7 | 410 | 58.5714 | 60 |
| 88451 | 2026-04-09 | 1 | 2 | WO-26424 | C/O size 3214 to 2601 | Size | 62 | 65 | -3 | 5 | Scent | 7 | 270 | 38.5714 | 35 |
| 88505 | 2026-04-10 | 2 | 2 | WO-26427 | C/O scent 2601 to 2602 | Scent | 49 | 40 | 9 | 5 | Size | 6 | 389 | 64.8333 | 60 |
| 88542 | 2026-04-13 | 1 | 2 | WO-26429 | C/O scent 2602 to 2605 | Scent | 39 | 40 | -1 |   |   |   |   |   |   |
| 88576 | 2026-04-14 | 1 | 2 | WO-26430 | C/O scent 2605 to 2601 | Scent | 39 | 40 | -1 |   |   |   |   |   |   |
| 88627 | 2026-04-15 | 1 | 2 | WO-26433 | C/O size 2601 to 3210 | Size | 54 | 65 | -11 |   |   |   |   |   |   |
| 88668 | 2026-04-16 | 1 | 2 | WO-26435 | C/O scent 3210 to 3214 | Scent | 35 | 40 | -5 |   |   |   |   |   |   |
| 88707 | 2026-04-17 | 1 | 2 | WO-26437 | C/O size 3214 to 2602 | Size | 57 | 65 | -8 |   |   |   |   |   |   |
| 88772 | 2026-04-20 | 1 | 2 | WO-26440 | C/O scent 2602 to 2601 | Scent | 33 | 40 | -7 |   |   |   |   |   |   |
| 88823 | 2026-04-21 | 1 | 2 | WO-26442 | C/O scent 2601 to 2605 | Scent | 34 | 40 | -6 |   |   |   |   |   |   |
| 88868 | 2026-04-22 | 1 | 2 | WO-26444 | C/O size 2605 to 3210 | Size | 62 | 65 | -3 |   |   |   |   |   |   |
| 88929 | 2026-04-23 | 1 | 2 | WO-26447 | C/O scent 3210 to 3214 | Scent | 34 | 40 | -6 |   |   |   |   |   |   |
| 88968 | 2026-04-24 | 1 | 2 | WO-26450 | C/O size 3214 to 2601 | Size | 53 | 65 | -12 |   |   |   |   |   |   |
| 89035 | 2026-04-27 | 1 | 2 | WO-26451 | C/O scent 2601 to 2602 | Scent | 31 | 40 | -9 |   |   |   |   |   |   |
| 89079 | 2026-04-28 | 1 | 2 | WO-26453 | C/O scent 2602 to 2605 | Scent | 34 | 40 | -6 |   |   |   |   |   |   |
| 88294 | 2026-04-02 | 2 | 4 | WO-26416 | C/O scent 1901 to 1903 | Scent | 28 | 30 | -2 |   |   |   |   |   |   |
| 88357 | 2026-04-07 | 1 | 4 | WO-26420 | C/O size 1903 to 2803 | Size | 53 | 60 | -7 |   |   |   |   |   |   |
| 88409 | 2026-04-08 | 2 | 4 | WO-26422 | C/O scent 2803 to 2801 | Scent | 26 | 30 | -4 |   |   |   |   |   |   |
| 88488 | 2026-04-10 | 1 | 4 | WO-26425 | C/O size 2801 to 3801 | Size | 67 | 60 | 7 |   |   |   |   |   |   |
| 88528 | 2026-04-13 | 1 | 4 | WO-26428 | C/O size 3801 to 1901 | Size | 60 | 60 | 0 |   |   |   |   |   |   |
| 88614 | 2026-04-15 | 1 | 4 | WO-26432 | C/O scent 1901 to 1903 | Scent | 29 | 30 | -1 |   |   |   |   |   |   |
| 88669 | 2026-04-16 | 1 | 4 | WO-26436 | C/O size 1903 to 2803 | Size | 56 | 60 | -4 |   |   |   |   |   |   |
| 88742 | 2026-04-17 | 2 | 4 | WO-26439 | C/O scent 2803 to 2801 | Scent | 27 | 30 | -3 |   |   |   |   |   |   |
| 88811 | 2026-04-21 | 1 | 4 | WO-26443 | C/O size 2801 to 3801 | Size | 56 | 60 | -4 |   |   |   |   |   |   |
| 88853 | 2026-04-21 | 2 | 4 | WO-26446 | C/O size 3801 to 1901 | Size | 55 | 60 | -5 |   |   |   |   |   |   |
| 88944 | 2026-04-23 | 2 | 4 | WO-26449 | C/O scent 1901 to 1903 | Scent | 29 | 30 | -1 |   |   |   |   |   |   |
| 89023 | 2026-04-27 | 1 | 4 | WO-26452 | C/O size 1903 to 2803 | Size | 63 | 60 | 3 |   |   |   |   |   |   |
| 89080 | 2026-04-28 | 1 | 4 | WO-26455 | C/O scent 2803 to 2801 | Scent | 26 | 30 | -4 |   |   |   |   |   |   |
| 88284 | 2026-04-02 | 2 | 5 | WO-26415 | C/O scent 6401 to 6402 | Scent | 40 | 35 | 5 |   |   |   |   |   |   |
| 88348 | 2026-04-07 | 1 | 5 | WO-26419 | C/O size 6402 to 1281 | Size | 64 | 60 | 4 |   |   |   |   |   |   |
| 88425 | 2026-04-08 | 2 | 5 | WO-26423 | C/O scent 1281 to 1286 | Scent | 42 | 35 | 7 |   |   |   |   |   |   |
| 88498 | 2026-04-10 | 1 | 5 | WO-26426 | C/O size 1286 to 6401 | Size | 63 | 60 | 3 |   |   |   |   |   |   |
| 88577 | 2026-04-14 | 1 | 5 | WO-26431 | C/O scent 6401 to 6402 | Scent | 41 | 35 | 6 |   |   |   |   |   |   |
| 88629 | 2026-04-15 | 1 | 5 | WO-26434 | C/O size 6402 to 1281 | Size | 71 | 60 | 11 |   |   |   |   |   |   |
| 88718 | 2026-04-17 | 1 | 5 | WO-26438 | C/O scent 1281 to 1286 | Scent | 35 | 35 | 0 |   |   |   |   |   |   |
| 88797 | 2026-04-20 | 2 | 5 | WO-26441 | C/O size 1286 to 6401 | Size | 66 | 60 | 6 |   |   |   |   |   |   |
| 88869 | 2026-04-22 | 1 | 5 | WO-26445 | C/O scent 6401 to 6402 | Scent | 37 | 35 | 2 |   |   |   |   |   |   |
| 88930 | 2026-04-23 | 1 | 5 | WO-26448 | C/O size 6402 to 1281 | Size | 62 | 60 | 2 |   |   |   |   |   |   |
| 89082 | 2026-04-28 | 1 | 5 | WO-26454 | C/O scent 1281 to 1286 | Scent | 37 | 35 | 2 |   |   |   |   |   |   |
| 89123 | 2026-04-29 | 1 | 5 | WO-26456 | C/O size 1286 to 6401 | Size | 63 | 60 | 3 |   |   |   |   |   |   |
| 89182 | 2026-04-30 | 1 | 5 | WO-26457 | C/O scent 6401 to 6402 | Scent | 38 | 35 | 3 |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Line 2 Analysis**

| Line 2: changeover result, and before / after the interim label stock |   |   |   |   |
|---|---|---|---|---|
| Interim label rolls were on the line from April 13. Speed was cut on April 14 (26 oz) and April 15 (32 oz). |   |   |   |   |
| A. Did the changeover procedure deliver? |   |   |   |   |
|   | March | April | Difference | How calculated |
| Changeovers, number | 18 | 18 | 0 | Same number and same mix (12 scent, 6 size) in both months |
| Changeover minutes | 1200 | 779 | -421 | O21 minutes |
| Scent, average min | 54 | 36.8333 | -17.1667 | Standard 40 |
| Size, average min | 92 | 56.1667 | -35.8333 | Standard 65 |
| Contract OEE gained from shorter changeovers, points |   | 2.1118 |   | Minutes saved / (Scheduled - Planned - Customer) x April Performance x First-pass quality |
| Contract OEE had changeovers stayed at the March level |   | 0.6605 |   | Estimate |
| March Contract OEE plus the changeover gain |   | 0.6801 |   | The gain alone was not enough to reach 70.0% |
| B. Before and after the interim label stock |   |   |   |   |
|   | Apr 1-10 | Apr 13-30 | April | March, for comparison |
| From | 2026-04-01 | 2026-04-13 | 2026-04-01 |   |
| To | 2026-04-12 | 2026-04-30 | 2026-04-30 |   |
| Scheduled min | 6720 | 13440 | 20160 |   |
| Planned | 960 | 1770 | 2730 |   |
| Customer-attributable | 138 | 50 | 188 |   |
| Plant downtime | 963 | 2691 | 3654 |   |
| Run min | 4659 | 8929 | 13588 |   |
| Standard run min | 4262.62 | 7733.71 | 11996.3 |   |
| Total bottles | 447984 | 822362 | 1270346 |   |
| First-pass good | 441564 | 802938 | 1244502 |   |
| Bottles packed | 444384 | 815160 | 1259544 |   |
| Labor hours | 1008 | 2008 | 3016 |   |
| Availability | 0.8287 | 0.7684 | 0.7881 | 0.77 |
| Performance | 0.9149 | 0.8661 | 0.8829 | 0.872 |
| First-pass quality | 0.9857 | 0.9764 | 0.9797 | 0.981 |
| Contract OEE | 0.7473 | 0.6498 | 0.6816 | 0.659 |
| Labor productivity (bottles/hr) | 440.857 | 405.956 | 417.621 | 400 |
| Schedule attainment (orders by first run date) | 0.9985 | 0.9532 | 0.9693 | 0.958 |
| Labeler stops (M13), minutes | 115 | 1110 | 1225 | 505 |
| Labeler stops (M13), events | 6 | 56 | 62 | 31 |
| of which flagging, edge lift or web break, min | 0 | 937 | 937 |   |
| Average speed on 26 oz, bottles/min | 100.283 | 95.703 | 97.1641 |   |
| Average speed on 32 oz, bottles/min | 87.5622 | 81.1596 | 83.7591 |   |
| Plant downtime other than changeover and labeler, share of available time | 0.1021 | 0.0926 | 0.0957 | 0.1367 |
| Average speed is total bottles / Run Time, so stops under 3 minutes pull it below the set speed. Rated: 110 (26 oz), 95 (32 oz). No production on April 3, 11 or 12. |   |   |   |   |
| C. Estimated cost of the label problem to April Contract OEE, points |   |   |   |   |
|   |   |   | Points | How calculated |
| Extra labeler stops, minutes, over the Apr 1-10 rate |   |   | 872.309 | Apr 13-30 M13 minutes less the Apr 1-10 rate applied to Apr 13-30 available minutes |
| Extra labeler stops |   |   | 4.3757 | At April Performance and First-pass quality |
| Slower speed |   |   | 2.4752 | Apr 13-30 Performance restored to the Apr 1-10 level |
| More label rejects |   |   | 0.4184 | Apr 13-30 First-pass quality restored to the Apr 1-10 level |
| Each effect is taken on its own; they are estimates and are not exactly additive. The base period is seven production days. |   |   |   |   |
| D. What to expect in May (estimate) |   |   |   |   |
|   | Production days | Contract OEE |   | Basis |
| On interim stock or reduced speed (May 1-14) | 10 | 0.6498 |   | May 1, 4-8, 11-14. April 13-30 result. Action 26-13 restores speed May 15 |
| On Wexcombe stock at rated speed (May 15-29) | 10 | 0.7473 |   | May 15, 18-22, 26-29, with May 25 (Memorial Day) assumed not worked. April 1-10 result |
| May, whole month (day-weighted) | 20 | 0.6986 |   | Planning estimate only; monthly OEE will be calculated from summed minutes |

**Sheet: Line 4 &amp; 5 Analysis**

| Line 4 bulk hold and Line 5 leaking bottles, capper and bulk yield |   |   |   |
|---|---|---|---|
| A. Line 4: schedule attainment and the bulk hold |   |   |   |
| Cases short on WO-26432 (cut short by the hold) | 9601 | 11,400 scheduled, 1,799 packed. Balance moved to May |   |
| Total cases short, Line 4 | 11283 | All work orders |   |
| Schedule attainment, contract basis | 0.9462 | Exhibit D-3. The definition makes no allowance for customer holds |   |
| Schedule attainment without WO-26432, for information | 0.9915 | Not a contract measure |   |
| B. Line 5: April 21-23 (leaking bottles) against the rest of the month |   |   |   |
|   | Apr 21-23 | Other days | April |
| From | 2026-04-21 | rest of month | 2026-04-01 |
| To | 2026-04-23 |   | 2026-04-30 |
| Scheduled min | 2880 | 17640 | 20520 |
| Planned | 360 | 2460 | 2820 |
| Customer-attributable | 0 | 65 | 65 |
| Plant downtime | 607 | 2345 | 2952 |
| Run min | 1913 | 12770 | 14683 |
| Standard run min | 1713.4 | 11731.2 | 13444.6 |
| Total bottles | 94228 | 579656 | 673884 |
| First-pass good | 80490 | 569467 | 649957 |
| Rework bottles | 12766 | 4973 | 17739 |
| Availability | 0.7591 | 0.8449 | 0.8326 |
| Performance | 0.8957 | 0.9187 | 0.9157 |
| First-pass quality | 0.8542 | 0.9824 | 0.9645 |
| Contract OEE | 0.5808 | 0.7625 | 0.7353 |
| Leak-related holds and checks, minutes | 155 | EventIDs 88837, 88843, 88885 (Q31) |   |
| Chuck replacement April 24, minutes | 130 | M12, 88970, 88977 |   |
| First-pass quality after the repair, April 24-30 | 0.983 |   |   |
| C. Line 5: bulk yield before and after the April 28 flowmeter calibration |   |   |   |
|   | Label volume, gal | Net bulk, gal | Bulk yield |
| Orders started April 1-27 | 408607 | 419361 | 0.9744 |
| Orders started April 28-30 (WO-26454, 26456, 26457) | 56829 | 57508 | 0.9882 |
| WO-26454 started filling after the calibration was finished (calibration 06:20-11:00, then changeover). |   |   |   |
| D. Line 5: effect of bringing changeovers to standard (action 26-17) |   |   |   |
| Minutes over standard in April | 54 |   |   |
| Worth, points of Contract OEE | 0.2704 |   |   |

**Sheet: Actions**

| Corrective actions |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From the action list in the weekly call notes as of April 30, 2026. The last column points to the calculation behind each effect quoted in the report. |   |   |   |   |   |   |   |
| No. | Line | Action | Owner | Due | Status at April 30 | Target it serves | Where the effect is calculated |
| 26-07 | 2 | Revised changeover procedure in use on both shifts | J. Larson | Apr 1 | In use. Timing study run through April 30 | Contract OEE | Line 2 Analysis C6:D10 |
| 26-08 | 2 | Quarterly PM on trigger capper, worn orienting parts replaced | S. Castro | Apr 10 | Done April 10 | Contract OEE | Plant Downtime C6:D6 against March 2026 D42:E42 |
| 26-09 | 5 | Calibrate filler flowmeters, all heads | S. Castro | Apr 28 | Done April 28, all heads | Bulk Yield | Line 4 &amp; 5 Analysis D36:D37 |
| 26-10 | 4 | Duplicate 38 oz size-change parts | J. Larson | May 29 | Parts on order, on track | Changeover Time | Changeovers P8 |
| 26-11 | 2 | Return to Wexcombe label stock, remove interim rolls | A. West | May 13 | Open. Delivery confirmed for May 11 | Contract OEE, First-Pass Quality, Labor Productivity, Schedule Attainment | Line 2 Analysis B33:C35 |
| 26-12 | 2 | Peel plate and web tension trial on interim stock | S. Castro | May 6 | Trial running | As 26-11, until the stock is replaced | Not quantified in the records |
| 26-13 | 2 | Restore rated speed (110 / 95 bottles/min) | P. Ortega | May 15 | Open. Follows 26-11 | As 26-11 | Line 2 Analysis B27:B32, C50:C52 |
| 26-14 | 2 | Incoming liner-release test for every new label lot | H. Anderson | May 8 | Method written, gauge in house | Prevention of recurrence | Not quantified in the records |
| 26-15 | 5 | Capper chuck inspection on weekly PM, spare chucks in stock | S. Castro | May 8 | PM sheet updated. Spares on order | Contract OEE, First-Pass Quality | Line 4 &amp; 5 Analysis B24:D27, B31 |
| 26-16 | 4 | Larkmoor: viscosity dispute retest within one shift | D. Simpson (Larkmoor) | May 15 | Open, Larkmoor | Schedule Attainment | Line 4 &amp; 5 Analysis B5:B8 |
| 26-17 | 5 | Changeover carts and setup lead | J. Larson | Jun 12 | Open | Contract OEE | Line 4 &amp; 5 Analysis B41:B42 |

**Sheet: Checks**

| Reconciliation checks |   |   |   |
|---|---|---|---|
| All checks should read OK. |   |   |   |
| Check | Calculated | Expected | Result |
| Downtime minutes allocated to run log rows = minutes in export | 18634 | 18634 | OK |
| Downtime log: end less start = logged minutes (rows that differ) | 0 | 0 | OK |
| Downtime log: stops under 3 minutes | 0 | 0 | OK |
| Downtime log: repeated EventIDs | 0 | 0 | OK |
| Run log: first-pass good + rework + scrap = total bottles (rows that differ) | 0 | 0 | OK |
| Run log: bottles packed = first-pass good + rework (rows that differ) | 0 | 0 | OK |
| Run log: labor hours = crew x scheduled hours (rows that differ) | 0 | 0 | OK |
| Run log: rows with negative run time | 0 | 0 | OK |
| Cases packed: run log = work order close-out | 489098 | 489098 | OK |
| Work orders where run log cases differ from close-out | 0 | 0 | OK |
| Plant downtime by code = plant downtime in measures | 9136 | 9136 | OK |
| Customer-attributable events = customer-attributable minutes in measures | 1218 | 1218 | OK |
| Changeovers listed = O21 entries in export | 44 | 44 | OK |
| Line 2: weekly run minutes sum to the month | 13588 | 13588 | OK |
| Line 4: weekly run minutes sum to the month | 14295 | 14295 | OK |
| Line 5: weekly run minutes sum to the month | 14683 | 14683 | OK |
| Line 2: March Contract OEE recomputed from March totals, % | 65.9 | 65.9 | OK |
| Line 4: March Contract OEE recomputed from March totals, % | 78 | 78 | OK |
| Line 5: March Contract OEE recomputed from March totals, % | 75.9 | 75.9 | OK |
| Overall |   |   | ALL OK |

**Sheet: March 2026**

| March 2026 reference values |   |   |   |   |
|---|---|---|---|---|
| Copied from the March 2026 Monthly Performance Report, issued April 8, 2026. January and February Contract OEE are from its section 3. |   |   |   |   |
| March totals | Line 2 | Line 4 | Line 5 |   |
| Scheduled time, min | 21120 | 21120 | 21120 |   |
| Planned downtime, min | 2760 | 2640 | 2640 |   |
| Customer-attributable downtime, min | 110 | 60 | 0 |   |
| Plant downtime, min | 4200 | 2900 | 2990 |   |
| Run time, min | 14050 | 15520 | 15490 |   |
| Standard run minutes | 12252 | 14511 | 14220 |   |
| Total bottles | 1269307 | 2046051 | 696780 |   |
| First-pass good bottles | 1245190 | 2024567 | 687025 |   |
| Bottles packed | 1257880 | 2033775 | 691554 |   |
| Direct labor hours | 3141 | 2788 | 2436 |   |
| March measures, as reported | Line 2 | Line 4 | Line 5 |   |
| Availability | 0.77 | 0.843 | 0.838 |   |
| Performance | 0.872 | 0.935 | 0.918 |   |
| First-pass quality | 0.981 | 0.989 | 0.986 |   |
| Contract OEE | 0.659 | 0.78 | 0.759 |   |
| Gross OEE | 0.655 | 0.777 | 0.759 |   |
| Labor productivity (bottles/hr) | 400 | 729 | 284 |   |
| Bulk yield | 0.986 | 0.99 | 0.975 |   |
| Schedule attainment | 0.958 | 0.992 | 0.989 |   |
| Contract OEE trend, as reported | Line 2 | Line 4 | Line 5 |   |
| January | 0.638 | 0.765 | 0.752 |   |
| February | 0.646 | 0.772 | 0.759 |   |
| March | 0.659 | 0.78 | 0.759 |   |
| Changeovers, March | Scent: no. | Scent avg min | Size: no. | Size avg min |
| Line 2 | 12 | 54 | 6 | 92 |
| Line 4 | 7 | 28.4 | 7 | 63 |
| Line 5 | 8 | 39 | 6 | 63 |
| Plant downtime, March top five | Line | Code | Minutes | Events |
| Changeover | 2 | O21 | 1200 | 18 |
| Capper / trigger applicator | 2 | M12 | 815 | 41 |
| Labeler | 2 | M13 | 505 | 31 |
| Case erector / packer | 2 | M14 | 440 | 27 |
| Filler | 2 | M11 | 385 | 22 |
| Changeover | 4 | O21 | 640 | 14 |
| Case erector / packer | 4 | M14 | 455 | 29 |
| Palletizer / stretch wrapper | 4 | M15 | 330 | 20 |
| Capper / trigger applicator | 4 | M12 | 290 | 19 |
| Filler | 4 | M11 | 285 | 17 |
| Changeover | 5 | O21 | 690 | 14 |
| Filler | 5 | M11 | 530 | 28 |
| Capper / trigger applicator | 5 | M12 | 470 | 25 |
| Case erector / packer | 5 | M14 | 300 | 19 |
| Palletizer / stretch wrapper | 5 | M15 | 270 | 17 |

… (7 more sheets in the original file: Run Log, Work Orders, Downtime, SKU Master, Reason Codes, CO Standards, Component Supply)

## Monthly\_Performance\_Report\_Apr2026.pdf

[Open the file](output/Monthly_Performance_Report_Apr2026.pdf) · PDF, 118 KB

```
--- page 1 of 4 ---
Palisades Liquid Packaging, Inc.  |  April 2026  |  PSA-2024-017
Page 1
Palisades Liquid Packaging, Inc., Cedar Rapids, Iowa
Monthly Performance Report, April 2026
Larkmoor Home Care program, Lines 2, 4 and 5. Agreement PSA-2024-017, Exhibit D. Issued May 8, 2026.
To: Kathleen Dominguez, Director of External Manufacturing. From: Peter Ortega, Production Manager.
1. Management summary
Line 4 met its Contract OEE target in April: 78.9% against 75.0%. Line 2 (68.2% against 70.0%) and Line 5 (73.5% against
75.0%) did not. Also under target were Line 2 first-pass quality, labor productivity and schedule attainment, Line 4 schedule
attainment, and Line 5 first-pass quality and bulk yield.
Line 2: the changeover procedure delivered what we expected of it, but the line did not reach its 70.0% target. Scent
changeovers averaged 36.8 minutes against a standard of 40 (March: 54.0), and size changeovers 56.2 against 65 (March:
92.0). The 18 changeovers took 779 minutes; the same number and mix took 1,200 in March. That is worth 2.1 points of
Contract OEE, in line with the “about 2 points” in our March report. Added to March’s 65.9%, it brings the line only to about
68%. Our March statement that the procedure would bring the line back to 70.0% was therefore too optimistic. The line did
better than that on April 1-10, at 74.7%, because its speed and its other stops had also improved.
What stood in the way: labels. Our regular converter, Wexcombe Label, has its clear film on allocation, and from April 13
Line 2 ran on interim rolls from a second converter, Dunmarsh Graphics. Their liner release measured well above the
LS-114 range. Labels lifted at the trailing edge and the web broke, and from April 14 we ran the line slower to keep labels
down. Contract OEE fell to 65.0% on April 13-30. Labeler stops came to 1,225 minutes, against 505 in March. Palisades
supplies the labels, so this loss is ours. None of it is reported as customer-attributable.
When it will be resolved: we expect Line 2 at or above 70.0% from the week of May 18. Wexcombe has confirmed
delivery of clear film for May 11. The interim rolls come off by May 13 and rated speed is restored by May 15. May as a
whole will probably finish close to 70%, on either side of the target, because about half of its production days come before
that. June should be the first full month at target. The main risk is the delivery date; if it slips, the later dates move with it.
The forecast rests on the April 1-10 result, which is seven production days.
Line 4 missed schedule attainment, at 94.6% against 98.0%. The bulk hold of April 15-16 (965 minutes,
customer-attributable) cut work order WO-26432 short by 9,601 of its 11,400 cases, and the balance moves to May. Exhibit
D makes no allowance for a hold, so we report the target as missed. Without that order, attainment was 99.2%.
Line 5 missed Contract OEE and first-pass quality because worn chucks on two capper heads let refill bottles leak. On April
21-23, 12,766 bottles went to rework. Both chucks were replaced on April 24 and leak tests have been clean since. Contract
OEE was 58.1% on those three days and 76.2% on all other days. First-pass quality was 98.2% on the other days, so the
repair alone does not bring it to 98.5%. Bulk yield was 97.6% against 98.0%; the three orders run since the April 28
flowmeter calibration gave 98.8%.
2. Measures by line
Measure
Line 2
Line 4
Line 5
April
Target
March
April
Target
March
April
Target
March
Availability
78.8%
77.0%
85.0%
84.3%
83.3%
83.8%
Performance
88.3%
87.2%
93.8%
93.5%
91.6%
91.8%
First-pass quality
98.0%
98.5%
98.1%
99.0%
98.5%
98.9%
96.4%
98.5%
98.6%
Contract OEE
68.2%
70.0%
65.9%
78.9%
75.0%
78.0%
73.5%
75.0%
75.9%
Gross OEE
67.4%
65.5%
74.6%
77.7%
73.3%
75.9%
Labor productivity (bottles/hr)
418
430
400
718
700
729
281
275
284
Bulk yield
98.7%
98.0%
98.6%
99.1%
98.0%
99.0%
97.6%
98.0%
97.5%
Schedule attainment
96.9%
98.0%
95.8%
94.6%
98.0%
99.2%
98.6%
98.0%
98.9%
Shaded: target missed. Availability, performance and Gross OEE have no target. March is as reported on April 8.

--- page 2 of 4 ---
Palisades Liquid Packaging, Inc.  |  April 2026  |  PSA-2024-017
Page 2
Basis of calculation
April totals
Line 2
Line 4
Line 5
Scheduled time, min
20,160
20,520
20,520
Planned downtime, min
2,730
2,730
2,820
Customer-attributable downtime, min
188
965
65
Plant downtime, min
3,654
2,530
2,952
Run time, min
13,588
14,295
14,683
Standard run minutes
11,996
13,405
13,445
Total bottles
1,270,346
1,964,867
673,884
First-pass good bottles
1,244,502
1,945,198
649,957
Bottles packed
1,259,544
1,952,967
667,696
Direct labor hours
3,016
2,720
2,374
Label volume of bottles packed, gal
270,355
372,090
465,436
Net bulk consumed, gal
274,024
375,549
476,869
Cases scheduled
162,280
209,560
135,000
Cases credited to schedule
157,304
198,277
133,115
3. Contract OEE trend
2026
January
February
March
April
Target
Line 2
63.8%
64.6%
65.9%
68.2%
70.0%
Line 4
76.5%
77.2%
78.0%
78.9%
75.0%
Line 5
75.2%
75.9%
75.9%
73.5%
75.0%
April by week
Apr 1-4*
Apr 6-11
Apr 13-18
Apr 20-25
Apr 27-30*
Line 2
71.1%
76.3%
64.5%
62.5%
68.7%
Line 4
84.1%
77.6%
79.5%
75.7%
81.0%
Line 5
78.9%
74.4%
79.0%
62.6%
77.8%
* Part weeks. Weeks run Monday to Saturday. The plant was closed on April 3.
Line 2 before and after the interim label stock
Period
Contract
OEE
Availability
Performance
First-pass
quality
Bottles per
labor hour
Schedule
attainment†
Labeler
stops, min
April 1-10
74.7%
82.9%
91.5%
98.6%
441
99.9%
115
April 13-30
65.0%
76.8%
86.6%
97.6%
406
95.3%
1,110
† By date the order started. All four missed Line 2 targets were met on April 1-10. Flagging, edge lift and web breaks, none of which was
logged before April 13, account for 937 of the labeler minutes. We estimate the cost to April Contract OEE at about 4.4 points for the extra
labeler stops, 2.5 for the slower speed and 0.4 for rejects, each taken on its own. Performance is measured against the agreed rated speeds of
110 and 95 bottles per minute, not the reduced speed.

--- page 3 of 4 ---
Palisades Liquid Packaging, Inc.  |  April 2026  |  PSA-2024-017
Page 3
4. Largest causes of plant downtime
Line 2
Minutes
Events
Share
March minutes
Labeler
1,225
62
33.5%
505
Changeover
779
18
21.3%
1,200
Capper / trigger applicator
507
27
13.9%
815
Case erector / packer
213
15
5.8%
440
Filler
170
16
4.7%
385
Line 4
Minutes
Events
Share
March minutes
Changeover
575
13
22.7%
640
Case erector / packer
391
29
15.5%
455
Palletizer / stretch wrapper
287
23
11.3%
330
Capper / trigger applicator
223
15
8.8%
290
Filler
199
14
7.9%
285
Line 5
Minutes
Events
Share
March minutes
Changeover
659
13
22.3%
690
Filler
509
29
17.2%
530
Capper / trigger applicator
496
27
16.8%
470
Plant quality hold or recheck
273
8
9.2%
not in top 5
Palletizer / stretch wrapper
201
14
6.8%
270
Customer-attributable downtime by event
Date
Line
Cause
Code
Minutes
Agreement
Apr 8
5
Larkmoor label approval pending, 1 gal Floor Cleaner,
revision C
C03
65
On record, April 14 call
Apr 9
2
Larkmoor-supplied trigger sprayers short and late
C02
138
Agreed, April 14 call
Apr 15-16
4
Bulk hold, batch B-4471, Dish Liquid Fresh Linen. In-process
viscosity read outside spec; Larkmoor QA retested and
released it as within spec at 1:11 p.m. on April 16
C01
965
Agreed, April 21 call
Apr 22
2
Larkmoor-supplied 32 oz bottles with neck flash; pallet sorted
at the line
C02
50
To be confirmed May 12
The April 22 event is coded C02 in the downtime log, but the April call notes do not mention it. If it were charged to Palisades, Line 2 Contract
OEE would be 68.0% instead of 68.2%.
5. Changeovers
Line
Scent changeovers
Size changeovers
No.
Avg min
Standard
March avg
No.
Avg min
Standard
March avg
Line 2
12
36.8
40
54.0
6
56.2
65
92.0
Line 4
6
27.5
30
28.4
7
58.6
60
63.0
Line 5
7
38.6
35
39.0
6
64.8
60
63.0
Shaded: over standard. Lines 2 and 4 were inside standard on both types. Line 5 was over on both; action 26-17 brings the Line 2 method
across.

--- page 4 of 4 ---
Palisades Liquid Packaging, Inc.  |  April 2026  |  PSA-2024-017
Page 4
6. Corrective actions
Status is from the action list as of April 30. Actions 26-12, 26-14 and 26-15 fall due by the date of this report; their
completion is not confirmed here.
Actions from the March report
No.
Action
Owner
Due
Status and result
26-07
Line 2: revised changeover procedure
on both shifts
J. Larson
Apr 1
In use; timing study run through April 30. Expected
effect delivered: both types inside standard, 2.1 points
of OEE.
26-08
Line 2: quarterly PM on trigger capper
S. Castro
Apr 10
Done April 10. Capper stops 507 minutes in 27 events,
from 815 in 41 in March.
26-09
Line 5: calibrate filler flowmeters
S. Castro
Apr 28
Done April 28, all heads. Bulk yield 97.4% on orders
started before, 98.8% on the three orders since.
26-10
Line 4: duplicate 38 oz size-change
parts
J. Larson
May 29
Open, on track. Parts on order. Expected effect:
shorter size changeovers.
Targets missed in April
Target missed, and cause
No.
Corrective action
Owner
Completion
Expected effect
Line 2. Contract OEE 68.2%
(target 70.0%), first-pass
quality 98.0% (98.5%), labor
productivity 418 (430),
schedule attainment 96.9%
(98.0%).
Interim label stock with high
liner release: label rejects,
labeler stops and reduced
speed.
26-12
Peel plate and web tension
trial on the interim stock
S. Castro
May 6
Fewer stops until the stock is
replaced. First results a little
better; not counted in the forecast.
26-11
Return to Wexcombe label
stock; remove interim rolls
A. West
May 13
Removes the cause of 937
minutes of labeler stops in April.
26-13
Restore rated speed, 110
and 95 bottles/min
P. Ortega
May 15
With 26-11, all four measures
back at the April 1-10 level: 74.7%,
98.6%, 441 and 99.9%.
26-14
Liner-release test on every
new label lot
H. Anderson
May 8
Out-of-range label stock is found
before it reaches a line.
Line 4. Schedule attainment
94.6% (98.0%).
WO-26432 cut short by the
bulk hold of April 15-16.
26-16
Larkmoor: retest a disputed
viscosity result within one
shift
D. Simpson,
Larkmoor
May 15
A similar hold would last about one
shift. The April hold ran across
three.
None
Run the balance of
WO-26432, 9,601 cases
To be agreed
May; date to
be agreed
Closes the open quantity. Does
not change April attainment.
Line 5. Contract OEE 73.5%
(75.0%), first-pass quality
96.4% (98.5%).
Worn chucks on capper
heads 3 and 7. Chuck wear
was not on the weekly PM
sheet.
26-15
Chuck inspection on weekly
PM; spare chucks in stock.
(Both worn chucks replaced
April 24.)
S. Castro
May 8
Contract OEE above target, as on
days outside April 21-23 (76.2%).
First-pass quality about 98.3%, the
level since the repair.
None
Remaining first-pass gap to
98.5%
To be agreed
To be
agreed
Not covered by an open action.
We will raise it at the May 12
review.
26-17
Changeover carts and
setup lead, as on Line 2
J. Larson
Jun 12
Changeovers at standard, about
0.3 points of OEE.
Line 5. Bulk yield 97.6%
(98.0%).
Bottles were overfilled. The
filler heads checked by the
April 28 call were 1.4 to 1.8%
high as found.
26-09
Calibrate filler flowmeters,
all heads
S. Castro
Done Apr
28
At or above 98.0% in May. 98.8%
on the first three orders.
Peter Ortega, Production Manager
Date
Figures are traceable to workbook Larkmoor_Performance_Apr2026.xlsx, issued with this report. Its Report Figures sheet lists them in order.
```
