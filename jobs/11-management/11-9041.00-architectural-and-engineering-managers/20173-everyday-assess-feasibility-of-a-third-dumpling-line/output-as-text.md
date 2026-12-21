# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Harborline\_L3\_feasibility\_model.xlsx

[Open the file](output/Harborline_L3_feasibility_model.xlsx) · Excel workbook, 229 KB

**Sheet: Summary**

| Harborline club pack: summary of results |   |   |   |   |
|---|---|---|---|---|
| Every figure on this sheet is a live formula. Change blue cells on Inputs, Calendar, Demand or Schedule and it recalculates. |   |   |   |   |
| 1. Can Line 2 carry it? | Buyer's volume | Test-market volume |   | Where |
| Periods (of 16) where Line 2 falls short, every Saturday worked | 16 | 15 |   | Line 2 check |
| Share of the pounds Line 2 could make | 0.5512 | 0.6635 |   | Line 2 check |
| First week below the ten-day rule on Line 2 alone | 2026-11-23 | 2026-12-07 |   | Launch delay, last column. Every spare shift from August 3, 2026 |
| 2. Does Line 3 work in Bay D? | Option A: FL-3000 | Option B: FL-2000 | Limit | Where |
| Fits with clearances | Yes | Yes |   | Bay D fit |
| Electrical service, amps | 1439.28 | 1221.95 | 1280 | A: OVER by 159   \|   B: OK, 58 left |
| Refrigeration, TR | 156 | 136 | 150 | A: OVER by 6   \|   B: OK, 14 left |
| Compressed air as installed, cfm | 273 | 248 | 215 | A: OVER by 58   \|   B: OVER by 33 |
| Compressed air with a third machine, cfm | 273 | 248 | 430 | A: OK, 157 left   \|   B: OK, 182 left |
| Steam, lb/hr | 4700 | 4250 | 5000 | A: OK, 300 left   \|   B: OK, 750 left |
| Wastewater, gal/day | 43800 | 41800 | 45000 | A: OK, 1,200 left   \|   B: OK, 3,200 left |
| 3. Can it run in time? | Option A: FL-3000 | Option B: FL-2000 |   | Where |
| First saleable product, equipment path | 2026-11-23 | 2026-09-14 |   | Schedule |
| First saleable product, with every lead time counted | 2027-08-02 | 2026-09-14 |   | Option A waits for PG&amp;E power (14 months shown, 18 possible) |
| Permit float before the June 29 shutdown, weeks | 1 | 2 |   | Schedule |
| If the June shutdown is missed: first saleable product | 2026-12-28 | 2026-12-28 |   | Schedule |
| 4. Recommended plan through Lunar New Year 2028 | Buyer's volume | Test-market volume | What-if | Where |
| Lowest margin to the ten-day rule, any week, lb | 0 | 0 | 0 | Period plan. Zero means the plan runs right at the ten-day rule |
| Result | Works | Works | Works | Never below ten working days of stock |
| Need as % of Line 3 weekday capacity, nine weeks to Jan 21, 2028 | 1.0192 | 0.8467 |   | LNY 2028 stress |
| Stock above the ten-day rule planned by Nov 19, 2027, lb | 100000 | 10904.6 |   | LNY 2028 stress |
| Most pallets in Oakland | 168 | 87 | 118 | Period plan |
| Line 2 build before launch, lb | 131210 | 131210 |   | Calendar. 11 weekday shifts, August 3 to 28, 2026 |
| Workbook checks | All OK |   |   | Checks |
| How to rerun it |   |   |   |   |
| 1. New volume: Inputs section 1, buyer's bags per club. Or leave the two cases alone and use the What-if column in section 4. |   |   |   |   |
| 2. More or fewer crews, Saturdays, Line 2 help, a late start, or a different OEE: Inputs section 4. |   |   |   |   |
| 3. New PO date or lead time: Schedule. New holiday or Saturday pattern: Calendar. New Line 2 base plan: Line 2 check, columns B and D. |   |   |   |   |
| 4. The weekly sheets make each pound as late as weekday capacity allows. Red cells mean stock below the ten-day rule. |   |   |   |   |

**Sheet: Inputs**

| Inputs and case settings |   |   |   |   |
|---|---|---|---|---|
| Blue on cream = input. Black = formula. To rerun a new volume, change the bags per club figure in section 1. |   |   |   |   |
| 1. Harborline item and volume |   |   |   |   |
| Bags per club per week, buyer's forecast | 130 |   |   | Sales workbook Rev 3. With endcap and four demo weekends |
| Bags per club per week, test market | 108 |   |   | 14 clubs, 12 weeks, 18,144 bags. No endcap |
| Clubs at launch | 118 |   |   | Sales workbook |
| Clubs from FY27 P04 | 142 |   |   | Sales workbook |
| Bag net weight, lb | 4 |   |   |   |
| Bags per case | 6 |   |   |   |
| Case net weight, lb | 24 |   |   |   |
| Cases per pallet | 60 |   |   | Ti 10 x Hi 6 |
| Pallet net weight, lb | 1440 |   |   |   |
| First ship date | 2026-10-05 |   |   | Buyer will not move it. Next reset March 2027 |
| Stock on hand required, working days | 10 |   |   | At first ship and at all times after, on that period's average weekly sales |
| Working days per week for the stock rule | 5 |   |   |   |
| 2. Plant running pattern |   |   |   |   |
| Line 2 rated speed, lb/hr | 2400 |   |   | Shift log |
| Scheduled production hours per shift | 7 |   |   | S. King: 7.0 after breaks and pre-op |
| Weekday shifts per day, Line 2 | 2 |   |   | A and B. Nights are the wet clean; no third shift |
| Line 2 good output as % of rated (OEE) | 0.71 |   |   | Calculated from 106 logged Line 2 shifts, FY25 Q4. Overwrite to test |
| Line 2 good lb per shift | 11928.2 |   |   |   |
| Norrland planning efficiency, after first year | 0.85 |   |   | Norrland note 1. Not used for planning |
| Ramp: weeks at part output after validation | 2 |   |   | Norrland note 1 |
| Ramp: share of normal output | 0.5 |   |   | Norrland note 1 |
| 3. Freezer |   |   |   |   |
| Holding freezer, pallet positions | 620 |   |   | R. Gilbert |
| Base business growth per year from FY26 | 0.03 |   |   | S. King: FY27 = FY26 + 3%. Same rate assumed for FY28 |
| 4. Case settings (each drives one weekly sheet) |   |   |   |   |
| Setting | Buyer's volume | Test-market volume | What-if | Notes |
| Bags per club per week | 130 | 108 | 108 | What-if: any volume you want to try |
| Norrland option (A = FL-3000, B = FL-2000) | B | B | B | Option A dates are equipment only. They ignore the power upgrade (see Schedule) |
| Line 3 rated speed, lb/hr | 2000 | 2000 | 2000 | Follows the option |
| Line 3 good output as % of rated (OEE) | 0.71 | 0.71 | 0.71 | Line 2's own figure. Reggie: do not assume a new line beats Line 2 in its first year |
| Line 3 weekday shifts per day (crews) | 2 | 2 | 1 | What-if is set to one crew, to test a smaller hire |
| Use Line 3 Saturdays (1 = yes, 0 = keep in reserve) | 0 | 0 | 1 | One 7-hour shift per week at most |
| Line 2 helps after launch (1 = yes, 0 = keep in reserve) | 0 | 0 | 1 | Uses Line 2 spare weekday and Saturday time |
| Weeks Line 3 is late against Schedule | 0 | 0 | 0 | Pushes first saleable product back. Use Launch delay to see Line 2 fill the gap |
| Minimum Line 3 run, shifts per weekday | 1 | 1 | 1 | Keeps one crew working every weekday |
| Line 3 good lb per shift | 9940.17 | 9940.17 | 9940.17 |   |
| Line 3 first saleable product | 2026-09-14 | 2026-09-14 | 2026-09-14 | From Schedule |
| Line 3 at full output from | 2026-09-28 | 2026-09-28 | 2026-09-28 |   |
| Second crew in production from | 2026-09-14 | 2026-09-14 | 2026-09-14 | Default: same day as the first crew. Type a date to bring the second crew in later |
| Stock above the ten-day rule to have by Fri Nov 19, 2027, lb | 100000 | 0 | 0 | Lunar New Year 2028 build. If above zero, Line 3 also runs every weekday shift from Nov 22 to Jan 21. 0 = only what weekday capacity makes necessary |

**Sheet: Demand**

| Harborline demand and stock rule by fiscal period |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cases rounded as in the Sales workbook. Ten-working-day stock = 2 x that period's average weekly sales. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | Buyer's volume |   |   |   | Test-market volume |   |   |   | What-if volume |   |
| Period | Starts (Mon) | Weeks | Ship weeks | Clubs | Seasonal index | Cases | Net lb | Avg lb per week | 10-day stock, lb | Cases | Net lb | Avg lb per week | 10-day stock, lb | Cases | Net lb |
| FY26 P08 | 2026-07-27 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FY26 P09 | 2026-08-24 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FY26 P10 | 2026-09-28 | 4 | 3 | 118 | 1 | 7670 | 184080 | 61360 | 122720 | 6372 | 152928 | 50976 | 101952 | 6372 | 152928 |
| FY26 P11 | 2026-10-26 | 4 | 4 | 118 | 1.05 | 10738 | 257712 | 64428 | 128856 | 8921 | 214104 | 53526 | 107052 | 8921 | 214104 |
| FY26 P12 | 2026-11-23 | 5 | 5 | 118 | 1.15 | 14701 | 352824 | 70564.8 | 141130 | 12213 | 293112 | 58622.4 | 117245 | 12213 | 293112 |
| FY27 P01 | 2026-12-28 | 4 | 4 | 118 | 1.3 | 13295 | 319080 | 79770 | 159540 | 11045 | 265080 | 66270 | 132540 | 11045 | 265080 |
| FY27 P02 | 2027-01-25 | 4 | 4 | 118 | 1.05 | 10738 | 257712 | 64428 | 128856 | 8921 | 214104 | 53526 | 107052 | 8921 | 214104 |
| FY27 P03 | 2027-02-22 | 5 | 5 | 118 | 0.9 | 11505 | 276120 | 55224 | 110448 | 9558 | 229392 | 45878.4 | 91756.8 | 9558 | 229392 |
| FY27 P04 | 2027-03-29 | 4 | 4 | 142 | 0.9 | 11076 | 265824 | 66456 | 132912 | 9202 | 220848 | 55212 | 110424 | 9202 | 220848 |
| FY27 P05 | 2027-04-26 | 4 | 4 | 142 | 0.88 | 10830 | 259920 | 64980 | 129960 | 8997 | 215928 | 53982 | 107964 | 8997 | 215928 |
| FY27 P06 | 2027-05-24 | 5 | 5 | 142 | 0.85 | 13076 | 313824 | 62764.8 | 125530 | 10863 | 260712 | 52142.4 | 104285 | 10863 | 260712 |
| FY27 P07 | 2027-06-28 | 4 | 4 | 142 | 0.85 | 10461 | 251064 | 62766 | 125532 | 8690 | 208560 | 52140 | 104280 | 8690 | 208560 |
| FY27 P08 | 2027-07-26 | 4 | 4 | 142 | 0.9 | 11076 | 265824 | 66456 | 132912 | 9202 | 220848 | 55212 | 110424 | 9202 | 220848 |
| FY27 P09 | 2027-08-23 | 5 | 5 | 142 | 0.95 | 14614 | 350736 | 70147.2 | 140294 | 12141 | 291384 | 58276.8 | 116554 | 12141 | 291384 |
| FY27 P10 | 2027-09-27 | 4 | 4 | 142 | 1 | 12307 | 295368 | 73842 | 147684 | 10224 | 245376 | 61344 | 122688 | 10224 | 245376 |
| FY27 P11 | 2027-10-25 | 4 | 4 | 142 | 1.05 | 12922 | 310128 | 77532 | 155064 | 10735 | 257640 | 64410 | 128820 | 10735 | 257640 |
| FY27 P12 | 2027-11-22 | 5 | 5 | 142 | 1.15 | 17691 | 424584 | 84916.8 | 169834 | 14697 | 352728 | 70545.6 | 141091 | 14697 | 352728 |
| FY28 P01 | 2027-12-27 | 4 | 4 | 142 | 1.3 | 15999 | 383976 | 95994 | 191988 | 13291 | 318984 | 79746 | 159492 | 13291 | 318984 |
| Total |   |   |   |   |   | 198699 | 4768776 |   |   | 165072 | 3961728 |   |   | 165072 | 3961728 |

