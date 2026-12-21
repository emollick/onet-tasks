# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TRC\_Portfolio\_Review\_Workbook.xlsx

[Open the file](output/TRC_Portfolio_Review_Workbook.xlsx) · Excel workbook, 384 KB

**Sheet: Answers**

| Twin Rivers Counties Risk Pool: portfolio review, July 2026 |   |   |   |
|---|---|---|---|
| Numbers behind the memo to the trustees. Figures are live links, except the two 12-month returns and the \$9 million, which are copied from the source files. Change the blue cells on "Assumptions" (and the sell flags on "Cash sources") and this page updates. |   |   |   |
| Question | Answer | Draft or statement | How it was worked out |
| 1. INVESTMENT INCOME |   |   |   |
| FY2027 investment income, line 4100 (\$) | 5076400 | 6611900 | Holding by holding: coupons as earned, premium written off when bonds are called, fee deducted. Sheets Income, Cash, Budget. |
| of which Gauley is paying in IOUs, not cash (\$) | 248629 |   | Private note PPN-0440, 9.25% in-kind option |
| FY2028 investment income (\$) | 5150700 |   | Same method, market forward rates, no second credit |
| Expected yield before fees (%) | 4.2 | 4.9648 | Sheet Yield |
| Operating result FY2027 before any credit (\$) | -973600 | 561900 | Sheet Budget |
| 2. STEADINESS |   |   |   |
| Private notes at market spreads, less statement value (\$) | -659746 | 0 | Sheet Private notes |
| Volatility, 18 months (%) | 1.7884 | 1.4814 | Sheet Steadiness |
| Return, last 12 months (%): portfolio against benchmark | 4.67 | 4.69 | Q2 report, before fees. Second figure is the benchmark. |
| Share of portfolio coming back within two years | 0.3467 |   | Maturities, calls and paydowns, without the recommended sales |
| 3. TREASURIES INTO MUNICIPALS |   |   |   |
| Income change a year from moving \$6 million (\$) | -51600 |   | Sheet Swap idea |
| Treasuries and agencies after the move (floor 20%) | 0.1992 | 0.2447 | Second figure is today |
| 4. PREMIUM CREDIT |   |   |   |
| Largest credit that passes the test on October 1 (\$) | 3,954,584.47 | 9,225,807.11 | Sheet Surplus test |
| Recommended credit (\$) | 2500000 | 9000000 | Leaves a margin for claims and credit surprises |
| Margin left after it (\$) | 1,454,584.47 |   | Enough to absorb any one of: Gauley failing, claims 1% higher, or the actuary using a yield 0.25 lower |
| Net position as % of discounted claims after it | 0.467 | 0.5613 | 45% needed |
| Sales to fund it and pass the liquidity test (\$) | 6,728,647.22 |   | Sheet Cash sources |
| Net loss on those sales (\$) | -90746.8 |   | Limit without a vote is on Cash sources |
| Liquid assets against policy 2.4 at June 30 (\$ above / below) | -311110 |   | Already below today |
| Liquid assets after the October 1 payment (\$ above / below) | 2,617,090.02 | -4,111,557.20 | Second figure is without the sales |
| Sheet guide |   |   |   |
| Assumptions | Every input. Start here to change anything. |   |   |
| Holdings | All 84 holdings with corrected yield, end date and fair value |   |   |
| Yield | 4.96% to the corrected figure, step by step |   |   |
| Mortgages / Private notes | Cash flows and re-pricing |   |   |
| Income / Cash / Budget | Quarterly income, cash, liquidity and line 4100 |   |   |
| Surplus test / Cash sources | The credit and how to pay for it |   |   |
| Swap idea / Policy limits | The trustees' idea and every policy limit |   |   |
| Steadiness / Watch list / Scenarios | Risk |   |   |
| Notes and checks | Assumptions, data problems, tie-outs |   |   |

**Sheet: Assumptions**

| Assumptions: change the blue cells |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue on yellow = input. Black = formula. Source named beside each. |   |   |   |   |   |   |   |   |   |   |   |   |
| Decisions |   |   |   |   |   |   |   |   |   |   |   |   |
| Premium credit paid October 1, 2026 (\$) | 2500000 | Recommended. The May motion allows up to \$9,000,000. |   |   |   |   |   |   |   |   |   |   |
| Settlement date for the sales | 2026-08-31 | Sell after the July 23 meeting, settled by the end of August |   |   |   |   |   |   |   |   |   |   |
| Allowance for dealer spread on sales (% of price) | 0.25 | Assumption |   |   |   |   |   |   |   |   |   |   |
| Minimum spare cash above the policy test (\$) | 500000 | Assumption |   |   |   |   |   |   |   |   |   |   |
| Switches |   |   |   |   |   |   |   |   |   |   |   |   |
| Bonds are called at the first call date when priced above par (1 = yes, 0 = no) | 1 | Current coupons are 0.6 to 1.5 points above new-issue rates |   |   |   |   |   |   |   |   |   |   |
| Count Gauley in-kind interest as income (1 = yes, 0 = no) | 1 | Budget rule is "as earned". It is not cash. Set 0 to see line 4100 without it. |   |   |   |   |   |   |   |   |   |   |
| Mortgage prepayment speed (1 = consensus, 2 = rates 50 bp lower, 3 = 50 bp higher) | 1 | Market data file, prepayment consensus |   |   |   |   |   |   |   |   |   |   |
| Rates |   |   |   |   |   |   |   |   |   |   |   |   |
| Shift to overnight-rate path (bp) | 0 | 0 = market forwards. Harvey "no cuts" view is in Scenarios |   |   |   |   |   |   |   |   |   |   |
| Shift to reinvestment yields (bp) | 0 | Moves the rate earned on new purchases |   |   |   |   |   |   |   |   |   |   |
| Money market fund yield below SOFR (points) | 0.12 | 3.50% fund yield against 3.62% SOFR at 06/30/2026 |   |   |   |   |   |   |   |   |   |   |
| Share of new purchases in Treasuries and agencies | 0.6 | Needed to keep the 20% floor as agencies are called; rest in A-rated corporates |   |   |   |   |   |   |   |   |   |   |
| Yield on new purchases, 3 to 5 years (%) | 3.806 | Average of 3- and 5-year Treasury and A-rated yields at 06/30/2026. Policy 2.7. |   |   |   |   |   |   |   |   |   |   |
| Policy and actuary |   |   |   |   |   |   |   |   |   |   |   |   |
| Management fee, % a year of market value | 0.22 | Policy 2.2 |   |   |   |   |   |   |   |   |   |   |
| Expected credit loss deduction (%) | 0.13 | Ridgeline letter 07/10/2026 |   |   |   |   |   |   |   |   |   |   |
| Net position required, % of discounted claims | 0.45 | Policy 3.2 |   |   |   |   |   |   |   |   |   |   |
| Treasury par curve, 06/30/2026 (%) |   |   |   |   |   |   |   |   |   |   |   |   |
| Maturity label | 1M | 3M | 6M | 1Y | 2Y | 3Y | 5Y | 7Y | 10Y | 20Y | 30Y |   |
| Years | 0.0833 | 0.25 | 0.5 | 1 | 2 | 3 | 5 | 7 | 10 | 20 | 30 |   |
| Yield | 3.66 | 3.64 | 3.56 | 3.46 | 3.36 | 3.4 | 3.62 | 3.85 | 4.12 | 4.7 | 4.78 |   |
| Market-implied overnight SOFR by quarter (%) |   |   |   |   |   |   |   |   |   |   |   |   |
| Quarter | Q3 26 | Q4 26 | Q1 27 | Q2 27 | Q3 27 | Q4 27 | Q1 28 | Q2 28 | Q3 28 | Q4 28 | Q1 29 | Q2 29 |
| Number | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| SOFR, market file | 3.52 | 3.29 | 3.1 | 2.99 | 2.94 | 2.94 | 2.97 | 3.01 | 3.06 | 3.11 | 3.17 | 3.22 |
| SOFR used | 3.52 | 3.29 | 3.1 | 2.99 | 2.94 | 2.94 | 2.97 | 3.01 | 3.06 | 3.11 | 3.17 | 3.22 |
| Corporate spreads, bp over Treasuries (market file) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 3 | 5 | 7 | 10 |   |   |   |   |   |   |   |   |
| A | 66 | 82 | 96 | 108 |   |   |   |   |   |   |   |   |
| BBB | 112 | 136 | 155 | 172 |   |   |   |   |   |   |   |   |
| Private placement spreads, dealer survey, bp |   |   |   |   |   |   |   |   |   |   |   |   |
| Quality | 3 | 5 | 7 | 10 | Debt/EBITDA | EBITDA/int. |   |   |   |   |   |   |
| A | 160 | 178 | 190 | 202 | 1.8 | 9 |   |   |   |   |   |   |
| BBB | 238 | 255 | 268 | 282 | 2.9 | 5.2 |   |   |   |   |   |   |
| BB | 425 | 445 | 460 | 472 | 4.1 | 3.1 |   |   |   |   |   |   |
| B | 735 | 760 | 775 | 790 | 5.8 | 1.7 |   |   |   |   |   |   |
| Operating cash plan (\$): FY2027 from Diana's file; FY2028 = FY2027 plus growth |   |   |   |   |   |   |   |   |   |   |   |   |
| Growth in all operating cash flows, FY2028 | 0.03 | Assumption. FY2028 has no plan yet. |   |   |   |   |   |   |   |   |   |   |
|   | Jul-Sep 26 | Oct-Dec 26 | Jan-Mar 27 | Apr-Jun 27 | Jul-Sep 27 | Oct-Dec 27 | Jan-Mar 28 | Apr-Jun 28 |   |   |   |   |
| Contributions collected | 420000 | 14610000 | 380000 | 14190000 | 432600 | 15048300 | 391400 | 14615700 |   |   |   |   |
| Reinsurance recoveries collected | 850000 | 950000 | 900000 | 900000 | 875500 | 978500 | 927000 | 927000 |   |   |   |   |
| Claims paid | -6900000 | -6500000 | -6550000 | -6450000 | -7107000 | -6695000 | -6746500 | -6643500 |   |   |   |   |
| Reinsurance premium | -2550000 | 0 | -2550000 | 0 | -2626500 | 0 | -2626500 | 0 |   |   |   |   |
| Administration | -940000 | -880000 | -900000 | -880000 | -968200 | -906400 | -927000 | -906400 |   |   |   |   |
| Net operating cash | -9120000 | 8180000 | -8720000 | 7760000 | -9393600 | 8425400 | -8981600 | 7992800 |   |   |   |   |
| Six months of claim payments (policy 2.4) | 13200000 | 13200000 | 13200000 | 13200000 | 13596000 | 13596000 | 13596000 | 13596000 |   |   |   |   |

**Sheet: Holdings**

