# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Equity\_Engine\_Acceptance\_Pack.xlsx

[Open the file](output/Equity_Engine_Acceptance_Pack.xlsx) · Excel workbook, 178 KB

**Sheet: README**

| Equity allocation engine: acceptance pack |   |
|---|---|
| Version 1.0, April 15, 2026. Goes with the requirements specification, version 1.0. |   |
| Status | TEST FIGURES. The McKenzie results use the test rate curve. They are not report values and must not go to the client. |
| Headline results |   |
| McKenzie BASE | Equity \$19,339,667. Common \$0.4916, after 25% discount \$0.3687, concluded \$0.37 |
| McKenzie EARLY | Equity \$15,866,177. Common \$0.2496, after 25% discount \$0.1872, concluded \$0.19 |
| Row River | Common \$0.6973, after 25% discount \$0.5229, concluded \$0.52. The issued \$0.49 came from a blank cell in the workbook and is not an expected result. |
| Sheets to load |   |
| Inputs\_Instruments | One row per instrument. The columns are the CSV template columns in specification section 4, with case\_id in front. |
| Inputs\_Cases | One row per case: valuation date, discount on common. |
| Inputs\_Scenarios | One row per run: exit date, term, volatility, rate, equity value or solve. |
| Inputs\_Curve | The test rate curve supplied with the engagement, in percent. For curve cases only. |
| Inputs\_Solve | The instruments and total price for cases that solve for equity value. |
| Exp\_Summary | Rate, equity value, solve difference and concluded value per run. |
| Exp\_Breakpoints | Every tranche: start, event, total sharing, call value, tranche value. "starts" and "stops" list instrument ids, separated by semicolons; order does not matter. In preference tranches "starts" is the classes being paid. |
| Exp\_Sharing | Who shares in each tranche, with units and percent. An instrument with no row for a tranche has no share in it. |
| Exp\_Values | Value of every class, warrant and option, in total and per unit. |
| Exp\_Rates, Exp\_Rounding, Exp\_Errors | Small tests of single functions, and runs that must stop with a named code. |
| Sheets to read |   |
| Wrong\_Build | If McKenzie fails, find the figure you got. Each row is the McKenzie result with one mistake made. |
| McK\_Derivation | March 31 share counts, the Series B conversion price and the Series B dividend, worked from the documents. |
| McK\_BASE, McK\_EARLY, RowRiver, Small\_Cases | The full working in live formulas: terms, breakpoints, who shares, percentages, pricing, allocation. Change a blue input and it recalculates. For a solve case, use Goal Seek on the equity value until the last line is zero. |
| Compare | Live sheets against the expected values. Every line should say ok. |
| Tolerances |   |
| Breakpoints | \$0.01 |
| Common value at a breakpoint | 0.000001 |
| Percentages | 0.0000001 as a fraction |
| Values, equity typed in | \$0.01 in total, 0.000001 per unit |
| Values, equity solved | \$1.00 in total, 0.00002 per unit. Equity value \$1.00. Solve difference \$0.01 |
| Concluded value | Exact, to the cent |
| Events and who shares | Exact match on instrument ids |
| How the figures were checked | (1) Computed in Python by the rules in the specification. (2) Recomputed in this workbook by formula; see Compare. (3) McKenzie only: the charter payout was worked out directly at two million exit values, with no breakpoints, then weighted and discounted. All classes agreed with (1) to less than … |
| Colours | Blue: typed input. Green: linked from McK\_Derivation. Black: formula. Yellow: key result. |
| Errors | The code listed must be among the codes the run reports. Other codes may appear with it. |
| Not confirmed yet | No Series B waiver signed by INV-07 or INV-08 before March 31, and no declared but unpaid dividends on any class at March 31. Both are read from the documents on file and need the company's confirmation before the report run. |

**Sheet: Test\_Index**

| case\_id | title | scenarios | what it catches | spec section |
|---|---|---|---|---|
| MCK | McKenzie Photonics, March 31, 2026 | BASE, EARLY | The first live case. Every class, warrant and option, solved to the Series C-1 closing. | 12 |
| MCK-HAND | McKenzie terms at a near-certain exit value | X50M, X120M | Volatility 0.1% and rate 0, so the answer is the plain charter payout at that exit value. Can be checked with a calculator. | 6, 12 |
| RR-01 | Row River, terms as the charter summary states them | ISSUED | Correct Row River answer. Concluded value is \$0.52. A build that returns \$0.49 here is wrong. | 13 |
| RR-02 | Row River with the workbook error typed in on purpose | WORKBOOK | Reproduces workbook v4.2 to the last digit by telling the engine that Series Seed participates. Diagnostic only. It shows why the workbook gave \$0.49. | 13 |
| S01 | Common and one option | A | Smallest case. Call pricing and sharing by share count. | 7 |
| S02 | Order of conversion | A | Series X has the lower issue price but converts second, at \$3.00. Fails if conversion is sorted by issue price. | 6 |
| S03 | Conversion ratio other than one | A | Issue \$4.00 over conversion price \$2.50 is 1.6 common per share. Converts at common \$2.50 and shares as 640,000. | 5, 6 |
| S04 | Two events at one value | A | The option strike equals the conversion point. One breakpoint, two new sharers. Fails if either is dropped. | 6 |
| S05 | Equal rank, not enough money | A | \$1.5 million against \$3.0 million owed. X takes \$1,000,000 and Y \$500,000. Fails if shared by share count or issue price. | 6 |
| S06 | Capped participation in each zone | SHARING, CAPPED, CONVERTED, OPM | Shares to common \$2.00, stops, starts again at common \$3.00. Three plain payouts and one priced case. | 6 |
| S07 | Uncapped participation | A | Never converts and always shares. One breakpoint above the preference. | 6 |
| S08 | Cumulative dividend, before and after it stops | BEFORE, AFTER | Same cap table, two exit dates, different breakpoints. Fails if breakpoints are stored at load, if dividends run only to the valuation date, or if they run past the stop date. | 5, 6 |
| S09 | Warrant on preferred that converts 2 for 1 | A | The warrant joins with Series X at common \$0.50 and shares as 100,000. Fails if priced as an option on common at \$1.00. | 6 |
| S10 | Warrant on capped preferred, strike above the preference | A | The warrant starts at common \$0.50, stops at \$2.00 and starts again at \$3.00. | 6 |
| S11 | Small solve to a package price | A | Buyers paid \$2.00 for one preferred share and one fifth of a warrant. Solve to \$1,000,000 for both together. The discount must not enter the solve. | 8 |
| RATE-1 to 7 | Curve lookup and conversion | Exp\_Rates | Interpolation, conversion to a continuous rate, no extrapolation, no fallback date | 5 |
| RND-1 to 5 | Display rounding | Exp\_Rounding | Half goes up; round once | 9 |
| ERR-01 to 19 | Runs that must stop | Exp\_Errors | One bad change to a good case, and the code it must produce | 10 |
| RERUN | Stored run repeats | any MCK run | Rerun a stored run on the stored version. Every number identical, no tolerance | 11 |

**Sheet: Inputs\_Instruments**

