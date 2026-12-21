# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Inbound\_Slab\_Cost\_Model\_2027.xlsx

[Open the file](output/Inbound_Slab_Cost_Model_2027.xlsx) · Excel workbook, 196 KB

**Sheet: Read me**

| 2027 inbound slab cost model - Harwell Steel, Tensaw Works |   |
|---|---|
| What this is | Expected cost of inbound slab for calendar 2027, by month and account, with the reserve shown apart. Built for Operations Finance and for Inbound Logistics to run all year. No macros, no links to other files. |
| Where to look | Forecast: the plan.  Barges: the nomination.  Bridge: 2026 to 2027.  Reserve and risks: the reserve and the big swings.  Backcast: the test against the 2026 ledger.  Sources: where each figure comes from. |
| TO CHANGE SOMETHING | Change only yellow cells. The Forecast sheet moves at once; the last line of the upper table on Checks shows how far you are from the plan as filed. |
| Tonnage | Ships sheet: change metric tons, type 0 for a cancelled ship, or use a blank row for a new one and type its month share. For a quick what-if use "Tonnage change" on Inputs. Bands, tows, barge-days, dock cost and demurrage all follow. |
| Diesel | Inputs, section 2. A month's price sets the next month's surcharge. |
| Contract rates | Inputs, section 3. Type over the source figure, or use the Override column for a rate the workbook calculates. |
| Barges | Inputs, section 1. The notice fixes the number for the year; after 31 December this cell should not change. |
| Dock draft | Inputs, section 2. If dredging slips past 30 June, type 6 in each month that stays at 9-0. |
| When a month closes | Type the actual tons on Inputs and the actual cost on Tracking. Tracking then shows the latest view of the year against the plan as filed and the reserve left. |
| WORKED OUT OUTSIDE EXCEL | Three things depend on ships, barges and the river meeting day by day, which a monthly sheet cannot do: demurrage, supplementary barge-days, and the share of tows and tons caught by high water. They were simulated 10,000 times and the results are on Sim results (red tab). The reserve comes from the … |
| How it works | Each run draws ship arrival dates around the laycans, daily weather, and a past river year. It works ships through one berth in order of arrival, loads barges, sends tows under the contract rules, returns the barges, and settles laytime by charter. Rates of discharge, barge turn times and arrival … |
| How far to trust it | Told only the 2026 ship arrivals, weather and river, it comes within 0.1% of the ledger in total once the insurance credit and demurrage timing are taken out (Backcast). What has no precedent in the logs is the load: the berth will be taken about 78% of the time, against 55% in 2026, counting the … |
| WHEN THE RESULTS STOP BEING GOOD | Any one of these: |
| 1. Program | A new revision moves the year by more than 10 ships down or 6 up, or any month by more than two ships. Checks turns to LOOK. Also if many laycans move between months, even with the same tons. |
| 2. Dates | A ship's date firms up in a different month. Type its share over on Ships; no re-run needed for a ship or two. |
| 3. Turn time | Barge-days per load run outside 5.0 to 5.9 for two months without high water. Such months averaged 5.4 in 2025-26. The forecast averages 5.8 over the year because high water is in it. |
| 4. Demurrage | Ships wait more than five days for the berth on average in a month with no restriction. The forecast average is three days for the year. |
| 5. After the river season | On 1 May. The winter is then known, but May to December still assumes an average start to the summer. |
| 6. Terms | Any change to laytime terms, berth rules, tow size, the high-water rule, or a second berth. |
| 7. The calendar | 31 December 2027. None of it carries into 2028. |
| WHAT TO DO THEN | For turn time or demurrage (3, 4): set the two calibration factors at the foot of Inputs to actual over forecast. That is good for a quarter. |
|   | For the rest (1, 5, 6): have an analyst with Python run slab\_simulation.py, delivered beside this workbook, on updated source files. Put the new program in the same layout, keep the voyage numbers, and paste the output over Sim results at cell A1. All other sheets pick it up. A full run takes about … |
|   | The reserve belongs to Finance and stays as filed. A re-run gives a new figure to propose, not to apply. |
| Colors | Yellow with blue figures: input. Black: formula. Red tab: simulation results, values only. Parentheses and red: negative, or despatch earned. |

**Sheet: Forecast**

| 2027 forecast - inbound slab, vessel arrival at Middle Bay to slab on the Tensaw Works dock |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Service-date basis. Expected cost. Every 2027 figure is a live formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| USD | Jan 27 | Feb 27 | Mar 27 | Apr 27 | May 27 | Jun 27 | Jul 27 | Aug 27 | Sep 27 | Oct 27 | Nov 27 | Dec 27 | Year 2027 | \$ per st | 2026 Jan-Nov ledger \$/st |
| Short tons discharged | 269333 | 272166 | 326479 | 313499 | 359935 | 299687 | 284923 | 285275 | 272846 | 272016 | 242801 | 267117 | 3,466,075.41 |   | 2,339,565.30 |
| 5410 Stevedoring - vessel discharge | 1,588,583.35 | 1,453,365.48 | 1,743,397.88 | 1,674,085.55 | 1,759,609.85 | 1,441,492.59 | 1,752,274.83 | 1,754,443.34 | 1,678,005.64 | 1,672,898.29 | 1,493,223.25 | 1,560,281.56 | 19,571,661.62 | 5.6466 | 5.5795 |
| 5412 Rehandle - grounded slab | 62650 | 117415 | 132991 | 114680 | 62402.8 | 47436.5 | 46289.3 | 46367.8 | 44452.9 | 44237.4 | 45491.9 | 55131.8 | 819546 | 0.2364 | 0.1766 |
| 5415 Wharfage | 401305 | 405527 | 486454 | 467114 | 536303 | 446533 | 424535 | 425060 | 406541 | 421625 | 376341 | 414031 | 5,211,368.35 | 1.5035 | 1.4312 |
| 5420 Towing - base | 378450 | 421571 | 502778 | 475237 | 488533 | 409274 | 366405 | 366362 | 356661 | 349794 | 327916 | 350947 | 4,793,926.52 | 1.3831 | 1.275 |
| 5422 Towing - high-water assist | 11870 | 48657.5 | 55064.9 | 44292.7 | 3206.71 | 0 | 0 | 0 | 0 | 0 | 3532.14 | 5652.43 | 172276 | 0.0497 | 0.0125 |
| 5424 Towing - fuel surcharge | 48441.5 | 53961.1 | 64355.5 | 68434.1 | 70348.7 | 62209.6 | 55693.5 | 52756.1 | 54212.5 | 55967 | 49843.2 | 50536.4 | 686759 | 0.1981 | 0.167 |
| 5430 Barge hire - nominated fleet | 360840 | 325920 | 360840 | 349200 | 360840 | 349200 | 360840 | 360840 | 349200 | 360840 | 349200 | 360840 | 4248600 | 1.2258 | 1.2814 |
| 5432 Barge hire - supplementary barge-days | 33908.4 | 157882 | 253436 | 242642 | 258575 | 169830 | 52579.5 | 26247.3 | 31974.8 | 10534.2 | 3295.3 | 15344 | 1,256,248.30 | 0.3624 | 0.0911 |
| 5440 Demurrage / (despatch) | 102786 | 308655 | 553070 | 734668 | 743533 | 224824 | 75723.5 | 63520.4 | 87695.4 | 67200.1 | 45929.3 | 52642.2 | 3,060,246.63 | 0.8829 | 0.0146 |
| 5450 Mill dock receiving | 606914 | 609474 | 676392 | 662026 | 716439 | 655804 | 637295 | 628445 | 627861 | 614094 | 601742 | 604012 | 7,640,498.36 | 2.2044 | 2.4419 |
| Expected cost (the forecast) | 3,595,748.20 | 3,902,428.15 | 4,828,778.81 | 4,832,378.62 | 4,999,790.49 | 3,806,603.58 | 3,771,635.37 | 3,724,042.62 | 3,636,604.91 | 3,597,189.60 | 3,296,513.07 | 3,469,418.19 | 47,461,131.60 | 13.693 | 12.4709 |
| Reserve, held by Operations Finance - not in the forecast |   |   |   |   |   |   |   |   |   |   |   |   | 1280000 | 0.3693 |   |
| Forecast plus reserve (80th percentile of the year) |   |   |   |   |   |   |   |   |   |   |   |   | 48,741,131.60 | 14.0623 |   |
| The reserve is for the year as a whole; it has no monthly split. It stays as filed unless Finance reopens it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dollars per short ton discharged | Jan 27 | Feb 27 | Mar 27 | Apr 27 | May 27 | Jun 27 | Jul 27 | Aug 27 | Sep 27 | Oct 27 | Nov 27 | Dec 27 | Year 2027 |   |   |
| 5410 Stevedoring - vessel discharge | 5.8982 | 5.34 | 5.34 | 5.34 | 4.8887 | 4.81 | 6.15 | 6.15 | 6.15 | 6.15 | 6.15 | 5.8412 | 5.6466 |   |   |
| 5412 Rehandle - grounded slab | 0.2326 | 0.4314 | 0.4073 | 0.3658 | 0.1734 | 0.1583 | 0.1625 | 0.1625 | 0.1629 | 0.1626 | 0.1874 | 0.2064 | 0.2364 |   |   |
| 5415 Wharfage | 1.49 | 1.49 | 1.49 | 1.49 | 1.49 | 1.49 | 1.49 | 1.49 | 1.49 | 1.55 | 1.55 | 1.55 | 1.5035 |   |   |
| 5420 Towing - base | 1.4051 | 1.549 | 1.54 | 1.5159 | 1.3573 | 1.3657 | 1.286 | 1.2842 | 1.3072 | 1.2859 | 1.3506 | 1.3138 | 1.3831 |   |   |
| 5422 Towing - high-water assist | 0.0441 | 0.1788 | 0.1687 | 0.1413 | 0.0089 | 0 | 0 | 0 | 0 | 0 | 0.0145 | 0.0212 | 0.0497 |   |   |
| 5424 Towing - fuel surcharge | 0.1799 | 0.1983 | 0.1971 | 0.2183 | 0.1954 | 0.2076 | 0.1955 | 0.1849 | 0.1987 | 0.2057 | 0.2053 | 0.1892 | 0.1981 |   |   |
| 5430 Barge hire - nominated fleet | 1.3398 | 1.1975 | 1.1052 | 1.1139 | 1.0025 | 1.1652 | 1.2664 | 1.2649 | 1.2798 | 1.3265 | 1.4382 | 1.3509 | 1.2258 |   |   |
| 5432 Barge hire - supplementary barge-days | 0.1259 | 0.5801 | 0.7763 | 0.774 | 0.7184 | 0.5667 | 0.1845 | 0.092 | 0.1172 | 0.0387 | 0.0136 | 0.0574 | 0.3624 |   |   |
| 5440 Demurrage / (despatch) | 0.3816 | 1.1341 | 1.694 | 2.3434 | 2.0657 | 0.7502 | 0.2658 | 0.2227 | 0.3214 | 0.247 | 0.1892 | 0.1971 | 0.8829 |   |   |
| 5450 Mill dock receiving | 2.2534 | 2.2393 | 2.0718 | 2.1117 | 1.9905 | 2.1883 | 2.2367 | 2.2029 | 2.3012 | 2.2576 | 2.4783 | 2.2612 | 2.2044 |   |   |
| Expected cost per short ton | 13.3506 | 14.3384 | 14.7905 | 15.4143 | 13.8908 | 12.7019 | 13.2374 | 13.0542 | 13.3284 | 13.2242 | 13.577 | 12.9884 | 13.693 |   |   |
| Against the figure Finance is carrying |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Carried by Finance, \$ per short ton |   |   |   |   |   |   |   |   |   |   |   |   | 12.84 |   | J. Wallace, 8 Dec 2026 |
| Carried by Finance on these tons, USD |   |   |   |   |   |   |   |   |   |   |   |   | 44,504,408.33 |   |   |
| Forecast above / (below) carried figure, USD |   |   |   |   |   |   |   |   |   |   |   |   | 2,956,723.28 | 0.853 |   |
| The \$45 million Finance quotes is \$12.84 on all 3,504,000 st loaded under revision 4; a net 38,000 st of that is discharged in January 2028. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quantities behind the forecast |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Barges nominated |   |   |   |   |   |   |   |   |   |   |   |   | 30 |   |   |
| Tows | 31.1558 | 34.7058 | 41.3911 | 39.1238 | 40.2184 | 33.6934 | 30.1642 | 30.1607 | 29.3621 | 28.7967 | 26.9956 | 28.8917 | 394.659 |   |   |
| Supplementary barge-days | 54.691 | 254.648 | 408.768 | 391.358 | 417.056 | 273.919 | 84.8056 | 42.3344 | 51.5723 | 16.9906 | 5.315 | 24.7483 | 2026.21 |   |   |
| Average barges in use | 30.9066 | 39.0752 | 43.1861 | 43.0453 | 43.4534 | 39.0059 | 31.9563 | 30.3817 | 30.8708 | 28.9232 | 28.2729 | 28.9007 | 34.7915 |   |   |
| Short tons rehandled | 19276.9 | 36127.7 | 40920.2 | 35286.1 | 19200.9 | 14595.9 | 13859.1 | 13882.6 | 13309.2 | 13244.7 | 13620.3 | 16506.5 | 249830 |   |   |
| Short tons unloaded at the Mill Dock | 261870 | 264184 | 324679 | 311691 | 360881 | 306067 | 289335 | 281334 | 280806 | 268361 | 257194 | 259246 | 3,465,647.06 |   |   |
| Restricted river days | 4.0358 | 12.7006 | 12.9773 | 10.6228 | 0.8527 | 0 | 0 | 0 | 0 | 0 | 1.5195 | 2.3876 | 45.0963 |   |   |
| 2026 budget \$/st: GL\_Inbound\_Slab\_2025-2026.xlsx, sheet "2026 budget", column B. The budget was 2025 cost per ton plus 2.5%, including a one-time \$386,400 crane rail job in 5450. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026 ledger \$/st is as booked: it includes a one-time \$187,500 insurance credit in 5450 and books demurrage when settled. See Backcast. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Inputs**

