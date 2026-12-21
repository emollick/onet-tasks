# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FUS\_Control\_Figures\_2026-03.xlsx

[Open the file](output/FUS_Control_Figures_2026-03.xlsx) · Excel workbook, 606 KB

**Sheet: Read me**

| Fleet Utilization Scorecard: March 2026 control figures |   |
|---|---|
| Purpose | Firm March figures for testing the build of BI-TDD-014 v1.0. Section 11 of the design says which test uses which sheet. |
| Two sets | A, as closed: the RentLedger extract of 8 April 2026, 8:00 pm, the evening March closed. B, as corrected: the extract of 17 April 2026, 8:00 pm. |
| Why two | The design keeps two answers for a closed month: the figure that was closed and is paid on, which never changes, and the history with later corrections. |
| How to use it | Load an extract workbook into the staging tables, run the procedures with that data date, and compare with the Control sheet. If a branch is out, go to Branch\_Day to find the day, then Machine\_Month or Rent\_Line to find the row. |
|   | Do not compare with the live replica. Corrections keyed after 17 April will have moved it away from set B. |
| Sheet | What is in it |
| Control | M1 to M5 by branch and company, both sets, with the change between them and the tolerances |
| Ledger tie | Set A rent by ledger account and branch against Sara Lewis's March accounts |
| Old to new | From the Excel scorecard to the new figures, one change at a time, and the paid March figures to load |
| By class | The same measures for each of the 23 classes |
| P3 and P4 | Counts and totals for the cross-branch page and the morning list |
| Corrections | The 71 rows keyed between 9 and 17 April that move March |
| Branch\_Day | 7 branches by 31 days, both sets |
| Machine\_Month | Each own machine with its on-rent days as a string of 31 |
| Rent\_Line | Each contract line and machine with its rent by account |
| Rules used |   |
| Fleet | OWN and LSE only. In from the in-service date, out from the disposal date. Down machines count. The branch is the one that had checked the machine in at close of day; in transit it stays with the sender. |
| On rent | Out on or before the day and not yet called off at midnight local time. Check-in is not used. UTC is turned to Central time, with daylight saving from 8 March. |
| Rent by day | Invoice or credit amount divided by the days it covers, both ends included. Days not yet invoiced: the line rate over 1, 7 or 28. |
| Rent by machine | The machine on the job at close of that day. Out and off on the same day: that machine, one day. |
| Dollar utilization | Rent on our own machines, times 365, over 31, over fleet OEC. |
| Re-rent | Left out everywhere except the P4 list. |
| Colors | Blue figures are typed from a source document. Black totals are formulas. The three working sheets hold values worked from the extracts, with formulas for the totals on each row. |

**Sheet: Control**

| Control figures, March 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Two sets. Load the matching extract into staging, run the procedures, and compare. Do not compare with the live replica: corrections keyed after 17 April will have moved it. |   |   |   |   |   |   |   |   |   |
| Set A. March as closed: RentLedger at 8:00 pm on 8 April |   |   |   |   |   |   |   |   |   |
| This is what usp\_Load\_CloseMonth and usp\_Load\_Scorecard must give for March from the 8 April extract. Revenue agrees to the ledger. |   |   |   |   |   |   |   |   |   |
| Branch | M1 Fleet OEC (\$) | OEC on rent (\$, daily average) | M2 Time utilization | Rent earned in March (\$) | Credits for earlier months (\$) | M3 Rental revenue, our machines (\$) | M4 Dollar utilization | M5 Rank | Rent written by the branch (\$) |
| Duluth | 43,768,119.35 | 25,529,492.42 | 0.5833 | 1,165,009.13 | -1762.5 | 1,163,246.63 | 0.3129 | 1 | 1,189,263.79 |
| Superior | 27922090 | 14,291,155.81 | 0.5118 | 648581 | -258 | 648323 | 0.2734 | 2 | 633652 |
| Cloquet | 15,825,589.68 | 7,072,056.61 | 0.4469 | 348358 | -490.71 | 347867 | 0.2588 | 5 | 360648 |
| Hibbing | 17,627,717.26 | 8826160 | 0.5007 | 409124 | -1154.83 | 407969 | 0.2725 | 3 | 378818 |
| Grand Rapids | 15,164,204.68 | 6,728,967.42 | 0.4437 | 312578 | -126.43 | 312452 | 0.2426 | 6 | 354960 |
| Ashland | 5,913,268.55 | 2,206,340.16 | 0.3731 | 117796 | 0 | 117796 | 0.2345 | 7 | 127255 |
| Brainerd | 24,036,226.13 | 11,689,658.55 | 0.4863 | 552513 | -1173.5 | 551339 | 0.2701 | 4 | 504395 |
| Company | 150,257,215.65 | 76,343,830.97 | 0.5081 | 3,553,958.34 | -4965.97 | 3,548,992.37 | 0.2781 |   | 3,548,992.37 |
| Set B. March as corrected: RentLedger at 8:00 pm on 17 April |   |   |   |   |   |   |   |   |   |
| This is what mart.FactBranchDay must give for March from the 17 April extract. Every correction sits on the day it belongs to, so there is no line for earlier months. |   |   |   |   |   |   |   |   |   |
| Branch | M1 Fleet OEC (\$) | OEC on rent (\$, daily average) | M2 Time utilization | Rent earned in March (\$) | Credits for earlier months (\$) | M3 Rental revenue, our machines (\$) | M4 Dollar utilization | M5 Rank | Rent written by the branch (\$) |
| Duluth | 43,768,119.35 | 25,163,815.81 | 0.5749 | 1,148,470.91 | 0 | 1,148,470.91 | 0.309 | 1 | 1,177,443.97 |
| Superior | 27922090 | 14,106,748.06 | 0.5052 | 641432 | 0 | 641432 | 0.2705 | 2 | 627473 |
| Cloquet | 15,825,589.68 | 7,036,645.65 | 0.4446 | 346604 | 0 | 346604 | 0.2579 | 6 | 358782 |
| Hibbing | 17,627,717.26 | 8,094,138.23 | 0.4592 | 382477 | 0 | 382477 | 0.2555 | 4 | 352555 |
| Grand Rapids | 15,164,204.68 | 6,777,875.97 | 0.447 | 312696 | 0 | 312696 | 0.2428 | 5 | 350833 |
| Ashland | 5,913,268.55 | 2,233,831.77 | 0.3778 | 118113 | 0 | 118113 | 0.2352 | 7 | 126598 |
| Brainerd | 24,036,226.13 | 11,284,808.87 | 0.4695 | 538318 | 0 | 538318 | 0.2637 | 3 | 494425 |
| Company | 150,257,215.65 | 74,697,864.35 | 0.4971 | 3,488,110.66 | 0 | 3,488,110.66 | 0.2733 |   | 3,488,110.66 |
| Change from A to B |   |   |   |   |   |   |   |   |   |
| Branch | M1 Fleet OEC (\$) | OEC on rent (\$, daily average) | M2 (points) | Rent earned in March (\$) |   | M3 (\$) | M4 (points) | M5 A to B | Rent written (\$) |
| Duluth | 0 | -365677 | -0.8355 | -16538.2 |   | -14775.7 | -0.3975 | 1 to 1 | -11819.8 |
| Superior | 0 | -184408 | -0.6604 | -7149.27 |   | -6891.27 | -0.2906 | 2 to 2 | -6178.87 |
| Cloquet | 0 | -35411 | -0.2238 | -1754.21 |   | -1263.5 | -0.094 | 5 to 6 | -1865.94 |
| Hibbing | 0 | -732022 | -4.1527 | -26646.5 |   | -25491.7 | -1.7027 | 3 to 4 | -26262.7 |
| Grand Rapids | 0 | 48908.5 | 0.3225 | 118.332 |   | 244.762 | 0.019 | 6 to 5 | -4126.96 |
| Ashland | 0 | 27491.6 | 0.4649 | 316.629 |   | 316.629 | 0.063 | 7 to 7 | -657.371 |
| Brainerd | 0 | -404850 | -1.6843 | -14194.5 |   | -13021 | -0.6378 | 4 to 3 | -9970.09 |
| Company | 0 | -1,645,966.61 | -1.0954 | -65847.7 |   | -60881.7 | -0.4771 |   | -60881.7 |
| How close the build must be |   |   |   |   |   |   |   |   |   |
| Measure | Allowed difference |   |   |   |   |   |   |   |   |
| M1, OEC on rent | \$1 |   |   |   |   |   |   |   |   |
| M2, M4 | 0.01 point |   |   |   |   |   |   |   |   |
| M3, rent written | \$1 |   |   |   |   |   |   |   |   |
| M5 | None |   |   |   |   |   |   |   |   |
| Checks inside this workbook (all should read 0.00, within a cent or two) |   |   |   |   |   |   |   |   |   |
| Set A rent earned: day sheet less line sheet |   |   |   |   |   | 0 |   |   |   |
| Set B rent earned: day sheet less line sheet |   |   |   |   |   | 0 |   |   |   |
| Set A rent on our machines less rent written (company) |   |   |   |   |   | 0 |   |   |   |
| Set B rent on our machines less rent written (company) |   |   |   |   |   | 0 |   |   |   |
| Fleet OEC: day sheet less machine sheet |   |   |   |   |   | 0 |   |   |   |
| Set A OEC on rent: day sheet less machine sheet |   |   |   |   |   | 0 |   |   |   |
| Set B OEC on rent: day sheet less machine sheet |   |   |   |   |   | 0 |   |   |   |
| Change in OEC on rent less the list on Corrections |   |   |   |   |   | 0 |   |   |   |
| Set A rent written less Sara Lewis's ledger |   |   |   |   |   | 0 |   |   |   |

**Sheet: Ledger tie**

| Set A rent against the March ledger |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Branch here is the branch that wrote the contract, as in the ledger. Ledger figures in blue are typed from Sara Lewis's revenue accounts for 03/2026, closed 8 April. |   |   |   |   |   |   |   |   |   |
| Account 4020 (re-rent) is left out of the report and is not compared. |   |   |   |   |   |   |   |   |   |
| From RentLedger, 8 April extract |   |   |   |   |   |   |   |   |   |
| Account | What it is | DUL | SUP | CLQ | HIB | GRR | ASH | BRD | Total |
| 4010 | Invoiced in March | 1,153,022.54 | 640740 | 367960 | 418456 | 385258 | 159530 | 523724 | 3,648,690.42 |
| 4011 | Earned to 31 March, not yet invoiced | 466722 | 247468 | 133883 | 156491 | 121100 | 40228.1 | 172165 | 1,338,057.19 |
| 4012 | Reversal of the February accrual | -428719 | -254298 | -140704 | -194975 | -150286 | -72503.2 | -191306 | -1,432,789.27 |
| 4019 | Credits posted in March for earlier months | -1762.5 | -258 | -490.71 | -1154.83 | -1112.43 | 0 | -187.5 | -4965.97 |
|   | Rental revenue, own fleet | 1,189,263.79 | 633652 | 360648 | 378818 | 354960 | 127255 | 504395 | 3,548,992.37 |
| From the ledger |   |   |   |   |   |   |   |   |   |
| Account | What it is | DUL | SUP | CLQ | HIB | GRR | ASH | BRD | Total |
| 4010 | Invoiced in March | 1,153,022.54 | 640740 | 367960 | 418456 | 385258 | 159530 | 523724 | 3,648,690.42 |
| 4011 | Earned to 31 March, not yet invoiced | 466722 | 247468 | 133883 | 156491 | 121100 | 40228.1 | 172165 | 1,338,057.20 |
| 4012 | Reversal of the February accrual | -428719 | -254298 | -140704 | -194975 | -150286 | -72503.2 | -191306 | -1,432,789.28 |
| 4019 | Credits posted in March for earlier months | -1762.5 | -258 | -490.71 | -1154.83 | -1112.43 | 0 | -187.5 | -4965.97 |
|   | Rental revenue, own fleet | 1,189,263.79 | 633652 | 360648 | 378818 | 354960 | 127255 | 504395 | 3,548,992.37 |
| Difference (report less ledger) |   |   |   |   |   |   |   |   |   |
| Account | What it is | DUL | SUP | CLQ | HIB | GRR | ASH | BRD | Total |
| 4010 | Invoiced in March | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4011 | Earned to 31 March, not yet invoiced | 0 | 0 | 0 | -0.01 | 0 | 0 | 0 | -0.01 |
| 4012 | Reversal of the February accrual | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.01 |
| 4019 | Credits posted in March for earlier months | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | Rental revenue, own fleet | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A cent here and there is rounding: the ledger rounds each posting and the report does not. |   |   |   |   |   |   |   |   |   |
| The same rent by the branch that owns the machine (M3, set A) |   |   |   |   |   |   |   |   |   |
|   | What it is | DUL | SUP | CLQ | HIB | GRR | ASH | BRD | Total |
|   | Rental revenue, own fleet | 1,163,246.63 | 648323 | 347867 | 407969 | 312452 | 117796 | 551339 | 3,548,992.37 |
|   | More or (less) than the branch wrote | -26017.2 | 14670.5 | -12781.2 | 29150.7 | -42508 | -9458.99 | 46944.2 | 0 |

**Sheet: Old to new**

| Why March does not match the Excel scorecard |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The Excel scorecard showed 56.4% for the company. The definitions signed on 12 March give 50.8% from the same RentLedger data. Each column changes one thing. |   |   |   |   |   |   |   |   |
| Time utilization, step by step |   |   |   |   |   |   |   |   |
| Branch | 1. Excel scorecard (4 Fridays, check-in) | 2. Add machines since sold; use the branch of the day | 3. Every day, not Fridays | 4. Off rent when called off = set A | 5. Corrections keyed 9 to 17 April = set B | Change, 1 to 4 (points) | At 48%: Excel | At 48%: set A |
| Duluth | 0.611 | 0.6345 | 0.6246 | 0.5833 | 0.5749 | -2.7748 | Met | Met |
| Superior | 0.5578 | 0.5692 | 0.557 | 0.5118 | 0.5052 | -4.6016 | Met | Met |
| Cloquet | 0.4859 | 0.4871 | 0.4954 | 0.4469 | 0.4446 | -3.8977 | Met | Not met |
| Hibbing | 0.6388 | 0.5791 | 0.5739 | 0.5007 | 0.4592 | -13.8105 | Met | Met |
| Grand Rapids | 0.5227 | 0.4971 | 0.4988 | 0.4437 | 0.447 | -7.8993 | Met | Not met |
| Ashland | 0.4942 | 0.4237 | 0.4351 | 0.3731 | 0.3778 | -12.1106 | Met | Not met |
| Brainerd | 0.5243 | 0.5482 | 0.5424 | 0.4863 | 0.4695 | -3.7931 | Met | Met |
| Company | 0.5641 | 0.5646 | 0.5592 | 0.5081 | 0.4971 | -5.6059 | 7 of 7 | 4 of 7 |
| Step 1 was rebuilt from the 8 April extract and gives every figure on the published scorecard. |   |   |   |   |   |   |   |   |
| Published Excel scorecard, March 2026. Load these rows into mart.ScorecardMonth as Basis EXCEL: they are the paid figures. |   |   |   |   |   |   |   |   |
| Branch | Fleet OEC (\$) | OEC on rent (\$) | Time utilization | Rank | Rent invoiced (\$) | Dollar utilization | Gate (48%) | AnnualRent to load (\$) |
| Duluth | 46207871 | 28234738 | 0.611 | 2 | 1151260 | 0.299 | Met | 13815120 |
| Superior | 28369891 | 15825832 | 0.5578 | 3 | 640482 | 0.2709 | Met | 7685784 |
| Cloquet | 15411189 | 7487555 | 0.4859 | 7 | 367469 | 0.2861 | Met | 4409628 |
| Hibbing | 14922716 | 9532674 | 0.6388 | 1 | 417302 | 0.3356 | Met | 5007624 |
| Grand Rapids | 13742459 | 7183646 | 0.5227 | 5 | 384145 | 0.3354 | Met | 4609740 |
| Ashland | 4644555 | 2295445 | 0.4942 | 6 | 159530 | 0.4122 | Met | 1914360 |
| Brainerd | 25108639 | 13163596 | 0.5243 | 4 | 523536 | 0.2502 | Met | 6282432 |
| Company | 148407320 | 83723486 | 0.5641 |   | 3643724 | 0.2946 |   | 43724688 |