| case\_id | id | name | kind | units | on | strike | issue\_price | liq\_multiple | seniority | conversion\_price | participation | total\_cap\_per\_share | dividend\_type | dividend\_rate | dividend\_start |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MCK | COM | Common | common | 6185000 |   |   |   |   |   |   |   |   |   |   |   |
| MCK | SEED | Series Seed Preferred | preferred | 1500000 |   |   | 0.8 | 1 | 3 | 0.8 | none |   | none |   |   |
| MCK | A | Series A Preferred | preferred | 2400000 |   |   | 2 | 1 | 3 | 2 | capped | 5 | none |   |   |
| MCK | B | Series B Preferred | preferred | 1800000 |   |   | 5 | 1 | 2 | 4.6218 | none |   | cumulative\_simple | 0.08 | 2023-06-09 |
| MCK | C1 | Series C-1 Preferred | preferred | 2000000 |   |   | 3 | 1.25 | 1 | 3 | none |   | none |   |   |
| MCK | C2 | Series C-2 Preferred | preferred | 850000 |   |   | 2.4 | 1.25 | 1 | 2.4 | none |   | none |   |   |
| MCK | CW | Common warrants CW-01, CW-02 | warrant | 400000 | COM | 0.01 |   |   |   |   |   |   |   |   |   |
| MCK | OPT015 | Options at \$0.15 | option | 412000 | COM | 0.15 |   |   |   |   |   |   |   |   |   |
| MCK | OPT045 | Options at \$0.45 | option | 386000 | COM | 0.45 |   |   |   |   |   |   |   |   |   |
| MCK | OPT110 | Options at \$1.10 | option | 328500 | COM | 1.1 |   |   |   |   |   |   |   |   |   |
| MCK | OPT162 | Options at \$1.62 | option | 271000 | COM | 1.62 |   |   |   |   |   |   |   |   |   |
| MCK | OPT230 | Options at \$2.30 | option | 194000 | COM | 2.3 |   |   |   |   |   |   |   |   |   |
| MCK | PW | Series A warrant PW-01 | warrant | 60000 | A | 2 |   |   |   |   |   |   |   |   |   |
| MCK-HAND | COM | Common | common | 6185000 |   |   |   |   |   |   |   |   |   |   |   |
| MCK-HAND | SEED | Series Seed Preferred | preferred | 1500000 |   |   | 0.8 | 1 | 3 | 0.8 | none |   | none |   |   |
| MCK-HAND | A | Series A Preferred | preferred | 2400000 |   |   | 2 | 1 | 3 | 2 | capped | 5 | none |   |   |
| MCK-HAND | B | Series B Preferred | preferred | 1800000 |   |   | 5 | 1 | 2 | 4.6218 | none |   | cumulative\_simple | 0.08 | 2023-06-09 |
| MCK-HAND | C1 | Series C-1 Preferred | preferred | 2000000 |   |   | 3 | 1.25 | 1 | 3 | none |   | none |   |   |
| MCK-HAND | C2 | Series C-2 Preferred | preferred | 850000 |   |   | 2.4 | 1.25 | 1 | 2.4 | none |   | none |   |   |
| MCK-HAND | CW | Common warrants CW-01, CW-02 | warrant | 400000 | COM | 0.01 |   |   |   |   |   |   |   |   |   |
| MCK-HAND | OPT015 | Options at \$0.15 | option | 412000 | COM | 0.15 |   |   |   |   |   |   |   |   |   |
| MCK-HAND | OPT045 | Options at \$0.45 | option | 386000 | COM | 0.45 |   |   |   |   |   |   |   |   |   |
| MCK-HAND | OPT110 | Options at \$1.10 | option | 328500 | COM | 1.1 |   |   |   |   |   |   |   |   |   |
| MCK-HAND | OPT162 | Options at \$1.62 | option | 271000 | COM | 1.62 |   |   |   |   |   |   |   |   |   |
| MCK-HAND | OPT230 | Options at \$2.30 | option | 194000 | COM | 2.3 |   |   |   |   |   |   |   |   |   |
| MCK-HAND | PW | Series A warrant PW-01 | warrant | 60000 | A | 2 |   |   |   |   |   |   |   |   |   |
| RR-01 | COM | Common | common | 4800000 |   |   |   |   |   |   |   |   |   |   |   |
| RR-01 | SEED | Series Seed Preferred | preferred | 1400000 |   |   | 0.6 | 1 | 2 | 0.6 | none |   | none |   |   |
| RR-01 | A | Series A Preferred | preferred | 2200000 |   |   | 1.5 | 1 | 1 | 1.5 | none |   | none |   |   |
| RR-01 | OPT012 | Options at \$0.12 | option | 650000 | COM | 0.12 |   |   |   |   |   |   |   |   |   |
| RR-01 | OPT038 | Options at \$0.38 | option | 480000 | COM | 0.38 |   |   |   |   |   |   |   |   |   |
| RR-02 | COM | Common | common | 4800000 |   |   |   |   |   |   |   |   |   |   |   |
| RR-02 | SEED | Series Seed Preferred | preferred | 1400000 |   |   | 0.6 | 1 | 2 | 0.6 | full |   | none |   |   |
| RR-02 | A | Series A Preferred | preferred | 2200000 |   |   | 1.5 | 1 | 1 | 1.5 | none |   | none |   |   |
| RR-02 | OPT012 | Options at \$0.12 | option | 650000 | COM | 0.12 |   |   |   |   |   |   |   |   |   |
| RR-02 | OPT038 | Options at \$0.38 | option | 480000 | COM | 0.38 |   |   |   |   |   |   |   |   |   |
| S01 | COM | Common | common | 1000000 |   |   |   |   |   |   |   |   |   |   |   |
| S01 | OPT | Options at \$5.00 | option | 200000 | COM | 5 |   |   |   |   |   |   |   |   |   |
| S02 | COM | Common | common | 1000000 |   |   |   |   |   |   |   |   |   |   |   |
| S02 | X | Series X (issue \$1.00, 3x) | preferred | 500000 |   |   | 1 | 3 | 1 | 1 | none |   | none |   |   |
| S02 | Y | Series Y (issue \$2.00, 1x) | preferred | 500000 |   |   | 2 | 1 | 1 | 2 | none |   | none |   |   |
| S03 | COM | Common | common | 1000000 |   |   |   |   |   |   |   |   |   |   |   |
| S03 | X | Series X | preferred | 400000 |   |   | 4 | 1 | 1 | 2.5 | none |   | none |   |   |
| S04 | COM | Common | common | 1000000 |   |   |   |   |   |   |   |   |   |   |   |
| S04 | X | Series X | preferred | 500000 |   |   | 2 | 1 | 1 | 2 | none |   | none |   |   |
| S04 | OPT | Options at \$2.00 | option | 300000 | COM | 2 |   |   |   |   |   |   |   |   |   |
| S05 | COM | Common | common | 1000000 |   |   |   |   |   |   |   |   |   |   |   |
| S05 | X | Series X (issue \$1.00, 2x) | preferred | 1000000 |   |   | 1 | 2 | 1 | 1 | none |   | none |   |   |
| S05 | Y | Series Y (issue \$1.00, 1x) | preferred | 1000000 |   |   | 1 | 1 | 1 | 1 | none |   | none |   |   |
| S06 | COM | Common | common | 1000000 |   |   |   |   |   |   |   |   |   |   |   |
| S06 | X | Series X (cap \$3.00 in all) | preferred | 500000 |   |   | 1 | 1 | 1 | 1 | capped | 3 | none |   |   |
| S07 | COM | Common | common | 1000000 |   |   |   |   |   |   |   |   |   |   |   |
| S07 | X | Series X | preferred | 500000 |   |   | 1 | 1 | 1 | 1 | full |   | none |   |   |
| S08 | COM | Common | common | 1000000 |   |   |   |   |   |   |   |   |   |   |   |
| S08 | X | Series X, 10% simple | preferred | 500000 |   |   | 2 | 1 | 1 | 1.6 | none |   | cumulative\_simple | 0.1 | 2024-01-15 |
| S09 | COM | Common | common | 1000000 |   |   |   |   |   |   |   |   |   |   |   |
| S09 | X | Series X | preferred | 500000 |   |   | 1 | 1 | 1 | 0.5 | none |   | none |   |   |
| S09 | W | Warrant for Series X at \$1.00 | warrant | 50000 | X | 1 |   |   |   |   |   |   |   |   |   |
| S10 | COM | Common | common | 1000000 |   |   |   |   |   |   |   |   |   |   |   |

… (5 more rows and more columns in the original file)

**Sheet: Inputs\_Cases**

| case\_id | company | valuation\_date | currency | dlom\_rate | source |
|---|---|---|---|---|---|
| MCK | McKenzie Photonics, Inc. | 2026-03-31 | USD | 0.25 | Goldberg email, April 10, 2026. Discount 25% in both cases |
| MCK-HAND | McKenzie Photonics, Inc. (hand check) | 2026-03-31 | USD | 0 | Test case |
| RR-01 | Row River Instruments, Inc. | 2025-09-30 | USD | 0.25 | Workbook v4.2, Inputs sheet |
| RR-02 | Row River Instruments, Inc. (workbook error reproduced) | 2025-09-30 | USD | 0.25 | Workbook v4.2, Inputs sheet |
| S01 | Common and one option | 2026-03-31 | USD | 0 | Test case |
| S02 | Order of conversion | 2026-03-31 | USD | 0 | Test case |
| S03 | Conversion ratio other than one | 2026-03-31 | USD | 0 | Test case |
| S04 | Two events at one value | 2026-03-31 | USD | 0 | Test case |
| S05 | Equal rank, not enough money | 2026-03-31 | USD | 0 | Test case |
| S06 | Capped participation in each zone | 2026-03-31 | USD | 0 | Test case |
| S07 | Uncapped participation | 2026-03-31 | USD | 0 | Test case |
| S08 | Cumulative dividend, before and after it stops | 2026-01-15 | USD | 0 | Test case |
| S09 | Warrant on preferred that converts 2 for 1 | 2026-03-31 | USD | 0 | Test case |
| S10 | Warrant on capped preferred, strike above the preference | 2026-03-31 | USD | 0 | Test case |
| S11 | Small solve to a package price | 2026-03-31 | USD | 0.2 | Test case |

**Sheet: Inputs\_Scenarios**

| case\_id | scenario\_id | exit\_date | term\_years | volatility | rate\_mode | rate\_value | curve\_date | equity\_mode | equity\_value | source |
|---|---|---|---|---|---|---|---|---|---|---|
| MCK | BASE | 2028-09-30 | 2.5 | 0.65 | curve |   | 2026-03-31 | solve |   | Goldberg email, April 10, 2026. Curve: Inputs\_Curve row 2026-03-31, a test fixture, not the published curve |
| MCK | EARLY | 2027-09-30 | 1.5 | 0.7 | curve |   | 2026-03-31 | solve |   | Goldberg email, April 10, 2026. Curve: Inputs\_Curve row 2026-03-31, a test fixture, not the published curve |
| MCK-HAND | X50M | 2028-09-30 | 2.5 | 0.001 | typed\_continuous | 0 |   | typed | 50000000 | Test case |
| MCK-HAND | X120M | 2028-09-30 | 2.5 | 0.001 | typed\_continuous | 0 |   | typed | 120000000 | Test case |
| RR-01 | ISSUED | 2028-09-30 | 3 | 0.55 | typed\_par\_yield | 0.0362 |   | typed | 8200000 | Workbook v4.2, Inputs sheet. Exit date set at the valuation date plus three years; the workbook gives only the term |
| RR-02 | WORKBOOK | 2028-09-30 | 3 | 0.55 | typed\_continuous | 0.0362 |   | typed | 8200000 | As RR-01, but the workbook fed 3.62% to the formula unconverted, so this case does too |
| S01 | A | 2028-03-31 | 2 | 0.5 | typed\_continuous | 0.04 |   | typed | 10000000 | Test case |
| S02 | A | 2028-03-31 | 2 | 0.6 | typed\_continuous | 0.04 |   | typed | 6000000 | Test case |
| S03 | A | 2028-03-31 | 2 | 0.6 | typed\_continuous | 0.04 |   | typed | 5000000 | Test case |
| S04 | A | 2028-03-31 | 2 | 0.6 | typed\_continuous | 0.04 |   | typed | 5000000 | Test case |
| S05 | A | 2028-03-31 | 2 | 0.001 | typed\_continuous | 0 |   | typed | 1500000 | Test case |
| S06 | SHARING | 2028-03-31 | 2 | 0.001 | typed\_continuous | 0 |   | typed | 2000000 | Test case |
| S06 | CAPPED | 2028-03-31 | 2 | 0.001 | typed\_continuous | 0 |   | typed | 4000000 | Test case |
| S06 | CONVERTED | 2028-03-31 | 2 | 0.001 | typed\_continuous | 0 |   | typed | 6000000 | Test case |
| S06 | OPM | 2028-03-31 | 2 | 0.6 | typed\_continuous | 0.04 |   | typed | 4000000 | Test case |
| S07 | A | 2028-03-31 | 2 | 0.6 | typed\_continuous | 0.04 |   | typed | 4000000 | Test case |
| S08 | BEFORE | 2027-01-15 | 1 | 0.6 | typed\_continuous | 0.04 |   | typed | 4000000 | Test case |
| S08 | AFTER | 2029-01-15 | 3 | 0.6 | typed\_continuous | 0.04 |   | typed | 4000000 | Test case |
| S09 | A | 2028-03-31 | 2 | 0.6 | typed\_continuous | 0.04 |   | typed | 2000000 | Test case |
| S10 | A | 2028-03-31 | 2 | 0.6 | typed\_continuous | 0.04 |   | typed | 4000000 | Test case |
| S11 | A | 2028-03-31 | 2 | 0.6 | typed\_continuous | 0.04 |   | solve |   | Test case |