| Inputs - change the yellow cells only |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue on yellow = input. Black = formula. Anything typed in an "Override" cell replaces the calculated rate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. The barge decision |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Barges nominated for calendar 2027 |   | 30 | 24, 30, 36 ... 60. Fixed for the year once the notice is given (Amendment 3). |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. By month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Unit | Dec 26 | Jan 27 | Feb 27 | Mar 27 | Apr 27 | May 27 | Jun 27 | Jul 27 | Aug 27 | Sep 27 | Oct 27 | Nov 27 | Dec 27 | Source / how to use |
| Tonnage change (+/-) on top of the Ships sheet | short tons |   |   |   |   |   |   |   |   |   |   |   |   |   | Leave blank for revision 4. Use for a quick what-if; use the Ships sheet for a real program change. |
| Actual short tons discharged (type when the month closes) | short tons |   |   |   |   |   |   |   |   |   |   |   |   |   | Terminal daily log, tons to barge plus tons grounded. Replaces the forecast tons for that month. |
| Diesel, EIA No. 2 retail, Gulf Coast (PADD 3) | \$/gal | 3.52 | 3.5 | 3.54 | 3.6 | 3.64 | 3.66 | 3.65 | 3.63 | 3.66 | 3.7 | 3.68 | 3.62 | 3.55 | Planning\_Assumptions\_2027.xlsx, Diesel, rows 28-40. Each month's price sets the NEXT month's surcharge (Towing Art. 5.2). |
| Inches of draft given up at the Mill Dock | inches | 0 | 6 | 6 | 6 | 6 | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | R. Lynch, 9 Dec: 9-0 limit from 1 Jan, 9-6 again from 1 Jul. If dredging slips, type 6 in the extra months. |
| Days in month | days | 31 | 31 | 28 | 31 | 30 | 31 | 30 | 31 | 31 | 30 | 31 | 30 | 31 | Calendar |
| 3. Rates |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rate | Unit | Calculated | Override | Used | Source |   |   |   |   |   |   |   |   |   |   |
| Terminal (contract TS-0417) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Discharge, first 1,500,000 st, Jul 2026 - Jun 2027 | \$/st | 5.98 |   | 5.98 | Stevedoring\_Agreement\_TS-0417.pdf, Art. 2.1 |   |   |   |   |   |   |   |   |   |   |
| Discharge, next 1,000,000 st | \$/st | 5.34 |   | 5.34 | TS-0417, Art. 2.1 |   |   |   |   |   |   |   |   |   |   |
| Discharge, over 2,500,000 st | \$/st | 4.81 |   | 4.81 | TS-0417, Art. 2.1 |   |   |   |   |   |   |   |   |   |   |
| Band limit 1 | st per contract year | 1500000 |   | 1500000 | TS-0417, Art. 2.1. Contract year runs 1 July to 30 June; bands are not escalated (Art. 4.2). |   |   |   |   |   |   |   |   |   |   |
| Band limit 2 | st per contract year | 2500000 |   | 2500000 | TS-0417, Art. 2.1 |   |   |   |   |   |   |   |   |   |   |
| Short tons discharged July - November 2026 | st | 1,009,945.40 |   | 1,009,945.40 | Terminal\_Daily\_Log\_2025-2026.csv; equals the tons billed in GL 5410, periods 2026-07 to 2026-11 |   |   |   |   |   |   |   |   |   |   |
| CPI-U change, May 2026 to May 2027 | % | 0.029 |   | 0.029 | Planning\_Assumptions\_2027.xlsx, Indices, row 10 |   |   |   |   |   |   |   |   |   |   |
| Adjustment after the 2.0% floor and 4.5% cap | % | 0.029 |   | 0.029 | TS-0417, Art. 4.1 |   |   |   |   |   |   |   |   |   |   |
| Discharge from 1 July 2027, first band | \$/st | 6.15 |   | 6.15 | TS-0417, Art. 4.1: 1 July 2026 rate x (1 + CPI), rounded to the cent |   |   |   |   |   |   |   |   |   |   |
| Discharge from 1 July 2027, second band | \$/st | 5.49 |   | 5.49 | TS-0417, Art. 4.1: 1 July 2026 rate x (1 + CPI), rounded to the cent |   |   |   |   |   |   |   |   |   |   |
| Discharge from 1 July 2027, third band | \$/st | 4.95 |   | 4.95 | TS-0417, Art. 4.1: 1 July 2026 rate x (1 + CPI), rounded to the cent |   |   |   |   |   |   |   |   |   |   |
| Rehandle, January - June 2027 | \$/st | 3.25 |   | 3.25 | TS-0417, Art. 3.1 |   |   |   |   |   |   |   |   |   |   |
| Rehandle from 1 July 2027 | \$/st | 3.34 |   | 3.34 | TS-0417, Art. 4.1 |   |   |   |   |   |   |   |   |   |   |
| Wharfage, January - September 2027 | \$/st | 1.49 |   | 1.49 | TS-0417, Art. 5.1, tariff effective 1 October 2026 |   |   |   |   |   |   |   |   |   |   |
| Wharfage, October - December 2027 | \$/st | 1.55 |   | 1.55 | TS-0417, Art. 5.1, tariff effective 1 October 2027 |   |   |   |   |   |   |   |   |   |   |
| Barges and towing (agreement HS-MTA-2209) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tow Rate 2026 | \$/tow | 11790 |   | 11790 | Barge\_Towing\_Agreement\_HS-MTA-2209.pdf, Schedule A. See Sources for a question on this figure. |   |   |   |   |   |   |   |   |   |   |
| Assist Charge 2026 | \$/tow | 3250 |   | 3250 | HS-MTA-2209, Schedule A |   |   |   |   |   |   |   |   |   |   |
| ECI, transportation and warehousing, Sep 2025 | index | 164.2 |   | 164.2 | Planning\_Assumptions\_2027.xlsx, Indices, row 5 |   |   |   |   |   |   |   |   |   |   |
| ECI, transportation and warehousing, Sep 2026 | index | 169.9 |   | 169.9 | Planning\_Assumptions\_2027.xlsx, Indices, row 6 |   |   |   |   |   |   |   |   |   |   |
| PPI, inland water freight, Sep 2025 | index | 148.6 |   | 148.6 | Planning\_Assumptions\_2027.xlsx, Indices, row 8 |   |   |   |   |   |   |   |   |   |   |
| PPI, inland water freight, Sep 2026 | index | 152.1 |   | 152.1 | Planning\_Assumptions\_2027.xlsx, Indices, row 9 |   |   |   |   |   |   |   |   |   |   |
| Adjustment factor 1 January 2027 | factor | 1.0302 |   | 1.0302 | HS-MTA-2209, Art. 6.1 |   |   |   |   |   |   |   |   |   |   |
| Tow Rate 2027 | \$/tow | 12147 |   | 12147 | HS-MTA-2209, Art. 6.1, rounded to the dollar |   |   |   |   |   |   |   |   |   |   |
| Assist Charge 2027 | \$/tow | 3348 |   | 3348 | HS-MTA-2209, Art. 6.1 |   |   |   |   |   |   |   |   |   |   |
| Nominated Fleet, per barge per day | \$/day | 388 |   | 388 | HS-MTA-2209, Amendment 3(a). Not indexed. |   |   |   |   |   |   |   |   |   |   |
| Supplementary, per barge-day | \$/day | 620 |   | 620 | HS-MTA-2209, Amendment 3(a). Not indexed. |   |   |   |   |   |   |   |   |   |   |
| Fuel surcharge starts above | \$/gal | 2.7 |   | 2.7 | HS-MTA-2209, Art. 5.1 |   |   |   |   |   |   |   |   |   |   |
| Fuel surcharge step | \$/gal | 0.05 |   | 0.05 | HS-MTA-2209, Art. 5.1 - each FULL five cents |   |   |   |   |   |   |   |   |   |   |
| Surcharge per step, on the Tow Rate only | % | 0.008 |   | 0.008 | HS-MTA-2209, Art. 5.1 |   |   |   |   |   |   |   |   |   |   |
| Ship waiting time (charter recaps). Laytime terms are inside the simulation; only the daily rates are live here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Demurrage, Aroeira, 2027 laycans (despatch at half) | \$/day | 24500 |   | 24500 | Slab\_Charter\_Recaps.docx, COA-AR-19-27 |   |   |   |   |   |   |   |   |   |   |
| Demurrage, Panuco, 2027 laycans (free despatch) | \$/day | 19500 |   | 19500 | Slab\_Charter\_Recaps.docx, COA-PN-07-27 |   |   |   |   |   |   |   |   |   |   |
| Demurrage, Kestrel, 2027 laycans (despatch at half) | \$/day | 27500 |   | 27500 | Slab\_Charter\_Recaps.docx, CFR-KM-27 |   |   |   |   |   |   |   |   |   |   |
| Mill dock receiving |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Labor and supplies escalator, 1 January 2026 | % | 0.03 |   | 0.03 | Planning\_Assumptions\_2027.xlsx, Indices, row 11 |   |   |   |   |   |   |   |   |   |   |
| Labor and supplies escalator, 1 January 2027 | % | 0.03 |   | 0.03 | Planning\_Assumptions\_2027.xlsx, Indices, row 12 |   |   |   |   |   |   |   |   |   |   |
| Fixed cost of the dock per month, 2027 | \$/month | 317237 |   | 317237 | Fitted on 23 months of ledger and trip log, Dock cost fit sheet, then escalated |   |   |   |   |   |   |   |   |   |   |
| Cost per short ton unloaded, 2027 | \$/st | 1.1062 |   | 1.1062 | Fitted on 23 months of ledger and trip log, Dock cost fit sheet, then escalated |   |   |   |   |   |   |   |   |   |   |
| Physical |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Short tons per metric ton | st/mt | 1.1023 |   | 1.1023 | TS-0417, Art. 6.2 |   |   |   |   |   |   |   |   |   |   |
| Average full barge at 9 ft 6 in | st | 1654.69 |   | 1654.69 | Barge\_Trip\_Log\_2025-2026.csv, average of the 2,841 loads over 1,550 st |   |   |   |   |   |   |   |   |   |   |
| Short tons per inch of draft | st/inch | 17.745 |   | 17.745 | HS-MTA-2209, Schedule B: 195 ft x 35 ft, fresh water at 62.4 lb per cubic foot. Full rectangle used; the raked end makes the true figure slightly smaller. |   |   |   |   |   |   |   |   |   |   |
| Calibration (1.00 = as simulated). Use these when actuals drift; see Read me. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Barge-days factor | factor | 1 |   | 1 | Set to (actual barge-days per load) / (forecast barge-days per load) |   |   |   |   |   |   |   |   |   |   |
| Demurrage factor | factor | 1 |   | 1 | Set to (actual demurrage by completion month) / (forecast), judged over at least three months |   |   |   |   |   |   |   |   |   |   |

**Sheet: Ships**

| Vessel program, revision 4 (9 Dec 2026), and the month each cargo is expected to be discharged |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change metric tons, set a cancelled ship to 0, or add ships in the blank rows. Type over a share when a date firms up (for example 100% in one month). Shares come from Sim results section 10. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Voyage | Supplier | Charter | Laycan opens | Laycan closes | Metric tons | Dec 26 | Jan 27 | Feb 27 | Mar 27 | Apr 27 | May 27 | Jun 27 | Jul 27 | Aug 27 | Sep 27 |
| TW26-041 | Aroeira Siderurgica S.A. | COA-AR-19 | 2026-11-23 | 2026-12-03 | 57145 | 0.998 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW26-042 | Aroeira Siderurgica S.A. | COA-AR-19 | 2026-12-03 | 2026-12-13 | 57200 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW26-043 | Kestrel Metals Trading | CFR-KM | 2026-12-10 | 2026-12-20 | 52400 | 0.9991 | 0.0009 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW26-044 | Aroeira Siderurgica S.A. | COA-AR-19 | 2026-12-17 | 2026-12-27 | 55800 | 0.9503 | 0.0497 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW26-045 | Acerera Panuco S.A. de C.V. | COA-PN-07 | 2026-12-26 | 2027-01-05 | 36700 | 0.3228 | 0.6772 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW27-001 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-01-02 | 2027-01-12 | 58800 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW27-002 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-01-07 | 2027-01-17 | 56300 | 0 | 0.9986 | 0.0014 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW27-003 | Acerera Panuco S.A. de C.V. | COA-PN-07-27 | 2027-01-12 | 2027-01-22 | 38300 | 0 | 0.9932 | 0.0068 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW27-004 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-01-17 | 2027-01-27 | 55700 | 0 | 0.9324 | 0.0676 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW27-005 | Kestrel Metals Trading | CFR-KM-27 | 2027-01-22 | 2027-02-01 | 51600 | 0 | 0.1882 | 0.8118 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW27-006 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-01-28 | 2027-02-07 | 55400 | 0 | 0.0353 | 0.9644 | 0.0003 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW27-007 | Acerera Panuco S.A. de C.V. | COA-PN-07-27 | 2027-02-02 | 2027-02-12 | 38400 | 0 | 0 | 0.9978 | 0.0022 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW27-008 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-02-07 | 2027-02-17 | 57200 | 0 | 0 | 0.9733 | 0.0267 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW27-009 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-02-13 | 2027-02-23 | 56600 | 0 | 0 | 0.8114 | 0.1886 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW27-010 | Kestrel Metals Trading | CFR-KM-27 | 2027-02-19 | 2027-03-01 | 53400 | 0 | 0 | 0.0994 | 0.9006 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW27-011 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-02-24 | 2027-03-06 | 54900 | 0 | 0 | 0.0411 | 0.9587 | 0.0002 | 0 | 0 | 0 | 0 | 0 |
| TW27-012 | Acerera Panuco S.A. de C.V. | COA-PN-07-27 | 2027-03-02 | 2027-03-12 | 39400 | 0 | 0 | 0 | 0.9923 | 0.0077 | 0 | 0 | 0 | 0 | 0 |
| TW27-013 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-03-07 | 2027-03-17 | 55500 | 0 | 0 | 0 | 0.9503 | 0.0497 | 0 | 0 | 0 | 0 | 0 |
| TW27-014 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-03-12 | 2027-03-22 | 56400 | 0 | 0 | 0 | 0.8309 | 0.1691 | 0 | 0 | 0 | 0 | 0 |
| TW27-015 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-03-17 | 2027-03-27 | 55600 | 0 | 0 | 0 | 0.6155 | 0.3845 | 0 | 0 | 0 | 0 | 0 |
| TW27-016 | Acerera Panuco S.A. de C.V. | COA-PN-07-27 | 2027-03-22 | 2027-04-01 | 38000 | 0 | 0 | 0 | 0.2572 | 0.7428 | 0 | 0 | 0 | 0 | 0 |
| TW27-017 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-03-28 | 2027-04-07 | 56300 | 0 | 0 | 0 | 0.008 | 0.991 | 0.001 | 0 | 0 | 0 | 0 |
| TW27-018 | Kestrel Metals Trading | CFR-KM-27 | 2027-04-02 | 2027-04-12 | 53200 | 0 | 0 | 0 | 0 | 0.9618 | 0.0382 | 0 | 0 | 0 | 0 |
| TW27-019 | Acerera Panuco S.A. de C.V. | COA-PN-07-27 | 2027-04-07 | 2027-04-17 | 40300 | 0 | 0 | 0 | 0 | 0.9196 | 0.0804 | 0 | 0 | 0 | 0 |
| TW27-020 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-04-12 | 2027-04-22 | 55500 | 0 | 0 | 0 | 0 | 0.7649 | 0.2351 | 0 | 0 | 0 | 0 |
| TW27-021 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-04-17 | 2027-04-27 | 56800 | 0 | 0 | 0 | 0 | 0.5143 | 0.4857 | 0 | 0 | 0 | 0 |
| TW27-022 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-04-22 | 2027-05-02 | 54800 | 0 | 0 | 0 | 0 | 0.1132 | 0.8868 | 0 | 0 | 0 | 0 |
| TW27-023 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-04-27 | 2027-05-07 | 56800 | 0 | 0 | 0 | 0 | 0.0053 | 0.9947 | 0 | 0 | 0 | 0 |
| TW27-024 | Acerera Panuco S.A. de C.V. | COA-PN-07-27 | 2027-05-02 | 2027-05-12 | 38700 | 0 | 0 | 0 | 0 | 0 | 0.9998 | 0.0002 | 0 | 0 | 0 |
| TW27-025 | Kestrel Metals Trading | CFR-KM-27 | 2027-05-08 | 2027-05-18 | 54400 | 0 | 0 | 0 | 0 | 0 | 0.9686 | 0.0314 | 0 | 0 | 0 |
| TW27-026 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-05-14 | 2027-05-24 | 59200 | 0 | 0 | 0 | 0 | 0 | 0.8809 | 0.1191 | 0 | 0 | 0 |
| TW27-027 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-05-21 | 2027-05-31 | 59000 | 0 | 0 | 0 | 0 | 0 | 0.4954 | 0.5046 | 0 | 0 | 0 |
| TW27-028 | Acerera Panuco S.A. de C.V. | COA-PN-07-27 | 2027-05-27 | 2027-06-06 | 38700 | 0 | 0 | 0 | 0 | 0 | 0.07 | 0.93 | 0 | 0 | 0 |
| TW27-029 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-06-02 | 2027-06-12 | 57700 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| TW27-030 | Kestrel Metals Trading | CFR-KM-27 | 2027-06-08 | 2027-06-18 | 51900 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9982 | 0.0018 | 0 | 0 |
| TW27-031 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-06-14 | 2027-06-24 | 59200 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9642 | 0.0358 | 0 | 0 |
| TW27-032 | Acerera Panuco S.A. de C.V. | COA-PN-07-27 | 2027-06-20 | 2027-06-30 | 38200 | 0 | 0 | 0 | 0 | 0 | 0 | 0.7105 | 0.2895 | 0 | 0 |
| TW27-033 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-06-26 | 2027-07-06 | 55100 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0657 | 0.9343 | 0 | 0 |
| TW27-034 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-07-02 | 2027-07-12 | 56800 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| TW27-035 | Kestrel Metals Trading | CFR-KM-27 | 2027-07-08 | 2027-07-18 | 54700 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9997 | 0.0003 | 0 |
| TW27-036 | Acerera Panuco S.A. de C.V. | COA-PN-07-27 | 2027-07-14 | 2027-07-24 | 39100 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9853 | 0.0147 | 0 |
| TW27-037 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-07-21 | 2027-07-31 | 59200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.6809 | 0.3191 | 0 |
| TW27-038 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-07-27 | 2027-08-06 | 58800 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0578 | 0.9422 | 0 |
| TW27-039 | Acerera Panuco S.A. de C.V. | COA-PN-07-27 | 2027-08-02 | 2027-08-12 | 38800 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| TW27-040 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-08-08 | 2027-08-18 | 54800 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9984 | 0.0016 |
| TW27-041 | Kestrel Metals Trading | CFR-KM-27 | 2027-08-14 | 2027-08-24 | 54700 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.958 | 0.042 |
| TW27-042 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-08-21 | 2027-08-31 | 56000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.6297 | 0.3703 |
| TW27-043 | Acerera Panuco S.A. de C.V. | COA-PN-07-27 | 2027-08-27 | 2027-09-06 | 37400 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0734 | 0.9266 |
| TW27-044 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-09-02 | 2027-09-12 | 54900 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| TW27-045 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-09-08 | 2027-09-18 | 54900 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9989 |
| TW27-046 | Acerera Panuco S.A. de C.V. | COA-PN-07-27 | 2027-09-14 | 2027-09-24 | 38200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.9831 |
| TW27-047 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-09-20 | 2027-09-30 | 57200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.7421 |
| TW27-048 | Kestrel Metals Trading | CFR-KM-27 | 2027-09-26 | 2027-10-06 | 50600 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW27-049 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-10-02 | 2027-10-12 | 55400 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW27-050 | Aroeira Siderurgica S.A. | COA-AR-19-27 | 2027-10-08 | 2027-10-18 | 56100 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW27-051 | Acerera Panuco S.A. de C.V. | COA-PN-07-27 | 2027-10-14 | 2027-10-24 | 37800 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TW27-052 | Kestrel Metals Trading | CFR-KM-27 | 2027-10-21 | 2027-10-31 | 51200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (22 more rows and more columns in the original file)

**Sheet: Barges**

