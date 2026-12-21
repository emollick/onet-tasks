# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Employer\_Stock\_Reduction\_Tool.xlsx

[Open the file](output/Employer_Stock_Reduction_Tool.xlsx) · Excel workbook, 714 KB

**Sheet: Guide**

- Employer-stock reduction tool
- How to use it, how to load another household, and the conventions behind the figures.
- To see a plan and change it
- 1.  On Summary, choose a plan from the list in C5.
- 2.  On Sell plan, type the shares you want sold from any lot in the cream columns, for either year. Tax, weight and active risk are in row 5, which stays in view.
- 3.  Clear a cream cell to go back to the plan. Changes stay in force if you switch plans.
- 4.  Look at Checks before anything is sent to trading.
- What happens when you change a sale
- The change in proceeds is spread over the taxable account's purchases for that year, in proportion, so that cash stays put. Set "Reinvest a change in sale proceeds" to No on In\_Household to leave it in cash instead. The tool does not choose new stocks; run the solver for that.
- To load another household
- 1.  Save a copy. On the In\_ sheets, replace the blue entries: household, accounts, lots, retirement positions, recent purchases, realized gains, exclusions. Securities and covariance are the same for every household on the same date.
- 2.  Put the taxable account on the first row of In\_Accounts. Enter expected share vests as lots with a future date.
- 3.  Run the solver: python reduction\_solver.py &lt;workbook&gt;. It fills In\_PlanLots and In\_PlanTrades for each plan on In\_Scenarios. Without it, clear those two sheets and enter sales on Sell plan and other trades on In\_PlanTrades by hand; everything else works the same way.
- 4.  The column "Tax on one more share" on Sell plan shows which lot is cheapest to sell next.
- Conventions
- Percentages are of all accounts together, at market value, including cash, with no allowance for tax. Taxes are paid from outside the accounts.
- A lot is long-term when sold more than one year after it was acquired.
- A loss is disallowed to the extent shares of the same stock are bought within 30 days either side of the sale, in any account, and are still held afterwards. The tool treats a disallowed loss as lost. If the replacement shares are in the taxable account it is in fact added to their cost.
- Shares expected to vest are carried at the closing price, with cost equal to price, so that selling them at once produces no gain.
- The gift leaves the household total. Trading costs use the desk's one-way estimates, which hold for orders under 1% of average daily volume.
- Sheets
- Summary, Sell plan, Other trades: what to use.    Positions, Risk, Tax, Calc\_Lots, Checks: calculations.    In\_ sheets: inputs and stored plans.

**Sheet: Summary**

| Walker–Taylor household (relationship 40417) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Reducing Tolmie Systems (TLMI). Prices as of December 8, 2026. |   |   |   |   |   |   |
|   | Plan shown | Recommended | Choose from the list. Then change any lot on Sell plan; every figure below follows. |   |   |   |
|   | Plan number | 1 |   |   |   |   |
|   | Shown as solved, with no changes. |   |   |   |   |   |
|   | Tax and cost (\$) |   |   |   |   |   |
|   |   | 2026 | 2027 | Both years | Set aside | Over (under) |
|   | Federal | 324443 | 67854.8 | 392298 |   |   |
|   | Washington | 90268 | 7.2863 | 90275.3 |   |   |
|   | Total tax | 414711 | 67862.1 | 482573 | 350000 | 132573 |
|   | Trading cost |   |   | 6906.98 |   |   |
|   | Tax and trading cost together |   |   | 489480 |   |   |
|   | Losses disallowed as wash sales | 129.09 | 0 | 129.09 |   |   |
|   | Against the policy limits | Now | At year end | At end | Limit | Met at end |
|   | TLMI, share of household | 0.4372 | 0.1111 | 0.0883 | 0.1 | Yes |
|   | Active risk | 0.187 | 0.04 | 0.03 | 0.03 | Yes |
|   | Other company furthest above benchmark | 0.0058 | 0.0113 | 0.0149 | 0.02 | Yes |
|   | Cash | 0.0135 | 0.0164 | 0.0061 | 0.5% to 2.0% | Yes |
|   | TLMI shares held | 40056 | 9969 | 8029 |   |   |
|   | Household total (\$) | 19,461,729.37 | 19,055,389.04 | 19,306,142.39 |   |   |
|   | The plans side by side, as solved |   |   |   |   |   |
|   |   | Recommended | Least tax | All in December | \$350,000 tax cap |   |
|   | Federal and Washington tax (\$) | 482573 | 476742 | 522306 | 349987 |   |
|   | due for first year (\$) | 414711 | 345726 | 522306 | 282144 |   |
|   | due for second year (\$) | 67862.1 | 131016 | 0 | 67842.5 |   |
|   | Trading cost (\$) | 6906.98 | 6885.88 | 6895.04 | 7050.63 |   |
|   | Shares held through the next earnings release to sell after | 1940 | 3314 | 0 | 2713 |   |
|   | Concentrated stock at year end | 0.1111 | 0.1264 | 0.0894 | 0.1484 |   |
|   | Active risk at year end | 0.04 | 0.0466 | 0.031 | 0.0543 |   |
|   | Concentrated stock at the end | 0.0883 | 0.0883 | 0.0882 | 0.1166 |   |
|   | Active risk at the end | 0.03 | 0.03 | 0.03 | 0.0404 |   |
|   | These figures are a record of the solve. They do not change when inputs or lots are changed; the two tables above do. |   |   |   |   |   |

**Sheet: Sell plan**

| Sell plan: Walker–Taylor household (relationship 40417) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Type shares in the two cream columns to replace the plan for that lot; clear the cell to go back. A changed date can alter the term or the wash-sale result. The results in row 5 update as you type. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plan |   | Tax, year 1 |   | Tax, year 2 |   | Total tax |   | Over (under) set-aside |   | Trading cost |   | TLMI, year end |   | TLMI, at end |   |
| Recommended |   | 414711 |   | 67862.1 |   | 482573 |   | 132573 |   | 6906.98 |   | 0.1111 |   | 0.0883 |   |
|   |   |   |   |   |   |   |   | Shares sold in 2026 |   |   | Shares sold in 2027 |   |   |   | First-year date |
| Lot | Ticker | Acquired | Shares | Unit cost (\$) | Price (\$) | Gain per share (\$) | Given to charity | Plan | Your change | Sold | Plan | Your change | Sold | Shares left | Plan date |
| L100331 | TLMI | 2015-05-20 | 3600 | 18.35 | 212.4 | 194.05 | 1884 | 0 |   | 0 | 0 |   | 0 | 1716 | 2026-12-14 |
| L100449 | TLMI | 2016-05-20 | 3900 | 24.1 | 212.4 | 188.3 | 0 | 0 |   | 0 | 0 |   | 0 | 3900 | 2026-12-14 |
| L100604 | TLMI | 2017-05-22 | 3700 | 41.75 | 212.4 | 170.65 | 0 | 0 |   | 0 | 1287 |   | 1287 | 2413 | 2026-12-14 |
| L100995 | TLMI | 2018-05-21 | 3300 | 63.2 | 212.4 | 149.2 | 0 | 2647 |   | 2647 | 653 |   | 653 | 0 | 2026-12-14 |
| L101362 | TLMI | 2019-05-20 | 3000 | 78.9 | 212.4 | 133.5 | 0 | 3000 |   | 3000 | 0 |   | 0 | 0 | 2026-12-14 |
| L101926 | TLMI | 2020-05-20 | 2700 | 96.4 | 212.4 | 116 | 0 | 2700 |   | 2700 | 0 |   | 0 | 0 | 2026-12-14 |
| L102184 | TLMI | 2021-02-22 | 440 | 151.3 | 212.4 | 61.1 | 0 | 440 |   | 440 | 0 |   | 0 | 0 | 2026-12-14 |
| L102348 | TLMI | 2021-05-20 | 440 | 168.2 | 212.4 | 44.2 | 0 | 440 |   | 440 | 0 |   | 0 | 0 | 2026-12-14 |
| L102469 | TLMI | 2021-08-20 | 440 | 187.6 | 212.4 | 24.8 | 0 | 440 |   | 440 | 0 |   | 0 | 0 | 2026-12-14 |
| L102518 | TLMI | 2021-11-22 | 440 | 174.9 | 212.4 | 37.5 | 0 | 440 |   | 440 | 0 |   | 0 | 0 | 2026-12-14 |
| L102633 | TLMI | 2022-02-22 | 465 | 131.4 | 212.4 | 81 | 0 | 465 |   | 465 | 0 |   | 0 | 0 | 2026-12-14 |
| L102805 | TLMI | 2022-05-20 | 465 | 104.7 | 212.4 | 107.7 | 0 | 465 |   | 465 | 0 |   | 0 | 0 | 2026-12-14 |
| L102905 | TLMI | 2022-08-22 | 465 | 112.2 | 212.4 | 100.2 | 0 | 465 |   | 465 | 0 |   | 0 | 0 | 2026-12-14 |
| L102971 | TLMI | 2022-11-21 | 465 | 98.5 | 212.4 | 113.9 | 0 | 465 |   | 465 | 0 |   | 0 | 0 | 2026-12-14 |
| L103019 | TLMI | 2023-02-21 | 480 | 121.8 | 212.4 | 90.6 | 0 | 480 |   | 480 | 0 |   | 0 | 0 | 2026-12-14 |
| L103041 | TLMI | 2023-05-22 | 480 | 138.3 | 212.4 | 74.1 | 0 | 480 |   | 480 | 0 |   | 0 | 0 | 2026-12-14 |
| L103103 | TLMI | 2023-08-21 | 480 | 154.6 | 212.4 | 57.8 | 0 | 480 |   | 480 | 0 |   | 0 | 0 | 2026-12-14 |
| L103187 | TLMI | 2023-11-20 | 480 | 161.9 | 212.4 | 50.5 | 0 | 480 |   | 480 | 0 |   | 0 | 0 | 2026-12-14 |
| L103257 | TLMI | 2024-02-20 | 610 | 205.7 | 212.4 | 6.7 | 0 | 610 |   | 610 | 0 |   | 0 | 0 | 2026-12-14 |
| L103280 | TLMI | 2024-05-20 | 610 | 221.4 | 212.4 | -9 | 0 | 610 |   | 610 | 0 |   | 0 | 0 | 2026-12-14 |
| L103347 | TLMI | 2024-08-20 | 610 | 238.9 | 212.4 | -26.5 | 0 | 610 |   | 610 | 0 |   | 0 | 0 | 2026-12-14 |
| L103398 | TLMI | 2024-11-20 | 610 | 252.6 | 212.4 | -40.2 | 0 | 610 |   | 610 | 0 |   | 0 | 0 | 2026-12-14 |
| L103661 | TLMI | 2025-02-20 | 885 | 261.3 | 212.4 | -48.9 | 0 | 885 |   | 885 | 0 |   | 0 | 0 | 2026-12-14 |
| L103951 | TLMI | 2025-05-20 | 885 | 247.8 | 212.4 | -35.4 | 0 | 885 |   | 885 | 0 |   | 0 | 0 | 2026-12-14 |
| L104141 | TLMI | 2025-08-20 | 885 | 233.5 | 212.4 | -21.1 | 0 | 885 |   | 885 | 0 |   | 0 | 0 | 2026-12-14 |
| L104401 | TLMI | 2025-11-20 | 885 | 186.2 | 212.4 | 26.2 | 0 | 885 |   | 885 | 0 |   | 0 | 0 | 2026-12-14 |
| L104460 | TLMI | 2025-12-15 | 3600 | 158.3 | 212.4 | 54.1 | 0 | 3600 |   | 3600 | 0 |   | 0 | 0 | 2026-12-14 |
| L104519 | TLMI | 2026-02-20 | 1184 | 171.9 | 212.4 | 40.5 | 0 | 1184 |   | 1184 | 0 |   | 0 | 0 | 2026-12-14 |
| L104645 | TLMI | 2026-05-20 | 1184 | 198.6 | 212.4 | 13.8 | 0 | 1184 |   | 1184 | 0 |   | 0 | 0 | 2026-12-14 |
| L104904 | TLMI | 2026-08-20 | 1184 | 206.3 | 212.4 | 6.1 | 0 | 1184 |   | 1184 | 0 |   | 0 | 0 | 2026-12-14 |
| L104976 | TLMI | 2026-11-20 | 1184 | 217.2 | 212.4 | -4.8 | 0 | 1184 |   | 1184 | 0 |   | 0 | 0 | 2026-12-14 |
| VEST-20270222 | TLMI | 2027-02-22 | 1184 | 212.4 | 212.4 | 0 | 0 | 0 |   | 0 | 1184 |   | 1184 | 0 | 2026-12-14 |
| L102353 | ALNB | 2021-06-01 | 124 | 8.83 | 42.78 | 33.95 | 0 | 0 |   | 0 | 0 |   | 0 | 124 | 2026-12-14 |
| L102488 | ALNB | 2021-09-16 | 372 | 10.35 | 42.78 | 32.43 | 0 | 0 |   | 0 | 0 |   | 0 | 372 | 2026-12-14 |
| L102570 | ALNB | 2021-12-22 | 186 | 13.74 | 42.78 | 29.04 | 0 | 0 |   | 0 | 0 |   | 0 | 186 | 2026-12-14 |
| L100334 | ATRP | 2015-05-26 | 15 | 237.31 | 424.84 | 187.53 | 0 | 0 |   | 0 | 0 |   | 0 | 15 | 2026-12-14 |
| L100395 | ATRP | 2015-11-25 | 30 | 371.19 | 424.84 | 53.65 | 0 | 0 |   | 0 | 0 |   | 0 | 30 | 2026-12-14 |
| L100425 | ATRP | 2015-12-02 | 25 | 406.14 | 424.84 | 18.7 | 0 | 0 |   | 0 | 0 |   | 0 | 25 | 2026-12-14 |
| L103286 | ATRP | 2024-06-10 | 15 | 646.29 | 424.84 | -221.45 | 0 | 15 |   | 15 | 0 |   | 0 | 0 | 2026-12-14 |
| L104525 | ATRP | 2026-02-23 | 31 | 517.81 | 424.84 | -92.97 | 0 | 31 |   | 31 | 0 |   | 0 | 0 | 2026-12-14 |
| L101059 | BCBB | 2018-07-05 | 234 | 44.72 | 130.09 | 85.37 | 0 | 0 |   | 0 | 0 |   | 0 | 234 | 2026-12-14 |
| L101200 | BCBB | 2018-10-30 | 141 | 40.62 | 130.09 | 89.47 | 0 | 0 |   | 0 | 0 |   | 0 | 141 | 2026-12-14 |
| L101227 | BCBB | 2018-12-19 | 65 | 40.08 | 130.09 | 90.01 | 0 | 0 |   | 0 | 0 |   | 0 | 65 | 2026-12-14 |
| L101830 | BCBB | 2020-03-23 | 197 | 49.5 | 130.09 | 80.59 | 0 | 0 |   | 0 | 0 |   | 0 | 197 | 2026-12-14 |
| L103104 | BCBB | 2023-08-22 | 91 | 93.62 | 130.09 | 36.47 | 0 | 0 |   | 0 | 0 |   | 0 | 91 | 2026-12-14 |
| L103654 | BHMD | 2025-02-07 | 182 | 85.41 | 121.49 | 36.08 | 0 | 0 |   | 0 | 0 |   | 0 | 182 | 2026-12-14 |
| L103975 | BHMD | 2025-05-23 | 496 | 84.16 | 121.49 | 37.33 | 0 | 0 |   | 0 | 0 |   | 0 | 496 | 2026-12-14 |
| L104853 | BHMD | 2026-08-13 | 246 | 76.8 | 121.49 | 44.69 | 0 | 0 |   | 0 | 0 |   | 0 | 246 | 2026-12-14 |
| L102352 | BLDR | 2021-05-27 | 48 | 205.43 | 326.35 | 120.92 | 0 | 0 |   | 0 | 0 |   | 0 | 48 | 2026-12-14 |
| L103423 | BLDR | 2024-12-19 | 44 | 219.33 | 326.35 | 107.02 | 0 | 0 |   | 0 | 0 |   | 0 | 44 | 2026-12-14 |
| L104276 | BLDR | 2025-10-10 | 36 | 254.27 | 326.35 | 72.08 | 0 | 0 |   | 0 | 0 |   | 0 | 36 | 2026-12-14 |
| L103368 | BLRD | 2024-10-08 | 176 | 76.81 | 106.83 | 30.02 | 0 | 0 |   | 0 | 0 |   | 0 | 176 | 2026-12-14 |
| L104194 | BLRD | 2025-09-12 | 124 | 84.24 | 106.83 | 22.59 | 0 | 0 |   | 0 | 0 |   | 0 | 124 | 2026-12-14 |
| L104817 | BLRD | 2026-06-29 | 182 | 80.84 | 106.83 | 25.99 | 0 | 0 |   | 0 | 0 |   | 0 | 182 | 2026-12-14 |