**Sheet: Inputs\_Curve**

| date | 1M | 3M | 6M | 1Y | 2Y | 3Y | 5Y | 7Y | 10Y | 20Y | 30Y |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-03-02 | 3.73 | 3.72 | 3.71 | 3.69 | 3.75 | 3.87 | 4.03 | 4.19 | 4.34 | 4.91 | 4.93 |
| 2026-03-03 | 3.78 | 3.75 | 3.76 | 3.68 | 3.76 | 3.89 | 4.08 | 4.16 | 4.37 | 4.91 | 4.92 |
| 2026-03-04 | 3.73 | 3.71 | 3.71 | 3.67 | 3.78 | 3.86 | 4.05 | 4.21 | 4.33 | 4.9 | 4.93 |
| 2026-03-05 | 3.75 | 3.77 | 3.69 | 3.68 | 3.75 | 3.88 | 4.07 | 4.21 | 4.35 | 4.89 | 4.95 |
| 2026-03-06 | 3.8 | 3.71 | 3.67 | 3.65 | 3.73 | 3.89 | 4.05 | 4.2 | 4.37 | 4.9 | 4.96 |
| 2026-03-09 | 3.76 | 3.74 | 3.74 | 3.71 | 3.76 | 3.87 | 4.02 | 4.25 | 4.38 | 4.88 | 4.94 |
| 2026-03-10 | 3.76 | 3.71 | 3.7 | 3.7 | 3.76 | 3.87 | 4.05 | 4.18 | 4.28 | 4.89 | 4.93 |
| 2026-03-11 | 3.73 | 3.76 | 3.73 | 3.68 | 3.74 | 3.83 | 4.01 | 4.16 | 4.34 | 4.93 | 4.96 |
| 2026-03-12 | 3.77 | 3.7 | 3.75 | 3.69 | 3.68 | 3.9 | 4.02 | 4.21 | 4.34 | 4.86 | 4.92 |
| 2026-03-13 | 3.73 | 3.76 | 3.72 | 3.68 | 3.82 | 3.88 | 4.08 | 4.1 | 4.32 | 4.9 | 4.99 |
| 2026-03-16 | 3.73 | 3.74 | 3.73 | 3.75 | 3.77 | 3.89 | 4.08 | 4.14 | 4.34 | 4.87 | 4.95 |
| 2026-03-17 | 3.81 | 3.76 | 3.71 | 3.68 | 3.75 | 3.85 | 4.02 | 4.18 | 4.32 | 4.89 | 4.93 |
| 2026-03-18 | 3.79 | 3.73 | 3.69 | 3.7 | 3.76 | 3.85 | 4.04 | 4.2 | 4.33 | 4.87 | 4.95 |
| 2026-03-19 | 3.74 | 3.71 | 3.72 | 3.72 | 3.75 | 3.91 | 4.03 | 4.16 | 4.34 | 4.9 | 4.95 |
| 2026-03-20 | 3.76 | 3.74 | 3.75 | 3.7 | 3.79 | 3.87 | 4.02 | 4.19 | 4.35 | 4.9 | 4.92 |
| 2026-03-23 | 3.74 | 3.71 | 3.71 | 3.71 | 3.74 | 3.87 | 3.96 | 4.18 | 4.33 | 4.88 | 4.97 |
| 2026-03-24 | 3.76 | 3.74 | 3.71 | 3.7 | 3.73 | 3.88 | 4.03 | 4.14 | 4.33 | 4.87 | 4.93 |
| 2026-03-25 | 3.77 | 3.7 | 3.76 | 3.67 | 3.75 | 3.86 | 3.99 | 4.16 | 4.36 | 4.91 | 4.92 |
| 2026-03-26 | 3.73 | 3.67 | 3.67 | 3.69 | 3.72 | 3.9 | 4 | 4.13 | 4.31 | 4.88 | 4.95 |
| 2026-03-27 | 3.75 | 3.68 | 3.73 | 3.71 | 3.75 | 3.83 | 4.08 | 4.19 | 4.35 | 4.85 | 4.92 |
| 2026-03-30 | 3.74 | 3.74 | 3.69 | 3.68 | 3.71 | 3.86 | 3.99 | 4.16 | 4.32 | 4.9 | 4.9 |
| 2026-03-31 | 3.74 | 3.72 | 3.7 | 3.68 | 3.74 | 3.86 | 4.01 | 4.16 | 4.31 | 4.88 | 4.92 |
| 2026-04-01 | 3.7 | 3.73 | 3.7 | 3.68 | 3.72 | 3.87 | 4.01 | 4.16 | 4.27 | 4.91 | 4.98 |
| 2026-04-02 | 3.78 | 3.7 | 3.71 | 3.69 | 3.73 | 3.87 | 3.98 | 4.15 | 4.29 | 4.89 | 4.93 |
| 2026-04-06 | 3.76 | 3.68 | 3.69 | 3.64 | 3.78 | 3.81 | 4.01 | 4.14 | 4.29 | 4.87 | 4.88 |
| 2026-04-07 | 3.74 | 3.7 | 3.76 | 3.63 | 3.73 | 3.89 | 4.03 | 4.17 | 4.26 | 4.89 | 4.9 |
| 2026-04-08 | 3.8 | 3.7 | 3.72 | 3.62 | 3.71 | 3.84 | 3.99 | 4.18 | 4.29 | 4.91 | 4.9 |
| 2026-04-09 | 3.78 | 3.69 | 3.71 | 3.64 | 3.76 | 3.85 | 3.97 | 4.19 | 4.29 | 4.86 | 4.91 |
| 2026-04-10 | 3.79 | 3.71 | 3.72 | 3.69 | 3.7 | 3.82 | 4.02 | 4.17 | 4.29 | 4.84 | 4.91 |

**Sheet: Inputs\_Solve**

| case\_id | instrument\_id | quantity | total\_price\_for\_all\_rows | closing\_date | note |
|---|---|---|---|---|---|
| MCK | C1 | 2000000 | 6000000 | 2026-03-17 | INV-09 paid \$4,000,002.00 and INV-10 \$1,999,998.00 (closing memo 2). Price is for both rows together. |
| MCK | CW | 400000 | 6000000 | 2026-03-17 | Warrants issued to the same buyers for no additional consideration (closing memo 4). The total is repeated on each row, not added. |
| S11 | N | 500000 | 1000000 | 2026-03-01 | Test case |
| S11 | W | 100000 | 1000000 | 2026-03-01 | Test case |

**Sheet: Exp\_Breakpoints**