| Barge nomination for 2027 - due to Gulf Tensaw by 5:00 p.m., 31 December 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Nominated barges are paid every day of the year at \$388, used or not. Days over the nomination are billed month by month at \$620, and unused days are never credited. |   |   |   |   |   |   |   |   |
| Barges nominated | 24 | 30 | 36 | 42 | 48 | 54 | 60 |   |
| 5430 Nominated fleet, USD | 3398880 | 4248600 | 5098320 | 5948040 | 6797760 | 7647480 | 8497200 |   |
| 5432 Supplementary, expected USD | 2,445,008.95 | 1,256,248.30 | 589853 | 216772 | 51335.1 | 18910.8 | 6369.3 |   |
| Total expected hire, USD | 5,843,888.95 | 5,504,848.30 | 5,688,173.30 | 6,164,811.57 | 6,849,095.10 | 7,666,390.75 | 8,503,569.30 |   |
| More than the cheapest choice, USD | 339041 | 0 | 183325 | 659963 | 1,344,246.79 | 2,161,542.45 | 2,998,721.00 |   |
| Supplementary barge-days, expected | 3943.56 | 2026.21 | 951.376 | 349.632 | 82.7985 | 30.5012 | 10.2731 |   |
| Cost per short ton of the whole operation | 13.7909 | 13.693 | 13.7459 | 13.8835 | 14.0809 | 14.3167 | 14.5582 |   |
| Cheapest choice on current inputs | 30 |   |   |   |   |   |   |   |
| Number the forecast is built on (Inputs) | 30 | The forecast uses the cheapest number |   |   |   |   |   |   |
| One more block of six costs, USD a year | 849720 |   |   |   |   |   |   |   |
| It pays only if it removes this many supplementary barge-days | 1370.52 |   |   |   |   |   |   |   |
| Going from 30 to 36 removes | 1074.83 |   |   |   |   |   |   |   |
| Going from 24 to 30 removes | 1917.36 |   |   |   |   |   |   |   |
| Supplementary barge-days by month, expected | 24 | 30 | 36 | 42 | 48 | 54 | 60 |   |
| Jan 27 | 214.696 | 54.691 | 2.8464 | 0 | 0 | 0 | 0 |   |
| Feb 27 | 422.106 | 254.648 | 99.4983 | 10.7781 | 0 | 0 | 0 |   |
| Mar 27 | 594.768 | 408.768 | 224.874 | 69.8158 | 2.4639 | 0 | 0 |   |
| Apr 27 | 571.358 | 391.358 | 216.772 | 77.8461 | 4.1485 | 0 | 0 |   |
| May 27 | 603.056 | 417.056 | 235.315 | 91.6602 | 17.986 | 1.7114 | 0 |   |
| Jun 27 | 450.178 | 273.919 | 143.219 | 88.2025 | 53.5172 | 27.0946 | 10.2731 |   |
| Jul 27 | 246.645 | 84.8056 | 25.4716 | 11.3288 | 4.6829 | 1.6951 | 0 |   |
| Aug 27 | 198.563 | 42.3344 | 0.2718 | 0 | 0 | 0 | 0 |   |
| Sep 27 | 206.214 | 51.5723 | 2.2519 | 0 | 0 | 0 | 0 |   |
| Oct 27 | 152.708 | 16.9906 | 0 | 0 | 0 | 0 | 0 |   |
| Nov 27 | 129.687 | 5.315 | 0 | 0 | 0 | 0 | 0 |   |
| Dec 27 | 153.584 | 24.7483 | 0.8553 | 0 | 0 | 0 | 0 |   |
| Does the answer hold if the year is different? Total hire, USD (simulated, values only) |   |   |   |   |   |   |   |   |
| If the year brings | 24 | 30 | 36 | 42 | 48 | 54 | 60 | Cheapest |
| 50 ships | 4,510,912.02 | 4,687,637.44 | 5,242,373.29 | 5,980,404.07 | 6,798,978.96 | 7647480 | 8497200 | 24 |
| 53 ships | 4,707,523.20 | 4,784,372.37 | 5,284,703.20 | 5,992,054.51 | 6,799,672.32 | 7647480 | 8497200 | 24 |
| 56 ships | 5,031,898.19 | 4,974,786.55 | 5,394,738.24 | 6,032,110.09 | 6,804,693.19 | 7,647,939.37 | 8497200 | 30 |
| 59 ships | 5,444,179.48 | 5,208,056.16 | 5,486,016.05 | 6,062,128.39 | 6,808,390.79 | 7,648,305.52 | 8,497,231.12 | 30 |
| 62 ships | 5,844,001.66 | 5,505,041.47 | 5,688,199.03 | 6,164,817.07 | 6,849,151.15 | 7,666,493.63 | 8,503,900.84 | 30 |
| 65 ships | 6,406,334.85 | 5,990,203.90 | 6,018,595.69 | 6,367,299.01 | 6,948,529.20 | 7,715,344.98 | 8,525,177.21 | 30 |
| 68 ships | 7,039,146.57 | 6,565,937.35 | 6,432,737.52 | 6,643,046.52 | 7,108,898.75 | 7,799,015.01 | 8,564,387.37 | 36 |
| 62 ships, dock at 9-0 all year | 6,045,250.21 | 5,625,375.18 | 5,694,659.38 | 6,160,713.40 | 6,847,361.56 | 7,665,782.11 | 8,503,720.20 | 30 |
| Spread at 62 ships, USD | 24 | 30 | 36 | 42 | 48 | 54 | 60 |   |
| 10th percentile | 5,511,223.32 | 5,173,092.93 | 5,394,116.87 | 5,981,811.06 | 6797760 | 7647480 | 8497200 |   |
| 50th percentile | 5,711,782.14 | 5,376,059.70 | 5,577,513.94 | 6,076,724.62 | 6797760 | 7647480 | 8497200 |   |
| 90th percentile | 6,524,086.81 | 6,166,736.35 | 6,243,739.80 | 6,538,466.06 | 6,989,803.78 | 7,697,907.25 | 8497200 |   |
| Share of simulated years in which this number is cheaper than 30 | 0 | 0 | 0.018 | 0 | 0 | 0 | 0 |   |

**Sheet: Bridge**

| What moves the cost per short ton from 2026 to 2027 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every step keeps the steps before it. Dollars are the \$/st times 2027 tons. Columns E and F use the simulated cases in Sim results, section 7; the rest is live. |   |   |   |   |   |   |
| \$ per short ton | Ledger Jan-Nov 2026 | One-time credit and timing out | At 2027 prices | 2027 ships, 2026 river, full draft | Average river | 9-0 draft limit: the forecast |
| 5410 Stevedoring - vessel discharge | 5.5795 | 5.5795 | 5.7458 | 5.6456 | 5.6466 | 5.6466 |
| 5412 Rehandle - grounded slab | 0.1766 | 0.1766 | 0.1819 | 0.1855 | 0.2363 | 0.2364 |
| 5415 Wharfage | 1.4312 | 1.4312 | 1.4996 | 1.5034 | 1.5035 | 1.5035 |
| 5420 Towing - base | 1.275 | 1.275 | 1.3136 | 1.3013 | 1.3361 | 1.3831 |
| 5422 Towing - high-water assist | 0.0125 | 0.0125 | 0.0129 | 0.0146 | 0.0468 | 0.0497 |
| 5424 Towing - fuel surcharge | 0.167 | 0.167 | 0.1882 | 0.1867 | 0.1917 | 0.1981 |
| 5430 Barge hire - nominated fleet | 1.2814 | 1.2814 | 1.3294 | 1.2258 | 1.2258 | 1.2258 |
| 5432 Barge hire - supplementary barge-days | 0.0911 | 0.0911 | 0.0944 | 0.1974 | 0.2911 | 0.3624 |
| 5440 Demurrage / (despatch) | 0.0146 | 0.0661 | 0.0754 | 0.4003 | 0.8834 | 0.8829 |
| 5450 Mill dock receiving | 2.4419 | 2.5221 | 2.5977 | 2.2041 | 2.2044 | 2.2044 |
| Total | 12.4709 | 12.6025 | 13.0389 | 12.8649 | 13.5657 | 13.693 |
| The pieces |   |   |   |   |   |   |
| Piece | \$ per st | USD on 2027 tons | What it is |   |   |   |
| 2026 ledger, January to November | 12.4709 | 43,224,941.59 | As booked: \$29.18 million over 2.34 million short tons |   |   |   |
| 1. Insurance credit that will not repeat | 0.0801 | 277782 | \$187,500 credited to dock receiving in September 2026 |   |   |   |
| 2. 2026 demurrage not yet in the ledger | 0.0515 | 178447 | Statements on ten 2026 ships still open, and 2025 despatch booked in 2026 |   |   |   |
| 3. Contract rates, wages and diesel | 0.4364 | 1,512,600.15 | 2027 rates on 2026 work |   |   |   |
| 4. Fixed cost spread over more tons; cheaper tonnage bands; fuller tows | -0.499 | -1,729,540.32 | 3.47 million tons against about 2.55 million in 2026 at a full-year rate |   |   |   |
| 5. More ships waiting for one berth | 0.325 | 1,126,331.35 | 62 ships against about 45, with the river as kind as in 2026 |   |   |   |
| 6. An average river instead of the driest in eleven years | 0.7009 | 2,429,205.25 | About 45 restricted days instead of 12: slower discharge, longer queues, more rehandle, assists and barge-days |   |   |   |
| 7. Dock draft limit, January to June | 0.1273 | 441364 | Six inches less draft is about 106 tons less in every barge: more barges and more tows |   |   |   |
| 2027 forecast | 13.693 | 47,461,131.60 |   |   |   |   |
| Check: pieces add up | 0 |   |   |   |   |   |
| Finance carried figure | 12.84 | 44,504,408.33 | Ledger plus 3 percent |   |   |   |
| Forecast above carried figure | 0.853 | 2,956,723.28 |   |   |   |   |
| Forecast with the 2026 river and no draft limit | 12.8649 | 44,590,561.91 | In effect what the carried figure assumes |   |   |   |

**Sheet: Reserve and risks**

| Reserve, and what could push the year well off the forecast |   |   |   |   |   |
|---|---|---|---|---|---|
| The reserve |   |   |   |   |   |
| Average of the simulated years, USD | 47,454,911.99 |   |   |   | 10,000 simulated years at plan prices with diesel allowed to wander as it did in 2025-26 |
| 80th percentile of the simulated years, USD | 48,735,783.43 |   |   |   |   |
| Difference, USD | 1,280,871.43 |   |   |   | Sampling error on this figure is about \$60,000 either way |
| Reserve: 80th percentile less expected, rounded to \$10,000 | 1280000 |   |   |   | J. Wallace, 8 Dec 2026: "the 80th percentile of the year's total cost less the expected total" |
| Half of all simulated years cost less than, USD | 46,417,011.68 |   |   |   |   |
| One year in ten costs more than, USD | 52,581,491.31 |   |   |   |   |
| One year in ten costs less than, USD | 45,036,145.19 |   |   |   |   |
| Share of simulated years above the average | 0.3076 |   |   |   | Most years finish under the forecast. A few bad river years pull the average up. |
| In the spread: river, weather, ship arrival dates, barge turn times, dock cost error, diesel. Not in it: changes to the vessel program, a berth outage, late dredging, CPI. Those are priced below. |   |   |   |   |   |
| What could push the year off the forecast |   |   |   |   |   |
| Event | Change, USD | \$ per st | New total, USD | Against reserve | Basis |
| River |   |   |   |   |   |
| Winter like 2020 (85 restricted days January to April) | 7,028,048.98 | 2.0277 | 54,489,180.58 | over it | Sim results, section 6. 76% of it is ship waiting time. |
| Winter like 2019 (81 days) | 5,020,228.64 | 1.4484 | 52,481,360.24 | over it | Sim results, section 6 |
| Winter like 2021 (58 days) | 1,424,162.66 | 0.4109 | 48,885,294.26 | over it | Sim results, section 6 |
| Winter like 2026 again (12 days, the driest of eleven) | -2,511,973.38 | -0.7247 | 44,949,158.22 | saving | Sim results, section 6 |
| Vessel program |   |   |   |   |   |
| Three more ships, spread over the year (65 instead of 62) | 3,550,123.18 | 0.3016 | 51,011,254.78 | over it | Sim results, section 7. About \$1.2 million a ship, against \$0.8 million average, because they wait for the same berth. |
| Two extra ships in March | 5,253,677.72 | 0.9903 | 52,714,809.32 | over it | Sim results, section 7. The berth is already full in spring. |
| The two withdrawn Kestrel ships come back (May and October) | 1,717,663.21 | 0.0373 | 49,178,794.81 | over it | Sim results, section 7 |
| Three fewer ships, remaining ships re-spaced (59) | -2,585,054.12 | -0.1351 | 44,876,077.48 | saving | Sim results, section 7 |
| Twelve fewer ships (50), for example the new melt shop starts early | -9,057,107.40 | -0.1366 | 38,404,024.20 | saving | Sim results, section 7. Revision 2 moved the start-up from Q2 2027 to Q1 2028. The 30 barges would still be paid for. |
| Berth and dock |   |   |   |   |   |
| Berth 2 East out of service for seven days | 893521 | 0.2578 | 48,354,652.61 | within it | Sim results, section 7, average over random dates. No other berth is approved for slab (program notes; TS-0417 Art. 1.1). |
| Dredging slips and the dock stays at 9-0 to December | 286464 | 0.0826 | 47,747,595.11 | within it | Sim results, section 7. Same answer if you type 6 in July to December on Inputs. |
| Prices |   |   |   |   |   |
| Diesel \$0.50 a gallon higher all year | 383514 | 0.1106 | 47,844,645.72 | within it | Ten surcharge steps of 0.8% on the Tow Rate |
| Diesel \$1.00 a gallon higher all year | 767028 | 0.2213 | 48,228,159.84 | within it | Twenty surcharge steps |
| CPI at the 4.5% cap instead of 2.9% | 166313 | 0.048 | 47,627,444.93 | within it | TS-0417, Art. 4.1, on July to December tons |
| CPI at the 2.0% floor | -81687.6 | -0.0236 | 47,379,444.05 | saving | TS-0417, Art. 4.1 |

**Sheet: Backcast**