| Holdings: what each one is expected to earn, when the money comes back, and what it is worth |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As of 06/30/2026. Columns A-O copied from the Coalsmouth positions file; columns P on are calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Security ID | Description | Sector | S&amp;P / internal | Coupon % | Maturity | Par / current face | Adj. cost price | Adj. cost \$ | Market price | Statement value \$ | Accrued interest \$ | Statement yield % | Eff. duration | Type | Sell? (from Cash sources) |
| CASH-STIF | Government Money Market Fund (Inst.) | Cash &amp; equivalents | AAAm | 3.5 |   | 4,862,318.44 | 100 | 4,862,318.44 | 100 | 4,862,318.44 | 0 | 3.5 | 0 | CASH | 0 |
| 912TB2608 | US Treasury Bill | US Treasury | A-1+ | 0 | 2026-08-20 | 1800000 | 99.484 | 1790712 | 99.492 | 1790856 | 0 | 3.65 | 0.14 | BILL | 0 |
| 912TB2611 | US Treasury Bill | US Treasury | A-1+ | 0 | 2026-11-19 | 1700000 | 98.586 | 1675962 | 98.62 | 1676540 | 0 | 3.6 | 0.39 | BILL | 0 |
| 91282TNA6 | US Treasury Note 0.875% | US Treasury | AA+ | 0.875 | 2026-11-30 | 1500000 | 99.884 | 1498260 | 98.892 | 1483380 | 1105.64 | 3.58 | 0.41 | FIX | 0 |
| 91282TNB4 | US Treasury Note 2.250% | US Treasury | AA+ | 2.25 | 2027-02-15 | 1600000 | 99.922 | 1598752 | 99.211 | 1587376 | 13425.4 | 3.53 | 0.62 | FIX | 0 |
| 91282TNC2 | US Treasury Note 2.625% | US Treasury | AA+ | 2.625 | 2027-05-31 | 1500000 | 99.665 | 1494975 | 99.228 | 1488420 | 3227.46 | 3.49 | 0.9 | FIX | 0 |
| 91282TND0 | US Treasury Note 3.875% | US Treasury | AA+ | 3.875 | 2027-12-31 | 2600000 | 100.308 | 2608008 | 100.661 | 2617186 | 0 | 3.42 | 1.45 | FIX | 0 |
| 91282TNE8 | US Treasury Note 4.000% | US Treasury | AA+ | 4 | 2028-06-30 | 2900000 | 99.861 | 2895969 | 101.23 | 2935670 | 0 | 3.36 | 1.91 | FIX | 0 |
| 91282TNF5 | US Treasury Note 4.250% | US Treasury | AA+ | 4.25 | 2029-02-28 | 2800000 | 100.302 | 2808456 | 102.189 | 2861292 | 40105 | 3.38 | 2.51 | FIX | 0 |
| 91282TNG3 | US Treasury Note 4.125% | US Treasury | AA+ | 4.125 | 2030-03-31 | 2900000 | 100.295 | 2908555 | 102.217 | 2964293 | 29742.8 | 3.49 | 3.46 | FIX | 0 |
| 91282TNH1 | US Treasury Note 4.000% | US Treasury | AA+ | 4 | 2032-04-30 | 2500000 | 99.086 | 2477150 | 101.484 | 2537100 | 16666.7 | 3.71 | 5.17 | FIX | 0 |
| 3133AGA17 | Federal Farm Credit Banks 4.375% | US Agency | AA+ | 4.375 | 2028-04-10 | 1500000 | 100.304 | 1504560 | 101.582 | 1523730 | 14583.3 | 3.45 | 1.7 | FIX | 0 |
| 3130AGB25 | Federal Home Loan Banks 3.250% | US Agency | AA+ | 3.25 | 2029-06-08 | 1400000 | 99.628 | 1394792 | 99.322 | 1390508 | 2780.56 | 3.49 | 2.78 | FIX | 0 |
| 3133AGC32 | Federal Farm Credit Banks 5.480% | US Agency | AA+ | 5.48 | 2033-08-15 | 1600000 | 100 | 1600000 | 100.166 | 1602656 | 32880 | 5.45 | 0.13 | FIX | 0 |
| 3130AGD49 | Federal Home Loan Banks 5.600% | US Agency | AA+ | 5.6 | 2034-09-12 | 1500000 | 100 | 1500000 | 100.294 | 1504410 | 25200 | 5.55 | 0.2 | FIX | 0 |
| 3134AGE56 | Freddie Mac 5.250% | US Agency | AA+ | 5.25 | 2030-10-23 | 1400000 | 100.091 | 1401274 | 100.068 | 1400952 | 13679.2 | 5.23 | 0.07 | FIX | 0 |
| 3133AGF63 | Federal Farm Credit Banks 5.350% | US Agency | AA+ | 5.35 | 2034-01-17 | 1500000 | 100 | 1500000 | 100.374 | 1505610 | 36335.4 | 5.29 | 0.3 | FIX | 0 |
| 3130AGG71 | Federal Home Loan Banks 5.125% | US Agency | AA+ | 5.125 | 2035-06-11 | 1400000 | 100 | 1400000 | 100.197 | 1402758 | 3786.81 | 5.1 | 0.2 | FIX | 0 |
| 04621CA10 | Atlantic Crest Utilities Inc 3.450% | Corporate | A- | 3.45 | 2026-08-15 | 1000000 | 100.163 | 1001630 | 99.887 | 998870 | 12937.5 | 4.3 | 0.13 | FIX | 0 |
| 11903CB28 | Brandt &amp; Lowell Financial Corp 4.100% | Corporate | A- | 4.1 | 2027-03-15 | 1200000 | 99.981 | 1199772 | 99.907 | 1198884 | 14350 | 4.23 | 0.69 | FIX | 0 |
| 15214CC31 | Carrow Medical Devices Inc 3.700% | Corporate | A | 3.7 | 2027-11-01 | 1300000 | 98.464 | 1280032 | 99.537 | 1293981 | 7883.06 | 4.06 | 1.29 | FIX | 0 |
| 20477CD48 | Colfax Industrial Gases Inc 4.350% | Corporate | A | 4.35 | 2028-05-15 | 1200000 | 99.529 | 1194348 | 100.605 | 1207260 | 6525 | 4.01 | 1.79 | FIX | 0 |
| 24703CE55 | Delmar Foods Group 4.200% | Corporate | BBB+ | 4.2 | 2028-09-01 | 1300000 | 97.867 | 1272271 | 99.587 | 1294631 | 18048.3 | 4.4 | 2.05 | FIX | 0 |
| 26875CF62 | Eastvale REIT LP 3.950% | Corporate | BBB+ | 3.95 | 2029-01-15 | 1200000 | 101.213 | 1214556 | 98.355 | 1180260 | 21725 | 4.64 | 2.39 | FIX | 0 |
| 31209CG79 | Fairmount Railcar Leasing 5.450% | Corporate | BBB | 5.45 | 2029-05-01 | 1300000 | 99.703 | 1296139 | 102.221 | 1328873 | 11611.5 | 4.6 | 2.61 | FIX | 0 |
| 34417CH86 | First Meridian Bancorp 5.850% | Corporate | A- | 5.85 | 2033-10-25 | 1400000 | 101.394 | 1419516 | 101.252 | 1417528 | 14787.5 | 5.64 | 0.8 | FIX | 0 |
| 37960CJ91 | Garrison Telecom Inc 4.300% | Corporate | BBB | 4.3 | 2029-02-15 | 1400000 | 97.942 | 1371188 | 99.356 | 1390984 | 22575 | 4.56 | 2.45 | FIX | 0 |
| 41188CK04 | Hartwell Software Corp 3.300% | Corporate | AA- | 3.3 | 2029-08-08 | 1300000 | 99.174 | 1289262 | 98.53 | 1280890 | 16921.7 | 3.81 | 2.92 | FIX | 0 |
| 42772CL12 | Holloway Beverage Co 4.450% | Corporate | A+ | 4.45 | 2030-02-01 | 1200000 | 98.858 | 1186296 | 101.099 | 1213188 | 22101.7 | 4.12 | 3.29 | FIX | 0 |
| 45891CM20 | Inland Pacific Insurance Holdings 5.000% | Corporate | A- | 5 | 2030-06-15 | 1200000 | 100.167 | 1202004 | 102.614 | 1231368 | 2500 | 4.27 | 3.57 | FIX | 0 |
| 48230CN37 | Keystone Lake Power LLC 5.150% | Corporate | BBB+ | 5.15 | 2030-10-01 | 1300000 | 101.272 | 1316536 | 101.354 | 1317602 | 16551.5 | 4.79 | 3.79 | FIX | 0 |
| 50512CP44 | Lakemont Bank NA 5.625% | Corporate | A | 5.625 | 2032-06-14 | 1400000 | 100.554 | 1407756 | 101.283 | 1417962 | 3500 | 5.37 | 0.92 | FIX | 0 |
| 57304CQ51 | Marrow &amp; Pike Retail Corp 4.700% | Corporate | BBB | 4.7 | 2030-12-01 | 1200000 | 98.116 | 1177392 | 98.964 | 1187568 | 4543.33 | 4.96 | 3.94 | FIX | 0 |
| 60988CR68 | Midcontinent Gathering LP 5.300% | Corporate | BBB | 5.3 | 2031-04-01 | 1200000 | 99.084 | 1189008 | 100.667 | 1208004 | 15723.3 | 5.14 | 4.16 | FIX | 0 |
| 63841CS75 | Northlake Aerospace Inc 4.875% | Corporate | BBB+ | 4.875 | 2031-08-15 | 1300000 | 101.048 | 1313624 | 99.852 | 1298076 | 23765.6 | 4.91 | 4.49 | FIX | 0 |
| 68172CT82 | Orwell Pharmaceuticals plc 4.650% | Corporate | A- | 4.65 | 2032-03-01 | 1300000 | 98.657 | 1282541 | 100.649 | 1308437 | 19982.1 | 4.52 | 4.94 | FIX | 0 |
| 70549CU99 | Peale Water Technologies Inc 5.500% | Corporate | BBB | 5.5 | 2032-09-15 | 1200000 | 103.398 | 1240776 | 101.333 | 1215996 | 19250 | 5.24 | 5.22 | FIX | 0 |
| 73302CV02 | Ravensworth Health System 4.550% | Corporate | AA- | 4.55 | 2033-05-15 | 1200000 | 96.532 | 1158384 | 100.552 | 1206624 | 6825 | 4.46 | 5.85 | FIX | 0 |
| 78215CW19 | Stonebridge Data Centers Inc 5.900% | Corporate | BBB- | 5.9 | 2033-12-15 | 1100000 | 100.266 | 1102926 | 100.847 | 1109317 | 2704.17 | 5.76 | 5.98 | FIX | 0 |
| 84470CX26 | Tri-Lakes Electric Coop Finance 5.050% | Corporate | A | 5.05 | 2034-03-01 | 1200000 | 102.631 | 1231572 | 101.187 | 1214244 | 20031.7 | 4.86 | 6.31 | FIX | 0 |
| 86912CY33 | Vantage Auto Receivables Finance Co 5.200% | Corporate | BBB | 5.2 | 2029-11-15 | 1200000 | 99.796 | 1197552 | 101.348 | 1216176 | 7800 | 4.76 | 3.07 | FIX | 0 |
| 90188CZ40 | Wexler Packaging Corp 4.950% | Corporate | BBB | 4.95 | 2031-02-15 | 1100000 | 97.236 | 1069596 | 99.449 | 1093939 | 20418.8 | 5.08 | 4.09 | FIX | 0 |
| 08871CA57 | Blennerhassett Specialty Chemicals Inc 4.850% | Corporate | BBB- | 4.85 | 2030-11-15 | 1500000 | 103.494 | 1552410 | 85.929 | 1288935 | 9093.75 | 8.79 | 3.79 | FIX | 0 |
| 87155CB64 | Tug Valley Midstream Partners LP 5.900% | Corporate | BBB- | 5.9 | 2031-06-01 | 1600000 | 99.541 | 1592656 | 83.798 | 1340768 | 7604.44 | 10.16 | 4.07 | FIX | 0 |
| 11903FA16 | Brandt &amp; Lowell Financial Corp FRN | Corporate | A- | 4.67 | 2027-09-14 | 1500000 | 100.049 | 1500735 | 100.501 | 1507515 | 3113.33 | 4.67 | 0.2 | FRN | 0 |
| 34417FB24 | First Meridian Bancorp FRN | Corporate | A- | 4.8 | 2028-02-07 | 1600000 | 100.141 | 1602256 | 100.68 | 1610880 | 11520 | 4.8 | 0.2 | FRN | 1 |
| 50512FC32 | Lakemont Bank NA FRN | Corporate | A | 4.54 | 2028-05-20 | 1500000 | 99.987 | 1499805 | 100.51 | 1507650 | 7755.83 | 4.54 | 0.2 | FRN | 0 |
| 65530FD40 | North Shore Trust Corp FRN | Corporate | A+ | 4.46 | 2028-11-10 | 1400000 | 100.04 | 1400560 | 100.545 | 1407630 | 8845.67 | 4.46 | 0.2 | FRN | 0 |
| 86912FE58 | Vantage Auto Receivables Finance Co FRN | Corporate | BBB | 5.14 | 2028-08-15 | 1300000 | 100.129 | 1301677 | 100.495 | 1306435 | 8538.11 | 5.14 | 0.2 | FRN | 0 |
| 94455FF66 | Wabash Insurance Funding FRN | Corporate | AA- | 4.42 | 2029-03-09 | 1300000 | 100 | 1300000 | 100.584 | 1307592 | 3351.83 | 4.42 | 0.2 | FRN | 0 |
| 48311MA19 | Upper Kanawha Regional Sewer Dist Rev 5.000% | Municipal - tax-exempt | AA- | 5 | 2033-10-01 | 1200000 | 106.013 | 1272156 | 100.621 | 1207452 | 14833.3 | 8.27 | 0.19 | FIX | 0 |
| 05212MB27 | Bartow County OH Sch Dist GO 5.000% | Municipal - tax-exempt | AA | 5 | 2034-06-01 | 1250000 | 108.997 | 1,362,462.50 | 102.167 | 1,277,087.50 | 5034.72 | 7.89 | 0.67 | FIX | 0 |
| 30766MC35 | Fayette-Nicholas Bldg Comm Lease Rev 5.000% | Municipal - tax-exempt | A+ | 5 | 2033-12-01 | 1300000 | 104.94 | 1364220 | 103.023 | 1339299 | 5236.11 | 7.63 | 1.03 | FIX | 1 |
| 41550MD43 | Harmon Port Auth PA Rev 5.000% | Municipal - tax-exempt | A+ | 5 | 2035-01-01 | 1100000 | 106.696 | 1173656 | 103.331 | 1136641 | 27347.2 | 7.64 | 1.09 | FIX | 0 |
| 59021ME51 | Mid-Ohio Valley Water Auth Rev 5.000% | Municipal - tax-exempt | AA- | 5 | 2034-08-01 | 1400000 | 107.309 | 1502326 | 104.845 | 1467830 | 28972.2 | 7.24 | 1.49 | FIX | 1 |
| 74188MF69 | Prestwick VA Pub Impt GO 5.000% | Municipal - tax-exempt | AAA | 5 | 2032-03-01 | 1200000 | 104.151 | 1249812 | 104.216 | 1250592 | 19833.3 | 7.02 | 1.2 | FIX | 1 |
| 91530MG77 | Upshur-Lewis Hosp Comm Rev 5.000% | Municipal - tax-exempt | A | 5 | 2036-06-01 | 1250000 | 107.475 | 1,343,437.50 | 105.644 | 1320550 | 5034.72 | 7.25 | 2.04 | FIX | 0 |

