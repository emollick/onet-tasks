# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CBSI evaluation model.xlsx

[Open the file](output/CBSI%20evaluation%20model.xlsx) · Excel workbook, 260 KB

**Sheet: Guide**

| CBSI: Fund Strategy evaluation model |   |
|---|---|
| Supports the evaluation paper for the Product Committee meeting of 28 October 2026. Built on PC-04 (February 2026). |   |
| What it does | Builds our own asset forecast from comparable launches, runs it through both operating routes Sharon Parker priced, and scores the result against the seven PC-04 tests. The sponsor forecast runs through the same engine. |
| To rerun it | Change a blue figure on Inputs, Costs, Peers, CRM or Composite. Everything else recalculates. No macros, no links to other files, no pasted results. |
| To try a different fee | Change Inputs "Proposed management fee" for the whole model, or "Alternative fee" for option C only. The Fee sheet shows eight fee levels at once. |
| Units | Assets in \$M. Revenue, cost and contribution in \$000. Losses in brackets. |
| Colors | Blue: figure taken from a source file, or a setting you can change (shaded yellow outside the Peers and CRM tables). Black: formula. |
| Tests | The seven PC-04 tests for three options. The table in the paper comes from here. |
| Forecast | Asset forecast beside the sponsor forecast, year by year results for each case and route, CRM cross-check. |
| Fee | Both routes at eight fee levels, and the fee at which each route just pays back. |
| Structure | Break-even assets, cost of each route by fund size, and what second and third ETFs would do. |
| Sensitivity | What happens to the result when one thing changes. Full monthly engine underneath the summary. |
| Triggers | Evidence for the month 12, 24 and 36 review levels. |
| Inputs | Terms, conventions, test standards, sponsor forecast points. |
| Costs | Line items for both routes from the Product Finance file. |
| Peers | Peer file with our comparable flag and the zero-filled figures for closed funds. |
| CRM | CRM export, stage-weighted, with source of money and purchase minimums. |
| Composite | Monthly returns and annualized results. |
| M\_Base, M\_Down, M\_Up | Monthly results for our three cases. Both routes side by side on each sheet. |
| M\_Sponsor | The sponsor forecast through the same engine, with no transfers deducted, as he ran it. |
| Checks | Ties back to the source files and to the sponsor model. All should read OK at the inputs as submitted. |
| Choices we made | 1. Quartiles use the inclusive method (Excel QUARTILE). With 21 funds these are the 6th, 11th and 16th in order, so each is a real fund. |
|   | 2. Run-rate test: the month reported is the first from which contribution stays positive through month 60. Redeeming seed at months 18 and 30 pushes up external inflows, and so sales compensation, in those months. |
|   | 3. Stopping at month 36 in the downside: month 36 is the last month of trading and the closing cost falls in that month. |
|   | 4. Market moves on our seed are outside PC-04 conventions and are not in any case. The Sensitivity sheet shows the size of the exposure. |
|   | 5. Costs of a second or third Halyard series were not quoted. The Structure sheet brackets them two ways. |

**Sheet: Tests**

| PC-04 tests by option |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Option A is the proposal. Option B is our recommendation. Option C is the lower fee the sponsor also considered. |   |   |   |   |   |   |   |
| Test | Standard | A. Own trust at proposed fee |   | B. Halyard at proposed fee |   | C. Halyard at alternative fee |   |
| Fee |   | 0.0039 |   | 0.0039 |   | 0.0035 |   |
| T1 Run rate | Contribution positive by month 36 and stays positive, base case | 38 | Misses | 31 | Meets | 31 | Meets |
| T2 Payback: month | Cumulative contribution zero or better by month 60, base case | 61 | Misses | 56 | Meets | 61 | Misses |
| T2 Payback: cumulative at month 60 (\$000) |   | -1920.92 | Misses | 407.532 | Meets | -218.004 | Misses |
| T3 Loss limit (\$000) | Cumulative downside loss, with closing cost, no more than \$2.5 million | -3969.44 | Misses | -2146.28 | Meets | -2171.12 | Meets |
| T4 Record: 3-year margin (points) | Composite less fee above median of all live funds | 0.6857 | Meets | 0.6857 | Meets | 0.7257 | Meets |
| T4 Record: 5-year margin (points) | Both periods must be above the median | 0.6842 | Meets | 0.6842 | Meets | 0.7242 | Meets |
| T5 Capacity (times month 60 base assets) | At least 3 times | 3.5063 | Meets | 3.5063 | Meets | 3.5063 | Meets |
| T6 Seed requested (\$M) | No more than \$25 million for one product | 25 | Meets | 25 | Meets | 25 | Meets |
| T6 Seed pool after this request (\$M) | Within the \$150 million pool | 122.5 | Meets | 122.5 | Meets | 122.5 | Meets |
| T7 Fee | At or below the median of comparable launches still open | 0.0039 | Meets | 0.0039 | Meets | 0.0035 | Meets |
| Tests met |   | 4 |   | 7 |   | 6 |   |
| Median expense ratio, comparable launches still open |   | 0.0049 |   |   |   |   |   |
| Comparable launches still open |   | 18 |   |   |   |   |   |
| Record after trading cost and private deals: margin over median, 3 and 5 years (points) |   | 0.3857 |   | 0.3842 |   |   |   |
| First month with any positive contribution, A and B (a later month can dip when seed is redeemed) |   | 38 |   | 29 |   |   |   |

**Sheet: Forecast**

| Our forecast beside the sponsor forecast |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Assets in \$M; money in \$000 |   |   |   |   |   |   |   |
| Comparable launches (total assets including seed, \$M) |   |   |   |   |   |   |   |
|   | Month 12 | Month 24 | Month 36 | Month 60 |   |   |   |
| Downside: lower quartile | 33.2 | 58.2 | 66.4 | 0 | Closes at month 36 |   |   |
| Base: median | 91.2 | 219.8 | 384.2 | 713 |   |   |   |
| Upside: upper quartile | 149.7 | 396.2 | 694.8 | 1292 |   |   |   |
| Sponsor forecast | 210 | 540 | 900 | 1600 |   |   |   |
| Sponsor as a multiple of our base | 2.3026 | 2.4568 | 2.3425 | 2.244 |   |   |   |
| Comparable launches at or above the sponsor figure | 3 | 4 | 4 |   |   |   |   |
| Number of comparable launches | 21 |   |   |   |   |   |   |
| of which closed by 30 September 2026 | 3 |   |   |   |   |   |   |
| of which under \$75M at month 36, closed funds included | 6 |   |   |   |   |   |   |
| Where the sponsor averages come from (\$M) |   |   |   |   |   |   |   |
|   | Month 12 | Month 24 | Month 36 |   |   |   |   |
| Average, all issuers, 36+ months old, closed funds dropped once closed | 280.349 | 795.635 | 1652.99 |   |   |   |   |
| of which issuers with \$10 billion or more at launch | 531.157 | 1500.13 | 2928.01 |   |   |   |   |
| Average, comparable launches, closed at zero | 113.143 | 288.086 | 566.843 |   |   |   |   |
| Median, comparable launches, closed at zero | 91.2 | 219.8 | 384.2 |   |   |   |   |
| Year one cross-check (external money, \$M) |   |   |   |   |   |   |   |
| Our base case, external assets at month 12 | 66.2 |   |   |   |   |   |   |
| Sponsor, external assets at month 12 | 185 |   |   |   |   |   |   |
| CRM indications, face value | 260 |   |   |   |   |   |   |
| CRM indications, stage-weighted | 96.4 |   |   |   |   |   |   |
| CRM stage-weighted, firms that can buy in year one | 82.2 |   |   |   |   |   |   |
| Sponsor as a multiple of stage-weighted CRM | 1.9191 |   |   |   |   |   |   |
| Year by year |   |   |   |   |   |   |   |
|   | Launch | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five years |
| Sponsor forecast |   |   |   |   |   |   |   |
| Total assets, year end (\$M) | 25 | 210 | 540 | 900 | 1250 | 1600 |   |
| External assets, year end (\$M) | 0 | 185 | 527.5 | 900 | 1250 | 1600 |   |
| Fee revenue | 0 | 360.75 | 1391.41 | 2785.66 | 4192.5 | 5557.5 | 14287.8 |
| Fee lost on transfers | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Own trust: contribution | -575 | -926.5 | -67.5937 | 1175.53 | 2386.5 | 3541.5 | 5534.44 |
| Own trust: cumulative | -575 | -1501.5 | -1569.09 | -393.562 | 1992.94 | 5534.44 |   |
| Halyard: contribution | -311 | -435.5 | 320.625 | 1477.16 | 2684.5 | 3839.5 | 7575.28 |
| Halyard: cumulative | -311 | -746.5 | -425.875 | 1051.28 | 3735.78 | 7575.28 |   |
| Our base case |   |   |   |   |   |   |   |
| Total assets, year end (\$M) | 25 | 91.2 | 219.8 | 384.2 | 548.6 | 713 |   |
| External assets, year end (\$M) | 0 | 66.2 | 207.3 | 384.2 | 548.6 | 713 |   |
| Fee revenue | 0 | 129.09 | 535.356 | 1155.46 | 1818.96 | 2460.12 | 6098.98 |
| Fee lost on transfers | 0 | 17.4084 | 72.1953 | 155.819 | 245.295 | 331.759 | 822.477 |
| Own trust: contribution | -575 | -1086.47 | -809.149 | -338.103 | 194.105 | 693.696 | -1920.92 |
| Own trust: cumulative | -575 | -1661.47 | -2470.62 | -2808.72 | -2614.62 | -1920.92 |   |
| Halyard: contribution | -311 | -571.708 | -333.349 | 79.0975 | 546.251 | 998.241 | 407.532 |
| Halyard: cumulative | -311 | -882.708 | -1216.06 | -1136.96 | -590.709 | 407.532 |   |
| Our downside case |   |   |   |   |   |   |   |
| Total assets, year end (\$M) | 25 | 33.2 | 58.2 | 66.4 | 0 | 0 |   |
| External assets, year end (\$M) | 0 | 8.2 | 33.2 | 41.4 | 0 | 0 |   |
| Fee revenue | 0 | 15.99 | 80.73 | 145.47 | 0 | 0 | 242.19 |
| Fee lost on transfers | 0 | 2.1563 | 10.8868 | 19.6173 | 0 | 0 | 32.6605 |
| Own trust: contribution | -575 | -1140.82 | -1099.87 | -1153.76 | 0 | 0 | -3969.44 |
| Own trust: cumulative | -575 | -1715.82 | -2815.68 | -3969.44 | -3969.44 | -3969.44 |   |
| Halyard: contribution | -311 | -614.456 | -580.147 | -640.677 | 0 | 0 | -2146.28 |
| Halyard: cumulative | -311 | -925.456 | -1505.6 | -2146.28 | -2146.28 | -2146.28 |   |
| Our upside case |   |   |   |   |   |   |   |
| Total assets, year end (\$M) | 25 | 149.7 | 396.2 | 694.8 | 993.4 | 1292 |   |
| External assets, year end (\$M) | 0 | 124.7 | 383.7 | 694.8 | 993.4 | 1292 |   |
| Fee revenue | 0 | 243.165 | 993.411 | 2105.11 | 3291.99 | 4456.53 | 11090.2 |
| Fee lost on transfers | 0 | 32.792 | 133.966 | 283.884 | 443.941 | 600.984 | 1495.57 |