| case\_id | scenario\_id | tranche | common\_value\_per\_share | breakpoint | starts | stops | event | total\_units\_or\_dollars | call\_value | tranche\_value |
|---|---|---|---|---|---|---|---|---|---|---|
| MCK | BASE | 1 | 0 | 0 | C1;C2 |   | Series C-1 and Series C-2 preferences, equal rank | 10050000 | 19,339,667.09 | 7,421,253.89 |
| MCK | BASE | 2 | 0 | 10050000 | B |   | Series B preference | 12,603,945.21 | 11,918,413.20 | 4,699,189.87 |
| MCK | BASE | 3 | 0 | 22,653,945.21 | SEED;A |   | Series Seed and Series A preferences, equal rank | 6000000 | 7,219,223.33 | 1,332,525.80 |
| MCK | BASE | 4 | 0 | 28,653,945.21 | COM;A;PW |   | Common starts sharing; Series A starts participating; Series A warrant PW-01 is exercised | 8645000 | 5,886,697.53 | 16526.9 |
| MCK | BASE | 5 | 0.01 | 28,740,395.21 | CW |   | Common warrants CW-01, CW-02 exercise | 9045000 | 5,870,170.61 | 234666 |
| MCK | BASE | 6 | 0.15 | 30,006,695.21 | OPT015 |   | Options at \$0.15 exercise | 9457000 | 5,635,504.88 | 479406 |
| MCK | BASE | 7 | 0.45 | 32,843,795.21 | OPT045 |   | Options at \$0.45 exercise | 9843000 | 5,156,098.91 | 507751 |
| MCK | BASE | 8 | 0.8 | 36,288,845.21 | SEED |   | Series Seed converts | 11343000 | 4,648,347.93 | 434815 |
| MCK | BASE | 9 | 1.1 | 39,691,745.21 | OPT110 |   | Options at \$1.10 exercise | 11671500 | 4,213,532.71 | 644499 |
| MCK | BASE | 10 | 1.62 | 45,760,925.21 | OPT162 |   | Options at \$1.62 exercise | 11942500 | 3,569,033.40 | 665474 |
| MCK | BASE | 11 | 2.3 | 53,881,825.21 | OPT230 |   | Options at \$2.30 exercise | 12136500 | 2,903,559.18 | 525676 |
| MCK | BASE | 12 | 3 | 62,377,375.21 | C2 | A;PW | Series A stops: cap reached; Series C-2 converts; Series A warrant PW-01 stops: capped with its class | 10526500 | 2,377,883.57 | 378119 |
| MCK | BASE | 13 | 3.75 | 70,272,250.21 | C1 |   | Series C-1 converts | 12526500 | 1,999,764.81 | 539654 |
| MCK | BASE | 14 | 5 | 85,930,375.21 | A;PW |   | Series A converts and shares again; Series A warrant PW-01 shares again | 14986500 | 1,460,110.32 | 473723 |
| MCK | BASE | 15 | 6.4725 | 107,998,685.75 | B |   | Series B converts | 16,933,793.26 | 986388 | 986388 |
| MCK | EARLY | 1 | 0 | 0 | C1;C2 |   | Series C-1 and Series C-2 preferences, equal rank | 10050000 | 15,866,177.46 | 7,811,144.36 |
| MCK | EARLY | 2 | 0 | 10050000 | B |   | Series B preference | 12,104,876.71 | 8,055,033.09 | 4,195,438.84 |
| MCK | EARLY | 3 | 0 | 22,154,876.71 | SEED;A |   | Series Seed and Series A preferences, equal rank | 6000000 | 3,859,594.25 | 1,050,835.83 |
| MCK | EARLY | 4 | 0 | 28,154,876.71 | COM;A;PW |   | Common starts sharing; Series A starts participating; Series A warrant PW-01 is exercised | 8645000 | 2,808,758.43 | 12297 |
| MCK | EARLY | 5 | 0.01 | 28,241,326.71 | CW |   | Common warrants CW-01, CW-02 exercise | 9045000 | 2,796,461.38 | 172556 |
| MCK | EARLY | 6 | 0.15 | 29,507,626.71 | OPT015 |   | Options at \$0.15 exercise | 9457000 | 2,623,905.60 | 340318 |
| MCK | EARLY | 7 | 0.45 | 32,344,726.71 | OPT045 |   | Options at \$0.45 exercise | 9843000 | 2,283,587.51 | 341808 |
| MCK | EARLY | 8 | 0.8 | 35,789,776.71 | SEED |   | Series Seed converts | 11343000 | 1,941,779.87 | 276683 |
| MCK | EARLY | 9 | 1.1 | 39,192,676.71 | OPT110 |   | Options at \$1.10 exercise | 11671500 | 1,665,096.63 | 381221 |
| MCK | EARLY | 10 | 1.62 | 45,261,856.71 | OPT162 |   | Options at \$1.62 exercise | 11942500 | 1,283,875.53 | 354687 |
| MCK | EARLY | 11 | 2.3 | 53,382,756.71 | OPT230 |   | Options at \$2.30 exercise | 12136500 | 929188 | 249677 |
| MCK | EARLY | 12 | 3 | 61,878,306.71 | C2 | A;PW | Series A stops: cap reached; Series C-2 converts; Series A warrant PW-01 stops: capped with its class | 10526500 | 679512 | 161445 |
| MCK | EARLY | 13 | 3.75 | 69,773,181.71 | C1 |   | Series C-1 converts | 12526500 | 518067 | 201430 |
| MCK | EARLY | 14 | 5 | 85,431,306.71 | A;PW |   | Series A converts and shares again; Series A warrant PW-01 shares again | 14986500 | 316636 | 126920 |
| MCK | EARLY | 15 | 6.2163 | 103,658,752.55 | B |   | Series B converts | 16,933,793.26 | 189717 | 189717 |
| MCK-HAND | X50M | 1 | 0 | 0 | C1;C2 |   | Series C-1 and Series C-2 preferences, equal rank | 10050000 | 50000000 | 10050000 |
| MCK-HAND | X50M | 2 | 0 | 10050000 | B |   | Series B preference | 12,603,945.21 | 39950000 | 12,603,945.21 |
| MCK-HAND | X50M | 3 | 0 | 22,653,945.21 | SEED;A |   | Series Seed and Series A preferences, equal rank | 6000000 | 27,346,054.79 | 6000000 |
| MCK-HAND | X50M | 4 | 0 | 28,653,945.21 | COM;A;PW |   | Common starts sharing; Series A starts participating; Series A warrant PW-01 is exercised | 8645000 | 21,346,054.79 | 86450 |
| MCK-HAND | X50M | 5 | 0.01 | 28,740,395.21 | CW |   | Common warrants CW-01, CW-02 exercise | 9045000 | 21,259,604.79 | 1266300 |
| MCK-HAND | X50M | 6 | 0.15 | 30,006,695.21 | OPT015 |   | Options at \$0.15 exercise | 9457000 | 19,993,304.79 | 2837100 |
| MCK-HAND | X50M | 7 | 0.45 | 32,843,795.21 | OPT045 |   | Options at \$0.45 exercise | 9843000 | 17,156,204.79 | 3445050 |
| MCK-HAND | X50M | 8 | 0.8 | 36,288,845.21 | SEED |   | Series Seed converts | 11343000 | 13,711,154.79 | 3402900 |
| MCK-HAND | X50M | 9 | 1.1 | 39,691,745.21 | OPT110 |   | Options at \$1.10 exercise | 11671500 | 10,308,254.79 | 6069180 |
| MCK-HAND | X50M | 10 | 1.62 | 45,760,925.21 | OPT162 |   | Options at \$1.62 exercise | 11942500 | 4,239,074.79 | 4,239,074.79 |
| MCK-HAND | X50M | 11 | 2.3 | 53,881,825.21 | OPT230 |   | Options at \$2.30 exercise | 12136500 | 0 | 0 |
| MCK-HAND | X50M | 12 | 3 | 62,377,375.21 | C2 | A;PW | Series A stops: cap reached; Series C-2 converts; Series A warrant PW-01 stops: capped with its class | 10526500 | 0 | 0 |
| MCK-HAND | X50M | 13 | 3.75 | 70,272,250.21 | C1 |   | Series C-1 converts | 12526500 | 0 | 0 |
| MCK-HAND | X50M | 14 | 5 | 85,930,375.21 | A;PW |   | Series A converts and shares again; Series A warrant PW-01 shares again | 14986500 | 0 | 0 |
| MCK-HAND | X50M | 15 | 6.4725 | 107,998,685.75 | B |   | Series B converts | 16,933,793.26 | 0 | 0 |
| MCK-HAND | X120M | 1 | 0 | 0 | C1;C2 |   | Series C-1 and Series C-2 preferences, equal rank | 10050000 | 120000000 | 10050000 |
| MCK-HAND | X120M | 2 | 0 | 10050000 | B |   | Series B preference | 12,603,945.21 | 109950000 | 12,603,945.21 |
| MCK-HAND | X120M | 3 | 0 | 22,653,945.21 | SEED;A |   | Series Seed and Series A preferences, equal rank | 6000000 | 97,346,054.79 | 6000000 |
| MCK-HAND | X120M | 4 | 0 | 28,653,945.21 | COM;A;PW |   | Common starts sharing; Series A starts participating; Series A warrant PW-01 is exercised | 8645000 | 91,346,054.79 | 86450 |
| MCK-HAND | X120M | 5 | 0.01 | 28,740,395.21 | CW |   | Common warrants CW-01, CW-02 exercise | 9045000 | 91,259,604.79 | 1266300 |
| MCK-HAND | X120M | 6 | 0.15 | 30,006,695.21 | OPT015 |   | Options at \$0.15 exercise | 9457000 | 89,993,304.79 | 2837100 |
| MCK-HAND | X120M | 7 | 0.45 | 32,843,795.21 | OPT045 |   | Options at \$0.45 exercise | 9843000 | 87,156,204.79 | 3445050 |
| MCK-HAND | X120M | 8 | 0.8 | 36,288,845.21 | SEED |   | Series Seed converts | 11343000 | 83,711,154.79 | 3402900 |
| MCK-HAND | X120M | 9 | 1.1 | 39,691,745.21 | OPT110 |   | Options at \$1.10 exercise | 11671500 | 80,308,254.79 | 6069180 |
| MCK-HAND | X120M | 10 | 1.62 | 45,760,925.21 | OPT162 |   | Options at \$1.62 exercise | 11942500 | 74,239,074.79 | 8120900 |
| MCK-HAND | X120M | 11 | 2.3 | 53,881,825.21 | OPT230 |   | Options at \$2.30 exercise | 12136500 | 66,118,174.79 | 8495550 |
| MCK-HAND | X120M | 12 | 3 | 62,377,375.21 | C2 | A;PW | Series A stops: cap reached; Series C-2 converts; Series A warrant PW-01 stops: capped with its class | 10526500 | 57,622,624.79 | 7894875 |
| MCK-HAND | X120M | 13 | 3.75 | 70,272,250.21 | C1 |   | Series C-1 converts | 12526500 | 49,727,749.79 | 15658125 |
| MCK-HAND | X120M | 14 | 5 | 85,930,375.21 | A;PW |   | Series A converts and shares again; Series A warrant PW-01 shares again | 14986500 | 34,069,624.79 | 22,068,310.55 |

… (66 more rows in the original file)

**Sheet: Exp\_Sharing**