… (546 more rows and more columns in the original file)

**Sheet: Other trades**

| Purchases, and trades in the retirement accounts: Recommended |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Follows the plan chosen on Summary. To change a line, edit its shares on In\_PlanTrades. Purchases in the taxable account scale up or down when you change a sale. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Purchases scaled by |   |   | Planned purchases with cost (\$) |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026 |   | 1 | 6,348,837.94 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027 |   | 1 | 935837 |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Account | Ticker | Company | Action | Plan shares | Shares | Trade date | Price (\$) | Value (\$) | Trading cost (\$) | Signed shares | Cash flow (\$) | Below smallest order | Excluded stock | Plan value with cost |
| 1 | 40417-01 | ALGF | Aldersgate Foods | BUY | 471 | 471 | 2026-12-14 | 186.69 | 87931 | 48.362 | 471 | -87979.4 | 0 | 0 | 87979.4 |
| 2 | 40417-01 | AMBM | Ambrose Motor | BUY | 459 | 459 | 2026-12-14 | 214.69 | 98542.7 | 40.4025 | 459 | -98583.1 | 0 | 0 | 98583.1 |
| 3 | 40417-01 | ARYP | Arroyo Petroleum | BUY | 867 | 867 | 2026-12-14 | 76.23 | 66091.4 | 38.333 | 867 | -66129.7 | 0 | 0 | 66129.7 |
| 4 | 40417-01 | ASHC | Ashcombe Aerospace | BUY | 610 | 610 | 2026-12-14 | 123.82 | 75530.2 | 37.7651 | 610 | -75568 | 0 | 0 | 75568 |
| 5 | 40417-01 | BRNB | Brannock Beverage | BUY | 628 | 628 | 2026-12-14 | 103.53 | 65016.8 | 42.2609 | 628 | -65059.1 | 0 | 0 | 65059.1 |
| 6 | 40417-01 | CLYB | Clayborn Equipment | BUY | 930 | 930 | 2026-12-14 | 174.49 | 162276 | 60.042 | 930 | -162336 | 0 | 0 | 162336 |
| 7 | 40417-01 | CPRK | Caprock Resources | BUY | 948 | 948 | 2026-12-14 | 80.2 | 76029.6 | 35.7339 | 948 | -76065.3 | 0 | 0 | 76065.3 |
| 8 | 40417-01 | DFEN | Delta Fork Energy | BUY | 3187 | 3187 | 2026-12-14 | 115.14 | 366951 | 132.102 | 3187 | -367083 | 0 | 0 | 367083 |
| 9 | 40417-01 | DNLV | Dunleavy Packaging | BUY | 709 | 709 | 2026-12-14 | 178.21 | 126351 | 34.1147 | 709 | -126385 | 0 | 0 | 126385 |
| 10 | 40417-01 | EPRF | Eagle Pass Refining | BUY | 1054 | 1054 | 2026-12-14 | 122.65 | 129273 | 82.7348 | 1054 | -129356 | 0 | 0 | 129356 |
| 11 | 40417-01 | ESTL | Eastlake Online | BUY | 3560 | 3560 | 2026-12-14 | 96.87 | 344857 | 89.6629 | 3560 | -344947 | 0 | 0 | 344947 |
| 12 | 40417-01 | EVRD | Everard Engines | BUY | 2968 | 2968 | 2026-12-14 | 45.35 | 134599 | 53.8395 | 2968 | -134653 | 0 | 0 | 134653 |
| 13 | 40417-01 | FRHP | Fairhope Paper | BUY | 339 | 339 | 2026-12-14 | 266.69 | 90407.9 | 45.204 | 339 | -90453.1 | 0 | 0 | 90453.1 |
| 14 | 40417-01 | GBLS | Gable Social | BUY | 700 | 700 | 2026-12-14 | 166.77 | 116739 | 65.3738 | 700 | -116804 | 0 | 0 | 116804 |
| 15 | 40417-01 | GRNV | Grenville Gases | BUY | 459 | 459 | 2026-12-14 | 195.37 | 89674.8 | 33.1797 | 459 | -89708 | 0 | 0 | 89708 |
| 16 | 40417-01 | GRPY | Greer Payments | BUY | 7195 | 7195 | 2026-12-14 | 43.89 | 315789 | 116.842 | 7195 | -315905 | 0 | 0 | 315905 |
| 17 | 40417-01 | GRRK | Garrick Grocers | BUY | 690 | 690 | 2026-12-14 | 125.19 | 86381.1 | 48.3734 | 690 | -86429.5 | 0 | 0 | 86429.5 |
| 18 | 40417-01 | HGLD | Highline Drilling | BUY | 831 | 831 | 2026-12-14 | 181.02 | 150428 | 88.7523 | 831 | -150516 | 0 | 0 | 150516 |
| 19 | 40417-01 | HLLS | Hollis Outdoor | BUY | 312 | 312 | 2026-12-14 | 81.27 | 25356.2 | 11.1567 | 312 | -25367.4 | 0 | 0 | 25367.4 |
| 20 | 40417-01 | HVDC | Haverford Data Centers | BUY | 3215 | 3215 | 2026-12-14 | 102.44 | 329345 | 85.6296 | 3215 | -329430 | 0 | 0 | 329430 |
| 21 | 40417-01 | ISLT | Islington Therapeutics | BUY | 382 | 382 | 2026-12-14 | 164.83 | 62965.1 | 34.6308 | 382 | -62999.7 | 0 | 0 | 62999.7 |
| 22 | 40417-01 | JRRW | Jarrow Exchange | BUY | 2416 | 2416 | 2026-12-14 | 72.81 | 175909 | 96.7499 | 2416 | -176006 | 0 | 0 | 176006 |
| 23 | 40417-01 | JRWE | Juniper Row Entertainment | BUY | 1552 | 1552 | 2026-12-14 | 220.59 | 342356 | 140.366 | 1552 | -342496 | 0 | 0 | 342496 |
| 24 | 40417-01 | KGSL | Kingsley Search | BUY | 1430 | 1430 | 2026-12-14 | 211.45 | 302374 | 114.902 | 1430 | -302488 | 0 | 0 | 302488 |
| 25 | 40417-01 | KNRS | Kinross Imaging | BUY | 523 | 523 | 2026-12-14 | 134.96 | 70584.1 | 33.1745 | 523 | -70617.3 | 0 | 0 | 70617.3 |
| 26 | 40417-01 | KTRG | Kittredge Asset Mgmt | BUY | 718 | 718 | 2026-12-14 | 209.32 | 150292 | 79.6546 | 718 | -150371 | 0 | 0 | 150371 |
| 27 | 40417-01 | LMSF | Lumisoft | BUY | 2330 | 2330 | 2026-12-14 | 81.08 | 188916 | 68.0099 | 2330 | -188984 | 0 | 0 | 188984 |
| 28 | 40417-01 | LWPT | Lowell &amp; Pratt | BUY | 1612 | 1612 | 2026-12-14 | 163.95 | 264287 | 58.1432 | 1612 | -264346 | 0 | 0 | 264346 |
| 29 | 40417-01 | MNCH | Monarch Compute | BUY | 19326 | 19326 | 2026-12-14 | 33.79 | 653026 | 104.484 | 19326 | -653130 | 0 | 0 | 653130 |
| 30 | 40417-01 | NHBK | National Harbor Bank | BUY | 6839 | 6839 | 2026-12-14 | 38.7 | 264669 | 55.5806 | 6839 | -264725 | 0 | 0 | 264725 |
| 31 | 40417-01 | NWBO | Newbury Orthopedics | BUY | 323 | 323 | 2026-12-14 | 118.58 | 38301.3 | 20.6827 | 323 | -38322 | 0 | 0 | 38322 |
| 32 | 40417-01 | PNHL | Penhallow Personal Care | BUY | 680 | 680 | 2026-12-14 | 145.94 | 99239.2 | 50.612 | 680 | -99289.8 | 0 | 0 | 99289.8 |
| 33 | 40417-01 | PRTC | Pruitt Casualty | BUY | 8572 | 8572 | 2026-12-14 | 26.38 | 226129 | 74.6227 | 8572 | -226204 | 0 | 0 | 226204 |
| 34 | 40417-01 | RNSM | Ransome Ratings | BUY | 2209 | 2209 | 2026-12-14 | 99.42 | 219619 | 98.8285 | 2209 | -219718 | 0 | 0 | 219718 |
| 35 | 40417-01 | THBY | Thornbury Title | BUY | 215 | 215 | 2026-12-14 | 138.06 | 29682.9 | 16.9193 | 215 | -29699.8 | 0 | 0 | 29699.8 |
| 36 | 40417-01 | WXFD | Wexford Storage | BUY | 1767 | 1767 | 2026-12-14 | 181.43 | 320587 | 96.176 | 1767 | -320683 | 0 | 0 | 320683 |
| 37 | 40417-01 | BMSE | Blue Mesa Electric | BUY | 3878 | 3878 | 2027-02-09 | 77.53 | 300661 | 123.271 | 3878 | -300785 | 0 | 0 | 300785 |
| 38 | 40417-01 | FRMP | Fairmont Publishing | BUY | 1116 | 1116 | 2027-02-09 | 51.28 | 57228.5 | 28.6142 | 1116 | -57257.1 | 0 | 0 | 57257.1 |
| 39 | 40417-01 | GBGS | Great Basin Gas | BUY | 187 | 187 | 2027-02-09 | 272.53 | 50963.1 | 21.9141 | 187 | -50985 | 0 | 0 | 50985 |
| 40 | 40417-01 | HWTN | Hawthorn Reinsurance | BUY | 677 | 677 | 2027-02-09 | 129.51 | 87678.3 | 44.7159 | 677 | -87723 | 0 | 0 | 87723 |
| 41 | 40417-01 | TRPW | Three Rivers Power | BUY | 5116 | 5116 | 2027-02-09 | 36.69 | 187706 | 97.6071 | 5116 | -187804 | 0 | 0 | 187804 |
| 42 | 40417-01 | INMB | Inland Meridian Bank | BUY | 918 | 918 | 2027-02-23 | 62.17 | 57072.1 | 30.8189 | 918 | -57102.9 | 0 | 0 | 57102.9 |
| 43 | 40417-01 | IRBT | Ironbridge Tools | BUY | 2664 | 2664 | 2027-02-23 | 72.85 | 194072 | 108.68 | 2664 | -194181 | 0 | 0 | 194181 |
| 44 | 40417-02 | ALNB | Allenby Insurance | SELL | 1869 | 1869 | 2026-12-14 | 42.78 | 79955.8 | 48.7731 | -1869 | 79907 | 0 | 0 | 80004.6 |
| 45 | 40417-02 | ARDM | Arden Microdevices | BUY | 6156 | 6156 | 2026-12-14 | 54.81 | 337410 | 91.1008 | 6156 | -337501 | 0 | 0 | 337501 |
| 46 | 40417-02 | BLSW | Brightledger Software | SELL | 349 | 349 | 2026-12-14 | 131.98 | 46061 | 24.873 | -349 | 46036.1 | 0 | 0 | 46085.9 |
| 47 | 40417-02 | BLWB | Bellwether Biotech | SELL | 216 | 216 | 2026-12-14 | 106.5 | 23004 | 14.0324 | -216 | 22990 | 0 | 0 | 23018 |
| 48 | 40417-02 | BRAG | Blackmoor Ridge Aggregates | SELL | 91 | 91 | 2026-12-14 | 309.55 | 28169 | 13.2395 | -91 | 28155.8 | 0 | 0 | 28182.3 |
| 49 | 40417-02 | CLFX | Colfax Trust Bank | BUY | 4288 | 4288 | 2026-12-14 | 36.23 | 155354 | 76.1236 | 4288 | -155430 | 0 | 0 | 155430 |
| 50 | 40417-02 | CLWY | Calloway Semiconductor | SELL | 701 | 701 | 2026-12-14 | 107.11 | 75084.1 | 36.0404 | -701 | 75048.1 | 0 | 0 | 75120.2 |
| 51 | 40417-02 | CPDT | Consolidated Piedmont | BUY | 4105 | 4105 | 2026-12-14 | 41.39 | 169906 | 66.2633 | 4105 | -169972 | 0 | 0 | 169972 |
| 52 | 40417-02 | CRTW | Crestline Towers | BUY | 441 | 441 | 2026-12-14 | 61.56 | 27148 | 14.6599 | 441 | -27162.6 | 0 | 0 | 27162.6 |
| 53 | 40417-02 | CRVN | Corvane | SELL | 1161 | 1161 | 2026-12-14 | 44.24 | 51362.6 | 24.6541 | -1161 | 51338 | 0 | 0 | 51387.3 |
| 54 | 40417-02 | DRFT | Driftwood Games | BUY | 1173 | 1173 | 2026-12-14 | 72.48 | 85019 | 34.8578 | 1173 | -85053.9 | 0 | 0 | 85053.9 |