… (28 more rows and more columns in the original file)

**Sheet: Yield**

| From 4.96% to the yield the Pool can expect |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each step changes one thing. Weighted by value. |   |   |   |   |   |   |
| Step | Yield % | Change |   |   |   | What changed |
| Statement yield, Q2 report | 4.9648 |   |   |   |   | Value-weighted statement yields. Ties to the report: 4.96%. |
| Take out the tax gross-up on municipals | 4.6487 | -0.3161 |   |   |   | Coalsmouth shows tax-exempt bonds at what a 40.8% taxpayer would need to earn. The Pool pays no income tax (policy 1.2). |
| Price callable bonds to their call dates | 4.4532 | -0.1955 |   |   |   | Seven municipals, five agencies and two bank bonds trade above par and are expected to be called. One is already called, one already refunded. |
| Use forward rates, current prepayments and market value for private notes | 4.4072 | -0.046 |   |   |   | Floating-rate notes follow the overnight rate down; mortgage pools prepay at 6-36% a year, not the 7-10% assumed at purchase. |
| Do not count default-risk yield as income | 4.1964 | -0.2108 |   |   |   | Tug Valley, Blennerhassett, Gauley and Ohio Valley capped at BBB yields. The extra yield is compensation for losses. |
| Expected yield before fees | 4.2 |   |   |   |   | The figure to give Ridgeline in place of 4.96%. |
| Less management fee | -0.22 |   |   |   |   |   |
| Less expected credit loss | -0.13 |   |   |   |   |   |
| Discount rate for claims | 3.85 |   |   |   |   | Ridgeline used 4.61%. |
| By sector (value-weighted) |   |   |   |   |   |   |
| Sector | Value \$ | Statement % | No tax gross-up % | To call % | Expected % | Note |
| Cash &amp; equivalents | 4,862,318.44 | 3.5 | 3.5 | 3.5 | 3.105 |   |
| US Treasury | 21942113 | 3.5058 | 3.5058 | 3.5058 | 3.5058 |   |
| US Agency | 10330624 | 4.8051 | 4.8051 | 4.2288 | 4.2288 |   |
| Corporate | 41108067 | 4.9933 | 4.9933 | 4.907 | 4.441 |   |
| Municipal - tax-exempt | 14,913,950.50 | 6.8494 | 4.0545 | 2.9628 | 2.9628 |   |
| Municipal - taxable | 4837731 | 4.1081 | 4.1081 | 4.1081 | 4.1081 |   |
| Private placement | 13,521,383.75 | 6.1418 | 6.1418 | 6.1418 | 6.0273 |   |
| Agency MBS | 15,429,556.12 | 5.236 | 5.236 | 5.236 | 4.5847 |   |
| Asset-backed | 4,927,221.20 | 4.0609 | 4.0609 | 4.0609 | 4.0609 |   |
| Total | 131,872,965.01 | 4.9648 | 4.6487 | 4.4532 | 4.2054 | Sector table is weighted on statement value throughout, so the last total can differ from B9 by about 0.01. |
| Cross-check: what the Pool has actually been earning |   |   |   |   |   |   |
| FY2026 investment income, net of fee (\$) | 5347900 |   |   |   |   | Diana's FY2026 estimate, line 4100 |
| As % of adjusted cost, net | 4.0118 |   |   |   |   |   |
| Add back fee: gross | 4.2318 |   |   |   |   | The books already say about 4.2%, not 4.96%. |
| Cross-check: if matured money is reinvested over the claims payout period |   |   |   |   |   |   |
| Average claims payout period (years) | 3.355 |   |   |   |   |   |
| Expected yield with reinvestment at the new-purchase yield (%) | 4.2171 |   |   |   |   | Close to the figure above, so 4.2% holds over the payout period too. |

**Sheet: Mortgages**

