# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RMIS\_Figure\_Check\_2026-01.xlsx

[Open the file](output/RMIS_Figure_Check_2026-01.xlsx) · Excel workbook, 44 KB

**Sheet: Figures**

| Figure in the report | Value | Page | Where it comes from |
|---|---|---|---|
| Schedule index (SPI), January | 0.9407 | 1-3 | OT-12 section 4; task detail from schedule tabs Planned pct and Actual pct |
| Cost index (CPI), January | 0.9577 | 2-3 | Same, with ledger |
| Forecast at completion | 544525 | 1-3 | Budget at completion divided by unrounded CPI |
| Forecast overrun | 23024.8 | 1-3 | Forecast less 521,500 |
| Forecast overrun, % | 0.0442 | 1 | Rated against OT-12 section 3 |
| Contingency less overrun | 3475.18 | 1-3 | 26,500 (schedule, Budget tab) less overrun |
| Drop in that figure in January | 15550.8 | 3 | 9,251 larger overrun plus 6,300 CR-05 |
| January cost per \$1.00 of budgeted work | 1.1507 | 1 | January actual cost over January earned value |
| Data migration share of January excess | 0.5353 | 1 | WBS 3: January cost less January earned value, over project total |
| Overrun if remaining work costs what January did | 37679.1 | 1, 3 | Our estimate, not the OT-12 forecast: actual + remaining work x January cost rate - budget. Report rounds to 37,700 |
| That overrun less contingency | 11179.1 | 1 | Report rounds to 11,200 |
| That overrun, % | 0.0723 | 3 | Red starts above 8.0% |
| Overrun beyond contingency if CR-07 approved | 6324.82 | 1, 3 | RAID log, CR-07 cost 9,800 |
| Forecast that returns Budget to Green | 537145 | 1 | OT-12 limit 3.0% |
| Data migration contractor budget left | 7337.5 | 3 | 75,400 less 68,062.50 |
| Hours that buys at \$125 | 58.7 | 3 | Rate and January hours (109.00) in ledger, JE 26-0131 |
| Two weeks of project management | 1837.5 | 3 | Our estimate: January WBS 1 cost 3,675 over 20 working days, times 10. Report rounds to 1,800 |
| Sev 2 open at end of February at January pace | 25 | 1 | Our estimate: 17 + 20 opened - 12 closed |
| Working days of UAT cycle 2 if May 4 is held | 9 | 1 | Start Mar 3 (forecast) to Mar 13 (baseline finish). Planned length is below |
| Working days of UAT cycle 2 as planned | 19 | 1 | Schedule, task 5.4 |
| Images needed per week to finish March 6 | 29600 | 4 | Mock load workbook, Images tab; five weeks from Jan 30 |
| Mock 3 reject rate, overall | 0.0062 | 4 | Mock load workbook, Load counts tab |
| Mock 3 reject rate, reserve transactions | 0.0213 | 4 | Same |
| Mock 3 reject rate, payees | 0.0162 | 4 | Same |
| Mock 2 highest reject rate (reserve transactions) | 0.0533 | 4 | Same |
| Mock 1 highest reject rate (reserve transactions) | 0.1499 | 4 | Same |

**Sheet: Cost by code**

| Code | Category | Current budget | Spent to Dec 31 | January | Spent to Jan 31 | Left |
|---|---|---|---|---|---|---|
| VI | Vendor implementation services | 227100 | 163865 | 21506.2 | 185371 | 41728.7 |
| DM | Data migration contractor | 75400 | 54437.5 | 13625 | 68062.5 | 7337.5 |
| IN | Integration contractor | 34000 | 18760 | 4970 | 23730 | 10270 |
| EN | Environment &amp; security | 10000 | 9825 | 0 | 9825 | 175 |
| IL | Internal labor | 157000 | 91914.5 | 19785.2 | 111700 | 45300.2 |
| TR | Training &amp; change | 18000 | 0 | 2192.35 | 2192.35 | 15807.6 |
| SW | Software subscription | 96000 | 48000 | 0 | 48000 | 48000 |
|   | Subtotal, earned value scope | 521500 | 338802 | 62078.8 | 400881 | 120619 |
|   | Contingency | 26500 |   |   |   |   |
|   | Total | 644000 | 386802 | 62078.8 | 448881 | 195119 |

**Sheet: Trend**

| Measure | Jul-25 | Aug-25 | Sep-25 | Oct-25 | Nov-25 | Dec-25 | Jan-26 |
|---|---|---|---|---|---|---|---|
| Planned value | 16400 | 55200 | 101480 | 199170 | 269530 | 339482 | 408137 |
| Earned value | 16880 | 55400 | 99420 | 193360 | 264992 | 329980 | 383930 |
| Actual cost (all codes except SW) | 16638.2 | 54625.2 | 98759.2 | 196123 | 269390 | 338802 | 400881 |
| SPI | 1.0293 | 1.0036 | 0.9797 | 0.9708 | 0.9832 | 0.972 | 0.9407 |
| CPI | 1.0145 | 1.0142 | 1.0067 | 0.9859 | 0.9837 | 0.974 | 0.9577 |
| Budget at completion (with approved changes) | 503000 | 503000 | 507800 | 507800 | 515200 | 515200 | 521500 |
| Forecast at completion | 495796 | 495966 | 504425 | 515056 | 523751 | 528974 | 544525 |
| Over (under) budget | -7203.81 | -7034.28 | -3374.86 | 7256.03 | 8551.31 | 13774 | 23024.8 |
| Over budget, % | -0.0143 | -0.014 | -0.0066 | 0.0143 | 0.0166 | 0.0267 | 0.0442 |
| Contingency left | 45000 | 45000 | 40200 | 40200 | 32800 | 32800 | 26500 |
| Contingency less overrun | 52203.8 | 52034.3 | 43574.9 | 32944 | 24248.7 | 19026 | 3475.18 |
| Month only: earned value | 16880 | 38520 | 44020 | 93940 | 71632 | 64988 | 53950 |
| Month only: planned value | 16400 | 38800 | 46280 | 97690 | 70360 | 69952 | 68655 |
| Month only: actual cost | 16638.2 | 37987 | 44134 | 97363.7 | 73267.4 | 69411.8 | 62078.8 |

**Sheet: Workstreams**

| WBS | Workstream | Budget | Planned value | Earned value | Actual cost | SPI | CPI | Work value less cost |
|---|---|---|---|---|---|---|---|---|
| 1 | Project management &amp; governance | 46000 | 29200 | 29200 | 29105.5 | 1 | 1.0032 | 94.5 |
| 2 | Configuration &amp; build | 186800 | 186800 | 181680 | 183733 | 0.9726 | 0.9888 | -2053.1 |
| 3 | Data migration | 99400 | 87460 | 81160 | 91452.8 | 0.928 | 0.8875 | -10292.8 |
| 4 | Integrations | 68300 | 53717 | 43770 | 45789 | 0.8148 | 0.9559 | -2019 |
| 5 | Testing | 59000 | 42000 | 39760 | 42643.5 | 0.9467 | 0.9324 | -2883.5 |
| 6 | Training &amp; change | 34000 | 8960 | 8360 | 8157.1 | 0.933 | 1.0249 | 202.9 |
| 7 | Cutover &amp; hypercare | 28000 | 0 | 0 | 0 | - | - | 0 |
|   | Total | 521500 | 408137 | 383930 | 400881 | 0.9407 | 0.9577 | -16951 |