… (418 more rows in the original file)

**Sheet: Positions**

| Holdings now, at year end and at the end of the program: Recommended |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All accounts together. Weights are of the household including cash. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Cash |   |   |   |   |   |   |   |   | 262304 | 313198 | 118304 | 0.0135 | 0.0164 | 0.0061 |
|   | Household total |   |   |   |   |   |   |   |   | 19,461,729.37 | 19,055,389.04 | 19,306,142.39 | 1 | 1 | 1 |
|   | Largest excess over benchmark, other companies |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticker | Company | Industry | Price (\$) | Benchmark weight | Shares now | Shares at year end | Taxable account, end | Retirement accounts, end | Shares at end | Value now (\$) | Value at year end (\$) | Value at end (\$) | Weight now | Weight at year end | Weight at end |
| ABVL | Abbeville Laboratories | Health Care | 301.69 | 0.0011 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ALDR | Alder Media | Communication Services | 57.84 | 0.0017 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ALGF | Aldersgate Foods | Consumer Staples | 186.69 | 0.0039 | 0 | 471 | 471 | 0 | 471 | 0 | 87931 | 87931 | 0 | 0.0046 | 0.0046 |
| ALNB | Allenby Insurance | Financials | 42.78 | 0.0029 | 2551 | 682 | 682 | 0 | 682 | 109132 | 29176 | 29176 | 0.0056 | 0.0015 | 0.0015 |
| AMBC | Amberley Chemical | Materials | 219.52 | 0.0015 | 124 | 124 | 0 | 124 | 124 | 27220.5 | 27220.5 | 27220.5 | 0.0014 | 0.0014 | 0.0014 |
| AMBM | Ambrose Motor | Consumer Discretionary | 214.69 | 0.0068 | 0 | 459 | 459 | 0 | 459 | 0 | 98542.7 | 98542.7 | 0 | 0.0052 | 0.0051 |
| ARDM | Arden Microdevices | Semis &amp; Hardware | 54.81 | 0.0312 | 2561 | 8717 | 0 | 8717 | 8717 | 140368 | 477779 | 477779 | 0.0072 | 0.0251 | 0.0247 |
| ARYP | Arroyo Petroleum | Energy | 76.23 | 0.0041 | 0 | 867 | 867 | 0 | 867 | 0 | 66091.4 | 66091.4 | 0 | 0.0035 | 0.0034 |
| ASHC | Ashcombe Aerospace | Industrials | 123.82 | 0.0036 | 0 | 610 | 610 | 0 | 610 | 0 | 75530.2 | 75530.2 | 0 | 0.004 | 0.0039 |
| ATRP | Atlantic Ridge Power | Utilities | 424.84 | 0.0019 | 116 | 70 | 70 | 0 | 70 | 49281.4 | 29738.8 | 29738.8 | 0.0025 | 0.0016 | 0.0015 |
| BCBB | Beacon Broadband | Communication Services | 130.09 | 0.0051 | 728 | 728 | 728 | 0 | 728 | 94705.5 | 94705.5 | 94705.5 | 0.0049 | 0.005 | 0.0049 |
| BHMD | Big Horn Midstream | Energy | 121.49 | 0.0081 | 924 | 924 | 924 | 0 | 924 | 112257 | 112257 | 112257 | 0.0058 | 0.0059 | 0.0058 |
| BLDR | Boulder Rail | Industrials | 326.35 | 0.0003 | 180.086 | 128 | 128 | 0 | 128 | 58771.1 | 41772.8 | 41772.8 | 0.003 | 0.0022 | 0.0022 |
| BLRD | Ballard Logistics REIT | Real Estate | 106.83 | 0.0027 | 482 | 482 | 482 | 0 | 482 | 51492.1 | 51492.1 | 51492.1 | 0.0026 | 0.0027 | 0.0027 |
| BLSW | Brightledger Software | Software | 131.98 | 0.0032 | 349 | 0 | 0 | 0 | 0 | 46061 | 0 | 0 | 0.0024 | 0 | 0 |
| BLWB | Bellwether Biotech | Health Care | 106.5 | 0.0035 | 596 | 380 | 380 | 0 | 380 | 63474 | 40470 | 40470 | 0.0033 | 0.0021 | 0.0021 |
| BMSE | Blue Mesa Electric | Utilities | 77.53 | 0.0023 | 671 | 423 | 4301 | 0 | 4301 | 52022.6 | 32795.2 | 333457 | 0.0027 | 0.0017 | 0.0173 |
| BNCF | Bancroft Financial | Financials | 53.48 | 0.0013 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BRAG | Blackmoor Ridge Aggregates | Materials | 309.55 | 0.0014 | 119 | 28 | 0 | 28 | 28 | 36836.4 | 8667.4 | 8667.4 | 0.0019 | 0.0005 | 0.0004 |
| BRNB | Brannock Beverage | Consumer Staples | 103.53 | 0.0012 | 419 | 1047 | 1047 | 0 | 1047 | 43379.1 | 108396 | 108396 | 0.0022 | 0.0057 | 0.0056 |
| BYLS | Bayliss Home Centers | Consumer Discretionary | 86.98 | 0.0007 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CLDB | Coldbrook Dairy | Consumer Staples | 82.71 | 0.002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CLFX | Colfax Trust Bank | Financials | 36.23 | 0.0082 | 0 | 4288 | 0 | 4288 | 4288 | 0 | 155354 | 155354 | 0 | 0.0082 | 0.008 |
| CLWY | Calloway Semiconductor | Semis &amp; Hardware | 107.11 | 0.0059 | 1391 | 690 | 690 | 0 | 690 | 148990 | 73905.9 | 73905.9 | 0.0077 | 0.0039 | 0.0038 |
| CLYB | Clayborn Equipment | Industrials | 174.49 | 0.0106 | 205.237 | 1135.24 | 930 | 205.237 | 1135.24 | 35811.8 | 198088 | 198088 | 0.0018 | 0.0104 | 0.0103 |
| CPDT | Consolidated Piedmont | Utilities | 41.39 | 0.0112 | 2840.8 | 6945.8 | 0 | 6945.8 | 6945.8 | 117581 | 287487 | 287487 | 0.006 | 0.0151 | 0.0149 |
| CPQN | Copper Queen Mining | Materials | 430.48 | 0.0031 | 0 | 123 | 0 | 123 | 123 | 0 | 52949 | 52949 | 0 | 0.0028 | 0.0027 |
| CPRK | Caprock Resources | Energy | 80.2 | 0.0025 | 0 | 948 | 948 | 0 | 948 | 0 | 76029.6 | 76029.6 | 0 | 0.004 | 0.0039 |
| CRCK | Carrick Pharma | Health Care | 241.22 | 0.0009 | 136 | 136 | 136 | 0 | 136 | 32805.9 | 32805.9 | 32805.9 | 0.0017 | 0.0017 | 0.0017 |
| CRRW | Carrow Apparel | Consumer Discretionary | 141.46 | 0.0022 | 440 | 78 | 78 | 0 | 78 | 62242.4 | 11033.9 | 11033.9 | 0.0032 | 0.0006 | 0.0006 |
| CRTW | Crestline Towers | Real Estate | 61.56 | 0.0037 | 0 | 441 | 0 | 441 | 441 | 0 | 27148 | 27148 | 0 | 0.0014 | 0.0014 |
| CRVN | Corvane | Software | 44.24 | 0.0057 | 1792.58 | 631.582 | 0 | 631.582 | 631.582 | 79303.8 | 27941.2 | 27941.2 | 0.0041 | 0.0015 | 0.0014 |
| CSTW | Castellan Wireless | Communication Services | 28.3 | 0.0016 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DFEN | Delta Fork Energy | Energy | 115.14 | 0.0321 | 2561.09 | 5748.09 | 5246 | 502.094 | 5748.09 | 294884 | 661836 | 661836 | 0.0152 | 0.0347 | 0.0343 |
| DLMT | Delmont Hotels | Consumer Discretionary | 43.07 | 0.0002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DNFD | Danforth Devices | Health Care | 70.82 | 0.0004 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DNLV | Dunleavy Packaging | Materials | 178.21 | 0.0175 | 1026 | 1735 | 1293 | 442 | 1735 | 182843 | 309194 | 309194 | 0.0094 | 0.0162 | 0.016 |
| DNMT | Dunmore Tobacco | Consumer Staples | 76.34 | 0.0099 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DPRW | Deep River Water | Utilities | 100.75 | 0.0052 | 1571 | 1571 | 0 | 800 | 800 | 158278 | 158278 | 80600 | 0.0081 | 0.0083 | 0.0042 |
| DRFT | Driftwood Games | Communication Services | 72.48 | 0.0108 | 0 | 1173 | 0 | 1173 | 1173 | 0 | 85019 | 85019 | 0 | 0.0045 | 0.0044 |
| DRMD | Drummond Capital Markets | Financials | 92.68 | 0.0035 | 611 | 611 | 611 | 0 | 611 | 56627.5 | 56627.5 | 56627.5 | 0.0029 | 0.003 | 0.0029 |
| DRST | Dorset Freight | Industrials | 130.59 | 0.0012 | 152 | 152 | 152 | 0 | 152 | 19849.7 | 19849.7 | 19849.7 | 0.001 | 0.001 | 0.001 |
| ELDG | Eldridge Life | Financials | 30.17 | 0.0053 | 3704 | 3704 | 0 | 3704 | 3704 | 111750 | 111750 | 111750 | 0.0057 | 0.0059 | 0.0058 |
| ELRY | Ellery Health Plans | Health Care | 46.31 | 0.0201 | 3079 | 7409 | 3079 | 4330 | 7409 | 142588 | 343111 | 343111 | 0.0073 | 0.018 | 0.0178 |
| ELSN | Elsinore Brands | Consumer Staples | 131.23 | 0.0016 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| EMAP | Emerson Apartments | Real Estate | 227.21 | 0.0056 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| EPRF | Eagle Pass Refining | Energy | 122.65 | 0.0061 | 0 | 1054 | 1054 | 0 | 1054 | 0 | 129273 | 129273 | 0 | 0.0068 | 0.0067 |
| ESTL | Eastlake Online | Consumer Discretionary | 96.87 | 0.037 | 3544 | 7104 | 5653 | 1451 | 7104 | 343307 | 688164 | 688164 | 0.0176 | 0.0361 | 0.0356 |
| EVGS | Evergood Streaming | Communication Services | 194.18 | 0.0055 | 423 | 423 | 423 | 0 | 423 | 82138.1 | 82138.1 | 82138.1 | 0.0042 | 0.0043 | 0.0043 |
| EVRD | Everard Engines | Industrials | 45.35 | 0.009 | 0 | 2968 | 2968 | 0 | 2968 | 0 | 134599 | 134599 | 0 | 0.0071 | 0.007 |
| FLBK | Fullbrook Surgical | Health Care | 36.2 | 0.0109 | 8972 | 6057 | 5131 | 926 | 6057 | 324786 | 219263 | 219263 | 0.0167 | 0.0115 | 0.0114 |
| FLLN | Fallon Waste | Industrials | 177.42 | 0.0026 | 290 | 290 | 290 | 0 | 290 | 51451.8 | 51451.8 | 51451.8 | 0.0026 | 0.0027 | 0.0027 |
| FNWK | Fenwick Devices | Semis &amp; Hardware | 232.28 | 0.0038 | 669 | 444 | 444 | 0 | 444 | 155395 | 103132 | 103132 | 0.008 | 0.0054 | 0.0053 |
| FPLS | First Palouse Bancorp | Financials | 64.68 | 0.0052 | 430.433 | 1065.43 | 0 | 1065.43 | 1065.43 | 27840.4 | 68912.2 | 68912.2 | 0.0014 | 0.0036 | 0.0036 |