| Mortgage pools: cash flows at current prepayment speeds |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Monthly schedule for each pool. Yield is solved from the cash flows and today's price. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pool |   | FNMA 30yr 6.5% pool |   |   |   | FHLMC 30yr 6.5% pool |   |   |   | FNMA 30yr 6.0% pool |   |   |   | GNMA II 30yr 6.0% pool |   |
| Price |   | 103.652 |   |   |   | 103.546 |   |   |   | 103.54 |   |   |   | 103.619 |   |
| Pass-through % |   | 6.5 |   |   |   | 6.5 |   |   |   | 6 |   |   |   | 6 |   |
| WAC % |   | 7.32 |   |   |   | 7.41 |   |   |   | 6.88 |   |   |   | 6.62 |   |
| WAM, months |   | 322 |   |   |   | 326 |   |   |   | 323 |   |   |   | 330 |   |
| Delay, days |   | 54 |   |   |   | 54 |   |   |   | 54 |   |   |   | 50 |   |
| CPR used % |   | 35 |   |   |   | 36 |   |   |   | 27 |   |   |   | 28 |   |
| Monthly rate |   | 0.0353 |   |   |   | 0.0365 |   |   |   | 0.0259 |   |   |   | 0.027 |   |
| CPR cases |   | 35 | 48 | 22 |   | 36 | 50 | 22 |   | 27 | 37 | 17 |   | 28 | 39 |
| Yield % |   | 4.6249 |   |   |   | 4.6215 |   |   |   | 4.6056 |   |   |   | 4.547 |   |
| Month | Month end | Balance start | Interest | Principal | Cash flow | Balance start | Interest | Principal | Cash flow | Balance start | Interest | Principal | Cash flow | Balance start | Interest |
| 0 | 2026-06-30 |   |   |   | -1,654,275.00 |   |   |   | -1,643,162.57 |   |   |   | -2,333,099.79 |   |   |
| 1 | 2026-07-30 | 1,595,989.46 | 8644.94 | 57820.6 | 66465.6 | 1,586,891.40 | 8595.66 | 59399.5 | 67995.2 | 2,253,331.84 | 11266.7 | 60685 | 71951.6 | 1,936,555.66 | 9682.78 |
| 2 | 2026-08-30 | 1,538,168.84 | 8331.75 | 55736.4 | 64068.2 | 1,527,491.88 | 8273.91 | 57186.2 | 65460.1 | 2,192,646.86 | 10963.2 | 59066.3 | 70029.5 | 1,882,240.13 | 9411.2 |
| 3 | 2026-09-30 | 1,482,432.42 | 8029.84 | 53727.1 | 61756.9 | 1,470,305.68 | 7964.16 | 55055 | 63019.2 | 2,133,580.56 | 10667.9 | 57490.5 | 68158.4 | 1,829,435.07 | 9147.18 |
| 4 | 2026-10-30 | 1,428,705.37 | 7738.82 | 51789.8 | 59528.7 | 1,415,250.64 | 7665.94 | 53003 | 60669 | 2,076,090.09 | 10380.5 | 55956.4 | 66336.9 | 1,778,098.72 | 8890.49 |
| 5 | 2026-11-30 | 1,376,915.54 | 7458.29 | 49922.2 | 57380.5 | 1,362,247.63 | 7378.84 | 51027.2 | 58406 | 2,020,133.68 | 10100.7 | 54463 | 64563.6 | 1,728,190.52 | 8640.95 |
| 6 | 2026-12-30 | 1,326,993.36 | 7187.88 | 48121.6 | 55309.5 | 1,311,220.44 | 7102.44 | 49124.7 | 56227.2 | 1,965,670.71 | 9828.35 | 53009.1 | 62837.5 | 1,679,670.98 | 8398.35 |
| 7 | 2027-01-30 | 1,278,871.77 | 6927.22 | 46385.7 | 53312.9 | 1,262,095.70 | 6836.35 | 47293 | 54129.3 | 1,912,661.60 | 9563.31 | 51593.8 | 61157.1 | 1,632,501.72 | 8162.51 |
| 8 | 2027-02-28 | 1,232,486.09 | 6675.97 | 44712.1 | 51388.1 | 1,214,802.74 | 6580.18 | 45529.2 | 52109.4 | 1,861,067.83 | 9305.34 | 50216 | 59521.3 | 1,586,645.41 | 7933.23 |
| 9 | 2027-03-30 | 1,187,773.95 | 6433.78 | 43098.7 | 49532.5 | 1,169,273.52 | 6333.56 | 43831 | 50164.6 | 1,810,851.87 | 9054.26 | 48874.7 | 57928.9 | 1,542,065.76 | 7710.33 |
| 10 | 2027-04-30 | 1,144,675.25 | 6200.32 | 41543.3 | 47743.6 | 1,125,442.51 | 6096.15 | 42195.9 | 48292 | 1,761,977.21 | 8809.89 | 47568.9 | 56378.8 | 1,498,727.44 | 7493.64 |
| 11 | 2027-05-30 | 1,103,131.99 | 5975.3 | 40043.7 | 46019 | 1,083,246.61 | 5867.59 | 40621.5 | 46489.1 | 1,714,408.29 | 8572.04 | 46297.8 | 54869.9 | 1,456,596.14 | 7282.98 |
| 12 | 2027-06-30 | 1,063,088.28 | 5758.39 | 38598 | 44356.4 | 1,042,625.06 | 5647.55 | 39105.7 | 44753.3 | 1,668,110.48 | 8340.55 | 45060.4 | 53401 | 1,415,638.46 | 7078.19 |
| 13 | 2027-07-30 | 1,024,490.24 | 5549.32 | 37204.4 | 42753.7 | 1,003,519.35 | 5435.73 | 37646.2 | 43081.9 | 1,623,050.07 | 8115.25 | 43855.8 | 51971.1 | 1,375,821.94 | 6879.11 |
| 14 | 2027-08-30 | 987286 | 5347.8 | 35860.8 | 41208.6 | 965873 | 5231.81 | 36241 | 41472.8 | 1,579,194.24 | 7895.97 | 42683.2 | 50579.2 | 1,337,114.99 | 6685.57 |
| 15 | 2027-09-30 | 951425 | 5153.55 | 34565.5 | 39719 | 929632 | 5035.51 | 34888 | 39923.5 | 1,536,511.04 | 7682.56 | 41541.7 | 49224.2 | 1,299,486.91 | 6497.43 |
| 16 | 2027-10-30 | 916860 | 4966.32 | 33316.8 | 38283.1 | 894744 | 4846.53 | 33585.3 | 38431.8 | 1,494,969.35 | 7474.85 | 40430.5 | 47905.3 | 1,262,907.85 | 6314.54 |
| 17 | 2027-11-30 | 883543 | 4785.86 | 32113 | 36898.8 | 861159 | 4664.61 | 32331.1 | 36995.7 | 1,454,538.88 | 7272.69 | 39348.7 | 46621.4 | 1,227,348.75 | 6136.74 |
| 18 | 2027-12-30 | 851430 | 4611.91 | 30952.5 | 35564.4 | 828828 | 4489.48 | 31123.5 | 35612.9 | 1,415,190.13 | 7075.95 | 38295.7 | 45371.7 | 1,192,781.38 | 5963.91 |
| 19 | 2028-01-30 | 820477 | 4444.25 | 29833.7 | 34278 | 797704 | 4320.9 | 29960.8 | 34281.7 | 1,376,894.40 | 6884.47 | 37270.7 | 44155.2 | 1,159,178.29 | 5795.89 |
| 20 | 2028-02-29 | 790644 | 4282.65 | 28755.2 | 33037.9 | 767744 | 4158.61 | 28841.4 | 33000 | 1,339,623.72 | 6698.12 | 36272.8 | 42971 | 1,126,512.75 | 5632.56 |
| 21 | 2028-03-30 | 761888 | 4126.9 | 27715.6 | 31842.4 | 738902 | 4002.39 | 27763.6 | 31766 | 1,303,350.88 | 6516.75 | 35301.5 | 41818.3 | 1,094,758.81 | 5473.79 |
| 22 | 2028-04-30 | 734173 | 3976.77 | 26713.3 | 30690.1 | 711139 | 3852 | 26725.9 | 30577.9 | 1,268,049.37 | 6340.25 | 34356 | 40696.2 | 1,063,891.20 | 5319.46 |
| 23 | 2028-05-30 | 707460 | 3832.07 | 25747.1 | 29579.2 | 684413 | 3707.24 | 25726.9 | 29434.1 | 1,233,693.39 | 6168.47 | 33435.6 | 39604 | 1,033,885.38 | 5169.43 |
| 24 | 2028-06-30 | 681712 | 3692.61 | 24815.7 | 28508.3 | 658686 | 3567.88 | 24765 | 28332.9 | 1,200,257.83 | 6001.29 | 32539.6 | 38540.9 | 1,004,717.45 | 5023.59 |
| 25 | 2028-07-30 | 656897 | 3558.19 | 23917.8 | 27476 | 633921 | 3433.74 | 23839 | 27272.7 | 1,167,718.23 | 5838.59 | 31667.5 | 37506 | 976364 | 4881.82 |
| 26 | 2028-08-30 | 632979 | 3428.64 | 23052.2 | 26480.9 | 610082 | 3304.61 | 22947.4 | 26252 | 1,136,050.78 | 5680.25 | 30818.5 | 36498.7 | 948803 | 4744.02 |
| 27 | 2028-09-30 | 609927 | 3303.77 | 22217.9 | 25521.6 | 587134 | 3180.31 | 22089 | 25269.3 | 1,105,232.29 | 5526.16 | 29992.1 | 35518.3 | 922012 | 4610.06 |
| 28 | 2028-10-30 | 587709 | 3183.42 | 21413.5 | 24597 | 565045 | 3060.66 | 21262.6 | 24323.3 | 1,075,240.20 | 5376.2 | 29187.7 | 34563.9 | 895970 | 4479.85 |
| 29 | 2028-11-30 | 566295 | 3067.43 | 20638.2 | 23705.6 | 543783 | 2945.49 | 20467 | 23412.5 | 1,046,052.53 | 5230.26 | 28404.6 | 33634.9 | 870655 | 4353.28 |
| 30 | 2028-12-30 | 545657 | 2955.64 | 19890.8 | 22846.4 | 523316 | 2834.63 | 19701 | 22535.6 | 1,017,647.89 | 5088.24 | 27642.4 | 32730.7 | 846049 | 4230.24 |
| 31 | 2029-01-30 | 525766 | 2847.9 | 19170.3 | 22018.2 | 503615 | 2727.91 | 18963.6 | 21691.5 | 990005 | 4950.03 | 26900.5 | 31850.5 | 822131 | 4110.65 |
| 32 | 2029-02-28 | 506596 | 2744.06 | 18475.8 | 21219.9 | 484651 | 2625.19 | 18253.6 | 20878.8 | 963105 | 4815.52 | 26178.3 | 30993.8 | 798881 | 3994.41 |
| 33 | 2029-03-30 | 488120 | 2643.98 | 17806.3 | 20450.3 | 466398 | 2526.32 | 17570.1 | 20096.4 | 936927 | 4684.63 | 25475.4 | 30160 | 776283 | 3881.41 |
| 34 | 2029-04-30 | 470314 | 2547.53 | 17161 | 19708.5 | 448827 | 2431.15 | 16912 | 19343.2 | 911451 | 4557.26 | 24791.1 | 29348.4 | 754317 | 3771.58 |
| 35 | 2029-05-30 | 453153 | 2454.58 | 16538.9 | 18993.5 | 431915 | 2339.54 | 16278.5 | 18618.1 | 886660 | 4433.3 | 24125.1 | 28558.4 | 732965 | 3664.83 |
| 36 | 2029-06-30 | 436614 | 2364.99 | 15939.3 | 18304.3 | 415637 | 2251.37 | 15668.7 | 17920 | 862535 | 4312.68 | 23476.8 | 27789.4 | 712212 | 3561.06 |
| 37 | 2029-07-30 | 420675 | 2278.66 | 15361.3 | 17639.9 | 399968 | 2166.49 | 15081.5 | 17248 | 839058 | 4195.29 | 22845.7 | 27041 | 692039 | 3460.2 |
| 38 | 2029-08-30 | 405314 | 2195.45 | 14804.1 | 16999.5 | 384887 | 2084.8 | 14516.3 | 16601.1 | 816213 | 4081.06 | 22231.5 | 26312.5 | 672432 | 3362.16 |
| 39 | 2029-09-30 | 390509 | 2115.26 | 14267 | 16382.3 | 370370 | 2006.17 | 13972.1 | 15978.3 | 793981 | 3969.91 | 21633.6 | 25603.5 | 653374 | 3266.87 |
| 40 | 2029-10-30 | 376242 | 2037.98 | 13749.3 | 15787.3 | 356398 | 1930.49 | 13448.2 | 15378.7 | 772348 | 3861.74 | 21051.7 | 24913.4 | 634850 | 3174.25 |
| 41 | 2029-11-30 | 362493 | 1963.5 | 13250.4 | 15213.9 | 342950 | 1857.65 | 12943.9 | 14801.6 | 751296 | 3756.48 | 20485.2 | 24241.7 | 616846 | 3084.23 |
| 42 | 2029-12-30 | 349243 | 1891.73 | 12769.4 | 14661.1 | 330006 | 1787.53 | 12458.4 | 14246 | 730811 | 3654.05 | 19933.9 | 23588 | 599346 | 2996.73 |
| 43 | 2030-01-30 | 336473 | 1822.56 | 12305.7 | 14128.3 | 317548 | 1720.05 | 11991.1 | 13711.1 | 710877 | 3554.38 | 19397.3 | 22951.7 | 582337 | 2911.69 |
| 44 | 2030-02-28 | 324168 | 1755.91 | 11858.9 | 13614.8 | 305557 | 1655.1 | 11541.1 | 13196.2 | 691479 | 3457.4 | 18875 | 22332.4 | 565805 | 2829.03 |
| 45 | 2030-03-30 | 312309 | 1691.67 | 11428.1 | 13119.8 | 294016 | 1592.58 | 11108 | 12700.6 | 672605 | 3363.02 | 18366.6 | 21729.6 | 549737 | 2748.69 |
| 46 | 2030-04-30 | 300881 | 1629.77 | 11012.9 | 12642.7 | 282908 | 1532.42 | 10691 | 12223.4 | 654238 | 3271.19 | 17871.7 | 21142.9 | 534120 | 2670.6 |

… (288 more rows and more columns in the original file)

**Sheet: Private notes**

| Private notes: value at market spreads |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The statement carries all six at or near 100. No price has moved since December 2024. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Security ID | Issuer | Internal rating | Maturity | Coupon % | Debt/EBITDA at purchase | Debt/EBITDA now | EBITDA/int. at purchase | EBITDA/int. now | Quality used (input) | Treasury % | Market yield % | Survey spread bp | Price | Fair value \$ | Statement value \$ |
| PPN-0417 | Greenbrier Valley Senior Living Holdings LLC | BBB (int.) | 2031-09-30 | 5.15 | 2.7 | 3.1 | 5.4 | 4.8 | BBB | 3.6488 | 6.215 | 256.625 | 95.281 | 2,382,025.77 | 2500000 |
| PPN-0422 | Cheat Lake Water Services Inc | A- (int.) | 2033-03-31 | 4.6 | 1.9 | 2 | 8.4 | 8.1 | A | 3.8213 | 5.7062 | 188.5 | 93.866 | 2,065,051.38 | 2200000 |
| PPN-0431 | Monongah Cold Storage Partners LP | BBB- (int.) | 2030-12-15 | 5.85 | 3 | 3.1 | 4.9 | 4.7 | BBB | 3.5604 | 6.0644 | 250.396 | 99.1701 | 2,280,912.02 | 2294250 |
| PPN-0436 | New River Technology Park LLC (CTL) | BBB (int.) | 2032-06-30 | 5.3 | 2.8 | 2.7 | 5 | 5.3 | BBB | 3.735 | 6.35 | 261.5 | 94.8283 | 1,896,566.43 | 2000000 |
| PPN-0440 | Gauley Timber Products Holdings Inc | BBB- (int.) | 2029-12-31 | 8.5 | 2.9 | 6 | 4.8 | 1.5 | B | 3.455 | 10.8675 | 741.25 | 93.2568 | 2,449,979.90 | 2,627,133.75 |
| PPN-0445 | Ohio Valley Barge &amp; Terminal Co | BBB- (int.) | 2030-06-30 | 6.1 | 3.1 | 4.2 | 4.6 | 3 | BB | 3.51 | 7.86 | 435 | 94.058 | 1,787,102.41 | 1900000 |
|   | Total |   |   |   |   |   |   |   |   |   |   |   |   | 12,861,637.91 | 13,521,383.75 |
| Method: match each borrower's leverage and interest cover to the dealer survey medians, add that quality's spread to the Treasury yield for the same term, and price the note at the result. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gauley is priced as if it paid its 8.50% cash coupon to maturity. Valuing the in-kind option at 9.25% through June 2028 would add about \$16,000. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The survey is for typical new and secondary deals. A real sale of a restricted note could bring less. Coalsmouth sets the carrying prices and last reviewed them in September 2025 on December 2024 statements. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| In-kind interest has added \$227,133.75 to the Gauley face amount (custody record: \$111,000.00 for December 2025 and \$116,133.75 for June 2026). Neither payment was made in cash. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Income**