**Sheet: Defect counts**

| Severity | Open Dec 31 | Opened Jan 1-30 | Closed Jan 1-30 | Open Jan 30 | Opened Jan 1-15 | Opened Jan 16-30 |
|---|---|---|---|---|---|---|
| 1 - Critical | 0 | 1 | 1 | 0 | 1 | 0 |
| 2 - High | 9 | 20 | 12 | 17 | 6 | 14 |
| 3 - Medium | 21 | 20 | 27 | 14 | 11 | 9 |
| 4 - Low | 14 | 11 | 19 | 6 | 8 | 3 |
| Total | 44 | 52 | 59 | 37 | 26 | 26 |

**Sheet: Defects by week**

| Week end | Sev 1 | Sev 2 | Sev 3 | Sev 4 | Total |
|---|---|---|---|---|---|
| 2025-12-05 | 0 | 7 | 9 | 6 | 22 |
| 2025-12-12 | 0 | 11 | 12 | 7 | 30 |
| 2025-12-19 | 0 | 12 | 18 | 9 | 39 |
| 2025-12-26 | 0 | 11 | 21 | 10 | 42 |
| 2025-12-31 | 0 | 9 | 21 | 14 | 44 |
| 2026-01-09 | 0 | 10 | 21 | 15 | 46 |
| 2026-01-16 | 1 | 12 | 20 | 13 | 46 |
| 2026-01-23 | 0 | 15 | 17 | 10 | 42 |
| 2026-01-30 | 0 | 17 | 14 | 6 | 37 |

**Sheet: Task detail**

| WBS | Task | Group | Baseline cost | Plan Jul | Plan Aug | Plan Sep | Plan Oct | Plan Nov | Plan Dec | Plan Jan | Actual Jul | Actual Aug | Actual Sep | Actual Oct | Actual Nov |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.1 | Initiation &amp; charter | 1 | 6000 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 1.2 | PM, governance &amp; reporting (LOE) | 1 | 40000 | 0.02 | 0.11 | 0.21 | 0.31 | 0.39 | 0.49 | 0.58 | 0.02 | 0.11 | 0.21 | 0.31 | 0.39 |
| 2.1 | Requirements &amp; fit-gap workshops | 2 | 24000 | 0.4 | 1 | 1 | 1 | 1 | 1 | 1 | 0.42 | 1 | 1 | 1 | 1 |
| 2.2 | Environments &amp; single sign-on | 2 | 14000 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 2.3 | Policy &amp; member module config | 2 | 28000 | 0 | 0 | 0.62 | 1 | 1 | 1 | 1 | 0 | 0 | 0.6 | 0.97 | 1 |
| 2.4 | WC claims module config | 2 | 34000 | 0 | 0 | 0.18 | 0.77 | 1 | 1 | 1 | 0 | 0 | 0.18 | 0.72 | 1 |
| 2.5 | Property &amp; liability claims config | 2 | 26000 | 0 | 0 | 0 | 0.54 | 1 | 1 | 1 | 0 | 0 | 0 | 0.52 | 0.94 |
| 2.6 | Financials config (reserves, pymts, recov) | 2 | 22000 | 0 | 0 | 0 | 0.27 | 0.73 | 1 | 1 | 0 | 0 | 0 | 0.24 | 0.64 |
| 2.7 | Member portal config | 2 | 16000 | 0 | 0 | 0 | 0 | 0 | 0.52 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2.8 | Reports &amp; loss runs | 2 | 18000 | 0 | 0 | 0 | 0 | 0.18 | 0.67 | 1 | 0 | 0 | 0 | 0 | 0.18 |
| 2.9 | CR-02 Excess carrier report layout | 2 | 4800 | 0 | 0 | 0.1 | 1 | 1 | 1 | 1 | 0 | 0 | 0.1 | 1 | 1 |
| 3.1 | Source analysis &amp; field mapping | 3 | 20000 | 0 | 0.34 | 0.82 | 1 | 1 | 1 | 1 | 0 | 0.35 | 0.8 | 1 | 1 |
| 3.2 | Conversion script build | 3 | 22000 | 0 | 0 | 0.2 | 0.86 | 1 | 1 | 1 | 0 | 0 | 0.15 | 0.78 | 1 |
| 3.3 | Mock load 1 | 3 | 8000 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 |
| 3.4 | Mock load 2 | 3 | 9000 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 3.5 | Mock load 3 &amp; reconciliation | 3 | 10000 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 3.6 | Document image conversion | 3 | 14000 | 0 | 0 | 0 | 0 | 0 | 0.36 | 0.79 | 0 | 0 | 0 | 0 | 0 |
| 3.7 | Mock load 4 (final) | 3 | 9000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3.8 | CR-04 Closed claims back-load 1998-2006 | 3 | 7400 | 0 | 0 | 0 | 0 | 0.2 | 0.73 | 1 | 0 | 0 | 0 | 0 | 0.18 |
| 4.1 | Interface design | 4 | 9000 | 0 | 0 | 0.48 | 1 | 1 | 1 | 1 | 0 | 0 | 0.48 | 1 | 1 |
| 4.2 | GL / AP export | 4 | 11000 | 0 | 0 | 0 | 0.37 | 1 | 1 | 1 | 0 | 0 | 0 | 0.36 | 1 |
| 4.3 | Positive pay &amp; check print | 4 | 10000 | 0 | 0 | 0 | 0 | 0.44 | 1 | 1 | 0 | 0 | 0 | 0 | 0.44 |
| 4.4 | Medical bill review feed | 4 | 14000 | 0 | 0 | 0 | 0 | 0 | 0.59 | 1 | 0 | 0 | 0 | 0 | 0 |
| 4.5 | CMS Section 111 file | 4 | 11000 | 0 | 0 | 0 | 0 | 0 | 0 | 0.66 | 0 | 0 | 0 | 0 | 0 |
| 4.6 | Interface regression | 4 | 7000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4.7 | CR-05 First-notice web intake form | 4 | 6300 | 0 | 0 | 0 | 0 | 0 | 0 | 0.39 | 0 | 0 | 0 | 0 | 0 |
| 5.1 | Test strategy &amp; scripts | 5 | 11000 | 0 | 0 | 0 | 0.62 | 1 | 1 | 1 | 0 | 0 | 0 | 0.6 | 1 |
| 5.2 | System integration test (SIT) | 5 | 17000 | 0 | 0 | 0 | 0 | 0.35 | 1 | 1 | 0 | 0 | 0 | 0 | 0.3 |
| 5.3 | UAT cycle 1 | 5 | 14000 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 5.4 | UAT cycle 2 | 5 | 12000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5.5 | UAT regression &amp; sign-off | 5 | 5000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6.1 | Change impact &amp; comms plan | 6 | 5000 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 1 |
| 6.2 | Training materials | 6 | 12000 | 0 | 0 | 0 | 0 | 0 | 0 | 0.33 | 0 | 0 | 0 | 0 | 0 |
| 6.3 | Super-user training | 6 | 5000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6.4 | End-user training | 6 | 8000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6.5 | Member outreach &amp; portal sign-up | 6 | 4000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7.1 | Cutover plan &amp; runbook | 7 | 6000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7.2 | Dress rehearsal | 7 | 6000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7.3 | Cutover weekend | 7 | 4000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7.4 | Hypercare | 7 | 12000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (more columns in the original file)