| Backcast - January to November 2026, model against ledger, line by line |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ledger = as booked. Price test = contract rates on the quantities in the logs. Model test = the forecasting model told only ship arrivals, weather and river, then priced the same way. |   |   |   |   |   |   |   |   |   |   |   |   |
| Summary, January to November 2026, USD | Ledger | Price test | Difference | Model test | Difference | Ledger, \$ per st | Why the model and the ledger differ |   |   |   |   |   |
| Short tons discharged | 2,339,565.30 |   |   |   |   |   |   |   |   |   |   |   |
| 5410 Stevedoring - vessel discharge | 13,053,587.83 | 13,053,587.83 | 0 | 13,053,587.83 | 0 | 5.5795 | Agrees to the cent: every ton, band and rate in the bills is reproduced. |   |   |   |   |   |
| 5412 Rehandle - grounded slab | 413202 | 413202 | 0 | 407700 | -5501.33 | 0.1766 | Price test agrees. The model lands slightly fewer tons on the apron than the Terminal did. |   |   |   |   |   |
| 5415 Wharfage | 3,348,376.69 | 3,348,376.69 | 0.001 | 3,348,376.69 | 0.001 | 1.4312 | Agrees to the cent. |   |   |   |   |   |
| 5420 Towing - base | 2982870 | 2982870 | 0 | 3,028,520.88 | 45650.9 | 1.275 | Price test agrees. The model sends 257 tows against 253 actual (1.5% high). |   |   |   |   |   |
| 5422 Towing - high-water assist | 29250 | 29250 | 0 | 24930.8 | -4319.25 | 0.0125 | Price test agrees. The model has eight to nine tows on the 12 restricted days; nine were billed. |   |   |   |   |   |
| 5424 Towing - fuel surcharge | 390768 | 390768 | 0 | 397134 | 6365.94 | 0.167 | Price test agrees. Follows the tow count. |   |   |   |   |   |
| 5430 Barge hire - nominated fleet | 2997984 | 2997984 | 0 | 2997984 | 0 | 1.2814 | Agrees to the cent: 24 barges x 334 days x \$374. |   |   |   |   |   |
| 5432 Barge hire - supplementary barge-days | 213061 | 213055 | -5.98 | 199473 | -13588.6 | 0.0911 | Price test agrees to \$6, one-hundredth of a barge-day. The model is about 6% light on supplementary days: they are the peaks, which are hard to hit month by month. |   |   |   |   |   |
| 5440 Demurrage / (despatch) | 34233.1 | 161304 | 127071 | 153752 | 119519 | 0.0146 | Timing. The ledger books a statement when it is settled, so it holds 2025 ships and leaves out ten 2026 ships still open. See the reconciliation below. |   |   |   |   |   |
| 5450 Mill dock receiving | 5,713,059.19 | 5,904,075.71 | 191017 | 5,903,607.70 | 190549 | 2.4419 | One-time insurance credit of \$187,500 (September, fender damage of February 2024) is in the ledger and not in the model. The rest is fit error. |   |   |   |   |   |
| Total | 29,176,391.55 | 29,494,473.24 | 318082 | 29,515,066.75 | 338675 | 12.4709 |   |   |   |   |   |   |
| Difference left after the insurance credit and demurrage timing are taken out |   |   | 3510.55 |   | 24104.1 | 0.0008 | of the ledger total (model test) |   |   |   |   |   |
| Ledger, as booked | Jan 26 | Feb 26 | Mar 26 | Apr 26 | May 26 | Jun 26 | Jul 26 | Aug 26 | Sep 26 | Oct 26 | Nov 26 | Jan-Nov 26 |
| 5410 Stevedoring - vessel discharge | 1,292,941.80 | 1,236,439.07 | 1,150,157.88 | 975795 | 1,275,186.50 | 1,083,593.63 | 1,250,120.20 | 1,470,289.45 | 1,081,350.84 | 1,258,159.71 | 979553 | 13,053,587.83 |
| 5412 Rehandle - grounded slab | 25392.2 | 90893.2 | 27984.6 | 24097.5 | 38411.1 | 37903.9 | 40387.8 | 27732.2 | 39695.5 | 32753.5 | 27950 | 413202 |
| 5415 Wharfage | 316548 | 332393 | 315294 | 267496 | 349568 | 306760 | 296851 | 349132 | 256776 | 313488 | 244069 | 3,348,376.69 |
| 5420 Towing - base | 282960 | 306540 | 306540 | 235800 | 282960 | 294750 | 259380 | 306540 | 224010 | 271170 | 212220 | 2982870 |
| 5422 Towing - high-water assist | 0 | 29250 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 29250 |
| 5424 Towing - fuel surcharge | 31691.5 | 31880.2 | 34332.5 | 28296 | 38482.6 | 42444 | 39425.8 | 44141.8 | 30465.4 | 39048.5 | 30559.7 | 390768 |
| 5430 Barge hire - nominated fleet | 278256 | 251328 | 278256 | 269280 | 278256 | 269280 | 278256 | 278256 | 269280 | 278256 | 269280 | 2997984 |
| 5432 Barge hire - supplementary barge-days | 0 | 43929.1 | 90878.1 | 0 | 831.22 | 24392.4 | 5112.9 | 23842.3 | 0 | 24075.5 | 0 | 213061 |
| 5440 Demurrage / (despatch) | -35250 | -21991.4 | 710.23 | -20093.8 | 121251 | 58302.7 | -22298.4 | 27497.5 | -31138.6 | -11744.4 | -31011.2 | 34233.1 |
| 5450 Mill dock receiving | 526399 | 514620 | 619308 | 512321 | 522003 | 553171 | 565170 | 556794 | 284819 | 568663 | 489791 | 5,713,059.19 |
| Total | 2,718,938.78 | 2,815,281.31 | 2,823,461.57 | 2,292,991.82 | 2,906,949.38 | 2,670,598.01 | 2,712,405.79 | 3,084,225.91 | 2,155,257.70 | 2,773,869.57 | 2,222,411.71 | 29,176,391.55 |
| Price test: contract rates x logged quantities, service-date basis | Jan 26 | Feb 26 | Mar 26 | Apr 26 | May 26 | Jun 26 | Jul 26 | Aug 26 | Sep 26 | Oct 26 | Nov 26 | Jan-Nov 26 |
| 5410 Stevedoring - vessel discharge | 1,292,941.80 | 1,236,439.08 | 1,150,157.88 | 975795 | 1,275,186.50 | 1,083,593.64 | 1,250,120.20 | 1,470,289.44 | 1,081,350.84 | 1,258,159.71 | 979553 | 13,053,587.83 |
| 5412 Rehandle - grounded slab | 25392.2 | 90893.2 | 27984.6 | 24097.5 | 38411.1 | 37903.9 | 40387.8 | 27732.2 | 39695.5 | 32753.5 | 27950 | 413202 |
| 5415 Wharfage | 316548 | 332393 | 315294 | 267496 | 349568 | 306760 | 296851 | 349132 | 256776 | 313488 | 244069 | 3,348,376.69 |
| 5420 Towing - base | 282960 | 306540 | 306540 | 235800 | 282960 | 294750 | 259380 | 306540 | 224010 | 271170 | 212220 | 2982870 |
| 5422 Towing - high-water assist | 0 | 29250 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 29250 |
| 5424 Towing - fuel surcharge | 31691.5 | 31880.2 | 34332.5 | 28296 | 38482.6 | 42444 | 39425.8 | 44141.8 | 30465.4 | 39048.5 | 30559.7 | 390768 |
| 5430 Barge hire - nominated fleet | 278256 | 251328 | 278256 | 269280 | 278256 | 269280 | 278256 | 278256 | 269280 | 278256 | 269280 | 2997984 |
| 5432 Barge hire - supplementary barge-days | 0 | 43929.1 | 90878.1 | 0 | 831.22 | 24392.4 | 5112.9 | 23842.3 | 0 | 24069.5 | 0 | 213055 |
| 5440 Demurrage / (despatch) | -4520.66 | 68465.1 | 104827 | -22298.4 | 41868.8 | -32978.4 | -11397.3 | -33490.6 | -18595.2 | 74653.5 | -5230 | 161304 |
| 5450 Mill dock receiving | 533890 | 510410 | 609218 | 512382 | 527214 | 558572 | 560265 | 558140 | 472155 | 573528 | 488301 | 5,904,075.71 |
| Total | 2,757,158.92 | 2,901,528.40 | 2,917,488.31 | 2,290,848.85 | 2,832,779.00 | 2,584,717.42 | 2,718,402.10 | 3,024,582.95 | 2,355,137.18 | 2,865,126.89 | 2,246,703.22 | 29,494,473.24 |
| Model test: simulated quantities x contract rates, service-date basis | Jan 26 | Feb 26 | Mar 26 | Apr 26 | May 26 | Jun 26 | Jul 26 | Aug 26 | Sep 26 | Oct 26 | Nov 26 | Jan-Nov 26 |
| 5410 Stevedoring - vessel discharge | 1,292,941.80 | 1,236,439.08 | 1,150,157.88 | 975795 | 1,275,186.50 | 1,083,593.64 | 1,250,120.20 | 1,470,289.44 | 1,081,350.84 | 1,258,159.71 | 979553 | 13,053,587.83 |
| 5412 Rehandle - grounded slab | 33958.2 | 80242.6 | 34290.9 | 29027.4 | 37627.4 | 33312.1 | 32988.7 | 38908.3 | 29276.7 | 32227.7 | 25840.1 | 407700 |
| 5415 Wharfage | 316548 | 332393 | 315294 | 267496 | 349568 | 306760 | 296851 | 349132 | 256776 | 313488 | 244069 | 3,348,376.69 |
| 5420 Towing - base | 286969 | 301058 | 310725 | 245998 | 291614 | 294609 | 275579 | 314416 | 221569 | 275839 | 210145 | 3,028,520.88 |
| 5422 Towing - high-water assist | 0 | 24930.8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 24930.8 |
| 5424 Towing - fuel surcharge | 32140.5 | 31310 | 34801.3 | 29519.8 | 39659.5 | 42423.6 | 41888.1 | 45275.9 | 30133.4 | 39720.8 | 30260.9 | 397134 |
| 5430 Barge hire - nominated fleet | 278256 | 251328 | 278256 | 269280 | 278256 | 269280 | 278256 | 278256 | 269280 | 278256 | 269280 | 2997984 |
| 5432 Barge hire - supplementary barge-days | 38.5977 | 37952.1 | 88085.5 | 0 | 1859.76 | 19439 | 5543.86 | 28205.6 | 0 | 18348.4 | 0 | 199473 |
| 5440 Demurrage / (despatch) | -6519.59 | 63844.8 | 105890 | -23682.7 | 33955.3 | -32915.5 | -5830.89 | -30402.8 | -23619.8 | 75627.4 | -2593.98 | 153752 |
| 5450 Mill dock receiving | 537386 | 505545 | 611581 | 511891 | 539485 | 551418 | 554197 | 559367 | 473317 | 569626 | 489795 | 5,903,607.70 |
| Total | 2,771,717.59 | 2,865,042.92 | 2,929,082.41 | 2,305,325.41 | 2,847,211.98 | 2,567,919.25 | 2,729,593.88 | 3,053,447.33 | 2,338,083.14 | 2,861,292.83 | 2,246,350.01 | 29,515,066.75 |
| 5440 Demurrage: from the ledger to the cost of 2026 ships |   |   |   |   |   |   |   |   |   |   |   |   |
| Ledger, January to November 2026 | 34233.1 |   |   |   |   |   |   |   |   |   |   |   |
| Less: ships that finished in 2025 but settled in 2026 | 65843.6 | Eight ships, net despatch |   |   |   |   |   |   |   |   |   |   |
| Add: 2026 ships whose statements are still open | 54606.4 | Computed at contract terms. Includes TW26-034, about \$48,800, and TW26-037, about \$34,600 |   |   |   |   |   |   |   |   |   |   |
| Cost of ships that finished January to November 2026 | 154683 | What 2026 demurrage really is on a service-date basis |   |   |   |   |   |   |   |   |   |   |
| Add back: discount on one statement closed at compromise | 6621.16 | TW26-017 |   |   |   |   |   |   |   |   |   |   |
| Price test above | 161304 | Agrees with the price test |   |   |   |   |   |   |   |   |   |   |
| Timing difference to take out of the model test | 127071 |   |   |   |   |   |   |   |   |   |   |   |

… (6 more rows in the original file)

**Sheet: Tracking**

| Running the year - enter closed months here |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Type actual dollars by account in the yellow block as each month closes. The latest view uses actuals where entered and the live forecast elsewhere. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Actual cost, USD | Jan 27 | Feb 27 | Mar 27 | Apr 27 | May 27 | Jun 27 | Jul 27 | Aug 27 | Sep 27 | Oct 27 | Nov 27 | Dec 27 | Entered |
| 5410 Stevedoring - vessel discharge |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 5412 Rehandle - grounded slab |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 5415 Wharfage |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 5420 Towing - base |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 5422 Towing - high-water assist |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 5424 Towing - fuel surcharge |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 5430 Barge hire - nominated fleet |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 5432 Barge hire - supplementary barge-days |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 5440 Demurrage / (despatch) |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 5450 Mill dock receiving |   |   |   |   |   |   |   |   |   |   |   |   | 0 |
| 5440: enter by the month the ship finished, including an accrual for open statements. If the ledger amount is typed as booked, the comparison repeats the 2026 timing problem. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Latest view, USD: actual where entered, forecast elsewhere | Jan 27 | Feb 27 | Mar 27 | Apr 27 | May 27 | Jun 27 | Jul 27 | Aug 27 | Sep 27 | Oct 27 | Nov 27 | Dec 27 | Year 2027 |
| 5410 Stevedoring - vessel discharge | 1,588,583.35 | 1,453,365.48 | 1,743,397.88 | 1,674,085.55 | 1,759,609.85 | 1,441,492.59 | 1,752,274.83 | 1,754,443.34 | 1,678,005.64 | 1,672,898.29 | 1,493,223.25 | 1,560,281.56 | 19,571,661.62 |
| 5412 Rehandle - grounded slab | 62650 | 117415 | 132991 | 114680 | 62402.8 | 47436.5 | 46289.3 | 46367.8 | 44452.9 | 44237.4 | 45491.9 | 55131.8 | 819546 |
| 5415 Wharfage | 401305 | 405527 | 486454 | 467114 | 536303 | 446533 | 424535 | 425060 | 406541 | 421625 | 376341 | 414031 | 5,211,368.35 |
| 5420 Towing - base | 378450 | 421571 | 502778 | 475237 | 488533 | 409274 | 366405 | 366362 | 356661 | 349794 | 327916 | 350947 | 4,793,926.52 |
| 5422 Towing - high-water assist | 11870 | 48657.5 | 55064.9 | 44292.7 | 3206.71 | 0 | 0 | 0 | 0 | 0 | 3532.14 | 5652.43 | 172276 |
| 5424 Towing - fuel surcharge | 48441.5 | 53961.1 | 64355.5 | 68434.1 | 70348.7 | 62209.6 | 55693.5 | 52756.1 | 54212.5 | 55967 | 49843.2 | 50536.4 | 686759 |
| 5430 Barge hire - nominated fleet | 360840 | 325920 | 360840 | 349200 | 360840 | 349200 | 360840 | 360840 | 349200 | 360840 | 349200 | 360840 | 4248600 |
| 5432 Barge hire - supplementary barge-days | 33908.4 | 157882 | 253436 | 242642 | 258575 | 169830 | 52579.5 | 26247.3 | 31974.8 | 10534.2 | 3295.3 | 15344 | 1,256,248.30 |
| 5440 Demurrage / (despatch) | 102786 | 308655 | 553070 | 734668 | 743533 | 224824 | 75723.5 | 63520.4 | 87695.4 | 67200.1 | 45929.3 | 52642.2 | 3,060,246.63 |
| 5450 Mill dock receiving | 606914 | 609474 | 676392 | 662026 | 716439 | 655804 | 637295 | 628445 | 627861 | 614094 | 601742 | 604012 | 7,640,498.36 |
| Latest view, total | 3,595,748.20 | 3,902,428.15 | 4,828,778.81 | 4,832,378.62 | 4,999,790.49 | 3,806,603.58 | 3,771,635.37 | 3,724,042.62 | 3,636,604.91 | 3,597,189.60 | 3,296,513.07 | 3,469,418.19 | 47,461,131.60 |
| Short tons | 269333 | 272166 | 326479 | 313499 | 359935 | 299687 | 284923 | 285275 | 272846 | 272016 | 242801 | 267117 | 3,466,075.41 |
| \$ per short ton | 13.3506 | 14.3384 | 14.7905 | 15.4143 | 13.8908 | 12.7019 | 13.2374 | 13.0542 | 13.3284 | 13.2242 | 13.577 | 12.9884 | 13.693 |
| Plan as filed, USD (values, do not change) | Jan 27 | Feb 27 | Mar 27 | Apr 27 | May 27 | Jun 27 | Jul 27 | Aug 27 | Sep 27 | Oct 27 | Nov 27 | Dec 27 | Year 2027 |
| 5410 Stevedoring - vessel discharge | 1,588,583.35 | 1,453,365.48 | 1,743,397.88 | 1,674,085.55 | 1,759,609.85 | 1,441,492.59 | 1,752,274.83 | 1,754,443.34 | 1,678,005.64 | 1,672,898.29 | 1,493,223.25 | 1,560,281.56 | 19,571,661.62 |
| 5412 Rehandle - grounded slab | 62650 | 117415 | 132991 | 114680 | 62402.8 | 47436.5 | 46289.3 | 46367.8 | 44452.9 | 44237.4 | 45491.9 | 55131.8 | 819546 |
| 5415 Wharfage | 401305 | 405527 | 486454 | 467114 | 536303 | 446533 | 424535 | 425060 | 406541 | 421625 | 376341 | 414031 | 5,211,368.35 |
| 5420 Towing - base | 378450 | 421571 | 502778 | 475237 | 488533 | 409274 | 366405 | 366362 | 356661 | 349794 | 327916 | 350947 | 4,793,926.52 |
| 5422 Towing - high-water assist | 11870 | 48657.5 | 55064.9 | 44292.7 | 3206.71 | 0 | 0 | 0 | 0 | 0 | 3532.14 | 5652.43 | 172276 |
| 5424 Towing - fuel surcharge | 48441.5 | 53961.1 | 64355.5 | 68434.1 | 70348.7 | 62209.6 | 55693.5 | 52756.1 | 54212.5 | 55967 | 49843.2 | 50536.4 | 686759 |
| 5430 Barge hire - nominated fleet | 360840 | 325920 | 360840 | 349200 | 360840 | 349200 | 360840 | 360840 | 349200 | 360840 | 349200 | 360840 | 4248600 |
| 5432 Barge hire - supplementary barge-days | 33908.4 | 157882 | 253436 | 242642 | 258575 | 169830 | 52579.5 | 26247.3 | 31974.8 | 10534.2 | 3295.3 | 15344 | 1,256,248.30 |
| 5440 Demurrage / (despatch) | 102786 | 308655 | 553070 | 734668 | 743533 | 224824 | 75723.5 | 63520.4 | 87695.4 | 67200.1 | 45929.3 | 52642.2 | 3,060,246.63 |
| 5450 Mill dock receiving | 606914 | 609474 | 676392 | 662026 | 716439 | 655804 | 637295 | 628445 | 627861 | 614094 | 601742 | 604012 | 7,640,498.36 |
| Plan as filed, total | 3,595,748.20 | 3,902,428.15 | 4,828,778.81 | 4,832,378.62 | 4,999,790.49 | 3,806,603.58 | 3,771,635.37 | 3,724,042.62 | 3,636,604.91 | 3,597,189.60 | 3,296,513.07 | 3,469,418.19 | 47,461,131.60 |
| Short tons as filed | 269333 | 272166 | 326479 | 313499 | 359935 | 299687 | 284923 | 285275 | 272846 | 272016 | 242801 | 267117 | 3,466,075.41 |
| Latest view less plan as filed, USD | Jan 27 | Feb 27 | Mar 27 | Apr 27 | May 27 | Jun 27 | Jul 27 | Aug 27 | Sep 27 | Oct 27 | Nov 27 | Dec 27 | Year 2027 |
| 5410 Stevedoring - vessel discharge | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5412 Rehandle - grounded slab | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5415 Wharfage | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5420 Towing - base | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5422 Towing - high-water assist | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5424 Towing - fuel surcharge | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5430 Barge hire - nominated fleet | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5432 Barge hire - supplementary barge-days | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5440 Demurrage / (despatch) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5450 Mill dock receiving | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Reserve left after the variance above, USD |   |   |   |   |   |   |   |   |   |   |   |   | 1280000 |

**Sheet: Drivers**