… (more columns in the original file)

**Sheet: Line 2 check**

| Can Line 2 carry it? Spare capacity against Harborline, by period |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spare = Line 2 good output on two weekday shifts (plus one Saturday shift) less Selam's base plan. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line 2 capacity and its own work |   |   |   |   |   |   |   | Buyer's volume |   |   | Test-market volume |   |   |   |
| Period | Production days | Saturdays | Base demand, lb | Weekday good output, lb | Saturday good output, lb | Spare, weekdays only, lb | Spare with every Saturday, lb | Harborline plus stock change, lb | Over (+) / short (-) in the period, lb | Running balance, building ahead from August, lb | Harborline plus stock change, lb | Over (+) / short (-) in the period, lb | Running balance, building ahead from August, lb | Line 2 supply to date / Harborline need to date |
| FY26 P08 | 20 | 4 | 331000 | 477128 | 47712.8 | 146128 | 193841 | 0 | 193841 | 193841 | 0 | 193841 | 193841 |   |
| FY26 P09 | 24 | 5 | 438000 | 572554 | 59641 | 134554 | 194195 | 0 | 194195 | 388036 | 0 | 194195 | 388036 |   |
| FY26 P10 | 20 | 4 | 374000 | 477128 | 47712.8 | 103128 | 150841 | 306800 | -155959 | 232077 | 254880 | -104039 | 283997 | 1.7564 |
| FY26 P11 | 20 | 4 | 404000 | 477128 | 47712.8 | 73128.3 | 120841 | 263848 | -143007 | 89070.4 | 219204 | -98362.9 | 185634 | 1.1561 |
| FY26 P12 | 22 | 4 | 487000 | 524841 | 47712.8 | 37841.1 | 85554 | 365098 | -279544 | -190473 | 303305 | -217751 | -32116.4 | 0.7964 |
| FY27 P01 | 19 | 4 | 421000 | 453272 | 47712.8 | 32271.9 | 79984.7 | 337490 | -257506 | -447979 | 280375 | -200390 | -232507 | 0.6482 |
| FY27 P02 | 19 | 3 | 352000 | 453272 | 35784.6 | 101272 | 137057 | 227028 | -89971.5 | -537950 | 188616 | -51559.5 | -284066 | 0.6414 |
| FY27 P03 | 25 | 5 | 402000 | 596410 | 59641 | 194410 | 254051 | 257712 | -3660.58 | -541611 | 214097 | 39954.6 | -244112 | 0.6919 |
| FY27 P04 | 20 | 4 | 322000 | 477128 | 47712.8 | 155128 | 202841 | 288288 | -85446.9 | -627058 | 239515 | -36674.1 | -280786 | 0.6936 |
| FY27 P05 | 20 | 4 | 318000 | 477128 | 47712.8 | 159128 | 206841 | 256968 | -50126.9 | -677185 | 213468 | -6626.87 | -287413 | 0.706 |
| FY27 P06 | 24 | 5 | 391000 | 572554 | 59641 | 181554 | 241195 | 309394 | -68198.6 | -745383 | 257033 | -15837.8 | -303251 | 0.7147 |
| FY27 P07 | 15 | 3 | 258000 | 357846 | 35784.6 | 99846.2 | 135631 | 251066 | -115436 | -860819 | 208555 | -72924.4 | -376175 | 0.6994 |
| FY27 P08 | 20 | 4 | 340000 | 477128 | 47712.8 | 137128 | 184841 | 273204 | -88362.9 | -949182 | 226992 | -42150.9 | -418326 | 0.6974 |
| FY27 P09 | 24 | 5 | 450000 | 572554 | 59641 | 122554 | 182195 | 358118 | -175923 | -1,125,105.15 | 297514 | -115319 | -533644 | 0.6781 |
| FY27 P10 | 20 | 4 | 385000 | 477128 | 47712.8 | 92128.3 | 139841 | 302758 | -162916 | -1,288,021.62 | 251510 | -111669 | -645314 | 0.6608 |
| FY27 P11 | 20 | 4 | 416000 | 477128 | 47712.8 | 61128.3 | 108841 | 317508 | -208667 | -1,496,688.49 | 263772 | -154931 | -800244 | 0.6363 |
| FY27 P12 | 22 | 3 | 501000 | 524841 | 35784.6 | 23841.1 | 59625.8 | 439354 | -379728 | -1,876,416.34 | 364999 | -305373 | -1,105,617.94 | 0.588 |
| FY28 P01 | 19 | 3 | 433000 | 453272 | 35784.6 | 20271.9 | 56056.5 | 406130 | -350074 | -2,226,490.23 | 337385 | -281328 | -1,386,946.23 | 0.5512 |
| Totals |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Harborline need, FY26 P10 to FY28 P01, lb |   |   |   |   |   |   |   | 4960764 |   |   | 4121220 |   |   |   |
| Line 2 spare with every Saturday, FY26 P08 to FY28 P01, lb |   |   |   |   |   |   |   | 2,734,273.77 |   |   | 2,734,273.77 |   |   |   |
| Share of the need Line 2 could make |   |   |   |   |   |   |   | 0.5512 |   |   | 0.6635 |   |   |   |
| Periods where Line 2 alone falls short |   |   |   |   |   |   |   | 16 |   |   | 15 |   |   |   |
| Need by period = Harborline pounds shipped plus the change in the ten-day stock from the period before. FY26 P08 and P09 are the build-ahead window. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Largest volume Line 2 could carry alone (stock built ahead from August 2026, every Saturday) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share of buyer's volume |   |   |   |   |   |   |   | 0.5512 |   |   |   |   |   |   |
| Bags per club per week at all clubs |   |   |   |   |   |   |   | 71.6534 |   |   |   |   |   |   |

**Sheet: Period plan**

| Recommended plan by period through Lunar New Year 2028 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Roll-up of the weekly sheets. Case settings are on Inputs, section 4. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Buyer's volume, FL-2000, two crews, weekdays only |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Period | Harborline ships, lb | Rise in 10-day stock, lb | Line 3 weekday capacity, lb | Need as % of weekday capacity | Line 3 made, weekdays, lb | Line 3 made, Saturdays, lb | Line 2 made, lb | Closing stock, lb | 10-day rule, lb | Lowest margin to the rule in the period, lb | Most pallets to Oakland | Other pallets in holding freezer, peak in period | Lunar New Year build in this period? (1 = use yearly peak) |
| FY26 P08 | 0 | 0 | 0 |   | 0 | 0 | 107354 | 107354 | 0 | 0 | 0 | 483 | 0 |
| FY26 P09 | 0 | 0 | 99401.7 |   | 99401.7 | 0 | 23856.4 | 230612 | 0 | 131210 | 24 | 483 | 0 |
| FY26 P10 | 184080 | 122720 | 397607 | 0.7716 | 198803 | 0 | 0 | 245335 | 122720 | 116479 | 55 | 480 | 0 |
| FY26 P11 | 257712 | 6136 | 397607 | 0.6636 | 198803 | 0 | 0 | 186427 | 128856 | 45297.3 | 37 | 496 | 0 |
| FY26 P12 | 352824 | 12273.6 | 437368 | 0.8348 | 326186 | 0 | 0 | 159789 | 141130 | 0 | 13 | 522 | 0 |
| FY27 P01 | 319080 | 18410.4 | 377727 | 0.8935 | 318831 | 0 | 0 | 159540 | 159540 | 0 | 69 | 578 | 1 |
| FY27 P02 | 257712 | -30684 | 377727 | 0.601 | 227028 | 0 | 0 | 128856 | 128856 | 0 | 32 | 551 | 0 |
| FY27 P03 | 276120 | -18408 | 497009 | 0.5185 | 280176 | 0 | 0 | 132912 | 110448 | 0 | 0 | 515 | 0 |
| FY27 P04 | 265824 | 22464 | 397607 | 0.7251 | 265824 | 0 | 0 | 132912 | 132912 | 0 | 0 | 497 | 0 |
| FY27 P05 | 259920 | -2952 | 397607 | 0.6463 | 256968 | 0 | 0 | 129960 | 129960 | 0 | 0 | 498 | 0 |
| FY27 P06 | 313824 | -4430.4 | 477128 | 0.6484 | 372162 | 0 | 0 | 188298 | 125530 | 0 | 7 | 496 | 0 |
| FY27 P07 | 251064 | 2.4 | 298205 | 0.8419 | 195678 | 0 | 0 | 132912 | 125532 | 0 | 0 | 493 | 0 |
| FY27 P08 | 265824 | 7380 | 397607 | 0.6871 | 273206 | 0 | 0 | 140294 | 132912 | 0 | 0 | 498 | 0 |
| FY27 P09 | 350736 | 7382.4 | 477128 | 0.7506 | 358126 | 0 | 0 | 147684 | 140294 | 0 | 0 | 498 | 0 |
| FY27 P10 | 295368 | 7389.6 | 397607 | 0.7614 | 330039 | 0 | 0 | 182355 | 147684 | 0 | 2 | 495 | 0 |
| FY27 P11 | 310128 | 7380 | 397607 | 0.7985 | 397607 | 0 | 0 | 269834 | 155064 | 49160.4 | 79 | 511 | 0 |
| FY27 P12 | 424584 | 14769.6 | 437368 | 1.0045 | 437368 | 0 | 0 | 282617 | 169834 | 74724.2 | 159 | 578 | 1 |
| FY28 P01 | 383976 | 22154.4 | 377727 | 1.0752 | 377727 | 0 | 0 | 276368 | 191988 | 74156.6 | 168 | 596 | 1 |
| Total | 4768776 |   |   |   | 4,913,933.50 | 0 | 131210 |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   | Last year's reading for the same weeks, grown 3% a year from FY26. |   |
| Test-market volume, FL-2000, two crews, weekdays only |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Period | Harborline ships, lb | Rise in 10-day stock, lb | Line 3 weekday capacity, lb | Need as % of weekday capacity | Line 3 made, weekdays, lb | Line 3 made, Saturdays, lb | Line 2 made, lb | Closing stock, lb | 10-day rule, lb | Lowest margin to the rule in the period, lb | Most pallets to Oakland |   |   |
| FY26 P08 | 0 | 0 | 0 |   | 0 | 0 | 107354 | 107354 | 0 | 0 | 0 |   |   |
| FY26 P09 | 0 | 0 | 99401.7 |   | 99401.7 | 0 | 23856.4 | 230612 | 0 | 131210 | 24 |   |   |
| FY26 P10 | 152928 | 101952 | 397607 | 0.641 | 198803 | 0 | 0 | 276487 | 101952 | 169435 | 55 |   |   |
| FY26 P11 | 214104 | 5100 | 397607 | 0.5513 | 198803 | 0 | 0 | 261187 | 107052 | 143942 | 66 |   |   |
| FY26 P12 | 293112 | 10192.8 | 437368 | 0.6935 | 218684 | 0 | 0 | 186759 | 117245 | 54218.7 | 64 |   |   |
| FY27 P01 | 265080 | 15295.2 | 377727 | 0.7423 | 210861 | 0 | 0 | 132540 | 132540 | 0 | 70 |   |   |
| FY27 P02 | 214104 | -25488 | 377727 | 0.4993 | 188863 | 0 | 0 | 107299 | 107052 | 247.286 | 21 |   |   |
| FY27 P03 | 229392 | -15295.2 | 497009 | 0.4308 | 248504 | 0 | 0 | 126412 | 91756.8 | 15987.6 | 0 |   |   |
| FY27 P04 | 220848 | 18667.2 | 397607 | 0.6024 | 204860 | 0 | 0 | 110424 | 110424 | 0 | 0 |   |   |
| FY27 P05 | 215928 | -2460 | 397607 | 0.5369 | 213468 | 0 | 0 | 107964 | 107964 | 0 | 0 |   |   |
| FY27 P06 | 260712 | -3679.2 | 477128 | 0.5387 | 309168 | 0 | 0 | 156420 | 104285 | 0 | 0 |   |   |
| FY27 P07 | 208560 | -4.8 | 298205 | 0.6994 | 162564 | 0 | 0 | 110424 | 104280 | 0 | 0 |   |   |
| FY27 P08 | 220848 | 6144 | 397607 | 0.5709 | 226978 | 0 | 0 | 116554 | 110424 | 0 | 0 |   |   |
| FY27 P09 | 291384 | 6129.6 | 477128 | 0.6236 | 297518 | 0 | 0 | 122688 | 116554 | 0 | 0 |   |   |
| FY27 P10 | 245376 | 6134.4 | 397607 | 0.6326 | 251508 | 0 | 0 | 128820 | 122688 | 0 | 0 |   |   |
| FY27 P11 | 257640 | 6132 | 397607 | 0.6634 | 280816 | 0 | 0 | 151996 | 128820 | 0 | 0 |   |   |
| FY27 P12 | 352728 | 12271.2 | 437368 | 0.8345 | 360449 | 0 | 0 | 159717 | 141091 | 0 | 69 |   |   |
| FY28 P01 | 318984 | 18400.8 | 377727 | 0.8932 | 318759 | 0 | 0 | 159492 | 159492 | 0 | 87 |   |   |
| Total | 3961728 |   |   |   | 3,990,009.72 | 0 | 131210 |   |   |   |   |   |   |
| What-if case (Inputs section 4). As delivered: test-market volume, one crew, Saturdays, Line 2 helping |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Period | Harborline ships, lb | Rise in 10-day stock, lb | Line 3 weekday capacity, lb | Need as % of weekday capacity | Line 3 made, weekdays, lb | Line 3 made, Saturdays, lb | Line 2 made, lb | Closing stock, lb | 10-day rule, lb | Lowest margin to the rule in the period, lb | Most pallets to Oakland |   |   |
| FY26 P08 | 0 | 0 | 0 |   | 0 | 0 | 107354 | 107354 | 0 | 0 | 0 |   |   |
| FY26 P09 | 0 | 0 | 49700.9 |   | 49700.9 | 0 | 23856.4 | 180911 | 0 | 131210 | 0 |   |   |
| FY26 P10 | 152928 | 101952 | 198803 | 1.2821 | 198803 | 0 | 0 | 226787 | 101952 | 119735 | 21 |   |   |
| FY26 P11 | 214104 | 5100 | 198803 | 1.1026 | 198803 | 0 | 0 | 211486 | 107052 | 94241.3 | 31 |   |   |
| FY26 P12 | 293112 | 10192.8 | 218684 | 1.387 | 218684 | 0 | 0 | 137058 | 117245 | 4517.87 | 29 |   |   |
| FY27 P01 | 265080 | 15295.2 | 188863 | 1.4845 | 188863 | 39760.7 | 31938.2 | 132540 | 132540 | 0 | 51 |   |   |
| FY27 P02 | 214104 | -25488 | 188863 | 0.9987 | 188863 | 0 | 0 | 107299 | 107052 | 247.286 | 21 |   |   |
| FY27 P03 | 229392 | -15295.2 | 248504 | 0.8615 | 248504 | 0 | 0 | 126412 | 91756.8 | 15987.6 | 0 |   |   |
| FY27 P04 | 220848 | 18667.2 | 198803 | 1.2048 | 198803 | 6056.93 | 0 | 110424 | 110424 | 0 | 0 |   |   |
| FY27 P05 | 215928 | -2460 | 198803 | 1.0738 | 198803 | 14664.5 | 0 | 107964 | 107964 | 0 | 0 |   |   |
| FY27 P06 | 260712 | -3679.2 | 238564 | 1.0774 | 238564 | 24763.4 | 45840.4 | 156420 | 104285 | 0 | 0 |   |   |
| FY27 P07 | 208560 | -4.8 | 149103 | 1.3987 | 149103 | 13461.4 | 0 | 110424 | 104280 | 0 | 0 |   |   |
| FY27 P08 | 220848 | 6144 | 198803 | 1.1418 | 198803 | 26473.6 | 1700.56 | 116554 | 110424 | 0 | 0 |   |   |