**Sheet: Ledger**

| Period | Post Date | Doc No | Type | Source | Description | Cost Code | WBS L1 | Hours | Rate | Amount |
|---|---|---|---|---|---|---|---|---|---|---|
| 2025-07 | 07/10/2025 | INV 41102 | AP | Larkmoor Systems | Yr 1 subscription - 50% at signing | SW | 2 |   |   | 48000 |
| 2025-07 | 07/31/2025 | INV 41201 | AP | Larkmoor Systems | JUL svcs - project mgmt | VI | 1 | 12 | 185 | 2220 |
| 2025-07 | 07/31/2025 | INV 41201 | AP | Larkmoor Systems | JUL svcs - configuration | VI | 2 | 40.5 | 185 | 7492.5 |
| 2025-07 | 07/31/2025 | JE 25-0731 | LABOR | Payroll alloc | INT LABOR JUL V RIOS | IL | 1 | 65.25 | 68 | 4437 |
| 2025-07 | 07/31/2025 | JE 25-0731 | LABOR | Payroll alloc | INT LABOR JUL B HUGHES | IL | 2 | 19.25 | 71 | 1366.75 |
| 2025-07 | 07/31/2025 | JE 25-0731 | LABOR | Payroll alloc | INT LABOR JUL E WHEELER | IL | 2 | 17 | 66 | 1122 |
| 2025-08 | 08/15/2025 | INV 90377 | AP | Estrella Network Svcs | SSO connector setup, 2 tenants | EN | 2 |   |   | 5640 |
| 2025-08 | 08/27/2025 | INV 90415 | AP | Estrella Network Svcs | FW rules / site-to-site VPN to Larkmoor | EN | 2 |   |   | 4185 |
| 2025-08 | 08/29/2025 | INV 2216 | AP | Ocotillo Data Services | AUG data conversion svcs | DM | 3 | 39.25 | 125 | 4906.25 |
| 2025-08 | 08/29/2025 | INV 41215 | AP | Larkmoor Systems | AUG svcs - project mgmt | VI | 1 | 6.75 | 185 | 1248.75 |
| 2025-08 | 08/29/2025 | INV 41215 | AP | Larkmoor Systems | AUG svcs - configuration | VI | 2 | 76.5 | 185 | 14152.5 |
| 2025-08 | 08/29/2025 | JE 25-0829 | LABOR | Payroll alloc | INT LABOR AUG V RIOS | IL | 1 | 34.5 | 68 | 2346 |
| 2025-08 | 08/29/2025 | JE 25-0829 | LABOR | Payroll alloc | INT LABOR AUG B HUGHES | IL | 2 | 26.5 | 71 | 1881.5 |
| 2025-08 | 08/29/2025 | JE 25-0829 | LABOR | Payroll alloc | INT LABOR AUG E WHEELER | IL | 2 | 23.25 | 66 | 1534.5 |
| 2025-08 | 08/29/2025 | JE 25-0829 | LABOR | Payroll alloc | INT LABOR AUG J GARDNER | IL | 3 | 33.75 | 62 | 2092.5 |
| 2025-09 | 09/30/2025 | INV 0627 | AP | Red Mesa Integration LLC | SEP interface dev | IN | 4 | 13.75 | 140 | 1925 |
| 2025-09 | 09/30/2025 | INV 2220 | AP | Ocotillo Data Services | SEP data conversion svcs | DM | 3 | 74.25 | 125 | 9281.25 |
| 2025-09 | 09/30/2025 | INV 41241 | AP | Larkmoor Systems | SEP svcs - project mgmt | VI | 1 | 7.5 | 185 | 1387.5 |
| 2025-09 | 09/30/2025 | INV 41241 | AP | Larkmoor Systems | SEP svcs - configuration | VI | 2 | 95 | 185 | 17575 |
| 2025-09 | 09/30/2025 | INV 41241 | AP | Larkmoor Systems | SEP svcs - load support | VI | 3 | 1.75 | 185 | 323.75 |
| 2025-09 | 09/30/2025 | INV 41241 | AP | Larkmoor Systems | SEP svcs - interface support | VI | 4 | 5.25 | 185 | 971.25 |
| 2025-09 | 09/30/2025 | JE 25-0930 | LABOR | Payroll alloc | INT LABOR SEP V RIOS | IL | 1 | 37.75 | 68 | 2567 |
| 2025-09 | 09/30/2025 | JE 25-0930 | LABOR | Payroll alloc | INT LABOR SEP B HUGHES | IL | 2 | 43.25 | 71 | 3070.75 |
| 2025-09 | 09/30/2025 | JE 25-0930 | LABOR | Payroll alloc | INT LABOR SEP E WHEELER | IL | 2 | 38 | 66 | 2508 |
| 2025-09 | 09/30/2025 | JE 25-0930 | LABOR | Payroll alloc | INT LABOR SEP J GARDNER | IL | 3 | 49.75 | 62 | 3084.5 |
| 2025-09 | 09/30/2025 | JE 25-0930 | LABOR | Payroll alloc | INT LABOR SEP A FERNANDEZ | IL | 4 | 22.5 | 64 | 1440 |
| 2025-10 | 10/16/2025 | INV 41266-T | AP | Larkmoor Systems | Onsite workshop travel 10/7-10/9 | VI | 2 |   |   | 1342.6 |
| 2025-10 | 10/31/2025 | INV 0629 | AP | Red Mesa Integration LLC | OCT interface dev | IN | 4 | 30 | 140 | 4200 |
| 2025-10 | 10/31/2025 | INV 2222 | AP | Ocotillo Data Services | OCT data conversion svcs | DM | 3 | 120 | 125 | 15000 |
| 2025-10 | 10/31/2025 | INV 41268 | AP | Larkmoor Systems | OCT svcs - project mgmt | VI | 1 | 7.5 | 185 | 1387.5 |
| 2025-10 | 10/31/2025 | INV 41268 | AP | Larkmoor Systems | OCT svcs - configuration | VI | 2 | 219.5 | 185 | 40607.5 |
| 2025-10 | 10/31/2025 | INV 41268 | AP | Larkmoor Systems | OCT svcs - load support | VI | 3 | 7.25 | 185 | 1341.25 |
| 2025-10 | 10/31/2025 | INV 41268 | AP | Larkmoor Systems | OCT svcs - interface support | VI | 4 | 9.5 | 185 | 1757.5 |
| 2025-10 | 10/31/2025 | INV 41268 | AP | Larkmoor Systems | OCT svcs - test support | VI | 5 | 16 | 185 | 2960 |
| 2025-10 | 10/31/2025 | INV 41268 | AP | Larkmoor Systems | OCT svcs - training/comms | VI | 6 | 5.25 | 185 | 971.25 |
| 2025-10 | 10/31/2025 | INV 41281-T | AP | Larkmoor Systems | Onsite workshop travel 10/7-10/9 | VI | 2 |   |   | 1342.6 |
| 2025-10 | 10/31/2025 | JE 25-1031 | LABOR | Payroll alloc | INT LABOR OCT V RIOS | IL | 1 | 38.25 | 68 | 2601 |
| 2025-10 | 10/31/2025 | JE 25-1031 | LABOR | Payroll alloc | INT LABOR OCT B HUGHES | IL | 2 | 87 | 71 | 6177 |
| 2025-10 | 10/31/2025 | JE 25-1031 | LABOR | Payroll alloc | INT LABOR OCT E WHEELER | IL | 2 | 76.5 | 66 | 5049 |
| 2025-10 | 10/31/2025 | JE 25-1031 | LABOR | Payroll alloc | INT LABOR OCT J GARDNER | IL | 3 | 42 | 62 | 2604 |
| 2025-10 | 10/31/2025 | JE 25-1031 | LABOR | Payroll alloc | INT LABOR OCT A FERNANDEZ | IL | 4 | 40.75 | 64 | 2608 |
| 2025-10 | 10/31/2025 | JE 25-1031 | LABOR | Payroll alloc | INT LABOR OCT B HUGHES | IL | 5 | 15 | 71 | 1065 |
| 2025-10 | 10/31/2025 | JE 25-1031 | LABOR | Payroll alloc | INT LABOR OCT CLAIMS STAFF | IL | 5 | 51.5 | 48 | 2472 |
| 2025-10 | 10/31/2025 | JE 25-1031 | LABOR | Payroll alloc | INT LABOR OCT E WHEELER | IL | 6 | 58.75 | 66 | 3877.5 |
| 2025-11 | 11/14/2025 | CM 41281-T | CREDIT | Larkmoor Systems | Cr memo - travel billed twice, see 41266-T | VI | 2 |   |   | -1342.6 |
| 2025-11 | 11/26/2025 | INV 0633 | AP | Red Mesa Integration LLC | NOV interface dev | IN | 4 | 47.25 | 140 | 6615 |
| 2025-11 | 11/26/2025 | INV 2224 | AP | Ocotillo Data Services | NOV data conversion svcs | DM | 3 | 92.25 | 125 | 11531.2 |
| 2025-11 | 11/26/2025 | INV 41298 | AP | Larkmoor Systems | NOV svcs - project mgmt | VI | 1 | 6 | 185 | 1110 |
| 2025-11 | 11/26/2025 | INV 41298 | AP | Larkmoor Systems | NOV svcs - configuration | VI | 2 | 143.25 | 185 | 26501.2 |
| 2025-11 | 11/26/2025 | INV 41298 | AP | Larkmoor Systems | NOV svcs - load support | VI | 3 | 14.75 | 185 | 2728.75 |
| 2025-11 | 11/26/2025 | INV 41298 | AP | Larkmoor Systems | NOV svcs - interface support | VI | 4 | 9.5 | 185 | 1757.5 |
| 2025-11 | 11/26/2025 | INV 41298 | AP | Larkmoor Systems | NOV svcs - test support | VI | 5 | 24.75 | 185 | 4578.75 |
| 2025-11 | 11/26/2025 | JE 25-1126 | LABOR | Payroll alloc | INT LABOR NOV V RIOS | IL | 1 | 30.5 | 68 | 2074 |
| 2025-11 | 11/26/2025 | JE 25-1126 | LABOR | Payroll alloc | INT LABOR NOV B HUGHES | IL | 2 | 58 | 71 | 4118 |
| 2025-11 | 11/26/2025 | JE 25-1126 | LABOR | Payroll alloc | INT LABOR NOV E WHEELER | IL | 2 | 51 | 66 | 3366 |
| 2025-11 | 11/26/2025 | JE 25-1126 | LABOR | Payroll alloc | INT LABOR NOV J GARDNER | IL | 3 | 26 | 62 | 1612 |
| 2025-11 | 11/26/2025 | JE 25-1126 | LABOR | Payroll alloc | INT LABOR NOV A FERNANDEZ | IL | 4 | 51.75 | 64 | 3312 |
| 2025-11 | 11/26/2025 | JE 25-1126 | LABOR | Payroll alloc | INT LABOR NOV B HUGHES | IL | 5 | 22.5 | 71 | 1597.5 |
| 2025-11 | 11/26/2025 | JE 25-1126 | LABOR | Payroll alloc | INT LABOR NOV CLAIMS STAFF | IL | 5 | 77.25 | 48 | 3708 |