| case\_id | scenario\_id | tranche | instrument\_id | units\_or\_dollars | percent |
|---|---|---|---|---|---|
| MCK | BASE | 1 | C1 | 7500000 | 0.7463 |
| MCK | BASE | 1 | C2 | 2550000 | 0.2537 |
| MCK | BASE | 2 | B | 12,603,945.21 | 1 |
| MCK | BASE | 3 | SEED | 1200000 | 0.2 |
| MCK | BASE | 3 | A | 4800000 | 0.8 |
| MCK | BASE | 4 | COM | 6185000 | 0.7154 |
| MCK | BASE | 4 | A | 2400000 | 0.2776 |
| MCK | BASE | 4 | PW | 60000 | 0.0069 |
| MCK | BASE | 5 | COM | 6185000 | 0.6838 |
| MCK | BASE | 5 | A | 2400000 | 0.2653 |
| MCK | BASE | 5 | CW | 400000 | 0.0442 |
| MCK | BASE | 5 | PW | 60000 | 0.0066 |
| MCK | BASE | 6 | COM | 6185000 | 0.654 |
| MCK | BASE | 6 | A | 2400000 | 0.2538 |
| MCK | BASE | 6 | CW | 400000 | 0.0423 |
| MCK | BASE | 6 | OPT015 | 412000 | 0.0436 |
| MCK | BASE | 6 | PW | 60000 | 0.0063 |
| MCK | BASE | 7 | COM | 6185000 | 0.6284 |
| MCK | BASE | 7 | A | 2400000 | 0.2438 |
| MCK | BASE | 7 | CW | 400000 | 0.0406 |
| MCK | BASE | 7 | OPT015 | 412000 | 0.0419 |
| MCK | BASE | 7 | OPT045 | 386000 | 0.0392 |
| MCK | BASE | 7 | PW | 60000 | 0.0061 |
| MCK | BASE | 8 | COM | 6185000 | 0.5453 |
| MCK | BASE | 8 | SEED | 1500000 | 0.1322 |
| MCK | BASE | 8 | A | 2400000 | 0.2116 |
| MCK | BASE | 8 | CW | 400000 | 0.0353 |
| MCK | BASE | 8 | OPT015 | 412000 | 0.0363 |
| MCK | BASE | 8 | OPT045 | 386000 | 0.034 |
| MCK | BASE | 8 | PW | 60000 | 0.0053 |
| MCK | BASE | 9 | COM | 6185000 | 0.5299 |
| MCK | BASE | 9 | SEED | 1500000 | 0.1285 |
| MCK | BASE | 9 | A | 2400000 | 0.2056 |
| MCK | BASE | 9 | CW | 400000 | 0.0343 |
| MCK | BASE | 9 | OPT015 | 412000 | 0.0353 |
| MCK | BASE | 9 | OPT045 | 386000 | 0.0331 |
| MCK | BASE | 9 | OPT110 | 328500 | 0.0281 |
| MCK | BASE | 9 | PW | 60000 | 0.0051 |
| MCK | BASE | 10 | COM | 6185000 | 0.5179 |
| MCK | BASE | 10 | SEED | 1500000 | 0.1256 |
| MCK | BASE | 10 | A | 2400000 | 0.201 |
| MCK | BASE | 10 | CW | 400000 | 0.0335 |
| MCK | BASE | 10 | OPT015 | 412000 | 0.0345 |
| MCK | BASE | 10 | OPT045 | 386000 | 0.0323 |
| MCK | BASE | 10 | OPT110 | 328500 | 0.0275 |
| MCK | BASE | 10 | OPT162 | 271000 | 0.0227 |
| MCK | BASE | 10 | PW | 60000 | 0.005 |
| MCK | BASE | 11 | COM | 6185000 | 0.5096 |
| MCK | BASE | 11 | SEED | 1500000 | 0.1236 |
| MCK | BASE | 11 | A | 2400000 | 0.1978 |
| MCK | BASE | 11 | CW | 400000 | 0.033 |
| MCK | BASE | 11 | OPT015 | 412000 | 0.0339 |
| MCK | BASE | 11 | OPT045 | 386000 | 0.0318 |
| MCK | BASE | 11 | OPT110 | 328500 | 0.0271 |
| MCK | BASE | 11 | OPT162 | 271000 | 0.0223 |
| MCK | BASE | 11 | OPT230 | 194000 | 0.016 |
| MCK | BASE | 11 | PW | 60000 | 0.0049 |
| MCK | BASE | 12 | COM | 6185000 | 0.5876 |
| MCK | BASE | 12 | SEED | 1500000 | 0.1425 |

… (463 more rows in the original file)

**Sheet: Exp\_Values**

| case\_id | scenario\_id | instrument\_id | units | value\_total | value\_per\_unit | dlom | value\_per\_unit\_after\_dlom |
|---|---|---|---|---|---|---|---|
| MCK | BASE | COM | 6185000 | 3,040,456.79 | 0.4916 | 0.25 | 0.3687 |
| MCK | BASE | SEED | 1500000 | 808682 | 0.5391 | 0 | 0.5391 |
| MCK | BASE | A | 2400000 | 2,056,221.99 | 0.8568 | 0 | 0.8568 |
| MCK | BASE | B | 1800000 | 4,812,619.03 | 2.6737 | 0 | 2.6737 |
| MCK | BASE | C1 | 2000000 | 5,804,130.46 | 2.9021 | 0 | 2.9021 |
| MCK | BASE | C2 | 850000 | 2,026,536.82 | 2.3842 | 0 | 2.3842 |
| MCK | BASE | CW | 400000 | 195870 | 0.4897 | 0 | 0.4897 |
| MCK | BASE | OPT015 | 412000 | 191057 | 0.4637 | 0 | 0.4637 |
| MCK | BASE | OPT045 | 386000 | 159432 | 0.413 | 0 | 0.413 |
| MCK | BASE | OPT110 | 328500 | 106144 | 0.3231 | 0 | 0.3231 |
| MCK | BASE | OPT162 | 271000 | 72600.4 | 0.2679 | 0 | 0.2679 |
| MCK | BASE | OPT230 | 194000 | 41161.9 | 0.2122 | 0 | 0.2122 |
| MCK | BASE | PW | 60000 | 24755 | 0.4126 | 0 | 0.4126 |
| MCK | EARLY | COM | 6185000 | 1,543,951.50 | 0.2496 | 0.25 | 0.1872 |
| MCK | EARLY | SEED | 1500000 | 447792 | 0.2985 | 0 | 0.2985 |
| MCK | EARLY | A | 2400000 | 1,364,375.15 | 0.5685 | 0 | 0.5685 |
| MCK | EARLY | B | 1800000 | 4,217,255.20 | 2.3429 | 0 | 2.3429 |
| MCK | EARLY | C1 | 2000000 | 5,900,717.63 | 2.9504 | 0 | 2.9504 |
| MCK | EARLY | C2 | 850000 | 2,025,358.41 | 2.3828 | 0 | 2.3828 |
| MCK | EARLY | CW | 400000 | 99282.4 | 0.2482 | 0 | 0.2482 |
| MCK | EARLY | OPT015 | 412000 | 94400.9 | 0.2291 | 0 | 0.2291 |
| MCK | EARLY | OPT045 | 386000 | 74553 | 0.1931 | 0 | 0.1931 |
| MCK | EARLY | OPT110 | 328500 | 44027 | 0.134 | 0 | 0.134 |
| MCK | EARLY | OPT162 | 271000 | 27469 | 0.1014 | 0 | 0.1014 |
| MCK | EARLY | OPT230 | 194000 | 13902.4 | 0.0717 | 0 | 0.0717 |
| MCK | EARLY | PW | 60000 | 13092.7 | 0.2182 | 0 | 0.2182 |
| MCK-HAND | X50M | COM | 6185000 | 12,215,109.47 | 1.975 | 0 | 1.975 |
| MCK-HAND | X50M | SEED | 1500000 | 2,962,435.60 | 1.975 | 0 | 1.975 |
| MCK-HAND | X50M | A | 2400000 | 9,539,896.97 | 3.975 | 0 | 3.975 |
| MCK-HAND | X50M | B | 1800000 | 12,603,945.21 | 7.0022 | 0 | 7.0022 |
| MCK-HAND | X50M | C1 | 2000000 | 7500000 | 3.75 | 0 | 3.75 |
| MCK-HAND | X50M | C2 | 850000 | 2550000 | 3 | 0 | 3 |
| MCK-HAND | X50M | CW | 400000 | 785983 | 1.965 | 0 | 1.965 |
| MCK-HAND | X50M | OPT015 | 412000 | 751882 | 1.825 | 0 | 1.825 |
| MCK-HAND | X50M | OPT045 | 386000 | 588633 | 1.525 | 0 | 1.525 |
| MCK-HAND | X50M | OPT110 | 328500 | 287423 | 0.875 | 0 | 0.875 |
| MCK-HAND | X50M | OPT162 | 271000 | 96193.4 | 0.355 | 0 | 0.355 |
| MCK-HAND | X50M | OPT230 | 194000 | 0 | 0 | 0 | 0 |
| MCK-HAND | X50M | PW | 60000 | 118497 | 1.975 | 0 | 1.975 |
| MCK-HAND | X120M | COM | 6185000 | 44,416,128.82 | 7.1813 | 0 | 7.1813 |
| MCK-HAND | X120M | SEED | 1500000 | 10,771,898.66 | 7.1813 | 0 | 7.1813 |
| MCK-HAND | X120M | A | 2400000 | 17,235,037.86 | 7.1813 | 0 | 7.1813 |
| MCK-HAND | X120M | B | 1800000 | 13,984,030.46 | 7.7689 | 0 | 7.7689 |
| MCK-HAND | X120M | C1 | 2000000 | 14,362,531.55 | 7.1813 | 0 | 7.1813 |
| MCK-HAND | X120M | C2 | 850000 | 6,104,075.91 | 7.1813 | 0 | 7.1813 |
| MCK-HAND | X120M | CW | 400000 | 2,868,506.31 | 7.1713 | 0 | 7.1713 |
| MCK-HAND | X120M | OPT015 | 412000 | 2,896,881.50 | 7.0313 | 0 | 7.0313 |
| MCK-HAND | X120M | OPT045 | 386000 | 2,598,268.59 | 6.7313 | 0 | 6.7313 |
| MCK-HAND | X120M | OPT110 | 328500 | 1,997,695.81 | 6.0813 | 0 | 6.0813 |
| MCK-HAND | X120M | OPT162 | 271000 | 1,507,103.03 | 5.5613 | 0 | 5.5613 |
| MCK-HAND | X120M | OPT230 | 194000 | 946966 | 4.8813 | 0 | 4.8813 |
| MCK-HAND | X120M | PW | 60000 | 310876 | 5.1813 | 0 | 5.1813 |
| RR-01 | ISSUED | COM | 4800000 | 3,346,873.09 | 0.6973 | 0.25 | 0.5229 |
| RR-01 | ISSUED | SEED | 1400000 | 1,103,360.19 | 0.7881 | 0 | 0.7881 |
| RR-01 | ISSUED | A | 2200000 | 3,095,653.70 | 1.4071 | 0 | 1.4071 |
| RR-01 | ISSUED | OPT012 | 650000 | 410371 | 0.6313 | 0 | 0.6313 |
| RR-01 | ISSUED | OPT038 | 480000 | 243742 | 0.5078 | 0 | 0.5078 |
| RR-02 | WORKBOOK | COM | 4800000 | 3,112,283.04 | 0.6484 | 0.25 | 0.4863 |
| RR-02 | WORKBOOK | SEED | 1400000 | 1,420,391.63 | 1.0146 | 0 | 1.0146 |