… (6 more rows in the original file)

(1 chart on this sheet)

**Sheet: LNY 2028 stress**

| Lunar New Year 2028: how much slack is there? |   |   |   |   |   |
|---|---|---|---|---|---|
| The nine weeks from Mon Nov 22, 2027 to Fri Jan 21, 2028 (FY27 P12 and FY28 P01). Holiday is January 26, 2028. |   |   |   |   |   |
| Nine weeks to January 21, 2028 | Buyer's volume | Test-market volume |   |   |   |
| Harborline ships, lb | 808560 | 671712 |   |   |   |
| Rise in the ten-day stock from FY27 P12 to FY28 P01, lb | 22154.4 | 18400.8 |   |   |   |
| Pounds needed | 830714 | 690113 |   |   |   |
| Line 3 weekday shifts, two crews | 82 | 82 |   |   |   |
| Line 3 Saturday shifts available | 6 | 6 |   |   |   |
| Line 3 good lb per shift | 9940.17 | 9940.17 |   |   |   |
| Line 3 weekday output, lb | 815094 | 815094 |   |   |   |
| Need as % of weekday capacity | 1.0192 | 0.8467 |   |   |   |
| Over (+) / short (-) on weekdays alone, lb | -15620.2 | 124981 |   |   |   |
| Reserve: Line 3 Saturdays, lb | 59641 | 59641 |   |   |   |
| Reserve: Line 2 spare, weekdays only, lb | 44113 | 44113 |   |   |   |
| Over (+) / short (-) with both reserves, lb | 88133.8 | 228735 |   |   |   |
| Lowest Line 3 OEE that works, weekdays only, no early build | 0.7236 | 0.6011 |   |   |   |
| Lowest Line 3 OEE that works, with Saturdays, no early build | 0.6743 | 0.5602 |   |   |   |
| Stock above the ten-day rule planned by Fri Nov 19, 2027, lb | 100000 | 10904.6 | From the weekly plan. The least that works at these settings is shown in row 22. |   |   |
| One Line 3 Saturday shift, lb | 9940.17 | 9940.17 |   |   |   |
| Lowest Line 3 OEE that works after that build, weekdays only | 0.6365 | 0.5916 |   |   |   |
| Least stock above the rule that works on weekdays alone, lb | 25843.4 | 10904.6 |   |   |   |
| Over (+) / short (-) in the nine weeks, lb. Two crews, weekdays only |   |   |   |   |   |
| Bags per club per week  /  Line 3 OEE | 0.6 | 0.65 | 0.71 | 0.76 | 0.85 |
| 108 | -1331.96 | 56068 | 124962 | 182348 | 285668 |
| 120 | -78013.3 | -20613.3 | 48280.9 | 105667 | 208987 |
| 130 | -141914 | -84514.4 | -15620.2 | 41765.6 | 145086 |
| 143 | -224986 | -167586 | -98691.7 | -41305.8 | 62014.2 |
| Over (+) / short (-) in the nine weeks, lb. Two crews and six Saturdays |   |   |   |   |   |
| Bags per club per week  /  Line 3 OEE | 0.6 | 0.65 | 0.71 | 0.76 | 0.85 |
| 108 | 49068 | 110668 | 184603 | 246188 | 357068 |
| 120 | -27613.3 | 33986.7 | 107922 | 169507 | 280387 |
| 130 | -91514.4 | -29914.4 | 44020.8 | 105606 | 216486 |
| 143 | -174586 | -112986 | -39050.6 | 22534.2 | 133414 |
| A negative number is what must be in the freezer above the ten-day rule before November 22, 2027, or come from Line 2. |   |   |   |   |   |
| 76% = Line 2's figure with its changeover time added back (one SKU, no changeovers). 85% = Norrland. 143 = 10% above the buyer's forecast. |   |   |   |   |   |

**Sheet: Utilities**

| Utility check: plant peak plus each Norrland option |   |   |   |   |
|---|---|---|---|---|
| Plant peaks are read from the Utility data sheet. Norrland figures are at rated throughput. |   |   |   |   |
| Line 3 at rated throughput | Option A: FL-3000 | Option B: FL-2000 |   | Source |
| Rated throughput, lb/hr | 3000 | 2000 |   | NFS-26-0118 section 1 |
| Electrical running demand, kW | 252 | 148 |   | Section 2. Line motors and heaters only |
| Electrical connected load, kW | 305 | 186 |   | Section 2. Used for the feeder, not the service |
| Line power factor | 0.88 | 0.88 |   | Section 2 |
| Refrigeration at -40 F, TR | 62 | 42 |   | Section 2. Includes defrost and infiltration |
| Ammonia added, lb | 1400 | 900 |   | Section 2 |
| Steam, lb/hr | 1350 | 900 |   | Section 2 |
| Compressed air, cfm | 85 | 60 |   | Section 2 |
| Wastewater, gal/day | 7000 | 5000 |   | Section 2, including nightly clean |
| Crew per shift | 12 | 10 |   | Section 1. Excludes sanitation and maintenance |
| Plant capacity and peak | Value | Unit |   | Source |
| Main breaker rating | 1600 | A |   | R. Gilbert. 80% rated breaker, not 100% rated |
| Continuous loading allowed on that breaker | 0.8 |   |   | 80% rated |
| Service voltage | 480 | V |   | MSB, 3 phase |
| Plant peak demand | 604 | kW |   | PG&amp;E, highest 15 minutes, Oct-25 |
| Power factor at that peak | 0.88 |   |   | PG&amp;E |
| Refrigeration power | 2.5 | kW per TR |   | Measured, low side plus share of high side |
| Compressed air power | 0.2 | kW per cfm |   | R. Gilbert |
| Bay D lighting and make-up air | 25 | kW |   | Walkdown notes. Not in Norrland figures |
| Refrigeration installed, C-1 and C-2 | 150 | TR |   | Two at 75 TR. No standby. High side sized for 150 TR |
| Refrigeration peak | 94 | TR |   | Week ending 10/05/2025 |
| Air available with one compressor down | 215 | cfm |   | Plant rule since 2022. 430 cfm installed |
| Air peak | 188 | cfm |   | Week ending 12/14/2025 |
| Steam deliverable | 5000 | lb/hr |   | One boiler |
| Steam peak | 3350 | lb/hr |   | Week ending 01/18/2026 |
| Wastewater permit, daily maximum | 45000 | gal/day |   | SFPUC |
| Wastewater peak day | 36800 | gal/day |   | Week ending 11/02/2025, allergen clean |
| PG&amp;E transformer | 1500 | kVA |   | R. Gilbert |
| Ammonia on site now | 5400 | lb |   | Walkdown notes |
| Compressor added if a third air machine is bought | 215 | cfm |   | Same model as AC-1 and AC-2 |
| Electrical build-up | Option A: FL-3000 | Option B: FL-2000 |   | Working |
| Existing plant peak, kW | 604 | 604 |   |   |
| Line 3 motors and heaters, kW | 252 | 148 |   |   |
| Ammonia compressors for Line 3, kW | 155 | 105 |   | TR x 2.5 |
| Air compressor for Line 3, kW | 17 | 12 |   | cfm x 0.20 |
| Bay D lighting and make-up air, kW | 25 | 25 |   |   |
| New plant peak, kW | 1053 | 894 |   |   |
| New plant peak, kVA | 1196.59 | 1015.91 |   | Existing at PG&amp;E power factor, new at 0.88 |
| New plant peak, amps at 480 V | 1439.28 | 1221.95 |   |   |
| Amps allowed, continuous | 1280 | 1280 |   | 80% of 1,600 A |
| Amps left (+) or over (-) | -159.275 | 58.0513 |   |   |
| Kilowatts left (+) or over (-) | -116.529 | 42.4714 |   | At 0.88 power factor |
| Line 3 feeder: connected load x 125%, amps | 521.105 | 317.789 |   | For the spare 600 A frame space in section 3. Outside engineer to size |
| Result: plant peak plus Line 3 | Option A: FL-3000 | Option B: FL-2000 | Limit | Margin and verdict |
| Electrical service, amps | 1439.28 | 1221.95 | 1280 | A: OVER by 159   \|   B: OK, 58 left |
| Refrigeration, TR | 156 | 136 | 150 | A: OVER by 6   \|   B: OK, 14 left |
| Compressed air, cfm, as installed | 273 | 248 | 215 | A: OVER by 58   \|   B: OVER by 33 |
| Compressed air, cfm, with a third 50 hp machine | 273 | 248 | 430 | A: OK, 157 left   \|   B: OK, 182 left |
| Steam, lb/hr | 4700 | 4250 | 5000 | A: OK, 300 left   \|   B: OK, 750 left |
| Wastewater, gal/day | 43800 | 41800 | 45000 | A: OK, 1,200 left   \|   B: OK, 3,200 left |
| Transformer, kVA | 1196.59 | 1015.91 | 1500 | A: OK, 303 left   \|   B: OK, 484 left |
| Ammonia on site after, lb | 6800 | 6300 | 10000 | Federal PSM / RMP threshold is 10,000 lb. EHS to confirm for the CalARP update |
| Stress tests on the 1,600 A switchboard, Option B | Plant peak, A | Amps left | Passes? | What changes |
| As calculated | 1221.95 | 58.0513 | Yes | Base case |
| Plant peak grows 3% | 1246.72 | 33.2843 | Yes | Base business growth shows up in the peak |
| Second air compressor runs fully loaded | 1264.32 | 15.6795 | Yes | 43 kW in place of 12 kW |
| Line draws its full connected load | 1273.89 | 6.1116 | Yes | 186 kW in place of 148 kW |