| Investment income by holding, by quarter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Interest; premium/discount (straight line to stated maturity, remainder written off when a bond is called); principal returned. Follows Diana's budget note for lines 4110 and 4120. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quarter start |   |   |   |   |   | 2026-06-30 | 2026-09-30 | 2026-12-31 | 2027-03-31 | 2027-06-30 | 2027-09-30 | 2027-12-31 | 2028-03-31 | 2026-06-30 | 2026-09-30 |
| Quarter end |   |   |   |   |   | 2026-09-30 | 2026-12-31 | 2027-03-31 | 2027-06-30 | 2027-09-30 | 2027-12-31 | 2028-03-31 | 2028-06-30 | 2026-09-30 | 2026-12-31 |
| Security ID | Description | Type | End date used | Stated maturity | Life, yrs | Interest Jul-Sep 26 | Interest Oct-Dec 26 | Interest Jan-Mar 27 | Interest Apr-Jun 27 | Interest Jul-Sep 27 | Interest Oct-Dec 27 | Interest Jan-Mar 28 | Interest Apr-Jun 28 | Premium / discount Jul-Sep 26 | Premium / discount Oct-Dec 26 |
| CASH-STIF | Government Money Market Fund (Inst.) | CASH |   |   | 0.01 | on Cash sheet |   |   |   |   |   |   |   |   |   |
| 912TB2608 | US Treasury Bill | BILL | 2026-08-20 | 2026-08-20 | 0.1396 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9288 | 0 |
| 912TB2611 | US Treasury Bill | BILL | 2026-11-19 | 2026-11-19 | 0.3888 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 15573.9 | 8464.08 |
| 91282TNA6 | US Treasury Note 0.875% | FIX | 2026-11-30 | 2026-11-30 | 0.4189 | 3281.25 | 2187.5 | 0 | 0 | 0 | 0 | 0 | 0 | 1046.27 | 693.726 |
| 91282TNB4 | US Treasury Note 2.250% | FIX | 2027-02-15 | 2027-02-15 | 0.6297 | 9000 | 9000 | 4500 | 0 | 0 | 0 | 0 | 0 | 499.2 | 499.2 |
| 91282TNC2 | US Treasury Note 2.625% | FIX | 2027-05-31 | 2027-05-31 | 0.9172 | 9843.75 | 9843.75 | 9843.75 | 6562.5 | 0 | 0 | 0 | 0 | 1380 | 1380 |
| 91282TND0 | US Treasury Note 3.875% | FIX | 2027-12-31 | 2027-12-31 | 1.5031 | 25187.5 | 25187.5 | 25187.5 | 25187.5 | 25187.5 | 25187.5 | 0 | 0 | -1341.96 | -1341.96 |
| 91282TNE8 | US Treasury Note 4.000% | FIX | 2028-06-30 | 2028-06-30 | 2.0014 | 29000 | 29000 | 29000 | 29000 | 29000 | 29000 | 29000 | 29000 | 507.322 | 507.322 |
| 91282TNF5 | US Treasury Note 4.250% | FIX | 2029-02-28 | 2029-02-28 | 2.6667 | 29750 | 29750 | 29750 | 29750 | 29750 | 29750 | 29750 | 29750 | -798.719 | -798.719 |
| 91282TNG3 | US Treasury Note 4.125% | FIX | 2030-03-31 | 2030-03-31 | 3.7509 | 29906.2 | 29906.2 | 29906.2 | 29906.2 | 29906.2 | 29906.2 | 29906.2 | 29906.2 | -574.496 | -574.496 |
| 91282TNH1 | US Treasury Note 4.000% | FIX | 2032-04-30 | 2032-04-30 | 5.8344 | 25000 | 25000 | 25000 | 25000 | 25000 | 25000 | 25000 | 25000 | 986.485 | 986.485 |
| 3133AGA17 | Federal Farm Credit Banks 4.375% | FIX | 2028-04-10 | 2028-04-10 | 1.7796 | 16406.2 | 16406.2 | 16406.2 | 16406.2 | 16406.2 | 16406.2 | 16406.2 | 1822.92 | -645.415 | -645.415 |
| 3130AGB25 | Federal Home Loan Banks 3.250% | FIX | 2029-06-08 | 2029-06-08 | 2.9405 | 11375 | 11375 | 11375 | 11375 | 11375 | 11375 | 11375 | 11375 | 446.123 | 446.123 |
| 3133AGC32 | Federal Farm Credit Banks 5.480% | FIX | 2026-08-15 | 2033-08-15 | 0.1259 | 10960 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3130AGD49 | Federal Home Loan Banks 5.600% | FIX | 2026-09-12 | 2034-09-12 | 0.2026 | 16800 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3134AGE56 | Freddie Mac 5.250% | FIX | 2026-10-23 | 2030-10-23 | 0.3149 | 18375 | 4695.83 | 0 | 0 | 0 | 0 | 0 | 0 | -74.3706 | -1199.63 |
| 3133AGF63 | Federal Farm Credit Banks 5.350% | FIX | 2027-01-17 | 2034-01-17 | 0.5503 | 20062.5 | 20062.5 | 3789.58 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3130AGG71 | Federal Home Loan Banks 5.125% | FIX | 2027-06-11 | 2035-06-11 | 0.9473 | 17937.5 | 17937.5 | 17937.5 | 14150.7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 04621CA10 | Atlantic Crest Utilities Inc 3.450% | FIX | 2026-08-15 | 2026-08-15 | 0.1259 | 4312.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -1630 | 0 |
| 11903CB28 | Brandt &amp; Lowell Financial Corp 4.100% | FIX | 2027-03-15 | 2027-03-15 | 0.7064 | 12300 | 12300 | 10250 | 0 | 0 | 0 | 0 | 0 | 81.3023 | 81.3023 |
| 15214CC31 | Carrow Medical Devices Inc 3.700% | FIX | 2027-11-01 | 2027-11-01 | 1.3388 | 12025 | 12025 | 12025 | 12025 | 12025 | 4141.94 | 0 | 0 | 3756.76 | 3756.76 |
| 20477CD48 | Colfax Industrial Gases Inc 4.350% | FIX | 2028-05-15 | 2028-05-15 | 1.8754 | 13050 | 13050 | 13050 | 13050 | 13050 | 13050 | 13050 | 6525 | 759.101 | 759.101 |
| 24703CE55 | Delmar Foods Group 4.200% | FIX | 2028-09-01 | 2028-09-01 | 2.1739 | 13650 | 13650 | 13650 | 13650 | 13650 | 13650 | 13650 | 13650 | 3212.93 | 3212.93 |
| 26875CF62 | Eastvale REIT LP 3.950% | FIX | 2029-01-15 | 2029-01-15 | 2.5462 | 11850 | 11850 | 11850 | 11850 | 11850 | 11850 | 11850 | 11850 | -1439.95 | -1439.95 |
| 31209CG79 | Fairmount Railcar Leasing 5.450% | FIX | 2029-05-01 | 2029-05-01 | 2.8364 | 17712.5 | 17712.5 | 17712.5 | 17712.5 | 17712.5 | 17712.5 | 17712.5 | 17712.5 | 342.869 | 342.869 |
| 34417CH86 | First Meridian Bancorp 5.850% | FIX | 2027-04-25 | 2033-10-25 | 0.8186 | 20475 | 20475 | 20475 | 5687.5 | 0 | 0 | 0 | 0 | -671.456 | -671.456 |
| 37960CJ91 | Garrison Telecom Inc 4.300% | FIX | 2029-02-15 | 2029-02-15 | 2.6311 | 15050 | 15050 | 15050 | 15050 | 15050 | 15050 | 15050 | 15050 | 2758.28 | 2758.28 |
| 41188CK04 | Hartwell Software Corp 3.300% | FIX | 2029-08-08 | 2029-08-08 | 3.1075 | 10725 | 10725 | 10725 | 10725 | 10725 | 10725 | 10725 | 10725 | 870.393 | 870.393 |
| 42772CL12 | Holloway Beverage Co 4.450% | FIX | 2030-02-01 | 2030-02-01 | 3.5921 | 13350 | 13350 | 13350 | 13350 | 13350 | 13350 | 13350 | 13350 | 960.951 | 960.951 |
| 45891CM20 | Inland Pacific Insurance Holdings 5.000% | FIX | 2030-06-15 | 2030-06-15 | 3.9589 | 15000 | 15000 | 15000 | 15000 | 15000 | 15000 | 15000 | 15000 | -127.502 | -127.502 |
| 48230CN37 | Keystone Lake Power LLC 5.150% | FIX | 2030-10-01 | 2030-10-01 | 4.2546 | 16737.5 | 16737.5 | 16737.5 | 16737.5 | 16737.5 | 16737.5 | 16737.5 | 16737.5 | -978.965 | -978.965 |
| 50512CP44 | Lakemont Bank NA 5.625% | FIX | 2027-06-14 | 2032-06-14 | 0.9555 | 19687.5 | 19687.5 | 19687.5 | 16187.5 | 0 | 0 | 0 | 0 | -327.919 | -327.919 |
| 57304CQ51 | Marrow &amp; Pike Retail Corp 4.700% | FIX | 2030-12-01 | 2030-12-01 | 4.4216 | 14100 | 14100 | 14100 | 14100 | 14100 | 14100 | 14100 | 14100 | 1287.89 | 1287.89 |
| 60988CR68 | Midcontinent Gathering LP 5.300% | FIX | 2031-04-01 | 2031-04-01 | 4.7529 | 15900 | 15900 | 15900 | 15900 | 15900 | 15900 | 15900 | 15900 | 582.525 | 582.525 |
| 63841CS75 | Northlake Aerospace Inc 4.875% | FIX | 2031-08-15 | 2031-08-15 | 5.1253 | 15843.8 | 15843.8 | 15843.8 | 15843.8 | 15843.8 | 15843.8 | 15843.8 | 15843.8 | -669.556 | -669.556 |
| 68172CT82 | Orwell Pharmaceuticals plc 4.650% | FIX | 2032-03-01 | 2032-03-01 | 5.6701 | 15112.5 | 15112.5 | 15112.5 | 15112.5 | 15112.5 | 15112.5 | 15112.5 | 15112.5 | 775.581 | 775.581 |
| 70549CU99 | Peale Water Technologies Inc 5.500% | FIX | 2032-09-15 | 2032-09-15 | 6.2122 | 16500 | 16500 | 16500 | 16500 | 16500 | 16500 | 16500 | 16500 | -1653.32 | -1653.32 |
| 73302CV02 | Ravensworth Health System 4.550% | FIX | 2033-05-15 | 2033-05-15 | 6.8747 | 13650 | 13650 | 13650 | 13650 | 13650 | 13650 | 13650 | 13650 | 1524.76 | 1524.76 |
| 78215CW19 | Stonebridge Data Centers Inc 5.900% | FIX | 2033-12-15 | 2033-12-15 | 7.4606 | 16225 | 16225 | 16225 | 16225 | 16225 | 16225 | 16225 | 16225 | -98.7861 | -98.7861 |
| 84470CX26 | Tri-Lakes Electric Coop Finance 5.050% | FIX | 2034-03-01 | 2034-03-01 | 7.6687 | 15150 | 15150 | 15150 | 15150 | 15150 | 15150 | 15150 | 15150 | -1037 | -1037 |
| 86912CY33 | Vantage Auto Receivables Finance Co 5.200% | FIX | 2029-11-15 | 2029-11-15 | 3.3785 | 15600 | 15600 | 15600 | 15600 | 15600 | 15600 | 15600 | 15600 | 182.509 | 182.509 |
| 90188CZ40 | Wexler Packaging Corp 4.950% | FIX | 2031-02-15 | 2031-02-15 | 4.6297 | 13612.5 | 13612.5 | 13612.5 | 13612.5 | 13612.5 | 13612.5 | 13612.5 | 13612.5 | 1654.15 | 1654.15 |
| 08871CA57 | Blennerhassett Specialty Chemicals Inc 4.850% | FIX | 2030-11-15 | 2030-11-15 | 4.3778 | 18187.5 | 18187.5 | 18187.5 | 18187.5 | 18187.5 | 18187.5 | 18187.5 | 18187.5 | -3015.46 | -3015.46 |
| 87155CB64 | Tug Valley Midstream Partners LP 5.900% | FIX | 2031-06-01 | 2031-06-01 | 4.9199 | 23600 | 23600 | 23600 | 23600 | 23600 | 23600 | 23600 | 23600 | 375.987 | 375.987 |
| 11903FA16 | Brandt &amp; Lowell Financial Corp FRN | FRN | 2027-09-14 | 2027-09-14 | 1.2074 | 17518.3 | 16636.7 | 15562.5 | 15318.3 | 12635 | 0 | 0 | 0 | -153.333 | -153.333 |
| 34417FB24 | First Meridian Bancorp FRN | FRN | 2026-08-31 | 2028-02-07 | 1.6071 | 12951.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -238.283 | 0 |
| 50512FC32 | Lakemont Bank NA FRN | FRN | 2028-05-20 | 2028-05-20 | 1.8891 | 17020 | 16138.3 | 15075 | 14825.4 | 14796.7 | 14796.7 | 14749.6 | 8187.5 | 26 | 26 |
| 65530FD40 | North Shore Trust Corp FRN | FRN | 2028-11-10 | 2028-11-10 | 2.3655 | 15599.1 | 14776.2 | 13790 | 13553.9 | 13524 | 13524 | 13483.2 | 13624.7 | -59.6296 | -59.6296 |
| 86912FE58 | Vantage Auto Receivables Finance Co FRN | FRN | 2028-08-15 | 2028-08-15 | 2.1273 | 16744 | 15979.9 | 15015 | 14820.4 | 14817.1 | 14817.1 | 14754.6 | 14886.1 | -198.564 | -198.564 |
| 94455FF66 | Wabash Insurance Funding FRN | FRN | 2029-03-09 | 2029-03-09 | 2.6913 | 14352 | 13587.9 | 12675 | 12454.4 | 12425.1 | 12425.1 | 12388.6 | 12520.1 | 0 | 0 |
| 48311MA19 | Upper Kanawha Regional Sewer Dist Rev 5.000% | FIX | 2026-10-01 | 2033-10-01 | 0.2546 | 15000 | 166.667 | 0 | 0 | 0 | 0 | 0 | 0 | -2505.04 | -69651 |
| 05212MB27 | Bartow County OH Sch Dist GO 5.000% | FIX | 2027-06-01 | 2034-06-01 | 0.9199 | 15625 | 15625 | 15625 | 10590.3 | 0 | 0 | 0 | 0 | -3576.41 | -3576.41 |
| 30766MC35 | Fayette-Nicholas Bldg Comm Lease Rev 5.000% | FIX | 2026-08-31 | 2033-12-01 | 1.4209 | 10833.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -1468.7 | 0 |
| 41550MD43 | Harmon Port Auth PA Rev 5.000% | FIX | 2028-01-01 | 2035-01-01 | 1.5058 | 13750 | 13750 | 13750 | 13750 | 13750 | 13750 | 152.778 | 0 | -2181 | -2181 |
| 59021ME51 | Mid-Ohio Valley Water Auth Rev 5.000% | FIX | 2026-08-31 | 2034-08-01 | 2.089 | 11666.7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -2147.67 | 0 |