**Sheet: By class**

| March 2026 by class of machine, company (page P2) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From the machine and line sheets. Same rules and tolerances as the Control sheet. |   |   |   |   |   |   |   |   |   |
|   |   | Set A, as closed |   |   |   | Set B, as corrected |   |   |   |
| Class | Description | Fleet OEC (\$) | Time utilization | Rental revenue (\$) | Dollar utilization | Fleet OEC (\$) | Time utilization | Rental revenue (\$) | Dollar utilization |
| AC18 | Air compressor 185 cfm | 2,895,507.26 | 0.4642 | 72783.1 | 0.296 | 2,895,507.26 | 0.4608 | 72134.6 | 0.2933 |
| BM45 | Articulating boom 45 ft | 10,262,268.71 | 0.5048 | 257566 | 0.2955 | 10,262,268.71 | 0.4977 | 253031 | 0.2903 |
| BM60 | Telescopic boom 60 ft | 8,894,736.77 | 0.5324 | 190322 | 0.2519 | 8,894,736.77 | 0.5067 | 182975 | 0.2422 |
| CT09 | Compact track loader | 16,969,049.84 | 0.4947 | 454668 | 0.3155 | 16,969,049.84 | 0.4864 | 450062 | 0.3123 |
| DZ10 | Dozer 100 hp | 8644770 | 0.5176 | 168887 | 0.23 | 8644770 | 0.517 | 169080 | 0.2303 |
| EX20 | Excavator 20 t | 8,256,564.19 | 0.5512 | 167961 | 0.2395 | 8,256,564.19 | 0.5306 | 162955 | 0.2324 |
| FL05 | Forklift 5k pneumatic | 2,291,378.39 | 0.6066 | 63585.4 | 0.3267 | 2,291,378.39 | 0.5932 | 62048.4 | 0.3188 |
| GH35 | Ground heater | 2746315 | 0.5069 | 65568.7 | 0.2811 | 2746315 | 0.4958 | 64739.1 | 0.2776 |
| GN10 | Generator 100 kW | 2,714,114.68 | 0.5445 | 64703.3 | 0.2807 | 2,714,114.68 | 0.5445 | 64703.3 | 0.2807 |
| GN25 | Generator 25 kW | 2,870,662.42 | 0.4863 | 65425.2 | 0.2683 | 2,870,662.42 | 0.4863 | 65381.2 | 0.2682 |
| LT04 | Light tower LED | 1,644,233.87 | 0.5233 | 54168.6 | 0.3879 | 1,644,233.87 | 0.5229 | 54306.5 | 0.3889 |
| MX35 | Mini excavator 3.5 t | 9,435,148.06 | 0.5323 | 260369 | 0.3249 | 9,435,148.06 | 0.526 | 256827 | 0.3205 |
| MX80 | Excavator 8 t | 10,220,432.26 | 0.4404 | 202548 | 0.2333 | 10,220,432.26 | 0.4202 | 194615 | 0.2242 |
| PC20 | Plate compactor | 332650 | 0.4916 | 15560.9 | 0.5508 | 332650 | 0.4916 | 15536.7 | 0.5499 |
| RL48 | Smooth drum roller 48 in | 3066100 | 0.4936 | 80623.8 | 0.3096 | 3066100 | 0.4936 | 80160.9 | 0.3078 |
| SL19 | Scissor lift 19 ft electric | 3,977,015.65 | 0.4396 | 133337 | 0.3948 | 3,977,015.65 | 0.4396 | 133445 | 0.3951 |
| SL26 | Scissor lift 26 ft electric | 4,131,554.52 | 0.4775 | 94883.6 | 0.2704 | 4,131,554.52 | 0.4733 | 94041.8 | 0.268 |
| SS07 | Skid steer 70 hp | 10,377,633.71 | 0.5569 | 295999 | 0.3358 | 10,377,633.71 | 0.5434 | 289599 | 0.3286 |
| TB08 | Trench box 8x20 | 943515 | 0.5278 | 35292.8 | 0.4404 | 943515 | 0.5239 | 35106 | 0.4381 |
| TH08 | Telehandler 8k | 15,902,407.42 | 0.4904 | 313554 | 0.2322 | 15,902,407.42 | 0.4668 | 301924 | 0.2235 |
| TH10 | Telehandler 10k | 12,479,252.90 | 0.4828 | 245870 | 0.232 | 12,479,252.90 | 0.4821 | 244853 | 0.231 |
| WL25 | Wheel loader 2.5 yd | 9090700 | 0.5321 | 188526 | 0.2442 | 9090700 | 0.5184 | 184517 | 0.239 |
| WP06 | Water pump 6 in diesel | 2111205 | 0.6095 | 56789.5 | 0.3167 | 2111205 | 0.6001 | 56067.5 | 0.3127 |
|   | Company | 150,257,215.65 | 0.5081 | 3,548,992.37 | 0.2781 | 150,257,215.65 | 0.4971 | 3,488,110.66 | 0.2733 |

**Sheet: P3 and P4**

| Cross-branch rentals and the morning list |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| P3: one row is one machine on one contract line, with rent earned in March. Own fleet only. P4: machines called off and not checked in at close of the extract day, re-rent included. |   |   |   |   |   |   |   |
|   |   | Set A, as closed |   |   | Set B, as corrected |   |   |
| Branch that wrote it | Branch that owns it | Rentals | Days on rent | Rent in March (\$) | Rentals | Days on rent | Rent in March (\$) |
| Duluth | Superior | 47 | 461 | 52987 | 50 | 477 | 54937 |
| Duluth | Cloquet | 40 | 420 | 48115.2 | 41 | 429 | 48567.2 |
| Duluth | Hibbing | 24 | 314 | 26500.6 | 24 | 314 | 26381.6 |
| Duluth | Grand Rapids | 2 | 16 | 2102.68 | 2 | 16 | 2102.68 |
| Duluth | Ashland | 1 | 3 | 132.857 | 2 | 19 | 1172.86 |
| Duluth | Brainerd | 0 | 0 | 0 | 1 | 12 | 880.714 |
| Superior | Duluth | 62 | 606 | 58929.6 | 62 | 606 | 58494.6 |
| Superior | Hibbing | 1 | 18 | 646.068 | 1 | 18 | 646.068 |
| Superior | Grand Rapids | 1 | 31 | 581.25 | 2 | 42 | 3744.64 |
| Superior | Ashland | 8 | 58 | 4174.72 | 8 | 58 | 4108.72 |
| Superior | Brainerd | 1 | 10 | 535.715 | 1 | 10 | 535.715 |
| Cloquet | Duluth | 40 | 487 | 41788 | 40 | 487 | 41788 |
| Cloquet | Superior | 1 | 6 | 1179.64 | 1 | 6 | 1179.64 |
| Cloquet | Ashland | 1 | 2 | 281.429 | 1 | 2 | 281.429 |
| Cloquet | Brainerd | 23 | 245 | 24776.6 | 23 | 245 | 24626.2 |
| Hibbing | Duluth | 2 | 34 | 2317.86 | 2 | 34 | 2317.86 |
| Hibbing | Superior | 1 | 10 | 225 | 1 | 10 | 225 |
| Hibbing | Grand Rapids | 15 | 162 | 15862.2 | 15 | 155 | 14972.2 |
| Hibbing | Brainerd | 1 | 18 | 80.3571 | 1 | 18 | 80.3571 |
| Grand Rapids | Duluth | 1 | 14 | 669.996 | 2 | 30 | 2352.85 |
| Grand Rapids | Superior | 1 | 31 | 7689.11 | 1 | 31 | 7689.11 |
| Grand Rapids | Cloquet | 3 | 47 | 6253.57 | 3 | 47 | 6253.57 |
| Grand Rapids | Hibbing | 25 | 250 | 20489.4 | 25 | 250 | 20489.4 |
| Grand Rapids | Brainerd | 32 | 276 | 36241.1 | 32 | 246 | 31395.7 |
| Ashland | Duluth | 1 | 3 | 115.714 | 1 | 3 | 115.714 |
| Ashland | Superior | 14 | 135 | 13932.3 | 14 | 135 | 13932.3 |
| Brainerd | Superior | 2 | 32 | 3524.82 | 2 | 32 | 3524.82 |
| Brainerd | Cloquet | 2 | 23 | 875.711 | 2 | 23 | 875.711 |
| Brainerd | Grand Rapids | 13 | 127 | 9303.04 | 13 | 127 | 9224.87 |
| All |   | 365 | 3839 | 380311 | 373 | 3882 | 382897 |
| P4, machines waiting to be picked up |   |   |   |   |   |   |   |
| Branch |   | Owned, 8 Apr | Written, 8 Apr |   | Owned, 17 Apr | Written, 17 Apr |   |
| Duluth |   | 31 | 28 |   | 24 | 23 |   |
| Superior |   | 21 | 21 |   | 9 | 8 |   |
| Cloquet |   | 5 | 5 |   | 8 | 9 |   |
| Hibbing |   | 32 | 29 |   | 29 | 30 |   |
| Grand Rapids |   | 16 | 19 |   | 15 | 13 |   |
| Ashland |   | 6 | 10 |   | 9 | 10 |   |
| Brainerd |   | 15 | 14 |   | 16 | 17 |   |
| Company |   | 126 | 126 |   | 110 | 110 |   |

**Sheet: Corrections**