… (5 more rows in the original file)

**Sheet: Bay D fit**

| Will it fit? Bay D against each Norrland option |   |   |   |   |
|---|---|---|---|---|
| Bay from A-104 Rev 2, field verified 01/22/2026. Norrland from NFS-26-0118 section 3. Feet in decimals. |   |   |   |   |
| Check | Option A: FL-3000 | Option B: FL-2000 | Bay D | Source |
| Line envelope length, ft | 86 | 72 | 94 | Clear inside, wall to wall |
| Clearance each end, ft | 3 | 3 |   | Norrland minimum |
| Length needed, ft | 92 | 78 | 94 |   |
| Length left over, ft | 2 | 16 |   |   |
| Line envelope width, ft | 25 | 22 | 30 | North of the 10 ft forklift aisle and egress path |
| Clearance each long side, ft | 2.5 | 2.5 |   | Norrland minimum |
| Width needed, ft | 30 | 27 | 30 |   |
| Width left over, ft | 0 | 3 |   | Option A has nothing left over |
| Highest point, ft | 16.5 | 14 | 17 | Sprinkler deflector 18'-6" less 18" |
| Height left over, ft | 0.5 | 3 |   |   |
| Spiral operating weight, lb | 58000 | 41000 |   |   |
| Spiral footprint, sq ft | 550 | 360 |   | Enclosure length x width |
| Average floor load, psf | 105.454 | 113.889 | 250 | Posted live load. Average only: leg loads need the engineer |
| Largest piece: width, ft | 8.5 | 7.5 | 12 | Roll-up door to yard 12'-0" x 14'-0" |
| Largest piece: height, ft | 9.5 | 9 | 14 |   |
| Largest piece: length, ft | 22 | 19 | 40 | Turns inside the cleared bay, 40 ft clear north to south |
| Fits with clearances? | Yes | Yes |   |   |

**Sheet: Schedule**

| Can it run in time? Dates from the purchase order |   |   |   |
|---|---|---|---|
| All dates move with the PO date. Durations are calendar weeks. |   |   |   |
| Duration, weeks | Option A: FL-3000 | Option B: FL-2000 | Source |
| Purchase order and deposit | 2026-03-09 | 2026-03-09 | Sharon. Change here to move every date |
| Norrland permit drawings (inside manufacturing) | 4 | 3 | NFS-26-0118 section 4 |
| Our engineer's permit set, after drawings | 3 | 3 | Walkdown notes |
| City plan check and Fire review | 8 | 8 | Walkdown notes. 2023 packaging job took 8 |
| Manufacturing, PO to ready to ship | 26 | 18 | Section 4 |
| Freight and receiving | 1 | 1 | Section 4 |
| Mechanical and electrical installation | 6 | 4 | Section 4 |
| Commissioning and site acceptance | 2 | 2 | Section 4 |
| Food safety validation, plan update, trial lots | 2 | 2 | Walkdown notes. Nothing made before this can be sold |
| Equipment path: date each step is finished | Option A: FL-3000 | Option B: FL-2000 | Notes |
| Ready to ship | 2026-09-07 | 2026-07-13 |   |
| Received at the plant | 2026-09-14 | 2026-07-20 | Bay D must be finished by this date |
| Installation finished | 2026-10-26 | 2026-08-17 |   |
| Site acceptance passed | 2026-11-09 | 2026-08-31 |   |
| First saleable product | 2026-11-23 | 2026-09-14 | Equipment path only |
| Full planned output | 2026-12-07 | 2026-09-28 | After two weeks at half output |
| Days from first saleable product to first ship | -49 | 21 | Negative = late |
| Permit path and the shutdown tie-in | Option A: FL-3000 | Option B: FL-2000 | Notes |
| Plant shutdown starts | 2026-06-29 | 2026-06-29 | 06/29 to 07/05. Ammonia stubs and breaker go in here |
| Next shutdown if missed, ends | 2026-11-29 | 2026-11-29 | Thanksgiving, 11/26 to 11/29 |
| Valve group and breaker lead time, weeks | 10 | 10 | Walkdown notes |
| Norrland drawings in hand | 2026-04-06 | 2026-03-30 |   |
| Permit set submitted to the City | 2026-04-27 | 2026-04-20 | CalARP update and ammonia management of change (6 weeks) start here |
| Building permit in hand | 2026-06-22 | 2026-06-15 | No tie-in without it |
| Float before the shutdown, weeks | 1 | 2 | The tightest part of the plan |
| Latest order date for valve group and breaker | 2026-04-20 | 2026-04-20 | Order with the PO, not later |
| Latest PO date that still makes the June shutdown | 2026-03-16 | 2026-03-23 | Norrland holds the slot only to March 20 |
| If the June shutdown is missed: first saleable product | 2026-12-28 | 2026-12-28 | Commissioning cannot start without ammonia and power |
| Other lead times | Weeks | Ready | Notes |
| Third air compressor, 50 hp, delivered and hooked up (both options) | 13 | 2026-06-08 | 12 weeks plus 1 to hook up. Needed by start of commissioning |
| Latest order date for the air compressor, Option B |   | 2026-05-18 | Order with the PO |
| Third ammonia compressor, 75 TR (Option A only) | 34 | 2026-11-02 | Then needs a full shutdown to tie in: Thanksgiving 2026 at best |
| Operators start before first production | 6 | 2026-08-03 | Option B. S. King: 6 weeks for food safety and line training |
| Line 2 starts building club packs |   | 2026-08-03 | Bags, film and label approved before this |
| Option A: when could power be ready? | 14 months | 18 months | Notes |
| New PG&amp;E service, months from application | 14 | 18 | PG&amp;E, November 2024. No application is open |
| Service ready if we apply on the PO date | 2027-05-09 | 2027-09-09 |   |
| Next full shutdown to cut over the switchboard, ends | 2027-07-04 | 2027-11-28 | 06/28-07/04/2027 on Selam's plan. Thanksgiving 2027 assumed as in 2026 |
| First saleable product, Option A with power | 2027-08-02 | 2027-12-27 | After commissioning and validation. Misses October 2026 and the March 2027 reset |

**Sheet: Launch delay**