… (35 more rows in the original file)

**Sheet: Defects**

| Key | Summary | Module | Severity | Phase | Status | Resolution | Linked | Reported By | Assigned To | Created | Closed | Counted |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RMS-263 | AMW recalculation changes paid history | WC Claims | 2 - High | UAT1 | In Progress |   |   | Claims UAT 1 | Larkmoor Dev | 2026-01-30 |   | 1 |
| RMS-262 | Payee hold flag not shown in batch screen | Financials | 3 - Medium | UAT1 | Ready for Build |   |   | B Hughes | Larkmoor Config | 2026-01-30 |   | 1 |
| RMS-260 | Bill review: CPT modifier dropped on inbound file | Intfc-Bill Review | 2 - High | UAT1 | In Progress |   |   | Claims UAT 3 | A Fernandez | 2026-01-30 |   | 1 |
| RMS-259 | Mock 3: 1998-2006 claims load without policy link | Conversion | 2 - High | Mock load | In Progress |   |   | J Gardner | J Gardner | 2026-01-30 |   | 1 |
| RMS-258 | Claim closing checklist not enforced for med-only | WC Claims | 3 - Medium | UAT1 | Ready for Build |   |   | Claims UAT 3 | Larkmoor Dev | 2026-01-30 |   | 1 |
| RMS-257 | Expense payment allowed with zero expense reserve | Financials | 2 - High | UAT1 | In Progress |   |   | Claims UAT 1 | Larkmoor Config | 2026-01-28 |   | 1 |
| RMS-256 | Reserve history shows net only after transfer between lines | Financials | 2 - High | UAT1 | In Progress |   |   | Claims UAT 3 | Larkmoor Config | 2026-01-27 |   | 1 |
| RMS-255 | Interface log shows UTC not local time | Intfc-Other | 4 - Low | UAT1 | In Progress |   |   | B Hughes | A Fernandez | 2026-01-27 |   | 1 |
| RMS-254 | Bill review: EOB image link opens wrong page | Intfc-Bill Review | 3 - Medium | UAT1 | In Progress |   |   | Claims UAT 2 | A Fernandez | 2026-01-27 |   | 1 |
| RMS-253 | Mock 3: documents tab empty for converted claims before 2006 | Conversion | 3 - Medium | Mock load | Open |   |   | J Gardner | J Gardner | 2026-01-26 |   | 1 |
| RMS-252 | Subrogation demand letter pulls wrong adjuster | P&amp;L Claims | 2 - High | UAT1 | Closed | Fixed |   | Claims UAT 3 | Larkmoor Config | 2026-01-26 | 2026-01-29 | 1 |
| RMS-251 | Mock 3: closed claims show reopen date 1/1/1900 | Conversion | 3 - Medium | Mock load | Ready for Build |   |   | J Gardner | J Gardner | 2026-01-23 |   | 1 |
| RMS-250 | Mock 3: converted notes show HTML tags | Conversion | 4 - Low | Mock load | Ready for Build |   |   | J Gardner | J Gardner | 2026-01-23 |   | 1 |
| RMS-249 | Portal: member user can see claims of sister district | Portal | 2 - High | UAT1 | In Progress |   |   | E Wheeler | Larkmoor Dev | 2026-01-23 |   | 1 |
| RMS-248 | Converted WC reserves in one bucket | Financials | 2 - High | UAT1 | Closed | Duplicate | RMS-246 | Claims UAT 3 | Larkmoor Dev | 2026-01-23 | 2026-01-26 | 0 |
| RMS-247 | CMS file: DOB format wrong on query record | Intfc-Other | 3 - Medium | UAT1 | Open |   |   | Claims UAT 3 | A Fernandez | 2026-01-22 |   | 1 |
| RMS-246 | Medical and indemnity reserves combined on pre-2012 WC claims | Financials | 2 - High | UAT1 | Open |   |   | Claims UAT 3 | Larkmoor Config | 2026-01-22 |   | 1 |
| RMS-245 | Mock 3: adjuster IDs not mapped for closed claims | Conversion | 2 - High | Mock load | Closed | Fixed |   | J Gardner | J Gardner | 2026-01-22 | 2026-01-26 | 1 |
| RMS-244 | Mock 3: reserve txns rejected where line code = 99 | Conversion | 2 - High | Mock load | Open |   |   | J Gardner | J Gardner | 2026-01-22 |   | 1 |
| RMS-243 | CMS file: RRE ID not populated from settings | Intfc-Other | 3 - Medium | UAT1 | In Progress |   |   | Claims UAT 2 | A Fernandez | 2026-01-22 |   | 1 |
| RMS-242 | Bill review: no acknowledgement returned for file of &gt;200 bills | Intfc-Bill Review | 2 - High | UAT1 | In Progress |   |   | Claims UAT 2 | A Fernandez | 2026-01-22 |   | 1 |
| RMS-241 | Loss ratio by line divides by prior year contribution | Reports | 3 - Medium | UAT1 | In Progress |   |   | E Wheeler | Larkmoor Config | 2026-01-21 |   | 1 |
| RMS-240 | GL export rejects vendor names with ampersand | Intfc-Other | 2 - High | UAT1 | Closed | Fixed |   | B Hughes | A Fernandez | 2026-01-20 | 2026-01-28 | 1 |
| RMS-239 | Date format 2026-1-9 on loss run | Reports | 4 - Low | UAT1 | In Progress |   |   | E Wheeler | Larkmoor Dev | 2026-01-20 |   | 1 |
| RMS-238 | Cannot back-date diary | WC Claims | 3 - Medium | UAT1 | Closed | Not a Defect |   | B Hughes | Larkmoor Dev | 2026-01-16 | 2026-01-21 | 0 |
| RMS-236 | Dependents not carried to fatality claim benefit screen | WC Claims | 2 - High | UAT1 | Ready for Build |   |   | Claims UAT 3 | Larkmoor Dev | 2026-01-16 |   | 1 |
| RMS-235 | Bill review: allowed amt overwrites billed amt | Intfc-Bill Review | 2 - High | UAT1 | Open |   |   | B Hughes | A Fernandez | 2026-01-16 |   | 1 |
| RMS-234 | Monthly board loss summary: frequency chart missing axis | Reports | 3 - Medium | UAT1 | In Progress |   |   | E Wheeler | Larkmoor Dev | 2026-01-16 |   | 1 |
| RMS-233 | Payment type list not alphabetical | Financials | 4 - Low | UAT1 | Ready for Build |   |   | Claims UAT 3 | Larkmoor Dev | 2026-01-15 |   | 1 |
| RMS-232 | Recurring TTD payment skips week with holiday | Financials | 2 - High | UAT1 | In Progress |   |   | B Hughes | Larkmoor Dev | 2026-01-15 |   | 1 |
| RMS-231 | Portal: cannot upload .heic photos | Portal | 3 - Medium | UAT1 | Open |   |   | E Wheeler | Larkmoor Config | 2026-01-15 |   | 1 |
| RMS-230 | Claim banner wraps to 2 lines on laptops | WC Claims | 4 - Low | UAT1 | Closed | Fixed |   | Claims UAT 1 | Larkmoor Dev | 2026-01-15 | 2026-01-27 | 1 |
| RMS-229 | Portal logs me out | Portal | 3 - Medium | UAT1 | Closed | Duplicate | RMS-227 | E Wheeler | Larkmoor Dev | 2026-01-15 | 2026-01-20 | 0 |
| RMS-228 | Payment over authority limit releases without supervisor approval | Financials | 1 - Critical | UAT1 | Closed | Fixed |   | B Hughes | Larkmoor Dev | 2026-01-15 | 2026-01-20 | 1 |
| RMS-227 | Portal: session ends after 5 minutes | Portal | 3 - Medium | UAT1 | In Progress |   |   | E Wheeler | Larkmoor Dev | 2026-01-14 |   | 1 |
| RMS-226 | Portal: claim status text not matching core system | Portal | 3 - Medium | UAT1 | Open |   |   | E Wheeler | Larkmoor Dev | 2026-01-14 |   | 1 |
| RMS-225 | Exposure year drop-down starts at 2015 | Policy/Member | 3 - Medium | UAT1 | Closed | Fixed |   | E Wheeler | Larkmoor Dev | 2026-01-13 | 2026-01-28 | 1 |
| RMS-224 | Open reserve report omits med-only claims | Reports | 2 - High | UAT1 | Closed | Fixed |   | E Wheeler | Larkmoor Dev | 2026-01-13 | 2026-01-26 | 1 |
| RMS-223 | Cancelled member still selectable on new claim | Policy/Member | 2 - High | UAT1 | Closed | Fixed |   | E Wheeler | Larkmoor Dev | 2026-01-12 | 2026-01-22 | 1 |
| RMS-222 | Remove fax number from member screen | Policy/Member | 4 - Low | UAT1 | Closed | Fixed |   | E Wheeler | Larkmoor Dev | 2026-01-12 | 2026-01-29 | 1 |
| RMS-221 | Member name search is case sensitive | Policy/Member | 3 - Medium | UAT1 | Closed | Fixed |   | E Wheeler | Larkmoor Config | 2026-01-12 | 2026-01-29 | 1 |
| RMS-220 | Payment to lienholder + claimant prints one payee only | Financials | 2 - High | UAT1 | In Progress |   |   | Claims UAT 2 | Larkmoor Dev | 2026-01-09 |   | 1 |
| RMS-219 | Print icon missing on claim summary | P&amp;L Claims | 4 - Low | UAT1 | In Progress |   |   | Claims UAT 2 | Larkmoor Dev | 2026-01-08 |   | 1 |
| RMS-218 | Portal: Spanish label missing on intake page | Portal | 4 - Low | UAT1 | Open |   |   | E Wheeler | Larkmoor Config | 2026-01-08 |   | 1 |
| RMS-217 | Board summary colors do not match template | Reports | 4 - Low | UAT1 | Closed | Fixed |   | E Wheeler | Larkmoor Dev | 2026-01-07 | 2026-01-26 | 1 |
| RMS-216 | Claim summary prints internal notes by default | P&amp;L Claims | 3 - Medium | SIT | Ready for Build |   |   | Claims UAT 2 | Larkmoor Dev | 2026-01-06 |   | 1 |
| RMS-215 | Towing invoice type missing from expense list | P&amp;L Claims | 3 - Medium | SIT | Closed | Fixed |   | Claims UAT 3 | Larkmoor Config | 2026-01-06 | 2026-01-30 | 1 |
| RMS-214 | Tooltip text missing on reserve lines | Financials | 4 - Low | SIT | Closed | Fixed |   | Claims UAT 1 | Larkmoor Dev | 2026-01-06 | 2026-01-27 | 1 |
| RMS-212 | Batch approval screen times out over 50 items | Financials | 2 - High | SIT | Closed | Fixed |   | Claims UAT 2 | Larkmoor Dev | 2026-01-06 | 2026-01-20 | 1 |
| RMS-211 | Next diary shows completed items | WC Claims | 3 - Medium | SIT | Closed | Fixed |   | Claims UAT 2 | Larkmoor Config | 2026-01-06 | 2026-01-27 | 1 |
| RMS-210 | Default note type should be Contact | WC Claims | 4 - Low | SIT | Closed | Fixed |   | Claims UAT 2 | Larkmoor Config | 2026-01-06 | 2026-01-27 | 1 |
| RMS-209 | Wage statement upload not linked to AMW screen | WC Claims | 3 - Medium | SIT | Closed | Fixed |   | Claims UAT 2 | Larkmoor Config | 2026-01-06 | 2026-01-22 | 1 |
| RMS-208 | Payment queue count not refreshed after approval | Financials | 3 - Medium | SIT | Ready for Build |   |   | B Hughes | Larkmoor Config | 2026-01-05 |   | 1 |
| RMS-207 | Reserve approval email has no claim number | Financials | 3 - Medium | SIT | Closed | Fixed |   | B Hughes | Larkmoor Config | 2026-01-05 | 2026-01-28 | 1 |
| RMS-206 | Reopened claim keeps closed status in diary queue | WC Claims | 2 - High | SIT | Closed | Fixed |   | B Hughes | Larkmoor Dev | 2026-01-05 | 2026-01-13 | 1 |
| RMS-205 | Witness tab not printing | WC Claims | 3 - Medium | SIT | Closed | Fixed |   | Claims UAT 2 | Larkmoor Config | 2025-12-31 | 2026-01-26 | 1 |
| RMS-204 | Portal: capitalization on menu items | Portal | 4 - Low | SIT | Closed | Fixed |   | E Wheeler | Larkmoor Dev | 2025-12-31 | 2026-01-23 | 1 |
| RMS-203 | Batch ID not centered on register | Financials | 4 - Low | SIT | Closed | Fixed |   | Claims UAT 2 | Larkmoor Dev | 2025-12-30 | 2026-01-21 | 1 |
| RMS-202 | Phone number format inconsistent | Policy/Member | 4 - Low | SIT | Closed | Fixed |   | E Wheeler | Larkmoor Dev | 2025-12-30 | 2026-01-14 | 1 |