… (31 more rows and more columns in the original file)

**Sheet: Cash**

| Cash, liquidity test and budget line 4100 by quarter |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All operating cash runs through the money market fund, as in Diana's cash plan. |   |   |   |   |   |   |   |   |   |   |
| Quarter end | 2026-09-30 | 2026-12-31 | 2027-03-31 | 2027-06-30 | 2027-09-30 | 2027-12-31 | 2028-03-31 | 2028-06-30 |   |   |
| \$ | Jul-Sep 26 | Oct-Dec 26 | Jan-Mar 27 | Apr-Jun 27 | Jul-Sep 27 | Oct-Dec 27 | Jan-Mar 28 | Apr-Jun 28 | FY2027 | FY2028 |
| Money market balance, start | 4,862,318.44 | 10,881,374.02 | 11,556,266.70 | 9594394 | 14,311,968.72 | 8543144 | 14,244,181.68 | 8299038 |   |   |
| Operating cash (Assumptions) | -9120000 | 8180000 | -8720000 | 7760000 | -9393600 | 8425400 | -8981600 | 7992800 | -1900000 | -1957000 |
| Interest received in cash | 1,315,718.33 | 1,180,389.52 | 1,129,310.93 | 1,062,484.82 | 991152 | 956550 | 900080 | 859970 | 4,687,903.59 | 3,707,752.63 |
| Maturities, calls and mortgage paydowns | 7,100,592.63 | 6,928,190.50 | 5,628,816.37 | 8,218,292.80 | 2,633,622.83 | 4,982,884.56 | 2,136,376.26 | 8,093,711.93 | 27,875,892.30 | 17,846,595.59 |
| Proceeds of recommended sales | 6,728,647.22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6,728,647.22 | 0 |
| Premium credit | 0 | -2500000 | 0 | 0 | 0 | 0 | 0 | 0 | -2500000 | 0 |
| Management fee | -72530.1 | -68262.3 | -72064.2 | -67987.2 | -72902.2 | -68450.4 | -73800 | -69542.1 | -280844 | -284695 |
| Interest on new purchases | 0 | 0 | 125465 | 126725 | 245778 | 248195 | 333402 | 336645 | 252190 | 1,164,019.55 |
| Interest on money market fund | 66627.5 | 140602 | 78985.1 | 130184 | 81173.7 | 111499 | 81235.1 | 122145 | 416399 | 396052 |
| New purchases | 0 | -13,186,026.65 | -132386 | -12,512,124.64 | -254049 | -8,955,039.73 | -340837 | 0 | -25,830,537.27 | -9,549,925.88 |
| Money market balance, end | 10,881,374.02 | 11,556,266.70 | 9594394 | 14,311,968.72 | 8543144 | 14,244,181.68 | 8299038 | 25,634,768.05 |   |   |
| Policy 2.4 liquidity test |   |   |   |   |   |   |   |   |   |   |
| Treasuries maturing within 12 months | 6235716 | 5692982 | 4105606 | 5552856 | 5552856 | 2935670 | 5796962 | 2861292 |   |   |
| Liquid assets for policy 2.4 | 17,117,090.02 | 17,249,248.70 | 13700000 | 19,864,824.72 | 14096000 | 17,179,851.68 | 14096000 | 28,496,060.05 |   |   |
| Required: six months of claims | 13200000 | 13200000 | 13200000 | 13200000 | 13596000 | 13596000 | 13596000 | 13596000 |   |   |
| Above / (below) requirement | 3,917,090.02 | 4,049,248.70 | 500000 | 6,664,824.72 | 500000 | 3,583,851.68 | 500000 | 14,900,060.05 |   |   |
| Cash to keep: this quarter-end | 6964284 | 7507018 | 9094394 | 7647144 | 8043144 | 10660330 | 7799038 | 10734708 |   |   |
| Cash to keep: to pass at the next quarter-end | 0 | 11,056,266.70 | 0 | 13,811,968.72 | 0 | 13,744,181.68 | 0 | 0 |   |   |
| Cash to keep: October 1 payment (no purchases before then) | 8264284 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |
| Workings |   |   |   |   |   |   |   |   |   |   |
| New purchases held, start of quarter | 0 | 0 | 13,186,026.65 | 13,318,412.63 | 25,830,537.27 | 26,084,586.33 | 35,039,626.06 | 35,380,463.14 |   |   |
| Portfolio value, start of quarter | 131,872,965.01 | 124,113,338.91 | 131,025,801.77 | 123,613,154.74 | 132,549,380.33 | 124,455,352.35 | 134,181,831.33 | 126,440,172.82 |   |   |
| Budget line 4100 |   |   |   |   |   |   |   |   |   |   |
| 4110 Interest earned | 1,443,098.32 | 1,381,743.63 | 1,397,323.37 | 1,382,956.07 | 1,384,605.70 | 1,382,745.31 | 1,384,294.90 | 1,388,337.96 | 5,605,121.40 | 5,539,983.86 |
| 4120 Premium / discount | -10194.3 | -81018.4 | -17906.2 | -138743 | -12131.5 | -13215.9 | -70553.4 | -8712.65 | -247862 | -104613 |
| 4190 Management fee | -72530.1 | -68262.3 | -72064.2 | -67987.2 | -72902.2 | -68450.4 | -73800 | -69542.1 | -280844 | -284695 |
| 4100 INVESTMENT INCOME | 1,360,373.90 | 1,232,462.86 | 1,307,352.97 | 1,176,225.60 | 1,299,572.01 | 1,301,078.98 | 1,239,941.50 | 1,310,083.21 | 5,076,415.32 | 5,150,675.70 |
| of which Gauley in-kind interest (not cash) | 60752.5 | 60752.5 | 63562.3 | 63562.3 | 66502 | 66502 | 69577.7 | 69577.7 | 248629 | 272160 |
| 4100 received in cash terms, without Gauley | 1,299,621.43 | 1,171,710.39 | 1,243,790.70 | 1,112,663.33 | 1,233,069.99 | 1,234,576.95 | 1,170,363.76 | 1,240,505.47 | 4,827,785.85 | 4,878,516.17 |
| Today and October 1: policy 2.4 tested at quarter-end and immediately after any payment |   |   |   |   |   |   |   |   |   |   |
| \$ | June 30, 2026 | Sept 30, 2026 | Oct 1, 2026 after payment | Oct 1 if FHLB is not called | Oct 1 with no sales |   |   |   |   |   |
| Money market balance | 4,862,318.44 | 10,881,374.02 | 9,581,374.02 | 8,081,374.02 | 2,852,726.80 |   |   |   |   |   |
| Treasuries maturing within 12 months | 8026572 | 6235716 | 6235716 | 6235716 | 6235716 |   |   |   |   |   |
| Total liquid | 12,888,890.44 | 17,117,090.02 | 15,817,090.02 | 14,317,090.02 | 9,088,442.80 |   |   |   |   |   |
| Required | 13200000 | 13200000 | 13200000 | 13200000 | 13200000 |   |   |   |   |   |
| Above / (below) | -311110 | 3,917,090.02 | 2,617,090.02 | 1,117,090.02 | -4,111,557.20 |   |   |   |   |   |
| Month by month through the July-September low point (before any sales) |   |   |   |   |   |   |   |   |   |   |
| \$ | July | August | September | Total |   |   |   |   |   |   |
| Start | 4,862,318.44 | 936912 | 3,961,505.66 |   |   |   |   |   |   |   |
| Operating cash: reinsurance premium assumed paid in July | -4740000 | -2190000 | -2190000 | -9120000 |   |   |   |   |   |   |
| Bonds maturing or called | 0 | 4400000 | 1500000 | 5900000 |   |   |   |   |   |   |
| Mortgage and asset-backed principal, one third a month | 400198 | 400198 | 400198 | 1,200,592.63 |   |   |   |   |   |   |
| Interest, one third a month, less fee | 414396 | 414396 | 414396 | 1,243,188.20 |   |   |   |   |   |   |
| End | 936912 | 3,961,505.66 | 4,086,099.27 |   |   |   |   |   |   |   |
| The end-of-July balance is thin. The first sales should settle in early August. Interest is spread evenly; actual coupon dates vary. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Budget**

| FY2027 budget: draft 3 and revised |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Draft figures from Diana's file. Only lines 4100 and 5900 change. |   |   |   |   |   |   |   |
| Line | Description | FY2025 actual | FY2026 estimate | FY2027 draft 3 | FY2027 revised | FY2028 outlook | Basis of revision |
| 4010 | Member contributions | 27410000 | 28480000 | 29600000 | 29600000 | 30488000 | FY2028: growth assumption |
| 4110 | Interest earned |   |   |   | 5605100 | 5540000 | Holding by holding, Income and Cash sheets |
| 4120 | Premium / discount |   |   |   | -247900 | -104600 | Includes write-off when premium bonds are called |
| 4190 | Investment management fee |   |   |   | -280800 | -284700 | 0.22% a year. The draft left it out. |
| 4100 | Investment income | 5216400 | 5347900 | 6611900 | 5076400 | 5150700 | Draft: 4.96% statement yield x adjusted cost, no fee |
|   | Total revenue | 32626400 | 33827900 | 36211900 | 34676400 | 35638700 |   |
| 5010 | Claims and claim adjustment incurred | 24870000 | 26310000 | 26950000 | 26950000 | 27758500 |   |
| 5200 | Reinsurance premium | 4655000 | 4890000 | 5100000 | 5100000 | 5253000 |   |
| 5300 | Administration and loss control | 3390000 | 3480000 | 3600000 | 3600000 | 3708000 |   |
|   | Total expense | 32915000 | 34680000 | 35650000 | 35650000 | 36719500 |   |
|   | Operating result before premium credit | -288600 | -852100 | 561900 | -973600 | -1080800 |   |
| 5900 | Premium credit to members | 0 | 0 | 9000000 | 2500000 | 0 | Recommended amount. No credit assumed in FY2028. |
|   | Operating result after premium credit | -288600 | -852100 | -8438100 | -3473600 | -1080800 |   |
|   | Gauley in-kind interest inside line 4100 (not cash) |   |   |   | 248629 | 272160 |   |
|   | Line 4100 without Gauley |   |   |   | 4,827,770.52 | 4,878,540.46 |   |
|   | Change from draft 3 |   |   |   | -1535500 |   |   |
| Losses on bonds sold are recorded with the change in fair value, which Diana's note says is outside line 4100. The expected loss is on "Cash sources". |   |   |   |   |   |   |   |

**Sheet: Surplus test**