… (146 more rows and more columns in the original file)

**Sheet: Risk**

| Active risk against the benchmark |   |   |   |   |   |
|---|---|---|---|---|---|
| Forecast, annualized, from the factor covariance and specific risks on the input sheets. |   |   |   |   |   |
| Factor | Industry or style | Exposure now | Exposure at year end | Exposure at end | Covariance times exposure, end |
| MARKET | MARKET | -0.0135 | -0.0164 | -0.0061 | 0.3371 |
| IND\_Software | Software | 0.4035 | 0.0609 | 0.0372 | 2.7218 |
| IND\_Semis &amp; Hardware | Semis &amp; Hardware | -0.0364 | -0.0098 | -0.0113 | -0.1748 |
| IND\_Communication Services | Communication Services | -0.0522 | -0.0082 | -0.0064 | -0.5345 |
| IND\_Consumer Discretionary | Consumer Discretionary | -0.0483 | -0.0185 | -0.0196 | -0.8893 |
| IND\_Consumer Staples | Consumer Staples | -0.0277 | -0.0018 | -0.0023 | -0.2698 |
| IND\_Health Care | Health Care | -0.0198 | -0.0058 | -0.0067 | -0.6807 |
| IND\_Financials | Financials | -0.0837 | 0.0023 | 0.0077 | 0.4893 |
| IND\_Industrials | Industrials | -0.0376 | -0.0202 | -0.0108 | -0.5386 |
| IND\_Energy | Energy | -0.0403 | 0.0017 | 0.0008 | -0.2954 |
| IND\_Utilities | Utilities | -0.0138 | -0.0107 | 0.0128 | 1.7002 |
| IND\_Materials | Materials | -0.0191 | -0.0041 | -0.0045 | -0.4554 |
| IND\_Real Estate | Real Estate | -0.0381 | -0.0022 | -0.0029 | -0.505 |
| BETA | BETA | 1.032 | 0.1552 | 0.0406 | 0.9025 |
| SIZE | SIZE | -0.8137 | -0.1278 | -0.1234 | -0.3604 |
| VALUE | VALUE | -0.8328 | -0.088 | -0.0036 | -0.8048 |
| MOMENTUM | MOMENTUM | -0.622 | -0.0838 | -0.0308 | -0.8449 |
| GROWTH | GROWTH | 1.1096 | 0.157 | 0.0388 | 1.0573 |
| QUALITY | QUALITY | 0.338 | 0.0223 | -0.0035 | -0.0044 |
| Factor variance (percent squared) |   | 124.31 | 2.2494 | 0.3129 |   |
| Specific variance (percent squared) |   | 225.49 | 13.7681 | 8.6696 |   |
| Active variance (percent squared) |   | 349.8 | 16.0175 | 8.9825 |   |
| Active risk |   | 0.187 | 0.04 | 0.03 |   |
| Concentrated stock, specific risk on its own |   | 0.1491 | 0.0363 | 0.0284 |   |
| Active weight is household weight less benchmark weight. Cash has no exposure and no specific risk. Forecasts make no allowance for a scheduled earnings release. |   |   |   |   |   |

**Sheet: Tax**

| Tax on gains: Recommended |   |   |   |   |   |
|---|---|---|---|---|---|
| Federal tax nets short-term and long-term results. Washington starts from net long-term gain alone, so short-term losses do not reduce it and short-term gains are not taxed. |   |   |   |   |   |
|   | 2026 | 2027 | Both years | No program, year 1 | No program, year 2 |
| Short-term |   |   |   |   |   |
| Realized so far this year | -22380 | 0 |   | -22380 | 0 |
| From outside these accounts | 64200 | 0 |   | 64200 | 0 |
| Loss carried in | -412600 | 0 |   | -412600 | -160940 |
| This program | 244258 | 0 |   | 0 | 0 |
| Net short-term | -126522 | 0 |   | -370780 | -160940 |
| Long-term |   |   |   |   |   |
| Realized so far this year | 168540 | 0 |   | 168540 | 0 |
| From outside these accounts | 41300 | 0 |   | 41300 | 0 |
| This program | 1,279,887.75 | 285104 |   | 0 | 0 |
| Net long-term, before losses carried in | 1,489,727.75 | 285104 |   | 209840 | 0 |
| Loss carried in | 0 | 0 |   | 0 | 0 |
| Federal |   |   |   |   |   |
| Net gain taxed at the short-term rate | 0 | 0 |   | 0 | 0 |
| Net gain taxed at the long-term rate | 1,363,205.72 | 285104 |   | 0 | 0 |
| Short-term loss carried out | 0 | 0 |   | 160940 | 160940 |
| Long-term loss carried out | 0 | 0 |   | 0 | 0 |
| Federal tax | 324443 | 67854.8 | 392298 | 0 | 0 |
| Washington |   |   |   |   |   |
| Net long-term gain | 1,489,727.75 | 285104 |   | 209840 | 0 |
| Standard deduction used | 285000 | 285000 |   | 209840 | 0 |
| Taxed in the first band | 1000000 | 104.09 |   | 0 | 0 |
| Taxed above the first band | 204728 | 0 |   | 0 | 0 |
| Washington tax | 90268 | 7.2863 | 90275.3 | 0 | 0 |
| Total |   |   |   |   |   |
| Federal and Washington tax | 414711 | 67862.1 | 482573 | 0 | 0 |
| Of which due to the program | 414711 | 67862.1 | 482573 |   |   |
| Tax on the next dollar of gain |   |   |   |   |   |
| Short-term | 0.238 | 0.408 |   |   |   |
| Long-term | 0.337 | 0.308 |   |   |   |
| Follows Mr. Watson's letter: no federal deduction for the Washington tax, no \$3,000 allowance, no alternative minimum tax, and no Washington charitable deduction. |   |   |   |   |   |
| Trading costs are shown separately and are not deducted from the gains, which overstates the tax slightly. |   |   |   |   |   |

**Sheet: Calc\_Lots**

| Lot calculations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row for each row of Sell plan. Nothing to enter here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Ticker | Sold, year 1 | Sold, year 2 | Date, year 1 | Date, year 2 | Term 1 | Term 2 | Gain 1 | Gain 2 | Replacement shares 1 | Shares sold at a loss 1 | Loss disallowed 1 | Replacement shares 2 | Shares sold at a loss 2 | Loss disallowed 2 |
| L100331 | TLMI | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L100449 | TLMI | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L100604 | TLMI | 0 | 1287 | 2026-12-14 | 2027-02-09 | L | L | 0 | 219627 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L100995 | TLMI | 2647 | 653 | 2026-12-14 | 2027-02-09 | L | L | 394932 | 97427.6 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L101362 | TLMI | 3000 | 0 | 2026-12-14 | 2027-02-09 | L | L | 400500 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L101926 | TLMI | 2700 | 0 | 2026-12-14 | 2027-02-09 | L | L | 313200 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L102184 | TLMI | 440 | 0 | 2026-12-14 | 2027-02-09 | L | L | 26884 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L102348 | TLMI | 440 | 0 | 2026-12-14 | 2027-02-09 | L | L | 19448 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L102469 | TLMI | 440 | 0 | 2026-12-14 | 2027-02-09 | L | L | 10912 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L102518 | TLMI | 440 | 0 | 2026-12-14 | 2027-02-09 | L | L | 16500 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L102633 | TLMI | 465 | 0 | 2026-12-14 | 2027-02-09 | L | L | 37665 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L102805 | TLMI | 465 | 0 | 2026-12-14 | 2027-02-09 | L | L | 50080.5 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L102905 | TLMI | 465 | 0 | 2026-12-14 | 2027-02-09 | L | L | 46593 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L102971 | TLMI | 465 | 0 | 2026-12-14 | 2027-02-09 | L | L | 52963.5 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L103019 | TLMI | 480 | 0 | 2026-12-14 | 2027-02-09 | L | L | 43488 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L103041 | TLMI | 480 | 0 | 2026-12-14 | 2027-02-09 | L | L | 35568 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L103103 | TLMI | 480 | 0 | 2026-12-14 | 2027-02-09 | L | L | 27744 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L103187 | TLMI | 480 | 0 | 2026-12-14 | 2027-02-09 | L | L | 24240 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L103257 | TLMI | 610 | 0 | 2026-12-14 | 2027-02-09 | L | L | 4087 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L103280 | TLMI | 610 | 0 | 2026-12-14 | 2027-02-09 | L | L | -5490 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L103347 | TLMI | 610 | 0 | 2026-12-14 | 2027-02-09 | L | L | -16165 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L103398 | TLMI | 610 | 0 | 2026-12-14 | 2027-02-09 | L | L | -24522 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L103661 | TLMI | 885 | 0 | 2026-12-14 | 2027-02-09 | L | L | -43276.5 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L103951 | TLMI | 885 | 0 | 2026-12-14 | 2027-02-09 | L | L | -31329 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L104141 | TLMI | 885 | 0 | 2026-12-14 | 2027-02-09 | L | L | -18673.5 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L104401 | TLMI | 885 | 0 | 2026-12-14 | 2027-02-09 | L | L | 23187 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L104460 | TLMI | 3600 | 0 | 2026-12-14 | 2027-02-09 | S | L | 194760 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L104519 | TLMI | 1184 | 0 | 2026-12-14 | 2027-02-09 | S | S | 47952 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L104645 | TLMI | 1184 | 0 | 2026-12-14 | 2027-02-09 | S | S | 16339.2 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L104904 | TLMI | 1184 | 0 | 2026-12-14 | 2027-02-09 | S | S | 7222.4 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L104976 | TLMI | 1184 | 0 | 2026-12-14 | 2027-02-09 | S | S | -5683.2 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| VEST-20270222 | TLMI | 0 | 1184 | 2026-12-14 | 2027-02-23 | S | S | 0 | 0 | 0 | 5669 | 0 | 0 | 0 | 0 |
| L102353 | ALNB | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L102488 | ALNB | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L102570 | ALNB | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L100334 | ATRP | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 46 | 0 | 0 | 0 | 0 |
| L100395 | ATRP | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 46 | 0 | 0 | 0 | 0 |
| L100425 | ATRP | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 46 | 0 | 0 | 0 | 0 |
| L103286 | ATRP | 15 | 0 | 2026-12-14 | 2027-02-09 | L | L | -3321.75 | 0 | 0 | 46 | 0 | 0 | 0 | 0 |
| L104525 | ATRP | 31 | 0 | 2026-12-14 | 2027-02-09 | S | S | -2882.07 | 0 | 0 | 46 | 0 | 0 | 0 | 0 |
| L101059 | BCBB | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L101200 | BCBB | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L101227 | BCBB | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L101830 | BCBB | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L103104 | BCBB | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L103654 | BHMD | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L103975 | BHMD | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L104853 | BHMD | 0 | 0 | 2026-12-14 | 2027-02-09 | S | S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L102352 | BLDR | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L103423 | BLDR | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L104276 | BLDR | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L103368 | BLRD | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L104194 | BLRD | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L104817 | BLRD | 0 | 0 | 2026-12-14 | 2027-02-09 | S | S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L100686 | BLWB | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L100979 | BLWB | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L101719 | BLWB | 0 | 0 | 2026-12-14 | 2027-02-09 | L | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (543 more rows and more columns in the original file)

**Sheet: Checks**