| Monthly working - quantities, rates and cost |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Formulas only. Dec 2026 is here because its tons carry into the stevedoring bands and its barges are still out on 1 January. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Unit | Dec 26 | Jan 27 | Feb 27 | Mar 27 | Apr 27 | May 27 | Jun 27 | Jul 27 | Aug 27 | Sep 27 | Oct 27 | Nov 27 | Dec 27 | Year 2027 |
| Tons |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tons from the Ships sheet | st | 255137 | 269333 | 272166 | 326479 | 313499 | 359935 | 299687 | 284923 | 285275 | 272846 | 272016 | 242801 | 267117 | 3,466,075.41 |
| Short tons discharged - used | st | 255137 | 269333 | 272166 | 326479 | 313499 | 359935 | 299687 | 284923 | 285275 | 272846 | 272016 | 242801 | 267117 | 3,466,075.41 |
| Tons the simulation was run on | st | 255137 | 269333 | 272166 | 326479 | 313499 | 359935 | 299687 | 284923 | 285275 | 272846 | 272016 | 242801 | 267117 | 3,466,075.41 |
| Change in ship-equivalents (62,000 st each) | ships | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| added | ships |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dropped | ships |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Several-ship multiplier, demurrage |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 1 |
| Several-ship multiplier, barge-days |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 1 |
| 5410 Stevedoring |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Contract-year tons at month end | st | 1,265,081.95 | 1,534,414.50 | 1,806,580.32 | 2,133,059.32 | 2,446,558.49 | 2,806,493.18 | 3,106,179.79 | 284923 | 570198 | 843045 | 1,115,060.51 | 1,357,861.03 | 1,624,977.58 |   |
| Tons in band: first 1,500,000 | st |   | 234918 | 0 | 0 | 0 | 0 | 0 | 284923 | 285275 | 272846 | 272016 | 242801 | 142139 | 1,734,918.05 |
| Tons in band: next 1,000,000 | st |   | 34414.5 | 272166 | 326479 | 313499 | 53441.5 | 0 | 0 | 0 | 0 | 0 | 0 | 124978 | 1,124,977.58 |
| Tons in band: over 2,500,000 | st |   | 0 | 0 | 0 | 0 | 306493 | 299687 | 0 | 0 | 0 | 0 | 0 | 0 | 606180 |
| 5410 cost | USD |   | 1,588,583.35 | 1,453,365.48 | 1,743,397.88 | 1,674,085.55 | 1,759,609.85 | 1,441,492.59 | 1,752,274.83 | 1,754,443.34 | 1,678,005.64 | 1,672,898.29 | 1,493,223.25 | 1,560,281.56 | 19,571,661.62 |
| 5412 Rehandle and 5415 Wharfage |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share of tons landed on the apron | % |   | 0.0716 | 0.1327 | 0.1253 | 0.1126 | 0.0533 | 0.0487 | 0.0486 | 0.0487 | 0.0488 | 0.0487 | 0.0561 | 0.0618 |   |
| Tons rehandled | st |   | 19276.9 | 36127.7 | 40920.2 | 35286.1 | 19200.9 | 14595.9 | 13859.1 | 13882.6 | 13309.2 | 13244.7 | 13620.3 | 16506.5 | 249830 |
| 5412 cost | USD |   | 62650 | 117415 | 132991 | 114680 | 62402.8 | 47436.5 | 46289.3 | 46367.8 | 44452.9 | 44237.4 | 45491.9 | 55131.8 | 819546 |
| 5415 cost | USD |   | 401305 | 405527 | 486454 | 467114 | 536303 | 446533 | 424535 | 425060 | 406541 | 421625 | 376341 | 414031 | 5,211,368.35 |
| 5420, 5422, 5424 Towing |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Full barge at the allowed draft | st | 1654.69 | 1548.22 | 1548.22 | 1548.22 | 1548.22 | 1548.22 | 1548.22 | 1654.69 | 1654.69 | 1654.69 | 1654.69 | 1654.69 | 1654.69 |   |
| Barges needed, against the simulated case | factor | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |   |
| Barge loads | loads |   | 173.51 | 176.523 | 213.693 | 206.279 | 236.704 | 197.023 | 174.227 | 174.183 | 169.107 | 165.171 | 152.225 | 162.696 | 2201.34 |
| Loaded barges per tow | barges |   | 5.5691 | 5.0863 | 5.1628 | 5.2725 | 5.8855 | 5.8475 | 5.7759 | 5.7752 | 5.7594 | 5.7358 | 5.6389 | 5.6312 |   |
| Tows | tows |   | 31.1558 | 34.7058 | 41.3911 | 39.1238 | 40.2184 | 33.6934 | 30.1642 | 30.1607 | 29.3621 | 28.7967 | 26.9956 | 28.8917 | 394.659 |
| 5420 cost | USD |   | 378450 | 421571 | 502778 | 475237 | 488533 | 409274 | 366405 | 366362 | 356661 | 349794 | 327916 | 350947 | 4,793,926.52 |
| Share of tows leaving on a restricted day | % |   | 0.1138 | 0.4188 | 0.3974 | 0.3381 | 0.0238 | 0 | 0 | 0 | 0 | 0 | 0.0391 | 0.0584 |   |
| 5422 cost | USD |   | 11870 | 48657.5 | 55064.9 | 44292.7 | 3206.71 | 0 | 0 | 0 | 0 | 0 | 3532.14 | 5652.43 | 172276 |
| Fuel surcharge | % |   | 0.128 | 0.128 | 0.128 | 0.144 | 0.144 | 0.152 | 0.152 | 0.144 | 0.152 | 0.16 | 0.152 | 0.144 |   |
| 5424 cost | USD |   | 48441.5 | 53961.1 | 64355.5 | 68434.1 | 70348.7 | 62209.6 | 55693.5 | 52756.1 | 54212.5 | 55967 | 49843.2 | 50536.4 | 686759 |
| 5430 and 5432 Barge hire |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5430 cost | USD |   | 360840 | 325920 | 360840 | 349200 | 360840 | 349200 | 360840 | 360840 | 349200 | 360840 | 349200 | 360840 | 4248600 |
| Change in barge-days from the tonnage change | barge-days |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Barge-days used, expected | barge-days |   | 958.106 | 1094.11 | 1338.77 | 1291.36 | 1347.06 | 1170.18 | 990.645 | 941.831 | 926.124 | 896.62 | 848.186 | 895.923 | 12698.9 |
| Supplementary barge-days, expected | barge-days |   | 54.691 | 254.648 | 408.768 | 391.358 | 417.056 | 273.919 | 84.8056 | 42.3344 | 51.5723 | 16.9906 | 5.315 | 24.7483 | 2026.21 |
| 5432 cost | USD |   | 33908.4 | 157882 | 253436 | 242642 | 258575 | 169830 | 52579.5 | 26247.3 | 31974.8 | 10534.2 | 3295.3 | 15344 | 1,256,248.30 |
| 5440 Demurrage / (despatch) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| At revision 4 tonnage and the daily rates on Inputs | USD |   | 102786 | 308655 | 553070 | 734668 | 743533 | 224824 | 75723.5 | 63520.4 | 87695.4 | 67200.1 | 45929.3 | 52642.2 | 3,060,246.63 |
| Change from the tonnage change | USD |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5440 cost | USD |   | 102786 | 308655 | 553070 | 734668 | 743533 | 224824 | 75723.5 | 63520.4 | 87695.4 | 67200.1 | 45929.3 | 52642.2 | 3,060,246.63 |
| 5450 Mill dock receiving |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share of the month's tons unloaded the month after | % | 0.1047 | 0.1269 | 0.1549 | 0.1347 | 0.146 | 0.1245 | 0.1283 | 0.1195 | 0.1331 | 0.11 | 0.1238 | 0.0794 | 0.1016 |   |
| Short tons unloaded at the Mill Dock | st |   | 261870 | 264184 | 324679 | 311691 | 360881 | 306067 | 289335 | 281334 | 280806 | 268361 | 257194 | 259246 | 3,465,647.06 |
| 5450 cost | USD |   | 606914 | 609474 | 676392 | 662026 | 716439 | 655804 | 637295 | 628445 | 627861 | 614094 | 601742 | 604012 | 7,640,498.36 |

… (more columns in the original file)

**Sheet: 2026 data**

| 2026 quantities from the operating logs, January to November |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counted from the trip log, terminal log and gauge file by calendar month of the event. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Actual quantities | Unit | Jan 26 | Feb 26 | Mar 26 | Apr 26 | May 26 | Jun 26 | Jul 26 | Aug 26 | Sep 26 | Oct 26 | Nov 26 | Jan-Nov 26 | Source |
| Short tons discharged | st | 222921 | 234080 | 222038 | 188378 | 246175 | 216028 | 209050 | 245868 | 180828 | 210395 | 163805 | 2,339,565.30 | Terminal\_Daily\_Log\_2025-2026.csv, columns 6 + 7 |
| Short tons landed on the apron | st | 8061 | 28855 | 8884 | 7650 | 12194 | 12033 | 12427 | 8533 | 12214 | 10078 | 8600 | 129529 | Terminal\_Daily\_Log\_2025-2026.csv, column 7 |
| Tows | tows | 24 | 26 | 26 | 20 | 24 | 25 | 22 | 26 | 19 | 23 | 18 | 253 | Barge\_Trip\_Log\_2025-2026.csv, tow numbers by departure date |
| Tows departing on a restricted day | tows | 0 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | Trip log, high\_water\_assist; agrees with the gauge rule applied to River\_Gauge\_TW1 |
| Barge-days used | barge-days | 715.6 | 745.46 | 895.97 | 616.54 | 745.39 | 760.79 | 752.55 | 783.87 | 530.58 | 784.25 | 542.02 | 7873.02 | Trip log, placed to released, split at midnight on month ends |
| Short tons unloaded at the Mill Dock | st | 210335 | 188472 | 280474 | 190308 | 204119 | 233316 | 234894 | 232914 | 152852 | 247243 | 167886 | 2,342,815.10 | Trip log, unloaded date |
| Restricted river days | days | 0 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | River\_Gauge\_TW1\_Daily\_2016-2026.csv with Art. 4.1 rule |
| Contract-year tons at month end | st | 1,461,442.40 | 1,695,522.20 | 1,917,560.40 | 2,105,937.90 | 2,352,112.90 | 2,568,141.30 | 209050 | 454918 | 635746 | 846140 | 1,009,945.40 | 1,009,945.40 | July-December 2025: 1,238,521.4 st (GL 5410). Restarts 1 July 2026. Total column = July-November 2026. |
| tons in band 1 | st | 222921 | 38557.6 | 0 | 0 | 0 | 0 | 209050 | 245868 | 180828 | 210395 | 163805 | 1271424 | TS-0417, Art. 2.1 |
| tons in band 2 | st | 0 | 195522 | 222038 | 188378 | 246175 | 147887 | 0 | 0 | 0 | 0 | 0 | 1000000 | TS-0417, Art. 2.1 |
| tons in band 3 | st | 0 | 0 | 0 | 0 | 0 | 68141.3 | 0 | 0 | 0 | 0 | 0 | 68141.3 | TS-0417, Art. 2.1 |
| Days in month | days | 31 | 28 | 31 | 30 | 31 | 30 | 31 | 31 | 30 | 31 | 30 | 334 | Calendar |
| Supplementary barge-days over 24 barges | barge-days | 0 | 73.46 | 151.97 | 0 | 1.39 | 40.79 | 8.55 | 39.87 | 0 | 40.25 | 0 | 356.28 | HS-MTA-2209, Art. 2.3 |
| 2026 rates |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Discharge band 1 | \$/st | 5.8 | 5.8 | 5.8 | 5.8 | 5.8 | 5.8 | 5.98 | 5.98 | 5.98 | 5.98 | 5.98 |   | TS-0417, Art. 2.1 |
| Discharge band 2 | \$/st | 5.18 | 5.18 | 5.18 | 5.18 | 5.18 | 5.18 | 5.34 | 5.34 | 5.34 | 5.34 | 5.34 |   | TS-0417, Art. 2.1 |
| Discharge band 3 | \$/st | 4.66 | 4.66 | 4.66 | 4.66 | 4.66 | 4.66 | 4.81 | 4.81 | 4.81 | 4.81 | 4.81 |   | TS-0417, Art. 2.1 |
| Rehandle | \$/st | 3.15 | 3.15 | 3.15 | 3.15 | 3.15 | 3.15 | 3.25 | 3.25 | 3.25 | 3.25 | 3.25 |   | TS-0417, Art. 3.1 |
| Wharfage | \$/st | 1.42 | 1.42 | 1.42 | 1.42 | 1.42 | 1.42 | 1.42 | 1.42 | 1.42 | 1.49 | 1.49 |   | TS-0417, Art. 5.1 |
| Tow Rate | \$/tow | 11790 | 11790 | 11790 | 11790 | 11790 | 11790 | 11790 | 11790 | 11790 | 11790 | 11790 |   | HS-MTA-2209, Schedule A |
| Assist Charge | \$/tow | 3250 | 3250 | 3250 | 3250 | 3250 | 3250 | 3250 | 3250 | 3250 | 3250 | 3250 |   | HS-MTA-2209, Schedule A |
| Diesel, month before | \$/gal | 3.41 | 3.37 | 3.4 | 3.49 | 3.58 | 3.63 | 3.66 | 3.61 | 3.58 | 3.62 | 3.64 |   | Planning\_Assumptions\_2027.xlsx, Diesel, rows 16-26 |
| Fuel surcharge | % | 0.112 | 0.104 | 0.112 | 0.12 | 0.136 | 0.144 | 0.152 | 0.144 | 0.136 | 0.144 | 0.144 |   | HS-MTA-2209, Art. 5.1 |
| Nominated Fleet | \$/day | 374 | 374 | 374 | 374 | 374 | 374 | 374 | 374 | 374 | 374 | 374 |   | HS-MTA-2209, Schedule A |
| Supplementary | \$/day | 598 | 598 | 598 | 598 | 598 | 598 | 598 | 598 | 598 | 598 | 598 |   | HS-MTA-2209, Schedule A |
| What the model gives for the same months, told only the ship arrivals, the weather and the river (average of 1,000 runs) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Short tons landed on the apron | st | 10780.4 | 25473.8 | 10886 | 9215.05 | 11945.2 | 10575.3 | 10150.4 | 11971.8 | 9008.22 | 9916.23 | 7950.8 | 127873 | slab\_simulation.py, 2025-26 replay |
| Tows | tows | 24.34 | 25.535 | 26.355 | 20.865 | 24.734 | 24.988 | 23.374 | 26.668 | 18.793 | 23.396 | 17.824 | 256.872 | slab\_simulation.py, 2025-26 replay |
| Tows on a restricted day | tows | 0 | 7.671 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7.671 | slab\_simulation.py, 2025-26 replay |
| Supplementary barge-days over 24 barges | barge-days | 0.0645 | 63.4651 | 147.3 | 0 | 3.11 | 32.5067 | 9.2707 | 47.1665 | 0 | 30.6829 | 0 | 333.567 | slab\_simulation.py, 2025-26 replay |
| Short tons unloaded at the Mill Dock | st | 213590 | 183942 | 282675 | 189851 | 215545 | 226655 | 229243 | 234057 | 153934 | 243610 | 169277 | 2,342,379.32 | slab\_simulation.py, 2025-26 replay |
| Demurrage less despatch, contract terms | USD | -6519.59 | 63844.8 | 105890 | -23682.7 | 33955.3 | -32915.5 | -5830.89 | -30402.8 | -23619.8 | 75627.4 | -2593.98 | 153752 | slab\_simulation.py, 2025-26 replay |

**Sheet: Laytime**