… (39 more rows in the original file)

**Sheet: Exp\_Summary**

| case\_id | scenario\_id | rate\_continuous | equity\_value | total\_allocated | solve\_model\_value | solve\_difference | common\_per\_share | common\_after\_dlom | concluded\_per\_share |
|---|---|---|---|---|---|---|---|---|---|
| MCK | BASE | 0.0376 | 19,339,667.09 | 19,339,667.09 | 6000000 | 0 | 0.4916 | 0.3687 | 0.37 |
| MCK | EARLY | 0.0368 | 15,866,177.46 | 15,866,177.46 | 6000000 | 0 | 0.2496 | 0.1872 | 0.19 |
| MCK-HAND | X50M | 0 | 50000000 | 50000000 |   |   | 1.975 | 1.975 | 1.97 |
| MCK-HAND | X120M | 0 | 120000000 | 120000000 |   |   | 7.1813 | 7.1813 | 7.18 |
| RR-01 | ISSUED | 0.0359 | 8200000 | 8200000 |   |   | 0.6973 | 0.5229 | 0.52 |
| RR-02 | WORKBOOK | 0.0362 | 8200000 | 8200000 |   |   | 0.6484 | 0.4863 | 0.49 |
| S01 | A | 0.04 | 10000000 | 10000000 |   |   | 9.0492 | 9.0492 | 9.05 |
| S02 | A | 0.04 | 6000000 | 6000000 |   |   | 2.6188 | 2.6188 | 2.62 |
| S03 | A | 0.04 | 5000000 | 5000000 |   |   | 2.7676 | 2.7676 | 2.77 |
| S04 | A | 0.04 | 5000000 | 5000000 |   |   | 2.9084 | 2.9084 | 2.91 |
| S05 | A | 0 | 1500000 | 1500000 |   |   | 0 | 0 | 0 |
| S06 | SHARING | 0 | 2000000 | 2000000 |   |   | 1 | 1 | 1 |
| S06 | CAPPED | 0 | 4000000 | 4000000 |   |   | 2.5 | 2.5 | 2.5 |
| S06 | CONVERTED | 0 | 6000000 | 6000000 |   |   | 4 | 4 | 4 |
| S06 | OPM | 0.04 | 4000000 | 4000000 |   |   | 2.4748 | 2.4748 | 2.47 |
| S07 | A | 0.04 | 4000000 | 4000000 |   |   | 2.3602 | 2.3602 | 2.36 |
| S08 | BEFORE | 0.04 | 4000000 | 4000000 |   |   | 2.2714 | 2.2714 | 2.27 |
| S08 | AFTER | 0.04 | 4000000 | 4000000 |   |   | 2.186 | 2.186 | 2.19 |
| S09 | A | 0.04 | 2000000 | 2000000 |   |   | 0.9311 | 0.9311 | 0.93 |
| S10 | A | 0.04 | 4000000 | 4000000 |   |   | 2.4171 | 2.4171 | 2.42 |
| S11 | A | 0.04 | 1,937,219.91 | 1,937,219.91 | 1000000 | 0 | 0.9372 | 0.7498 | 0.75 |

**Sheet: Exp\_Rates**

| test\_id | curve\_date | term\_years | par\_yield | rate\_continuous | expected\_error | note |
|---|---|---|---|---|---|---|
| RATE-1 | 2026-03-31 | 2.5 | 0.038 | 0.0376 |   | McKenzie BASE. Half way between 2Y 3.74 and 3Y 3.86 |
| RATE-2 | 2026-03-31 | 1.5 | 0.0371 | 0.0368 |   | McKenzie EARLY. Half way between 1Y 3.68 and 2Y 3.74 |
| RATE-3 | 2026-03-31 | 3 | 0.0386 | 0.0382 |   | Exactly on a maturity |
| RATE-4 | 2026-03-31 | 4 | 0.0394 | 0.039 |   | Half way between 3Y 3.86 and 5Y 4.01. Fails if the yield is rounded to two decimals |
| RATE-5 | 2026-03-31 | 0.75 | 0.0369 | 0.0366 |   | Half way between 6M 3.70 and 1Y 3.68 |
| RATE-6 | 2026-04-03 | 2.5 |   |   | V07 | No row for this date in the file. Do not fall back to another day |
| RATE-7 | 2026-03-31 | 31 |   |   | V08 | Beyond the longest maturity. Do not extrapolate |

… (9 more sheets in the original file: Exp\_Rounding, Exp\_Errors, Wrong\_Build, McK\_Derivation, McK\_BASE, McK\_EARLY, RowRiver, Small\_Cases, Compare)

## Equity\_Engine\_Requirements\_Specification.docx

[Open the file](output/Equity_Engine_Requirements_Specification.docx) · Word document, 57 KB

Version 1.0, April 15, 2026. **This page is for Patrick Butler.** The rest is for Hiroshi Mendez.

The first build is 84 of Hiroshi’s 90 hours and covers everything the May 8 McKenzie report needs. Two things you asked for cannot stand. The Carta import and the PDF exhibit do not fit in the 90 hours, and \$0.49 is the wrong answer for Row River. McKenzie figures below use the test rate curve; the report figures will differ.

##### Your decisions

|       | **Decision**                                                                                        | **What the numbers say**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | **By**     |
|-------|-----------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| **1** | Leave the Carta import and the PDF exhibit out of the first build                                   | McKenzie needs 84 hours. Adding the PDF (14) makes 98, the import (18) makes 102, both make 116. The PDF fits, at exactly 90, only if you give up the Excel results or the Series A warrant. The import fits, at exactly 90, only if you give up both the Excel results and the CSV template. Either way no hours are left for fixes. McKenzie’s auditors, Delling & Marsh, want a spreadsheet or data file and say they do not need a formatted exhibit. Until the import exists, a case is pasted into a template; McKenzie is 13 rows. **I have specified them as out. I recommend a second agreement for both, 32 hours, after May 8.**                                                                                                                                                                                                                   | Fri Apr 17 |
| **2** | Decide who tells Row River and Delling & Marsh that CR-2025-031 is wrong, and whether to reissue it | The answer is **\$0.52, not \$0.49**. One blank cell in Omar’s workbook (Capital H3) lets Series Seed share with common from the first dollar and also keep its preference. The workbook’s own note of the charter says it cannot. Common before the discount is \$0.6973, not \$0.6484: the report is 7% low, about \$235,000. The auditors’ February letter says they used the workbook as provided and built no allocation of their own, so their review does not test this. They now rebuild, with a 1% limit. Any option priced at \$0.49 was priced below value, which is a question for tax counsel. The Row River charter is not in the folder; have someone read it before you call. **The spec makes \$0.52 the test and \$0.49 a failure.** Have every report built on workbook 4.0 or later (since February 21, 2024) checked for the same blank. | Mon Apr 20 |
| **3** | Get one McKenzie exit case from their board, through Hector                                         | BASE gives **\$0.37** a common share and EARLY gives **\$0.19**. The engine shows both and does not average them (weighting is line E16, 18 hours, out). The report and the 310,000 options approved April 9 need one price. If the board has not chosen, you and Hector must decide what the report concludes.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | Wed May 6  |

##### What you should know

- **Series B no longer converts one for one.** George’s export says it does. The Series C closing cut its conversion price from \$5.00 to \$4.6218, because holders of only 22% of Series B signed the waiver. Each share now converts into 1.0818 common. Common value moves less than 0.1%, but the auditors will rebuild this.

- **Ask George and Sean Martin, by April 24,** to confirm three things: no other Series B waiver was signed by March 31; no declared dividend was unpaid that day; and counsel agrees \$4.6218. The charter required the company’s own certificate within 15 business days of closing, about April 7. George told Hector that nothing has changed.

- **The export is dated April 10.** I rolled the counts back to March 31: 6,185,000 common and 1,591,500 options. The options approved April 9 are left out.

- **Hiroshi suggested deferring the Series B dividend and the Series A warrant. Both are in,** under your rule on documents. Leaving out the dividend would raise BASE common by 10% and EARLY by 15%. The warrant (8 hours) moves common by 0.2% to 0.3%.

- **The Series C price bought two things:** a \$3.00 share and one fifth of a penny warrant. Solving to the share alone, as drafted, gives \$0.43 in BASE instead of \$0.37.

- **Where MM-07 is silent I have set the rule:** the Treasury yield is converted to a continuous rate (0.3% off common, no change to the cent), dividends run to the exit date, preferred warrants follow their class, and a solve can cover a package. MM-07 needs a revision before May 8 so the report follows the firm’s own method.

- **Six hours are held for fixes.** Hiroshi’s solve line (5 hours) is written as “one class to one price”. He must confirm by April 17 that it covers two instruments; any extra comes out of the six.

- **If the engine is not accepted by May 6,** the McKenzie sheets in the acceptance pack are live and can carry the report, with a named preparer and reviewer.

Approved for build: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### 1. What you are building

A Python package with a small desktop screen. It takes one company’s list of shares, options and warrants (the cap table), works out who is paid what at every level of company value, prices those levels as call options, and reports a value for each class. It runs on the office machines with no server. This document and the acceptance pack are complete: if something is not here, it is not in the build. If you find a gap, ask Patrick Butler; do not fill it with a default.