… (16 more rows in the original file)

(1 chart on this sheet)

**Sheet: Fee**

| What the fee does to the numbers |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Base and downside cases, both routes. \$000 unless stated. |   |   |   |   |   |   |   |   |   |   |
| Fee | Halyard: run rate stays positive from | Halyard: pays back | Halyard: base, cumulative at month 60 | Halyard: downside loss | Own trust: run rate stays positive from | Own trust: pays back | Own trust: base, cumulative at month 60 | Own trust: downside loss | At or below T7 median? |   |
| 0.003 | 38 | 61 | -999.925 | -2202.17 | 51 | 61 | -3328.38 | -4025.33 | Yes |   |
| 0.0033 | 34 | 61 | -530.773 | -2183.54 | 46 | 61 | -2859.22 | -4006.7 | Yes |   |
| 0.0035 | 31 | 61 | -218.004 | -2171.12 | 43 | 61 | -2546.46 | -3994.28 | Yes |   |
| 0.0037 | 31 | 59 | 94.7639 | -2158.7 | 40 | 61 | -2233.69 | -3981.86 | Yes |   |
| 0.0039 | 31 | 56 | 407.532 | -2146.28 | 38 | 61 | -1920.92 | -3969.44 | Yes |   |
| 0.0042 | 27 | 52 | 876.685 | -2127.65 | 36 | 61 | -1451.77 | -3950.81 | Yes |   |
| 0.0045 | 26 | 49 | 1345.84 | -2109.02 | 34 | 61 | -982.614 | -3932.18 | Yes |   |
| 0.0049 | 23 | 45 | 1971.37 | -2084.18 | 31 | 61 | -357.078 | -3907.34 | Yes |   |
| Fee at which the base case just pays back at month 60 |   |   |   |   |   |   |   |   |   |   |
| Halyard | 0.0036 |   |   |   |   |   |   |   |   |   |
| Own trust | 0.0051 | Above the T7 limit, so no permitted fee rescues this route |   |   |   |   |   |   |   |   |
| One basis point of fee is worth, over 60 months (\$000) |   |   | 156.384 |   |   |   |   |   |   |   |
| Extra outside money the lower fee would need |   |   |   |   |   |   |   |   |   |   |
| Uplift in external assets, every month, for option C to match option B at month 60 |   |   |   |   |   |   | 0.1943 | From the Sensitivity columns at 100% and 120% of base; straight line between them |   |   |
| Fees in the market |   |   |   |   |   |   |   |   |   |   |
| Launched | Funds | Median, all | Small issuers | Median, small | Highest, small |   |   |   |   |   |
| To end 2020 | 8 | 0.35 | 4 | 0.55 | 0.55 |   |   |   |   |   |
| 2021 | 6 | 0.38 | 4 | 0.4 | 0.55 |   |   |   |   |   |
| 2022 | 10 | 0.39 | 6 | 0.42 | 0.55 |   |   |   |   |   |
| 2023 | 12 | 0.375 | 8 | 0.47 | 0.55 |   |   |   |   |   |
| 2024 | 11 | 0.34 | 7 | 0.36 | 0.39 |   |   |   |   |   |
| 2025 | 10 | 0.31 | 7 | 0.33 | 0.39 |   |   |   |   |   |
| 2026 | 7 | 0.33 | 5 | 0.36 | 0.36 |   |   |   |   |   |
| Small-issuer launches since the comparable cut-off: number, median, lowest, highest (%) |   |   |   |   |   |   | 20 | 0.345 | 0.29 | 0.39 |
| All live funds: median, asset-weighted average (%) |   |   |   |   |   |   | 0.34 | 0.3037 |   |   |
| Share of live category assets held by issuers with \$10 billion or more at launch, and number of funds |   |   |   |   |   |   | 0.7927 | 23 |   |   |

**Sheet: Structure**

| Own trust or Halyard |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Running cost comparison. \$000 unless stated. |   |   |   |   |   |   |   |
| Break-even external assets for one fund, after seed is out (\$M) |   |   |   |   |   |   |   |
|   | Own trust | Halyard |   |   |   |   |   |
| Annual fixed cost (\$000) | 1141 | 603 |   |   |   |   |   |
| Kept from each \$ of external assets: fee less transfers, shelf and platform asset fees | 0.0031 | 0.0027 |   |   |   |   |   |
| Break-even before sales compensation | 371.17 | 225.499 |   |   |   |   |   |
| Sales compensation a year at the base-case growth rate (\$000) | 98.64 | 98.64 |   |   |   |   |   |
| Break-even including sales compensation | 403.257 | 262.387 |   |   |   |   |   |
| Valid while administration is at its minimum (own trust) and assets are in the first tier (Halyard). |   |   |   |   |   |   |   |
| One fund: annual running cost by size (\$000, before shelf fees and sales compensation, which are the same on both) |   |   |   |   |   |   |   |
| Average net assets (\$M) | Own trust | Halyard | Own trust costs more by |   |   |   |   |
| 50 | 1141 | 623 | 518 |   |   |   |   |
| 100 | 1141 | 643 | 498 |   |   |   |   |
| 200 | 1141 | 683 | 458 |   |   |   |   |
| 400 | 1141 | 763 | 378 |   |   |   |   |
| 700 | 1161 | 863 | 298 |   |   |   |   |
| 1000 | 1251 | 953 | 298 |   |   |   |   |
| 1500 | 1401 | 1103 | 298 |   |   |   |   |
| 2500 | 1701 | 1403 | 298 |   |   |   |   |
| With one fund the own trust costs more at every size. The gap stops narrowing once administration is above its minimum, because both routes then charge 3 bps at the margin. |   |   |   |   |   |   |   |
| Several ETFs: annual running cost (\$000) |   |   |   |   |   |   |   |
| Average size of each ETF (\$M) | 384.2 | Our base case at month 36. Type over to test. |   |   |   |   |   |
| Each further Halyard series, reading 1: pays the full first-series cost | 603 | Kindest to the own trust |   |   |   |   |   |
| Each further Halyard series, reading 2: excludes marketing and pricing data | 353 | Like for like: \$430,000 is close to own-trust costs that are neither shared, marketing nor pricing data (row 29) |   |   |   |   |   |
| Own-trust items left after board, specialist, counsel, insurance, marketing, pricing | 438 | Our inference. Product Finance to confirm. |   |   |   |   |   |
| Number of ETFs | Own trust | Halyard, reading 1 | Own trust costs more by | Size each must reach for own trust to be cheaper (\$M) | Halyard, reading 2 | Own trust costs more by | Size each must reach for own trust to be cheaper (\$M) |
| 1 | 1141 | 756.68 | 384.32 | Never | 756.68 | 384.32 | Never |
| 2 | 1571 | 1513.36 | 57.64 | 456.25 | 1263.36 | 307.64 | Never |
| 3 | 2001 | 2270.04 | -269.04 | 160 | 1770.04 | 230.96 | 602.222 |
| Assumes the ETFs are the same size. Leaves out the higher start-up cost of the own trust. A second proposal would need its own evaluation. |   |   |   |   |   |   |   |
| Starting on Halyard and moving later (\$000) |   |   |   |   |   |   |   |
| Own trust less Halyard start-up cost | 264 |   |   |   |   |   |   |
| Saved by month 36 on Halyard, base case | 1671.76 |   |   |   |   |   |   |
| Cost of moving the fund to our own trust | 150 |   |   |   |   |   |   |
| Own-trust start-up cost other than launch marketing (may also be needed) | 375 |   |   |   |   |   |   |
| Still ahead at month 36 after both | 1146.76 |   |   |   |   |   |   |
| Saved by month 60 on Halyard, base case | 2328.45 |   |   |   |   |   |   |
| Saved by month 60 on Halyard, sponsor forecast | 2040.84 |   |   |   |   |   |   |

**Sheet: Sensitivity**