… (81 more rows in the original file)

## RMIS\_Status\_Report\_2026-01.docx

[Open the file](output/RMIS_Status_Report_2026-01.docx) · Word document, 114 KB

Agua Fria Public Entity Pool \| Project PRJ-2025-03 \| For the steering committee meeting of February 10, 2026  
Period: January 1-31, 2026 \| Sponsor: Martha Powell \| Project manager: Vikram Rios \| Issued February 6, 2026

| **Rating**  | **Dec**   | **Jan**    | **Basis for this month**                                                                                                          | **What returns it to Green**                                                                                                   |
|-------------|-----------|------------|-----------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| **Overall** | **Green** | **Yellow** | **Lowest of the three ratings below**                                                                                             | **All three ratings at Green**                                                                                                 |
| Schedule    | **Green** | **Yellow** | Go-live forecast May 18, 10 working days late; Green allows 5. Schedule index (SPI) 0.94, where 1.00 is on plan; Green needs 0.95 | A forecast within 5 working days of the approved date, and SPI of 0.95 or more. Approving May 18 meets only the first          |
| Budget      | **Green** | **Yellow** | Forecast 4.4% over budget before contingency. Limit for Green is 3.0%                                                             | Forecast cost of the work at \$537,145 or less, now \$544,525. Unlikely: the work left would have to cost less than its budget |
| Quality     | **Green** | **Yellow** | 17 Sev 2 (high) defects open, up from 9. Limit for Green is 10. No Sev 1 (critical) open                                          | 10 or fewer Sev 2 open. Possible in February if both vendor fix releases work and fewer new defects are found                  |