| Laytime recomputed for every ship in the log and compared with what was settled |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Computed outside Excel from the vessel log, terminal log and charter terms. Laytime starts 12 hours after notice; weather comes out pro rata by day; Sundays and holidays come out for Kestrel; nothing comes out once laytime has run out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Voyage | Ship | Charter | Notice (NOR) | Discharge began | Discharge ended | Metric tons | Allowed, days | Computed USD | Settled USD | Difference | Month ended | Date settled | Status | Note |
| TW25-001 | MV Serra Azul | COA-AR-19 | 2025-01-03 21:30 | 2025-01-04 10:55 | 2025-01-08 20:20 | 57928.3 | 4.8274 | -6736.17 | -6736.17 | 0 | 2025-01 | 2025-04-11 | Settled | Agreed in full |
| TW25-002 | MV Bulk Cordoba | COA-AR-19 | 2025-01-16 14:50 | 2025-01-17 00:40 | 2025-01-21 00:20 | 56867.1 | 4.7389 | -9063.24 | -9063.24 | 0 | 2025-01 | 2025-04-30 | Settled | Agreed in full |
| TW25-003 | MV Laguna Madre | COA-PN-07 | 2025-01-23 21:45 | 2025-01-24 07:25 | 2025-01-27 03:05 | 40300 | 4.03 | 0 | 0 | 0 | 2025-01 | 2025-03-27 | Settled | Agreed in full |
| TW25-004 | MV Ilheus Star | COA-AR-19 | 2025-01-30 03:30 | 2025-01-30 12:10 | 2025-02-03 11:20 | 54730.3 | 4.5609 | -8001.3 | -8001.3 | 0 | 2025-02 | 2025-05-08 | Settled | Agreed in full |
| TW25-005 | MV Pacific Merlin | CFR-KM | 2025-02-09 07:30 | 2025-02-09 18:45 | 2025-02-15 17:15 | 51452 | 4.2877 | 34346 | 34346 | 0 | 2025-02 | 2025-04-09 | Settled | Agreed in full |
| TW25-006 | MV Porto Belo | COA-AR-19 | 2025-02-14 20:00 | 2025-02-16 11:15 | 2025-02-20 17:20 | 56960.2 | 4.7467 | 9776.17 | 9776.17 | 0 | 2025-02 | 2025-04-29 | Settled | Agreed in full |
| TW25-007 | MV Tamesi | COA-PN-07 | 2025-03-04 19:40 | 2025-03-05 04:10 | 2025-03-08 10:45 | 39974.4 | 3.9974 | 0 | 0 | 0 | 2025-03 | 2025-05-26 | Settled | Agreed in full |
| TW25-008 | MV Serra Azul | COA-AR-19 | 2025-03-12 21:30 | 2025-03-13 10:25 | 2025-03-17 11:00 | 56453 | 4.7044 | -7796.44 | -7796.44 | 0 | 2025-03 | 2025-06-20 | Settled | Agreed in full |
| TW25-009 | MV Ipanema Trader | COA-AR-19 | 2025-03-15 07:10 | 2025-03-18 02:10 | 2025-03-24 02:35 | 54677.7 | 4.5565 | 76872.6 | 76872.6 | 0 | 2025-03 | 2025-06-17 | Settled | Agreed in full |
| TW25-010 | MV Hanjiang Glory | CFR-KM | 2025-03-27 06:35 | 2025-03-27 15:35 | 2025-04-02 10:45 | 53907.3 | 4.4923 | 4102.07 | 4102.07 | 0 | 2025-04 | 2025-06-30 | Settled | Agreed in full |
| TW25-011 | MV Boa Esperanca | COA-AR-19 | 2025-03-28 14:30 | 2025-04-02 20:55 | 2025-04-08 19:55 | 55440.7 | 4.6201 | 129032 | 129032 | 0 | 2025-04 | 2025-06-09 | Settled | Agreed in full |
| TW25-012 | MV Huasteca | COA-PN-07 | 2025-04-06 19:40 | 2025-04-09 10:40 | 2025-04-12 11:35 | 38416.6 | 3.8417 | 19856.5 | 16878 | 2978.47 | 2025-04 | 2025-06-24 | Settled | Closed at compromise with owners |
| TW25-013 | MV Santa Ifigenia | COA-AR-19 | 2025-04-10 12:30 | 2025-04-13 07:55 | 2025-04-17 13:50 | 58143.6 | 4.8453 | 30145.1 | 30145.1 | 0 | 2025-04 | 2025-07-01 | Settled | Agreed in full |
| TW25-014 | MV Ipanema Trader | COA-AR-19 | 2025-04-20 05:15 | 2025-04-20 20:35 | 2025-04-25 02:05 | 55816.3 | 4.6514 | -4396.25 | -4396.25 | 0 | 2025-04 | 2025-06-23 | Settled | Agreed in full |
| TW25-015 | MV Nordic Tern | COA-AR-19 | 2025-04-27 23:35 | 2025-04-28 09:10 | 2025-05-02 11:10 | 56141.8 | 4.6785 | -7480.33 | -7480.33 | 0 | 2025-05 | 2025-06-25 | Settled | Agreed in full |
| TW25-016 | MV Tamesi | COA-PN-07 | 2025-05-06 03:05 | 2025-05-06 14:50 | 2025-05-09 13:50 | 39100.1 | 3.91 | 0 | 0 | 0 | 2025-05 | 2025-08-07 | Settled | Agreed in full |
| TW25-017 | MV Aldine Crest | COA-AR-19 | 2025-05-13 09:05 | 2025-05-13 16:30 | 2025-05-17 19:05 | 56512 | 4.7093 | -9081.06 | -9081.06 | 0 | 2025-05 | 2025-08-12 | Settled | Agreed in full |
| TW25-018 | MV Hanjiang Glory | CFR-KM | 2025-05-31 02:35 | 2025-05-31 12:25 | 2025-06-04 07:35 | 52787 | 4.3989 | -20879.5 | -20879.5 | 0 | 2025-06 | 2025-07-29 | Settled | Agreed in full |
| TW25-019 | MV Tamesi | COA-PN-07 | 2025-06-07 20:50 | 2025-06-08 08:50 | 2025-06-11 04:50 | 37664.1 | 3.7664 | 0 | 0 | 0 | 2025-06 | 2025-09-17 | Settled | Agreed in full |
| TW25-020 | MV Thalia M | COA-AR-19 | 2025-06-17 03:30 | 2025-06-17 14:15 | 2025-06-21 16:20 | 56636.4 | 4.7197 | -8359.66 | -8359.66 | 0 | 2025-06 | 2025-09-04 | Settled | Agreed in full |
| TW25-021 | MV Ocean Larkspur | COA-AR-19 | 2025-06-19 18:45 | 2025-06-22 09:25 | 2025-06-26 09:55 | 55176.2 | 4.598 | 28724.2 | 24415.6 | 4308.64 | 2025-06 | 2025-10-10 | Settled | Closed at compromise with owners |
| TW25-022 | MV Isla Lobos | COA-PN-07 | 2025-07-01 23:55 | 2025-07-02 14:30 | 2025-07-05 16:45 | 37051.1 | 3.7051 | 0 | 0 | 0 | 2025-07 | 2025-09-15 | Settled | Agreed in full |
| TW25-023 | MV Halong Spirit | CFR-KM | 2025-07-16 11:15 | 2025-07-21 06:50 | 2025-07-25 14:35 | 54692.9 | 4.5577 | 73627.2 | 73627.2 | 0 | 2025-07 | 2025-09-22 | Settled | Agreed in full |
| TW25-024 | MV Aldine Crest | COA-AR-19 | 2025-07-15 15:30 | 2025-07-16 00:55 | 2025-07-20 21:20 | 57492.6 | 4.7911 | -5631.99 | -5631.99 | 0 | 2025-07 | 2025-09-19 | Settled | Agreed in full |
| TW25-025 | MV Golden Vitoria | COA-AR-19 | 2025-07-21 07:55 | 2025-07-26 03:55 | 2025-07-30 21:45 | 58185.3 | 4.8488 | 82607.2 | 82607.2 | 0 | 2025-07 | 2025-10-17 | Settled | Agreed in full |
| TW25-026 | MV Boa Esperanca | COA-AR-19 | 2025-08-04 05:15 | 2025-08-07 01:15 | 2025-08-11 06:05 | 55357.9 | 4.6132 | 30136.7 | 25616.2 | 4520.5 | 2025-08 | 2025-10-13 | Settled | Closed at compromise with owners |
| TW25-027 | MV Isla Lobos | COA-PN-07 | 2025-08-02 15:15 | 2025-08-03 03:45 | 2025-08-06 09:45 | 38577.4 | 3.8577 | 0 | 0 | 0 | 2025-08 | 2025-10-30 | Settled | Agreed in full |
| TW25-028 | MV Porto Belo | COA-AR-19 | 2025-08-16 17:15 | 2025-08-17 01:40 | 2025-08-21 03:40 | 56500.3 | 4.7084 | -9107.91 | -9107.91 | 0 | 2025-08 | 2025-10-27 | Settled | Agreed in full |
| TW25-029 | MV Orient Cedar | CFR-KM | 2025-08-23 21:40 | 2025-08-24 07:35 | 2025-08-28 07:30 | 50559.9 | 4.2133 | -14372.4 | -14372.4 | 0 | 2025-08 | 2025-12-09 | Settled | Agreed in full |
| TW25-030 | MV Ilheus Star | COA-AR-19 | 2025-08-31 11:10 | 2025-08-31 19:30 | 2025-09-05 03:20 | 57627.3 | 4.8023 | -6758.14 | -6758.14 | 0 | 2025-09 | 2025-12-08 | Settled | Agreed in full |
| TW25-031 | MV Isla Lobos | COA-PN-07 | 2025-09-05 06:15 | 2025-09-05 18:35 | 2025-09-08 20:15 | 37883 | 3.7883 | 0 | 0 | 0 | 2025-09 | 2025-11-10 | Settled | Agreed in full |
| TW25-032 | MV Golden Vitoria | COA-AR-19 | 2025-09-17 18:45 | 2025-09-18 04:20 | 2025-09-22 05:45 | 56503 | 4.7086 | -9138.32 | -9138.32 | 0 | 2025-09 | 2025-11-17 | Settled | Agreed in full |
| TW25-033 | MV Santa Ifigenia | COA-AR-19 | 2025-09-23 06:35 | 2025-09-23 18:10 | 2025-09-27 17:15 | 54531.3 | 4.5443 | -6574.54 | -6574.54 | 0 | 2025-09 | 2025-12-11 | Settled | Agreed in full |
| TW25-034 | MV Hanjiang Glory | CFR-KM | 2025-10-09 00:55 | 2025-10-09 11:55 | 2025-10-13 09:35 | 53696.7 | 4.4747 | -19363.4 | -19363.4 | 0 | 2025-10 | 2026-01-26 | Settled | Agreed in full |
| TW25-035 | MV Golden Vitoria | COA-AR-19 | 2025-10-10 22:30 | 2025-10-13 18:00 | 2025-10-17 20:05 | 57945.4 | 4.8288 | 33644.4 | 33644.4 | 0 | 2025-10 | 2025-12-12 | Settled | Agreed in full |
| TW25-036 | MV Huasteca | COA-PN-07 | 2025-10-19 22:25 | 2025-10-20 09:40 | 2025-10-23 07:35 | 38996.7 | 3.8997 | 0 | 0 | 0 | 2025-10 | 2025-12-30 | Settled | Agreed in full |
| TW25-037 | MV Bulk Cordoba | COA-AR-19 | 2025-11-03 00:55 | 2025-11-03 12:40 | 2025-11-07 21:10 | 55442.5 | 4.6202 | -7266.02 | -7266.02 | 0 | 2025-11 | 2026-01-06 | Settled | Agreed in full |
| TW25-038 | MV Santa Ifigenia | COA-AR-19 | 2025-11-11 05:20 | 2025-11-11 13:00 | 2025-11-15 14:05 | 55998 | 4.6665 | -8620.6 | -8620.6 | 0 | 2025-11 | 2026-01-19 | Settled | Agreed in full |
| TW25-039 | MV Ipanema Trader | COA-AR-19 | 2025-11-18 14:15 | 2025-11-19 01:30 | 2025-11-23 07:25 | 58639.1 | 4.8866 | -9606.68 | -9606.68 | 0 | 2025-11 | 2026-02-06 | Settled | Agreed in full |
| TW25-040 | MV Costa Panuco | COA-PN-07 | 2025-11-25 11:20 | 2025-11-26 04:05 | 2025-11-28 23:10 | 38327.4 | 3.8327 | 0 | 0 | 0 | 2025-11 | 2026-03-02 | Settled | Agreed in full |
| TW25-041 | MV Amber Horizon | COA-AR-19 | 2025-12-02 05:40 | 2025-12-02 15:00 | 2025-12-06 20:25 | 57206.6 | 4.7672 | -8602.18 | -8602.18 | 0 | 2025-12 | 2026-03-16 | Settled | Agreed in full |
| TW25-042 | MV Halong Spirit | CFR-KM | 2025-12-09 23:35 | 2025-12-10 10:45 | 2025-12-14 11:30 | 52588.3 | 4.3824 | -12384.7 | -12384.7 | 0 | 2025-12 | 2026-02-06 | Settled | Agreed in full |
| TW25-043 | MV Huasteca | COA-PN-07 | 2025-12-22 21:40 | 2025-12-23 05:00 | 2025-12-26 00:45 | 37485.5 | 3.7485 | 0 | 0 | 0 | 2025-12 | 2026-03-03 | Settled | Agreed in full |
| TW25-044 | MV Boa Esperanca | COA-AR-19 | 2025-12-31 09:20 | 2025-12-31 20:05 | 2026-01-05 06:50 | 59092.5 | 4.9244 | -7473.49 | -7473.49 | 0 | 2026-01 | 2026-03-11 | Settled | Agreed in full |
| TW26-001 | MV Ilheus Star | COA-AR-19 | 2026-01-04 02:10 | 2026-01-05 20:10 | 2026-01-09 23:50 | 54300 | 4.525 | 16785.9 | 16785.9 | 0 | 2026-01 | 2026-03-23 | Settled | Agreed in full |
| TW26-002 | MV Huasteca | COA-PN-07 | 2026-01-13 00:25 | 2026-01-13 11:50 | 2026-01-16 16:10 | 38828 | 3.8828 | 0 | 0 | 0 | 2026-01 | 2026-04-20 | Settled | Agreed in full |
| TW26-003 | MV Orient Cedar | CFR-KM | 2026-01-25 00:45 | 2026-01-25 10:35 | 2026-01-29 04:55 | 52291.4 | 4.3576 | -13833.1 | -13833.1 | 0 | 2026-01 | 2026-04-13 | Settled | Agreed in full |
| TW26-004 | MV Ilheus Star | COA-AR-19 | 2026-02-03 06:20 | 2026-02-03 13:55 | 2026-02-08 02:45 | 54379.3 | 4.5316 | -6260.69 | -6260.69 | 0 | 2026-02 | 2026-04-10 | Settled | Agreed in full |
| TW26-005 | MV Bulk Cordoba | COA-AR-19 | 2026-02-05 23:20 | 2026-02-08 21:10 | 2026-02-13 09:20 | 57304.1 | 4.7753 | 37455.2 | 37455.2 | 0 | 2026-02 | 2026-05-28 | Settled | Agreed in full |
| TW26-006 | MV Amber Horizon | COA-AR-19 | 2026-02-17 15:55 | 2026-02-18 01:25 | 2026-02-25 02:30 | 57586.3 | 4.7989 | 37270.5 | 37270.5 | 0 | 2026-02 | 2026-05-29 | Settled | Agreed in full |

… (the rest is in the original file)

## Memo\_2027\_Inbound\_Slab\_Forecast.docx

[Open the file](output/Memo_2027_Inbound_Slab_Forecast.docx) · Word document, 40 KB

**MEMORANDUM**

**To:** Julia Wallace, Director, Operations Finance

**Copy:** Lucas Ruiz, Manager, Inbound Logistics

**From:** Inbound Logistics Engineering

**Date:** December 12, 2026

**Re:** 2027 inbound slab forecast, reserve, and barge nomination

**The forecast for 2027 is \$47.46 million, or \$13.69 per short ton on 3.47 million short tons. The reserve you asked for is a further \$1.28 million.** The forecast is \$0.85 a ton above the \$12.84 you are carrying, which is \$2.96 million. I could not bring it under \$12.84 and stand behind it. That rate would be about right if two things held: the river stayed as low as it did in 2026, and our dock kept its full depth. Neither is the expected case.

**Lucas: nominate 30 barges.** Gulf Tensaw must have written notice by 5:00 p.m. on December 31. The forecast is built on 30.

##### What moves the cost per ton

|                                                                      | **\$ per ton** | **\$ million, 2027 tons** |
|----------------------------------------------------------------------|----------------|---------------------------|
| **2026 ledger, January to November**                                 | **12.47**      | **43.22**                 |
| 1\. A one-time \$187,500 insurance credit in 2026 does not repeat    | +0.08          | +0.28                     |
| 2\. 2026 ship-delay charges not yet in the ledger                    | +0.05          | +0.18                     |
| 3\. Contract rates, wages and diesel                                 | +0.44          | +1.51                     |
| 4\. Fixed costs spread over more tons; cheaper rates for high volume | –0.50          | –1.73                     |
| 5\. More ships waiting for the one berth that can unload slab        | +0.32          | +1.13                     |
| 6\. An average river instead of 2026, the mildest in eleven years    | +0.70          | +2.43                     |
| 7\. Shallow water at our dock until the dredging is done in June     | +0.13          | +0.44                     |
| **2027 forecast**                                                    | **13.69**      | **47.46**                 |

**For Alan, in short.** More tons do spread the fixed costs, as Julia expected, and that takes \$1.73 million out. But 62 ships must use a berth that handled about 45 this year. They will wait an average of three days instead of one, and we pay the owners for waiting (demurrage). An average winter then adds \$2.43 million more: high water slows unloading by more than a third, so ships queue, and tows are cut from six barges to four. The dock has silted up, so each barge carries about 6 percent less through June.

**Three points behind the figure you are carrying.** Demurrage looks like \$34,000 only because the ledger books it when statements settle. Ten 2026 ships are still open, and the books include credits on 2025 ships. By the month ships finished, January to November cost \$155,000. In 2027 I expect \$3.06 million. The winter outlook is a 40 percent chance of a dry season, not a forecast of one. I used those odds, and they trim only about three high-water days from the average. Last, your \$45 million is \$12.84 on all the tons loaded under revision 4. About 38,000 of those tons will be unloaded in January 2028, so on 2027 tons it is \$44.5 million.

##### The reserve, and what could push the year well off

The reserve is the 80th percentile of 10,000 simulated years less the expected cost. Forecast plus reserve is \$48.74 million. The risk is lopsided. About seven years in ten finish below the forecast, and half finish below \$46.4 million, because a few bad river years pull the average up. One year in ten costs more than \$52.6 million. **The reserve will not cover a bad river year.**

| **If this happens**                                                   | **Change, \$ million** |
|-----------------------------------------------------------------------|------------------------|
| A winter like 2020 (85 high-water days, January to April)             | +7.0                   |
| Two extra ships in March, when the berth is already full              | +5.3                   |
| A winter like 2019 (81 days)                                          | +5.0                   |
| Three extra ships spread across the year                              | +3.6                   |
| The slab berth closed for seven days; we have no approved alternative | +0.9                   |
| Diesel \$0.50 a gallon higher all year                                | +0.4                   |
| Dredging not finished in 2027                                         | +0.3                   |
| The 2026 river again                                                  | –2.5                   |

##### The barge decision

We pay \$388 a day for each nominated barge, every day of the year, used or not. Any barge beyond that is \$620 a day, only when used. We expect to use about 29 barges on an average day in the fall and 43 in the spring. Thirty covers the quiet months, and renting the rest is cheaper than carrying them all year.

| **Barges nominated**                  | **Expected hire, \$ million** | **More than 30, \$ million** |
|---------------------------------------|-------------------------------|------------------------------|
| 24 (what we get if no notice is sent) | 5.84                          | +0.34                        |
| **30 (recommended)**                  | **5.50**                      | **–**                        |
| 36                                    | 5.69                          | +0.18                        |
| 42                                    | 6.16                          | +0.66                        |
| 48                                    | 6.85                          | +1.34                        |

Thirty stays cheapest anywhere from 56 to 65 ships. At about 53 ships or fewer, 24 would have been better, by under \$0.2 million. The number cannot be changed during the year.

##### The forecast by account line

| **Account**                                | **2027, \$ million** | **2027, \$ per ton** | **2026 ledger, \$ per ton** |
|--------------------------------------------|----------------------|----------------------|-----------------------------|
| 5410 Stevedoring – vessel discharge        | 19.57                | 5.65                 | 5.58                        |
| 5412 Rehandle – grounded slab              | 0.82                 | 0.24                 | 0.18                        |
| 5415 Wharfage                              | 5.21                 | 1.50                 | 1.43                        |
| 5420 Towing – base                         | 4.79                 | 1.38                 | 1.27                        |
| 5422 Towing – high-water assist            | 0.17                 | 0.05                 | 0.01                        |
| 5424 Towing – fuel surcharge               | 0.69                 | 0.20                 | 0.17                        |
| 5430 Barge hire – nominated fleet          | 4.25                 | 1.23                 | 1.28                        |
| 5432 Barge hire – supplementary barge-days | 1.26                 | 0.36                 | 0.09                        |
| 5440 Demurrage / (despatch)                | 3.06                 | 0.88                 | 0.01                        |
| 5450 Mill dock receiving                   | 7.64                 | 2.20                 | 2.44                        |
| **Total**                                  | **47.46**            | **13.69**            | **12.47**                   |