| Sensitivity: one change at a time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Summary first; the monthly engine for each column is underneath. \$000 unless stated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Recent small-issuer launches: the pace between months 12 and 24 is carried through to month 60, since none has reached month 36. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Base case, Halyard (reference) | Base case, own trust (reference) | Outside money 10% lower | Outside money 25% lower | Pace of recent small-issuer launches | Multi-sector comparables only (6 funds) | First-ETF issuers only (3 funds), Halyard | First-ETF issuers only (3 funds), own trust | Twice the transfers from our own fund | No transfers | No outside money at all; close at 36 | Downside, but fund kept open | Alternative fee, same assets | Alternative fee, 20% more outside money |
| Route (1 = own trust, 2 = Halyard) | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 |
| Fee | 0.0039 | 0.0039 | 0.0039 | 0.0039 | 0.0039 | 0.0039 | 0.0039 | 0.0039 | 0.0039 | 0.0039 | 0.0039 | 0.0039 | 0.0035 | 0.0035 |
| Total assets, month 12 (\$M) | 91.2 | 91.2 | 91.2 | 91.2 | 66.2 | 70.65 | 149.7 | 149.7 | 91.2 | 91.2 | 25 | 33.2 | 91.2 | 91.2 |
| Total assets, month 24 (\$M) | 219.8 | 219.8 | 219.8 | 219.8 | 148.25 | 160.45 | 396.2 | 396.2 | 219.8 | 219.8 | 25 | 58.2 | 219.8 | 219.8 |
| Total assets, month 36 (\$M) | 384.2 | 384.2 | 384.2 | 384.2 | 230.3 | 327.65 | 871.4 | 871.4 | 384.2 | 384.2 | 25 | 66.4 | 384.2 | 384.2 |
| Scale on external assets | 1 | 1 | 0.9 | 0.75 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1.2 |
| Seed stays in? (1 = yes) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 |
| Last month open | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 36 | 999 | 999 | 999 |
| Share moved from our own fund | 0.1753 | 0.1753 | 0.1753 | 0.1753 | 0.1753 | 0.1753 | 0.1753 | 0.1753 | 0.3506 | 0 | 0.1753 | 0.1753 | 0.1753 | 0.1753 |
| Growth a month after month 36 (\$M) | 13.7 | 13.7 | 13.7 | 13.7 | 6.8375 | 13.9333 | 39.6 | 39.6 | 13.7 | 13.7 | 0 | 0.6833 | 13.7 | 13.7 |
| Total assets at month 60 (\$M) | 713 | 713 | 641.7 | 534.75 | 394.4 | 662.05 | 1821.8 | 1821.8 | 713 | 713 | 0 | 82.8 | 713 | 855.6 |
| Run rate stays positive from | 31 | 38 | 31 | 34 | 39 | 32 | 20 | 27 | 33 | 26 | 61 | 61 | 31 | 31 |
| Pays back | 56 | 61 | 60 | 61 | 61 | 61 | 38 | 48 | 61 | 50 | 61 | 61 | 61 | 56 |
| Cumulative at last month open | 407.532 | -1920.92 | 25.1168 | -544.275 | -1142.54 | -144.569 | 5459.63 | 3350.89 | -414.945 | 1230.01 | -2287.5 | -3016.85 | -218.004 | 425.944 |
| Change from Halyard base case | 0 | -2328.45 | -382.416 | -951.807 | -1550.07 | -552.101 | 5052.09 | 2943.35 | -822.477 | 822.477 | -2695.03 | -3424.39 | -625.537 | 18.412 |
| How far outside money can fall short, every month, before the Halyard base case no longer pays back | 0.1066 | Straight line between the 100% and 90% columns |   |   |   |   |   |   |   |   |   |   |   |   |
| Seed at risk: loss on \$25M if March 2020 repeated (\$000). Not in any case above. | -1495 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Downside loss on Halyard plus that seed loss (\$000) | -3641.28 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Number of recent small-issuer launches with month 12 and month 24 data | 13 | 6 |   |   |   |   |   |   |   |   |   |   |   |   |
| Seed (\$M), by month |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 0 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 1 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 2 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 3 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 4 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 5 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 6 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 7 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 8 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 9 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 10 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 11 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 12 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 13 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 14 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 15 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 16 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 17 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| 18 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 25 | 25 | 12.5 | 12.5 |
| 19 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 25 | 25 | 12.5 | 12.5 |
| 20 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 25 | 25 | 12.5 | 12.5 |
| 21 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 25 | 25 | 12.5 | 12.5 |
| 22 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 25 | 25 | 12.5 | 12.5 |
| 23 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 25 | 25 | 12.5 | 12.5 |
| 24 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 25 | 25 | 12.5 | 12.5 |
| 25 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 25 | 25 | 12.5 | 12.5 |
| 26 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 25 | 25 | 12.5 | 12.5 |
| 27 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 25 | 25 | 12.5 | 12.5 |
| 28 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 25 | 25 | 12.5 | 12.5 |
| 29 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 12.5 | 25 | 25 | 12.5 | 12.5 |
| 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 25 | 0 | 0 |
| 31 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 25 | 0 | 0 |
| 32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 25 | 0 | 0 |
| 33 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 25 | 0 | 0 |
| 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 25 | 0 | 0 |
| 35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 25 | 0 | 0 |

… (215 more rows in the original file)

**Sheet: Triggers**

| Review levels at months 12, 24 and 36 |   |   |   |
|---|---|---|---|
| Based on what the 21 comparable launches went on to do. Total assets including seed, \$M. |   |   |   |
|   | Month 12 | Month 24 | Month 36 |
| Proposed review level (\$M) | 50 | 150 | 225 |
| Our base case (\$M) | 91.2 | 219.8 | 384.2 |
| Our downside case (\$M) | 33.2 | 58.2 | 66.4 |
| Comparable launches below the review level | 7 | 9 | 9 |
| of those, at or above the month 36 level at month 36 | 0 | 0 | 0 |
| of those, at or above \$100M at month 36 | 0 | 2 | 2 |
| Comparable launches at or above the review level | 14 | 12 | 12 |
| of those, at or above the month 36 level at month 36 | 12 | 12 | 12 |
| Month 12: no comparable below this level at month 12 went on to \$100M at month 36. |   |   |   |
| Month 24: this level separates the comparables that went on to cover Halyard running costs from those that did not. |   |   |   |
| Month 36: break-even external assets on Halyard before sales compensation (Structure sheet), rounded. |   |   |   |
| Below \$75M at month 36: close, as PC-04 assumes. |   |   |   |
| Break-even on Halyard before sales compensation (\$M) | 225.499 |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on yellow = typed from a source. Everything else in the workbook is a formula. |   |   |   |
| Product terms | Value | Unit | Source or note |
| Proposed management fee (unitary) | 0.0039 | a year | Proposal section 1 |
| Alternative fee (option C) | 0.0035 | a year | Proposal section 5: the level the sponsor also looked at |
| Seed capital | 25 | \$M | Proposal section 1 |
| Seed redeemed, first half | 12.5 | \$M | Proposal section 1 |
| Month of first redemption | 18 | month | Proposal section 1 |
| Seed redeemed, second half | 12.5 | \$M | Proposal section 1 |
| Month of second redemption | 30 | month | Proposal section 1 |
| Launch date (month 0) | 2027-03-31 |   | Proposal section 1 |
| PC-04 modeling conventions | Value | Unit | Source or note |
| Peer data date | 2026-09-30 |   | Peer file |
| Comparable: issuer ETF assets at launch below | 10000 | \$M | PC-04 section 4 |
| Comparable: launched at least this long before data date | 36 | months | PC-04 section 4 |
| Downside closure: total assets at month 36 under | 75 | \$M | PC-04 section 4 |
| Closing cost | 115 | \$000 | Cost file, Notes 7 |
| Net advisory fee on Short Duration Bond Fund | 0.003 | a year | Proposal section 7 |
| Short Duration Bond Fund assets | 1140 | \$M | Proposal section 7 |
| Share of external assets moved from our own fund | 0.1753 |   | CRM sheet: stage-weighted share. Type over to test another share |
| PC-04 test standards and evidence | Value | Unit | Source or note |
| T1 latest month for positive run rate | 36 | month | PC-04 section 5 |
| T2 latest month for payback | 60 | month | PC-04 section 5 |
| T3 largest cumulative loss, downside | 2500 | \$000 | PC-04 section 5 |
| T5 capacity multiple of month 60 base assets | 3 |   | PC-04 section 5 |
| T6 largest seed for one product | 25 | \$M | PC-04 section 5 |
| Seed pool | 150 | \$M | PC-04 section 5; proposal section 9 |
| Seed already committed at 30 Sep 2026 | 97.5 | \$M | Proposal section 9 (seed ledger) |
| Stated ETF capacity | 2500 | \$M | Barbara Aguilar, 12 October 2026 |
| Assets the present team can run | 1500 | \$M | Barbara Aguilar; cost file Notes 2 |
| ETF trading cost the composite did not pay, high end | 0.15 | % a year | Barbara Aguilar: 0.10% to 0.15% |
| Return from private deals the ETF will not hold | 0.15 | % a year | Barbara Aguilar: roughly 0.15% |
| Sponsor forecast v4 (total assets) | Value | Unit | Source or note |
| Month 12 | 210 | \$M | CBSI sponsor forecast v4 |
| Month 24 | 540 | \$M | CBSI sponsor forecast v4 |
| Month 36 | 900 | \$M | CBSI sponsor forecast v4 |
| Month 60 | 1600 | \$M | CBSI sponsor forecast v4 |
| Proposed review levels (total assets) | Value | Unit | Source or note |
| Month 12 | 50 | \$M | Our proposal. See Triggers sheet |
| Month 24 | 150 | \$M | Our proposal. See Triggers sheet |
| Month 36 | 225 | \$M | Our proposal. See Triggers sheet |

**Sheet: Costs**