#### Summary

RMIS is the risk management information system that will replace PoolTrack, our current claims and policy system. All three ratings moved from Green to Yellow in January, and all three measures are getting worse. We now expect go-live on May 18, two weeks after the approved date of May 4. The forecast still fits the \$644,000 authorized, but with only \$3,475 to spare, down from \$19,026 in December.

**Go-live date.** Brightwater, our medical bill review partner, opened its test site on January 14, five weeks late. The bill review link now finishes February 27, and the final round of user testing cannot start without it. That start moves from February 17 to March 3, and go-live moves with it. There is almost no room beyond May 18: the six weeks of extra support after go-live would end June 26, two working days before PoolTrack support ends on June 30.

**Defects.** Total open defects fell from 44 to 37, but that hides the problem. Sev 2 defects rose from 9 to 17, because 20 were opened and only 12 closed. At that pace about 25 would be open by the end of February. That would turn Quality Red, and the committee’s rule allows no more than 8 when final testing starts. Vendor fix releases on February 6 and 20 are due to clear 15 of the 17. If they fall short, or new defects keep arriving at this rate, March 3 slips and May 18 slips with it.

**Budget.** January’s work cost \$1.15 for each \$1.00 budgeted, and more than half of that excess was data migration. The forecast overrun grew from \$13,774 to \$23,025, against \$26,500 of contingency. If the rest of the work costs what January’s did, the overrun would reach about \$37,700, which is about \$11,200 more than the contingency.