| What was keyed between the two extracts and changes March |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 51 call-offs keyed late, 11 check-outs reversed (both rows gone from RentLedger) and 9 swaps keyed late. These 71 rows explain the whole change in OEC on rent between set A and set B. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Stamp moved" shows whether MODIFIED\_TS changed when the row did. A load that relies on it misses every "no". |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What happened | Contract | Line | Machine | Class | Owned by | Written by | Went out | Called off | ASSIGNMENT stamp moved | CONTRACT\_LINE stamp moved | March days changed | Change in OEC-days (\$) | Change in March rent on the line (\$) |
| Call-off keyed late | R26-08377 | 1 | 111326 | CT09 | BRD | BRD | 2026-01-19 10:20 | 2026-03-13 14:28 | no | no | -19 | -1380160 | -1710 |
| Call-off keyed late | R26-08219 | 1 | 110191 | BM60 | BRD | BRD | 2026-01-15 09:20 | 2026-03-16 08:55 | yes | yes | -16 | -1897120 | -1831.43 |
| Call-off keyed late | R26-08744 | 2 | 110614 | TH08 | BRD | GRR | 2026-01-27 08:39 | 2026-03-16 12:15 | yes | no | -16 | -1791600 | 0 |
| Call-off keyed late | R26-10641 | 2 | 110833 | EX20 | BRD | GRR | 2026-03-11 09:10 | 2026-03-18 14:36 | no | no | -14 | -3333610 | -3162.5 |
| Call-off keyed late | R26-09543 | 1 | 110743 | TH08 | BRD | BRD | 2026-02-13 07:27 | 2026-03-19 07:27 | yes | yes | -13 | -1442025 | -1553.03 |
| Call-off keyed late | R26-10909 | 2 | 110969 | BM45 | BRD | BRD | 2026-03-17 10:05 | 2026-03-19 08:44 | no | no | -13 | -979875 | -1155.6 |
| Call-off keyed late | R26-08418 | 2 | 110912 | SS07 | BRD | BRD | 2026-01-20 07:31 | 2026-03-25 08:00 | yes | yes | -7 | -342160 | -455.67 |
| Call-off keyed late | R26-09976 | 1 | 110209 | SS07 | BRD | BRD | 2026-02-24 15:55 | 2026-03-30 10:10 | no | no | -2 | -114790 | -163.22 |
| Call-off keyed late | R26-09892 | 1 | 105610 | SS07 | CLQ | CLQ | 2026-02-23 13:51 | 2026-03-11 13:51 | yes | yes | -21 | -1141350 | -1312.5 |
| Call-off keyed late | R26-11228 | 1 | 106021 | MX35 | CLQ | CLQ | 2026-03-24 14:20 | 2026-03-30 14:14 | no | no | -2 | -108100 | -146.78 |
| Call-off keyed late | R26-10961 | 1 | 105767 | BM45 | CLQ | CLQ | 2026-03-18 13:24 | 2026-03-30 14:49 | no | no | -2 | -173400 | -243.21 |
| Call-off keyed late | R25-06290 | 1 | 100605 | MX80 | DUL | DUL | 2025-12-06 08:52 | 2026-03-10 11:04 | yes | yes | -22 | -2493920 | -2962.14 |
| Call-off keyed late | R26-10172 | 1 | 107177 | TH08 | DUL | DUL | 2026-03-02 09:49 | 2026-03-13 08:44 | yes | yes | -19 | -2117930 | -1964.47 |
| Call-off keyed late | R26-10344 | 1 | 102143 | MX35 | DUL | DUL | 2026-03-05 16:00 | 2026-03-16 08:18 | yes | no | -16 | -900560 | 0 |
| Call-off keyed late | R26-10351 | 1 | 107688 | BM60 | DUL | DUL | 2026-03-05 15:30 | 2026-03-16 13:21 | yes | no | -16 | -1864640 | 0 |
| Call-off keyed late | R26-09933 | 1 | 103046 | SS07 | DUL | DUL | 2026-02-24 14:08 | 2026-03-18 13:04 | yes | yes | -14 | -781970 | -1092.5 |
| Call-off keyed late | R26-10550 | 1 | 101685 | SS07 | DUL | DUL | 2026-03-10 15:08 | 2026-03-20 10:27 | yes | no | -12 | -638400 | 0 |
| Call-off keyed late | R26-10603 | 2 | 102128 | CT09 | DUL | DUL | 2026-03-11 07:42 | 2026-03-25 08:53 | yes | yes | -7 | -550795 | -763.75 |
| Call-off keyed late | R26-08245 | 2 | 102814 | WP06 | DUL | DUL | 2026-01-16 13:31 | 2026-03-25 09:51 | yes | yes | -7 | -300825 | -437.5 |
| Call-off keyed late | R25-07395 | 1 | 102857 | SS07 | DUL | DUL | 2025-12-30 07:08 | 2026-03-25 13:54 | yes | no | -7 | -396060 | 0 |
| Call-off keyed late | R26-08774 | 2 | 111967 | SS07 | DUL | DUL | 2026-01-28 08:50 | 2026-03-30 09:43 | yes | yes | -2 | -100550 | -127.86 |
| Call-off keyed late | R26-09489 | 1 | 100988 | MX35 | DUL | DUL | 2026-02-13 10:01 | 2026-03-30 10:39 | yes | no | -2 | -112800 | 0 |
| Call-off keyed late | R26-10412 | 2 | 103182 | TH08 | DUL | DUL | 2026-03-06 08:02 | 2026-03-30 11:39 | yes | yes | -2 | -237560 | -242.86 |
| Call-off keyed late | R26-09912 | 1 | 109145 | CT09 | GRR | GRR | 2026-02-23 12:24 | 2026-03-23 10:00 | no | no | -9 | -745650 | -874.29 |
| Call-off keyed late | R25-07468 | 1 | 108833 | LT04 | GRR | SUP | 2026-02-25 11:56 | 2026-03-23 11:03 | yes | no | -9 | -123750 | 0 |
| Call-off keyed late | R26-09536 | 1 | 107936 | MX80 | GRR | HIB | 2026-02-13 14:11 | 2026-03-25 07:06 | no | no | -7 | -739375 | -890 |
| Call-off keyed late | R26-07889 | 1 | 107377 | BM60 | HIB | HIB | 2026-01-08 12:12 | 2026-03-09 10:08 | no | no | -23 | -2990115 | -3035.18 |
| Call-off keyed late | R26-08291 | 4 | 107877 | MX35 | HIB | HIB | 2026-01-16 11:01 | 2026-03-09 12:44 | no | no | -23 | -1265000 | -1840 |
| Call-off keyed late | R26-08916 | 1 | 107651 | SS07 | HIB | HIB | 2026-01-30 10:51 | 2026-03-12 13:33 | no | no | -20 | -1028300 | -1325 |
| Call-off keyed late | R26-08797 | 1 | 107682 | TH08 | HIB | HIB | 2026-01-28 10:56 | 2026-03-13 10:15 | no | no | -19 | -2250835 | -2327.5 |
| Call-off keyed late | R26-08986 | 1 | 106479 | MX80 | HIB | HIB | 2026-02-02 12:23 | 2026-03-16 07:47 | no | no | -16 | -1910320 | -2140 |
| Call-off keyed late | R26-08040 | 1 | 106130 | MX80 | HIB | HIB | 2026-01-12 11:20 | 2026-03-20 07:46 | no | no | -12 | -1268820 | -1525.72 |
| Call-off keyed late | R26-10748 | 1 | 106747 | FL05 | HIB | HIB | 2026-03-13 10:05 | 2026-03-20 10:03 | yes | yes | -12 | -376380 | -475.71 |
| Call-off keyed late | R26-10686 | 3 | 106830 | WL25 | HIB | HIB | 2026-03-12 12:30 | 2026-03-20 11:16 | no | no | -12 | -2278440 | -2185.72 |
| Call-off keyed late | R26-10058 | 3 | 106478 | CT09 | HIB | HIB | 2026-02-26 12:50 | 2026-03-23 13:45 | no | no | -9 | -697950 | -1014.11 |
| Call-off keyed late | R26-10824 | 1 | 106092 | TH08 | HIB | HIB | 2026-03-16 15:03 | 2026-03-23 14:39 | no | no | -9 | -1054845 | -1203.81 |
| Call-off keyed late | R26-09160 | 4 | 106585 | SS07 | HIB | HIB | 2026-02-05 09:07 | 2026-03-23 16:20 | no | no | -9 | -427275 | -623.57 |
| Call-off keyed late | R26-09731 | 1 | 106408 | WP06 | HIB | HIB | 2026-02-18 10:36 | 2026-03-24 07:31 | no | no | -8 | -312040 | -404.29 |
| Call-off keyed late | R26-08528 | 1 | 106248 | BM45 | HIB | HIB | 2026-01-22 08:52 | 2026-03-25 09:00 | no | no | -7 | -499135 | -696.25 |
| Call-off keyed late | R26-11085 | 1 | 107467 | BM45 | HIB | HIB | 2026-03-20 11:04 | 2026-03-25 13:50 | no | no | -7 | -608510 | -821.25 |
| Call-off keyed late | R26-10375 | 1 | 106303 | CT09 | HIB | HIB | 2026-03-05 13:08 | 2026-03-25 14:33 | no | no | -7 | -601055 | -791.25 |
| Call-off keyed late | R25-07350 | 1 | 106137 | SS07 | HIB | HIB | 2025-12-29 14:26 | 2026-03-25 16:38 | no | no | -7 | -381255 | -506.25 |
| Call-off keyed late | R26-11229 | 3 | 106385 | MX35 | HIB | HIB | 2026-03-24 14:26 | 2026-03-26 12:39 | no | no | -6 | -291330 | -399.65 |
| Call-off keyed late | R26-11151 | 1 | 107128 | CT09 | HIB | HIB | 2026-03-23 12:30 | 2026-03-27 15:20 | yes | yes | -5 | -382825 | -510.72 |
| Call-off keyed late | R26-09046 | 1 | 106182 | TH10 | HIB | HIB | 2026-02-03 15:54 | 2026-03-30 07:05 | no | no | -2 | -299420 | -299.64 |
| Call-off keyed late | R26-09524 | 1 | 106167 | FL05 | HIB | HIB | 2026-02-13 14:01 | 2026-03-30 08:14 | no | no | -2 | -73960 | -82.15 |
| Call-off keyed late | R26-10127 | 2 | 107711 | MX35 | HIB | HIB | 2026-02-27 13:10 | 2026-03-30 12:22 | yes | yes | -2 | -117530 | -156.78 |
| Call-off keyed late | R26-08347 | 2 | 103792 | DZ10 | SUP | SUP | 2026-01-19 12:24 | 2026-03-12 08:32 | yes | no | -20 | -3619700 | 0 |
| Call-off keyed late | R26-09608 | 1 | 109423 | TH08 | SUP | SUP | 2026-02-16 10:43 | 2026-03-13 15:23 | yes | yes | -19 | -2259290 | -2334.28 |
| Call-off keyed late | R26-08137 | 1 | 103734 | MX35 | SUP | DUL | 2026-01-14 11:46 | 2026-03-23 12:39 | yes | no | -9 | -446310 | 0 |
| Call-off keyed late | R26-10106 | 1 | 104126 | GH35 | SUP | SUP | 2026-02-27 12:17 | 2026-03-27 16:04 | yes | yes | -5 | -246325 | -332.14 |
| Check-out reversed | R26-11166 | 1 | 110420 | EX20 | BRD | BRD | 2026-03-23 15:09 |   |   | row gone | -9 | -1927080 | -1843.39 |
| Check-out reversed | R26-11268 | 1 | 105905 | TB08 | CLQ | CLQ | 2026-03-25 12:18 |   |   | row gone | -7 | -113820 | -146.25 |
| Check-out reversed | R26-10721 | 1 | 102866 | BM60 | DUL | DUL | 2026-03-13 15:48 |   |   | row gone | -19 | -2170275 | -2361.43 |
| Check-out reversed | R26-10923 | 1 | 101706 | SL26 | DUL | DUL | 2026-03-18 14:38 |   |   | row gone | -14 | -371210 | -517.5 |
| Check-out reversed | R26-11255 | 1 | 101199 | SL26 | DUL | DUL | 2026-03-25 10:36 |   |   | row gone | -7 | -173600 | -248.75 |

… (24 more rows in the original file)

**Sheet: Branch\_Day**

| Working: each branch, each day of March |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OEC on rent is at close of day, midnight local. Rent here is rent earned on the day: credits for days before March are on Rent\_Line, account 4019. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Set A, as closed |   |   |   |   |   | Set B, as corrected |   |   |   |   |   |
| Date | Branch | Fleet OEC (\$) | OEC on rent (\$) | Machines in fleet | Machines on rent | Rent, our machines (\$) | Rent written (\$) | Fleet OEC (\$) | OEC on rent (\$) | Machines in fleet | Machines on rent | Rent, our machines (\$) | Rent written (\$) |
| 2026-03-01 | ASH | 6825500 | 3018680 | 141 | 55 | 4879.03 | 5118.14 | 6825500 | 3018680 | 141 | 55 | 4866.04 | 5105.15 |
| 2026-03-01 | BRD | 23449535 | 11757695 | 359 | 178 | 17653.2 | 16840.5 | 23449535 | 11757695 | 359 | 178 | 17653.2 | 16840.5 |
| 2026-03-01 | CLQ | 15927940 | 8370020 | 249 | 118 | 13383.6 | 12106.8 | 15927940 | 8370020 | 249 | 118 | 13374.1 | 12106.8 |
| 2026-03-01 | DUL | 42104120 | 25245995 | 670 | 398 | 36774 | 39167.8 | 42104120 | 25245995 | 670 | 398 | 36774 | 39158.2 |
| 2026-03-01 | GRR | 15698510 | 7666785 | 264 | 131 | 11411.3 | 12440.3 | 15698510 | 7666785 | 264 | 131 | 11395.5 | 12424.6 |
| 2026-03-01 | HIB | 19527935 | 9873095 | 351 | 181 | 15132.1 | 13488 | 19527935 | 9873095 | 351 | 181 | 15132.1 | 13488 |
| 2026-03-01 | SUP | 27817795 | 15739005 | 425 | 227 | 24624.4 | 24696.3 | 27817795 | 15739005 | 425 | 227 | 24624.4 | 24696.3 |
| 2026-03-02 | ASH | 6733125 | 2393905 | 139 | 47 | 3369.67 | 3488.49 | 6733125 | 2393905 | 139 | 47 | 3356.68 | 3475.5 |
| 2026-03-02 | BRD | 23581310 | 10679925 | 360 | 159 | 15437.3 | 14599.5 | 23581310 | 10679925 | 360 | 159 | 15431.9 | 14594.2 |
| 2026-03-02 | CLQ | 15927940 | 7452180 | 249 | 108 | 10591.3 | 9721.99 | 15927940 | 7452180 | 249 | 108 | 10581.8 | 9721.99 |
| 2026-03-02 | DUL | 41970575 | 23551600 | 668 | 364 | 32662.9 | 34474.3 | 41970575 | 23551600 | 668 | 364 | 32647.4 | 34464.8 |
| 2026-03-02 | GRR | 15699225 | 6796415 | 264 | 116 | 8971.52 | 10160.5 | 15699225 | 6796415 | 264 | 116 | 8955.8 | 10144.8 |
| 2026-03-02 | HIB | 19527935 | 9318045 | 351 | 171 | 13776.7 | 12345.8 | 19527935 | 9318045 | 351 | 171 | 13776.7 | 12345.8 |
| 2026-03-02 | SUP | 27910170 | 14151205 | 427 | 202 | 18636.8 | 18655.6 | 27910170 | 14151205 | 427 | 202 | 18636.8 | 18640 |
| 2026-03-03 | ASH | 6733125 | 2458945 | 139 | 50 | 3579.32 | 3658.85 | 6733125 | 2458945 | 139 | 50 | 3566.32 | 3645.86 |
| 2026-03-03 | BRD | 23581310 | 11326715 | 360 | 163 | 16848.6 | 15867.4 | 23581310 | 11326715 | 360 | 163 | 16829.2 | 15848 |
| 2026-03-03 | CLQ | 15927940 | 7654925 | 249 | 109 | 10848.1 | 10348.1 | 15927940 | 7654925 | 249 | 109 | 10838.6 | 10348.1 |
| 2026-03-03 | DUL | 42373775 | 23122700 | 672 | 360 | 32400.5 | 34139.1 | 42373775 | 23122700 | 672 | 360 | 32320.2 | 34064.8 |
| 2026-03-03 | GRR | 15699225 | 7152515 | 264 | 121 | 10267.5 | 11678.9 | 15699225 | 7152515 | 264 | 121 | 10251.8 | 11663.2 |
| 2026-03-03 | HIB | 19202480 | 9554170 | 348 | 173 | 15005.1 | 13378 | 19202480 | 9554170 | 348 | 173 | 15005.1 | 13378 |
| 2026-03-03 | SUP | 27910170 | 14051380 | 427 | 206 | 19012.3 | 18891 | 27910170 | 14051380 | 427 | 206 | 19012.3 | 18875.5 |
| 2026-03-04 | ASH | 6657945 | 2505395 | 138 | 54 | 4050.03 | 4090.99 | 6657945 | 2505395 | 138 | 54 | 4037.04 | 4078 |
| 2026-03-04 | BRD | 23629230 | 11635790 | 361 | 169 | 16280.6 | 15199.7 | 23629230 | 11635790 | 361 | 169 | 16224.8 | 15143.8 |
| 2026-03-04 | CLQ | 15927940 | 7835400 | 249 | 115 | 11711.6 | 12270 | 15927940 | 7835400 | 249 | 115 | 11702.1 | 12270 |
| 2026-03-04 | DUL | 42488080 | 23824630 | 673 | 379 | 35282.9 | 36100.6 | 42488080 | 23824630 | 673 | 379 | 35202.6 | 36026.3 |
| 2026-03-04 | GRR | 15651305 | 7305090 | 263 | 123 | 10752.8 | 12151.3 | 15651305 | 7305090 | 263 | 123 | 10719.5 | 12118.1 |
| 2026-03-04 | HIB | 19202480 | 9380200 | 348 | 174 | 13722.2 | 12087 | 19202480 | 9380200 | 348 | 174 | 13722.2 | 12087 |
| 2026-03-04 | SUP | 27846865 | 14925490 | 426 | 220 | 21843.1 | 21743.7 | 27846865 | 14925490 | 426 | 220 | 21843.1 | 21728.1 |
| 2026-03-05 | ASH | 6467515 | 2564310 | 135 | 57 | 4201.82 | 4535.64 | 6467515 | 2564310 | 135 | 57 | 4188.82 | 4522.65 |
| 2026-03-05 | BRD | 23642515 | 12013180 | 362 | 177 | 17958.3 | 16904.8 | 23642515 | 12013180 | 362 | 177 | 17902.4 | 16848.9 |
| 2026-03-05 | CLQ | 16003540 | 7702465 | 250 | 116 | 12089 | 12268.2 | 16003540 | 7702465 | 250 | 116 | 12079.5 | 12268.2 |
| 2026-03-05 | DUL | 42382795 | 24248320 | 671 | 384 | 35207.5 | 36666.8 | 42382795 | 24248320 | 671 | 384 | 35127.2 | 36592.5 |
| 2026-03-05 | GRR | 15562420 | 7541635 | 261 | 124 | 11429.9 | 12656 | 15562420 | 7541635 | 261 | 124 | 11396.6 | 12622.7 |
| 2026-03-05 | HIB | 19202480 | 9379915 | 348 | 171 | 13598.9 | 12348.6 | 19202480 | 9379915 | 348 | 171 | 13598.9 | 12348.6 |
| 2026-03-05 | SUP | 27866135 | 14897115 | 427 | 220 | 21582.8 | 20688.2 | 27866135 | 14897115 | 427 | 220 | 21582.8 | 20672.7 |
| 2026-03-06 | ASH | 6467515 | 2376190 | 135 | 56 | 4418.83 | 4357.65 | 6467515 | 2376190 | 135 | 56 | 4405.84 | 4344.66 |
| 2026-03-06 | BRD | 23642515 | 12787130 | 362 | 185 | 21088.6 | 19936.6 | 23642515 | 12787130 | 362 | 185 | 21032.7 | 19880.7 |
| 2026-03-06 | CLQ | 16003540 | 7867440 | 250 | 124 | 12997.9 | 12804.3 | 16003540 | 7867440 | 250 | 124 | 12988.3 | 12804.3 |
| 2026-03-06 | DUL | 42802835 | 24693265 | 675 | 399 | 36948.3 | 40343.4 | 42802835 | 24693265 | 675 | 399 | 36867.9 | 40269.1 |
| 2026-03-06 | GRR | 15562420 | 7572595 | 261 | 125 | 11848.4 | 13536.5 | 15562420 | 7572595 | 261 | 125 | 11815.1 | 13503.2 |
| 2026-03-06 | HIB | 18909815 | 9909045 | 345 | 179 | 15252.9 | 13639.1 | 18909815 | 9909045 | 345 | 179 | 15252.9 | 13639.1 |
| 2026-03-06 | SUP | 27624945 | 15024395 | 425 | 226 | 23489.9 | 21427.3 | 27624945 | 15024395 | 425 | 226 | 23489.9 | 21411.8 |
| 2026-03-07 | ASH | 6467515 | 2345545 | 135 | 55 | 4298.83 | 4423.55 | 6467515 | 2345545 | 135 | 55 | 4285.84 | 4410.56 |
| 2026-03-07 | BRD | 23642515 | 12971945 | 362 | 188 | 21358.3 | 20000.8 | 23642515 | 12971945 | 362 | 188 | 21302.4 | 19944.9 |
| 2026-03-07 | CLQ | 16003540 | 7759670 | 250 | 123 | 12810.9 | 12977.7 | 16003540 | 7759670 | 250 | 123 | 12801.3 | 12977.7 |
| 2026-03-07 | DUL | 42802835 | 24717070 | 675 | 399 | 36474 | 39089.2 | 42802835 | 24717070 | 675 | 399 | 36393.6 | 39014.8 |
| 2026-03-07 | GRR | 15562420 | 7622410 | 261 | 126 | 12167 | 13855 | 15562420 | 7622410 | 261 | 126 | 12133.7 | 13821.7 |
| 2026-03-07 | HIB | 18909815 | 9920280 | 345 | 180 | 15282.2 | 13668.4 | 18909815 | 9920280 | 345 | 180 | 15282.2 | 13668.4 |
| 2026-03-07 | SUP | 27624945 | 15127395 | 425 | 230 | 23110 | 21486.4 | 27624945 | 15127395 | 425 | 230 | 23110 | 21470.9 |
| 2026-03-08 | ASH | 6467515 | 2345545 | 135 | 55 | 4298.83 | 4423.55 | 6467515 | 2345545 | 135 | 55 | 4285.84 | 4410.56 |
| 2026-03-08 | BRD | 23642515 | 12913265 | 362 | 187 | 21255.4 | 19885.8 | 23642515 | 12913265 | 362 | 187 | 21199.6 | 19829.9 |
| 2026-03-08 | CLQ | 16003540 | 7706580 | 250 | 122 | 12751.8 | 12877.3 | 16003540 | 7706580 | 250 | 122 | 12742.3 | 12877.3 |
| 2026-03-08 | DUL | 42802835 | 24449875 | 675 | 393 | 35819.5 | 38779.7 | 42802835 | 24449875 | 675 | 393 | 35739.2 | 38705.4 |
| 2026-03-08 | GRR | 15562420 | 7622410 | 261 | 126 | 12167 | 13855 | 15562420 | 7622410 | 261 | 126 | 12133.7 | 13821.7 |
| 2026-03-08 | HIB | 18909815 | 9811370 | 345 | 178 | 15113.8 | 13500 | 18909815 | 9811370 | 345 | 178 | 15113.8 | 13500 |
| 2026-03-08 | SUP | 27624945 | 14945670 | 425 | 227 | 22997.3 | 21082.4 | 27624945 | 14945670 | 425 | 227 | 22997.3 | 21066.8 |