| **Line** | **Item**                            | **Hours** | **First build** | **What is in, or why it is out**                                                                                                                    |
|----------|-------------------------------------|-----------|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| E1       | Case file, screen, validation       | 12        | **In**          | Sections 4, 10, 11                                                                                                                                  |
| E2       | Cap table from a CSV template       | 4         | **In**          | Section 4. Paste or load; same columns as the case file                                                                                             |
| E3       | Import of the Carta-style export    | 18        | Out             | Over the 90 hours. Second agreement                                                                                                                 |
| E4       | Breakpoints                         | 16        | **In**          | Section 6                                                                                                                                           |
| E5       | Capped and uncapped participation   | 5         | **In**          | McKenzie Series A is capped                                                                                                                         |
| E6       | Cumulative dividends                | 6         | **In**          | McKenzie Series B has one. Not phase 2                                                                                                              |
| E7       | Warrants exercisable into preferred | 8         | **In**          | McKenzie PW-01. Not phase 2, and not your question 6 default                                                                                        |
| E8       | Tranche pricing and allocation      | 6         | **In**          | Section 7                                                                                                                                           |
| E9       | Backsolve                           | 5         | **In**          | Section 8. The target is a package of instruments, not one class. Confirm by April 17 that 5 hours covers it                                        |
| E10      | Rate curve file and interpolation   | 2         | **In**          | Section 5                                                                                                                                           |
| E11      | Stored run record and rerun         | 8         | **In**          | Section 11. The auditors require it                                                                                                                 |
| E12      | Results to Excel                    | 8         | **In**          | Section 11. The auditors take a spreadsheet                                                                                                         |
| E13      | PDF exhibit                         | 14        | Out             | Over the 90 hours. Second agreement                                                                                                                 |
| E14      | Anti-dilution calculator            | 7         | Out             | Conversion price is worked out by the analyst and typed in                                                                                          |
| E15      | Term and volatility grid            | 5         | Out             | Not needed. One case file holds both exit cases                                                                                                     |
| E16      | Scenario weighting                  | 18        | Out             | Show the cases side by side. Never average them                                                                                                     |
| E17      | Discount models                     | 9         | Out             | The discount is a typed percentage                                                                                                                  |
| E18      | Logins and permissions              | 10        | Out             | Names are typed on the run                                                                                                                          |
| E19      | Load the acceptance pack as tests   | 4         | **In**          | Section 14                                                                                                                                          |
|          | **First build**                     | **84**    |                 | 12 + 4 + 16 + 5 + 6 + 8 + 6 + 5 + 2 + 8 + 8 + 4. The 6 hours left under the ceiling are for acceptance fixes only; tell Patrick before you use them |

**Order.** Build E1 (loading and validation), E10, E4, E5, E6, E7, E8, E9 and E19 first, so that the pack runs before any screen work. Then E11, E12, E2 and the rest of E1. **Dates:** start Monday, April 20; first build Friday, May 1; all tests passing Wednesday, May 6; report run Thursday, May 7, on the published curve from Hector Goldberg; report due Friday, May 8.

#### 2. Your fourteen questions

| **\#** | **Topic**           | **Answer**                                                                                                                                                                                                | **See** |
|--------|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| **1**  | Case file           | **No defaults.** A missing field stops the run and names the instrument and field. Your guess (1x, non-participating, 1:1) would be wrong for four of McKenzie’s five preferred classes.                  | 4, 10   |
| **2**  | As-of date          | **Do not read Outstanding.** It is the April 10 position. Counts are those at the valuation date, worked out by the analyst and typed in the template.                                                    | 5       |
| **3**  | Conversion ratio    | **Do not read the Summary sheet.** Those ratios were last edited in June 2023. Ratio = issue price ÷ conversion price, both typed from the charter. Series B is 1.0818, not 1.                            | 5       |
| **4**  | Order of conversion | **Not by issue price.** A class converts when common reaches its preference ÷ its ratio. McKenzie’s order is Seed, C-2, C-1, A, B. By issue price you would get Seed, A, C-2, C-1, B.                     | 6       |
| **5**  | When to compute     | **On every run, for every scenario.** Never store breakpoints with a case. Series B’s dividend grows to the exit date, so McKenzie’s last breakpoint is \$107,998,686 in BASE and \$103,658,753 in EARLY. | 6       |
| **6**  | Preferred warrant   | **Not an option on common.** PW-01 buys a Series A share and is worth what that share pays above \$2.00. In BASE that is \$0.4126 a share; your default gives \$0.2351.                                   | 6       |
| **7**  | Equal breakpoints   | **Keep one breakpoint and apply every event at it.** McKenzie has two such points, at common \$0.00 and \$3.00. Dropping an event drops a holder.                                                         | 6       |
| **8**  | Interest rate       | Two decimals is how the curve is published. Do not round the interpolated yield. **Convert it to a continuous rate before you use it.**                                                                   | 5       |
| **9**  | Backsolve           | **Not C-1 alone at \$3.00.** Solve until C-1 plus the warrants its buyers received are worth the \$6,000,000 paid. Stop at a difference of \$0.01, not at a \$1,000 bracket.                              | 8       |
| **10** | Rounding            | **Never round inside the calculation.** Round once, for display. Rounding per-share values to cents would leave McKenzie’s classes \$18,607 short of total equity.                                        | 9       |
| **11** | Number type         | Double precision is right.                                                                                                                                                                                | 9       |
| **12** | Discount            | **Common only,** once, after the allocation. Not preferred, options or warrants, and not inside the solve.                                                                                                | 9       |
| **13** | Checks              | **Stop, do not warn.** A sum check is not enough: Row River passed it and was wrong. Check R05 is the one that catches that error.                                                                        | 10      |
| **14** | Golden test         | **Not the Row River workbook.** It has an error. The correct result is \$0.52. The acceptance pack is the golden test, with the tolerances in section 14.                                                 | 13, 14  |

#### 3. Cap table terms, for someone who has not met them

| **Term**                       | **Meaning here**                                                                                                                                                                                          |
|--------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Exit**                       | The sale or winding-up of the company, when everyone is paid. The case file gives its date and the years until then.                                                                                      |
| **Common**                     | The last to be paid. Everything is measured in terms of x, the value of one common share at the exit.                                                                                                     |
| **Preferred class, or series** | Shares with a **preference**: a fixed amount per share paid before common gets anything. Issue price × liquidation multiple, plus any cumulative dividend.                                                |
| **Seniority**                  | Who is paid first. 1 is paid in full before 2 starts. Classes with the same number share in proportion to the dollars each is owed.                                                                       |
| **Convert**                    | A preferred holder may give up the preference and take common shares instead. It does so only when that pays more.                                                                                        |
| **Conversion ratio**           | Common shares received per preferred share. Issue price ÷ conversion price.                                                                                                                               |
| **Non-participating**          | Takes the preference or converts. Never both.                                                                                                                                                             |
| **Participating**              | Takes the preference and then shares with common as if converted. **Capped**: stops when preference plus sharing reaches a total per share. It still converts if conversion later pays more than the cap. |
| **Option, warrant**            | A right to buy a share at a fixed price (the strike). It shares only in value above the strike. Vested or not makes no difference here.                                                                   |
| **Breakpoint, tranche**        | A breakpoint is a total equity value at which the list of who shares in the next dollar changes. A tranche is the range between two breakpoints.                                                          |
| **Backsolve**                  | Finding the total equity value at which the model gives the price real buyers just paid.                                                                                                                  |

#### 4. Case file and CSV template

One JSON file per engagement, UTF-8. Dates are YYYY-MM-DD. Percentages are decimals (0.65, not 65). Field names are exact. A field that does not apply must be null or absent (blank in the CSV). An unknown field is an error. **Breakpoints, ratios, accrued dividends and results are never stored in the case file.**

[TABLE]

**Scenario choices.** rate_mode: curve (needs curve_file, curve_date), typed_par_yield or typed_continuous (each needs rate_value). equity_mode: solve (needs the solve block) or typed (needs equity_value). If no scenario solves, solve is null. Every scenario in the file is run, separately, each with its own breakpoints.

##### Instrument fields. These are also the CSV columns, in this order

| **Field**                                    | **Required for**  | **Meaning and allowed values**                                                                                                 |
|----------------------------------------------|-------------------|--------------------------------------------------------------------------------------------------------------------------------|
| id, name                                     | all               | Short unique id; the name shown in results                                                                                     |
| kind                                         | all               | common, preferred, option or warrant. Exactly one common                                                                       |
| units                                        | all               | Shares, or shares under option, outstanding at the valuation date. A whole number above 0                                      |
| on                                           | option, warrant   | The id the holder buys: the common instrument or a preferred class                                                             |
| strike                                       | option, warrant   | Price per share of the instrument in on. More than 0. One row per strike                                                       |
| issue_price                                  | preferred         | Original issue price per share                                                                                                 |
| liq_multiple                                 | preferred         | Preference as a multiple of issue price. 1.25 means 1.25x                                                                      |
| seniority                                    | preferred         | Whole number from 1. 1 is paid first. Equal numbers rank equally                                                               |
| conversion_price                             | preferred         | In effect at the valuation date, after any adjustment                                                                          |
| participation                                | preferred         | none, full or capped                                                                                                           |
| total_cap_per_share                          | capped only       | Most a share can receive without converting, **preference included**. Series A: 5.00, not 3.00 and not 2.5x                    |
| dividend_type                                | preferred         | none or cumulative_simple (simple, 365-day year, paid with the preference, lost on conversion). No other type is in this build |
| dividend_rate, dividend_start, dividend_stop | cumulative_simple | Annual rate; first day; day it stops accruing. Type 9999-12-31 if it never stops                                               |
| source                                       | all               | Document and section the count and terms came from. Free text                                                                  |

**CSV.** First row is the field names. Loading a CSV replaces the instrument list in the open case; it does not merge. Numbers carry no commas, dollar signs or percent signs. Option grants are added up by strike before they are typed in. Results list instruments in the order of the file.

#### 5. Preparing the inputs

Sections 5 to 10 use this notation: **x** = value of one common share at the exit; **P** = preference per preferred share; **R** = conversion ratio; **K** = strike; **S** = total equity value; **T** = term in years; **v** = volatility; **r** = continuous rate.