| Operating costs, two routes |   |   |   |   |
|---|---|---|---|---|
| From "ETF operating costs - two routes.xlsx", Sharon Parker, 8 October 2026. Dollars, not thousands. |   |   |   |   |
| Route 1: own trust (Cedar Brake ETF Trust) | One-time (\$) | Annual (\$) | Asset-based (bps) | Source and comment |
| Trust formation, N-1A, 6c-11 policies (outside counsel) | 210000 |   |   | Counsel fee estimate, 24 Sep 2026. Fixed-fee cap |
| Exchange listing application and seed audit | 22000 |   |   | Exchange fee schedule; auditor quote |
| Basket / order management onboarding | 95000 |   |   | Pecan Street quote PS-26-0418. Includes custom basket module |
| Portfolio compliance coding and fund website | 48000 |   |   | Internal IT estimate |
| Launch marketing | 200000 |   |   | Marketing plan v3 |
| Fund administration, accounting, custody |   | 190000 | 3 | Pecan Street quote PS-26-0418. Greater of \$190,000 a year or 3.0 bps of average net assets. Not additive |
| ETF order-taking and transfer agent |   | 54000 |   | Pecan Street quote PS-26-0418 |
| Distributor (statutory underwriter) |   | 36000 |   | Quote dated 18 Sep 2026 |
| Audit and tax |   | 44000 |   | Auditor quote |
| Fund counsel, ongoing |   | 75000 |   | Counsel fee estimate |
| Independent trustees (separate ETF board) |   | 90000 |   | Corporate Secretary estimate. Three trustees |
| Exchange annual listing fee |   | 12000 |   | Exchange fee schedule |
| Lead market maker incentive program |   | 50000 |   | Exchange program terms |
| Structured product pricing and data |   | 85000 |   | Vendor renewal, Sep 2026. Incremental to general account licenses |
| Daily holdings / portfolio website feed |   | 22000 |   | Vendor quote |
| D&amp;O / E&amp;O for new trust |   | 28000 |   | Broker indication |
| ETF capital markets specialist (1.0 FTE, loaded) |   | 260000 |   | HR band 14. New hire, in seat at launch |
| Ongoing marketing |   | 165000 |   | Marketing plan v3 |
| CCO and compliance program support |   | 30000 |   | Compliance estimate |
| Platform and shelf fees |   |   | 3 | Distribution finance, 2026 run rate. On average net assets. Both routes |
| Wholesaler sales compensation |   |   | 6 | 2026 comp plan. On net new external assets in the month, not on balances. Both routes |
| Total dollar items | 575000 | 1141000 |   |   |
| Route 2: series of Halyard Series Trust | One-time (\$) | Annual (\$) | Asset-based (bps) | Source and comment |
| Series onboarding and registration | 75000 |   |   | Halyard Series Trust proposal HST-2291, 29 Sep 2026. New series of existing trust; 485(a) filing |
| Seed audit | 8000 |   |   | Halyard proposal HST-2291 |
| Portfolio compliance coding and fund web page | 28000 |   |   | Internal IT estimate |
| Launch marketing | 200000 |   |   | Marketing plan v3. Same plan as own trust |
| Halyard platform fee, fixed |   | 205000 |   | Halyard proposal HST-2291. Covers administration, accounting, custody, order-taking, distributor, trust counsel, trustees, CCO, listing fee, D&amp;O and a shared capital markets desk |
| Halyard platform fee, asset-based |   |   | 4 | Halyard proposal HST-2291. 4.0 bps on first \$500M of average net assets, 3.0 bps above. Added to the fixed fee |
| Audit and tax |   | 26000 |   | Halyard proposal HST-2291 |
| Structured product pricing and data |   | 85000 |   | Vendor renewal, Sep 2026. Same as own trust |
| Lead market maker incentive program |   | 50000 |   | Exchange program terms. Same as own trust |
| Ongoing marketing |   | 165000 |   | Marketing plan v3. Same plan as own trust |
| Adviser-side counsel |   | 20000 |   | Counsel fee estimate |
| Internal oversight of platform (0.25 FTE) |   | 52000 |   | Product Management |
| Platform and shelf fees |   |   | 3 | Distribution finance, 2026 run rate. On average net assets. Both routes |
| Wholesaler sales compensation |   |   | 6 | 2026 comp plan. On net new external assets in the month, not on balances. Both routes |
| Total dollar items | 311000 | 603000 |   |   |
| Figures the model uses | Value | Unit |   |   |
| Halyard asset fee above the first tier | 3 | bps |   | HST-2291: 4.0 bps on first \$500M, 3.0 bps above |
| Halyard first tier ends at | 500 | \$M |   |   |
| Own trust: one-time cost | 575 | \$000 |   |   |
| Own trust: annual fixed cost excl. administration | 951 | \$000 |   |   |
| Own trust: administration minimum | 190 | \$000 |   |   |
| Own trust: administration rate | 0.0003 |   |   |   |
| Halyard: one-time cost | 311 | \$000 |   |   |
| Halyard: annual fixed cost | 603 | \$000 |   |   |
| Halyard: asset fee, first tier | 0.0004 |   |   |   |
| Halyard: asset fee, above first tier | 0.0003 |   |   |   |
| Platform and shelf fees (both routes) | 0.0003 |   |   |   |
| Sales compensation on net new external assets (both routes) | 0.0006 |   |   |   |
| Own trust: added fixed cost for each further ETF | 430 | \$000 |   | Cost file, Notes 6 |
| Moving the fund from Halyard to our own trust | 150 | \$000 |   | Cost file, Notes 5. Needs a shareholder vote |

**Sheet: Peers**