| Premium credit test: Funding Policy section 3 |   |   |   |   |   |
|---|---|---|---|---|---|
| Draft test beside the corrected one. Net position has to be measured as the audit would measure it: investments at fair value (policy 3.2). |   |   |   |   |   |
| \$ | Draft test (Diana) | Corrected, June 30 | Projected October 1, before credit | October 1, after recommended credit | Why it changed |
| Investments | 133,304,411.35 | 131,213,219.17 | 123,398,427.84 | 120,898,427.84 | Draft uses adjusted cost. Audited statements use fair value: statement value less the private note re-pricing. |
| Accrued interest | 914296 | 971783 | 971783 | 971783 | Adds interest earned on two private notes that the positions file shows as zero (below). |
| Reinsurance recoverable | 5120000 | 5120000 | 5120000 | 5120000 | Not changed. Confirm it is for claims already paid: the actuary's claims figure is already net of reinsurance. |
| Member contributions receivable | 1841200 | 1841200 | 1841200 | 1841200 |   |
| Capital assets, net | 618800 | 618800 | 618800 | 618800 |   |
| Total assets | 141,798,707.11 | 139,765,002.43 | 131,950,211.10 | 129,450,211.10 |   |
| Unpaid claims, discounted | 82856000 | 84,732,449.40 | 85,419,949.40 | 85,419,949.40 | Discounted at the corrected expected yield less 0.35%. |
| Unearned contributions | 9864000 | 9864000 | 1569000 | 1569000 | October 1: falls as April billings are earned. This line also absorbs prepaid reinsurance and other small movements. |
| Accounts payable and accrued | 1712600 | 1712600 | 1712600 | 1712600 |   |
| Loss control grants payable | 855100 | 855100 | 855100 | 855100 |   |
| Total liabilities | 95287700 | 97,164,149.40 | 89,556,649.40 | 89,556,649.40 |   |
| Net position | 46,511,007.11 | 42,600,853.03 | 42,393,561.70 | 39,893,561.70 |   |
| Required: 45% of discounted claims | 37285200 | 38,129,602.23 | 38,438,977.23 | 38,438,977.23 | Policy 3.2 |
| Room above the requirement (largest credit that passes) | 9,225,807.11 | 4,471,250.80 | 3,954,584.47 | 1,454,584.47 |   |
| Net position as % of discounted claims | 0.5613 | 0.5028 | 0.4963 | 0.467 | Assessment has to be considered below 35% (policy 3.4). |
| From the draft answer to the corrected one (\$) |   |   |   |   |   |
| Room in the draft test | 9,225,807.11 |   |   |   |   |
| Bonds at statement market value, not adjusted cost | -1,431,446.34 |   |   |   |   |
| Private notes at market spreads | -659746 |   |   |   |   |
| Missing accrued interest | 57487.5 |   |   |   |   |
| Claims discounted at the corrected yield (both the liability and the 45%) | -2,720,851.63 |   |   |   |   |
| Room at June 30, corrected | 4,471,250.80 | ties |   |   |   |
| Estimated July-September change, then room on October 1 | -516666 | 3,954,584.47 |   |   |   |
| Accrued interest missing from the positions file | 57487.5 | Greenbrier (paid 03/30) and Cheat Lake (paid 03/31): three months each |   |   |   |
| July-September 2026 estimate (\$) |   |   |   |   |   |
| Contributions earned, one quarter | 7400000 |   |   |   |   |
| Investment return at the expected yield | 1,377,738.80 |   |   |   |   |
| Management fee | -72530.1 |   |   |   |   |
| Claims incurred, reinsurance and administration, one quarter | -8912500 |   |   |   |   |
| Change in net position | -207291 |   |   |   |   |
| Change in investments and cash | -7,814,791.33 | Other balance sheet items are closed to the change in net position (next row) |   |   |   |
| Claims incurred, one quarter | 6737500 |   |   |   |   |
| Less claims paid, net of recoveries | -6050000 |   |   |   |   |
| Change in unpaid claims | 687500 |   |   |   |   |
| Actuary's payout, re-discounted |   |   |   |   |   |
| Discount rate (%) |   | 4.61 | 3.85 |   |   |
| Fiscal year | Payment (\$000) | Years from 6/30/26 | PV at corrected rate (\$000) | PV at 4.61% (\$000) |   |
| FY2027 | 19840 | 0.5 | 19468.8 | 19397.9 |   |
| FY2028 | 17620 | 1.5 | 16649.3 | 16468.2 |   |
| FY2029 | 14910 | 2.5 | 13566.3 | 13321.2 |   |
| FY2030 | 12070 | 3.5 | 10575.1 | 10308.6 |   |
| FY2031 | 9330 | 4.5 | 7871.41 | 7617.32 |   |
| FY2032 | 6940 | 5.5 | 5637.98 | 5416.35 |   |
| FY2033 | 4910 | 6.5 | 3840.96 | 3663.16 |   |
| FY2034 | 3420 | 7.5 | 2576.19 | 2439.09 |   |
| FY2035 | 2310 | 8.5 | 1675.55 | 1574.85 |   |
| FY2036 and later | 4350 | 11 | 2870.9 | 2649.62 |   |
| Total | 95700 |   | 84732.4 | 82856.4 | At 4.61% this reproduces Ridgeline's 82,856. |
| Largest credit on October 1 if one thing is different (\$) |   |   |   |   |   |
| If... | Room on Oct 1 | After recommended credit | Net position / claims after credit |   |   |
| Nothing changes | 3,954,584.47 | 1,454,584.47 | 0.467 |   |   |
| Yield given to the actuary is 0.25 lower | 3,032,554.64 | 532555 | 0.4562 |   |   |
| Yield given to the actuary is 0.25 higher | 4,862,963.74 | 2,362,963.74 | 0.4779 |   |   |
| Claims turn out 1% higher | 2,725,963.95 | 225964 | 0.4526 |   |   |
| Claims at the top of the actuary's range (\$104 million) | -6,701,162.95 | -9,201,162.95 | 0.3508 |   | Undiscounted range in the letter: \$89 to \$104 million |
| Interest rates fall 1 point | 3,401,013.76 | 901014 | 0.4602 |   | Bonds gain, but claims discounted at lower yields grow more. Assumes the whole drop passes into the discount rate. |
| Interest rates rise 1 point | 4,289,600.85 | 1,789,600.85 | 0.4716 |   |   |

… (10 more rows in the original file)

**Sheet: Cash sources**

| Where the cash comes from |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Put 1 in the blue column to sell a holding, 0 to keep it. Everything else follows. |   |   |   |   |   |   |   |   |   |   |   |
| Security ID | Holding | Sector | Sell? 1/0 | Sale value at 06/30 price, less dealer spread \$ | Adjusted cost \$ | Gain / (loss) \$ | Value now in fair value \$ | Yield given up % | Comes back anyway | Par \$ | Reason |
| 74188MF69 | Prestwick VA Pub Impt GO 5.000% | Municipal - tax-exempt | 1 | 1,247,465.52 | 1249812 | -2346.48 | 1250592 | 2.4063 | 2028-03-01 | 1200000 | Lowest yield among the callable municipals; small gain before costs |
| 22067MH85 | Corliss TN Util Dist Rev 5.000% | Municipal - tax-exempt | 1 | 1,074,217.73 | 1100780 | -26562.3 | 1076910 | 2.4615 | 2029-09-01 | 1000000 | Yields about 1 point less than a Treasury of the same term |
| 59021ME51 | Mid-Ohio Valley Water Auth Rev 5.000% | Municipal - tax-exempt | 1 | 1,464,160.43 | 1502326 | -38165.6 | 1467830 | 2.5978 | 2028-08-01 | 1400000 | Short-call 5% bond; dealers are paying up for these |
| 30766MC35 | Fayette-Nicholas Bldg Comm Lease Rev 5.000% | Municipal - tax-exempt | 1 | 1,335,950.75 | 1364220 | -28269.2 | 1339299 | 2.8109 | 2027-12-01 | 1300000 | Short-call 5% bond; small loss |
| 34417FB24 | First Meridian Bancorp FRN | Corporate | 1 | 1,606,852.80 | 1602256 | 4596.8 | 1610880 | 3.8597 | 2028-02-07 | 1600000 | Keeps First Meridian under the 2.5% issuer limit after the payment; coupon is falling with overnight rates |
| 41550MD43 | Harmon Port Auth PA Rev 5.000% | Municipal - tax-exempt | 0 | 1,133,799.40 | 1173656 | -39856.6 | 1136641 | 2.7227 | 2028-01-01 | 1100000 | Next to sell if more cash is needed |
| 05212MB27 | Bartow County OH Sch Dist GO 5.000% | Municipal - tax-exempt | 0 | 1,273,894.78 | 1,362,462.50 | -88567.7 | 1,277,087.50 | 2.5972 | 2027-06-01 | 1250000 | Largest loss of the group; called at par in June 2027 |
| 91530MG77 | Upshur-Lewis Hosp Comm Rev 5.000% | Municipal - tax-exempt | 0 | 1,317,248.62 | 1,343,437.50 | -26188.9 | 1320550 | 2.9666 | 2029-06-01 | 1250000 | Best yield of the group |
| 50512FC32 | Lakemont Bank NA FRN | Corporate | 0 | 1,503,880.88 | 1499805 | 4075.88 | 1507650 | 3.74 | 2028-05-20 | 1500000 | Reserve: Lakemont also nears the issuer limit |
| 38122MJ91 | Glen Ferris Pub Svc Dist Rev 2.250% | Municipal - tax-exempt | 0 | 1,352,595.04 | 1512315 | -159720 | 1355985 | 3.5927 | 2034-11-01 | 1500000 | Keep: yields about the same as Treasuries, large loss |
| 55944MK08 | Marlow County KY Sch Dist GO 2.000% | Municipal - tax-exempt | 0 | 1,236,000.25 | 1392216 | -156216 | 1239098 | 3.5655 | 2035-02-01 | 1400000 | Keep: same |
| 67710ML16 | Ohio Bend Bridge Comm Rev 2.500% | Municipal - tax-exempt | 0 | 1,143,033.25 | 1323621 | -180588 | 1145898 | 3.9458 | 2036-07-01 | 1300000 | Keep: same |
| 79366MN24 | St. Albans-Dunbar Transit Auth Rev 2.125% | Municipal - tax-exempt | 0 | 1,093,866.48 | 1207620 | -113754 | 1096608 | 3.451 | 2033-12-01 | 1200000 | Keep: same |
| 91282TNE8 | US Treasury Note 4.000% | US Treasury | 0 | 2,928,330.83 | 2895969 | 32361.8 | 2935670 | 3.36 | 2028-06-30 | 2900000 | Keep: needed for the 20% Treasury/agency floor |
| 91282TNF5 | US Treasury Note 4.250% | US Treasury | 0 | 2,854,138.77 | 2808456 | 45682.8 | 2861292 | 3.38 | 2029-02-28 | 2800000 | Keep: same |
| 91282TNG3 | US Treasury Note 4.125% | US Treasury | 0 | 2,956,882.27 | 2908555 | 48327.3 | 2964293 | 3.49 | 2030-03-31 | 2900000 | Keep: same |
| 87155CB64 | Tug Valley Midstream Partners LP 5.900% | Corporate | 0 | 1,337,416.08 | 1592656 | -255240 | 1340768 | 4.9615 | 2031-06-01 | 1600000 | Not now. Sale would use most of the loss limit. See Watch list |
| 08871CA57 | Blennerhassett Specialty Chemicals Inc 4.850% | Corporate | 0 | 1,285,712.66 | 1552410 | -266697 | 1288935 | 4.8362 | 2030-11-15 | 1500000 | Not now. Same |
|   | Selected for sale |   |   | 6,728,647.22 | 6819394 | -90746.8 | 6745511 | 2.8842 |   | 6500000 |   |
| Is it enough, and is it inside the loss limit? |   |   |   |   |   |   |   |   |   |   |   |
| Cash and near-cash needed on October 1 after the payment (policy 2.4) |   |   |   | 13200000 |   |   |   |   |   |   |   |
| Available without sales |   |   |   | 9,088,442.80 |   |   |   |   |   |   |   |
| Shortfall without sales |   |   |   | 4,111,557.20 |   |   |   |   |   |   |   |
| Sales selected |   |   |   | 6,728,647.22 |   |   |   |   |   |   |   |
| Margin |   |   |   | 2,617,090.02 |   |   |   |   |   |   |   |
| Margin if the 5.60% Federal Home Loan Bank bond is not called in September |   |   |   | 1,117,090.02 |   |   |   |   |   |   |   |
| Loss limit without a Board vote: 0.25% of value at July 1, 2026 |   |   |   | 329682 |   |   |   |   |   |   |   |
| Net loss on selected sales |   |   |   | -90746.8 |   |   |   |   |   |   |   |
| Loss limit left |   |   |   | 238936 |   |   |   |   |   |   |   |
| Loss if Tug Valley had to be sold at today's price |   |   |   | -255240 |   |   |   |   |   |   |   |
| Loss if Blennerhassett had to be sold at today's price |   |   |   | -266697 |   |   |   |   |   |   |   |
| Loss authority needed to cover all of it |   |   |   | 612684 |   |   |   |   |   |   |   |
| The bonds are already carried at market value for the Funding Policy test, so selling them does not change net position except for the dealer spread. What changes is that the loss is counted against policy 2.6. |   |   |   |   |   |   |   |   |   |   |   |
| Also arriving: FFCB 5.48% called 08/15 (\$1.6 million), FHLB 5.60% callable 09/12 (\$1.5 million), Treasury bill 08/20 (\$1.8 million), Atlantic Crest 08/15 (\$1.0 million), Upper Kanawha 10/01 (\$1.2 million). These are already in the cash forecast. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Swap idea**