#### Decisions needed on February 10

**1. Go-live date. We recommend approving May 18** and resetting the later milestones to match. Holding May 4 would cut the final round of user testing from 19 working days to 9 while serious payment and reserve defects are still open. Larkmoor, our software vendor, supports May 18 and is holding its crew for the May 15-17 changeover. If final testing has not started by March 3, we will bring a new date to the March 10 meeting. The committee will also decide then whether to extend PoolTrack support: \$14,700 for three months, paid by Operations, with notice due March 31.

**2. Change request CR-07, import of member worksheets for renewals, \$9,800. We recommend not approving it now** and bringing it back after go-live. It would cut contingency to \$16,700, less than the forecast overrun, and put the project \$6,325 over the amount authorized. Without it, staff key about 70 worksheets by hand in May and June, about 90 hours, as they do today. That work will overlap go-live. If the committee wants the import for this July’s renewals, it needs \$9,800 from outside the project and approval by February 13.

#### Schedule

| **Milestone**                                 | **Baseline** | **Last report** | **Now**    | **Days late** |
|-----------------------------------------------|--------------|-----------------|------------|---------------|
| Configuration complete                        | Jan 30       | Feb 6           | Feb 20     | 14            |
| System integration test (SIT) complete (done) | Dec 19       | Jan 6           | Jan 6      | 10            |
| Mock load 3 (practice data load) reconciled   | Jan 23       | Jan 28          | Feb 13     | 15            |
| User acceptance test (UAT) cycle 1 complete   | Jan 30       | Jan 30          | Feb 6      | 5             |
| Interfaces complete (base scope)              | Feb 13       | Feb 13          | Feb 27     | 9             |
| UAT cycle 2 complete                          | Mar 13       | Mar 13          | Mar 27     | 10            |
| UAT sign-off                                  | Apr 3        | Apr 3           | Apr 17     | 10            |
| Dress rehearsal complete                      | Apr 17       | Apr 17          | May 1      | 10            |
| Go / no-go decision                           | Apr 22       | Apr 22          | May 6      | 10            |
| **Go-live**                                   | **May 4**    | **May 4**       | **May 18** | **10**        |
| Hypercare (extra support after go-live) ends  | Jun 12       | Jun 12          | Jun 26     | 9             |

Days late are working days against the baseline the committee set on August 20, 2025. In December only the early milestones were late. In January the spare time ran out, and every date from UAT cycle 2 onward moved 9 or 10 days.

The medical bill review feed sets the go-live date. It is 24 working days late, and only one working day separates its February 27 finish from the start of UAT cycle 2. Mock load 3 and the member portal (the last piece of configuration) are also late but finish before March 3. Another two-week slip would put go-live on June 1 and the end of hypercare on July 10, after PoolTrack support ends and after the July 1 renewals.

| (picture: Line chart, August to January. Schedule index falls from 1.00 to 0.94 and cost index from 1.01 to 0.96.) | (picture: Stacked bars of open defects by severity, December 5 to January 30. The total falls from 44 on December 31 to 37 on January 30 while Sev 2 rises from 9 to 17.) |
|------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

Left: both indexes fell in January. Right: orange shows open Sev 2 defects and the top number is the total. The total is falling because minor defects are being closed, while the serious ones build up.

#### Progress and cost trend

| **Cumulative**                    | **Aug**    | **Sep**    | **Oct**    | **Nov**    | **Dec**    | **Jan**   |
|-----------------------------------|------------|------------|------------|------------|------------|-----------|
| Planned value (\$)                | 55,200     | 101,480    | 199,170    | 269,530    | 339,482    | 408,137   |
| Earned value (\$)                 | 55,400     | 99,420     | 193,360    | 264,992    | 329,980    | 383,930   |
| Actual cost (\$)                  | 54,625     | 98,759     | 196,123    | 269,390    | 338,802    | 400,881   |
| Schedule index (SPI)              | 1.00       | 0.98       | 0.97       | 0.98       | 0.97       | 0.94      |
| Cost index (CPI)                  | 1.01       | 1.01       | 0.99       | 0.98       | 0.97       | 0.96      |
| Forecast at completion (\$)       | 495,966    | 504,425    | 515,056    | 523,751    | 528,974    | 544,525   |
| Over (under) budget (\$)          | (7,034)    | (3,375)    | 7,256      | 8,551      | 13,774     | 23,025    |
| Contingency left (\$)             | 45,000     | 40,200     | 40,200     | 32,800     | 32,800     | 26,500    |
| **Contingency less overrun (\$)** | **52,034** | **43,575** | **32,944** | **24,249** | **19,026** | **3,475** |

Planned value is the budget for work due by then; earned value is the budget for work done. SPI is earned over planned: 94 cents of work done for each dollar planned. CPI is earned over actual cost: 96 cents of work for each dollar spent.

January was the weakest month so far: \$53,950 of work done against \$68,655 planned, at a cost of \$62,079. Contingency less overrun fell \$15,551: \$9,251 from the larger overrun and \$6,300 from CR-05, approved January 13.

| **Workstream**                  | **Budget (\$)** | **Planned** | **Earned** | **SPI**  | **CPI**  |
|---------------------------------|-----------------|-------------|------------|----------|----------|
| Project management & governance | 46,000          | 63%         | 63%        | 1.00     | 1.00     |
| Configuration & build           | 186,800         | 100%        | 97%        | 0.97     | 0.99     |
| Data migration                  | 99,400          | 88%         | 82%        | 0.93     | 0.89     |
| Integrations                    | 68,300          | 79%         | 64%        | 0.81     | 0.96     |
| Testing                         | 59,000          | 71%         | 67%        | 0.95     | 0.93     |
| Training & change               | 34,000          | 26%         | 25%        | 0.93     | 1.02     |
| Cutover & hypercare             | 28,000          | 0%          | 0%         | \-       | \-       |
| **Total**                       | **521,500**     | **78%**     | **74%**    | **0.94** | **0.96** |

Data migration accounts for \$10,293 of the \$16,951 spent beyond the value of work done; January took extra passes on reserves and cleanup of old claims. Integrations is furthest behind (0.81) because the Brightwater site was late.

#### Budget