| Peer funds and comparable launches |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tarrant Fund Analytics, 30 September 2026. Columns A to T as supplied. Columns V onward are ours. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticker | Fund | Issuer | Strategy | Issuer ETF AUM at launch (\$M) | Inception | Status | Liquidation date | Expense ratio (%) | AUM month 12 (\$M) | AUM month 24 (\$M) | AUM month 36 (\$M) | AUM 30-Sep-26 (\$M) | 1-yr return (%) | 3-yr return (%) | 5-yr return (%) |
| UPAM | Union Prime Short Duration Structured Credit ETF | Union Prime Asset Mgmt | Short-dur structured credit | 158400 | 2019-03-22 | Live |   | 0.25 | 603.7 | 1697.8 | 3142.9 | 8810.1 | 5.66 | 6.6 | 3.38 |
| IPFC | Ivory Point AAA CLO ETF | Ivory Point Funds | CLO | 850 | 2019-06-14 | Live |   | 0.55 | 214.8 | 561 | 1124.6 | 3427 | 5.6 | 6.17 | 4.05 |
| CIGA | Continental Index ABS Core ETF | Continental Index Group | ABS | 238500 | 2019-09-09 | Live |   | 0.28 | 401.2 | 1198.9 | 2233.8 | 4839.3 | 5.69 | 6.7 | 3.93 |
| OASA | Oakvane Asset-Backed Income ETF | Oakvane Advisors | ABS | 0 | 2019-11-08 | Live |   | 0.55 | 91.2 | 219.8 | 436 | 1058.2 | 5.99 | 6.27 | 3.84 |
| TAMS | Tidewell Short ABS ETF | Tidewell Asset Mgmt | ABS | 7290 | 2020-06-10 | Live |   | 0.55 | 33.2 | 62.5 | 97.3 | 214.1 | 5.86 | 6.18 | 3.96 |
| BGMS | Blackfriars Global Securitized Income ETF | Blackfriars Global | Multi-sector securitized | 336900 | 2020-09-21 | Live |   | 0.23 | 899.7 | 2432.6 | 5069 | 9728.4 | 6.43 | 7.44 | 3.92 |
| LFAC | Larkmoor AAA CLO ETF | Larkmoor Funds | CLO | 1200 | 2020-10-19 | Liquidated | 2022-05-17 | 0.42 | 11.3 |   |   |   | n/a | n/a | n/a |
| WFSO | Westbridge Multi-Sector Securitized ETF | Westbridge Funds | Multi-sector securitized | 57100 | 2020-12-04 | Live |   | 0.25 | 357.3 | 925.1 | 1478.7 | 2944.5 | 6.51 | 6.59 | 3.93 |
| HMLD | Hudson Meridian Short Duration Structured Credit ETF | Hudson Meridian | Short-dur structured credit | 100000 | 2021-03-25 | Live |   | 0.23 | 555.4 | 1676.4 | 3020.1 | 6562.7 | 7.09 | 7.4 | 4.79 |
| PHAS | Pennant Hill Short Securitized Income ETF | Pennant Hill Advisors | Short-dur structured credit | 1330 | 2021-04-23 | Liquidated | 2023-07-11 | 0.38 | 16.2 | 12.8 |   |   | n/a | n/a | n/a |
| WCMI | Wexcombe Active MBS ETF | Wexcombe Capital | Agency/non-agency MBS | 420 | 2021-06-07 | Live |   | 0.55 | 168.3 | 412.5 | 694.8 | 1294.4 | 5.75 | 7.22 | 3.76 |
| SAMS | Sterling Atlas Multi-Sector Securitized ETF | Sterling Atlas | Multi-sector securitized | 42300 | 2021-08-19 | Live |   | 0.23 | 289.2 | 766.5 | 1424.1 | 2958.8 | 7.05 | 6.34 | 4.56 |
| APMS | Ashdown &amp; Pryce Securitized Opportunities ETF | Ashdown &amp; Pryce | Multi-sector securitized | 360 | 2021-09-06 | Live |   | 0.38 | 18.4 | 26.7 | 30.9 | 35.5 | 6.02 | 6.56 | 4.14 |
| NRAC | Northam Ridge ABS Core ETF | Northam Ridge | ABS | 2170 | 2021-11-16 | Live |   | 0.42 | 71.8 | 134.9 | 208.1 | 323 | 5.61 | 5.95 | n/a |
| MCCS | Marrow Creek ABS Core ETF | Marrow Creek Capital | ABS | 6450 | 2022-01-18 | Live |   | 0.4 | 96.4 | 236.1 | 384.2 | 631.6 | 6.11 | 6.44 | n/a |
| GHMI | Great Harbor Active MBS ETF | Great Harbor | Agency/non-agency MBS | 27500 | 2022-02-14 | Live |   | 0.34 | 468.8 | 982 | 1723.4 | 2492.9 | 6.49 | 5.85 | n/a |
| SISO | Saltgrass Securitized Income ETF | Saltgrass Investments | Multi-sector securitized | 5440 | 2022-03-09 | Live |   | 0.49 | 29.1 | 41.3 | 48.2 | 55.8 | 5.53 | 7.06 | n/a |
| UDLC | Union Prime Securitized Income ETF | Union Prime Asset Mgmt | Multi-sector securitized | 223100 | 2022-05-06 | Live |   | 0.25 | 720.4 | 1849.4 | 3694.8 | 6182.9 | 6.36 | 6.56 | n/a |
| QCBC | Quillbrook AAA CLO ETF | Quillbrook Capital | CLO | 3730 | 2022-06-16 | Liquidated | 2025-03-24 | 0.42 | 21.9 | 18.6 |   |   | n/a | n/a | n/a |
| GTCS | Glenmark Multi-Sector Securitized ETF | Glenmark Trust Co. | Multi-sector securitized | 3370 | 2022-08-12 | Live |   | 0.55 | 103.9 | 262.7 | 588.9 | 739 | 6.6 | 7.14 | n/a |
| CIGI | Continental Index CLO Income ETF | Continental Index Group | CLO | 321500 | 2022-09-26 | Live |   | 0.34 | 942.2 | 2877.9 | 6140.4 | 7696 | 6.21 | 6.66 | n/a |
| CPSS | Corvane Short Duration Structured Credit ETF | Corvane Partners | Short-dur structured credit | 130 | 2022-10-21 | Live |   | 0.38 | 52.6 | 88.4 | 142.7 | 193.7 | 6.8 | 6.82 | n/a |
| PRBC | Palisade Run AAA CLO ETF | Palisade Run | CLO | 2240 | 2022-11-23 | Live |   | 0.42 | 326.1 | 911.7 | 1893.5 | 2227.6 | 6.45 | 6.26 | n/a |
| BGSS | Blackfriars Global Low Duration Securitized ETF | Blackfriars Global | Short-dur structured credit | 408600 | 2022-12-09 | Live |   | 0.2 | 380.6 | 1089.1 | 2389.2 | 3348.5 | 6 | 7.72 | n/a |
| HSAC | Hartsell Street AAA CLO ETF | Hartsell Street | CLO | 0 | 2023-01-23 | Live |   | 0.49 | 149.7 | 396.2 | 871.4 | 1112.3 | 5.99 | 7.06 | n/a |
| HMSI | Hudson Meridian Multi-Sector Securitized ETF | Hudson Meridian | Multi-sector securitized | 128700 | 2023-02-06 | Live |   | 0.29 | 531.4 | 1466.7 | 2843.9 | 3417.3 | 6.88 | 7.41 | n/a |
| FHSI | Fenwick Harbor Securitized Opportunities ETF | Fenwick Harbor | Multi-sector securitized | 920 | 2023-02-14 | Live |   | 0.4 | 37.4 | 58.2 | 66.4 | 70.2 | 5.84 | 6.05 | n/a |
| SFCI | Stonequay AAA CLO ETF | Stonequay Funds | CLO | 910 | 2023-03-20 | Live |   | 0.49 | 118.7 | 251.6 | 397.5 | 442.9 | 6.11 | 6.42 | n/a |
| KRMS | Kestrel Row Securitized Opportunities ETF | Kestrel Row | Multi-sector securitized | 0 | 2023-04-21 | Live |   | 0.55 | 411.4 | 1243.8 | 2655.1 | 3127 | 6.03 | 7.33 | n/a |
| BISD | Bellhaven Short Securitized Income ETF | Bellhaven Investments | Short-dur structured credit | 9350 | 2023-05-08 | Live |   | 0.35 | 84.5 | 181.3 | 274.6 | 302.2 | 6.16 | 6.76 | n/a |
| WFLD | Westbridge Short Securitized Income ETF | Westbridge Funds | Short-dur structured credit | 80300 | 2023-05-22 | Live |   | 0.23 | 623 | 1983.7 | 3961.8 | 4535.2 | 6.05 | 6.42 | n/a |
| DFIS | Dunmore Fixed Income Securitized Opportunities ETF | Dunmore Fixed Income | Multi-sector securitized | 100 | 2023-06-05 | Live |   | 0.45 | 187.5 | 642.3 | 1487.2 | 1648.7 | 6.71 | 6.58 | n/a |
| SASI | Sterling Atlas Structured Income ETF | Sterling Atlas | Multi-sector securitized | 57900 | 2023-07-24 | Live |   | 0.28 | 234.8 | 695 | 1262 | 1318.2 | 6.46 | 7.27 | n/a |
| RAMC | Redthorn CLO Income ETF | Redthorn Asset Mgmt | CLO | 620 | 2023-08-14 | Live |   | 0.49 | 131.6 | 287.4 | 502.3 | 512.3 | 5.76 | 6.28 | n/a |
| GHBC | Great Harbor BBB CLO ETF | Great Harbor | CLO | 38300 | 2023-09-07 | Live |   | 0.34 | 428.5 | 1360.7 | 2608 | 2608 | 6.35 | 6.62 | n/a |
| DAMS | Drayton Short Duration Structured Credit ETF | Drayton Asset Mgmt | Short-dur structured credit | 0 | 2023-11-06 | Live |   | 0.33 | 104.6 | 218.4 |   | 321.6 | 6.43 | n/a | n/a |
| MASI | Marlowe Structured Income ETF | Marlowe Advisors | Multi-sector securitized | 6040 | 2024-01-17 | Live |   | 0.39 | 47.3 | 90.8 |   | 118.9 | 6.88 | n/a | n/a |
| UMAA | Union Prime Multi-Sector Securitized ETF | Union Prime Asset Mgmt | Multi-sector securitized | 253100 | 2024-02-19 | Live |   | 0.18 | 690 | 1587 |   | 1900 | 6.28 | n/a | n/a |
| CHAB | Cobalt Hill Asset-Backed Income ETF | Cobalt Hill | ABS | 1210 | 2024-03-21 | Live |   | 0.36 | 88.1 | 177.4 |   | 225.7 | 6.53 | n/a | n/a |
| BGBC | Blackfriars Global BBB CLO ETF | Blackfriars Global | CLO | 493000 | 2024-04-24 | Live |   | 0.2 | 820 | 1886 |   | 2361.2 | 6.85 | n/a | n/a |
| SPCR | Sable Point Residential Credit Income ETF | Sable Point Capital | Agency/non-agency MBS | 0 | 2024-05-13 | Live |   | 0.34 | 31.5 | 64.5 |   | 72.9 | 6.28 | n/a | n/a |
| SCAC | Summerlin Cross CLO Income ETF | Summerlin Cross | CLO | 0 | 2024-06-07 | Live |   | 0.36 | 171.7 | 352.9 |   | 385.7 | 6.12 | n/a | n/a |
| CDTI | Continental Index BBB CLO ETF | Continental Index Group | CLO | 388000 | 2024-07-15 | Live |   | 0.23 | 540 | 1242 |   | 1352.6 | 6.27 | n/a | n/a |
| VCAB | Vantry Short ABS ETF | Vantry Capital | ABS | 4390 | 2024-08-21 | Live |   | 0.34 | 66.2 | 119.1 |   | 120 | 6.42 | n/a | n/a |
| HEED | Hudson Meridian Securitized Income ETF | Hudson Meridian | Multi-sector securitized | 158600 | 2024-09-05 | Live |   | 0.18 | 410 | 943 |   | 943 | 6.71 | n/a | n/a |
| PHAC | Pennant Hill AAA CLO ETF | Pennant Hill Advisors | CLO | 1520 | 2024-10-07 | Live |   | 0.36 | 238.9 |   |   | 451.9 | 5.56 | n/a | n/a |
| BRSA | Brightwater Row ABS Core ETF | Brightwater Row | ABS | 0 | 2024-11-11 | Live |   | 0.35 | 14.2 |   |   | 18.8 | 6.59 | n/a | n/a |
| SBXS | Sterling Atlas Securitized Income ETF | Sterling Atlas | Multi-sector securitized | 79100 | 2025-01-13 | Live |   | 0.29 | 330 |   |   | 489.9 | 6.32 | n/a | n/a |
| RFAC | Rookwood CLO Income ETF | Rookwood Funds | CLO | 4320 | 2025-01-20 | Live |   | 0.39 | 129.3 |   |   | 187.9 | 5.62 | n/a | n/a |
| CIAB | Castellan Income Short ABS ETF | Castellan Income | ABS | 380 | 2025-02-24 | Live |   | 0.34 | 22.7 |   |   | 27.3 | 6.76 | n/a | n/a |
| ESSI | Elmhurst Street Structured Income ETF | Elmhurst Street | Multi-sector securitized | 910 | 2025-04-23 | Live |   | 0.39 | 61.8 |   |   | 80.3 | 6.33 | n/a | n/a |
| WFBC | Westbridge BBB CLO ETF | Westbridge Funds | CLO | 109500 | 2025-05-23 | Live |   | 0.25 | 480 |   |   | 623.9 | 5.85 | n/a | n/a |
| TFSS | Thornfield Short Securitized Income ETF | Thornfield Funds | Short-dur structured credit | 1250 | 2025-06-24 | Live |   | 0.29 | 38.9 |   |   | 43.3 | 6.17 | n/a | n/a |
| OLLD | Osprey Ledge Low Duration Securitized ETF | Osprey Ledge | Short-dur structured credit | 2250 | 2025-07-22 | Live |   | 0.33 | 72.4 |   |   | 77.3 | 6.16 | n/a | n/a |
| GHSI | Great Harbor Securitized Opportunities ETF | Great Harbor | Multi-sector securitized | 56300 | 2025-10-16 | Live |   | 0.25 |   |   |   | 386.9 | n/a | n/a | n/a |
| LFMI | Larkmoor Mortgage Income ETF | Larkmoor Funds | Agency/non-agency MBS | 2450 | 2025-11-13 | Live |   | 0.29 |   |   |   | 26.3 | n/a | n/a | n/a |
| TBCS | Tamsin Bay Multi-Sector Securitized ETF | Tamsin Bay Capital | Multi-sector securitized | 0 | 2025-12-09 | Live |   | 0.33 |   |   |   | 82.2 | n/a | n/a | n/a |