| What if Line 3 is late? Weekly stock with Line 2 filling the gap |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Upper-bound test: both lines make all they can. "Short" = below the ten-day minimum. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Buyer's volume |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Case | On time | 2 wk late | 4 wk late | 6 wk late | 7 wk late | 8 wk late | 9 wk late | 10 wk late | 11 wk late | 12 wk late | FL-2000, June shutdown missed | FL-3000 equipment date, ignoring power and ammonia | Line 2 only |
| Line 3 first saleable product |   |   | 2026-09-14 | 2026-09-28 | 2026-10-12 | 2026-10-26 | 2026-11-02 | 2026-11-09 | 2026-11-16 | 2026-11-23 | 2026-11-30 | 2026-12-07 | 2026-12-28 | 2026-11-23 | 72686 |
| Line 2 runs every spare shift from |   |   | 72686 | 46265 | 46265 | 46265 | 46265 | 46265 | 46265 | 46265 | 46265 | 46265 | 46237 | 46237 | 46237 |
| Line 3 option |   |   | B | B | B | B | B | B | B | B | B | B | B | A | B |
| Lowest margin to the 10-day rule, lb |   |   | 207294 | 250136 | 176786 | 123350 | 89132.4 | 54914.7 | -11677.6 | -61713.9 | -91869.9 | -151609 | -288279 | 7662.65 | -586411 |
| First week below the 10-day rule |   |   | none | none | none | none | none | none | 2026-11-23 | 2026-11-16 | 2026-11-16 | 2026-11-16 | 2026-11-23 | none | 2026-11-23 |
| Lowest stock, lb |   |   | 330014 | 372856 | 299506 | 252206 | 217988 | 183771 | 129452 | 79415.7 | 49259.7 | -776.657 | -128739 | 148792 | -475210 |
| Share of this volume that could be supplied in full |   |   | 1 | 1 | 1 | 1 | 1 | 1 | 0.9821 | 0.9061 | 0.8604 | 0.8049 | 0.7303 | 1 | 0.6091 |
| Week of | Ships, lb | 10-day rule, lb | Stock, lb | Stock, lb | Stock, lb | Stock, lb | Stock, lb | Stock, lb | Stock, lb | Stock, lb | Stock, lb | Stock, lb | Stock, lb | Stock, lb | Stock, lb |
| 2026-07-27 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-08-03 | 0 | 0 | 35784.6 | 35784.6 | 35784.6 | 35784.6 | 35784.6 | 35784.6 | 35784.6 | 35784.6 | 35784.6 | 35784.6 | 48460.3 | 48460.3 | 48460.3 |
| 2026-08-10 | 0 | 0 | 71569.2 | 71569.2 | 71569.2 | 71569.2 | 71569.2 | 71569.2 | 71569.2 | 71569.2 | 71569.2 | 71569.2 | 96920.6 | 96920.6 | 96920.6 |
| 2026-08-17 | 0 | 0 | 107354 | 107354 | 107354 | 107354 | 107354 | 107354 | 107354 | 107354 | 107354 | 107354 | 145381 | 145381 | 145381 |
| 2026-08-24 | 0 | 0 | 131210 | 131210 | 131210 | 131210 | 131210 | 131210 | 131210 | 131210 | 131210 | 131210 | 185341 | 185341 | 185341 |
| 2026-08-31 | 0 | 0 | 131210 | 171171 | 171171 | 171171 | 171171 | 171171 | 171171 | 171171 | 171171 | 171171 | 225301 | 225301 | 225301 |
| 2026-09-07 | 0 | 0 | 131210 | 205524 | 205524 | 205524 | 205524 | 205524 | 205524 | 205524 | 205524 | 205524 | 259655 | 259655 | 259655 |
| 2026-09-14 | 0 | 0 | 180911 | 245485 | 245485 | 245485 | 245485 | 245485 | 245485 | 245485 | 245485 | 245485 | 299616 | 299616 | 299616 |
| 2026-09-21 | 0 | 0 | 230612 | 285445 | 285445 | 285445 | 285445 | 285445 | 285445 | 285445 | 285445 | 285445 | 339576 | 339576 | 339576 |
| 2026-09-28 | 0 | 122720 | 330014 | 372856 | 323155 | 323155 | 323155 | 323155 | 323155 | 323155 | 323155 | 323155 | 377286 | 377286 | 377286 |
| 2026-10-05 | 61360 | 122720 | 368055 | 398907 | 299506 | 299506 | 299506 | 299506 | 299506 | 299506 | 299506 | 299506 | 353636 | 353636 | 353636 |
| 2026-10-12 | 61360 | 122720 | 406097 | 436949 | 325557 | 275856 | 275856 | 275856 | 275856 | 275856 | 275856 | 275856 | 329987 | 329987 | 329987 |
| 2026-10-19 | 61360 | 128856 | 444139 | 474991 | 351608 | 252206 | 252206 | 252206 | 252206 | 252206 | 252206 | 252206 | 306337 | 306337 | 306337 |
| 2026-10-26 | 64428 | 128856 | 479113 | 509964 | 386582 | 267689 | 217988 | 217988 | 217988 | 217988 | 217988 | 217988 | 272119 | 272119 | 272119 |
| 2026-11-02 | 64428 | 128856 | 514086 | 544938 | 421555 | 283172 | 233472 | 183771 | 183771 | 183771 | 183771 | 183771 | 237902 | 237902 | 237902 |
| 2026-11-09 | 64428 | 128856 | 549060 | 579912 | 456529 | 318146 | 248955 | 199254 | 149553 | 149553 | 149553 | 149553 | 203684 | 203684 | 203684 |
| 2026-11-16 | 64428 | 141130 | 584034 | 614886 | 491503 | 353120 | 283928 | 214737 | 165036 | 115335 | 115335 | 115335 | 169466 | 169466 | 169466 |
| 2026-11-23 | 70564.8 | 141130 | 573110 | 603962 | 480579 | 342196 | 273005 | 203813 | 129452 | 79751.1 | 49930.6 | 49930.6 | 104061 | 148792 | 104061 |
| 2026-11-30 | 70564.8 | 141130 | 601947 | 632799 | 509416 | 371033 | 301842 | 232650 | 158289 | 79415.7 | 49595.1 | -105.717 | 54025.1 | 173307 | 54025.1 |
| 2026-12-07 | 70564.8 | 141130 | 630784 | 661636 | 538253 | 399870 | 330679 | 261487 | 187126 | 108253 | 49259.7 | -441.187 | 3988.8 | 251845 | 3988.8 |
| 2026-12-14 | 70564.8 | 141130 | 659621 | 690473 | 567090 | 428707 | 359515 | 290324 | 215963 | 137090 | 78096.6 | -776.657 | -46047.5 | 330383 | -46047.5 |
| 2026-12-21 | 70564.8 | 159540 | 668577 | 699429 | 576046 | 437663 | 368472 | 299281 | 224919 | 146046 | 87053.2 | 8179.93 | -97803.9 | 379100 | -97803.9 |
| 2026-12-28 | 79770 | 159540 | 668329 | 699181 | 575798 | 437415 | 368223 | 299032 | 224671 | 145797 | 86804.6 | 7931.31 | -119091 | 418612 | -158852 |
| 2027-01-04 | 79770 | 159540 | 687961 | 718812 | 595430 | 457047 | 387855 | 318664 | 244302 | 165429 | 106436 | 27563 | -128739 | 487945 | -218201 |
| 2027-01-11 | 79770 | 159540 | 707592 | 738444 | 615061 | 476678 | 407487 | 338295 | 263934 | 185061 | 126068 | 47194.8 | -109108 | 557277 | -277550 |
| 2027-01-18 | 79770 | 159540 | 727224 | 758076 | 634693 | 496310 | 427119 | 357927 | 283566 | 204693 | 145700 | 66826.5 | -89475.8 | 626610 | -336899 |
| 2027-01-25 | 64428 | 128856 | 762198 | 793050 | 669667 | 531284 | 462092 | 392901 | 318540 | 239666 | 180673 | 101800 | -54502.1 | 711285 | -362749 |
| 2027-02-01 | 64428 | 128856 | 777291 | 808143 | 684760 | 546377 | 477186 | 407994 | 333633 | 254760 | 195767 | 116894 | -39408.7 | 766139 | -405856 |
| 2027-02-08 | 64428 | 128856 | 812265 | 843117 | 719734 | 581351 | 512159 | 442968 | 368607 | 289734 | 230741 | 151867 | -4434.97 | 850813 | -431705 |
| 2027-02-15 | 64428 | 128856 | 847239 | 878090 | 754708 | 616325 | 547133 | 477942 | 403581 | 324707 | 265714 | 186841 | 30538.8 | 935488 | -457555 |
| 2027-02-22 | 55224 | 110448 | 891416 | 922268 | 798885 | 660502 | 591311 | 522119 | 447758 | 368885 | 309892 | 231019 | 74716.5 | 1,029,366.38 | -461968 |
| 2027-03-01 | 55224 | 110448 | 935594 | 966446 | 843063 | 704680 | 635489 | 566297 | 491936 | 413063 | 354070 | 275197 | 118894 | 1,123,244.98 | -466382 |
| 2027-03-08 | 55224 | 110448 | 979772 | 1,010,623.62 | 887241 | 748858 | 679666 | 610475 | 536114 | 457240 | 398248 | 319374 | 163072 | 1,217,123.57 | -470796 |
| 2027-03-15 | 55224 | 110448 | 1,023,949.52 | 1,054,801.35 | 931418 | 793036 | 723844 | 654653 | 580291 | 501418 | 442425 | 363552 | 207250 | 1,311,002.17 | -475210 |
| Week of | Ships to date plus rule, lb |   | Margin to rule, lb | Margin to rule, lb | Margin to rule, lb | Margin to rule, lb | Margin to rule, lb | Margin to rule, lb | Margin to rule, lb | Margin to rule, lb | Margin to rule, lb | Margin to rule, lb | Margin to rule, lb | Margin to rule, lb | Margin to rule, lb |
| 2026-07-27 | 0 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-08-03 | 0 |   | 35784.6 | 35784.6 | 35784.6 | 35784.6 | 35784.6 | 35784.6 | 35784.6 | 35784.6 | 35784.6 | 35784.6 | 48460.3 | 48460.3 | 48460.3 |
| 2026-08-10 | 0 |   | 71569.2 | 71569.2 | 71569.2 | 71569.2 | 71569.2 | 71569.2 | 71569.2 | 71569.2 | 71569.2 | 71569.2 | 96920.6 | 96920.6 | 96920.6 |
| 2026-08-17 | 0 |   | 107354 | 107354 | 107354 | 107354 | 107354 | 107354 | 107354 | 107354 | 107354 | 107354 | 145381 | 145381 | 145381 |
| 2026-08-24 | 0 |   | 131210 | 131210 | 131210 | 131210 | 131210 | 131210 | 131210 | 131210 | 131210 | 131210 | 185341 | 185341 | 185341 |
| 2026-08-31 | 0 |   | 131210 | 171171 | 171171 | 171171 | 171171 | 171171 | 171171 | 171171 | 171171 | 171171 | 225301 | 225301 | 225301 |
| 2026-09-07 | 0 |   | 131210 | 205524 | 205524 | 205524 | 205524 | 205524 | 205524 | 205524 | 205524 | 205524 | 259655 | 259655 | 259655 |
| 2026-09-14 | 0 |   | 180911 | 245485 | 245485 | 245485 | 245485 | 245485 | 245485 | 245485 | 245485 | 245485 | 299616 | 299616 | 299616 |
| 2026-09-21 | 0 |   | 230612 | 285445 | 285445 | 285445 | 285445 | 285445 | 285445 | 285445 | 285445 | 285445 | 339576 | 339576 | 339576 |
| 2026-09-28 | 122720 |   | 207294 | 250136 | 200435 | 200435 | 200435 | 200435 | 200435 | 200435 | 200435 | 200435 | 254566 | 254566 | 254566 |
| 2026-10-05 | 184080 |   | 245335 | 276187 | 176786 | 176786 | 176786 | 176786 | 176786 | 176786 | 176786 | 176786 | 230916 | 230916 | 230916 |
| 2026-10-12 | 245440 |   | 283377 | 314229 | 202837 | 153136 | 153136 | 153136 | 153136 | 153136 | 153136 | 153136 | 207267 | 207267 | 207267 |
| 2026-10-19 | 312936 |   | 315283 | 346135 | 222752 | 123350 | 123350 | 123350 | 123350 | 123350 | 123350 | 123350 | 177481 | 177481 | 177481 |

… (100 more rows and more columns in the original file)

**Sheet: Wk Buyer**