… (161 more rows in the original file)

**Sheet: Machine\_Month**

| Working: each machine, March day by day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The day strings have 31 places, one for each day of March. 1 = on rent at close of day. 0 = in the fleet, not on rent. A dot = not in this branch or not in the fleet that day. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A machine that changed branch has one row for each branch. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Machine | Class | Branch | Ownership | Model | OEC (\$) | In service | Sold | Set A, 1 to 31 March | Set B, 1 to 31 March | Days on rent, A | Days on rent, B | Fleet OEC-days (\$) | On-rent OEC-days, A (\$) | On-rent OEC-days, B (\$) |
| 100405 | CT09 | DUL | OWN | Cat 259D3 | 80950 | 2024-08-04 |   | 1000111111001110000011000000011 | 1000111111001110000011000000011 | 14 | 14 | 2509450 | 1133300 | 1133300 |
| 100411 | PC20 | DUL | OWN | Bomag BP20 | 3165 | 2023-08-12 |   | 1111111110000001000000000011101 | 1111111110000001000000000011101 | 14 | 14 | 98115 | 44310 | 44310 |
| 100412 | SL26 | DUL | OWN | JLG 2646ES | 26255 | 2020-09-07 | 2026-04-08 | 0000000000000001111111111111110 | 0000000000000001111111111111110 | 15 | 15 | 813905 | 393825 | 393825 |
| 100418 | LT04 | DUL | LSE | Generac MLT6 | 11635 | 2024-08-02 |   | 1111111111111111111111111111111 | 1111111111111111111111111111111 | 31 | 31 | 360685 | 360685 | 360685 |
| 100425 | BM60 | DUL | OWN | Genie S-65 | 133225 | 2018-07-01 |   | 0000000000010000000000000000000 | 0000000000010000000000000000000 | 1 | 1 | 4129975 | 133225 | 133225 |
| 100426 | SL26 | DUL | OWN | JLG 2646ES | 29650 | 2024-01-20 |   | 0001111111111111000000000111111 | 0001111111111111000000000111111 | 19 | 19 | 919150 | 563350 | 563350 |
| 100430 | TB08 | DUL | LSE | Speed Shore | 11510 | 2021-09-12 |   | 0000011111111111111111111111111 | 0000011111111111111111111111111 | 26 | 26 | 356810 | 299260 | 299260 |
| 100435 | TB08 | DUL | OWN | Efficiency XLAP | 12315 | 2024-08-11 |   | 1111111111111111111111111111111 | 1111111111111111111111111111111 | 31 | 31 | 381765 | 381765 | 381765 |
| 100439 | TH10 | DUL | OWN | JLG 1055 | 145670 | 2025-05-21 |   | 0111111111111111110000000000000 | 0111111111111111110000000000000 | 17 | 17 | 4515770 | 2476390 | 2476390 |
| 100444 | TB08 | DUL | OWN | Speed Shore | 15340 | 2020-02-07 |   | 0000000000000000000000000000000 | 0000000000000000000000000000000 | 0 | 0 | 475540 | 0 | 0 |
| 100449 | GH35 | DUL | OWN | Ground Heaters E3000 | 51000 | 2023-05-01 |   | 0000000000000000000111111111111 | 0000000000000000000111111111111 | 12 | 12 | 1581000 | 612000 | 612000 |
| 100455 | FL05 | DUL | OWN | Toyota 8FGU25 | 35620 | 2023-06-10 |   | 1111111111111111111111111111111 | 1111111111111111111111111111111 | 31 | 31 | 1104220 | 1104220 | 1104220 |
| 100463 | GN10 | DUL | OWN | Cat XQ125 | 67510 | 2024-01-07 |   | 1111111111111111111111111111111 | 1111111111111111111111111111111 | 31 | 31 | 2092810 | 2092810 | 2092810 |
| 100471 | LT04 | DUL | OWN | Generac MLT6 | 12265 | 2020-10-11 |   | 1111111111001110000111111100000 | 1111111111001110000111111100000 | 20 | 20 | 380215 | 245300 | 245300 |
| 100476 | MX35 | DUL | OWN | Kubota KX040-4 | 55150 | 2023-07-15 |   | 0000111111111111111111000000000 | 0000111111111111111111000000000 | 18 | 18 | 1709650 | 992700 | 992700 |
| 100479 | SS07 | DUL | OWN | Case SR240B | 56570 | 2022-07-10 |   | 000001110000000................ | 000001110000000................ | 3 | 3 | 848550 | 169710 | 169710 |
| 100479 | SS07 | SUP | OWN | Case SR240B | 56570 | 2022-07-10 |   | ...............0000000010000000 | ...............0000000010000000 | 1 | 1 | 905120 | 56570 | 56570 |
| 100481 | AC18 | DUL | OWN | Sullair 185 | 23435 | 2020-08-25 |   | 0000000001000000001111111111111 | 0000000001000000001111111111111 | 14 | 14 | 726485 | 328090 | 328090 |
| 100483 | TH10 | DUL | OWN | JLG 1055 | 142620 | 2022-04-14 |   | 0000000000000000000000011100000 | 0000000000000000000000011100000 | 3 | 3 | 4421220 | 427860 | 427860 |
| 100485 | GN25 | DUL | OWN | Multiquip DCA25 | 23325 | 2018-07-11 |   | 1111111111111111111111111111111 | 1111111111111111111111111111111 | 31 | 31 | 723075 | 723075 | 723075 |
| 100487 | DZ10 | DUL | LSE | Cat D3 | 184885 | 2020-09-26 |   | 1111111111111111111111111111111 | 1111111111111111111111111111111 | 31 | 31 | 5731435 | 5731435 | 5731435 |
| 100490 | LT04 | DUL | OWN | Allmand Night-Lite | 12165 | 2020-10-25 |   | 1000000011111111111111111111111 | 1000000011111111111111111111111 | 24 | 24 | 377115 | 291960 | 291960 |
| 100493 | GN10 | DUL | OWN | Multiquip DCA125 | 68330 | 2020-05-25 | 2026-03-05 | 1000........................... | 1000........................... | 1 | 1 | 273320 | 68330 | 68330 |
| 100500 | PC20 | DUL | OWN | Wacker WP1550 | 3580 | 2022-09-21 |   | 0111000000000000000000111111111 | 0111000000000000000000111111111 | 12 | 12 | 110980 | 42960 | 42960 |
| 100506 | BM45 | DUL | OWN | JLG 450AJ | 72065 | 2024-06-02 |   | 0000000000010000011111111111111 | 0000000000010000011111111111111 | 15 | 15 | 2234015 | 1080975 | 1080975 |
| 100511 | BM45 | DUL | OWN | Genie Z-45/25 | 84555 | 2024-08-11 |   | 1111111111111111111111111111111 | 1111111111111111111111111111111 | 31 | 31 | 2621205 | 2621205 | 2621205 |
| 100514 | RL48 | DUL | OWN | Hamm HD 12 | 45570 | 2023-09-13 |   | 1111000000111111110000000000011 | 1111000000111111110000000000011 | 14 | 14 | 1412670 | 637980 | 637980 |
| 100516 | TH08 | DUL | OWN | JLG 8042 | 123195 | 2025-02-14 |   | 0000000000000000000000001111100 | 0000000000000000000000001111100 | 5 | 5 | 3819045 | 615975 | 615975 |
| 100523 | SL19 | DUL | OWN | Skyjack SJ3219 | 16680 | 2024-01-07 |   | 1111111111000001100011111111111 | 1111111111000001100011111111111 | 23 | 23 | 517080 | 383640 | 383640 |
| 100526 | FL05 | DUL | OWN | Hyster H50 | 35955 | 2024-10-22 |   | 0000000000000000000000111111111 | 0000000000000000000000111111111 | 9 | 9 | 1114605 | 323595 | 323595 |
| 100527 | GH35 | DUL | OWN | Wacker E3000 | 52135 | 2024-10-24 |   | 1111111111111111111111111111111 | 1111111111111111111111111111111 | 31 | 31 | 1616185 | 1616185 | 1616185 |
| 100534 | TH08 | DUL | OWN | SkyTrak 8042 | 117110 | 2023-02-13 |   | 1111111111111111111111111111111 | 1111111111111111111111111111111 | 31 | 31 | 3630410 | 3630410 | 3630410 |
| 100540 | LT04 | DUL | OWN | Allmand Night-Lite | 12540 | 2023-01-12 |   | 0000000000000111111111111111111 | 0000000000000111111111111111111 | 18 | 18 | 388740 | 225720 | 225720 |
| 100544 | FL05 | DUL | OWN | Toyota 8FGU25 | 33640 | 2018-08-03 |   | 1111111111111110000000001111111 | 1111111111111110000000001111111 | 22 | 22 | 1042840 | 740080 | 740080 |
| 100552 | SL26 | DUL | OWN | Genie GS-2646 | 25440 | 2024-02-06 |   | 0000000000000000000000000000000 | 0000000000000000000000000000000 | 0 | 0 | 788640 | 0 | 0 |
| 100560 | LT04 | DUL | OWN | Allmand Night-Lite | 11710 | 2023-10-11 |   | 0000000000000000000000000011111 | 0000000000000000000000000011111 | 5 | 5 | 363010 | 58550 | 58550 |
| 100563 | RL48 | DUL | OWN | Bomag BW120 | 42505 | 2023-03-13 |   | 1111111111111111111111111111111 | 1111111111111111111111111111111 | 31 | 31 | 1317655 | 1317655 | 1317655 |
| 100570 | SS07 | DUL | OWN | Case SR240B | 54090 | 2022-05-09 |   | 1111111111111111111111111111111 | 1111111111111111111111111111111 | 31 | 31 | 1676790 | 1676790 | 1676790 |
| 100575 | TH08 | DUL | OWN | SkyTrak 8042 | 111415 | 2018-08-23 |   | 1111111111110000000000000000000 | 1111111111110000000000000000000 | 12 | 12 | 3453865 | 1336980 | 1336980 |
| 100583 | SL26 | DUL | OWN | JLG 2646ES | 24880 | 2022-06-20 |   | 1000000011111110000000011111111 | 1000000011111110000000011111111 | 16 | 16 | 771280 | 398080 | 398080 |
| 100586 | CT09 | DUL | OWN | Bobcat T76 | 73065 | 2024-05-17 |   | 0000000000011111111111111111111 | 0000000000011111111111111111111 | 20 | 20 | 2265015 | 1461300 | 1461300 |
| 100594 | BM45 | DUL | OWN | JLG 450AJ | 73895 | 2023-05-26 |   | 1111111111110000111111111111111 | 1111111111110000111111111111111 | 27 | 27 | 2290745 | 1995165 | 1995165 |
| 100601 | CT09 | DUL | OWN | Kubota SVL75-3 | 74555 | 2021-05-06 |   | 1111000000000000000000000000000 | 1111000000000000000000000000000 | 4 | 4 | 2311205 | 298220 | 298220 |
| 100605 | MX80 | DUL | LSE | Kubota KX080-5 | 113360 | 2025-05-13 |   | 1111111111111111111111111111111 | 1111111110000000000000000000000 | 31 | 9 | 3514160 | 3514160 | 1020240 |
| 100608 | SL19 | DUL | OWN | Genie GS-1930 | 19140 | 2025-04-09 |   | 1110000000011111111111111111111 | 1110000000011111111111111111111 | 23 | 23 | 593340 | 440220 | 440220 |
| 100614 | DZ10 | DUL | LSE | Cat D3 | 182700 | 2023-02-18 |   | 1111111111111111111111111111111 | 1111111111111111111111111111111 | 31 | 31 | 5663700 | 5663700 | 5663700 |
| 100620 | WP06 | DUL | OWN | Thompson 6JSCE | 38410 | 2025-05-20 |   | 0000000000001111111111111111111 | 0000000000001111111111111111111 | 19 | 19 | 1190710 | 729790 | 729790 |
| 100622 | RL48 | DUL | OWN | Hamm HD 12 | 43170 | 2020-06-13 | 2026-03-09 | 11000000....................... | 11000000....................... | 2 | 2 | 345360 | 86340 | 86340 |
| 100628 | TH10 | DUL | OWN | JLG 1055 | 162740 | 2020-09-16 |   | 1111111111111111111111111111111 | 1111111111111111111111111111111 | 31 | 31 | 5044940 | 5044940 | 5044940 |
| 100636 | AC18 | DUL | LSE | Doosan P185 | 23820 | 2024-05-06 |   | 0000000001111111111111111111111 | 0000000001111111111111111111111 | 22 | 22 | 738420 | 524040 | 524040 |
| 100641 | MX35 | DUL | OWN | Bobcat E35 | 58030 | 2018-10-23 | 2026-03-02 | 0.............................. | 0.............................. | 0 | 0 | 58030 | 0 | 0 |
| 100645 | CT09 | DUL | OWN | Kubota SVL75-3 | 81530 | 2017-03-09 | 2026-03-09 | 00000000....................... | 00000000....................... | 0 | 0 | 652240 | 0 | 0 |
| 100653 | SS07 | DUL | LSE | Bobcat S66 | 57605 | 2023-08-15 |   | 1001111111111111111111100011100 | 1001111111111111111111100011100 | 24 | 24 | 1785755 | 1382520 | 1382520 |
| 100655 | MX35 | DUL | OWN | Bobcat E35 | 54200 | 2025-04-10 |   | 1111111111111111111111111111111 | 1111111111111111111111111111111 | 31 | 31 | 1680200 | 1680200 | 1680200 |
| 100656 | TH08 | DUL | OWN | JLG 8042 | 110810 | 2025-10-21 |   | 0111000000000001111111111111111 | 0111000000000001111111111111111 | 19 | 19 | 3435110 | 2105390 | 2105390 |
| 100663 | SL26 | DUL | OWN | Genie GS-2646 | 26055 | 2022-01-12 |   | 1000000000000000111111111111111 | 1000000000000000111111111111111 | 16 | 16 | 807705 | 416880 | 416880 |