… (17 more rows and more columns in the original file)

**Sheet: CRM**

| CRM indications, stage-weighted |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CRM export of 7 October 2026. \$M. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Opp ID | Firm | Location | Channel | Wholesaler | Last contact | Stage | Stage probability (%) | Indicated first 12 months (\$M) | Source of money | Minimum before purchase | Notes | Stage-weighted (\$M) | Weighted, from our own fund (\$M) | Can buy in year one? (base case) | Weighted, can buy (\$M) |
| OPP-26-1180 | Trinity Bluff Wealth Partners | Dallas, TX | RIA | J. Robinson | 2026-09-22 | Written indication | 75 | 18 | Third-party ETF | None | Would replace a CLO ETF; wants monthly holdings | 13.5 | 0 | 1 | 13.5 |
| OPP-26-1188 | Alamo Heights Advisory | San Antonio, TX | RIA | J. Robinson | 2026-09-15 | Verbal | 50 | 8 | CB Short Duration Bond Fund | None | Likes the wrapper for taxable accounts | 4 | 4 | 1 | 4 |
| OPP-26-1198 | Preston Hollow Family Office | Dallas, TX | Family office | J. Robinson | 2026-09-30 | Written indication | 75 | 12 | Cash / T-bills | None | Invested with us since 2017 | 9 | 0 | 1 | 9 |
| OPP-26-1205 | Red River Trust Company | Wichita Falls, TX | Bank trust | J. Robinson | 2026-08-26 | Verbal | 50 | 10 | Individual bonds | \$100M AUM | Trust committee meets quarterly | 5 | 0 | 0 | 0 |
| OPP-26-1209 | Sabine Financial Group | Beaumont, TX | Independent B/D | J. Robinson | 2026-08-19 | Interested | 25 | 9 | Third-party mutual fund | \$100M AUM and 1-yr record | Home office research gatekeeper | 2.25 | 0 | 0 | 0 |
| OPP-26-1215 | Hill Country Retirement Advisors | Austin, TX | RIA | J. Robinson | 2026-09-09 | Verbal | 50 | 6 | CB Short Duration Bond Fund | None | Model sleeve, \~140 accounts | 3 | 3 | 1 | 3 |
| OPP-26-1223 | Permian Basin Wealth | Midland, TX | RIA | J. Robinson | 2026-09-17 | Interested | 25 | 5 | Cash / T-bills | None |   | 1.25 | 0 | 1 | 1.25 |
| OPP-26-1233 | Lakewood Planning Collective | Dallas, TX | RIA | J. Robinson | 2026-08-12 | Meeting held | 10 | 4 | Third-party ETF | None |   | 0.4 | 0 | 1 | 0.4 |
| OPP-26-1240 | Brazos Valley Bank Trust | College Station, TX | Bank trust | J. Robinson | 2026-09-03 | Interested | 25 | 7 | Individual bonds | \$50M AUM |   | 1.75 | 0 | 1 | 1.75 |
| OPP-26-1244 | Gulfstream Row Advisors | Houston, TX | RIA | J. Robinson | 2026-09-24 | Verbal | 50 | 11 | Third-party ETF | None | Wants spread under 5 bps before trading size | 5.5 | 0 | 1 | 5.5 |
| OPP-26-1250 | Bayou City Wealth Mgmt | Houston, TX | RIA | J. Robinson | 2026-09-25 | Written indication | 75 | 9 | CB Short Duration Bond Fund | None | Switching I shares held at custodian | 6.75 | 6.75 | 1 | 6.75 |
| OPP-26-1258 | Harwood Street Securities | Dallas, TX | Regional B/D | J. Robinson | 2026-07-30 | Interested | 25 | 15 | Third-party mutual fund | \$100M AUM and 1-yr record | Due diligence questionnaire received | 3.75 | 0 | 0 | 0 |
| OPP-26-1268 | Panhandle Investment Group | Amarillo, TX | RIA | J. Robinson | 2026-08-28 | Meeting held | 10 | 3 | Cash / T-bills | None |   | 0.3 | 0 | 1 | 0.3 |
| OPP-26-1275 | Cross Timbers Advisors | Fort Worth, TX | RIA | J. Robinson | 2026-10-01 | Verbal | 50 | 7 | Third-party ETF | None |   | 3.5 | 0 | 1 | 3.5 |
| OPP-26-1279 | Galveston Bay Planning | League City, TX | RIA | J. Robinson | 2026-07-22 | Meeting held | 10 | 4 | CB Short Duration Bond Fund | None | Follow up in Nov | 0.4 | 0.4 | 1 | 0.4 |
| OPP-26-1285 | Ouachita Trust &amp; Investment | Monroe, LA | Bank trust | J. Robinson | 2026-09-10 | Interested | 25 | 6 | Individual bonds | None |   | 1.5 | 0 | 1 | 1.5 |
| OPP-26-1293 | Crescent Levee Wealth | New Orleans, LA | RIA | J. Robinson | 2026-08-31 | Interested | 25 | 5 | Third-party ETF | None |   | 1.25 | 0 | 1 | 1.25 |
| OPP-26-1303 | Sooner Plains Advisors | Oklahoma City, OK | RIA | N. Garza | 2026-09-16 | Verbal | 50 | 8 | Third-party mutual fund | None | Wants to see record net of fee | 4 | 0 | 1 | 4 |
| OPP-26-1310 | Arkansas River Capital | Tulsa, OK | RIA | N. Garza | 2026-09-18 | Interested | 25 | 6 | CB Short Duration Bond Fund | None |   | 1.5 | 1.5 | 1 | 1.5 |
| OPP-26-1314 | Ozark Summit Financial | Bentonville, AR | RIA | N. Garza | 2026-08-25 | Interested | 25 | 5 | Cash / T-bills | None |   | 1.25 | 0 | 1 | 1.25 |
| OPP-26-1320 | First Prairie Trust | Wichita, KS | Bank trust | N. Garza | 2026-09-02 | Verbal | 50 | 9 | Individual bonds | \$50M AUM |   | 4.5 | 0 | 1 | 4.5 |
| OPP-26-1328 | Country Club Plaza Advisors | Kansas City, MO | RIA | N. Garza | 2026-09-23 | Interested | 25 | 8 | Third-party ETF | None | Holds two CLO ETFs already | 2 | 0 | 1 | 2 |
| OPP-26-1338 | Gateway Arch Securities | St. Louis, MO | Regional B/D | N. Garza | 2026-08-05 | Meeting held | 10 | 14 | Third-party mutual fund | 3-yr record | Platform committee Q1 2027 | 1.4 | 0 | 0 | 0 |
| OPP-26-1345 | Front Range Fiduciary | Denver, CO | RIA | N. Garza | 2026-09-29 | Verbal | 50 | 10 | Third-party ETF | None |   | 5 | 0 | 1 | 5 |
| OPP-26-1349 | High Desert Wealth | Albuquerque, NM | RIA | N. Garza | 2026-08-20 | Meeting held | 10 | 3 | Cash / T-bills | None |   | 0.3 | 0 | 1 | 0.3 |
| OPP-26-1355 | Saguaro Ridge Planning | Phoenix, AZ | RIA | N. Garza | 2026-09-11 | Interested | 25 | 6 | Third-party ETF | None |   | 1.5 | 0 | 1 | 1.5 |
| OPP-26-1363 | Camelback Retirement Partners | Scottsdale, AZ | RIA | N. Garza | 2026-07-28 | Interested | 25 | 5 | CB Short Duration Bond Fund | None |   | 1.25 | 1.25 | 1 | 1.25 |
| OPP-26-1373 | Volunteer State Advisors | Nashville, TN | RIA | N. Garza | 2026-09-08 | Interested | 25 | 7 | Third-party mutual fund | None |   | 1.75 | 0 | 1 | 1.75 |
| OPP-26-1380 | Bluff City Trust | Memphis, TN | Bank trust | N. Garza | 2026-08-13 | Meeting held | 10 | 6 | Individual bonds | \$100M AUM |   | 0.6 | 0 | 0 | 0 |
| OPP-26-1384 | Peachtree Corners Wealth | Atlanta, GA | RIA | N. Garza | 2026-09-21 | Interested | 25 | 9 | Third-party ETF | None |   | 2.25 | 0 | 1 | 2.25 |
| OPP-26-1390 | Chattahoochee Securities | Atlanta, GA | Independent B/D | N. Garza | 2026-07-16 | Meeting held | 10 | 12 | Third-party mutual fund | 3-yr record | Asked for composite DDQ | 1.2 | 0 | 0 | 0 |
| OPP-26-1398 | Magnolia Coast Advisors | Mobile, AL | RIA | N. Garza | 2026-08-18 | Meeting held | 10 | 3 | Cash / T-bills | None |   | 0.3 | 0 | 1 | 0.3 |
| OPP-26-1408 | Piedmont Oak Planning | Charlotte, NC | RIA | N. Garza | 2026-09-14 | Interested | 25 | 6 | Third-party ETF | None |   | 1.5 | 0 | 1 | 1.5 |
| OPP-26-1415 | Great Bend Cooperative Trust | Great Bend, KS | Bank trust | N. Garza | 2026-10-02 | Written indication | 75 | 4 | Cash / T-bills | None |   | 3 | 0 | 1 | 3 |
| Total |   |   |   |   |   |   |   | 260 |   |   |   | 96.4 | 16.9 |   | 82.2 |
| Column O: firms with a 1-year or 3-year record rule cannot buy in year one. Firms with a minimum fund size can buy only if base-case assets reach it by month 12. |   |   |   |   |   |   |   |   |   |   |   | Share from our own fund: |   |   | 0.1753 |