| Weekly plan, buyer's volume |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Settings come from Inputs section 4. Line 3 makes what is needed, as late as its weekday capacity allows, and never less than the minimum run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bags / club / week |   | 130 |   | Line 3 starts | 2026-09-14 |   | Lb per shift | 9940.17 |   | Weekday shifts | 2 |   |   |   |   |
| Week of (Mon) | Period | Days | Sat | Harborline ships, lb | 10-day stock to hold at week end, lb | Line 3 output share | Line 3 weekday capacity, lb | Line 3 Saturday capacity, lb | Line 2 planned build, lb | Line 2 spare offered, lb | Total capacity, lb | Stock needed at week end to cover later weeks, lb | Still to make, lb | Line 3 weekdays, lb | Line 3 Saturday, lb |
| 2026-07-27 | FY26 P08 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-08-03 | FY26 P08 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 35784.6 | 0 | 35784.6 | 0 | 0 | 0 | 0 |
| 2026-08-10 | FY26 P08 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 35784.6 | 0 | 35784.6 | 0 | 0 | 0 | 0 |
| 2026-08-17 | FY26 P08 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 35784.6 | 0 | 35784.6 | 0 | 0 | 0 | 0 |
| 2026-08-24 | FY26 P09 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 23856.4 | 0 | 23856.4 | 0 | 0 | 0 | 0 |
| 2026-08-31 | FY26 P09 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-07 | FY26 P09 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-14 | FY26 P09 | 5 | 1 | 0 | 0 | 0.5 | 49700.9 | 0 | 0 | 0 | 49700.9 | 0 | 0 | 49700.9 | 0 |
| 2026-09-21 | FY26 P09 | 5 | 1 | 0 | 0 | 0.5 | 49700.9 | 0 | 0 | 0 | 49700.9 | 23318.3 | 0 | 49700.9 | 0 |
| 2026-09-28 | FY26 P10 | 5 | 1 | 0 | 122720 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 122720 | 0 | 49700.9 | 0 |
| 2026-10-05 | FY26 P10 | 5 | 1 | 61360 | 122720 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 122720 | 0 | 49700.9 | 0 |
| 2026-10-12 | FY26 P10 | 5 | 1 | 61360 | 122720 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 122720 | 0 | 49700.9 | 0 |
| 2026-10-19 | FY26 P10 | 5 | 1 | 61360 | 128856 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 128856 | 0 | 49700.9 | 0 |
| 2026-10-26 | FY26 P11 | 5 | 1 | 64428 | 128856 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 128856 | 0 | 49700.9 | 0 |
| 2026-11-02 | FY26 P11 | 5 | 1 | 64428 | 128856 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 128856 | 0 | 49700.9 | 0 |
| 2026-11-09 | FY26 P11 | 5 | 1 | 64428 | 128856 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 128856 | 0 | 49700.9 | 0 |
| 2026-11-16 | FY26 P11 | 5 | 1 | 64428 | 141130 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 152053 | 15327.3 | 49700.9 | 0 |
| 2026-11-23 | FY26 P12 | 3 | 0 | 70564.8 | 141130 | 1 | 59641 | 0 | 0 | 0 | 59641 | 141130 | 25267.5 | 29820.5 | 0 |
| 2026-11-30 | FY26 P12 | 5 | 1 | 70564.8 | 141130 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 141130 | 66011.8 | 66011.8 | 0 |
| 2026-12-07 | FY26 P12 | 5 | 1 | 70564.8 | 141130 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 141130 | 70564.8 | 70564.8 | 0 |
| 2026-12-14 | FY26 P12 | 5 | 1 | 70564.8 | 141130 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 150832 | 80267.2 | 80267.2 | 0 |
| 2026-12-21 | FY26 P12 | 4 | 1 | 70564.8 | 159540 | 1 | 79521.4 | 0 | 0 | 0 | 79521.4 | 159789 | 79521.4 | 79521.4 | 0 |
| 2026-12-28 | FY27 P01 | 4 | 1 | 79770 | 159540 | 1 | 79521.4 | 0 | 0 | 0 | 79521.4 | 159540 | 79521.4 | 79521.4 | 0 |
| 2027-01-04 | FY27 P01 | 5 | 1 | 79770 | 159540 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 159540 | 79770 | 79770 | 0 |
| 2027-01-11 | FY27 P01 | 5 | 1 | 79770 | 159540 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 159540 | 79770 | 79770 | 0 |
| 2027-01-18 | FY27 P01 | 5 | 1 | 79770 | 159540 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 159540 | 79770 | 79770 | 0 |
| 2027-01-25 | FY27 P02 | 5 | 1 | 64428 | 128856 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 128856 | 33744 | 49700.9 | 0 |
| 2027-02-01 | FY27 P02 | 4 | 0 | 64428 | 128856 | 1 | 79521.4 | 0 | 0 | 0 | 79521.4 | 128856 | 48471.1 | 48471.1 | 0 |
| 2027-02-08 | FY27 P02 | 5 | 1 | 64428 | 128856 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 128856 | 64428 | 64428 | 0 |
| 2027-02-15 | FY27 P02 | 5 | 1 | 64428 | 128856 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 128856 | 64428 | 64428 | 0 |
| 2027-02-22 | FY27 P03 | 5 | 1 | 55224 | 110448 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 110448 | 36816 | 49700.9 | 0 |
| 2027-03-01 | FY27 P03 | 5 | 1 | 55224 | 110448 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 110448 | 42339.1 | 49700.9 | 0 |
| 2027-03-08 | FY27 P03 | 5 | 1 | 55224 | 110448 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 110448 | 47862.3 | 49700.9 | 0 |
| 2027-03-15 | FY27 P03 | 5 | 1 | 55224 | 110448 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 110448 | 53385.4 | 53385.4 | 0 |
| 2027-03-22 | FY27 P03 | 5 | 1 | 55224 | 132912 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 132912 | 77688 | 77688 | 0 |
| 2027-03-29 | FY27 P04 | 5 | 1 | 66456 | 132912 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 132912 | 66456 | 66456 | 0 |
| 2027-04-05 | FY27 P04 | 5 | 1 | 66456 | 132912 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 132912 | 66456 | 66456 | 0 |
| 2027-04-12 | FY27 P04 | 5 | 1 | 66456 | 132912 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 132912 | 66456 | 66456 | 0 |
| 2027-04-19 | FY27 P04 | 5 | 1 | 66456 | 132912 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 132912 | 66456 | 66456 | 0 |
| 2027-04-26 | FY27 P05 | 5 | 1 | 64980 | 129960 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 129960 | 62028 | 62028 | 0 |
| 2027-05-03 | FY27 P05 | 5 | 1 | 64980 | 129960 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 129960 | 64980 | 64980 | 0 |
| 2027-05-10 | FY27 P05 | 5 | 1 | 64980 | 129960 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 129960 | 64980 | 64980 | 0 |
| 2027-05-17 | FY27 P05 | 5 | 1 | 64980 | 129960 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 129960 | 64980 | 64980 | 0 |
| 2027-05-24 | FY27 P06 | 5 | 1 | 62764.8 | 125530 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 125530 | 58334.4 | 58334.4 | 0 |
| 2027-05-31 | FY27 P06 | 4 | 1 | 62764.8 | 125530 | 1 | 79521.4 | 0 | 0 | 0 | 79521.4 | 125530 | 62764.8 | 62764.8 | 0 |
| 2027-06-07 | FY27 P06 | 5 | 1 | 62764.8 | 125530 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 125530 | 62764.8 | 62764.8 | 0 |
| 2027-06-14 | FY27 P06 | 5 | 1 | 62764.8 | 125530 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 151661 | 88896.3 | 88896.3 | 0 |
| 2027-06-21 | FY27 P06 | 5 | 1 | 62764.8 | 125532 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 188298 | 99401.7 | 99401.7 | 0 |
| 2027-06-28 | FY27 P07 | 0 | 0 | 62766 | 125532 | 1 | 0 | 0 | 0 | 0 | 0 | 125532 | 0 | 0 | 0 |
| 2027-07-05 | FY27 P07 | 5 | 1 | 62766 | 125532 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 125532 | 62766 | 62766 | 0 |
| 2027-07-12 | FY27 P07 | 5 | 1 | 62766 | 125532 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 125532 | 62766 | 62766 | 0 |
| 2027-07-19 | FY27 P07 | 5 | 1 | 62766 | 132912 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 132912 | 70146 | 70146 | 0 |
| 2027-07-26 | FY27 P08 | 5 | 1 | 66456 | 132912 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 132912 | 66456 | 66456 | 0 |
| 2027-08-02 | FY27 P08 | 5 | 1 | 66456 | 132912 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 132912 | 66456 | 66456 | 0 |
| 2027-08-09 | FY27 P08 | 5 | 1 | 66456 | 132912 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 132912 | 66456 | 66456 | 0 |
| 2027-08-16 | FY27 P08 | 5 | 1 | 66456 | 140294 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 140294 | 73838.4 | 73838.4 | 0 |