| The \$6 million Treasury-to-municipal idea, and more private notes |   |   |   |   |
|---|---|---|---|---|
| Municipal yields are shown as the Pool would actually receive them. |   |   |   |   |
| What the trustees saw, and what the Pool would receive |   |   |   |   |
| % | Statement | What the Pool receives | Treasury, same end date | Reading |
| Upper Kanawha Regional Sewer Dist Rev 5.000% | 8.27 | 2.5046 | 3.6385 | Less than a Treasury |
| Bartow County OH Sch Dist GO 5.000% | 7.89 | 2.5972 | 3.476 | Less than a Treasury |
| Fayette-Nicholas Bldg Comm Lease Rev 5.000% | 7.63 | 2.8109 | 3.4179 | Less than a Treasury |
| Harmon Port Auth PA Rev 5.000% | 7.64 | 2.7227 | 3.4094 | Less than a Treasury |
| Mid-Ohio Valley Water Auth Rev 5.000% | 7.24 | 2.5978 | 3.3636 | Less than a Treasury |
| Prestwick VA Pub Impt GO 5.000% | 7.02 | 2.4063 | 3.393 | Less than a Treasury |
| Upshur-Lewis Hosp Comm Rev 5.000% | 7.25 | 2.9666 | 3.3969 | Less than a Treasury |
| Corliss TN Util Dist Rev 5.000% | 4.16 | 2.4615 | 3.419 | Less than a Treasury |
| Glen Ferris Pub Svc Dist Rev 2.250% | 6.07 | 3.5927 | 3.9706 | Less than a Treasury |
| Marlow County KY Sch Dist GO 2.000% | 6.02 | 3.5655 | 3.9932 | Less than a Treasury |
| Ohio Bend Bridge Comm Rev 2.500% | 6.67 | 3.9458 | 4.1202 | Less than a Treasury |
| St. Albans-Dunbar Transit Auth Rev 2.125% | 5.83 | 3.451 | 3.888 | Less than a Treasury |
| Average, value-weighted | 6.8494 | 2.9628 |   |   |
| Moving \$6 million |   |   |   |   |
| Amount moved (\$) | 6000000 | Trustees' figure, May minutes |   |   |
| 5-year Treasury yield (%) | 3.62 |   |   |   |
| 5-year AAA municipal yield (%) | 2.46 | Market data, 06/30/2026 |   |   |
| Extra yield for AA/A-rated issuers (points) | 0.3 | Assumption; the Pool's own short-call bonds yield 2.4% to 3.0% |   |   |
| Change in income a year (\$) | -51600 | Income lost every year |   |   |
| Break-even municipal yield (%) | 3.62 | A bond that pays a tax-exempt owner less than this is the wrong bond |   |   |
| Treasuries and agencies now, % of portfolio | 0.2447 | Policy floor 20% |   |   |
| After the move, before any premium credit | 0.1992 | Below the floor on day one |   |   |
| After the move and the October 1 payment | 0.1758 |   |   |   |
| More private notes |   |   |   |   |
| Private notes now, % of portfolio | 0.1025 | Limit 12% |   |   |
| After the October 1 payment | 0.1112 |   |   |   |
| Most that could be added after the payment (\$) | 1,072,216.92 | At statement value |   |   |
| Months any private note price has changed since December 2024 | 0 | All six, 18 months. The "steady" record is a price nobody has updated. |   |   |
| Value at market spreads less statement value (\$) | -659746 |   |   |   |
| Notes on the reinvestment list in policy 2.7? | No | Treasury, agency and A-rated or better corporate only |   |   |

… (5 more sheets in the original file: Policy limits, Steadiness, Watch list, Scenarios, Notes and checks)

## TRC\_Trustee\_Memo.docx

[Open the file](output/TRC_Trustee_Memo.docx) · Word document, 42 KB

**To:** Board of Trustees, Twin Rivers Counties Risk Pool (through Peggy Rice, Executive Director)

**From:** Juan Daniels, Investment Risk, Coalsmouth Mutual Insurance Group

**Date:** July 20, 2026, for the meeting of July 23

*I work for the group that owns your investment manager, Coalsmouth Asset Management. Some of what follows corrects its report.*

#### The short answers

- **Budget: \$5.08 million of investment income for FY2027, not \$6.61 million.** Expect about the same in FY2028, \$5.15 million.

- **Steadiness: the portfolio is not as steady as it looks.** Part of the calm comes from six private notes whose prices nobody has updated. Four borrowers need watching.

- **Moving \$6 million into municipals: no. More private notes: no.** The first would cost about \$50,000 a year and break your policy. The second adds to your weakest area.

- **Premium credit: you cannot pay \$9 million. Pay \$2.5 million on October 1.** About \$4.0 million is the most that would pass your policy test. Raise the cash by selling the five holdings named in section 4.

#### 1. What to budget

The report shows a yield of 4.96%. You should expect about 4.2% before fees, which is also roughly what your own books show for FY2026. The difference is not an error in arithmetic. It is in what was counted:

| **What was counted**                                                                                                                                                                                         | **Yield, %** |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| Yield in the report                                                                                                                                                                                          | 4.96         |
| Municipal yields are raised to show what a taxpayer in a 40.8% bracket would need to earn. The Pool pays no income tax, so it never receives this.                                                           | -0.32        |
| Fourteen bonds are shown as if you will hold them to maturity. Their issuers can repay early and almost certainly will, because they can now borrow for less. Two are already set to be repaid by October 1. | -0.20        |
| Older assumptions about floating rates and mortgage prepayments, and out-of-date private note prices.                                                                                                        | -0.05        |
| Very high yields on four weak borrowers. Those yields are pay for the risk of not being repaid.                                                                                                              | -0.21        |
| **Yield to expect, before the 0.22% management fee (steps are rounded)**                                                                                                                                     | **4.20**     |

The draft budget also left out the management fee. With income corrected, the Pool spends about **\$1.0 million more than it takes in during FY2027 before any premium credit**. About \$250,000 of the \$5.08 million is interest that one borrower, Gauley Timber, is paying with IOUs rather than cash. Do not commit that part to spending.

FY2028 has more ways to be worse than better. Bonds paying about 5% are being repaid and the money will earn about 3.8%. If interest rates fall one point more than markets expect, FY2028 income drops to about \$4.6 million. Coalsmouth's strategist expects fewer rate cuts than the market does. If he is right, FY2028 gains about \$0.2 million, but I would not budget on it.

#### 2. How steady is it, and what to watch

You were told the private notes have never had a down month. That is because their prices have not changed since at least December 2024. At today's market rates they are worth about **\$660,000 less** than the report shows. Priced that way, your portfolio has moved up and down about as much as its benchmark. It also earned no more than the benchmark over the past year: 4.67% against 4.69%, before fees.

Gauley's debt has gone from 2.9 to 6.0 times its earnings, and a limit on that debt was waived in December. Coalsmouth's own June 19 review says so; the report to you does not. Tug Valley Midstream and Blennerhassett Specialty Chemicals are still rated investment grade, but the market already prices them like junk bonds.

| **When**          | **Watch for**                                                                                                              | **Why it matters**                                                              |
|-------------------|----------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| By December 31    | Gauley's waiver ends and an interest payment is due. An Ohio Valley Barge contract worth a fifth of its revenue also ends. | \$2.6 million and \$1.9 million of your notes                                   |
| March 2027        | Gauley's bank loan comes due. The bank is ahead of you on receivables and inventory.                                       | A default could cost about \$1.4 million if you got back 40 cents on the dollar |
| Any time          | A downgrade of Tug Valley or Blennerhassett                                                                                | Starts a 90-day clock to sell or bring the decision to you                      |
| Through June 2028 | About \$46 million, 35% of the portfolio, is repaid                                                                        | Must be reinvested at lower rates                                               |

#### 3. Municipals and private notes

**Do not move the \$6 million.** The municipals shown near 7% actually pay you between 2.4% and 4.0%, and every one pays less than a Treasury of similar length. Moving the money would cost about \$50,000 a year. It would also cut Treasuries and agency bonds from 24.5% to 19.9% of the portfolio. Your policy requires at least 20%. If anything, you should be selling municipals: private buyers who do pay tax are bidding up their prices.

**Do not add private notes.** They cannot readily be sold, two of the six have weakened, and their record is steady only because it was not measured.

#### 4. The premium credit

The draft test shows \$9.2 million of room. It values bonds at cost, but your policy calls for the figure your auditors would report, which is market value. It also relies on an actuary's letter built on the 4.96% yield.

| **Room above the 45% requirement**                                                     | **\$ million** |
|----------------------------------------------------------------------------------------|----------------|
| Draft test                                                                             | 9.2            |
| Value bonds at market instead of cost                                                  | -1.4           |
| Value private notes at market (net of \$0.06 million of interest left out of the file) | -0.6           |
| Use a realistic yield to discount claims                                               | -2.7           |
| Expected change from July through September                                            | -0.5           |
| **Most that could pass on October 1**                                                  | **4.0**        |
| **Recommended credit**                                                                 | **2.5**        |
| **Margin kept**                                                                        | **1.5**        |

The \$1.5 million margin is enough to absorb any one of these: a Gauley default, claims running 1% above estimate, or the actuary using a yield a quarter point lower. It is not enough for two. Counties should plan on about 28 cents for each dollar of the \$9 million. **Do not promise a repeat.** On the draft budget's own claims figures there would be no room for a second credit in October 2027.

**One item could stop the credit entirely.** The test counts \$5.12 million due from reinsurers. The actuary's claims figure is already net of reinsurance. If that money relates to claims not yet paid, it is counted twice and no credit passes. Diana Cruz needs to confirm this before you pay.

**Where the cash comes from.** Your policy requires six months of claims, \$13.2 million, in cash and short Treasuries. You were \$0.3 million short on June 30. July to September is your low point, so without sales you would be \$2.8 million short on September 30 even with no credit. Sell these five by the end of August, starting at once:

| **Sell**                                  | **Cash raised** | **Gain or loss** | **Why this one**                                                      |
|-------------------------------------------|-----------------|------------------|-----------------------------------------------------------------------|
| Prestwick, VA, general obligation 5%      | \$1,247,466     | -\$2,346         | Pays you 2.4%                                                         |
| Corliss, TN, Utility District 5%          | \$1,074,218     | -\$26,562        | Pays you 2.5%                                                         |
| Mid-Ohio Valley Water Authority 5%        | \$1,464,160     | -\$38,166        | Pays you 2.6%                                                         |
| Fayette-Nicholas Building Commission 5%   | \$1,335,951     | -\$28,269        | Pays you 2.8%                                                         |
| First Meridian Bancorp floating-rate note | \$1,606,853     | +\$4,597         | Rate is falling; keeps this bank under your 2.5% limit for one issuer |
| **Total**                                 | **\$6,728,647** | **-\$90,747**    | **Policy limit on losses without a vote: \$329,682**                  |

Of this, \$2.5 million goes to the counties and the rest rebuilds your ready cash. I know the Board would rather not sell at a loss. These losses are already in your net position at market value, so selling adds almost nothing to them. Keep the older low-coupon municipals, and keep the Treasuries, which you need for the 20% floor.

#### 5. What the Board needs to vote on

|     | **Motion**                                                                                                                                                                                                                                                                                                            |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | **Set the credit at \$2.5 million**, paid October 1, only if by September 25: the actuary reissues its letter using a 4.20% yield; Diana confirms the \$5.12 million; the private notes are re-priced; and the test is re-run and still passes. Take up any further credit only after the audited June 30 statements. |
| 2   | **Adopt the FY2027 budget** with investment income of \$5,076,400 and a premium credit of \$2.5 million.                                                                                                                                                                                                              |
| 3   | **Accept the report that ready cash was \$311,110 below policy on June 30**, and approve the sales above as the cure. Policy requires this report by July 30.                                                                                                                                                         |
| 4   | **Raise the FY2027 limit on losses from sales to \$650,000.** The five sales do not need it. It lets the manager sell Tug Valley and Blennerhassett promptly if either is downgraded. All seven sales together would lose about \$613,000 at June 30 prices.                                                          |
| 5   | **Direct Coalsmouth to have all six private notes re-rated and priced by an outside firm by September 15**, with a recommendation to hold or sell Gauley and Ohio Valley.                                                                                                                                             |

No vote is needed to turn down the municipal and private note ideas. Going ahead with the \$6 million move would mean changing the policy, which takes two thirds of the trustees.

These figures use market prices of June 30 and market forecasts of interest rates. The workbook lists every assumption.