**Sheet: Composite**

| Composite record |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Monthly gross returns from the composite file, %. Annualized results on the right. |   |   |   |   |   |   |   |
| Month end | Composite, gross (%) | Policy benchmark (%) | Composite assets (\$M) | Annualized to 30 September 2026 (%) | 1 year | 3 years | 5 years |
| 2019-01-31 | 0.5 | 0.35 | 1849 | Composite, gross | 7.3849 | 7.6707 | 5.0042 |
| 2019-02-28 | 0.58 | 0.43 | 1846 | Policy benchmark | 5.8487 | 5.9753 | 3.3399 |
| 2019-03-31 | 0.19 | 0.11 | 1874 | Composite less proposed fee | 6.9949 | 7.2807 | 4.6142 |
| 2019-04-30 | 0.47 | 0.49 | 1901 | Less trading cost and private deals (per Barbara Aguilar) | 6.6949 | 6.9807 | 4.3142 |
| 2019-05-31 | 0.24 | 0.19 | 1902 | Peer median, all live funds |   | 6.595 | 3.93 |
| 2019-06-30 | 0.38 | 0.41 | 1902 | Margin over median: proposed fee only (T4) |   | 0.6857 | 0.6842 |
| 2019-07-31 | 0.18 | 0.43 | 1932 | Margin over median: after both adjustments |   | 0.3857 | 0.3842 |
| 2019-08-31 | 0.03 | 0.11 | 1912 | Live funds with this record |   | 32 | 11 |
| 2019-09-30 | 0.55 | 0.65 | 1973 |   |   |   |   |
| 2019-10-31 | 0.98 | 0.58 | 1979 | March 2020 | -5.98 | -2.02 | composite, benchmark |
| 2019-11-30 | 0.71 | 0.69 | 1970 | Calendar 2020 | 3.0439 | 3.3782 | composite, benchmark |
| 2019-12-31 | 0.31 | 0.37 | 2003 | Both test windows start after March 2020, so T4 does not see the stress month. |   |   |   |
| 2020-01-31 | 0.42 | 0.68 | 2024 |   |   |   |   |
| 2020-02-29 | 0.22 | 0.68 | 2022 |   |   |   |   |
| 2020-03-31 | -5.98 | -2.02 | 2049 |   |   |   |   |
| 2020-04-30 | 2.02 | 0.98 | 2055 |   |   |   |   |
| 2020-05-31 | 1.72 | 0.78 | 2068 |   |   |   |   |
| 2020-06-30 | 1.22 | 0.58 | 2068 |   |   |   |   |
| 2020-07-31 | 0.92 | 0.48 | 2092 |   |   |   |   |
| 2020-08-31 | 0.62 | 0.28 | 2079 |   |   |   |   |
| 2020-09-30 | 0.42 | 0.18 | 2102 |   |   |   |   |
| 2020-10-31 | 0.32 | 0.08 | 2124 |   |   |   |   |
| 2020-11-30 | 0.72 | 0.38 | 2143 |   |   |   |   |
| 2020-12-31 | 0.62 | 0.28 | 2168 |   |   |   |   |
| 2021-01-31 | -0.03 | -0.05 | 2171 |   |   |   |   |
| 2021-02-28 | 0.36 | 0.28 | 2188 |   |   |   |   |
| 2021-03-31 | 0.43 | 0.4 | 2217 |   |   |   |   |
| 2021-04-30 | 0.28 | 0.07 | 2191 |   |   |   |   |
| 2021-05-31 | -0.08 | -0.33 | 2238 |   |   |   |   |
| 2021-06-30 | 0.15 | -0.14 | 2257 |   |   |   |   |
| 2021-07-31 | 0.69 | 0.7 | 2237 |   |   |   |   |
| 2021-08-31 | 0.36 | 0.52 | 2272 |   |   |   |   |
| 2021-09-30 | -0.14 | -0.08 | 2321 |   |   |   |   |
| 2021-10-31 | -0.4 | -0.57 | 2295 |   |   |   |   |
| 2021-11-30 | -0.33 | -0.46 | 2287 |   |   |   |   |
| 2021-12-31 | 0.76 | 0.27 | 2311 |   |   |   |   |
| 2022-01-31 | -0.06 | -0.33 | 2309 |   |   |   |   |
| 2022-02-28 | -0.4 | -0.57 | 2334 |   |   |   |   |
| 2022-03-31 | -0.54 | -0.59 | 2382 |   |   |   |   |
| 2022-04-30 | -0.76 | -1.13 | 2371 |   |   |   |   |
| 2022-05-31 | -0.1 | -0.08 | 2430 |   |   |   |   |
| 2022-06-30 | 0.24 | -0.16 | 2385 |   |   |   |   |
| 2022-07-31 | -0.19 | -0.25 | 2416 |   |   |   |   |
| 2022-08-31 | -0.41 | -0.37 | 2460 |   |   |   |   |
| 2022-09-30 | -0.88 | -1.09 | 2396 |   |   |   |   |
| 2022-10-31 | -0.02 | -0.04 | 2461 |   |   |   |   |
| 2022-11-30 | -0.03 | 0.03 | 2446 |   |   |   |   |
| 2022-12-31 | -0.1 | 0.1 | 2500 |   |   |   |   |
| 2023-01-31 | 0.86 | 0.8 | 2465 |   |   |   |   |
| 2023-02-28 | 0.83 | 0.51 | 2512 |   |   |   |   |
| 2023-03-31 | 0.22 | 0.29 | 2519 |   |   |   |   |
| 2023-04-30 | 0.52 | 0.2 | 2566 |   |   |   |   |
| 2023-05-31 | 0.74 | 0.77 | 2579 |   |   |   |   |
| 2023-06-30 | 0.45 | 0.2 | 2577 |   |   |   |   |
| 2023-07-31 | 0.3 | 0.44 | 2586 |   |   |   |   |
| 2023-08-31 | 1.36 | 0.88 | 2572 |   |   |   |   |
| 2023-09-30 | 0.22 | 0.2 | 2647 |   |   |   |   |

… (36 more rows in the original file)

… (5 more sheets in the original file: M\_Base, M\_Down, M\_Up, M\_Sponsor, Checks)

## CBSI evaluation paper.docx

[Open the file](output/CBSI%20evaluation%20paper.docx) · Word document, 163 KB

To: Product Committee \| From: Timothy Patel, Fund Strategy \| 20 October 2026, for the meeting of 28 October

**Recommendation: go ahead, with changes.** Approve CBSI at the proposed 0.39% fee and \$25 million of seed, but launch it as a series of Halyard Series Trust, not in our own trust. Our forecast is less than half the sponsor’s. On that forecast Halyard meets all seven PC-04 tests: the launch is paid back in month 56, and the downside case loses \$2.1 million. Our own trust misses three tests: it is still \$1.9 million short at month 60, and its downside loses \$4.0 million against a limit of \$2.5 million. Halyard passes the payback test narrowly. If outside money runs about 11% below our base case, the launch no longer pays back in five years. We still recommend it because the running loss is contained: if no client ever bought and we closed at month 36, we would have spent \$2.3 million. The Halyard agreement needs signing by 20 November.

Table 1. The PC-04 tests for each option

[TABLE]

#### 1. Two forecasts

PC-04 asks us to plan on comparable launches: funds at least three years old, from issuers with under \$10 billion in other ETFs at launch, counting closed funds as zero. There are 21. Three have closed, and six, including those three, had under \$75 million at month 36. The median fund is our base case and the quartiles are our downside and upside.

**The sponsor’s figures are about 2.3 to 2.5 times our base.** Only 4 of the 21 comparable launches had reached \$900 million by month 36. The \$1.65 billion average in the proposal leaves out funds that closed, and it is driven by the 14 launches from issuers with \$10 billion or more, which averaged \$2.9 billion.

**The CRM export supports our year one.** Weighted by stage, the \$260 million indicated becomes \$96 million, of which \$82 million is from firms whose own rules would let them buy in year one. Our base needs \$66 million of outside money by month 12. The sponsor’s needs \$185 million.

**The evidence outside the convention points both ways.** Three comparables were their issuer’s first ETF, and they reached \$436 million, \$871 million and \$2.7 billion at month 36. That helps Jordan’s case, but three funds are too few to plan on. Against it, small issuers that launched after September 2023 have grown more slowly: medians of \$66 million at month 12 (13 funds) and \$148 million at month 24 (six funds), compared with \$91 million and \$220 million in our base.

Table 2. The sponsor’s forecast beside ours