| **Category**                     | **Current budget (\$)** | **Spent to Jan 31 (\$)** | **Spent** |
|----------------------------------|-------------------------|--------------------------|-----------|
| Vendor implementation services   | 227,100                 | 185,371                  | 82%       |
| Data migration contractor        | 75,400                  | 68,063                   | 90%       |
| Integration contractor           | 34,000                  | 23,730                   | 70%       |
| Environment & security           | 10,000                  | 9,825                    | 98%       |
| Internal labor                   | 157,000                 | 111,700                  | 71%       |
| Training & change                | 18,000                  | 2,192                    | 12%       |
| **Subtotal, earned value scope** | **521,500**             | **400,881**              | **77%**   |
| Software subscription, year 1    | 96,000                  | 48,000                   | 50%       |
| Contingency, unallocated         | 26,500                  | \-                       | \-        |
| **Total authorized**             | **644,000**             | **448,881**              | **70%**   |

Forecast total is \$640,525: \$544,525 for the work plus the \$96,000 subscription. That is \$3,475 under the \$644,000 authorized, or \$6,325 over if CR-07 is paid from contingency.

The forecast assumes the remaining work costs the same as the project average to date. At January’s rate the overrun would be about \$37,700 (7.2%), still Yellow but more than the contingency. The data migration contractor has \$7,338 left, about 59 hours, and January used 109; at that pace it runs out in February, before mock load 4. The two extra weeks to May 18 add about \$1,800 of project management at January’s rate, not priced in the forecast.

#### Quality

| **Defects**     | **Open Dec 31** | **Opened in Jan** | **Closed in Jan** | **Open Jan 30** |
|-----------------|-----------------|-------------------|-------------------|-----------------|
| Sev 1, critical | 0               | 1                 | 1                 | 0               |
| Sev 2, high     | 9               | 20                | 12                | 17              |
| Sev 3, medium   | 21              | 20                | 27                | 14              |
| Sev 4, low      | 14              | 11                | 19                | 6               |
| **Total**       | **44**          | **52**            | **59**            | **37**          |

Of the 59 defects closed in January, 46 were Sev 3 or 4. Sev 2 defects arrived faster as user testing went deeper: 6 in the first half of the month, 14 in the second. Of the 17 open, 6 are in payments and reserves and 5 in the bill review feed. The one critical defect, a payment released without supervisor approval, was fixed in two working days.

The fix releases (builds 4.3 and 4.4) leave two of the 17 open. Both need design answers by February 11 (B. Hughes, E. Wheeler): one pays some disability awards past their end date, and one lets a portal user see a sister district’s claims. Only 6 others could then be open on March 3, and no fix release is scheduled after February 20.

UAT cycle 1 has run 157 of 186 test scripts and 138 passed (88%, against 92% in integration testing). Of the rest, 11 are blocked, 7 of them by the bill review feed, and 18 are not yet run. Financials is weakest: 24 of 38 passed.

| **Mock data loads**                  | **Mock 1, Nov 18** | **Mock 2, Dec 10** | **Mock 3, Jan 21** | **Needed at Mock 4** |
|--------------------------------------|--------------------|--------------------|--------------------|----------------------|
| Records in source                    | 474,117            | 477,511            | 601,564            | \-                   |
| Records rejected                     | 31,207 (6.6%)      | 10,969 (2.3%)      | 3,746 (0.6%)       | 0.5% or less         |
| Highest reject rate, any record type | 15.0%              | 5.3%               | 2.1%               | 1.0% or less         |
| Outstanding reserves, variance (\$)  | (412,680)          | (96,425)           | (38,215)           | 0                    |

Data quality improves with each load. The \$38,215 gap in reserves (money set aside for open claims) comes from 31 older injury claims; the February 5 rerun falls after this report’s cutoff. Medical payments are \$1,846 low. Reserve transactions (2.1%) and payees (1.6%) are over the 1.0% limit; both need fixing by March 9 (J. Gardner).

Images: 213,000 of 361,000 converted (59%) against a plan of 79%; the gap grew from 12 points to 20 in January. Finishing by March 6 (J. Gardner) takes 29,600 a week; January weeks ran 27,600 to 33,100. Mock load 4 starts March 9.

#### Top risks and issues

| **Item**                                                            | **Trend (score)**        | **Owner**            | **What we are doing**                                                                                    |
|---------------------------------------------------------------------|--------------------------|----------------------|----------------------------------------------------------------------------------------------------------|
| R-04 / I-08 Brightwater test files late or failing                  | Worse (12 to 16)         | A. Fernandez         | First file failed on 3 of 9 layouts. Weekly call; second file due Feb 9; feed done Feb 27 if it is clean |
| I-10 Sev 2 defects arrive faster than they are fixed                | New                      | E. Taylor (Larkmoor) | Two developers added Jan 26 at no charge. Build 4.3 due Feb 6, build 4.4 due Feb 20                      |
| R-02 / I-09 Converted reserves do not tie                           | Worse (12 to 15)         | J. Gardner           | Gap is smaller, but sign-off moved from Jan 28 to Feb 13. Rerun Feb 5, then Finance reviews totals       |
| R-03 / R-08 Go-live slips past Jun 30 support end or Jul 1 renewals | Worse (5 to 15; 4 to 12) | V. Rios, E. Wheeler  | Extension quoted: decide Mar 10, notice due Mar 31. Renewal print test in UAT cycle 2, from Mar 3        |
| R-07 Contingency does not cover overrun and new changes             | Worse (6 to 12)          | V. Rios              | Forecast reviewed monthly before any change request goes to the committee; next March 10                 |
| R-01 Claims staff stretched by UAT                                  | Mixed (12 to 9)          | B. Hughes            | Claims diary backlog up from 60 to 95. Temp adjuster leaves Mar 27, testing ends Apr 17: cover needed    |

Scores are probability times impact; 25 is the highest. The first two items are the most likely to move May 18.

#### Done in January, planned for February

| **Done in January**                                           | **Planned for February**                                          |
|---------------------------------------------------------------|-------------------------------------------------------------------|
| Integration testing closed (Jan 6)                            | UAT cycle 1 done, build 4.3 installed (B. Hughes, Feb 6)          |
| Brightwater site opened (Jan 14), first file tested (Jan 22)  | Second Brightwater test file (A. Fernandez, Feb 9)                |
| Mock load 3 loaded (Jan 21)                                   | Design answers, two Sev 2 defects (B. Hughes, E. Wheeler, Feb 11) |
| 1998-2006 claims back-load, CR-04, complete (Jan 23)          | Mock load 3 reserves signed off (J. Gardner, F. Ellis, Feb 13)    |
| Reports and loss runs complete (Jan 29)                       | Portal done (E. Wheeler, Feb 20); build 4.4 (E. Taylor, Feb 20)   |
| CR-05 intake form started (Jan 20), on plan                   | CR-05 form, federal Medicare claims file (A. Fernandez, Feb 20)   |
| **Not done:** UAT cycle 1 (was Jan 30, now Feb 6)             | Bill review feed done (A. Fernandez, Feb 27)                      |
| **Not done:** mock load 3 reconciled (was Jan 28, now Feb 13) | Cutover runbook, first full draft (V. Rios, Feb 27)               |

Sources: schedule, risk log and defect export at January 30; ledger through January 31; mock load results; January 30 meeting notes; December report.