… (22 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Wk Test**

| Weekly plan, test-market volume |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Settings come from Inputs section 4. Line 3 makes what is needed, as late as its weekday capacity allows, and never less than the minimum run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bags / club / week |   | 108 |   | Line 3 starts | 2026-09-14 |   | Lb per shift | 9940.17 |   | Weekday shifts | 2 |   |   |   |   |
| Week of (Mon) | Period | Days | Sat | Harborline ships, lb | 10-day stock to hold at week end, lb | Line 3 output share | Line 3 weekday capacity, lb | Line 3 Saturday capacity, lb | Line 2 planned build, lb | Line 2 spare offered, lb | Total capacity, lb | Stock needed at week end to cover later weeks, lb | Still to make, lb | Line 3 weekdays, lb | Line 3 Saturday, lb |
| 2026-07-27 | FY26 P08 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-08-03 | FY26 P08 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 35784.6 | 0 | 35784.6 | 0 | 0 | 0 | 0 |
| 2026-08-10 | FY26 P08 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 35784.6 | 0 | 35784.6 | 0 | 0 | 0 | 0 |
| 2026-08-17 | FY26 P08 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 35784.6 | 0 | 35784.6 | 0 | 0 | 0 | 0 |
| 2026-08-24 | FY26 P09 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 23856.4 | 0 | 23856.4 | 0 | 0 | 0 | 0 |
| 2026-08-31 | FY26 P09 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-07 | FY26 P09 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-14 | FY26 P09 | 5 | 1 | 0 | 0 | 0.5 | 49700.9 | 0 | 0 | 0 | 49700.9 | 0 | 0 | 49700.9 | 0 |
| 2026-09-21 | FY26 P09 | 5 | 1 | 0 | 0 | 0.5 | 49700.9 | 0 | 0 | 0 | 49700.9 | 2550.27 | 0 | 49700.9 | 0 |
| 2026-09-28 | FY26 P10 | 5 | 1 | 0 | 101952 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 101952 | 0 | 49700.9 | 0 |
| 2026-10-05 | FY26 P10 | 5 | 1 | 50976 | 101952 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 101952 | 0 | 49700.9 | 0 |
| 2026-10-12 | FY26 P10 | 5 | 1 | 50976 | 101952 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 101952 | 0 | 49700.9 | 0 |
| 2026-10-19 | FY26 P10 | 5 | 1 | 50976 | 107052 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 107052 | 0 | 49700.9 | 0 |
| 2026-10-26 | FY26 P11 | 5 | 1 | 53526 | 107052 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 107052 | 0 | 49700.9 | 0 |
| 2026-11-02 | FY26 P11 | 5 | 1 | 53526 | 107052 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 107052 | 0 | 49700.9 | 0 |
| 2026-11-09 | FY26 P11 | 5 | 1 | 53526 | 107052 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 107052 | 0 | 49700.9 | 0 |
| 2026-11-16 | FY26 P11 | 5 | 1 | 53526 | 117245 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 117245 | 0 | 49700.9 | 0 |
| 2026-11-23 | FY26 P12 | 3 | 0 | 58622.4 | 117245 | 1 | 59641 | 0 | 0 | 0 | 59641 | 117245 | 0 | 29820.5 | 0 |
| 2026-11-30 | FY26 P12 | 5 | 1 | 58622.4 | 117245 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 117245 | 0 | 49700.9 | 0 |
| 2026-12-07 | FY26 P12 | 5 | 1 | 58622.4 | 117245 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 117245 | 0 | 49700.9 | 0 |
| 2026-12-14 | FY26 P12 | 5 | 1 | 58622.4 | 117245 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 117245 | 0 | 49700.9 | 0 |
| 2026-12-21 | FY26 P12 | 4 | 1 | 58622.4 | 132540 | 1 | 79521.4 | 0 | 0 | 0 | 79521.4 | 132540 | 0 | 39760.7 | 0 |
| 2026-12-28 | FY27 P01 | 4 | 1 | 66270 | 132540 | 1 | 79521.4 | 0 | 0 | 0 | 79521.4 | 132540 | 12051.3 | 39760.7 | 0 |
| 2027-01-04 | FY27 P01 | 5 | 1 | 66270 | 132540 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 132540 | 38560.6 | 49700.9 | 0 |
| 2027-01-11 | FY27 P01 | 5 | 1 | 66270 | 132540 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 132540 | 55129.7 | 55129.7 | 0 |
| 2027-01-18 | FY27 P01 | 5 | 1 | 66270 | 132540 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 132540 | 66270 | 66270 | 0 |
| 2027-01-25 | FY27 P02 | 5 | 1 | 53526 | 107052 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 107052 | 28038 | 49700.9 | 0 |
| 2027-02-01 | FY27 P02 | 4 | 0 | 53526 | 107052 | 1 | 79521.4 | 0 | 0 | 0 | 79521.4 | 107052 | 31863.1 | 39760.7 | 0 |
| 2027-02-08 | FY27 P02 | 5 | 1 | 53526 | 107052 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 107052 | 45628.4 | 49700.9 | 0 |
| 2027-02-15 | FY27 P02 | 5 | 1 | 53526 | 107052 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 107052 | 49453.6 | 49700.9 | 0 |
| 2027-02-22 | FY27 P03 | 5 | 1 | 45878.4 | 91756.8 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 91756.8 | 30335.9 | 49700.9 | 0 |
| 2027-03-01 | FY27 P03 | 5 | 1 | 45878.4 | 91756.8 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 91756.8 | 26513.4 | 49700.9 | 0 |
| 2027-03-08 | FY27 P03 | 5 | 1 | 45878.4 | 91756.8 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 91756.8 | 22691 | 49700.9 | 0 |
| 2027-03-15 | FY27 P03 | 5 | 1 | 45878.4 | 91756.8 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 91756.8 | 18868.5 | 49700.9 | 0 |
| 2027-03-22 | FY27 P03 | 5 | 1 | 45878.4 | 110424 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 110424 | 33713.3 | 49700.9 | 0 |
| 2027-03-29 | FY27 P04 | 5 | 1 | 55212 | 110424 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 110424 | 39224.4 | 49700.9 | 0 |
| 2027-04-05 | FY27 P04 | 5 | 1 | 55212 | 110424 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 110424 | 44735.5 | 49700.9 | 0 |
| 2027-04-12 | FY27 P04 | 5 | 1 | 55212 | 110424 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 110424 | 50246.7 | 50246.7 | 0 |
| 2027-04-19 | FY27 P04 | 5 | 1 | 55212 | 110424 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 110424 | 55212 | 55212 | 0 |
| 2027-04-26 | FY27 P05 | 5 | 1 | 53982 | 107964 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 107964 | 51522 | 51522 | 0 |
| 2027-05-03 | FY27 P05 | 5 | 1 | 53982 | 107964 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 107964 | 53982 | 53982 | 0 |
| 2027-05-10 | FY27 P05 | 5 | 1 | 53982 | 107964 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 107964 | 53982 | 53982 | 0 |
| 2027-05-17 | FY27 P05 | 5 | 1 | 53982 | 107964 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 107964 | 53982 | 53982 | 0 |
| 2027-05-24 | FY27 P06 | 5 | 1 | 52142.4 | 104285 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 104285 | 48463.2 | 49700.9 | 0 |
| 2027-05-31 | FY27 P06 | 4 | 1 | 52142.4 | 104285 | 1 | 79521.4 | 0 | 0 | 0 | 79521.4 | 104285 | 50904.7 | 50904.7 | 0 |
| 2027-06-07 | FY27 P06 | 5 | 1 | 52142.4 | 104285 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 104285 | 52142.4 | 52142.4 | 0 |
| 2027-06-14 | FY27 P06 | 5 | 1 | 52142.4 | 104285 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 109161 | 57018.3 | 57018.3 | 0 |
| 2027-06-21 | FY27 P06 | 5 | 1 | 52142.4 | 104285 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 156420 | 99401.7 | 99401.7 | 0 |
| 2027-06-28 | FY27 P07 | 0 | 0 | 52140 | 104280 | 1 | 0 | 0 | 0 | 0 | 0 | 104280 | 0 | 0 | 0 |
| 2027-07-05 | FY27 P07 | 5 | 1 | 52140 | 104280 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 104280 | 52140 | 52140 | 0 |
| 2027-07-12 | FY27 P07 | 5 | 1 | 52140 | 104280 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 104280 | 52140 | 52140 | 0 |
| 2027-07-19 | FY27 P07 | 5 | 1 | 52140 | 110424 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 110424 | 58284 | 58284 | 0 |
| 2027-07-26 | FY27 P08 | 5 | 1 | 55212 | 110424 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 110424 | 55212 | 55212 | 0 |
| 2027-08-02 | FY27 P08 | 5 | 1 | 55212 | 110424 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 110424 | 55212 | 55212 | 0 |
| 2027-08-09 | FY27 P08 | 5 | 1 | 55212 | 110424 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 110424 | 55212 | 55212 | 0 |
| 2027-08-16 | FY27 P08 | 5 | 1 | 55212 | 116554 | 1 | 99401.7 | 0 | 0 | 0 | 99401.7 | 116554 | 61341.6 | 61341.6 | 0 |

… (22 more rows and more columns in the original file)

(1 chart on this sheet)

… (5 more sheets in the original file: Wk What-if, Calendar, Utility data, Line log, Checks)

## Harborline\_L3\_feasibility\_study.docx

[Open the file](output/Harborline_L3_feasibility_study.docx) · Word document, 404 KB

Feasibility study for the March 3, 2026 management meeting

**To:** Sharon Wallace **From:** Lars Choi **Date:** February 20, 2026  
**For:** Mark, Josiah Kennedy, Finance **Copy:** Reggie Gilbert, Selam King

#### 1. The answer

**Yes, we can make it, but only with a third line, and only if the June 29 shutdown goes to plan.** I recommend Norrland's Option B, the FL-2000, in Bay D, with the purchase order out on Monday, March 9. It makes its first saleable product on September 14, three weeks before the October 5 first ship.

The weak point is the permit. The plan has the building permit in hand on June 15, two weeks before the shutdown. If it slips past the shutdown, the new line cannot start until late December and we miss the full launch.

| **What you asked**                                              | **Answer**                                                                                                                                                                                                                            |
|-----------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Can Line 2 carry it, with Saturdays?                            | **No.** Even with every Saturday worked, Line 2 could make 55% of the pounds at the buyer's volume and 66% at the test-market volume. It is most useful as the line that builds our opening stock.                                    |
| Will either Norrland option work in Bay D and on our utilities? | **Option B works, if we add one air compressor. Option A does not.** Both fit the room. Option A (FL-3000) overloads the main switchboard and the ammonia compressors. The power upgrade it needs would take until at least mid-2027. |
| Can it be running in time?                                      | **Yes, with two weeks of float on the permit.** Once the permit and shutdown are behind us, Line 2 can cover a late Line 3 for up to 8 weeks.                                                                                         |
| Does it hold through Lunar New Year 2028?                       | **Yes, at both volumes.** At the buyer's volume the last nine weeks need 102% of Line 3's weekday output, so we must build ahead in October and November 2027. At the test-market volume they need 85%.                               |

**What has to be true**

- The PO and deposit reach Norrland on March 9. They hold the build slot only to March 20.

- The building permit is in hand by Friday, June 26, and the ammonia stubs and new breaker go in during the June 29 to July 5 shutdown.

- Line 2 builds 131,210 lb of club packs in August, in weekday time it already has.

- Twenty new operators start by August 3.

- Nothing else is added to the main switchboard. Option B leaves it less than 5% of room.

- About 270,000 lb is in the freezer by November 19, 2027, if volume is at the buyer's forecast.

**Decision needed on March 3:** approve the FL-2000 and the scope in section 7, so the PO and the long-lead orders can go out on March 9.

#### 2. What we have to make

The club pack is our own 20210 potsticker in a 4 lb bag. Only a potsticker line can form it, so Line 1 cannot help. Harborline also wants ten working days of sales in the freezer at first ship and at all times after. That stock has to grow before every peak, so I count it as work to be made.

Table 1. Harborline volume

|                                                         | **Buyer's forecast** | **Test market** |
|---------------------------------------------------------|----------------------|-----------------|
| Bags per club per week                                  | 130                  | 108             |
| Average week at launch (118 clubs), lb                  | 61,360               | 50,976          |
| Opening stock needed by October 5, lb                   | 122,720              | 101,952         |
| Average week before Lunar New Year 2027, lb             | 79,770               | 66,270          |
| Average week before Lunar New Year 2028 (142 clubs), lb | 95,994               | 79,746          |
| Ten-day stock before Lunar New Year 2028, lb            | 191,988              | 159,492         |

The test market sold 17% less per club than the forecast, with no endcap. I ran every check at both volumes. There is no volume guarantee in the terms.

#### 3. Line 2 cannot carry it

Last quarter's shift log shows Line 2 making 71.0% of its rated output as good product (OEE), or 11,928 lb a shift. I used that figure, not the rated 2,400 lb/hr. After Selam's base plan, and with every available Saturday worked, Line 2 has between 56,057 and 254,051 lb spare in a period.

Figure 1. Line 2 spare output against what Harborline needs, by fiscal period

(picture: Bar chart: Line 2 spare output is below Harborline need in all 16 periods at buyer volume and 15 of 16 at test-market volume)

It falls short in all 16 periods at the buyer's volume and in 15 of 16 at the test-market volume. Starting in August and running every spare shift only delays the problem. On Line 2 alone we drop below the ten-day stock in Thanksgiving week 2026 at the buyer's volume, and two weeks later at the test-market volume. The most Line 2 could carry through January 2028 is about 72 bags per club per week.

#### 4. Which third line works in Bay D

##### Space

Both lines fit the bay with Norrland's clearances and leave the 10-foot aisle open. Option A uses the full 30-foot width with nothing left over. Option B leaves 3 feet across and 16 feet at the roll-up door end.

Table 2. Space check

|                                        | **Option A: FL-3000** | **Option B: FL-2000** | **Bay D**                     |
|----------------------------------------|-----------------------|-----------------------|-------------------------------|
| Length with clearances                 | 92'-0"                | 78'-0"                | 94'-0"                        |
| Width with clearances                  | 30'-0"                | 27'-0"                | 30'-0"                        |
| Highest point                          | 16'-6"                | 14'-0"                | 17'-0" (18" below sprinklers) |
| Spiral freezer floor load, average     | 105 psf               | 114 psf               | 250 psf posted                |
| Largest piece through the roll-up door | 8'-6" x 9'-6"         | 7'-6" x 9'-0"         | 12'-0" x 14'-0"               |

Figure 2. Option B in Bay D, to scale (north side usable floor, south aisle kept clear)

(picture: Plan of Bay D with the FL-2000 envelope 72 by 22 feet placed north of the forklift aisle)

The position is mine, for the fit check only. Our outside engineer still has to check the spiral's leg loads and anchorage. Rigging comes in along the egress aisle, so we need a temporary egress plan for those days.

##### Utilities

Table 3. Utility check at plant peak

| **Plant peak plus Line 3**             | **Option A** | **Option B** | **Limit** | **Option B margin**  |
|----------------------------------------|--------------|--------------|-----------|----------------------|
| Main switchboard, amps                 | 1,439        | 1,222        | 1,280     | 58 A left (under 5%) |
| Ammonia refrigeration, TR              | 156          | 136          | 150       | 14 TR left (9%)      |
| Compressed air, one machine down, cfm  | 273          | 248          | 215       | 33 cfm short         |
| Same, with a third air compressor, cfm | 273          | 248          | 430       | 182 cfm left         |
| Steam, lb/hr                           | 4,700        | 4,250        | 5,000     | 750 lb/hr left       |
| Wastewater, gal/day                    | 43,800       | 41,800       | 45,000    | 3,200 gal/day left   |

The switchboard limit is 1,280 A because the 1,600 A main breaker is rated for 80% continuous load. Norrland's kilowatts leave out our ammonia compressors, air compressor, lighting and make-up air. I added them: 148 kW for the line becomes 290 kW for the plant. Reggie was right that steam and water are fine.

**Option A is out.** It is 159 A over on power and 6 TR over on refrigeration. A third ammonia compressor takes 34 weeks and a shutdown, and our condenser side is sized only for today's 150 TR. The bigger electric service takes 14 to 18 months and no application is open. After the next shutdown to connect it, Option A's first saleable product would be August 2027 at the earliest. That misses October 2026 and the March 2027 reset.

**Option B needs one addition: a third 50 hp air compressor.** With one machine down, the other cannot carry the plant and Line 3. The pad and breaker are there.

**Two Option B margins are thin, and management should accept them knowingly:**

- **Power.** About 42 kW is left. A 3% rise in plant peak still passes. A 3% rise with the second air compressor fully loaded does not, by 9 A. I want our engineer to confirm the peak from PG&E's 15-minute data, and an automatic load-shed set on the switchboard before start-up.

- **Ammonia.** We have no standby compressor today and would still have none. If one fails, the other holds the freezer with about 34 TR to spare. Line 3 alone needs 42 TR, so it would stop, and Lines 1 and 2 could not both run at peak.

#### 5. Can it be running in time

Figure 3. Option B from a March 9 purchase order

(picture: Gantt chart of Option B from March 9 purchase order to October 5 first ship, with two weeks of permit float before the June 29 shutdown)

Table 4. Dates from a March 9 purchase order (each step finished by)

| **Step**                                   | **Option A: FL-3000**       | **Option B: FL-2000** |
|--------------------------------------------|-----------------------------|-----------------------|
| Building permit in hand                    | June 22                     | June 15               |
| Float before the June 29 shutdown          | 1 week                      | **2 weeks**           |
| Equipment at the plant                     | September 14                | July 20               |
| Installed                                  | October 26                  | August 17             |
| Site acceptance passed                     | November 9                  | August 31             |
| First saleable product, equipment only     | November 23                 | **September 14**      |
| First saleable product with power in place | August 2027 at the earliest | **September 14**      |

**Line 2 builds the opening stock.** Eleven weekday shifts between August 3 and 28 make 131,210 lb, more than the 122,720 lb we need on October 5. No overtime is needed, and it fits the holding freezer. Line 3's first two weeks, at half output, are then extra cover and not what the launch depends on.

**If Norrland is late,** Line 2 goes to every spare shift and Saturday from August 31. That covers Line 3 being up to 8 weeks late at the buyer's volume and 11 weeks at the test-market volume.

**If we miss the June shutdown,** Line 2 cannot cover the gap at either volume. Reggie will not tie in ammonia on a weekend, and he is right. The next shutdown is Thanksgiving, so Line 3's first product would be December 28. With Line 2 running flat out from August 3 we could supply about 73% of the buyer's forecast, or 86 of the 118 clubs, until Line 3 is up. Josiah should know that fallback before he signs.

**The Bay D work is tighter than the walkdown assumed.** The GC planned for June and July, but the trench drain and sprinkler work need the permit, due June 15. That leaves five weeks before the equipment arrives on July 20. Wall panels and other work that needs no permit should start June 1, once the packaging is out.

#### 6. Period by period to Lunar New Year 2028

This is Option B with two crews, weekdays only, at Line 2's 71.0%. Norrland quotes 85% after the first year. If that comes true, it is upside. I did not count on it, even for 2028. "Need" is the pounds shipped plus any change in the ten-day stock, as a share of Line 3's weekday output.

Table 5. Line 3 plan by period

|            |            | **Buyer's volume** |          |                   |                       | **Test-market volume** |          |                   |                       |
|------------|------------|--------------------|----------|-------------------|-----------------------|------------------------|----------|-------------------|-----------------------|
| **Period** | **Starts** | **Ships, lb**      | **Need** | **End stock, lb** | **Ten-day stock, lb** | **Ships, lb**          | **Need** | **End stock, lb** | **Ten-day stock, lb** |
| FY26 P10   | 09/28/26   | 184,080            | 77%      | 245,335           | 122,720               | 152,928                | 64%      | 276,487           | 101,952               |
| FY26 P11   | 10/26/26   | 257,712            | 66%      | 186,427           | 128,856               | 214,104                | 55%      | 261,187           | 107,052               |
| FY26 P12   | 11/23/26   | 352,824            | 83%      | 159,789           | 141,130               | 293,112                | 69%      | 186,759           | 117,245               |
| FY27 P01   | 12/28/26   | 319,080            | 89%      | 159,540           | 159,540               | 265,080                | 74%      | 132,540           | 132,540               |
| FY27 P02   | 01/25/27   | 257,712            | 60%      | 128,856           | 128,856               | 214,104                | 50%      | 107,299           | 107,052               |
| FY27 P03   | 02/22/27   | 276,120            | 52%      | 132,912           | 110,448               | 229,392                | 43%      | 126,412           | 91,757                |
| FY27 P04   | 03/29/27   | 265,824            | 73%      | 132,912           | 132,912               | 220,848                | 60%      | 110,424           | 110,424               |
| FY27 P05   | 04/26/27   | 259,920            | 65%      | 129,960           | 129,960               | 215,928                | 54%      | 107,964           | 107,964               |
| FY27 P06   | 05/24/27   | 313,824            | 65%      | 188,298           | 125,530               | 260,712                | 54%      | 156,420           | 104,285               |
| FY27 P07   | 06/28/27   | 251,064            | 84%      | 132,912           | 125,532               | 208,560                | 70%      | 110,424           | 104,280               |
| FY27 P08   | 07/26/27   | 265,824            | 69%      | 140,294           | 132,912               | 220,848                | 57%      | 116,554           | 110,424               |
| FY27 P09   | 08/23/27   | 350,736            | 75%      | 147,684           | 140,294               | 291,384                | 62%      | 122,688           | 116,554               |
| FY27 P10   | 09/27/27   | 295,368            | 76%      | 182,355           | 147,684               | 245,376                | 63%      | 128,820           | 122,688               |
| FY27 P11   | 10/25/27   | 310,128            | 80%      | 269,834           | 155,064               | 257,640                | 66%      | 151,996           | 128,820               |
| FY27 P12   | 11/22/27   | 424,584            | 100%     | 282,617           | 169,834               | 352,728                | 83%      | 159,717           | 141,091               |
| FY28 P01   | 12/27/27   | 383,976            | 108%     | 276,368           | 191,988               | 318,984                | 89%      | 159,492           | 159,492               |

Stock never falls below the ten-day minimum in any week, at either volume. In quiet periods the plan sits right at the minimum because Line 3 makes each pound as late as it can. Selam should carry a few days more. From February to October 2027 most periods leave a quarter or more of the line's time free to do it.

Figure 4. Club-pack stock against the ten-day minimum, week by week

(picture: Line charts of weekly stock against the ten-day minimum for both volumes; stock stays at or above the minimum throughout)

##### Lunar New Year 2028 at the buyer's volume

From November 22, 2027 to January 21, 2028 we need 830,714 lb. Both crews make 815,094 lb on weekdays. That is 15,620 lb short, and Thanksgiving and Christmas weeks make it worse. So we build ahead:

- Run both crews every weekday from mid-October and have about 270,000 lb in the freezer by November 19. That is 100,000 lb above the ten-day stock. The bare minimum is 26,000 lb above it.

- With that build, weekday shifts alone still work if Line 3's OEE is as low as 64%, or if volume runs 10% over the buyer's forecast.

- Six Line 3 Saturdays (60,000 lb) and Line 2's spare weekday time (44,000 lb) stay in reserve.

- Expect up to 168 pallets in the Oakland cold store at the peak, about 70 the winter before, and about 55 at launch.

##### Lunar New Year 2028 at the test-market volume

Two crews have 124,981 lb to spare over the same nine weeks, with no Saturdays. Up to 87 pallets go to Oakland.

**The smaller volume does not change the line. It changes the second crew.** Finance may want these two points:

- At the test-market volume, one crew is enough until October 2027, with Saturdays and some help from Line 2. The second crew is then needed for Lunar New Year.

- At the buyer's volume, if validation finishes on time, the second crew could begin production as late as November 16, 2026. That means starting them October 5. I still recommend hiring both for August 3, because October 5 does not move and the line is new to us.

#### 7. What I recommend, and the scope to price

Approve the FL-2000 with the scope below. Every item is needed for October 5 unless it says otherwise.

Table 6. Scope for Finance

| **Item**                | **What to price**                                                                                                                           | **When**                                 |
|-------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------|
| Production line         | Norrland FL-2000 with rigging, installation, commissioning and spares                                                                       | PO and deposit March 9                   |
| Ammonia tie-in          | Valve group, stubs to within 10 ft of the spiral, about 900 lb of ammonia (6,300 lb on site after)                                          | Order March 9. Install June 29 to July 5 |
| Electrical              | Breaker in the spare 600 A space, about 70 ft of feeder, load-shed control                                                                  | Order March 9. Breaker in the shutdown   |
| Compressed air          | Third 50 hp compressor, same model, hooked up                                                                                               | Order March 9. Must run by August 17     |
| Bay D building work     | Trench drain at the cooker, washable wall panels, floor finish, sprinkler changes, lighting, make-up air, steam, water, air and drain drops | June 1 to July 20                        |
| Engineering and permits | Permit set, seismic anchorage, slab check, permit fees, CalARP and ammonia change review                                                    | Engineer engaged March 9                 |
| Packaging storage       | Move Bay D stock to the Cesar Chavez warehouse and keep it there                                                                            | Out by May 29                            |
| People                  | 20 operators (two crews of 10), six weeks before production. Norrland's count leaves out sanitation and maintenance                         | Start by August 3                        |
| Validation              | Process validation, food safety plan, label approval, trial lots, club bags and film                                                        | Bags and label by August 3               |
| Opening stock           | 131,210 lb on Line 2, 11 weekday shifts, no overtime                                                                                        | August 3 to 28                           |
| Outside cold storage    | Oakland, peaks of about 55 pallets at launch, 70 in January 2027 and 168 in January 2028                                                    | From late September 2026                 |
| Saturday reserve        | Six Line 3 overtime shifts. Not in the plan, but price them                                                                                 | November 2027 to January 2028            |

**Not in this scope:** Option A, a third ammonia compressor, and the PG&E upgrade. I would still apply to PG&E now. After Line 3, the switchboard has no room for truck chargers or anything else, and the wait is 14 to 18 months.

##### What Josiah should settle before signing

- **Stock in Oakland counts.** Harborline's terms say finished goods "in freezer". Our own freezer cannot hold it all at the peaks.

- **A partial launch is allowed** if the permit misses June 26, without losing the item.

- **Some volume commitment.** We would be adding a line and 20 people against a two-year agreement with a rolling forecast and no guarantee.

##### Who has to do what, by when

Table 7. Conditions and owners

| **By**            | **What has to be true**                                                                                                                           | **Owner**            |
|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|
| March 3           | Management approves the line and scope                                                                                                            | Mark, Sharon         |
| March 6           | Open questions in section 8 answered                                                                                                              | Selam, Larry, Reggie |
| March 9           | PO and deposit out. Engineer, valve group, breaker and air compressor ordered the same day. March 20 is the last day Norrland will honor the slot | Lars                 |
| March 30          | Norrland's permit drawings received. Any day late comes out of the two weeks                                                                      | Lars                 |
| April 20          | Permit set submitted to the City. CalARP update and ammonia change review started                                                                 | Lars, EHS            |
| May 29            | Bay D empty                                                                                                                                       | Selam                |
| **June 26**       | **Go or no-go. Is the permit in hand? If not, tell Harborline that day and move to the partial launch**                                           | Lars, Josiah         |
| July 5            | Ammonia stubs, valves and breaker in and tested                                                                                                   | Reggie               |
| August 3          | Crews on site. Club bags and label ready. Line 2 starts the opening stock                                                                         | Selam, Larry         |
| August 28         | Opening stock complete. If site acceptance is late, Line 2 keeps going on every spare shift                                                       | Selam                |
| September 14      | Validation signed off. First saleable product                                                                                                     | Larry                |
| November 19, 2027 | Lunar New Year stock in the freezer                                                                                                               | Selam                |

#### 8. What I could not confirm

These were not in the material I had. The first three could change the scope, so I need answers before the PO.

- **Filling kitchen and raw storage.** Line 3 adds 2,000 lb/hr to lines rated at 4,200 lb/hr together. Norrland's scope starts at the sheeter and filler. Can our filling prep, raw coolers and flour handling keep up? (Selam, Larry)

- **Case packing and palletizing.** Norrland's scope ends at the checkweigher and metal detector. The route for pallets to the freezer also needs checking. (Selam)

- **Night clean.** Three lines must now be cleaned in the same night hours, and the sanitation crew is not in Norrland's count. (Larry)

- **The eight-week City review** rests on one job, in 2023. I would ask the engineer now whether the ammonia and sprinkler scope will take longer.

- **Norrland references.** Four FL-2000s are running, some on dumplings. They offer contacts only after a letter of intent. I would ask for one call before the PO.

##### Assumptions I made

- No Saturday shift on the Thanksgiving, Christmas 2027, New Year 2028 or Lunar New Year 2027 weekends, or in shutdown weeks.

- Harborline ships evenly within each period. The base business and its freezer stock grow 3% a year into FY28.

- Utility peaks are the worst readings of the past 12 months, all at once with Line 3 at rated speed.

- We have no volume after January 21, 2028, so the study stops there. The holiday is January 26.

All the working is in the attached workbook, Harborline_L3_feasibility_model.xlsx. Selam and Reggie have not yet checked it.