| **\$000 unless stated**                        | **Year 1** | **Year 2**  | **Year 3**  | **Year 4** | **Year 5** |
|------------------------------------------------|------------|-------------|-------------|------------|------------|
| **Total assets at year end, \$ million**       |            |             |             |            |            |
| Sponsor                                        | 210        | 540         | 900         | 1,250      | 1,600      |
| **Fund Strategy base**                         | **91**     | **220**     | **384**     | **549**    | **713**    |
| Fund Strategy downside                         | 33         | 58          | 66          | closed     | closed     |
| Fund Strategy upside                           | 150        | 396         | 695         | 993        | 1,292      |
| **Contribution in the year**                   |            |             |             |            |            |
| Sponsor, own trust                             | \(927\)    | \(68\)      | 1,176       | 2,387      | 3,542      |
| Base, own trust                                | (1,086)    | \(809\)     | \(338\)     | 194        | 694        |
| **Base, Halyard**                              | **(572)**  | **(333)**   | **79**      | **546**    | **998**    |
| **Cumulative contribution, after launch cost** |            |             |             |            |            |
| Sponsor, own trust                             | (1,502)    | (1,569)     | \(394\)     | 1,993      | 5,534      |
| Base, own trust                                | (1,661)    | (2,471)     | (2,809)     | (2,615)    | (1,921)    |
| **Base, Halyard**                              | **(883)**  | **(1,216)** | **(1,137)** | **(591)**  | **408**    |
| Downside, own trust                            | (1,716)    | (2,816)     | (3,969)     | (3,969)    | (3,969)    |
| Downside, Halyard                              | \(925\)    | (1,506)     | (2,146)     | (2,146)    | (2,146)    |

Figure 1. Assets, and what each route earns on our forecast

(picture: Left: total assets by month for the sponsor forecast and our base, upside and downside cases. Right: cumulative contribution by month for Halyard and our own trust, base and downside.)

#### 2. Our own trust or Halyard

**Halyard is cheaper whichever forecast is right.** It costs \$264,000 less to start and \$538,000 a year less in fixed cost, partly offset by an asset fee of 4 basis points (3 above \$500 million). It leaves us \$2.3 million better off by month 60 on our base and \$2.0 million better off on the sponsor’s forecast. With one fund, our own trust costs at least \$298,000 a year more at any size. Halyard breaks even at about \$225 million of outside assets, our own trust at about \$371 million, both before sales compensation. Jordan gives three reasons for our own trust:

- **Control.** This is real. On Halyard we remain the adviser and run the portfolio, but we do not pick the board or service providers. The part that matters to the portfolio is the basket process, so we ask for it in writing (condition 2).

- **Brand.** We name the fund either way. Halyard’s name would be on the prospectus. No advisor raises it in the CRM notes.

- **Later ETFs.** This is the best argument, but one fund does not make it. If each extra Halyard series cost as much as the first, our own trust would be cheaper to run with two ETFs averaging \$456 million or three averaging \$160 million. If we count the same cost items on both sides, two would not be enough and three would need to average about \$600 million. Halyard has not quoted for a second series (condition 1), and no second proposal is in front of the Committee.

Starting on Halyard keeps the choice open. Moving later needs a shareholder vote and about \$150,000, perhaps plus the \$375,000 cost of setting up our trust. By month 36 Halyard would have saved \$1.7 million in our base case. Timing favors Halyard too. Signing by 20 November allows a fund ready between 26 February and 12 March. Our own trust needs about four months from a late-November filing, which leaves no slack before 31 March. Barbara wants someone who has worked with market makers: Halyard’s fee includes a shared desk, while our own trust depends on a new hire.

#### 3. The fee: keep 0.39%

Table 3. What the fee does to the base case at month 60

| **Fee**                      | **0.33%** | **0.35%** | **0.37%** | **0.39%** | **0.42%** | **0.45%** | **0.49%** |
|------------------------------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| Halyard: cumulative, \$000   | \(531\)   | \(218\)   | 95        | 408       | 877       | 1,346     | 1,971     |
| Halyard: pays back           | Not by 60 | Not by 60 | Month 59  | Month 56  | Month 52  | Month 49  | Month 45  |
| Own trust: cumulative, \$000 | (2,859)   | (2,546)   | (2,234)   | (1,921)   | (1,452)   | \(983\)   | \(357\)   |

**A lower fee fails.** Halyard needs at least 0.36% to pay back by month 60. At 0.35% it would take about 19% more outside money in every month to end up where 0.39% does, and the sponsor does not expect a lower fee to change many decisions. **A higher fee would be hard to sell.** The 0.49% in T7 comes from older funds. The 20 small-issuer launches since September 2023 charge 0.29% to 0.39%, with a median of about 0.35%, so we would already be at the top of that range. **The fee does not save our own trust.** It would need 0.51%, which is above the T7 limit, and its downside loss would still be near \$3.9 million.

#### 4. Market, product and record

**Market.** The category has grown to \$95.9 billion and 61 funds, but inflows have leveled off: \$20.0 billion in nine months, against \$26.7 billion in all of 2025. Issuers that had \$10 billion or more at launch hold 79% of the assets. The top five’s share has fallen from 88% in 2021 to 69%, so there is room for others, but fees are dropping. The median for small-issuer launches was 0.47% in 2023 and 0.36% this year.

**Record.** It supports the product but flatters it. Barbara expects the ETF to pay 0.10% to 0.15% a year in trading cost the composite avoided, and to miss about 0.15% from private deals it cannot hold. After both, the margin over the peer median is still +0.39 points over three years and +0.38 over five. The ETF will also hold 10% to 15% below investment grade, against 4% in the composite. Neither test period includes March 2020, when the composite fell 5.98% and its benchmark 2.02%. Barbara did not have to sell then. An ETF might have.

**Capacity and overlap.** Barbara is comfortable with \$2.5 billion and can run \$1.5 billion with today’s team. Even our upside is under that, at \$1.3 billion. By stage-weighted CRM, 17.5% of the money would leave our Short Duration Bond Fund: \$125 million by month 60, or 11% of that fund. All our figures deduct the lost fees, \$0.8 million over five years. The sponsor’s do not.

#### 5. What could go wrong

Table 4. One change at a time, Halyard at 0.39%

| **Change**                                              | **Cumulative, \$000** | **What it tells us**                                  |
|---------------------------------------------------------|-----------------------|-------------------------------------------------------|
| Base case                                               | 408                   | Pays back in month 56                                 |
| Outside money 10% lower in every month                  | 25                    | Pays back in month 60, with nothing to spare          |
| Assets grow at the pace of recent small-issuer launches | (1,143)               | Does not pay back; our main doubt about the base case |
| Twice the transfers from our own fund                   | \(415\)               | Does not pay back                                     |
| No outside money; close at month 36                     | (2,288)               | Still inside the \$2.5M loss limit                    |
| Upside case                                             | 3,574                 | Pays back in month 39                                 |

**Losses on our seed are not in any test.** PC-04 models no market moves. A repeat of March 2020 would cost about \$1.5 million on \$25 million of seed. Added to the downside case, the total would be \$3.6 million. The Committee should accept that exposure knowingly.

**Why not send it back or pass?** The changes are ones the Committee can make on the 28th, and Halyard’s quote lapses on 30 November. Passing would be reasonable if the Committee sees no future in ETFs, since by design about half of launches like this do worse than our base. We think a limited loss is a fair price for finding out, with a record that beats the median after costs.

#### 6. Conditions of approval

| **Condition**                                                                                                                                                                                                                                                                 | **Who**                      | **By**                   |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|--------------------------|
| **1. Halyard terms in writing.** What we pay if we close at or before month 36 (the cost file does not say, and the downside has only \$354,000 of room); when the three-year term starts; renewal pricing; the price of a second and third series; help with any later move. | Jordan Bowman, Sharon Parker | Before signing, 20 Nov   |
| **2. Baskets and market makers.** Written custom-basket procedures, and Barbara’s confirmation that the Halyard desk has the experience she asked for.                                                                                                                        | Barbara Aguilar              | Before signing, 20 Nov   |
| **3. Fee.** 0.39%. Any waiver or cut comes back to the Committee.                                                                                                                                                                                                             | Jordan Bowman                | Standing                 |
| **4. Portfolio limits.** About 10% in short AAA asset-backed and T-bills. No more than 15% below investment grade without telling the Committee first; the 20% limit stays.                                                                                                   | Barbara Aguilar              | Before filing, late Nov  |
| **5. Seed.** Redeem as proposed at months 18 and 30. If outside assets are under \$50 million at month 18, ask the Committee first. Record who bears a market loss on the seed.                                                                                               | Sharon Parker                | Before funding, Mar 2027 |
| **6. Use of the record.** Counsel confirms whether and how the composite can be shown. Sales material states how the ETF will differ.                                                                                                                                         | Caleb Murray                 | Before filing, late Nov  |

If condition 1 or 2 cannot be met by 20 November, the proposal should come back to the Committee. It should not switch to our own trust by default. We would look at our own trust again when a second ETF proposal is ready.

#### 7. After launch: review levels

| **Total assets, including seed** | **Month 12 (Mar 2028)**                                       | **Month 24 (Mar 2029)**                                                | **Month 36 (Mar 2030)**                           |
|----------------------------------|---------------------------------------------------------------|------------------------------------------------------------------------|---------------------------------------------------|
| Our base case                    | \$91M                                                         | \$220M                                                                 | \$384M                                            |
| **Wider review if under**        | **\$50M**                                                     | **\$150M**                                                             | **\$225M**                                        |
| Why this level                   | None of the 7 comparables below it reached \$100M by month 36 | None of the 9 below it reached \$225M by month 36; all 12 above it did | Roughly where Halyard’s running costs are covered |

A wider review means deciding whether to continue, change the plan, merge or close. Under \$75 million at month 36, our recommendation would be to close.