| Checks |   |   |   |   |
|---|---|---|---|---|
| Every line should read OK before orders are raised. The last line is a decision for the clients, not an error. |   |   |   |   |
| Lines to look at |   | 1 |   |   |
| Lots changed on Sell plan |   | 0 |   |   |
| Policy limits at the end |   | OK |   |   |
| Check | Figure | Result | Account | Cash at end (\$) |
| Concentrated stock within its limit at the end | 0.0883 | OK | 40417-01 | 100550 |
| Active risk within its limit at the end | 0.03 | OK | 40417-02 | 15266.2 |
| No other company above its limit, at year end or at the end | 0.0149 | OK | 40417-03 | 2487.28 |
| Cash inside its band, at year end and at the end | 0.0061 | OK |   | 0 |
| Every account keeps its least cash at the end (number short) | 0 | OK |   | 0 |
| No lot oversold (number) | 0 | OK |   | 0 |
| Nothing sold before it vests (shares) | 0 | OK |   |   |
| Concentrated stock sold inside the two windows (sales outside) | 0 | OK |   |   |
| Gift comes from a lot held more than one year (days held) | 4226 | OK |   |   |
| Loss disallowed as wash sales (\$); \$500 or less passes | 129.09 | OK |   |   |
| No purchase of an excluded stock (number) | 0 | OK |   |   |
| No order below the smallest size, retirement and purchases (number) | 0 | OK |   |   |
| Every holding is a benchmark constituent (number not found) | 0 | OK |   |   |
| Benchmark weights add to 100 | 100 | OK |   |   |
| Factor covariance is symmetric (largest difference) | 0 | OK |   |   |
| Holdings add back: shares now less sold, given and traded equal shares at end | 0 | OK |   |   |
| With no changes, total tax equals the stored solve (difference, \$) | 0 | OK |   |   |
| Tax within the amount set aside (over by, \$) | 132573 | LOOK |   |   |

**Sheet: In\_Household**

| Household, limits, dates and tax figures |   |   |
|---|---|---|
| Input. Blue on cream is an entry; everything else in the workbook is calculated. |   |   |
| Household |   |   |
| Household name | Walker–Taylor household (relationship 40417) |   |
| Closing prices as of | 2026-12-08 | Custody statement |
| Concentrated stock (ticker) | TLMI | Tolmie Systems, Inc. |
| Dates |   |   |
| First sale date | 2026-12-14 | Program start. Pre-cleared for December 14 to 18 |
| First window closes | 2026-12-18 | Tolmie letter, section 2 |
| Second sale date | 2027-02-09 | Window expected to open. New pre-clearance needed |
| Second window closes | 2027-03-19 | Tolmie letter, section 2. Expected |
| Sale date for shares vesting in the second window | 2027-02-23 | Vest is February 22; one day allowed for delivery |
| Limits in force from | 2027-03-31 | Policy schedule, section 4 |
| Policy limits |   |   |
| Concentrated stock, most | 0.1 | Policy schedule, section 4 |
| Active risk, most | 0.03 | Policy schedule, section 4 |
| Any other company, most above benchmark weight | 0.02 | Policy schedule, section 4. Percentage points. In force now |
| Cash, least | 0.005 | Policy schedule, section 4. In force now |
| Cash, most | 0.02 | Policy schedule, section 4. In force now |
| Smallest order, unless it closes a position (\$) | 2500 | Policy schedule, section 6 |
| Tax |   |   |
| Tax the clients have set aside (\$) | 350000 | Ms. Walker, December 7. Federal and Washington, both years |
| Federal rate, net short-term gain | 0.37 | Watson letter |
| Federal rate, net long-term gain | 0.2 | Watson letter |
| Net investment income tax | 0.038 | Watson letter |
| State rate, first band | 0.07 | Washington. Long-term gain only |
| State rate, above first band | 0.099 | Washington |
| State first band ends at (\$ above the deduction) | 1000000 | Washington |
| State standard deduction, first year (\$) | 285000 | Watson letter. One per couple |
| State standard deduction, second year (\$) | 285000 | Watson letter |
| Short-term loss carried in (\$, positive) | 412600 | Watson letter. Reduces federal tax only |
| Long-term loss carried in (\$, positive) | 0 | Watson letter. Reduces federal tax only |
| Other short-term gain, first year (\$) | 64200 | Alki Ridge Partners K-1 |
| Other long-term gain, first year (\$) | 41300 | Alki Ridge Partners K-1 |
| Other short-term gain, second year (\$) | 0 | Partnership wound up |
| Other long-term gain, second year (\$) | 0 | Partnership wound up |
| Gift to charity, first year |   |   |
| Amount promised (\$) | 400000 | Donor-advised fund, Elliott Bay Community Foundation |
| Lot given | L100331 | Must be held more than one year |
| Shares given | 1884 | \$400,000 divided by the closing price, rounded up |
| Given as | Shares | Shares or Cash. Cash comes out of the sale proceeds |
| What-if behaviour |   |   |
| Reinvest a change in sale proceeds | Yes | Yes spreads it over the taxable account purchases in proportion. No leaves it in cash |

**Sheet: In\_Accounts**

| Accounts and cash |   |   |   |   |
|---|---|---|---|---|
| Input. One taxable account; up to five retirement accounts. |   |   |   |   |
| Room for 6 rows. Paste from row 6 down with no gaps. |   |   |   |   |
| Account | Registration | Type | Cash and sweep (\$) | Least cash to keep (\$) |
| 40417-01 | Lauren Walker and Caleb Taylor, joint tenants | Taxable | 214306 | 60000 |
| 40417-02 | Caleb Taylor, rollover IRA | Retirement | 41877.5 | 15000 |
| 40417-03 | Lauren Walker, Roth IRA | Retirement | 6120.44 | 2000 |
| Least cash is a working balance for fees and small payments, set by judgment. The policy band for the household is on In\_Household. |   |   |   |   |

**Sheet: In\_Lots**

| Tax lots, taxable account |   |   |   |   |   |
|---|---|---|---|---|---|
| Input. Put an expected share vest here with its future date; leave its cost blank to carry it at the closing price. |   |   |   |   |   |
| Room for 600 rows. Paste from row 6 down with no gaps. |   |   |   |   |   |
| Lot | Ticker | Acquired | How acquired | Shares | Unit cost (\$) |
| L100331 | TLMI | 2015-05-20 | RSU vest | 3600 | 18.35 |
| L100449 | TLMI | 2016-05-20 | RSU vest | 3900 | 24.1 |
| L100604 | TLMI | 2017-05-22 | RSU vest | 3700 | 41.75 |
| L100995 | TLMI | 2018-05-21 | RSU vest | 3300 | 63.2 |
| L101362 | TLMI | 2019-05-20 | RSU vest | 3000 | 78.9 |
| L101926 | TLMI | 2020-05-20 | RSU vest | 2700 | 96.4 |
| L102184 | TLMI | 2021-02-22 | RSU vest | 440 | 151.3 |
| L102348 | TLMI | 2021-05-20 | RSU vest | 440 | 168.2 |
| L102469 | TLMI | 2021-08-20 | RSU vest | 440 | 187.6 |
| L102518 | TLMI | 2021-11-22 | RSU vest | 440 | 174.9 |
| L102633 | TLMI | 2022-02-22 | RSU vest | 465 | 131.4 |
| L102805 | TLMI | 2022-05-20 | RSU vest | 465 | 104.7 |
| L102905 | TLMI | 2022-08-22 | RSU vest | 465 | 112.2 |
| L102971 | TLMI | 2022-11-21 | RSU vest | 465 | 98.5 |
| L103019 | TLMI | 2023-02-21 | RSU vest | 480 | 121.8 |
| L103041 | TLMI | 2023-05-22 | RSU vest | 480 | 138.3 |
| L103103 | TLMI | 2023-08-21 | RSU vest | 480 | 154.6 |
| L103187 | TLMI | 2023-11-20 | RSU vest | 480 | 161.9 |
| L103257 | TLMI | 2024-02-20 | RSU vest | 610 | 205.7 |
| L103280 | TLMI | 2024-05-20 | RSU vest | 610 | 221.4 |
| L103347 | TLMI | 2024-08-20 | RSU vest | 610 | 238.9 |
| L103398 | TLMI | 2024-11-20 | RSU vest | 610 | 252.6 |
| L103661 | TLMI | 2025-02-20 | RSU vest | 885 | 261.3 |
| L103951 | TLMI | 2025-05-20 | RSU vest | 885 | 247.8 |
| L104141 | TLMI | 2025-08-20 | RSU vest | 885 | 233.5 |
| L104401 | TLMI | 2025-11-20 | RSU vest | 885 | 186.2 |
| L104460 | TLMI | 2025-12-15 | RSU vest (retention award) | 3600 | 158.3 |
| L104519 | TLMI | 2026-02-20 | RSU vest | 1184 | 171.9 |
| L104645 | TLMI | 2026-05-20 | RSU vest | 1184 | 198.6 |
| L104904 | TLMI | 2026-08-20 | RSU vest | 1184 | 206.3 |
| L104976 | TLMI | 2026-11-20 | RSU vest | 1184 | 217.2 |
| VEST-20270222 | TLMI | 2027-02-22 | RSU vest, expected (net, estimate) | 1184 |   |
| L102353 | ALNB | 2021-06-01 | Purchase | 124 | 8.83 |
| L102488 | ALNB | 2021-09-16 | Purchase | 372 | 10.35 |
| L102570 | ALNB | 2021-12-22 | Purchase | 186 | 13.74 |
| L100334 | ATRP | 2015-05-26 | Purchase | 15 | 237.31 |
| L100395 | ATRP | 2015-11-25 | Purchase | 30 | 371.19 |
| L100425 | ATRP | 2015-12-02 | Purchase | 25 | 406.14 |
| L103286 | ATRP | 2024-06-10 | Purchase | 15 | 646.29 |
| L104525 | ATRP | 2026-02-23 | Purchase | 31 | 517.81 |
| L101059 | BCBB | 2018-07-05 | Purchase | 234 | 44.72 |
| L101200 | BCBB | 2018-10-30 | Purchase | 141 | 40.62 |
| L101227 | BCBB | 2018-12-19 | Purchase | 65 | 40.08 |
| L101830 | BCBB | 2020-03-23 | Purchase | 197 | 49.5 |
| L103104 | BCBB | 2023-08-22 | Purchase | 91 | 93.62 |
| L103654 | BHMD | 2025-02-07 | Purchase | 182 | 85.41 |
| L103975 | BHMD | 2025-05-23 | Purchase | 496 | 84.16 |
| L104853 | BHMD | 2026-08-13 | Purchase | 246 | 76.8 |
| L102352 | BLDR | 2021-05-27 | Purchase | 48 | 205.43 |
| L103423 | BLDR | 2024-12-19 | Purchase | 44 | 219.33 |
| L104276 | BLDR | 2025-10-10 | Purchase | 36 | 254.27 |
| L103368 | BLRD | 2024-10-08 | Purchase | 176 | 76.81 |
| L104194 | BLRD | 2025-09-12 | Purchase | 124 | 84.24 |
| L104817 | BLRD | 2026-06-29 | Purchase | 182 | 80.84 |
| L100686 | BLWB | 2017-11-30 | Purchase | 161 | 38.67 |
| L100979 | BLWB | 2018-05-16 | Purchase | 42 | 37.98 |

… (544 more rows in the original file)

… (9 more sheets in the original file: In\_Retirement, In\_Recent, In\_Realized, In\_Exclusions, In\_Securities, In\_FactorCov, In\_Scenarios, In\_PlanLots, In\_PlanTrades)

## reduction\_solver.py

[Open the file](output/reduction_solver.py) · Python code, 23 KB