… (2,529 more rows in the original file)

**Sheet: Rent\_Line**

| Working: rent on each contract line and machine, March |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Accounts 4010 to 4019 follow the ledger and make up set A. Set B is rent earned on the days of March as the books stood on 17 April. |   |   |   |   |   |   |   |   |   |   |   |   |
| A line has one row for each machine that worked on it. Each day goes to the machine on the job at close of that day. |   |   |   |   |   |   |   |   |   |   |   |   |
| Contract | Line | Written by | Machine | Class | Owned by | Cross-branch | 4010 Invoiced (\$) | 4011 Accrued at 31 March (\$) | 4012 February accrual (\$) | 4019 Earlier credits (\$) | Set A total (\$) | Set B, earned in March (\$) |
| R25-04122 | 2 | HIB | 107791 | AC18 | HIB |   | 707.75 | 292.679 | -202.214 | 0 | 798.214 | 783.579 |
| R25-04133 | 1 | CLQ | 102581 | PC20 | DUL | yes | 106.79 | 0 | -27.8583 | 0 | 78.9317 | 78.9317 |
| R25-04148 | 3 | CLQ | 110768 | WP06 | BRD | yes | 1450 | 466.071 | -310.714 | 0 | 1605.36 | 1605.36 |
| R25-04166 | 1 | DUL | 102172 | CT09 | DUL |   | 2576.25 | 0 | -736.071 | 0 | 1840.18 | 1840.18 |
| R25-04181 | 2 | SUP | 103517 | GN10 | SUP |   | 2205 | 708.75 | -472.5 | 0 | 2441.25 | 2441.25 |
| R25-04198 | 3 | SUP | 104576 | SL19 | SUP |   | 370 | 0 | -158.571 | 0 | 211.429 | 211.429 |
| R25-04209 | 1 | HIB | 101936 | SS07 | DUL | yes | 1840 | 591.429 | -394.286 | 0 | 2037.14 | 2037.14 |
| R25-04249 | 1 | BRD | 108261 | SL19 | GRR | yes | 695 | 223.393 | -148.929 | 0 | 769.464 | 769.464 |
| R25-04277 | 1 | DUL | 101722 | PC20 | DUL |   | 115 | 32.8571 | -20.5357 | 0 | 127.321 | 127.321 |
| R25-04315 | 3 | CLQ | 106040 | AC18 | CLQ |   | 425.89 | 0 | -141.963 | 0 | 283.927 | 283.927 |
| R25-04333 | 2 | SUP | 104791 | MX80 | SUP |   | 1694.64 | 0 | -651.785 | 0 | 1042.86 | 1042.86 |
| R25-04347 | 1 | HIB | 107810 | AC18 | HIB |   | 488.57 | 0 | -152.678 | 0 | 335.892 | 335.892 |
| R25-04367 | 1 | BRD | 111061 | TH10 | BRD |   | 5430 | 1551.43 | -969.643 | 0 | 6011.79 | 6011.79 |
| R25-04368 | 1 | BRD | 111119 | EX20 | BRD |   | 397.5 | 0 | -397.5 | 0 | 0 | 0 |
| R25-04379 | 1 | DUL | 101062 | BM45 | DUL |   | 2795 | 698.75 | -399.286 | 0 | 3094.46 | 3094.46 |
| R25-04386 | 3 | DUL | 101855 | SL19 | DUL |   | 125.36 | 0 | -83.5733 | 0 | 41.7867 | 41.7867 |
| R25-04401 | 1 | DUL | 103188 | CT09 | DUL |   | 1362.86 | 0 | -454.287 | 0 | 908.573 | 908.573 |
| R25-04416 | 1 | CLQ | 105968 | SL19 | CLQ |   | 52.86 | 0 | -52.86 | 0 | 0 | 0 |
| R25-04429 | 1 | HIB | 106105 | BM60 | HIB |   | 3200 | 0 | -3200 | 0 | 0 | 0 |
| R25-04446 | 1 | HIB | 107596 | SL19 | HIB |   | 760 | 190 | -108.571 | 0 | 841.429 | 841.429 |
| R25-04474 | 1 | ASH | 109522 | BM45 | ASH |   | 2985 | 746.25 | -426.429 | 0 | 3304.82 | 3304.82 |
| R25-04520 | 1 | SUP | 103601 | GN25 | SUP |   | 581.79 | 0 | -96.965 | 0 | 484.825 | 484.825 |
| R25-04707 | 2 | BRD | 111341 | LT04 | BRD |   | 490 | 87.5 | -35 | 0 | 542.5 | 542.5 |
| R25-04787 | 1 | GRR | 107620 | GN10 | HIB | yes | 1885 | 0 | -1755 | 0 | 130 | 130 |
| R25-04847 | 1 | SUP | 104680 | CT09 | SUP |   | 6100 | 108.929 | -2832.14 | 0 | 3376.79 | 3376.79 |
| R25-04855 | 2 | CLQ | 105449 | BM60 | CLQ |   | 6066.96 | 0 | -3505.36 | 0 | 2561.6 | 2561.6 |
| R25-04918 | 2 | DUL | 101673 | BM45 | DUL |   | 4064.29 | 0 | -2540.18 | 0 | 1524.11 | 1524.11 |
| R25-04942 | 1 | CLQ | 105345 | SS07 | CLQ |   | 1642.5 | 1642.5 | -1466.52 | 0 | 1818.48 | 1818.48 |
| R25-04957 | 1 | HIB | 106329 | SL19 | HIB |   | 750 | 669.64 | -669.643 | 0 | 749.997 | 749.997 |
| R25-05007 | 1 | ASH | 103738 | MX80 | SUP | yes | 3196.43 | 0 | -3068.57 | 0 | 127.857 | 127.857 |
| R25-05040 | 3 | BRD | 111035 | SL19 | BRD |   | 824.8 | 0 | -520.929 | 0 | 303.871 | 303.871 |
| R25-05046 | 2 | DUL | 102766 | GN10 | DUL |   | 2155.71 | 0 | -2065.89 | 0 | 89.8213 | 89.8213 |
| R25-05050 | 2 | DUL | 100776 | PC20 | DUL |   | 115 | 102.68 | -94.4643 | 0 | 123.216 | 123.216 |
| R25-05092 | 2 | CLQ | 105384 | TH10 | CLQ |   | 4575 | 0 | -3758.04 | 0 | 816.964 | 816.964 |
| R25-05185 | 1 | SUP | 101204 | TH08 | DUL | yes | 2946.43 | 0 | -2357.14 | 0 | 589.286 | 589.286 |
| R25-05185 | 2 | SUP | 101354 | WP06 | DUL | yes | 2110.18 | 0 | -1082.14 | 0 | 1028.04 | 1028.04 |
| R25-05187 | 1 | SUP | 103282 | FL05 | SUP |   | 1764.46 | 0 | -860.714 | 0 | 903.746 | 903.746 |
| R25-05192 | 1 | SUP | 104196 | CT09 | SUP |   | 5006.25 | 0 | -2225 | 0 | 2781.25 | 2781.25 |
| R25-05197 | 1 | SUP | 104872 | MX35 | SUP |   | 1630 | 1338.93 | -1164.29 | 0 | 1804.64 | 1804.64 |
| R25-05222 | 1 | GRR | 108143 | SL26 | GRR |   | 1680 | 0 | -800 | 0 | 880 | 880 |
| R25-05223 | 2 | GRR | 108330 | BM60 | GRR |   | 3850 | 0 | -2750 | 0 | 1100 | 1100 |
| R25-05273 | 1 | SUP | 104672 | CT09 | SUP |   | 2450 | 1925 | -1662.5 | 0 | 2712.5 | 2712.5 |
| R25-05276 | 1 | HIB | 106149 | CT09 | HIB |   | 3646.8 | 0 | -1689.98 | 0 | 1956.82 | 1956.82 |
| R25-05279 | 1 | HIB | 106703 | TH10 | HIB |   | 2423.57 | 0 | -2423.57 | 0 | 0 | 0 |
| R25-05297 | 1 | BRD | 110310 | CT09 | BRD |   | 1344.11 | 0 | -1344.11 | 0 | 0 | 0 |
| R25-05336 | 1 | DUL | 102791 | RL48 | DUL |   | 1260 | 945 | -810 | 0 | 1395 | 1395 |
| R25-05345 | 1 | SUP | 103926 | SL19 | SUP |   | 489.29 | 0 | -440.361 | 0 | 48.929 | 48.929 |
| R25-05394 | 2 | BRD | 110812 | MX80 | BRD |   | 3365 | 1802.68 | -2163.21 | 0 | 3004.47 | 3004.47 |
| R25-05397 | 1 | BRD | 111482 | TH08 | BRD |   | 1765.18 | 0 | -1765.18 | 0 | 0 | 0 |
| R25-05431 | 1 | CLQ | 106052 | GN25 | CLQ |   | 885 | 0 | -537.321 | 0 | 347.679 | 347.679 |
| R25-05436 | 1 | SUP | 103789 | LT04 | SUP |   | 285 | 0 | -230.714 | 0 | 54.2857 | 54.2857 |
| R25-05447 | 1 | HIB | 106242 | BM60 | HIB |   | 4725 | 3375 | -2868.75 | 0 | 5231.25 | 5231.25 |
| R25-05447 | 2 | HIB | 106252 | AC18 | HIB |   | 980 | 700 | -595 | 0 | 1085 | 1085 |
| R25-05461 | 2 | GRR | 108673 | SL19 | GRR |   | 665.36 | 0 | -418.93 | 0 | 246.43 | 246.43 |
| R25-05466 | 1 | ASH | 109548 | BM60 | ASH |   | 3625 | 2589.29 | -2200.89 | 0 | 4013.39 | 4013.39 |
| R25-05486 | 1 | DUL | 101191 | GH35 | DUL |   | 1970 | 1336.79 | -1125.71 | 0 | 2181.07 | 2181.07 |

… (3,705 more rows in the original file)

## FUS\_Cover\_Note\_Joyce\_Sara.docx

[Open the file](output/FUS_Cover_Note_Joyce_Sara.docx) · Word document, 38 KB

**To:** Joyce Hanson, Sara Lewis  
**From:** Priya Rojas, Business Intelligence  
**Date:** 24 April 2026  
**Subject:** Fleet Utilization Scorecard: what you are getting, and what we need

The design is finished and Jacob starts building on Monday. The report is planned to be up by 5:40 each morning. April will be the first month closed and paid from it.

##### What you are getting

- **A closed month keeps its number.** What Sara closes is what Vincent pays on, and it will read the same in August. Beside it, Hector gets a history that goes on being corrected. Both are labeled.

- **Rent that agrees to the ledger.** We worked March from RentLedger and it matches Sara’s own-fleet accounts in every branch to within a cent: \$3,548,992.

- **Each yard’s machines credited to that yard.** Dollar utilization uses rent on the machines a branch owns. What each counter wrote is shown beside it, and that is the branch figure that matches the ledger.

- **Privacy between branches.** A manager sees his or her own branch, the company figure, his or her own rank, and the rentals shared with another branch.

##### Time utilization will look lower

The old scorecard counts a machine as on rent until it is back in the yard. The requirements you signed stop the count when the customer calls it off. For the company, that is most of the drop:

| **March 2026**             | **Duluth** | **Superior** | **Cloquet** | **Hibbing** | **Gr. Rapids** | **Ashland** | **Brainerd** | **Company** |
|----------------------------|------------|--------------|-------------|-------------|----------------|-------------|--------------|-------------|
| Excel scorecard            | 61.1%      | 55.8%        | 48.6%       | 63.9%       | 52.3%          | 49.4%       | 52.4%        | **56.4%**   |
| New, as closed 8 April     | 58.3%      | 51.2%        | 44.7%       | 50.1%       | 44.4%          | 37.3%       | 48.6%        | **50.8%**   |
| New, corrected to 17 April | 57.5%      | 50.5%        | 44.5%       | 45.9%       | 44.7%          | 37.8%       | 46.9%        | **49.7%**   |

All seven branches met the 48% gate on the old scorecard. On the new one, **four** would have: Cloquet, Grand Rapids and Ashland would not. April was running at three of seven on 17 April.

##### What we need

| **Who**                                          | **What**                                                                                                                                                                                             | **By**                   |
|--------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| **Vincent** (Joyce, would you take this to him?) | **The bonus gate.** He set 48% from the old scorecard. Does it stay at 48% on the new measure, or does he want a new gate? The report uses 48% until he says.                                        | Before the April letters |
| **Vincent**                                      | The utilization figures on the January and February letters, and a yes or no that March was paid on the Excel scorecard. We will load them so they never move.                                       | 8 May                    |
| **Joyce**                                        | Name and email sign-in for the managers at Duluth, Cloquet, Hibbing, Grand Rapids and Brainerd, and the assistants at Duluth and Hibbing.                                                            | 1 May                    |
| **Sara**                                         | Tell us the day you close April, and send the same revenue accounts print as for March. We freeze the month only once it agrees.                                                                     | Close day                |
| **Sara**                                         | Months before March 2026 will show rent with later corrections in, so they will not match your ledger month by month. Do you want your ledger figure shown beside them? If so, we need those prints. | 29 May                   |

**Joyce, one more thing.** After March closed, 51 March call-offs were keyed late, 21 of them on Hibbing machines. That is most of why Hibbing falls from 50.1% to 45.9%. The bonus stays on the closed figure, so a call-off keyed late helps the branch. You may want the yards to clear theirs before Sara closes.

## FUS\_Technical\_Design\_v1.0.docx

[Open the file](output/FUS_Technical_Design_v1.0.docx) · Word document, 410 KB

Technical design, BI-TDD-014

| **Item**            | **Detail**                                                            |
|---------------------|-----------------------------------------------------------------------|
| Version             | 1.0, for build                                                        |
| Date                | 24 April 2026                                                         |
| Author              | Jacob Cox, BI developer (contract)                                    |
| Reviewed and issued | Priya Rojas, Business Intelligence, with authority from Donna Kennedy |
| Requirements        | FUS Business Requirements v1.1, 12 March 2026                         |
| Control figures     | FUS_Control_Figures_2026-03.xlsx, 24 April 2026                       |
| Build start         | Monday 27 April 2026                                                  |

| **Version** | **Date**    | **Change**                                                                                                                                      |
|-------------|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| 0.5         | 2 Apr 2026  | First outline, model and sources                                                                                                                |
| 0.6         | 10 Apr 2026 | Added load procedures and measures                                                                                                              |
| 0.7         | 17 Apr 2026 | Added sizing after T. Padilla's email of 15 April; security; tests                                                                              |
| 1.0         | 24 Apr 2026 | Full review against the requirements, the workshop and the April emails. Issued for build. Replaces v0.7. Changes and reasons are in Appendix C |

Jacob, four changes shape everything else:

- **Every machine, every day.** The fact is daily, and a machine keeps the branch it was in on that day. Sold machines stay in the history.

- **On rent ends at the call-off,** not the check-in. RentLedger does not stamp every late call-off, so contracts and assignments are read in full each night. It fits: the report is ready at 5:37.

- **Rent is earned by the day and held two ways:** by the branch that owns the machine, for utilization, and by the branch that wrote the contract, for the ledger.

- **A closed month has two answers.** The closed figures are frozen on the day Finance closes and are what the bonus is paid on. The history goes on being corrected. P1 shows both and labels them.

#### 1. Scope

This document sets out how the Fleet Utilization Scorecard will be built: the tables in Azure SQL, the procedures that load them, the Power BI model and its measures, security, refresh and testing. It covers pages P1 to P4 of the requirements. Phone layout for P1 and P4 follows after the first release.

April 2026 is the first month closed and paid from this report, so the nightly load must be running, and tested, before Finance closes April. March closed on the sixth working day; the same for April is Friday 8 May. If it is not ready, section 10.4 says how the close is saved.

#### 2. Overview

Data moves in four steps each night, run one after the other by one Azure Data Factory pipeline.

1.  Extract: copy from the RentLedger replica over the VPN into staging tables (schema stg).

2.  Transform: mart.usp_Run_Mart loads the tables in schema mart and runs the checks.

3.  Refresh: the pipeline starts the Power BI refresh through the REST API as soon as the transform succeeds.

4.  Publish: the report is opened from the Fleet workspace in the Power BI service.

The model is import mode. DirectQuery stays ruled out: the Azure SQL tier is small and the morning call needs fast pages.

(picture: Flow from RentLedger to staging, to the corrected and as-closed tables in the mart, to the Power BI model)

Figure 1. How data moves. The as-closed tables are filled each night until the month is locked.

#### 3. Sources

Row counts are from T. Padilla's email of 15 April. The line moves about 12,000 rows a minute, so reading two tables at once saves nothing.

| **RentLedger table** | **Used for**                                          | **Staging table** | **Load**                             | **Rows**          | **Min.** |
|----------------------|-------------------------------------------------------|-------------------|--------------------------------------|-------------------|----------|
| ASSET                | Machine, class, cost, in and out of fleet, branch now | stg.Asset         | Full, nightly                        | 6,350             | 0.5      |
| TRANSFER             | Which branch held the machine on each day             | stg.Transfer      | Full, nightly                        | 11,900            | 1.0      |
| CONTRACT_LINE        | Branch that wrote it, rate, customer, job site        | stg.ContractLine  | Full, nightly                        | 142,300           | 11.9     |
| ASSIGNMENT           | Machine on each line; out, called off, back           | stg.Assignment    | Full, nightly                        | 149,100           | 12.4     |
| CUSTOMER             | Customer name                                         | stg.Customer      | Full, nightly                        | 9,860             | 0.8      |
| INVOICE_LINE         | RENT lines only                                       | stg.InvoiceRent   | New rows by POSTED_TS; all on Sunday | under 1,500       | 0.1      |
| **Nightly total**    |                                                       |                   |                                      | **about 321,000** | **27**   |

**Why full reads.** MODIFIED_TS is set by the application, and not every screen sets it. Between the extracts of 8 and 17 April, 473 call-offs were keyed. 57 of them left CONTRACT_LINE.MODIFIED_TS as it was, and 26 left ASSIGNMENT.MODIFIED_TS as it was too. Another 11 lines were reversed and their rows are gone from both tables, which no load of changed rows can see. Invoice lines are safe to load by POSTED_TS: they are never edited or removed.

#### 4. Data model

(picture: Star schema of the Power BI model with dimension tables on top and fact tables below)

Figure 2. The Power BI model.

##### 4.1 Dimensions

| **Table**     | **Grain**                                      | **History**   | **Notes**                                                                                                 |
|---------------|------------------------------------------------|---------------|-----------------------------------------------------------------------------------------------------------|
| DimDate       | One row per calendar day, 2023 to 2028         | None          | Marked as the date table. IsLoaded is 1 up to the last day loaded. MonthsBack is 0 for the running month. |
| DimBranch     | One row per branch (7)                         | None          | No manager address here. See SecUserBranch.                                                               |
| DimClass      | One row per category class (23)                | Add only      |                                                                                                           |
| SecUserBranch | One row per person per branch                  | Kept by BI    | Adaeze Shaw has two rows, SUP and ASH. Duluth and Hibbing have two people each. Hidden in the model.      |
| DimAsset      | One row per machine, sold and re-rent included | Overwrite     | SQL only. Never deleted. InServiceDate and DisposalDate say when it counts. It holds no branch.           |
| AssetBranch   | One row per machine per stay in a branch       | Full, by date | SQL only. Built from TRANSFER. This is where the branch on any day comes from.                            |
| DimCustomer   | One row per customer                           | Overwrite     | SQL only. The name is carried on P3 and P4 rows.                                                          |

##### 4.2 Daily facts, as corrected

| **Table**      | **Grain**                                | **What it holds**                                                                                                                                                                          |
|----------------|------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| FactFleetDay   | One own machine, one day                 | OEC, and the same OEC again in OnRentOEC if it was on rent at close of day. Branch is the branch of that day. About 2,440 rows a day, 3 million to the end of April 2026. SQL only.        |
| FactRentDay    | One contract line, one day, one source   | Rent earned that day. Source is INV (from an invoice), CM (from a credit memo) or ACC (earned, not yet invoiced). Carries the machine and both branches. About 1,240 rows a day. SQL only. |
| FactBranchDay  | One branch, one class, one day           | The two facts above added up: OEC, OnRentOEC, RentOwned, RentWritten. At most 196,000 rows to the end of April 2026. **This is what the model imports.**                                   |
| FactBranchRank | One branch, one period, one class or ALL | Rank on time utilization for each day, month, quarter and year to date.                                                                                                                    |

These tables always show what RentLedger says now. A machine called off on the 12th and keyed a month later shows as off on the 12th.

**Size.** Daily detail is kept in Azure SQL, where it can be traced. The pages ask for branch, class and day, never a single machine except on P3 and P4, so the model imports FactBranchDay and not the machine rows. The whole model is under half a million rows, which is far inside the 1 GB limit and keeps the refresh short. If Hector Cook later wants to drill to one machine, FactFleetDay at 3 million narrow rows would also fit.

##### 4.3 Month-end tables, as closed

| **Table**        | **Grain**                                        | **What it holds**                                                                                                                            |
|------------------|--------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| PeriodControl    | One row per month                                | OPEN or LOCKED, and the day Finance closed                                                                                                   |
| CloseFleet       | Month, as-of date, machine, branch               | Fleet and on-rent OEC-days for the month, as the books stood that night                                                                      |
| CloseRent        | Month, as-of date, ledger account, line, machine | Rent in the same four accounts the ledger uses: 4010, 4011, 4012, 4019                                                                       |
| LedgerControl    | Month, branch, account                           | The four accounts typed in from the Controller’s print                                                                                       |
| BonusGate        | One row per change of gate                       | 48% from 1 January 2026. Changing it later does not touch a locked month                                                                     |
| ScorecardMonth   | Month, branch                                    | M1 to M5, rent written, gate and result. Never changes once LOCKED. Basis is EXCEL for months paid from the old scorecard and FUS after that |
| ScorecardCompany | Month                                            | The company figures for the same months. Kept apart so that branch security does not hide them                                               |

From the first of the following month until the lock, one candidate is kept for each night. When Finance says which day it closed, that night is the one that is locked. Nobody has to be ready on the evening itself.

##### 4.4 Relationships in the model

| **From (many)**                                                          | **To (one)**                 |
|--------------------------------------------------------------------------|------------------------------|
| FactBranchDay\[Date\], \[BranchKey\], \[CatClass\]                       | DimDate, DimBranch, DimClass |
| ScorecardMonth\[PeriodMonth\], \[BranchKey\]                             | DimDate, DimBranch           |
| FactBranchRank\[BranchKey\]                                              | DimBranch                    |
| CompanyDay\[Date\], ScorecardCompany\[PeriodMonth\], CrossRental\[Date\] | DimDate                      |
| MorningList, SecUserBranch                                               | None                         |

All are active and single direction. Do not use USERELATIONSHIP anywhere: it returns an error for a reader whose role filters DimBranch. That is why rent by owner and rent by writer are two columns and not two relationships. Do not join CompanyDay, ScorecardCompany, CrossRental or MorningList to DimBranch.

#### 5. Business rules

| **Ref** | **Rule**                                                                                                                                                                                                                                                                        | **From**                              |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| R1      | Own fleet is OWNERSHIP OWN or LSE. RR is left out of cost and revenue. It appears only on P4, because it still has to be picked up.                                                                                                                                             | M1, M3                                |
| R2      | Machines that are down stay in fleet OEC. STATUS is the status now and is not used in any measure.                                                                                                                                                                              | M1, workshop                          |
| R3      | A machine is in the fleet from IN_SERVICE_DATE, included, to DISPOSAL_DATE, not included.                                                                                                                                                                                       | M1                                    |
| R4      | The branch of a machine on a day is the last branch to check it in by close of that day. In transit it stays with the sender.                                                                                                                                                   | Req. 3                                |
| R5      | A machine is on rent for a day if OUT_TS falls on or before that day and OFF_RENT_TS is empty or falls after it. RETURN_TS is not used, except to close a row that has a return and no call-off (there are none in either extract).                                             | M2                                    |
| R6      | Times are held in UTC. Convert with AT TIME ZONE 'UTC' AT TIME ZONE 'Central Standard Time' before a date is taken. In SQL Server that name covers daylight saving as well. Date columns are already local.                                                                     | M2                                    |
| R7      | Rent is charge code RENT. An invoice or credit amount is spread evenly over BILL_FROM to BILL_TO, both included.                                                                                                                                                                | M3, ledger basis                      |
| R8      | Days earned and not yet invoiced are worth the line rate divided by 1 (D), 7 (W) or 28 (M). The day out is billed. The day called off is not. Out and off on one day is one day.                                                                                                | M3, data guide                        |
| R9      | A line can have more than one machine. Each day of rent belongs to the machine on the job at close of that day. If it went out and came off the same day, it belongs to that machine.                                                                                           | Workshop                              |
| R10     | **Revenue in M3 and M4 belongs to the branch that owns the machine.** Its cost is on that side, so its rent is too. Rent by the branch that wrote the contract is shown beside it as Rent Written and is the figure that agrees to the ledger. The company totals are the same. | Workshop, ledger                      |
| R11     | Dollar utilization is rent times 365, over the days in the period, over average fleet OEC. The same formula serves a month, a quarter or year to date.                                                                                                                          | M4                                    |
| R12     | Average fleet OEC is the sum over the days divided by all the days in the period, including days when a class had no machines in a branch.                                                                                                                                      | M1                                    |
| R13     | A closed month keeps the figures it closed on. A credit or late call-off found afterwards goes into the ledger view of the month it is found, and into the corrected history on the day it belongs to.                                                                          | V. Scott, S. Lewis, H. Cook, 16 April |
| R14     | The gate is met when time utilization, rounded to one decimal of a percent, is at or above the gate in force for the month. The figure tested is the figure printed.                                                                                                            | Design choice                         |

#### 6. Load procedures