- **Valuation date rule.** The engine holds no transaction history. The analyst types counts at the valuation date: start from the export and reverse everything dated after it. Leave out plan shares not granted and options with no price yet. Section 12 has this done for McKenzie.

- **Ratio.** R = issue_price ÷ conversion_price. Do not round it. Do not round fractional shares.

- **Accrued dividend per share** = issue price × rate × days ÷ 365. Days = the earlier of exit_date and dividend_stop, minus dividend_start, in calendar days (the start day is not counted, the end day is). It runs to the **exit date**, not the valuation date. June 9, 2023 to September 30, 2027 is 1,574 days; to the stop date of June 9, 2028 it is 1,827.

- **Preference.** P = issue price × multiple + accrued dividend. The multiple does not apply to the dividend.

- **Term.** Use term_years as typed in all pricing and in the curve lookup. Use exit_date only for dividends. They must agree: the days from valuation date to exit date ÷ 365.25 must be within 0.02 of term_years.

- **Curve file.** Line 1 may be a comment starting with \# (possibly inside quotes). Then a header, then one row per date, yields in percent. Find columns by name: 1M, 3M, 6M, 1Y, 2Y, 3Y, 5Y, 7Y, 10Y, 20Y, 30Y, meaning 1/12, 0.25, 0.5, 1, 2, 3, 5, 7, 10, 20 and 30 years. Use the row for curve_date. If it is missing, stop.

- **Rate.** Interpolate on a straight line between the two maturities either side of T; a T on a maturity uses that yield. Do not extrapolate. Divide by 100 to get y, then **r = 2 × ln(1 + y ÷ 2)**, because Treasury par yields assume two payments a year and the pricing formula needs a continuous rate. BASE: (3.74 + 3.86) ÷ 2 = 3.80%, so r = 3.764351%. EARLY: 3.71%, so r = 3.676009%. Convert typed_par_yield the same way. Use typed_continuous as it is.

#### 6. Breakpoints

Run this for every scenario on every run. **Part one, the preferences.** Take seniority 1, then 2, and so on. Each rank is one tranche. Its width is the sum of units × P over the classes in that rank, and each class shares in proportion to its units × P. The first starts at equity 0, and each starts where the last one ended. x is 0 throughout. Options, warrants and common get nothing here.

**Part two, above the preferences.** Every instrument has a value per unit at each x, and points where it starts or stops sharing:

| **Instrument**                    | **Value of one unit, V(x)** | **Starts at x =** | **Stops at x =** | **Starts again at x =** | **Units sharing**      |
|-----------------------------------|-----------------------------|-------------------|------------------|-------------------------|------------------------|
| Common                            | x                           | 0                 | never            |                         | units                  |
| Option or warrant on common       | max(x − K, 0)               | K                 | never            |                         | units                  |
| Preferred, none                   | max(P, R·x)                 | P ÷ R             | never            |                         | units × R              |
| Preferred, full                   | P + R·x                     | 0                 | never            |                         | units × R              |
| Preferred, capped, cap C          | max( min(P + R·x, C), R·x ) | 0                 | (C − P) ÷ R      | C ÷ R                   | units × R              |
| Warrant on a none class           | max(V of the class − K, 0)  | K ÷ R             | never            |                         | units × R of the class |
| Warrant on a full class           | same                        | (K − P) ÷ R       | never            |                         | same                   |
| Warrant on a capped class, K \< C | same                        | (K − P) ÷ R       | (C − P) ÷ R      | C ÷ R                   | same                   |
| Warrant on a capped class, K ≥ C  | same                        | K ÷ R             | never            |                         | same                   |

1\. List every start, stop and start-again point. Sort them by x.

2\. Treat points within 0.000000001 of each other as one point. **Apply all the events at it.** It makes one breakpoint, labelled with every event.

3\. The first point is x = 0. Its breakpoint is the sum of all preferences (0 if there are none).

4\. Each later breakpoint = the previous breakpoint + (this x − previous x) × the units sharing in the tranche between them.

5\. In each tranche, an instrument’s percentage is its units sharing ÷ all units sharing. The last tranche has no upper end.

**Event text.** Join events at one breakpoint with “; ”. Use the instrument’s name, then: preference ranks “preference”; common “starts sharing”; options and common warrants “exercise”; none classes “converts”; full and capped classes “starts participating”, “stops: cap reached”, “converts and shares again”; warrants on preferred “is exercised”, “stops: capped with its class”, “shares again”. Store the ids that start and the ids that stop as two lists as well; the tests read those, not the text.

**Why a non-participating class shares nothing before P ÷ R.** It already holds its preference from part one. Below P ÷ R, converting would give it less. At P ÷ R the two are equal, so from there it shares as common and no money jumps. Series Seed shares from x = 0.80, never from 0. That is the Row River error.

**Why a preferred warrant is not in part one.** The PW-01 holder pays \$2.00 for a Series A share that carries a \$2.00 preference. The two cancel. What is left is Series A’s share of everything above: it starts at x = 0 with Series A, stops at \$3.00 and starts again at \$5.00. Do not add the exercise money to equity or the 60,000 shares to the preference. A strike below P would need a share of part one. That is not in this build: stop with V10.

**Small example** (pack case S02). 1,000,000 common. Series X: 500,000 shares, issue \$1.00, 3x. Series Y: 500,000, issue \$2.00, 1x. Equal rank, ratio 1. Preferences are \$1.5 million + \$1.0 million, so common starts at \$2,500,000. Y converts first, at x = 2.00: 2,500,000 + 2.00 × 1,000,000 = \$4,500,000. X converts at x = 3.00: 4,500,000 + 1.00 × 1,500,000 = \$6,000,000.

#### 7. Pricing and allocation

Each breakpoint K is the strike of a European call on S, with no dividend yield:

[TABLE]

Tranche value = Call(its breakpoint) − Call(next breakpoint). The last tranche is Call(last breakpoint). Each instrument gets its percentage of each tranche. Its value is the sum over tranches, and its value per unit is that ÷ its units (the units in the case file, not units × R).

#### 8. Solving for equity value

Find S so that **the sum of quantity × value per unit, over the items in the solve block, equals the total price**. Use values before any discount. For McKenzie, the two C-1 buyers paid \$6,000,000 for 2,000,000 C-1 shares and 400,000 common warrants. The warrants came for no extra payment, so they are part of what \$3.00 a share bought. The C-2 shares went to existing noteholders at a price fixed in their notes. They are in the cap table but are not evidence of price, so they are not in the solve.

1\. Breakpoints do not depend on S. Compute them once per solve.

2\. Lower bound 0. Upper bound = total_price, doubled until the package is worth at least total_price (at most 60 doublings).

3\. Bisect until the bounds are less than \$0.000001 apart, or until they stop moving in double precision (at most 200 steps). S is the midpoint.

4\. Stop with R06 if the package differs from total_price by more than \$0.01.

Report the items, the target, the model’s value and the difference. The closing must be on or before the valuation date and no more than 90 days before it.

#### 9. Discount, rounding and display

- **Discount.** Common after discount = common value per share × (1 − dlom_rate). Apply it to the common instrument only. Show every other instrument undiscounted.

- **Concluded value** = common after discount, rounded to the nearest cent, half up. McKenzie BASE: 0.491586 × 0.75 = 0.368689, so \$0.37.

- **Nothing else is rounded before display.** Store full precision. Display per-unit values to four decimals, breakpoints and class totals to the nearest dollar, percentages to two decimals. The concluded value is rounded from the unrounded figure. Displayed figures may not add up; compute every total from unrounded figures and print “Figures may not add because of rounding” under each table.

- **Half up** means Decimal(str(value)).quantize(Decimal("0.01"), ROUND_HALF_UP). Python’s round() gives 2.67 for 2.675; we want 2.68.

- **Typed inputs are used as typed.** The Series B conversion price is 4.6218 because the charter rounds it. That is the only rounded figure that enters the calculation.

#### 10. Checks

**Every failure stops the run and no results are written.** There are no warnings. Report all input failures at once, each with its code, instrument or scenario, and field. A run with a failed check stays on screen as an error and cannot be exported.

| **Code** | **Input check. Stop if**                                                                                                                                                                                                                                                                           | **Code** | **Input check. Stop if**                                                                |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------|
| V01      | A required field is missing or blank                                                                                                                                                                                                                                                               | V09      | Term and exit date disagree (section 5)                                                 |
| V02      | A field that does not apply is filled in (for example equity_value when solving), or a field is unknown                                                                                                                                                                                            | V10      | A warrant on preferred has a strike more than 0.000000001 below P in any scenario       |
| V03      | A number is out of range: units not a whole number above 0; prices, multiple, equity, total price and term not above 0; volatility not above 0 or over 3; dividend rate not between 0 and 1; discount below 0, or 1 or more; typed rate outside −0.05 to 0.25; seniority not a whole number from 1 | V11      | A source is missing on the case, an instrument, a scenario or the solve                 |
| V04      | A strike is not a number (“TBD”)                                                                                                                                                                                                                                                                   | V12      | REPORT run: preparer or reviewer blank, or the same name (trimmed, ignoring case)       |
| V05      | An id is repeated, or a solve item or on names an unknown id, or on is not common or preferred                                                                                                                                                                                                     | V13      | REPORT run: rate is not from a curve file, or line 1 of the file contains “fixture”     |
| V06      | There is not exactly one common                                                                                                                                                                                                                                                                    | V14      | Closing date is after the valuation date or more than 90 days before it                 |
| V07      | curve_date is not in the file, is after the valuation date, or is more than 5 days before it                                                                                                                                                                                                       | V15      | Cap is not above P in any scenario                                                      |
| V08      | Term is below 1/12 or above 30 (curve only)                                                                                                                                                                                                                                                        | V16      | dividend_stop is not after dividend_start, or exit_date is not after the valuation date |

| **Code** | **Result check. Stop if**                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R01      | Breakpoints do not strictly increase                                                                                                                                                                                                                                                                                                                                                                                                                             |

… (the rest is in the original file)