```
"""Employer-stock reduction: solver.

Reads a household from the In_ sheets of the reduction workbook, finds the trades for each plan listed on
In_Scenarios, and writes them back to In_PlanLots and In_PlanTrades. The workbook does not need this script:
it recalculates tax, weights and active risk from whatever shares are on those two sheets.

    python reduction_solver.py <workbook.xlsx> [<output.xlsx>]

Needs numpy, pandas, scipy (HiGHS) and openpyxl. All money in dollars, variances in percent squared.

Method. Linear programme, solved repeatedly. Variables are shares sold from each lot in each year, purchases in the
taxable account on each trade date, and purchases and sales in the retirement accounts. Tax is piecewise linear and
convex. Active variance is a sum of 19 rotated factor terms and one specific term per stock; each squared term is
bounded below by tangent lines that are added until the variance is right to 0.002 percent squared.
Orders too small to raise are then dropped and the rest solved again. The figure printed as 'over bound' is how far the
result can be from the best possible: the bound is the first solve, which allows orders of any size.
"""
import sys, datetime as dt
import numpy as np, pandas as pd, openpyxl
import scipy.sparse as sp
from scipy.optimize import milp, LinearConstraint, Bounds
INF = np.inf
STYLES = ['BETA', 'SIZE', 'VALUE', 'MOMENTUM', 'GROWTH', 'QUALITY']


def table(ws, header_row, ncol):
    out = []
    for r in ws.iter_rows(min_row=header_row + 1, max_col=ncol, values_only=True):
        if r[0] is None or r[0] == '':
            break
        out.append(r)
    return out


def load(path):
    wb = openpyxl.load_workbook(path)
    h = {}
    for nm, dn in wb.defined_names.items():
        sh, ref = dn.attr_text.split('!')
        if ':' in ref:
            continue
        h[nm] = wb[sh.strip("'")][ref.replace('$', '')].value
    d = dict(h=h)
    d['accts'] = pd.DataFrame(table(wb['In_Accounts'], 5, 5), columns=['acct', 'title', 'type', 'cash', 'mincash'])
    d['lots'] = pd.DataFrame(table(wb['In_Lots'], 5, 6), columns=['lot', 'ticker', 'acq', 'source', 'shares', 'cost'])
    d['lots']['acq'] = pd.to_datetime(d['lots'].acq)
    d['ret'] = pd.DataFrame(table(wb['In_Retirement'], 5, 3), columns=['acct', 'ticker', 'shares'])
    d['rec'] = pd.DataFrame(table(wb['In_Recent'], 5, 4), columns=['date', 'acct', 'ticker', 'shares'])
    d['rec']['date'] = pd.to_datetime(d['rec'].date)
    d['real'] = pd.DataFrame(table(wb['In_Realized'], 5, 4), columns=['sold', 'ticker', 'gain', 'term'])
    S = pd.DataFrame(table(wb['In_Securities'], 5, 13), columns=['ticker', 'name', 'industry', 'price', 'bw', 'spec', *STYLES, 'bps']).set_index('ticker')
    d['S'] = S
    ws = wb['In_FactorCov']
    rows = table(ws, 5, 20)
    d['F'] = pd.DataFrame([r[1:] for r in rows], index=[r[0] for r in rows], columns=[c.value for c in ws[5][1:20]]).astype(float)
    d['excl'] = [r[0] for r in table(wb['In_Exclusions'], 5, 1)]
    d['hol'] = {r[0].date() for r in wb['In_Exclusions'].iter_rows(min_row=6, min_col=3, max_col=3, values_only=True) if r[0]}
    sc = table(wb['In_Scenarios'], 5, 9)
    d['scen'] = [dict(zip(['no', 'name', 'goal', 'conc_max', 'ar_max', 'tax_cap', 'defer', 'fill_only', 'note'], r)) for r in sc]
    return wb, d


def build_market(d):
    S, F = d['S'], d['F']
    X = pd.DataFrame(0.0, index=S.index, columns=F.columns)
    X['MARKET'] = 1.0
    for t in S.index:
        X.loc[t, 'IND_' + S.industry[t]] = 1.0
    for f in STYLES:
        X[f] = S[f].astype(float)
    ev, U = np.linalg.eigh(F.values)
    Fr = (X.values @ U) * np.sqrt(np.maximum(ev, 0))
    return X, Fr


def next_trading_day(d0, hol):
    x = d0
    while x.weekday() > 4 or x.date() in hol:
        x += dt.timedelta(days=1)
    return x


def solve(d, sc, order_penalty=25.0, hold_penalty=0.5, ar_margin=0.003, override=None):
    h = dict(d['h']); h.update(override or {})
    S = d['S']; TI = list(S.index); N = len(TI); ix = {t: i for i, t in enumerate(TI)}
    p = S.price.values.astype(float); c = S.bps.values.astype(float) / 1e4; B = S.bw.values.astype(float) / 100; sig = S.spec.values.astype(float)
    X, Fr = build_market(d); conc = h['ConcTicker']
    D1, D2, DV = (pd.Timestamp(h[k]) for k in ('D_First', 'D_Second', 'D_VestSale'))
    L = d['lots'].copy(); L['price'] = L.ticker.map(S.price).astype(float); L['bps'] = L.ticker.map(S.bps).astype(float) / 1e4
    asof = pd.Timestamp(h['AsOf']); L['future'] = L.acq > asof
    L['cost'] = np.where(L.future & L.cost.isna(), L.price, L.cost).astype(float); L['g'] = L.price - L.cost
    gift_cash = h['GiftAmt'] if h['GiftMethod'] == 'Cash' else 0.0
    gift = np.where((L.lot == h['GiftLot']) & (h['GiftMethod'] == 'Shares'), h['GiftShares'] or 0, 0)
    L['avail'] = L.shares - gift; gift_val = float((gift * L.price).sum()) + gift_cash
    taxacct = d['accts'][d['accts'].type == 'Taxable'].iloc[0]; rets = d['accts'][d['accts'].type != 'Taxable']
    # ---- sale dates: a loss must clear purchases of the same stock in the retirement accounts by 31 days
    L['d1'] = D1; L['d2'] = D2; L.loc[L.future, 'd2'] = DV; L['ok1'] = ~L.future
    L['taxgain'] = L.g                                # gain for tax: less any loss disallowed by a small recent purchase
    R = d['rec'][d['rec'].acct != taxacct.acct]
    for t, g in L[(L.g < 0) & ~L.future].groupby('ticker'):
        q = R[(R.ticker == t) & (R.date >= D1 - pd.Timedelta(days=30))]
        if len(q) and q.shares.sum() > 0.02 * g.shares.sum():
            clear = next_trading_day(q.date.max() + pd.Timedelta(days=31), d['hol'])
            if clear.year == D1.year:
                L.loc[g.index, 'd1'] = clear
            else:
                L.loc[g.index, 'ok1'] = False; L.loc[g.index, 'd2'] = clear
        elif len(q): L.loc[g.index, 'taxgain'] = g.g * (1 - q.shares.sum() / g.shares.sum())
    Y1end = pd.Timestamp(D1.year, 12, 31)
    dates = sorted(set(L.d1[L.ok1]) | {D2, DV} | set(L.d2[(L.g < 0) & ~L.future & (L.ticker != conc) & ~L.ok1]))
    # the buy dates after the first are only those with cash to spend
    lb, ub = [], []; rows = []
    def var(l=0.0, u=INF):
        lb.append(l); ub.append(u); return len(lb) - 1
    def con(lo, hi, dd): rows.append((lo, hi, dd))
    s1 = {}; s2 = {}; defer = sc['defer'] != 'None'
    for k, r in L.iterrows():
        u1 = r.avail if r.ok1 else 0
        u2 = r.avail
        if r.ticker == conc and not r.future:
            if not defer: u2 = 0
            if r.g < 0: u2 = 0            # the vest inside the second window would catch these losses
        elif not r.future:
            if r.ok1: u2 = 0              # nothing is gained by holding other stocks' lots to the second year
        s1[k] = var(0, u1); s2[k] = var(0, u2); con(-INF, r.avail, {s1[k]: 1, s2[k]: 1})
    nobuy = set(d['excl']) | {conc}
    buy = {dd: [var(0, 0 if t in nobuy else INF) for t in TI] for dd in dates}
    rs = {}; rb = {}
    held = {a.acct: d['ret'][d['ret'].acct == a.acct].groupby('ticker').shares.sum() for a in rets.itertuples()}
    for a in rets.itertuples():
        rs[a.acct] = [var(0, float(held[a.acct].get(t, 0))) for t in TI]; rb[a.acct] = [var(0, 0 if t in nobuy else INF) for t in TI]
    losses = {}; mo = h['MinOrder']; orders = []          # (variables, dollars per unit, full size if it can close a position, penalised)
    for i, t in enumerate(TI):
        if t not in nobuy:
            for dd in dates: orders.append(([buy[dd][i]], p[i], None, True))
            for a in rb: orders.append(([rb[a][i]], p[i], None, True))
        for a in rs:
            f = float(held[a].get(t, 0))
            if f: orders.append(([rs[a][i]], p[i], f * p[i], True))
    for t, g in L[L.ticker != conc].groupby('ticker'):
        losing = g[(g.g < 0) & ~g.future]
        if len(losing) and float(-(losing.g * losing.shares).sum()) > 1000:
            k = losing.index[0]; when = L.d1[k] if L.ok1[k] else L.d2[k]     # no purchase within 30 days either side of the sale
            barred = [buy[dd][ix[t]] for dd in dates if abs((dd - when).days) <= 30] + ([rb[a][ix[t]] for a in rb] if abs((D1 - when).days) <= 30 else [])
            losses[t] = ([s1[q] for q in losing.index] + [s2[q] for q in losing.index], barred)
        else:
            for k in losing.index: ub[s1[k]] = ub[s2[k]] = 0
        full = float((g.shares * g.price).sum())
        for s in (s1, s2): orders.append(([s[k] for k in g.index], float(g.price.iloc[0]), full, False))
    for t, g in L[~L.future].groupby('ticker'):                          # shares bought in the last 30 days go first
        rec = [k for k in g.index if g.acq[k] >= D1 - pd.Timedelta(days=30)]
        for k in rec:
            for q in g.index[(g.g < 0)]:
                if q != k: con(-INF, 0, {s1[q]: 1 / g.shares[q], s1[k]: -1 / g.shares[k]})
    # ---- cash
    prev = None; jc = {}; nbuy1 = None
    for dd in dates:
        e = {}
        for k in L.index:
            if L.ok1[k] and L.d1[k] == dd: e[s1[k]] = L.price[k] * (1 - L.bps[k])
            if L.d2[k] == dd: e[s2[k]] = e.get(s2[k], 0) + L.price[k] * (1 - L.bps[k])
        for i in range(N): e[buy[dd][i]] = -p[i] * (1 + c[i])
        x = var(float(taxacct.mincash), INF); jc[dd] = x; e[x] = -1
        if prev is None: k0 = -float(taxacct.cash) + gift_cash
        else: e[prev] = 1; k0 = 0
        con(k0, k0, e); prev = x
    rc = {}
    for a in rets.itertuples():
        e = {}
        for i in range(N): e[rs[a.acct][i]] = p[i] * (1 - c[i]); e[rb[a.acct][i]] = -p[i] * (1 + c[i])
        x = var(float(a.mincash) + 300, INF); rc[a.acct] = x; e[x] = -1; con(-float(a.cash), -float(a.cash), e)
    H0 = L[~L.future].groupby('ticker').shares.sum().reindex(TI).fillna(0).values + d['ret'].groupby('ticker').shares.sum().reindex(TI).fillna(0).values
    fut = L[L.future].groupby('ticker').shares.sum().reindex(TI).fillna(0).values
    giftv = pd.Series(gift * 1.0).groupby(L.ticker.values).sum().reindex(TI).fillna(0).values
    T0 = float(H0 @ p + d['accts'].cash.sum()); T1 = T0 - gift_val - 6500; T2 = T1 + float(fut @ p)
    by = {t: list(g.index) for t, g in L.groupby('ticker')}
    W = {}; slack = []
    for fin, T in ((0, T1), (1, T2)):
        W[fin] = []
        for i, t in enumerate(TI):
            e = {}
            for k in by.get(t, []):
                e[s1[k]] = -p[i] / T
                if fin: e[s2[k]] = -p[i] / T
            for dd in dates:
                if fin or dd <= Y1end: e[buy[dd][i]] = p[i] / T
            for a in rs: e[rs[a][i]] = -p[i] / T; e[rb[a][i]] = p[i] / T
            cap = B[i] + h['LimOther'] - 0.0002 if t != conc else (sc['conc_max'] - 0.0001 if fin and sc['conc_max'] else 1)
            x = var(0, min(1, cap))
            if not fin and t != conc:             # at year end the limit may be missed at a price, if a loss has to wait
                ub[x] = 1; y = var(0, INF); slack.append(y); con(-INF, cap, {x: 1, y: -1})
            e[x] = -1; b0 = -((H0[i] - giftv[i] + (fut[i] if fin else 0)) * p[i]) / T
            con(b0, b0, e); W[fin].append(x)
    d1last = max(x for x in dates if x <= Y1end)
    for j in jc.values(): con((h['CashMin'] + 0.001) * T2, INF, {j: 1, **{x: 1 for x in rc.values()}})     # the cash floor holds on every date
    for T, j in ((T1, jc[d1last]), (T2, jc[dates[-1]])):
        con((h['CashMin'] + 0.001) * T, (h['CashMax'] - 0.001) * T, {j: 1, **{x: 1 for x in rc.values()}})
    # ---- tax
    lt = lambda a, s: s > a + pd.DateOffset(years=1)
    E = {1: {'S': {}, 'L': {}}, 2: {'S': {}, 'L': {}}}
    for k, r in L.iterrows():
        E[1]['L' if lt(r.acq, r.d1) else 'S'][s1[k]] = r.taxgain; E[2]['L' if lt(r.acq, r.d2) else 'S'][s2[k]] = r.taxgain
    ytd = d['real'].groupby(d['real'].term.str.upper()).gain.sum() if len(d['real']) else {}
    S0 = -h['CarryST'] + h['Other_ST_Y1'] + ytd.get('SHORT', 0); L0 = -h['CarryLT'] + h['Other_LT_Y1'] + ytd.get('LONG', 0)
    rl = h['r_LT'] + h['r_NIIT']; rx = h['r_ST'] - h['r_LT']; tax = {}
    def ge(v, dd, k): con(k, INF, {v: 1, **{q: -g for q, g in dd.items()}})
    for y, s0, l0, ded in ((1, S0, L0, h['WA_ded_Y1']), (2, h['Other_ST_Y2'], h['Other_LT_Y2'], h['WA_ded_Y2'])):
        f = var(); v = var(); w = var(); q = var(); ge(f, {**E[y]['S'], **E[y]['L']}, s0 + l0); ge(v, E[y]['S'], s0)
        ge(w, E[y]['L'], l0 - ded + (h['CarryLT'] if y == 1 else 0)); con(-h['WA_brk'], INF, {q: 1, w: -1})
        tax.update({f: rl, v: rx, w: h['WA_r1'], q: h['WA_r2'] - h['WA_r1']})
        if y == 2 and sc['fill_only'] == 'Yes': con(-INF, ded - h['Other_LT_Y2'], dict(E[2]['L']))
    cst = {}; late = {}
    for k in L.index: cst[s1[k]] = L.price[k] * L.bps[k]; cst[s2[k]] = L.price[k] * L.bps[k]
    for i in range(N):
        for v in [buy[dd][i] for dd in dates] + [x[a][i] for x in (rs, rb) for a in x]: cst[v] = p[i] * c[i]
        for j, dd in enumerate(dates): late[buy[dd][i]] = 2e-4 * j * p[i]      # a nudge to invest proceeds at once
    if sc['tax_cap']: con(-INF, float(sc['tax_cap']) - 15, tax)
    obj = {}
    scale = 1.0 if sc['goal'] == 'Lowest cost' else 1e-2
    for dd in (tax, cst, late):
        for k, v in dd.items(): obj[k] = obj.get(k, 0) + v * scale
    for y in slack: obj[y] = 5e6 * scale
    for k in L.index[(L.ticker == conc) & ~L.future]: obj[s2[k]] += hold_penalty * scale
    for k in L.index[L.ticker != conc]: obj[s2[k]] += 0.02 * scale
    # ---- active variance
    armax = (sc['ar_max'] * 100 - ar_margin) if sc['ar_max'] else None
    zk = []; tk = []; V = var(0, armax ** 2 if armax else INF)
    for k in range(19):
        z = var(-INF, INF); t = var(0, INF); zk.append(z); tk.append(t); k0 = float(-Fr[:, k] @ B); con(k0, k0, {z: 1, **{W[1][i]: -Fr[i, k] for i in range(N)}})
        for z0 in (-3, -2, -1, -.5, -.2, .2, .5, 1, 2, 3): con(-INF, z0 * z0, {z: 2 * z0, t: -1})
    ta = []
    for i in range(N):
        t = var(0, INF); ta.append(t); s2_ = sig[i] ** 2
        for a0 in (-.02, -.01, -.005, -.002, .002, .005, .01, .02): con(-INF, s2_ * (a0 * a0 + 2 * a0 * B[i]), {W[1][i]: 2 * a0 * s2_, t: -1})
    con(-INF, 0, {**{t: 1 for t in tk + ta}, V: -1})
    if sc['goal'] == 'Lowest active risk': obj[V] = 1e4
    n = len(lb); cv = np.zeros(n)
    for k, v in obj.items(): cv[k] = v
    lo_b, up_b = np.array(lb), np.array(ub)
    def run(extra=None):
        ri, ci, va, lo, hi = [], [], [], [], []
        for m, (a, b, e) in enumerate(rows):
            for k, v in e.items():
                if v: ri.append(m); ci.append(k); va.append(v)
            lo.append(a); hi.append(b)
        r = milp(cv + (extra if extra is not None else 0), constraints=LinearConstraint(sp.csr_matrix((va, (ri, ci)), shape=(len(rows), n)), lo, hi), bounds=Bounds(lo_b, up_b))
        if r.x is None: raise RuntimeError(f"Plan '{sc['name']}': no solution. {r.message}")
        return r
    def cuts(x):
        tot = 0
        for k in range(19):
            z0 = x[zk[k]]; tot += z0 * z0
            if z0 * z0 - x[tk[k]] > 1e-5: con(-INF, z0 * z0, {zk[k]: 2 * z0, tk[k]: -1})
        for i in range(N):
            a0 = x[W[1][i]] - B[i]; s2_ = sig[i] ** 2; tot += s2_ * a0 * a0
            if s2_ * a0 * a0 - x[ta[i]] > 1e-5: con(-INF, s2_ * (a0 * a0 + 2 * a0 * B[i]), {W[1][i]: 2 * a0 * s2_, ta[i]: -1})
        return tot - x[V]
    def settle(extra=None):
        for _ in range(60):
            r = run(extra)
            if cuts(r.x) < 2e-3: break
        return r
    r = settle(); relaxed = float(cv @ r.x)      # losses and repurchases both allowed, any order size: no real set of orders can beat this
    state = {}
    def setloss(t, harvest):                     # a stock is either sold at a loss or open to purchase, never both
        state[t] = harvest; sell, barred = losses[t]
        for v in sell: up_b[v] = ub[v] if harvest else 0
        for v in barred: up_b[v] = 0 if harvest else ub[v]
    for t in losses: setloss(t, True)
    r = settle(); best = float(cv @ r.x)
    for t in losses:
        setloss(t, False)
        try: q = settle(); v = float(cv @ q.x)
        except RuntimeError: v = INF             # some limits can only be met with this loss
        if v < best - 5 * scale: best = v; r = q
        else: setloss(t, True)
    # few, sensible orders: penalise each order by its size in the last pass, then drop what is still too small
    for _ in range(6):
        e = np.zeros(n)
        for vs, pr, full, pen in orders:
            if pen: e[vs[0]] = order_penalty * scale * pr / (max(r.x[vs[0]], 0) * pr + 600)
        r = settle(e)
    for _ in range(12):
        small = []
        for j, (vs, pr, full, pen) in enumerate(orders):
            q = sum(r.x[v] for v in vs) * pr; need = min(mo, full) if full else mo
            if 1e-3 < q < need - 1: small.append((q, j, need))
        if not small: break
        small.sort()
        for q, j, need in small[:max(1, len(small) // 2)]:
            vs, pr, full, pen = orders[j]
            if q > 0.7 * need and len(vs) == 1: lo_b[vs[0]] = min(need / pr + 0.5, up_b[vs[0]])
            else:
                for v in vs: up_b[v] = lo_b[v] if lo_b[v] > 0 else 0
        r = settle()
    x = r.x
    # ---- whole shares
    rd = lambda v: int(np.floor(v + 1e-6))
    PL = pd.DataFrame({'lot': L.lot, 'ticker': L.ticker, 'y1': [int(round(x[s1[k]])) for k in L.index], 'y2': [int(round(x[s2[k]])) for k in L.index],
                       'd1': L.d1, 'd2': L.d2, 'taxgain': L.taxgain})
    TR = []
    for dd in dates:
        for i, t in enumerate(TI):
            q = rd(x[buy[dd][i]])
            if q > 0: TR.append((taxacct.acct, t, 'BUY', q, dd))
    for a in rs:
        for i, t in enumerate(TI):
            f = float(held[a].get(t, 0)); v = x[rs[a][i]]
            if v > 1e-6:
                q = f if f - v < 0.5 else rd(v)
                if q > 0: TR.append((a, t, 'SELL', q, D1))
            q = rd(x[rb[a][i]])
            if q > 0: TR.append((a, t, 'BUY', q, D1))
    TR = pd.DataFrame(TR, columns=['acct', 'ticker', 'action', 'shares', 'date'])
    return dict(lots=PL, trades=TR, relaxed=relaxed, objective=float(cv @ r.x), sc=sc, harvested=state)


def evaluate(d, sol, override=None):
    """Independent arithmetic on the rounded trades (no optimiser quantities)."""
    h = dict(d['h']); h.update(override or {}); S = d['S']; L = d['lots'].copy(); P = S.price.astype(float); c = S.bps / 1e4
    PL = sol['lots']; TR = sol['trades']; asof = pd.Timestamp(h['AsOf']); L['future'] = L.acq > asof
    price = L.ticker.map(P); cost = L.cost.astype(float).where(~(L.future & L.cost.isna()), price); g = price - cost
    gift = np.where((L.lot == h['GiftLot']) & (h['GiftMethod'] == 'Shares'), h['GiftShares'] or 0, 0); gc = h['GiftAmt'] if h['GiftMethod'] == 'Cash' else 0
    t1 = PL.d1 > L.acq + pd.DateOffset(years=1); t2 = PL.d2 > L.acq + pd.DateOffset(years=1)
    y = d['real'].groupby(d['real'].term.str.upper()).gain.sum() if len(d['real']) else {}
    rl = h['r_LT'] + h['r_NIIT']; rx = h['r_ST'] - h['r_LT']; o = {}
    g = PL['taxgain']; s = -h['CarryST'] + h['Other_ST_Y1'] + y.get('SHORT', 0) + (PL.y1 * g)[~t1].sum(); lcf = h['CarryLT']; l = h['Other_LT_Y1'] + y.get('LONG', 0) + (PL.y1 * g)[t1].sum()
    o['ST1'] = s; o['LT1'] = l
    def wa(v, ded): v = max(0, v - ded); return h['WA_r1'] * min(v, h['WA_brk']) + h['WA_r2'] * max(0, v - h['WA_brk'])
    fed = lambda s, l: rl * max(0, s + l) + rx * max(0, min(s, s + l))
    o['fed1'] = fed(s, l - lcf); o['wa1'] = wa(l, h['WA_ded_Y1'])
    s = h['Other_ST_Y2'] + (PL.y2 * g)[~t2].sum(); l = h['Other_LT_Y2'] + (PL.y2 * g)[t2].sum(); o['ST2'] = s; o['LT2'] = l; o['fed2'] = fed(s, l); o['wa2'] = wa(l, h['WA_ded_Y2'])
    o['tax'] = o['fed1'] + o['wa1'] + o['fed2'] + o['wa2']
    o['tcost'] = float(((PL.y1 + PL.y2) * price * L.ticker.map(c)).sum() + (TR.shares * TR.ticker.map(P) * TR.ticker.map(c)).sum())
    X, Fr = build_market(d); B = S.bw.astype(float) / 100; Y1 = pd.Timestamp(pd.Timestamp(h['D_First']).year, 12, 31)
    R = d['ret'].groupby('ticker').shares.sum(); sg = TR.shares * np.where(TR.action == 'BUY', 1, -1)
    def state(n):
        use = L.shares - gift - PL.y1 - (PL.y2 if n == 2 else 0)
        if n == 0: use = L.shares * 1.0
        if n < 2: use = use.where(~L.future, 0)
        H = use.groupby(L.ticker).sum().reindex(S.index).fillna(0) + R.reindex(S.index).fillna(0); cash = d['accts'].cash.sum()
        if n:
            m = (TR.date <= Y1) | (n == 2); H = H + sg[m].groupby(TR.ticker[m]).sum().reindex(S.index).fillna(0); pv = TR.shares * TR.ticker.map(P); cc = TR.ticker.map(c)
            cash += -gc + ((PL.y1 + (PL.y2 if n == 2 else 0)) * price * (1 - L.ticker.map(c))).sum() - (sg * TR.ticker.map(P) + pv * cc)[m].sum()
        T = (H * P).sum() + cash; w = H * P / T; a = (w - B)
        return dict(T=T, conc=w[h['ConcTicker']], cshares=H[h['ConcTicker']], cash=cash / T, cashusd=cash, maxo=a.drop(h['ConcTicker']).max(), ar=float(np.sqrt(((Fr.T @ a.values) ** 2).sum() + ((S.spec * a) ** 2).sum())), w=w, H=H)
    o['st'] = [state(i) for i in range(3)]
    k = L.ticker == h['ConcTicker']; o['conc1'] = int(PL.y1[k].sum()); o['conc2'] = int(PL.y2[k & ~L.future].sum()); o['vest'] = int(PL.y2[L.future].sum())
    return o


def main():
    src = sys.argv[1]; dst = sys.argv[2] if len(sys.argv) > 2 else src
    wb, d = load(src); sols = []
    for sc in d['scen']:
        try: s = solve(d, sc)
        except RuntimeError as x: print(x); sols.append((None, sc)); continue
        e = evaluate(d, s); sols.append((s, e))
        print(f"{sc['name']}: tax ${e['tax']:,.0f}, trading cost ${e['tcost']:,.0f}, {d['h']['ConcTicker']} {e['st'][2]['conc']:.2%}, active risk {e['st'][2]['ar']:.3f}%; over bound {s['objective'] - s['relaxed']:,.0f}; trades {len(s['trades'])}")
    write(wb, d, sols); wb.save(dst)
    print('Written to', dst, '- open and recalculate (F9) before use.')


def write(wb, d, sols):
    first = next(s for s, e in sols if s)
    ws = wb['In_PlanLots']
    for r in ws.iter_rows(min_row=6, max_col=12):
        for c in r: c.value = None
    for i in range(len(d['lots'])):
        r = 6 + i; ws.cell(r, 1, d['lots'].lot[i])
        for j, (s, e) in enumerate(sols):
            if s is None: continue
            ws.cell(r, 4 + 2 * j, int(s['lots'].y1[i])); ws.cell(r, 5 + 2 * j, int(s['lots'].y2[i]))
        ws.cell(r, 2, first['lots'].d1[i].to_pydatetime()).number_format = 'mmm d, yyyy'; ws.cell(r, 3, first['lots'].d2[i].to_pydatetime()).number_format = 'mmm d, yyyy'
    ws = wb['In_PlanTrades']
    for r in ws.iter_rows(min_row=6, max_col=6):
        for c in r: c.value = None
    r = 6
    for s, e in sols:
        if s is None: continue
        for t in s['trades'].itertuples():
            for j, v in enumerate((s['sc']['no'], t.acct, t.ticker, t.action, t.shares, t.date.to_pydatetime()), 1): ws.cell(r, j, v)
            ws.cell(r, 6).number_format = 'mmm d, yyyy'; r += 1
    ws = wb['In_Scenarios']
    for j, (s, e) in enumerate(sols):
        if s is None:
            for k in range(11): ws.cell(16 + k, 2 + j, 'No solution')
            continue
        for k, v in enumerate((e['fed1'], e['wa1'], e['fed2'], e['wa2'], e['tax'], e['tcost'], e['conc2'], e['st'][1]['conc'], e['st'][1]['ar'] / 100, e['st'][2]['conc'], e['st'][2]['ar'] / 100)):
            ws.cell(16 + k, 2 + j, v)
    wb[wb.defined_names['PlanGift'].attr_text.split('!')[0].strip("'")]['B28'] = d['h']['GiftMethod']


if __name__ == '__main__':
    main()
```