**What has been run.** The queries in 6.4 to 6.9, the checks in 6.11 and the views in 6.12 were run on both RentLedger extracts in SQLite, after changes of syntax. They give the control figures and agree with the March ledger. Nothing here has been compiled on Azure SQL, and the lock, the nightly wrapper and the measures in section 7 have not been run at all. Expect to fix syntax. Do not change a rule without asking.

##### 6.1 Extract

> -- Every night: read in full  
> SELECT ASSET_NO, CAT_CLASS, CLASS_DESC, MAKE_MODEL, OWNERSHIP, OEC, IN_SERVICE_DATE,  
> CURRENT_BRANCH, STATUS, DISPOSAL_DATE FROM RL.ASSET;  
> SELECT TRANSFER_NO, ASSET_NO, FROM_BRANCH, TO_BRANCH, SHIP_TS, RECEIVE_TS FROM RL.TRANSFER;  
> SELECT CONTRACT_NO, LINE_NO, CONTRACT_BRANCH, CUSTOMER_NO, JOBSITE, CAT_CLASS,  
> RATE_TYPE, RATE_AMT FROM RL.CONTRACT_LINE;  
> SELECT ASSIGN_ID, CONTRACT_NO, LINE_NO, ASSET_NO, OUT_TS, OFF_RENT_TS, RETURN_TS,  
> ASSIGN_REASON FROM RL.ASSIGNMENT;  
> SELECT CUSTOMER_NO, CUSTOMER_NAME FROM RL.CUSTOMER;  
>   
> -- Every night: new rent lines. @LastPosted is the highest PostedUtc in mart.RentInvoice.  
> -- Three days are read again; lines already held are skipped by key.  
> SELECT INVOICE_NO, INV_LINE, INVOICE_DATE, CONTRACT_NO, LINE_NO, BILL_FROM, BILL_TO,  
> AMOUNT, POSTED_TS  
> FROM RL.INVOICE_LINE  
> WHERE CHARGE_CODE = 'RENT' AND POSTED_TS \> DATEADD(DAY, -3, @LastPosted);  
>   
> -- First load and Sunday: the same query without the POSTED_TS condition.

Empty each staging table before its copy. Copy the columns as they are: no conversion in staging. Staging tables use the RentLedger column names and types from the data guide. Run the copies in this order: ASSET, TRANSFER, ASSIGNMENT, CONTRACT_LINE, CUSTOMER, INVOICE_LINE.

##### 6.2 Nightly run

The pipeline calls this with @DataDate = yesterday, local time. It can be run twice for the same night and gives the same result.

> CREATE OR ALTER PROCEDURE mart.usp_Run_Mart @DataDate date, @FullRebuild bit = 0 AS  
> BEGIN  
> SET NOCOUNT, XACT_ABORT ON;  
> DECLARE @LastGood datetime2(0) = (SELECT MAX(EndUtc) FROM mart.RunLog  
> WHERE StepName = 'usp_Run_Mart' AND Result = 'OK');  
> INSERT mart.RunLog (DataDate, StepName, StartUtc)  
> VALUES (@DataDate, 'usp_Run_Mart', SYSUTCDATETIME());  
> DECLARE @RunID int = SCOPE_IDENTITY();  
> DECLARE @ThisMonth date = DATEADD(DAY, 1, EOMONTH(@DataDate, -1));  
>   
> EXEC mart.usp_Check_Staging @DataDate; -- stops the run if staging looks wrong (6.2)  
> EXEC mart.usp_Load_SmallDims; -- DimClass, DimCustomer  
> EXEC mart.usp_Load_DimAsset;  
> EXEC mart.usp_Load_AssetBranch;  
> EXEC mart.usp_Load_Contracts;  
> EXEC mart.usp_Load_RentInvoice;  
>   
> -- Rebuild from three months before this month, or from the first day billed  
> -- on anything posted since the last good run, whichever is earlier.  
> DECLARE @FromDate date = LEAST(DATEADD(MONTH, -3, @ThisMonth),  
> COALESCE((SELECT MIN(BillFrom) FROM mart.RentInvoice  
> WHERE LoadedUtc \> @LastGood), '9999-12-31'));  
> IF @FullRebuild = 1 OR @LastGood IS NULL OR @FromDate \< '2023-01-01'  
> SET @FromDate = '2023-01-01';  
>   
> UPDATE mart.DimDate  
> SET IsLoaded = CASE WHEN \[Date\] \<= @DataDate THEN 1 ELSE 0 END,  
> MonthsBack = DATEDIFF(MONTH, \[Date\], @DataDate);  
> EXEC mart.usp_Load_FactFleetDay @FromDate, @DataDate;  
> EXEC mart.usp_Load_FactRentDay @FromDate, @DataDate;  
> EXEC mart.usp_Load_FactBranchDay @FromDate;  
> EXEC mart.usp_Load_FactBranchRank;  
>   
> INSERT mart.PeriodControl (PeriodMonth)  
> SELECT @ThisMonth  
> WHERE NOT EXISTS (SELECT 1 FROM mart.PeriodControl WHERE PeriodMonth = @ThisMonth);  
>   
> -- Every month not yet locked, oldest first.  
> DECLARE @P date = (SELECT MIN(PeriodMonth) FROM mart.PeriodControl WHERE Status = 'OPEN');  
> WHILE @P \<= @ThisMonth  
> BEGIN  
> EXEC mart.usp_Load_CloseMonth @P, @DataDate;  
> EXEC mart.usp_Load_Scorecard @P, @DataDate, 'OPEN';  
> SET @P = DATEADD(MONTH, 1, @P);  
> END;  
>   
> -- The running month needs only tonight's candidate.  
> -- An ended month keeps every night until it is locked.  
> DELETE FROM mart.CloseFleet WHERE PeriodMonth = @ThisMonth AND AsOfDate \< @DataDate;  
> DELETE FROM mart.CloseRent WHERE PeriodMonth = @ThisMonth AND AsOfDate \< @DataDate;  
> EXEC mart.usp_Check_Mart @DataDate; -- stops the run if a check fails (6.11)  
> UPDATE mart.RunLog SET EndUtc = SYSUTCDATETIME(), Result = 'OK' WHERE RunID = @RunID;  
> END;

Because contracts are replaced each night, a short read would look like deleted contracts. This check stops it.

> CREATE OR ALTER PROCEDURE mart.usp_Check_Staging @DataDate date AS  
> BEGIN  
> SET NOCOUNT ON;  
> DECLARE @Now TABLE (StepName varchar(60), RowCnt int);  
> INSERT @Now  
> SELECT 'stg.Asset', COUNT(\*) FROM stg.Asset UNION ALL  
> SELECT 'stg.Transfer', COUNT(\*) FROM stg.Transfer UNION ALL  
> SELECT 'stg.ContractLine', COUNT(\*) FROM stg.ContractLine UNION ALL  
> SELECT 'stg.Assignment', COUNT(\*) FROM stg.Assignment UNION ALL  
> SELECT 'stg.Customer', COUNT(\*) FROM stg.Customer;  
>   
> -- A short read would look like deleted contracts. Stop if any table is empty or  
> -- has shrunk by more than 1% since the last good run.  
> IF EXISTS (SELECT 1 FROM @Now n  
> LEFT JOIN mart.RunLog g ON g.RunID = (SELECT MAX(RunID) FROM mart.RunLog  
> WHERE StepName = n.StepName AND Result = 'OK')  
> WHERE n.RowCnt = 0 OR n.RowCnt \< 0.99 \* COALESCE(g.RowsRead, 0))  
> BEGIN  
> THROW 50001, 'A staging table is empty or has lost rows. Run stopped.', 1;  
> END;  
>   
> INSERT mart.RunLog (DataDate, StepName, StartUtc, EndUtc, RowsRead, Result)  
> SELECT @DataDate, StepName, SYSUTCDATETIME(), SYSUTCDATETIME(), RowCnt, 'OK' FROM @Now;  
> END;

##### 6.3 Classes, customers and machines

> CREATE OR ALTER PROCEDURE mart.usp_Load_SmallDims AS  
> BEGIN  
> SET NOCOUNT, XACT_ABORT ON;  
> INSERT mart.DimClass (CatClass, ClassDesc)  
> SELECT s.CAT_CLASS, MAX(s.CLASS_DESC) FROM stg.Asset s  
> WHERE NOT EXISTS (SELECT 1 FROM mart.DimClass t WHERE t.CatClass = s.CAT_CLASS)  
> GROUP BY s.CAT_CLASS;  
>   
> UPDATE t SET CustomerName = s.CUSTOMER_NAME  
> FROM mart.DimCustomer t JOIN stg.Customer s ON s.CUSTOMER_NO = t.CustomerNo  
> WHERE t.CustomerName \<\> s.CUSTOMER_NAME;  
>   
> INSERT mart.DimCustomer (CustomerNo, CustomerName)  
> SELECT s.CUSTOMER_NO, s.CUSTOMER_NAME FROM stg.Customer s  
> WHERE NOT EXISTS (SELECT 1 FROM mart.DimCustomer t WHERE t.CustomerNo = s.CUSTOMER_NO);  
> END;
>
> CREATE OR ALTER PROCEDURE mart.usp_Load_DimAsset AS  
> BEGIN  
> SET NOCOUNT, XACT_ABORT ON;  
> BEGIN TRAN;  
> UPDATE t  
> SET CatClass = s.CAT_CLASS, MakeModel = s.MAKE_MODEL, Ownership = s.OWNERSHIP, OEC = s.OEC,  
> InServiceDate = s.IN_SERVICE_DATE, DisposalDate = s.DISPOSAL_DATE, StatusCode = s.STATUS  
> FROM mart.DimAsset t  
> JOIN stg.Asset s ON s.ASSET_NO = t.AssetNo;  
>   
> INSERT mart.DimAsset (AssetNo, CatClass, MakeModel, Ownership, OEC,  
> InServiceDate, DisposalDate, StatusCode)  
> SELECT s.ASSET_NO, s.CAT_CLASS, s.MAKE_MODEL, s.OWNERSHIP, s.OEC,  
> s.IN_SERVICE_DATE, s.DISPOSAL_DATE, s.STATUS  
> FROM stg.Asset s  
> WHERE NOT EXISTS (SELECT 1 FROM mart.DimAsset t WHERE t.AssetNo = s.ASSET_NO);  
> COMMIT; -- no DELETE: sold machines stay, with their disposal date  
> END;

##### 6.4 Branch of each machine by date

> CREATE OR ALTER PROCEDURE mart.usp_Load_AssetBranch AS  
> BEGIN  
> SET NOCOUNT, XACT_ABORT ON;  
> BEGIN TRAN;  
> TRUNCATE TABLE mart.AssetBranch;  
>   
> WITH Received AS ( -- each day a machine was checked in; the last check-in of a day wins  
> SELECT t.ASSET_NO, t.TO_BRANCH AS BranchCode,  
> mart.ufn_LocalDate(t.RECEIVE_TS) AS FromDate,  
> ROW_NUMBER() OVER (PARTITION BY t.ASSET_NO, mart.ufn_LocalDate(t.RECEIVE_TS)  
> ORDER BY t.RECEIVE_TS DESC) AS rn  
> FROM stg.Transfer t  
> WHERE t.RECEIVE_TS IS NOT NULL  
> ),  
> FirstMove AS ( -- where the machine was before its first recorded transfer  
> SELECT t.ASSET_NO, t.FROM_BRANCH,  
> ROW_NUMBER() OVER (PARTITION BY t.ASSET_NO ORDER BY t.SHIP_TS) AS rn  
> FROM stg.Transfer t  
> ),  
> Points AS (  
> SELECT a.ASSET_NO, CAST('1900-01-01' AS date) AS FromDate,  
> COALESCE(f.FROM_BRANCH, a.CURRENT_BRANCH) AS BranchCode  
> FROM stg.Asset a  
> LEFT JOIN FirstMove f ON f.ASSET_NO = a.ASSET_NO AND f.rn = 1  
> UNION ALL  
> SELECT r.ASSET_NO, r.FromDate, r.BranchCode FROM Received r WHERE r.rn = 1  
> )  
> INSERT mart.AssetBranch (AssetNo, BranchKey, FromDate, ToDate)  
> SELECT p.ASSET_NO, b.BranchKey, p.FromDate,  
> LEAD(p.FromDate, 1, CAST('9999-12-31' AS date))  
> OVER (PARTITION BY p.ASSET_NO ORDER BY p.FromDate)  
> FROM Points p  
> JOIN mart.DimBranch b ON b.BranchCode = p.BranchCode;  
> COMMIT;  
> END;

##### 6.5 Contracts and rent invoices

> CREATE OR ALTER PROCEDURE mart.usp_Load_Contracts AS  
> BEGIN  
> SET NOCOUNT, XACT_ABORT ON;  
> BEGIN TRAN;  
> TRUNCATE TABLE mart.ContractLine;  
> INSERT mart.ContractLine (ContractNo, LineNum, ContractBranchKey, CustomerNo, JobSite,  
> CatClass, RateType, RateAmt, DayRate)  
> SELECT s.CONTRACT_NO, s.LINE_NO, b.BranchKey, s.CUSTOMER_NO, s.JOBSITE,  
> s.CAT_CLASS, s.RATE_TYPE, s.RATE_AMT,  
> CAST(s.RATE_AMT AS decimal(19,8))  
> / CASE s.RATE_TYPE WHEN 'D' THEN 1.0 WHEN 'W' THEN 7.0 WHEN 'M' THEN 28.0 END  
> FROM stg.ContractLine s  
> JOIN mart.DimBranch b ON b.BranchCode = s.CONTRACT_BRANCH;  
>   
> TRUNCATE TABLE mart.Assignment;  
> INSERT mart.Assignment (AssignID, ContractNo, LineNum, AssetNo, OutLocal, OffRentLocal, ReturnLocal,  
> OutDate, OffDate, NextOutDate, AssignReason)  
> SELECT s.ASSIGN_ID, s.CONTRACT_NO, s.LINE_NO, s.ASSET_NO,  
> mart.ufn_Local(s.OUT_TS), mart.ufn_Local(s.OFF_RENT_TS), mart.ufn_Local(s.RETURN_TS),  
> mart.ufn_LocalDate(s.OUT_TS),  
> mart.ufn_LocalDate(COALESCE(s.OFF_RENT_TS, s.RETURN_TS)),  
> LEAD(mart.ufn_LocalDate(s.OUT_TS))  
> OVER (PARTITION BY s.CONTRACT_NO, s.LINE_NO ORDER BY s.OUT_TS, s.ASSIGN_ID),  
> s.ASSIGN_REASON  
> FROM stg.Assignment s;  
> COMMIT;  
> END;
>
> CREATE OR ALTER PROCEDURE mart.usp_Load_RentInvoice AS  
> BEGIN  
> SET NOCOUNT, XACT_ABORT ON;  
> INSERT mart.RentInvoice (InvoiceNo, InvLine, InvoiceDate, ContractNo, LineNum,  
> BillFrom, BillTo, Amount, DayAmount, PostedUtc, LoadedUtc)  
> SELECT s.INVOICE_NO, s.INV_LINE, s.INVOICE_DATE, s.CONTRACT_NO, s.LINE_NO,  
> s.BILL_FROM, s.BILL_TO, s.AMOUNT,  
> s.AMOUNT \* 1.0 / (DATEDIFF(DAY, s.BILL_FROM, s.BILL_TO) + 1),  
> s.POSTED_TS, SYSUTCDATETIME()  
> FROM stg.InvoiceRent s  
> WHERE NOT EXISTS (SELECT 1 FROM mart.RentInvoice t  
> WHERE t.InvoiceNo = s.INVOICE_NO AND t.InvLine = s.INV_LINE);  
> END;