February to June carries 47 percent of the year, because of the river, the shallow dock and the heaviest ship schedule. The workbook has every month.

##### How far to trust this

Contract rates applied to the operating logs reproduce the January to November ledger to within \$4,000 on \$29.2 million, once the insurance credit and the demurrage timing are set aside. Told only when ships arrived, the weather and the river, the model comes within 0.1 percent. Demurrage is the least certain line, because the berth has never been this busy.

##### What I suggest, beyond the forecast

- **Lucas:** ask Monique Vandenberg whether any March or April ship can move to late summer. Moving one from March to August saves about \$0.57 million. None of this is in the forecast.

- **Lucas:** May is the tight month at our dock, about 361,000 tons against the 365,000 a month Randy Lynch says it can handle.

- **Lucas:** demurrage and extra barge-days were worked out outside Excel and pasted in. They hold for revision 4 and for changes of up to about six ships more or ten fewer, with no month moving by more than two. The Read me sheet lists what else ends their life and what to do then.

- **Julia:** accrue demurrage by the month a ship finishes. Otherwise the spring charges will reach the ledger in summer, and the year will look better than it is until then.

## slab\_simulation.py

[Open the file](output/slab_simulation.py) · Python code, 26 KB

```
"""
Inbound slab simulation, Arlington Point berth to the Tensaw Works dock, calendar 2027.

What it does: works every ship in the vessel program through the one slab berth, loads and tows the barges under
agreement HS-MTA-2209, settles laytime by charter, and repeats the year 10,000 times with different ship arrival
dates, weather and river. It writes one file laid out exactly like the "Sim results" sheet of the cost workbook.

How to run:  python3 slab_simulation.py <folder with the source files> sim_results.csv
             add 0.05 at the end for a two-minute trial. A full run takes about half an hour.
Needs:       Python 3 with numpy, pandas and openpyxl. Source files keep their names and column layout.
Then:        open the csv, select all, copy, and paste over "Sim results" in the workbook at cell A1.

What to edit when things change:
  vessel program      save the new revision under the old file name (or change the name in load()); keep TW27-nnn numbers
  dock draft dates    cut_from and cut_to in one()
  laytime terms       TERMS
  restriction rule    restricted_flags();  tow limits: cap=6 / cap=4 in simulate()
  prices              the block headed "prices used only for the spread of the year's total"
"""
import sys, os, numpy as np, pandas as pd
from multiprocessing import Pool
ST=1.10231                       # TS-0417 art. 6.2
T0=pd.Timestamp('2024-12-01')    # hour zero for all clocks
DAY=24.0
DOCK_RATE=365000*12/8760.     # short tons an hour
DOCK_SURGE=36000.             # short tons; largest surge above that rate in the trip log was 35,559
def hrs(x): return (pd.Timestamp(x)-T0)/pd.Timedelta('1h')

# ---------- contract laytime terms (Slab_Charter_Recaps.docx) ----------
TERMS={ # charter: (mt per day, demurrage $/day, despatch share of demurrage, Sundays+holidays excluded)
 'COA-AR-19':(12000,21500,.5,False),'COA-AR-19-27':(12000,24500,.5,False),
 'COA-PN-07':(10000,17000,0.,False),'COA-PN-07-27':(10000,19500,0.,False),
 'CFR-KM':(12000,24000,.5,True),'CFR-KM-27':(12000,27500,.5,True)}
def shex_excluded(ts):
    if ts.dayofweek==6: return True
    if (ts.month,ts.day) in ((1,1),(7,4),(12,25)): return True
    if ts.month==9 and ts.dayofweek==0 and ts.day<=7: return True
    if ts.month==11 and ts.dayofweek==3 and 22<=ts.day<=28: return True
    return False

def restricted_flags(stage):
    """HS-MTA-2209 art. 4.1: on at >=9.0 ft; off after the 2nd consecutive day below 8.5 ft; gaps carry forward."""
    out=[];on=False;below=0
    for x in stage:
        if x==x:
            if not on:
                if x>=9.0: on=True;below=0
                out.append(on);continue
            out.append(True); below=below+1 if x<8.5 else 0
            if below>=2: on=False;below=0
        else: out.append(on)
    return np.array(out)

class Data: pass
def load(inp):
    D=Data(); p=lambda f: os.path.join(inp,f)
    t=pd.read_csv(p('Barge_Trip_Log_2025-2026.csv'),parse_dates=['placed_at_terminal','loaded','departed_terminal','arrived_mill_dock','unloaded','released_empty_at_terminal'])
    t.columns=['trip','barge','source','pl','ld','st','tow','dep','arr','un','rel','bd','n','hw']
    d=pd.read_csv(p('Terminal_Daily_Log_2025-2026.csv'),parse_dates=['date']); d.columns=['date','v','hrs','wx','mt','dir','gr']
    g=pd.read_csv(p('River_Gauge_TW1_Daily_2016-2026.csv'),parse_dates=['date']); g.columns=['date','s','r']; g['hw']=restricted_flags(g.s)
    v=pd.read_excel(p('Vessel_Log_2025-2026.xlsx'),sheet_name=0,header=3); v.columns=['v','name','sup','ch','lo','lc','nor','st','en','mt','stn','rem']
    pr=pd.read_excel(p('Slab_Vessel_Program_2027_rev4.xlsx'),sheet_name=0,header=3); pr.columns=['mon','v','sup','port','ch','lo','lc','mt','grade','status','rem']
    D.t,D.d,D.g,D.v=t,d,g,v; D.prog=pr[pr.v.str.startswith('TW')].reset_index(drop=True)
    H=pd.Timedelta('1h'); t['hw']=t.hw.notna()
    # barge cycle legs, by restriction status on the day the tow leaves
    D.loadleg=((t.ld-t.pl)/H).values
    tw=t.drop_duplicates('tow')
    D.river={h:((x.arr-x.dep)/H).values for h,x in tw.groupby('hw')}
    D.dock={h:((x.un-x.arr)/H).values for h,x in t.groupby('hw')}
    D.ret={h:((x.rel-x.un)/H).values for h,x in t.groupby('hw')}
    k=t.groupby('tow').agg(dep=('dep','first'),n=('trip','size'),f=('ld','min'),l=('ld','max'),hw=('hw','first'))
    D.lagfull=((k.dep-k.l)/H)[(k.n==6)|(k.hw&(k.n==4))].values
    D.lagfull=D.lagfull[D.lagfull<20]
    D.lagshort=((k.dep-k.f)/H-36)[(k.n<6)&~k.hw].values; D.lagshort=D.lagshort[D.lagshort>0]
    D.full=t.st[t.st>1550].values; D.payload96=D.full.mean()
    # discharge rate (mt per weather-free hour) and share landed on the apron, full berth days
    f=d[(d.hrs>=24)].copy(); f['hw']=g.set_index('date').hw.reindex(f.date).values.astype(bool); f['rate']=f.mt/(f.hrs-f.wx); f['gs']=f.gr/(f.dir+f.gr)
    D.rate={h:x.rate.values for h,x in f.groupby('hw')}; D.gs={h:x.gs.values for h,x in f.groupby('hw')}
    w=d.drop_duplicates('date'); D.wx={m:x.wx.values for m,x in w.groupby(w.date.dt.month)}
    # berth change time and arrival offset from laycan opening, by charter family
    vv=v.dropna(subset=['en']).sort_values('st').reset_index(drop=True); prev=vv.en.shift()
    q=(prev>vv.nor); base=prev.where(q,vv.nor); lag=((vv.st-base)/H); D.berthlag={b:lag[q==b].iloc[1 if not b else 0:].values for b in (False,True)}
    v2=v.dropna(subset=['nor']); off=(v2.nor-v2.lo)/pd.Timedelta('1D'); D.off={c[:6]:off[v2.ch==c].values for c in v2.ch.unique()}
    # river blocks
    gg=g.set_index('date').hw; D.hw=gg
    ja=gg[(gg.index.month<=4)].groupby(gg[(gg.index.month<=4)].index.year).sum(); D.ja=ja
    yrs=list(ja.sort_values(kind='stable').index); n=len(yrs)
    D.outlook=(.40,.33,.27); e=np.array([0,n/3,2*n/3,n]); wt={}
    for i,y in enumerate(yrs): wt[y]=sum(D.outlook[k]*max(0,min(i+1,e[k+1])-max(i,e[k]))/(n/3) for k in range(3))
    D.wt=wt
    # 24-month calendar Dec 2024.. used for month lookups
    D.days=pd.date_range(T0,'2028-06-30'); D.monidx=(D.days.year-2024)*12+D.days.month-12   # Dec24=0, Jan25=1 ... Jan27=25
    D.shex=np.array([shex_excluded(x) for x in D.days]); D.mon=np.array(D.days.month)
    D.mstart=np.array([hrs(x) for x in pd.date_range(T0,'2028-07-01',freq='MS')])
    return D

def settle(nor,en,mt,ch,wx,shex):
    """Laytime statement. Reproduces every statement 'agreed in full' in the settlement log to the cent."""
    rate,dem,dh,sx=TERMS[ch]; allowed=mt/rate*24.; cur=nor+12.; used=0.
    while cur<en:
        k=int(cur//24); e=min(en,(k+1)*24.); f=0. if (sx and shex[k]) else 1-wx[k]/24.
        h=(e-cur)*f
        if used+h>allowed and f>0: return (en-(cur+(allowed-used)/f))/24.*dem
        used+=h; cur=e
    return -(allowed-used)/24.*dem*dh

def simulate(D,rng,ra,vessels,hwf,wx,payload_cut,m0,nm,fixed_nor=None,outage=None):
    """vessels: list of (id, charter, laycan-open hour, mt). payload_cut(hour)->st less per barge.
       m0 = first month index reported, nm months. Returns dict of monthly arrays."""
    ms=D.mstart; R={k:np.zeros(nm) for k in ('st','gr','tows','assist','bd','unl','loads','dem','dem_n','demAR','demPN','demKM','desp')}
    def mi(h): return int(np.searchsorted(ms,h,side='right'))-1
    # arrivals
    A=[]
    for i,(vid,ch,lo,mt) in enumerate(vessels):
        o=D.off[ch[:6]]; nor=fixed_nor[i] if fixed_nor is not None and fixed_nor[i] is not None else lo+24*max(0.2,(ra.choice(o)+ra.normal(0,.5)))
        A.append((nor,i))
    A.sort(); prev=-1e9; loads=[]; apron=0.; share={}; dtl=[]
    for nor,i in A:
        vid,ch,lo,mt=vessels[i]; q=prev>nor; st=max(prev,nor)+rng.choice(D.berthlag[q])
        if outage and st<outage[1] and st>=outage[0]: st=outage[1]+rng.random()*6
        left=mt; cur=st; direct=0.; tl=[st]; cum=[0.]
        while left>1e-6:
            k=int(cur//24); e=(k+1)*24.; r=bool(hwf[k]); rt=rng.choice(D.rate[r])*(1-wx[k]/24.)
            if outage and outage[0]<=cur<outage[1]: rt=0.
            q_=rt*(e-cur); m=min(q_,left); e=cur+m/rt if m<q_ else e
            s=m*ST; gr=s*rng.choice(D.gs[r]); direct+=s-gr; apron+=gr
            mm=mi(cur)-m0
            if 0<=mm<nm: R['st'][mm]+=s; R['gr'][mm]+=gr; share[(vid,mm)]=share.get((vid,mm),0)+m
            left-=m; cur=e; tl.append(cur); cum.append(direct)
        en=cur; a=settle(nor,en,mt,ch,wx,D.shex); mm=mi(en)-m0
        if 0<=mm<nm: R['dem'][mm]+=a; R['dem_n'][mm]+=1; R['dem'+{'COA-AR':'AR','COA-PN':'PN','CFR-KM':'KM'}[ch[:6]]][mm]+=a; R['desp'][mm]+=min(a,0.)
        dtl.append((vid,nor,st,en,a))
        # direct barges: placed about 12 h ahead of their slot in the discharge
        done=0.; W=[]
        while done<direct-.05:
            cut=payload_cut(float(np.interp(done,cum,tl))); w=min(rng.choice(D.full)-cut,direct-done); W.append((done,w)); done+=w
        pos=np.interp([x[0] for x in W],cum,tl); L=rng.choice(D.loadleg,len(W)); dd=rng.normal(-12.3,3.6,len(W))
        for j,(x,w) in enumerate(W):
            late=rng.uniform(5,30) if j==len(W)-1 and w<1440 else 0
            p=pos[j]+dd[j]+late; loads.append((p+L[j],p,w))
        # apron slab reloaded once the hatch is finished, full barges only; the rest waits for the next ship
        c=en+rng.uniform(7,32)
        while apron>1712-payload_cut(c):
            cut=payload_cut(c); w=rng.choice(D.full)-cut; apron-=w; p=c-rng.choice(D.loadleg); loads.append((c,p,w)); c+=rng.uniform(1,21)
        prev=en
    loads.sort(); n=len(loads); i=0; trips=[]
    while i<n:
        f0=loads[i][0]; cap=6
        for _ in range(2):
            j=i
            while j<n and j-i<cap and loads[j][0]<=f0+36: j+=1
            full=(j-i)==cap; dep=loads[j-1][0]+rng.choice(D.lagfull) if full else f0+36+rng.choice(D.lagshort)
            r=bool(hwf[int(dep//24)])
            if r and cap==6: cap=4; continue
            break
        if not r and cap==4: r=bool(hwf[int(dep//24)])
        k=j-i; mm=mi(dep)-m0
        if 0<=mm<nm: R['tows'][mm]+=1; R['assist'][mm]+=r; R['loads'][mm]+=k
        arr=dep+rng.choice(D.river[r]); un=arr+rng.choice(D.dock[r],k); ret=rng.choice(D.ret[r],k)
        for x in range(k): trips.append((un[x],loads[i+x][1],loads[i+x][2],ret[x]))
        i=j
    # Mill Dock limit: 365,000 st a month (R. Lynch), with room for the largest surge seen in the 2025-26 log
    trips.sort(); level=0.; clock=-1e9; R['dockwait']=np.zeros(nm)
    for un,a,w,ret in trips:
        t=max(un,clock); level=max(0.,level-DOCK_RATE*(t-clock)); 
        if level+w>DOCK_SURGE: x=(level+w-DOCK_SURGE)/DOCK_RATE; t+=x; level-=x*DOCK_RATE
        level+=w; clock=t; u=mi(t)-m0
        if 0<=u<nm: R['unl'][u]+=w; R['dockwait'][u]+=(t-un)/24.
        e=t+ret; ma=mi(a)
        while True:
            z=min(e,ms[ma+1])
            if 0<=ma-m0<nm: R['bd'][ma-m0]+=(z-a)/24.
            a=z; ma+=1
            if a>=e: break
    R['share']=share; R['dtl']=dtl; return R

# ---------------- 2027 set-up -----------------
M27=25; NM=14                     # report Dec 2026 (index 0) .. Jan 2028 (index 13)
def vessels_2027(D): return [(x.v,x.ch,hrs(x.lo),float(x.mt)) for x in D.prog.itertuples()]
def rescale(V,n27):
    """Same size/supplier mix and spacing, different number of 2027 liftings."""
    a=[x for x in V if x[0].startswith('TW26')]; b=[x for x in V if x[0].startswith('TW27')]; n=len(b)
    lo=np.array([x[2] for x in b]); u=(np.arange(n27)+.5)*n/n27-.5; l2=np.interp(u,np.arange(n),lo); s=np.clip(np.round(u).astype(int),0,n-1)
    return a+[(f'X{i:03d}',b[k][1],l2[i],b[k][3]) for i,k in enumerate(s)]
def river_2027(D,rng,force=None,even=False):
    """Daily restriction flags for Dec 2026 - Jun 2028. Jan-Jul comes from one historical year, weighted by the
       40/33/27 outlook; Aug-Dec from another; so no winter is counted twice."""
    yrs=np.array(list(D.wt)); w=np.array([D.wt[y] for y in yrs]); w=w/w.sum()
    y1=force if force else int(rng.choice(yrs) if even else rng.choice(yrs,p=w)); y2=int(rng.integers(2016,2026)); y0=y1-1 if y1>2016 else int(rng.integers(2016,2026))
    f=np.zeros(len(D.days),bool)
    def put(yr,y,a,b):
        for k in range(int(hrs(f'{yr}-{a}-01')//24),int(hrs(f'{yr}-{b}-01')//24) if b<=12 else int(hrs(f'{yr+1}-01-01')//24)):
            x=D.days[k]; dd=28 if (x.month==2 and x.day==29) else x.day
            f[k]=D.hw.get(pd.Timestamp(y,x.month,dd),False)
    put(2026,y0,12,13); put(2027,y1,1,8); put(2027,y2,8,13); y3=int(rng.integers(2016,2027)); put(2028,y3,1,3)
    return f,y1,y2
def weather(D,rng):
    w=np.zeros(len(D.days)); k0=int(hrs('2026-11-30')//24)
    for k in range(k0,len(w)): w[k]=rng.choice(D.wx[D.mon[k]])
    return w
CUT=6*195*35/12*62.4/2000                         # st per barge for 6 in of draft; see Draft sheet
G=None
def _init(inp): 
    global G; G=load(inp)
def one(a):
    seed,kw=a; D=G; V=vessels_2027(D)
    env,ra,rng=[np.random.default_rng([seed,k]) for k in (1,2,3)]   # separate streams so cases share rivers, weather and arrivals
    if kw.get('n27'): V=rescale(V,kw['n27'])
    V=[x for x in V if x[0] not in kw.get('drop',[])]
    for x in kw.get('extra',[]): V=V+[tuple(x)]
    f,y1,y2=river_2027(D,env,kw.get('force'),kw.get('even',False)); wx=weather(D,env)
    a0,b0=hrs(kw.get('cut_from','2026-12-30')),hrs(kw.get('cut_to','2027-06-29')); pc=lambda h: CUT if a0<=h<b0 else 0.
    fn=[hrs('2026-11-30 15:05')]+[None]*(len(V)-1)          # TW26-041 had arrived when the log closed
    og=None
    if kw.get('outage'): s=hrs('2027-01-05')+env.random()*340*24; og=(s,s+kw['outage']*24)
    r=simulate(D,rng,ra,V,f,wx,pc,M27-1,NM,fn,og)
    r.update(y1=y1,y2=y2,seed=seed,hwd=np.array([f[int(hrs(x)//24):int(hrs(x+pd.offsets.MonthBegin(1))//24)].sum() for x in pd.date_range('2026-12-01','2028-01-01',freq='MS')]))
    z=[(x[1],x[2],x[3],x[4]) for x in r.pop('dtl')]; r['wait']=np.array([(x[1]-x[0])/24 for x in z],dtype='f4'); r['berth']=np.array([(x[2]-x[1])/24 for x in z],dtype='f4'); r['demv']=np.array([x[3] for x in z],dtype='f4')
    if not kw.get('share'): r.pop('share')
    return r
def run(inp,n,seed=1,**kw):
    with Pool(initializer=_init,initargs=(inp,)) as p: return p.map(one,[(seed*1_000_000+i,kw) for i in range(n)],chunksize=20)

# ---------------- prices used only for the spread of the year's total (the workbook re-prices the forecast itself) -----
DIESEL_HIST=[3.31,3.38,3.42,3.36,3.29,3.25,3.31,3.42,3.45,3.47,3.43,3.46,3.41,3.37,3.40,3.49,3.58,3.63,3.66,3.61,3.58,3.62,3.64,3.57]
DIESEL_LAG=np.array([3.52,3.50,3.54,3.60,3.64,3.66,3.65,3.63,3.66,3.70,3.68,3.62])   # Dec 2026 .. Nov 2027, sets Jan .. Dec surcharge
_F=.6*169.9/164.2+.4*152.1/148.6; TOW=round(11790*_F); ASSIST=round(3250*_F)
R1=np.array([5.98,5.34,4.81]); R2=np.round(R1*1.029+1e-9,2); REH=np.array([3.25]*6+[round(3.25*1.029+1e-9,2)]*6)
WHARF=np.array([1.49]*9+[1.55]*3); MDAYS=np.array([31,28,31,30,31,30,31,31,30,31,30,31]); HIRE,SUPP=388.,620.
CYTD_NOV=209050.2+245867.8+180827.9+210394.6+163804.9     # short tons discharged Jul-Nov 2026, GL 5410
DOCK_FIX,DOCK_VAR,DOCK_SE=299025.956*1.03**2,1.043*1.03**2,5540*1.03**2     # 'Dock cost fit' sheet
FLEETS=[24,30,36,42,48,54,60]; NOM=30
def stack(r,k): return np.array([x[k] for x in r])
def tier(c0,c1,r):
    b=[0,1.5e6,2.5e6,1e12]; return sum(r[k]*np.clip(np.minimum(c1,b[k+1])-np.maximum(c0,b[k]),0,None) for k in range(3))
def fsc(p): return .008*np.maximum(0,np.floor(np.round((p-2.70)/.05,6)))
def cost(r,N=NOM,random=False):
    n=len(r); st=stack(r,'st'); T=st[:,1:13]; L={}
    c=np.cumsum(np.c_[CYTD_NOV+st[:,0],T[:,:6]],1); c2=np.cumsum(np.c_[np.zeros(n),T[:,6:]],1)
    L['5410']=np.c_[tier(c[:,:-1],c[:,1:],R1),tier(c2[:,:-1],c2[:,1:],R2)]
    L['5412']=stack(r,'gr')[:,1:13]*REH; L['5415']=T*WHARF
    L['5420']=stack(r,'tows')[:,1:13]*TOW; L['5422']=stack(r,'assist')[:,1:13]*ASSIST
    p=DIESEL_LAG; nz=0
    if random:
        g=np.random.default_rng(99); p=p+np.cumsum(g.normal(0,np.diff(DIESEL_HIST).std(ddof=1),(n,12)),1); nz=g.normal(0,DOCK_SE,(n,12))
    L['5424']=L['5420']*fsc(p); L['5430']=np.tile(N*MDAYS*HIRE,(n,1)); L['5432']=np.maximum(0,stack(r,'bd')[:,1:13]-N*MDAYS)*SUPP
    L['5440']=stack(r,'dem')[:,1:13]; L['5450']=DOCK_FIX+DOCK_VAR*stack(r,'unl')[:,1:13]+nz
    return L
def total(L): return sum(x.sum(1) for x in L.values())
def qbins(a,k): return np.array([x.mean() for x in np.array_split(np.sort(a),k)])

SHIP=62000.                      # one ship-equivalent, short tons
MONTHS=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
CASES=[  # name, replications, settings
 ('base',10000,dict(share=True)),
 ('nocut',3000,dict(cut_from='2030-01-01',cut_to='2030-01-02')),
 ('nocut2026',3000,dict(cut_from='2030-01-01',cut_to='2030-01-02',force=2026)),
 ('latedredge',2000,dict(cut_to='2028-06-01')),('outage7',3000,dict(outage=7)),
 ('mix_mayoct',3000,dict(extra=[('A1','CFR-KM-27',hrs('2027-05-24'),52000.),('A2','CFR-KM-27',hrs('2027-10-18'),53000.)]))
 ]+[(f'n{k}',2000,dict(n27=k)) for k in (50,53,56,59,65,68,71)]+[
 ('mix_2mar',3000,dict(extra=[('A1','COA-AR-19-27',hrs('2027-03-04'),56300.),('A2','COA-AR-19-27',hrs('2027-03-18'),56300.)])),
 ('mix_d2apr',3000,dict(drop=['TW27-020','TW27-022']))]
def month_cases(D):
    out=[]; P=D.prog
    for m in range(1,13):
        lo=hrs(f'2027-{m:02d}-06'); out.append((f'add{m:02d}',2000,dict(extra=[('ADD','COA-AR-19-27',lo,56300.)])))
        c=P[P.v.str.startswith('TW27')&(P.ch=='COA-AR-19-27')]; i=int(np.argmin([abs(hrs(x)-lo) for x in c.lo])); out.append((f'drop{m:02d}',2000,dict(drop=[c.v.iloc[i]])))
    return out

def grid(get,D):
    """Lay the results out exactly as the workbook's 'Sim results' sheet (columns C=Dec 2026, D..O=Jan..Dec 2027, P=year)."""
    G_=[]; pos={}
    def row(*x): G_.append(list(x)); return len(G_)
    b=get('base'); n=len(b)
    row('Simulation results (worked out outside Excel; pasted as values)')
    row(f'{n:,} simulated years of the revision 4 program. Method, test against 2025-26 and expiry rules: see "Read me". Re-run with slab_simulation.py and paste the new file over this sheet at A1.')
    row()
    row('1. Expected monthly drivers, revision 4 program','Unit','Dec 2026',*[m+' 2027' for m in MONTHS],'Year 2027')
    def drv(key,lab,unit,a,yr=True):
        pos[key]=row(lab,unit,*[float(x) for x in a[:13]],float(np.sum(a[1:13])) if yr else None)
    mn=lambda k: stack(b,k).mean(0)
    T=mn('st'); drv('T','Short tons discharged','st',T); drv('gr','Short tons landed on the apron','st',mn('gr')); drv('loads','Barge loads departing','loads',mn('loads')); drv('tows','Tows departing','tows',mn('tows'))
    drv('assist','Tows departing on a restricted day','tows',mn('assist')); drv('unl','Short tons unloaded at the Mill Dock','st',mn('unl')); drv('bd','Barge-days used','barge-days',mn('bd'))
    drv('demAR','Demurrage less despatch - Aroeira ships','USD',mn('demAR')); drv('demPN','Demurrage less despatch - Panuco ships','USD',mn('demPN')); drv('demKM','Demurrage less despatch - Kestrel ships','USD',mn('demKM'))
    drv('desp','  of which despatch earned (all ships)','USD',mn('desp')); drv('hwd','Restricted days on the river','days',mn('hwd')); drv('ships','Ships completing discharge','ships',mn('dem_n')); drv('dockwait','Barge-days lost waiting behind the 365,000 t/month dock limit','barge-days',mn('dockwait'))
    row()
    B2={k:stack(b[:2000],k)[:,1:13].mean(0) for k in ('st','dem','bd')}
    def effect(c):
        r=get(c); x=abs((stack(r,'st')[:,1:13].mean(0)-B2['st']).sum())/SHIP
        return (stack(r,'dem')[:,1:13].mean(0)-B2['dem'])/x,(stack(r,'bd')[:,1:13].mean(0)-B2['bd'])/x
    E={s:[effect(f'{s}{m:02d}') for m in range(1,13)] for s in ('add','drop')}
    for key,s,j,lab in (('demP','add',0,'2a. Demurrage added, USD, by ONE EXTRA ship-equivalent (62,000 st)'),('demM','drop',0,'2b. Demurrage change, USD, from ONE SHIP-EQUIVALENT FEWER'),('bdP','add',1,'2c. Barge-days added by ONE EXTRA ship-equivalent'),('bdM','drop',1,'2d. Barge-days change from ONE SHIP-EQUIVALENT FEWER')):
        row(lab+' - column = month the ship is added or dropped, row = month the effect lands','','',*MONTHS); pos[key]=len(G_)+1
        for k in range(12): row(MONTHS[k],'','',*[float(E[s][m][j][k]) for m in range(12)])
        row()
    # convexity
    row('3. Multiplier when several ships are added or dropped','Net ships','Demurrage','Barge-days','Checked against'); pos['phi']=len(G_)+1
    pts=[]
    for k in (50,53,56,59,65,68,71):
        r=get(f'n{k}'); dT=stack(r,'st')[:,1:13].mean(0)-B2['st']; s='add' if dT.sum()>0 else 'drop'; x=dT/SHIP
        li=[sum((E['add'] if x[m]>0 else E['drop'])[m][j].sum()*abs(x[m]) for m in range(12)) for j in (0,1)]
        pts.append((float(x.sum()),float((stack(r,'dem')[:,1:13].mean(0)-B2['dem']).sum()/li[0]),float((stack(r,'bd')[:,1:13].mean(0)-B2['bd']).sum()/li[1]),f'{k} ships evenly re-spaced'))
    i59=[i for i,p in enumerate(pts) if p[3].startswith('59')][0]; p=pts[i59]; pts[i59]=(p[0],1.3,1.0,'59 ships re-spaced (1.84) averaged with two April ships simply dropped (0.71)')
    pts+= [(-1.,1.,1.,'single ships'),(1.,1.,1.,'single ships')]; pts.sort(); row('',-999.,pts[0][1],pts[0][2],'held flat below the tested range')
    for p in pts: row('',*p)
    row('',999.,pts[-1][1],pts[-1][2],'held flat above the tested range'); pos['phiN']=len(pts)+2; row()
    # bins
    row('4. Barge-days in the month: 100 equally likely outcomes','','',*MONTHS); pos['bins']=len(G_)+1; bb=np.array([qbins(stack(b,'bd')[:,m],100) for m in range(1,13)]).T
    for i,x in enumerate(bb): row(f'outcome {i+1}','','',*[float(y) for y in x])
    row()
    # distribution
    row("5. Year's total cost: 200 equally likely outcomes, USD, at plan prices",'','',*[f'{N} barges' for N in FLEETS]); pos['distH']=len(G_); pos['dist']=len(G_)+1
    tt={N:total(cost(b,N,True)) for N in FLEETS}; qq=np.array([qbins(tt[N],200) for N in FLEETS]).T
    for i,x in enumerate(qq): row(f'outcome {i+1}','','',*[float(y) for y in x])
    pos['pct']=len(G_)+1; row('Average of all simulated years','','',*[float(tt[N].mean()) for N in FLEETS])
    for q in (10,50,80,90): row(f'{q}th percentile of all simulated years','','',*[float(np.percentile(tt[N],q)) for N in FLEETS])
    row('Share of simulated years above the average','','',*[float((tt[N]>tt[N].mean()).mean()) for N in FLEETS]); row()
    # river years
    Lb=cost(b); t0=total(Lb); y=np.array([x['y1'] for x in b]); ja=stack(b,'hwd')[:,1:5].sum(1)
    row('6. Cost of 2027 if January-July repeats a past river year, USD','Chance used','Restricted days Jan-Apr','Total cost','Against forecast','Demurrage','All other lines'); pos['river']=len(G_)+1
    for q in sorted(D.wt,key=lambda q:D.ja[q]):
        m=y==q; row(int(q),float(D.wt[q]),float(D.ja[q]),float(t0[m].mean()),float(t0[m].mean()-t0.mean()),float(Lb['5440'].sum(1)[m].mean()-Lb['5440'].sum(1).mean()),float((t0-Lb['5440'].sum(1))[m].mean()-(t0-Lb['5440'].sum(1)).mean()))
    row()
    # case differences by line, paired on the same simulated years
    keys=list(Lb); row('7. Other cases: change from the forecast by account, USD (same simulated years)','Change in tons',*keys,'Total'); pos['case']=len(G_)+1; pos['caseN']={}
    lab={'nocut':'No draft limit at the dock all year','nocut2026':'No draft limit and the 2026 river again','latedredge':'Dredging not finished in 2027: 9-0 all year','outage7':'Berth 2 East closed for seven days, random date','mix_mayoct':'The two withdrawn Kestrel ships come back',
         'n50':'50 ships','n53':'53 ships','n56':'56 ships','n59':'59 ships','n65':'65 ships','n68':'68 ships','n71':'71 ships','mix_2mar':'Two extra ships in March','mix_d2apr':'Two April ships dropped'}
    for c in lab:
        r=get(c); k=len(r); L=cost(r); B={j:Lb[j][:k].sum(1).mean() for j in keys}; d=[float(L[j].sum(1).mean()-B[j]) for j in keys]
        pos['caseN'][c]=row(lab[c],float(stack(r,'st')[:,1:13].sum(1).mean()-stack(b[:k],'st')[:,1:13].sum(1).mean()),*d,float(sum(d)))
    row()
    row('8. Barge hire plus supplementary, USD, if the year brings a different number of ships','','',*[f'{N} barges' for N in FLEETS]); pos['nom']=len(G_)+1
    for c,nn in (('n50',50),('n53',53),('n56',56),('n59',59),('base',62),('n65',65),('n68',68),('latedredge','62, 9-0 all year')):
        r=get(c); row(f'{nn} ships','','',*[float((cost(r,N)['5430']+cost(r,N)['5432']).sum(1).mean()) for N in FLEETS])
    row()
    row('9. Spread of barge hire plus supplementary at 62 ships, USD','','',*[f'{N} barges' for N in FLEETS]); pos['nomsp']=len(G_)+1
    h={N:(cost(b,N)['5430']+cost(b,N)['5432']).sum(1) for N in FLEETS}
    for q in (10,50,90): row(f'{q}th percentile','','',*[float(np.percentile(h[N],q)) for N in FLEETS])
    row('Share of simulated years in which this number is cheaper than 30','','',*[float((h[N]<h[30]).mean()) for N in FLEETS])
    sh={}
    for x in b:
        for (v,m),q in x['share'].items(): sh[(v,m)]=sh.get((v,m),0)+q/n
    mt={x.v:x.mt for x in D.prog.itertuples()}; row()
    row("10. Share of each ship's cargo expected to be discharged in each month (copy into the Ships sheet)",'','Dec 2026',*[m+' 2027' for m in MONTHS]); pos['share']=len(G_)+1
    for v in mt: row(v,'',*[float(sh.get((v,m),0)/mt[v]) for m in range(13)])
    stats=dict(mean=float(tt[NOM].mean()),p80=float(np.percentile(tt[NOM],80)),p10=float(np.percentile(tt[NOM],10)),p50=float(np.percentile(tt[NOM],50)),p90=float(np.percentile(tt[NOM],90)),p95=float(np.percentile(tt[NOM],95)),above=float((tt[NOM]>tt[NOM].mean()).mean()),wait=float(np.mean([x['wait'][5:].mean() for x in b])),unlP=(stack(b,'unl')[:,1:13]>350000).mean(0).tolist())
    return G_,pos,stats
if __name__=='__main__':
    import csv,time
    if len(sys.argv)<3: sys.exit('usage: python3 slab_simulation.py <folder with the source files> <output csv> [scale, default 1.0; 0.05 for a quick trial]')
    inp,out=sys.argv[1],sys.argv[2]; sc=float(sys.argv[3]) if len(sys.argv)>3 else 1.; D=load(inp); R={}
    for c,n,kw in CASES+month_cases(D):
        t=time.time(); R[c]=run(inp,max(60,int(n*sc)),seed=7,**kw); print(c,len(R[c]),f'{time.time()-t:.0f}s',flush=True)
    g_,_,s=grid(lambda c:R[c],D)
    with open(out,'w',newline='') as f: csv.writer(f).writerows(g_)
    print('expected total at plan prices',round(s['mean']),' 80th percentile',round(s['p80']),' reserve',round(s['p80']-s['mean']))
```