## Walker-Taylor\_Memorandum.docx

[Open the file](output/Walker-Taylor_Memorandum.docx) · Word document, 41 KB

**To** Ryan Hughes, Senior Trust Counselor

**From** Soo-ah Greene, Quantitative Strategies

**Copy** Karen Guzman; M. Spencer, for the Trust Investment Committee

**Date** December 11, 2026

**Subject** Walker–Taylor: reducing the Tolmie holding, December 14 to March 31

#### Recommendation

On Monday, December 14, sell 28,203 Tolmie shares and give 1,884 to the donor-advised fund. In February, sell 1,940 more and the 1,184 due to vest on February 22. Tolmie falls from 43.7% of the household to 11.1% on Monday and 8.8% by February 23. Active risk, a forecast of how far the household’s return may stray from the index’s in a year, falls from 18.7% to 3.0%. Both policy limits are then met before March 31. The 8,029 shares kept are the oldest, from 2015 to 2017, which carry the largest gains.

**The estimated tax is \$482,600, which is \$132,600 more than the \$350,000 the clients have set aside.** Trading costs add \$6,900. So they cannot have everything they asked for. Meeting both limits costs about \$476,700 in tax at the very least, and meeting the 10% limit on Tolmie alone would cost \$422,100. I recommend paying the extra tax: reducing this holding is the first purpose of their policy and the first thing Ms. Walker asks for. They need to agree before any order is placed.