##### 6.6 FactFleetDay

> CREATE OR ALTER PROCEDURE mart.usp_Load_FactFleetDay @FromDate date, @DataDate date AS  
> BEGIN  
> SET NOCOUNT, XACT_ABORT ON;  
> BEGIN TRAN;  
> DELETE FROM mart.FactFleetDay WHERE \[Date\] \>= @FromDate;  
>   
> INSERT mart.FactFleetDay (\[Date\], AssetKey, BranchKey, OEC, OnRentOEC)  
> SELECT d.\[Date\], a.AssetKey, ab.BranchKey, a.OEC,  
> CASE WHEN r.AssetNo IS NULL THEN 0 ELSE a.OEC END  
> FROM mart.DimDate d  
> JOIN mart.DimAsset a ON a.Ownership IN ('OWN','LSE')  
> AND a.InServiceDate \<= d.\[Date\]  
> AND (a.DisposalDate IS NULL OR a.DisposalDate \> d.\[Date\])  
> JOIN mart.AssetBranch ab ON ab.AssetNo = a.AssetNo  
> AND ab.FromDate \<= d.\[Date\] AND ab.ToDate \> d.\[Date\]  
> LEFT JOIN (SELECT DISTINCT d2.\[Date\], s.AssetNo  
> FROM mart.DimDate d2  
> JOIN mart.Assignment s ON s.OutDate \<= d2.\[Date\]  
> AND (s.OffDate IS NULL OR s.OffDate \> d2.\[Date\])  
> WHERE d2.\[Date\] BETWEEN @FromDate AND @DataDate) r  
> ON r.\[Date\] = d.\[Date\] AND r.AssetNo = a.AssetNo  
> WHERE d.\[Date\] BETWEEN @FromDate AND @DataDate;  
> COMMIT;  
> END;

##### 6.7 FactRentDay

NextOutDate does the work for swaps. When a second machine goes out on the 12th, the first holds the line to the 11th and the second from the 12th. No day is counted twice.

> CREATE OR ALTER PROCEDURE mart.usp_Load_FactRentDay @FromDate date, @DataDate date AS  
> BEGIN  
> SET NOCOUNT, XACT_ABORT ON;  
> BEGIN TRAN;  
> DELETE FROM mart.FactRentDay WHERE \[Date\] \>= @FromDate;  
>   
> WITH LineSpan AS ( -- first and last day of rent on each line  
> SELECT s.ContractNo, s.LineNum, MIN(s.OutDate) AS FirstDay,  
> CASE WHEN COUNT(\*) \> COUNT(s.OffDate) THEN @DataDate  
> WHEN MAX(s.OffDate) \<= MIN(s.OutDate) THEN MIN(s.OutDate) -- same day: one day  
> ELSE DATEADD(DAY, -1, MAX(s.OffDate)) END AS LastDay -- day called off is free  
> FROM mart.Assignment s  
> GROUP BY s.ContractNo, s.LineNum  
> ),  
> Billed AS ( -- how far invoices (not credits) have billed each line  
> SELECT i.ContractNo, i.LineNum, MAX(i.BillTo) AS BilledTo  
> FROM mart.RentInvoice i  
> WHERE i.InvoiceNo LIKE 'IN-%'  
> GROUP BY i.ContractNo, i.LineNum  
> ),  
> LineDay AS (  
> SELECT d.\[Date\], i.ContractNo, i.LineNum,  
> CASE WHEN i.InvoiceNo LIKE 'CM-%' THEN 'CM' ELSE 'INV' END AS Source,  
> i.InvoiceNo, i.InvLine, i.InvoiceDate, i.DayAmount AS Amount  
> FROM mart.RentInvoice i  
> JOIN mart.DimDate d ON d.\[Date\] BETWEEN i.BillFrom AND i.BillTo  
> WHERE d.\[Date\] BETWEEN @FromDate AND @DataDate  
> UNION ALL  
> SELECT d.\[Date\], l.ContractNo, l.LineNum, 'ACC', NULL, NULL, NULL, c.DayRate  
> FROM LineSpan l  
> JOIN mart.ContractLine c ON c.ContractNo = l.ContractNo AND c.LineNum = l.LineNum  
> LEFT JOIN Billed b ON b.ContractNo = l.ContractNo AND b.LineNum = l.LineNum  
> JOIN mart.DimDate d ON d.\[Date\] \>= l.FirstDay AND d.\[Date\] \<= l.LastDay  
> AND (b.BilledTo IS NULL OR d.\[Date\] \> b.BilledTo)  
> WHERE d.\[Date\] BETWEEN @FromDate AND @DataDate  
> )  
> INSERT mart.FactRentDay (\[Date\], ContractNo, LineNum, Source, InvoiceNo, InvLine, InvoiceDate,  
> AssetKey, ContractBranchKey, AssetBranchKey, Amount)  
> SELECT x.\[Date\], x.ContractNo, x.LineNum, x.Source, x.InvoiceNo, x.InvLine, x.InvoiceDate,  
> a.AssetKey, c.ContractBranchKey, ab.BranchKey, x.Amount  
> FROM LineDay x  
> JOIN mart.ContractLine c ON c.ContractNo = x.ContractNo AND c.LineNum = x.LineNum  
> JOIN mart.Assignment s ON s.ContractNo = x.ContractNo AND s.LineNum = x.LineNum  
> AND s.OutDate \<= x.\[Date\] -- the machine on the job at close  
> AND (s.NextOutDate IS NULL OR s.NextOutDate \> x.\[Date\])  
> JOIN mart.DimAsset a ON a.AssetNo = s.AssetNo AND a.Ownership IN ('OWN','LSE')  
> JOIN mart.AssetBranch ab ON ab.AssetNo = s.AssetNo  
> AND ab.FromDate \<= x.\[Date\] AND ab.ToDate \> x.\[Date\];  
> COMMIT;  
> END;

##### 6.8 FactBranchDay and FactBranchRank

> CREATE OR ALTER PROCEDURE mart.usp_Load_FactBranchDay @FromDate date AS  
> BEGIN  
> SET NOCOUNT, XACT_ABORT ON;  
> BEGIN TRAN;  
> DELETE FROM mart.FactBranchDay WHERE \[Date\] \>= @FromDate;  
>   
> INSERT mart.FactBranchDay (\[Date\], BranchKey, CatClass, OEC, OnRentOEC, RentOwned, RentWritten)  
> SELECT u.\[Date\], u.BranchKey, u.CatClass,  
> SUM(u.OEC), SUM(u.OnRentOEC), SUM(u.RentOwned), SUM(u.RentWritten)  
> FROM (  
> SELECT f.\[Date\], f.BranchKey, a.CatClass, f.OEC, f.OnRentOEC, 0 AS RentOwned, 0 AS RentWritten  
> FROM mart.FactFleetDay f JOIN mart.DimAsset a ON a.AssetKey = f.AssetKey  
> WHERE f.\[Date\] \>= @FromDate  
> UNION ALL  
> SELECT r.\[Date\], r.AssetBranchKey, a.CatClass, 0, 0, r.Amount, 0  
> FROM mart.FactRentDay r JOIN mart.DimAsset a ON a.AssetKey = r.AssetKey  
> WHERE r.\[Date\] \>= @FromDate  
> UNION ALL  
> SELECT r.\[Date\], r.ContractBranchKey, a.CatClass, 0, 0, 0, r.Amount  
> FROM mart.FactRentDay r JOIN mart.DimAsset a ON a.AssetKey = r.AssetKey  
> WHERE r.\[Date\] \>= @FromDate  
> ) u  
> GROUP BY u.\[Date\], u.BranchKey, u.CatClass;  
> COMMIT;  
> END;
>
> CREATE OR ALTER PROCEDURE mart.usp_Load_FactBranchRank AS  
> BEGIN  
> SET NOCOUNT, XACT_ABORT ON;  
> BEGIN TRAN;  
> TRUNCATE TABLE mart.FactBranchRank;  
>   
> WITH P AS (  
> SELECT 'D' AS PeriodType, d.\[Date\] AS PeriodStart, f.BranchKey, f.CatClass, f.OEC, f.OnRentOEC  
> FROM mart.FactBranchDay f JOIN mart.DimDate d ON d.\[Date\] = f.\[Date\]  
> UNION ALL  
> SELECT 'M', d.MonthStart, f.BranchKey, f.CatClass, f.OEC, f.OnRentOEC  
> FROM mart.FactBranchDay f JOIN mart.DimDate d ON d.\[Date\] = f.\[Date\]  
> UNION ALL  
> SELECT 'Q', d.QuarterStart, f.BranchKey, f.CatClass, f.OEC, f.OnRentOEC  
> FROM mart.FactBranchDay f JOIN mart.DimDate d ON d.\[Date\] = f.\[Date\]  
> UNION ALL  
> SELECT 'Y', d.YearStart, f.BranchKey, f.CatClass, f.OEC, f.OnRentOEC  
> FROM mart.FactBranchDay f JOIN mart.DimDate d ON d.\[Date\] = f.\[Date\]  
> ),  
> G AS (  
> SELECT PeriodType, PeriodStart, BranchKey, CatClass, SUM(OnRentOEC) AS N, SUM(OEC) AS D  
> FROM P GROUP BY PeriodType, PeriodStart, BranchKey, CatClass  
> UNION ALL  
> SELECT PeriodType, PeriodStart, BranchKey, 'ALL', SUM(OnRentOEC), SUM(OEC)  
> FROM P GROUP BY PeriodType, PeriodStart, BranchKey  
> )  
> INSERT mart.FactBranchRank (PeriodType, PeriodStart, BranchKey, CatClass, RankNo)  
> SELECT PeriodType, PeriodStart, BranchKey, CatClass,  
> RANK() OVER (PARTITION BY PeriodType, PeriodStart, CatClass  
> ORDER BY CAST(N AS float) / D DESC)  
> FROM G  
> WHERE D \> 0;  
> COMMIT;  
> END;

##### 6.9 Month-end candidate and scorecard

The four accounts are built the way Finance builds them, so a difference can be traced account by account.

| **Account** | **What goes in**                                                                                                                                          |
|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4010        | All days on invoices dated in the month, and credits dated in the month for days in the month                                                             |
| 4011        | Days to month end that are earned but not on an invoice dated by month end. If the invoice has been posted since, its amount is used in place of the rate |
| 4012        | Last month’s 4011 as it was locked, with the sign turned                                                                                                  |
| 4019        | Credits dated in the month for days in an earlier month                                                                                                   |

> CREATE OR ALTER PROCEDURE mart.usp_Load_CloseMonth @PeriodMonth date, @DataDate date AS  
> BEGIN -- one candidate per night until the month is locked  
> SET NOCOUNT, XACT_ABORT ON;  
> IF EXISTS (SELECT 1 FROM mart.PeriodControl  
> WHERE PeriodMonth = @PeriodMonth AND Status = 'LOCKED') RETURN;  
>   
> DECLARE @PriorMonth date = DATEADD(MONTH, -1, @PeriodMonth);  
> DECLARE @EndDate date = LEAST(EOMONTH(@PeriodMonth), @DataDate);  
> DECLARE @PriorAsOf date = (SELECT COALESCE(p.CloseDate, @DataDate) FROM mart.PeriodControl p  
> WHERE p.PeriodMonth = @PriorMonth);  
> IF @PriorAsOf IS NULL  
> BEGIN  
> THROW 50010, 'Prior month is missing from mart.PeriodControl.', 1;  
> END;  
> IF NOT EXISTS (SELECT 1 FROM mart.CloseRent  
> WHERE PeriodMonth = @PriorMonth AND AsOfDate = @PriorAsOf AND Account = '4011')  
> BEGIN  
> THROW 50011, 'Prior month accrual is missing. Account 4012 would be wrong.', 1;  
> END;  
>   
> BEGIN TRAN;  
> DELETE FROM mart.CloseFleet WHERE PeriodMonth = @PeriodMonth AND AsOfDate = @DataDate;  
> DELETE FROM mart.CloseRent WHERE PeriodMonth = @PeriodMonth AND AsOfDate = @DataDate;  
>   
> INSERT mart.CloseFleet (PeriodMonth, AsOfDate, AssetKey, BranchKey,  
> FleetDays, OECDays, OnRentOECDays)  
> SELECT @PeriodMonth, @DataDate, f.AssetKey, f.BranchKey, COUNT(\*), SUM(f.OEC), SUM(f.OnRentOEC)  
> FROM mart.FactFleetDay f  
> WHERE f.\[Date\] BETWEEN @PeriodMonth AND @EndDate  
> GROUP BY f.AssetKey, f.BranchKey;  
>   
> INSERT mart.CloseRent (PeriodMonth, AsOfDate, Account, ContractNo, LineNum, AssetKey,  
> ContractBranchKey, AssetBranchKey, Amount)  
> SELECT @PeriodMonth, @DataDate, y.Account, y.ContractNo, y.LineNum, y.AssetKey,  
> y.ContractBranchKey, y.AssetBranchKey, SUM(y.Amount)  
> FROM (  
> SELECT CASE WHEN r.Source = 'CM' AND r.\[Date\] \< @PeriodMonth  
> THEN '4019' ELSE '4010' END AS Account,  
> r.ContractNo, r.LineNum, r.AssetKey, r.ContractBranchKey, r.AssetBranchKey, r.Amount  
> FROM mart.FactRentDay r  
> WHERE r.InvoiceDate BETWEEN @PeriodMonth AND @EndDate -- invoiced in the month  
> UNION ALL  
> SELECT '4011', r.ContractNo, r.LineNum, r.AssetKey,  
> r.ContractBranchKey, r.AssetBranchKey, r.Amount  
> FROM mart.FactRentDay r -- earned, not yet invoiced  
> WHERE r.\[Date\] \<= @EndDate -- at month end  
> AND (r.Source = 'ACC' OR r.InvoiceDate \> @EndDate)  
> AND (r.Source \<\> 'CM' OR r.\[Date\] \>= @PeriodMonth)  
> UNION ALL  
> SELECT '4012', c.ContractNo, c.LineNum, c.AssetKey,  
> c.ContractBranchKey, c.AssetBranchKey, -c.Amount  
> FROM mart.CloseRent c -- last month's accrual, reversed  
> WHERE c.PeriodMonth = @PriorMonth AND c.AsOfDate = @PriorAsOf AND c.Account = '4011'  
> ) y  

… (the rest is in the original file)