The joint account puts the proceeds into 36 index companies on Monday and seven more in February. Those seven are stocks sold at a loss in December, bought back once the thirty-day rule allows. The purchases lean away from software and semiconductors, the stocks most like Tolmie. For the same reason we would sell about \$1.6 million of mostly such stocks in the two retirement accounts and reinvest it elsewhere, which costs no tax.

#### What each course costs

|                                               | **Recommended** | **Least tax** | **All in December** | **\$350,000 cap** |
|-----------------------------------------------|-----------------|---------------|---------------------|-------------------|
| **Federal and Washington tax**                | **\$482,600**   | **\$476,700** | **\$522,300**       | **\$350,000**     |
| on 2026 gains                                 | \$414,700       | \$345,700     | \$522,300           | \$282,100         |
| on 2027 gains                                 | \$67,900        | \$131,000     | –                   | \$67,800          |
| Trading cost                                  | \$6,900         | \$6,900       | \$6,900             | \$7,100           |
| Shares held back for February                 | 1,940           | 3,314         | –                   | 2,713             |
| Tolmie during the February 4 earnings release | 11.1%           | 12.6%         | 8.9%                | 14.8%             |
| Tolmie at March 31 (limit 10.0%)              | 8.8%            | 8.8%          | 8.8%                | 11.7%             |
| Active risk at March 31 (limit 3.0%)          | 3.0%            | 3.0%          | 3.0%                | 4.0%              |
| Policy limits                                 | Both met        | Both met      | Both met            | Both missed       |

All figures use December 8 closing prices. Tax on 2026 gains is due in April 2027 and tax on 2027 gains in April 2028. Mr. Watson should say whether an estimated payment is needed in January. The workbook can show any of these four courses, and any lot in them can be changed.

#### What the clients must decide

**1. Will they pay more than \$350,000?** If not, Tolmie ends at 11.7% and active risk at 4.0%, and you would need to ask the Committee for an exception to both limits, for up to twelve months. Finishing the job in early 2028 would then cost about \$107,000 more. The exception would save only about \$26,000 in the end, and they would hold some 2,600 more shares, worth \$546,000, for another year. If the difficulty is the size of April’s bill and not the total, the “Least tax” course brings the 2026 part down to \$345,700.

**2. Will they give shares, not cash?** Ms. Walker expects us to wire \$400,000 from the sales. That would add about \$108,000 to the tax, because we would have to sell the shares she could have given. The shares come from the 2015 lot, which cost \$18.35 each. Company rules treat a gift like a sale, so the shares must reach the fund by Friday, December 18, and its gift desk needs about two days. The value is set on the day of receipt and may differ slightly from \$400,000.

**3. Will they hold 1,940 shares through the February earnings release?** Ms. Walker asked what waiting saves. On these shares it saves **\$39,700**, mainly because Washington allows a fresh \$285,000 deduction in 2027. A one-fifth fall, like October 2025, would cost \$82,400 on them before tax relief; waiting loses money only if the price falls more than about 13%. Holding a further 1,374 shares would save just \$5,800 more, and a 3% fall would erase that, so I do not recommend it. Under the recommendation they go into the release with 9,969 shares. A one-fifth fall would cost \$423,000, against \$1.7 million on today’s holding.

#### What was given up

- **The \$350,000 ceiling**, for the reasons above, and **\$5,800 of tax saving**, to keep fewer shares through February.

- **The last part of the 10% allowance.** The active-risk limit binds first. At 10%, Tolmie’s own share-price risk alone puts active risk above 3%, whatever else is held. Going from 10% to 8.8% accounts for about \$60,000 of the tax. The Committee may wish to know that the two limits do not fit together for this household.

- **A margin for price moves.** The plan stops almost exactly at 3.0%, because each further step costs tax. If Tolmie rises 10% by February, we would need to sell about 660 more shares.

#### Trades that may look wrong but are deliberate

- **The 2025 retention award (3,600 shares) is sold on Monday, two days before its gain becomes long-term.** Last year’s unused loss covers the short-term gain, and Washington does not tax short-term gains. Selling on Wednesday instead would cost \$19,300 more. The last day is Tuesday, December 15.

- **Hawthorn Reinsurance waits until December 28 and Deep River Water until January 4.** Mr. Taylor’s IRA bought both within the past three weeks. Selling them in the joint account sooner would disallow \$64,000 of losses.

- **The November 20 Tolmie shares are all sold on the same day as the older Tolmie lots standing at a loss,** so that no recent purchase is left to disallow those losses.

#### What has to happen

| **When**                             | **What**                                                                                                                                                                                                                                  | **Who**                 |
|--------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|
| Monday, December 14, after your call | Record the clients’ three answers. Then call the gift desk and instruct the share transfer. Release the trade list.                                                                                                                       | You; Ms. Ortega         |
| From Monday                          | Turn off dividend reinvestment in the Roth IRA. No purchases in any account, including accounts held elsewhere, of ATRP, BMSE, CRRW, FRMP, GBGS, INMB, IRBT, KSPH or TRPW until January 14; HWTN until January 28; DPRW until February 4. | You; the clients        |
| Late January                         | Request new pre-clearance for the February window.                                                                                                                                                                                        | Ms. Walker              |
| February 8                           | Reset the February trades to current prices.                                                                                                                                                                                              | Quantitative Strategies |
| February 9 and 23                    | Sell the shares held back, then the newly vested shares.                                                                                                                                                                                  | Ms. Ortega              |

#### Risks for the Committee

- **February may not open.** The window dates are only expected, and approval is needed again. If nothing can be sold, Tolmie stands at 12.3% and active risk at 4.5% on March 31, and an exception would be needed. I suggest having the request ready.

- **The May 20 vest undoes part of this.** If those 1,184 shares are kept, Tolmie returns to 10.0% and active risk to 3.4%. Vested shares sold at once have almost no gain to tax. I suggest agreeing now to sell each vest as soon as a window allows.

- **Estimates.** The risk model makes no allowance for earnings releases. Trading costs assume each order is under 1% of daily volume; Ms. Ortega should confirm that for Monday’s \$6.0 million Tolmie sale. Mr. Watson should confirm two readings on which the tax rests: that short-term losses do not reduce the Washington tax, and that the same-day sale of the November 20 shares preserves the older losses.

## Walker-Taylor\_Trade\_List.csv

[Open the file](output/Walker-Taylor_Trade_List.csv) · CSV table, 7 KB

| Account | Lot | Ticker | Action | Shares | Trade date | Note |
|---|---|---|---|---|---|---|
| 40417-01 | L100331 | TLMI | GIFT | 1884 | 12/14/2026 | In-kind transfer to the donor-advised fund, Elliott Bay Community Foundation. Must be delivered by December 18. Not a sale. |
| 40417-01 | L100995 | TLMI | SELL | 2647 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L101362 | TLMI | SELL | 3000 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L101926 | TLMI | SELL | 2700 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L102184 | TLMI | SELL | 440 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L102348 | TLMI | SELL | 440 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L102469 | TLMI | SELL | 440 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L102518 | TLMI | SELL | 440 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L102633 | TLMI | SELL | 465 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L102805 | TLMI | SELL | 465 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L102905 | TLMI | SELL | 465 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L102971 | TLMI | SELL | 465 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L103019 | TLMI | SELL | 480 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L103041 | TLMI | SELL | 480 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L103103 | TLMI | SELL | 480 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L103187 | TLMI | SELL | 480 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L103257 | TLMI | SELL | 610 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L103280 | TLMI | SELL | 610 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L103347 | TLMI | SELL | 610 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L103398 | TLMI | SELL | 610 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L103661 | TLMI | SELL | 885 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L103951 | TLMI | SELL | 885 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L104141 | TLMI | SELL | 885 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L104401 | TLMI | SELL | 885 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L104460 | TLMI | SELL | 3600 | 12/14/2026 | Must be sold by December 15. From December 16 the gain is long-term and Washington tax rises by about \$19,300. |
| 40417-01 | L104519 | TLMI | SELL | 1184 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L104645 | TLMI | SELL | 1184 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L104904 | TLMI | SELL | 1184 | 12/14/2026 | Sell on December 14. |
| 40417-01 | L104976 | TLMI | SELL | 1184 | 12/14/2026 | Sell all of this lot on the same day as the TLMI loss lots. |
| 40417-01 | L103286 | ATRP | SELL | 15 | 12/14/2026 |   |
| 40417-01 | L104525 | ATRP | SELL | 31 | 12/14/2026 |   |
| 40417-01 | L104068 | BMSE | SELL | 248 | 12/14/2026 |   |
| 40417-01 | L103372 | CRRW | SELL | 192 | 12/14/2026 |   |
| 40417-01 | L104005 | CRRW | SELL | 46 | 12/14/2026 |   |
| 40417-01 | L104560 | CRRW | SELL | 124 | 12/14/2026 |   |
| 40417-01 | L103235 | FRMP | SELL | 201 | 12/14/2026 |   |
| 40417-01 | L104217 | GBGS | SELL | 98 | 12/14/2026 |   |
| 40417-01 | L104735 | GBGS | SELL | 102 | 12/14/2026 |   |
| 40417-01 | L104215 | INMB | SELL | 435 | 12/14/2026 |   |
| 40417-01 | L103332 | IRBT | SELL | 487 | 12/14/2026 |   |
| 40417-01 | L103687 | IRBT | SELL | 994 | 12/14/2026 |   |
| 40417-01 | L103413 | KSPH | SELL | 269 | 12/14/2026 |   |
| 40417-01 | L104848 | KSPH | SELL | 212 | 12/14/2026 |   |
| 40417-01 | L104986 | KSPH | SELL | 95 | 12/14/2026 |   |
| 40417-01 | L103818 | TRPW | SELL | 143 | 12/14/2026 |   |
| 40417-01 | L104885 | TRPW | SELL | 647 | 12/14/2026 |   |
| 40417-01 |   | ALGF | BUY | 471 | 12/14/2026 |   |
| 40417-01 |   | AMBM | BUY | 459 | 12/14/2026 |   |
| 40417-01 |   | ARYP | BUY | 867 | 12/14/2026 |   |
| 40417-01 |   | ASHC | BUY | 610 | 12/14/2026 |   |
| 40417-01 |   | BRNB | BUY | 628 | 12/14/2026 |   |
| 40417-01 |   | CLYB | BUY | 930 | 12/14/2026 |   |
| 40417-01 |   | CPRK | BUY | 948 | 12/14/2026 |   |
| 40417-01 |   | DFEN | BUY | 3187 | 12/14/2026 |   |
| 40417-01 |   | DNLV | BUY | 709 | 12/14/2026 |   |
| 40417-01 |   | EPRF | BUY | 1054 | 12/14/2026 |   |
| 40417-01 |   | ESTL | BUY | 3560 | 12/14/2026 |   |
| 40417-01 |   | EVRD | BUY | 2968 | 12/14/2026 |   |
| 40417-01 |   | FRHP | BUY | 339 | 12/14/2026 |   |

… (79 more rows in the original file)
