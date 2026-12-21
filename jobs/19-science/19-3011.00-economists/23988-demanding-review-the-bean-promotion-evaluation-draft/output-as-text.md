# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Review\_calculations.xlsx

[Open the file](output/Review_calculations.xlsx) · Excel workbook, 100 KB

**Sheet: Read me**

| Review of Carver Point draft v3: calculations |   |
|---|---|
| Work order WO-2026-0187. Supports the review report of 16 October 2026. |   |
| Sheet | What it holds |
| Report figures | Each figure in the report, with the live cell behind it and a check. |
| Return | The corrected return worked year by year in the same steps as Carver Point's model, and the draft reproduced below it. Live. |
| Scenarios | One live row per alternative: corrections alone and in sequence, ranges, supply assumptions, committee comments. |
| Inputs | Series and parameters with source files. Change the review parameters in C19, C21 and C22 to test other values. |
| Program cost | Program 420 by account and year, summed live from the ledger lines. |
| Ledger | The 151 Program 420 postings. |
| Regressions | Results pasted as values, with sample, method, standard errors and Stata command for each run. |
| Other checks | Discounting, the 35 cent proposal, break-even, conversions to percent, t-statistics, dates. |
| Lottery moves | The 22 fiscal 2024 flights moved after the draw. |
| New chain stores | Store counts in the twelve markets. |
| FY2024 lottery data | The 520 observations behind the lottery runs, so they can be repeated. |
| Method in brief | Return = gain in producer surplus to assessed growers / all amounts charged to Program 420, fiscal 2022 to 2026 (scope of work section 3). |
|   | Sales effect: fiscal 2024 only, when ten of 40 markets were drawn by lot each period. The draw is the instrument for the invoiced flight. The return uses the sum of the flight-period effect and the two periods after. |
|   | Added volume = volume in flighted market-periods x (1 - exp(-net lift)), as in the draft. A period-by-period count on the Return sheet differs by under 1 percent. |
|   | Price and surplus formulas are Carver Point's, unchanged. Only the inputs differ. |
| Judgments made | The fiscal 2024 effect is applied to all five years. The other years cannot give a clean estimate, because the chains' feature calendars are not in the files. |
|   | The supply elasticity is 0.9 in every year, because the program ran at the same rate for five crops before the window opens. Cases H1 to H3 on Scenarios show the alternatives. |
|   | Case H2 uses 0.6 for the third crop year, the midpoint of the desk's 0.3 and 0.9. The desk gives no figure for that year. |
|   | The demand and supply elasticities are the outlook desk's. They were not re-estimated. |
|   | Run L3 starts at period 3 so that every lagged flight was itself subject to the draw. Run L4 uses all 13 periods and gives the same net lift. |
|   | All dollars are those of the year in which they fell, as in the draft. |

**Sheet: Report figures**

| Where each figure in the report comes from |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every figure in the report that is not in the draft or quoted directly from an input file. "Agrees" compares the printed figure with the live cell. |   |   |   |   |   |   |
| Report section | Figure | As printed | Live value | Decimals | Agrees | Calculated on |
| 1, 3 | Corrected return (\$) | 0.48 | 0.4824 | 2 | Yes | Scenarios!S20 |
| 1, 4.5 | 95% range, low | 0.16 | 0.1562 | 2 | Yes | Scenarios!S22 |
| 1, 4.5 | 95% range, high | 0.8 | 0.7987 | 2 | Yes | Scenarios!S23 |
| 1, 4.5 | Range with assumptions varied, low | 0.11 | 0.1149 | 2 | Yes | Scenarios!S26 |
| 1, 4.5 | Range with assumptions varied, high | 1.05 | 1.051 | 2 | Yes | Scenarios!S27 |
| 1 | Return falls by more than nine-tenths | 0.97 | 0.9662 | 2 | Yes | 1-Scenarios!S20/Scenarios!S6 |
| 1 | Share of the flight-period gain lost afterward (about half) | 0.5 | 0.5039 | 2 | Yes | 1-Regressions!I54/Regressions!I49 |
| 3 | Finding 1 alone / running | 5 | 5.0035 | 2 | Yes | Scenarios!S8 |
| 3 | Finding 2 alone | 5.43 | 5.4338 | 2 | Yes | Scenarios!S10 |
| 3 | Finding 2 running | 1.9 | 1.9038 | 2 | Yes | Scenarios!S18 |
| 3 | Finding 3 alone | 5.47 | 5.4713 | 2 | Yes | Scenarios!S11 |
| 3 | Finding 3 running | 0.73 | 0.7285 | 2 | Yes | Scenarios!S19 |
| 3 | Finding 4 alone | 9.46 | 9.4568 | 2 | Yes | Scenarios!S14 |
| 3 | Net lift, percent | 4.8 | 4.7701 | 1 | Yes | 100\*(EXP(Inputs!C19)-1) |
| 3 | Added sales, corrected (thousand cwt) | 276 | 275.795 | 0 | Yes | Return!G6/1000 |
| 3 | Price effect, corrected (cents per cwt) | 6 | 5.8968 | 0 | Yes | 100\*Return!G9 |
| 3 | Gain to assessed growers (\$ million) | 2.9 | 2.9166 | 1 | Yes | Return!G11/1000000 |
| 3 | Program cost (\$ million) | 6 | 6.0456 | 1 | Yes | Return!G12/1000000 |
| 3 | Break-even, multiple of estimated effect (about twice) | 2.1 | 2.1273 | 1 | Yes | 'Other checks'!B27 |
| 3 | Other ways of running, lowest (L4 to L10) | 0.46 | 0.4641 | 2 | Yes | MIN(Scenarios!S37:S43) |
| 3 | Other ways of running, highest (L4 to L10) | 0.66 | 0.6568 | 2 | Yes | MAX(Scenarios!S37:S43) |
| 3 | Leave one market out, lowest | 0.41 | 0.4096 | 2 | Yes | Scenarios!S46 |
| 3 | Leave one market out, highest | 0.54 | 0.5417 | 2 | Yes | Scenarios!S47 |
| 3 | Redraw check, low | 0.11 | 0.108 | 2 | Yes | Scenarios!S24 |
| 3 | Redraw check, high | 0.85 | 0.8453 | 2 | Yes | Scenarios!S25 |
| 3 | Supply fixed | 1.72 | 1.7218 | 2 | Yes | Scenarios!S33 |
| 3 | Supply response begins July 2021 | 0.82 | 0.8232 | 2 | Yes | Scenarios!S34 |
| 3 | Weighted by households | 0.64 | 0.6398 | 2 | Yes | Scenarios!S40 |
| 4.1 | Sales in period before a flight, ranking years (%) | 1.7 | 1.6526 | 1 | Yes | 100\*'Other checks'!C37 |
| 4.1 | Drawn flights moved | 22 | 22 | 0 | Yes | 'Lottery moves'!D18 |
| 4.1 | Sales where moved flights went (%) | 17 | 16.9624 | 0 | Yes | 100\*'Other checks'!C38 |
| 4.1 | Sales where flights ran as drawn (%) | 11 | 11.0813 | 0 | Yes | 100\*'Other checks'!C39 |
| 4.1 | Sales where a drawn flight was lost (% below) | 4 | 4.2411 | 0 | Yes | -100\*'Other checks'!C40 |
| 4.1 | Lottery effect, same period only (%) | 9.5 | 9.4957 | 1 | Yes | 100\*'Other checks'!C36 |
| 4.1 | In the flight period (%) | 9.8 | 9.8473 | 1 | Yes | 100\*'Other checks'!C32 |
| 4.1 | One period after (% below) | 2.9 | 2.9169 | 1 | Yes | -100\*'Other checks'!C33 |
| 4.1 | Two periods after (% below) | 1.8 | 1.7564 | 1 | Yes | -100\*'Other checks'!C34 |
| 4.1 | Drop due to choice of markets (\$) | 4.75 | 4.7501 | 2 | Yes | Scenarios!S6-Scenarios!S16 |
| 4.1 | Drop due to later fall (\$) | 4.53 | 4.527 | 2 | Yes | Scenarios!S16-Scenarios!S17 |
| 4.2 | Assessed volume, five years (million cwt) | 49.43 | 49.43 | 2 | Yes | Inputs!G9 |
| 4.2 | U.S. production, five years (million cwt) | 129.9 | 129.9 | 1 | Yes | Inputs!G8 |
| 3, 4.2 | Assessed share (%) | 38 | 38.0523 | 0 | Yes | 100\*Inputs!G10 |
| 4.2 | Return to all U.S. growers (\$) | 1.27 | 1.2679 | 2 | Yes | Scenarios!S49 |
| 4.3 | Supply change alone | 4.96 | 4.9622 | 2 | Yes | Scenarios!S12 |
| 4.3 | Demand change alone | 19.5 | 19.5032 | 2 | Yes | Scenarios!S13 |
| 4.4 | Ledger total (\$) | 6045605 | 6045605 | 0 | Yes | 'Program cost'!G12 |
| 4.4 | Media placement (\$) | 4003500 | 4003500 | 0 | Yes | 'Program cost'!G6 |
| 4.4 | Share of cost left out (%) (a third) | 34 | 33.7783 | 0 | Yes | 100\*'Program cost'!G14 |
| 4.4 | Return without measurement and evaluation cost | 0.5 | 0.4971 | 2 | Yes | Scenarios!S50 |
| 4.5 | Draft interval with grouped errors, low | 13.52 | 13.5165 | 2 | Yes | Scenarios!S53 |
| 4.5 | Draft interval with grouped errors, high | 15.04 | 15.0386 | 2 | Yes | Scenarios!S54 |
| 4.6 | Sales step in the twelve markets (%) | 13 | 13.1358 | 0 | Yes | 100\*'Other checks'!C41 |
| 4.6 | Draft return with the step | 13.96 | 13.9612 | 2 | Yes | Scenarios!S57 |
| 5 | \$500,000 at the corrected return (\$ million) | 0.24 | 0.2412 | 2 | Yes | 'Other checks'!G21/1000000 |
| 5 | Revenue from 10 cents, average year (\$ thousand) | 989 | 988.6 | 0 | Yes | 'Other checks'!G19/1000 |
| 6, c.1 | Return without fiscal 2024 | 14.8 | 14.7988 | 2 | Yes | Scenarios!S52 |
| 6, c.2 | t-statistic, draft errors | 46 | 46.0073 | 0 | Yes | 'Other checks'!D46 |

… (15 more rows in the original file)

**Sheet: Return**

| Return to assessed growers, worked by year |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Same steps as Carver Point's Simulation sheet, with the four corrections. Change a parameter on Inputs and this sheet moves. |   |   |   |   |   |   |   |
| A. Corrected |   |   |   |   |   |   |   |
| Step | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 | Five years | Formula |
| Added volume (cwt) | 47922.9 | 55348.8 | 53211.8 | 55727.4 | 63584.3 | 275795 | lb / 100 x (1 - exp(-lift)) |
| Demand shift, share of disappearance | 0.0017 | 0.0018 | 0.0018 | 0.0018 | 0.0021 |   | Added volume / total disappearance |
| Price change, proportional | 0.0014 | 0.0015 | 0.0015 | 0.0014 | 0.0017 |   | Shift / (supply elasticity + demand elasticity) |
| Price change (\$/cwt) | 0.0576 | 0.065 | 0.0607 | 0.0531 | 0.0593 | 0.059 | Five-year column: weighted by U.S. production |
| Value of crop counted (\$) | 366691000 | 439899000 | 373684000 | 426734000 | 370129000 | 1977137000 | Assessed volume x grower price |
| Gain in producer surplus (\$) | 502392 | 645403 | 550798 | 606266 | 611737 | 2,916,595.97 | Value x price change x (1 + 0.5 x supply elasticity x price change) |
| Program cost (\$) | 1110247 | 1121983 | 1237048 | 1216546 | 1359781 | 6045605 | Inputs row 14 |
| Return per dollar | 0.4525 | 0.5752 | 0.4453 | 0.4984 | 0.4499 | 0.4824 | Gain / cost |
| B. Draft v3, reproduced |   |   |   |   |   |   |   |
| Step | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 | Five years | Formula |
| Added volume (cwt) | 136778 | 157973 | 151874 | 159054 | 181478 | 787157 | lb / 100 x (1 - exp(-lift)) |
| Demand shift, share of disappearance | 0.0049 | 0.0052 | 0.0053 | 0.0051 | 0.0059 |   | Added volume / total disappearance |
| Price change, proportional | 0.0102 | 0.0109 | 0.011 | 0.0106 | 0.0123 |   | Shift / (supply elasticity + demand elasticity) |
| Price change (\$/cwt) | 0.4302 | 0.4848 | 0.453 | 0.3963 | 0.4425 | 0.4401 | Five-year column: weighted by U.S. production |
| Value of crop counted (\$) | 964090000 | 1147370000 | 992920000 | 1114520000 | 976480000 | 5195380000 | U.S. production x grower price |
| Gain in producer surplus (\$) | 9,852,567.97 | 12,556,016.48 | 10,916,200.89 | 11,810,648.24 | 12,036,758.61 | 57,172,192.19 | Value x price change x (1 + 0.5 x supply elasticity x price change) |
| Program cost (\$) | 742180 | 768455 | 801320 | 829640 | 861905 | 4003500 | Inputs row 13 |
| Return per dollar | 13.2752 | 16.3393 | 13.6228 | 14.2359 | 13.9653 | 14.2806 | Gain / cost |
| Check: draft prints 14.28 |   |   |   |   |   | Agrees |   |
| C. Cross-check of added volume: each term applied to its own period |   |   |   |   |   |   |   |
| Step | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 | Five years | Formula |
| In the flight period (cwt) | 94358.8 | 108980 | 104773 | 109726 | 125196 | 543033 | Volume in those market-periods x (1 - exp(-coefficient)), run L3 |
| One period after (cwt) | -27577.9 | -32668.6 | -33468.2 | -34136.9 | -39609.5 | -167461 | Volume in those market-periods x (1 - exp(-coefficient)), run L3 |
| Two periods after (cwt) | -15337.9 | -18875.7 | -20312.7 | -20163.8 | -22738.7 | -97428.8 | Volume in those market-periods x (1 - exp(-coefficient)), run L3 |
| Net added volume (cwt) | 51443 | 57436 | 50991.8 | 55424.9 | 62847.6 | 278143 |   |
| Difference from block A |   |   |   |   |   | 0.0085 | Small, so block A keeps Carver Point's simpler step |

**Sheet: Scenarios**

| One row per case: every alternative return in the report |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is the full five-year calculation in one line. Yellow = base result. Lift and elasticities read from Inputs and Regressions. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Description | Lift | Demand elast. | Supply FY22 | Supply FY23 | Supply FY24 | Supply FY25 | Supply FY26 | Growers counted | Cost basis | Gain FY2022 | Gain FY2023 | Gain FY2024 | Gain FY2025 | Gain FY2026 |
| 1. The draft |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D0 | Draft v3 as printed | 0.1392 | 0.478 | 0 | 0 | 0 | 0 | 0 | U.S. | Media | 9,852,567.97 | 12,556,016.48 | 10,916,200.89 | 11,810,648.24 | 12,036,758.61 |
| 2. Each correction made alone to the draft |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A1 | Finding 1: lift from the lottery, net of the fall after the flight | 0.0466 | 0.478 | 0 | 0 | 0 | 0 | 0 | U.S. | Media | 3,452,029.24 | 4,399,232.38 | 3,824,692.69 | 4,138,078.85 | 4,217,300.80 |
| A1a | of which selection only: lottery lift, same period | 0.0907 | 0.478 | 0 | 0 | 0 | 0 | 0 | U.S. | Media | 6,575,306.78 | 8,379,506.79 | 7,285,143.32 | 7,882,070.51 | 8,032,969.75 |
| A2 | Finding 2: count assessed growers only | 0.1392 | 0.478 | 0 | 0 | 0 | 0 | 0 | Assessed | Media | 3,747,417.77 | 4,813,947.63 | 4,108,296.35 | 4,522,130.75 | 4,562,462.55 |
| A3 | Finding 3: both elasticities | 0.1392 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | U.S. | Media | 3,774,247.66 | 4,810,462.37 | 4,182,252.49 | 4,524,627.73 | 4,612,619.96 |
| A3a | supply elasticity only (0 to 0.9) | 0.1392 | 0.478 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | U.S. | Media | 3,423,106.14 | 4,362,865.12 | 3,793,104.98 | 4,103,649.05 | 4,183,339.12 |
| A3b | demand elasticity only (0.478 to 0.35) | 0.1392 | 0.35 | 0 | 0 | 0 | 0 | 0 | U.S. | Media | 13,455,792.82 | 17,147,931.07 | 14,908,411.50 | 16,129,971.03 | 16,438,773.19 |
| A4 | Finding 4: full program cost | 0.1392 | 0.478 | 0 | 0 | 0 | 0 | 0 | U.S. | Full | 9,852,567.97 | 12,556,016.48 | 10,916,200.89 | 11,810,648.24 | 12,036,758.61 |
| 3. Corrections added one after another |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C1a | Lottery lift, same period only | 0.0907 | 0.478 | 0 | 0 | 0 | 0 | 0 | U.S. | Media | 6,575,306.78 | 8,379,506.79 | 7,285,143.32 | 7,882,070.51 | 8,032,969.75 |
| C1 | ... plus the fall after the flight (finding 1 complete) | 0.0466 | 0.478 | 0 | 0 | 0 | 0 | 0 | U.S. | Media | 3,452,029.24 | 4,399,232.38 | 3,824,692.69 | 4,138,078.85 | 4,217,300.80 |
| C2 | ... plus assessed growers only (finding 2) | 0.0466 | 0.478 | 0 | 0 | 0 | 0 | 0 | Assessed | Media | 1,312,977.06 | 1,686,655.50 | 1,439,417.54 | 1,584,412.07 | 1,598,543.06 |
| C3 | ... plus both elasticities (finding 3) | 0.0466 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Media | 502392 | 645403 | 550798 | 606266 | 611737 |
| C4 | ... plus full program cost (finding 4) = CORRECTED RETURN | 0.0466 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Full | 502392 | 645403 | 550798 | 606266 | 611737 |
| 4. Range of the corrected return |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| G1 | Lift at low end of 95% interval | 0.0149 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Full | 162693 | 208999 | 178363 | 196328 | 198086 |
| G2 | Lift at high end of 95% interval | 0.0783 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Full | 831748 | 1,068,544.19 | 911917 | 1,003,735.43 | 1,012,862.08 |
| G3 | Lift at low end, redraw check | 0.0103 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Full | 112473 | 144484 | 123305 | 135725 | 136939 |
| G4 | Lift at high end, redraw check | 0.0831 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Full | 880230 | 1,130,833.84 | 965076 | 1,062,244.99 | 1,071,914.40 |
| G5 | Least favorable: low lift, high elasticities | 0.0149 | 0.5 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | Assessed | Full | 119627 | 153675 | 131149 | 144358 | 145651 |
| G6 | Most favorable: high lift, low elasticities | 0.0783 | 0.25 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | Assessed | Full | 1,094,431.70 | 1,406,015.07 | 1,199,920.92 | 1,320,737.14 | 1,332,751.56 |
| G7 | Supply elasticity low (0.7) | 0.0466 | 0.35 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | Assessed | Full | 598058 | 768299 | 655680 | 721711 | 728218 |
| G8 | Supply elasticity high (1.2) | 0.0466 | 0.35 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | Assessed | Full | 405173 | 520512 | 444214 | 488948 | 493364 |
| G9 | Demand elasticity low (0.25) | 0.0466 | 0.25 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Full | 546107 | 701565 | 598728 | 659022 | 664975 |
| G10 | Demand elasticity high (0.50) | 0.0466 | 0.5 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Full | 448535 | 576212 | 491749 | 541272 | 546150 |
| 5. The supply assumption |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| H1 | Supply fixed for all five years, as the draft assumes; all else corrected | 0.0466 | 0.35 | 0 | 0 | 0 | 0 | 0 | Assessed | Full | 1,793,151.53 | 2,303,489.52 | 1,965,833.10 | 2,163,854.20 | 2,183,153.09 |
| H2 | Supply responds as if promotion began 1 July 2021: 0, 0.3, 0.6 (midpoint), 0.9, 0.9 | 0.0466 | 0.35 | 0 | 0.3 | 0.6 | 0.9 | 0.9 | Assessed | Full | 1,793,151.53 | 1,240,865.10 | 724675 | 606266 | 611737 |
| H3 | Next-crop elasticity (0.3) in every year | 0.0466 | 0.35 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | Assessed | Full | 965924 | 1,240,865.10 | 1,058,975.28 | 1,165,629.46 | 1,176,104.01 |
| 6. Other ways to run the lottery estimate, all else corrected |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| VL4 | All 13 periods (run L4) | 0.0466 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Full | 502771 | 645890 | 551214 | 606724 | 612199 |
| VL5 | One period after only (run L5) | 0.064 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Full | 683949 | 878656 | 749861 | 825369 | 832848 |
| VL6 | Three periods after (run L6) | 0.0546 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Full | 586781 | 753820 | 643323 | 708107 | 714509 |
| VL7 | Weighted by households (run L7) | 0.0623 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Full | 666288 | 855966 | 730498 | 804056 | 811339 |
| VL8 | Shelf price left out (run L8) | 0.0448 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Full | 483342 | 620929 | 529912 | 583278 | 588539 |
| VL9 | No period effects (run L9) | 0.0489 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Full | 526866 | 676846 | 577632 | 635802 | 641543 |
| VL10 | Twelve new-chain markets dropped (run L10) | 0.0533 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Full | 572771 | 735820 | 627962 | 691199 | 697446 |
| VL11 | Flights as invoiced, draw ignored (not valid; shown for scale) (run L11) | 0.0992 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Full | 1,042,734.69 | 1,339,622.17 | 1,143,261.24 | 1,258,361.15 | 1,269,858.41 |
| VL1 | Same-period effect only: ignores the fall after the flight (run L1) | 0.0907 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Full | 957472 | 1,230,074.11 | 1,049,770.12 | 1,155,462.31 | 1,165,998.88 |
| VLa | Leave one market out, lowest | 0.0394 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Full | 426544 | 547960 | 467639 | 514734 | 519371 |
| VLb | Leave one market out, highest | 0.0525 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Full | 564098 | 724678 | 618453 | 680733 | 686884 |
| 7. Other definitions, all else corrected |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| W1 | All U.S. growers counted, not only assessed growers | 0.0466 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | U.S. | Full | 1,320,869.34 | 1,683,376.40 | 1,463,531.94 | 1,583,412.37 | 1,613,894.37 |
| W2 | Cost without measurement and evaluation (account 5310) | 0.0466 | 0.35 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | Assessed | Less 5310 | 502392 | 645403 | 550798 | 606266 | 611737 |
| 8. Committee comments, applied to the draft |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| M1 | Comment 1: FY2024 left out (lift 0.1446) | 0.1446 | 0.478 | 0 | 0 | 0 | 0 | 0 | U.S. | Media | 10,210,131.00 | 13,011,691.32 | 11,312,364.61 | 12,239,272.67 | 12,473,588.89 |
| M2a | Comment 2: errors grouped by market, low end | 0.1312 | 0.478 | 0 | 0 | 0 | 0 | 0 | U.S. | Media | 9,325,415.21 | 11,884,218.15 | 10,332,139.42 | 11,178,730.18 | 11,392,742.71 |
| M2b | Comment 2: errors grouped by market, high end | 0.1472 | 0.478 | 0 | 0 | 0 | 0 | 0 | U.S. | Media | 10,375,541.61 | 13,222,488.99 | 11,495,632.10 | 12,437,556.66 | 12,675,668.95 |
| M3 | Comment 3: price left out (lift 0.1436) | 0.1436 | 0.478 | 0 | 0 | 0 | 0 | 0 | U.S. | Media | 10,142,451.85 | 12,925,441.67 | 11,237,379.17 | 12,158,143.10 | 12,390,906.12 |
| M4 | Comment 4: period effects left out (lift 0.1441) | 0.1441 | 0.478 | 0 | 0 | 0 | 0 | 0 | U.S. | Media | 10,175,873.46 | 12,968,033.85 | 11,274,408.80 | 12,198,206.85 | 12,431,736.88 |
| M5a | Comment 5: step added for the new chain | 0.1359 | 0.478 | 0 | 0 | 0 | 0 | 0 | U.S. | Media | 9,632,263.91 | 12,275,263.13 | 10,672,113.93 | 11,546,561.38 | 11,767,615.91 |
| M5b | Comment 5: twelve markets thrown out (lift only; volumes as in the draft) | 0.1413 | 0.478 | 0 | 0 | 0 | 0 | 0 | U.S. | Media | 9,989,046.14 | 12,729,942.93 | 11,067,412.55 | 11,974,249.82 | 12,203,492.28 |
| M7a | Comment 7: shelf price elasticity imposed at -0.35 | 0.1404 | 0.478 | 0 | 0 | 0 | 0 | 0 | U.S. | Media | 9,931,220.76 | 12,656,250.83 | 11,003,344.64 | 11,904,932.34 | 12,132,847.74 |
| M7b | Comment 7: shelf price elasticity imposed at -0.65 | 0.1376 | 0.478 | 0 | 0 | 0 | 0 | 0 | U.S. | Media | 9,749,577.71 | 12,424,766.70 | 10,802,092.34 | 11,687,189.91 | 11,910,936.71 |

… (more columns in the original file)

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue = value typed or pasted from a source file. Black = formula. Green = formula that reads another sheet. |   |   |   |   |   |   |   |
| Series | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 | Five years | Source |
| Volume in market-periods with a flight (lb) | 105257942 | 121568291 | 116874586 | 122399741 | 139656739 | 605757299 | File 04, sum of volume\_lb where flight = 1. Equals return model v7, Inputs row 11. |
| Volume one period after a flight (lb) | 91786948 | 108730321 | 111391485 | 113617369 | 131831482 | 557357605 | File 04, volume\_lb where the same market had a flight one period earlier. FY2022 P1 unknown, left out. |
| Volume two periods after a flight (lb) | 85792630 | 105580966 | 113618609 | 112786182 | 127188761 | 544967148 | File 04, as above, two periods earlier. FY2022 P1-P2 unknown, left out. |
| U.S. production (million cwt) | 22.9 | 25.9 | 24.1 | 29.8 | 27.2 | 129.9 | File 09, Supply and use, row 6 |
| Assessed volume (million cwt) | 8.71 | 9.93 | 9.07 | 11.41 | 10.31 | 49.43 | File 09, Assessed volume, column B |
| Assessed share of U.S. production | 0.3803 | 0.3834 | 0.3763 | 0.3829 | 0.379 | 0.3805 | Formula |
| Grower price (\$/cwt) | 42.1 | 44.3 | 41.2 | 37.4 | 35.9 |   | File 09, Supply and use, row 16 |
| Total disappearance (million cwt) | 28 | 30.2 | 28.9 | 31.4 | 30.8 | 149.3 | File 09, Supply and use, row 14 (domestic use plus exports) |
| Program cost used in draft: media placement only (\$) | 742180 | 768455 | 801320 | 829640 | 861905 | 4003500 | File 08, account 5110 |
| Program cost, contract definition: all of Program 420 (\$) | 1110247 | 1121983 | 1237048 | 1216546 | 1359781 | 6045605 | File 08, all accounts net of credits (scope of work section 3) |
| Program cost without account 5310, measurement and evaluation (\$) | 1096247 | 1107483 | 1199048 | 1201346 | 1263281 | 5867405 | Sensitivity only |
| Parameter | Draft | Review | Low | High |   |   | Source |
| Lift, log points, net of the fall after the flight | 0.1392 | 0.0466 | 0.0149 | 0.0783 |   |   | Draft: Table 2 col 3. Review: lottery base, run L3. Low/high: 95% interval, errors grouped by market, t with 39 d.f. |
| Lift, same period only, lottery |   | 0.0907 |   |   |   |   | Run L1. Removes selection but not the fall after the flight. |
| Demand elasticity (absolute value) | 0.478 | 0.35 | 0.25 | 0.5 |   |   | Draft: shelf-price estimate. Review: file 09, Elasticities row 5, U.S. beans, all channels, grower price. |
| Supply elasticity | 0 | 0.9 | 0.7 | 1.2 |   |   | Draft: zero. Review: file 09, Elasticities row 8, three or more crop years on. The program has run at the same rate since July 2016 (file 06). |

**Sheet: Program cost**

| Program 420 by account |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Live sums over the 151 ledger lines on the Ledger sheet. |   |   |   |   |   |   |   |
| Account | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 | Five years |   |
| 5110 Media placement | 742180 | 768455 | 801320 | 829640 | 861905 | 4003500 |   |
| 5120 Agency commission and account service | 111327 | 115268 | 120198 | 124446 | 129286 | 600525 |   |
| 5130 Creative, audio and app assets | 96400 | 71250 | 118900 | 84300 | 102650 | 473500 |   |
| 5140 Retailer set-up fees, shelf tags | 84500 | 88200 | 91750 | 93400 | 97100 | 454950 |   |
| 5210 Program staff and travel | 61840 | 64310 | 66880 | 69560 | 72340 | 334930 |   |
| 5310 Audit, measurement and evaluation | 14000 | 14500 | 38000 | 15200 | 96500 | 178200 |   |
| Program cost, contract definition | 1110247 | 1121983 | 1237048 | 1216546 | 1359781 | 6045605 |   |
| Left out of the draft (\$) | 368067 | 353528 | 435728 | 386906 | 497876 | 2042105 |   |
| Left out as share of contract cost | 0.3315 | 0.3151 | 0.3522 | 0.318 | 0.3661 | 0.3378 |   |
| Check: ledger total printed in file 08 |   |   |   |   |   | 6045605 | Agrees |
| FY2026 is closed but its audit is pending (file 08, row 2). |   |   |   |   |   |   |   |

**Sheet: Ledger**

| Program 420 ledger detail |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every posting in file 08, fiscal 2022 to 2026. |   |   |   |   |   |   |   |
| Fiscal year | Posted | Document | Account | Account name | Payee | Memo | Amount (\$) |
| FY2022 | 2021-08-07 | JV-20418 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P01, 10 markets | 64708.3 |
| FY2022 | 2021-08-30 | JV-20420 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P02, 10 markets | 53768.9 |
| FY2022 | 2021-09-13 | JV-20421 | 5120 | Agency commission and account service | Lantern &amp; Lake Media | Q1 | 27011.8 |
| FY2022 | 2021-09-15 | JV-20422 | 5210 | Program staff and travel | Payroll allocation | Q1 allocation, 0.6 FTE | 17219.8 |
| FY2022 | 2021-09-24 | JV-20428 | 5140 | Retailer set-up fees, shelf tags | Various chains | Q1 tag and end-cap set-up | 19607.5 |
| FY2022 | 2021-09-28 | JV-20436 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P03, 10 markets | 51794.4 |
| FY2022 | 2021-10-17 | JV-20444 | 5130 | Creative, audio and app assets | Lantern &amp; Lake Media | Audio spots | 31972.7 |
| FY2022 | 2021-10-29 | JV-20449 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P04, 10 markets | 65250.2 |
| FY2022 | 2021-11-22 | JV-20456 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P05, 10 markets | 48894.8 |
| FY2022 | 2021-12-10 | JV-20465 | 5120 | Agency commission and account service | Lantern &amp; Lake Media | Q2 | 25647 |
| FY2022 | 2021-12-11 | JV-20467 | 5210 | Program staff and travel | Payroll allocation | Q2 allocation, 0.6 FTE | 13609.6 |
| FY2022 | 2021-12-19 | JV-20471 | 5140 | Retailer set-up fees, shelf tags | Various chains | Q2 tag and end-cap set-up | 21513.3 |
| FY2022 | 2021-12-23 | JV-20480 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P06, 10 markets | 57244.2 |
| FY2022 | 2021-12-23 | JV-20486 | 5310 | Audit, measurement and evaluation | ShelfTrace Retail Measurement | ShelfTrace data subscription | 7239.21 |
| FY2022 | 2022-01-20 | JV-20495 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P07, 10 markets | 59131.9 |
| FY2022 | 2022-02-13 | JV-20499 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P08, 10 markets | 60367.2 |
| FY2022 | 2022-02-23 | JV-20500 | 5130 | Creative, audio and app assets | Lantern &amp; Lake Media | App banners | 33578.3 |
| FY2022 | 2022-03-13 | JV-20503 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P09, 10 markets | 49597.7 |
| FY2022 | 2022-03-14 | JV-20506 | 5140 | Retailer set-up fees, shelf tags | Various chains | Q3 tag and end-cap set-up | 22194.3 |
| FY2022 | 2022-03-21 | JV-20515 | 5210 | Program staff and travel | Payroll allocation | Q3 allocation, 0.6 FTE | 14641.6 |
| FY2022 | 2022-03-26 | JV-20519 | 5120 | Agency commission and account service | Lantern &amp; Lake Media | Q3 | 27115.9 |
| FY2022 | 2022-04-13 | JV-20524 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P10, 10 markets | 60813.8 |
| FY2022 | 2022-05-14 | JV-20530 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P11, 10 markets | 57807.8 |
| FY2022 | 2022-06-07 | JV-20535 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P12, 10 markets | 65910.5 |
| FY2022 | 2022-06-10 | JV-20536 | 5140 | Retailer set-up fees, shelf tags | Various chains | Q4 tag and end-cap set-up | 21184.8 |
| FY2022 | 2022-06-15 | JV-20545 | 5310 | Audit, measurement and evaluation | Nokomis Audit Group | Placement audit | 6760.79 |
| FY2022 | 2022-06-20 | JV-20554 | 5210 | Program staff and travel | Payroll allocation | Q4 allocation, 0.6 FTE | 16369 |
| FY2022 | 2022-06-23 | JV-20556 | 5130 | Creative, audio and app assets | Lantern &amp; Lake Media | Photography and tags | 30849 |
| FY2022 | 2022-06-24 | JV-20565 | 5120 | Agency commission and account service | Lantern &amp; Lake Media | Q4 | 31552.4 |
| FY2022 | 2022-06-30 | JV-20569 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P13, 10 markets | 46890.2 |
| FY2023 | 2022-08-01 | JV-20575 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P01, 10 markets | 47004.6 |
| FY2023 | 2022-08-30 | JV-20583 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P02, 10 markets | 69704.6 |
| FY2023 | 2022-09-15 | JV-20591 | 5120 | Agency commission and account service | Lantern &amp; Lake Media | Q1 | 30906 |
| FY2023 | 2022-09-15 | JV-20595 | 5140 | Retailer set-up fees, shelf tags | Various chains | Q1 tag and end-cap set-up | 18379.2 |
| FY2023 | 2022-09-18 | JV-20597 | 5210 | Program staff and travel | Payroll allocation | Q1 allocation, 0.6 FTE | 14833.7 |
| FY2023 | 2022-09-29 | JV-20606 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P03, 10 markets | 47925.7 |
| FY2023 | 2022-10-22 | JV-20614 | 5130 | Creative, audio and app assets | Lantern &amp; Lake Media | Audio spots | 21896.1 |
| FY2023 | 2022-10-24 | JV-20622 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P04, 10 markets | 61476 |
| FY2023 | 2022-11-20 | JV-20629 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P05, 10 markets | 64123.4 |
| FY2023 | 2022-12-10 | JV-20636 | 5210 | Program staff and travel | Payroll allocation | Q2 allocation, 0.6 FTE | 18571.2 |
| FY2023 | 2022-12-12 | JV-20644 | 5120 | Agency commission and account service | Lantern &amp; Lake Media | Q2 | 25630 |
| FY2023 | 2022-12-12 | JV-20646 | 5310 | Audit, measurement and evaluation | ShelfTrace Retail Measurement | ShelfTrace data subscription | 7663.22 |
| FY2023 | 2022-12-14 | JV-20652 | 5140 | Retailer set-up fees, shelf tags | Various chains | Q2 tag and end-cap set-up | 26848.4 |
| FY2023 | 2022-12-25 | JV-20655 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P06, 10 markets | 64457.8 |
| FY2023 | 2023-01-20 | JV-20657 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P07, 10 markets | 56813.2 |
| FY2023 | 2023-02-18 | JV-20665 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P08, 10 markets | 52685.2 |
| FY2023 | 2023-02-20 | JV-20669 | 5130 | Creative, audio and app assets | Lantern &amp; Lake Media | App banners | 21608.2 |
| FY2023 | 2023-03-12 | JV-20674 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P09, 10 markets | 58476.1 |
| FY2023 | 2023-03-13 | JV-20683 | 5140 | Retailer set-up fees, shelf tags | Various chains | Q3 tag and end-cap set-up | 20269.3 |
| FY2023 | 2023-03-20 | JV-20689 | 5210 | Program staff and travel | Payroll allocation | Q3 allocation, 0.6 FTE | 13756 |
| FY2023 | 2023-03-25 | JV-20694 | 5120 | Agency commission and account service | Lantern &amp; Lake Media | Q3 | 30511.9 |
| FY2023 | 2023-04-09 | JV-20700 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P10, 10 markets | 59849.4 |
| FY2023 | 2023-05-14 | JV-20708 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P11, 10 markets | 58122.6 |
| FY2023 | 2023-06-06 | JV-20714 | 5110 | Media placement | Lantern &amp; Lake Media | Flights P12, 10 markets | 61900.5 |
| FY2023 | 2023-06-11 | JV-20720 | 5140 | Retailer set-up fees, shelf tags | Various chains | Q4 tag and end-cap set-up | 22703.1 |
| FY2023 | 2023-06-18 | JV-20724 | 5210 | Program staff and travel | Payroll allocation | Q4 allocation, 0.6 FTE | 17149 |
| FY2023 | 2023-06-22 | JV-20725 | 5130 | Creative, audio and app assets | Lantern &amp; Lake Media | Photography and tags | 27745.6 |

… (94 more rows in the original file)

**Sheet: Regressions**

| Regression results (values) and how each was run |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Run in Python on file 04 (2,600 rows) with the draws in file 07. Standard errors follow Stata areg/reghdfe small-sample rules and may differ from Stata in the fourth decimal. Runs R1 to R6 reproduce the draft to four decimals. |   |   |   |   |   |   |   |   |   |   |   |
| Dependent variable is log pounds unless stated. lnp = log bean shelf price, lnr = log rice price. flight = invoiced flight; draw = market drawn by lot (file 07); L1, L2, L3 = one, two, three periods earlier; F1 = one period later; chain = 1 for the 12 markets in file 11 from the period ending 22 … |   |   |   |   |   |   |   |   |   |   |   |
| 2SLS = the draw is used as the instrument for the flight, because 22 of 130 drawn flights were moved. "Net" = sum of the flight terms. "Robust SE" is the draft's method; "Grouped SE" groups by market (40 groups). |   |   |   |   |   |   |   |   |   |   |   |
| Run | What it tests | Sample | Method | Dep. var. | Effects removed | Obs. | Term | Estimate | Robust SE | Grouped SE | Stata equivalent |
| R1 | Draft Table 2 col 1 (market effects only) | All 65 periods | OLS | lnq | market | 2600 | flight | 0.1441 | 0.0047 | 0.0072 | reghdfe lnq flight lnp lnr, absorb(market\_id) |
|   |   |   |   |   |   |   | lnp | -0.1158 | 0.0378 | 0.0953 |   |
|   |   |   |   |   |   |   | lnr | 0.6435 | 0.0432 | 0.0953 |   |
| R2 | Draft Table 2 col 2 (price left out) | All 65 periods | OLS | lnq | market+period | 2600 | flight | 0.1436 | 0.0032 | 0.0044 | reghdfe lnq flight lnr, absorb(market\_id t) |
|   |   |   |   |   |   |   | lnr | -0.0271 | 0.0379 | 0.0822 |   |
| R3 | Draft Table 2 col 3 (base estimate) | All 65 periods | OLS | lnq | market+period | 2600 | flight | 0.1392 | 0.003 | 0.0039 | reghdfe lnq flight lnp lnr, absorb(market\_id t) |
|   |   |   |   |   |   |   | lnp | -0.478 | 0.0253 | 0.0604 |   |
|   |   |   |   |   |   |   | lnr | 0.0041 | 0.0351 | 0.0724 |   |
| R4 | Draft Table 3, excluding FY2024 | Excluding FY2024 | OLS | lnq | market+period | 2080 | flight | 0.1446 | 0.0035 | 0.0045 | reghdfe lnq flight lnp lnr if fy!=2024, absorb(market\_id t) |
|   |   |   |   |   |   |   | lnp | -0.4791 | 0.0291 | 0.0664 |   |
|   |   |   |   |   |   |   | lnr | 0.0564 | 0.0399 | 0.0845 |   |
| R5 | Draft Table 3, flight in prior period added | Periods 2-65 | OLS | lnq | market+period | 2560 | flight | 0.1414 | 0.0031 | 0.0031 | reghdfe lnq flight L.flight lnp lnr, absorb(market\_id t) |
|   |   |   |   |   |   |   | L1flight | -0.0101 | 0.0032 | 0.0039 |   |
|   |   |   |   |   |   |   | lnp | -0.4817 | 0.0253 | 0.0602 |   |
|   |   |   |   |   |   |   | lnr | 0.0006 | 0.0353 | 0.0728 |   |
| R6 | Draft Figure 2, FY2024 point (flights as invoiced) | FY2024 | OLS | lnq | market+period | 520 | flight | 0.1154 | 0.0053 | 0.0046 | reghdfe lnq flight lnp lnr if fy==2024, absorb(market\_id t) |
|   |   |   |   |   |   |   | lnp | -0.6145 | 0.0618 | 0.0997 |   |
|   |   |   |   |   |   |   | lnr | -0 | 0.0798 | 0.0913 |   |
| S1 | Does recent volume predict who gets a flight? Ranking years | FY2022, 2023, 2025, 2026 | OLS | flight | market+period | 1960 | prior3 | 2.0243 | 0.1256 | 0.147 | reghdfe flight prior3 if fy!=2024, absorb(market\_id t) cluster(market\_id)   \[prior3 = mean of L1-L3 lnq\] |
| S2 | Does recent volume predict who was drawn? FY2024 | FY2024 | OLS | draw | market+period | 520 | prior3 | 0.3242 | 0.3815 | 0.3872 | reghdfe draw prior3 if fy==2024, absorb(market\_id t) cluster(market\_id) |
| S3 | Sales in the period BEFORE a flight, ranking years | FY2022, 2023, 2025, 2026, periods 1-12 | OLS | lnq | market+period | 1920 | F1flight | 0.0164 | 0.0034 | 0.0034 | reghdfe lnq F.flight flight lnp lnr chain if fy!=2024 &amp; period&lt;=12, absorb(market\_id t) cluster(market\_id) |
|   |   |   |   |   |   |   | flight | 0.1363 | 0.0033 | 0.0044 |   |
|   |   |   |   |   |   |   | lnp | -0.5509 | 0.0274 | 0.0504 |   |
|   |   |   |   |   |   |   | lnr | 0.0847 | 0.0364 | 0.0693 |   |
|   |   |   |   |   |   |   | chain | 0.1241 | 0.006 | 0.0172 |   |
| S4 | Sales in the period BEFORE a drawn flight, FY2024 | FY2024, periods 1-12 | OLS | lnq | market+period | 480 | F1draw | 0.0016 | 0.0074 | 0.0061 | reghdfe lnq F.draw draw lnp lnr if fy==2024 &amp; period&lt;=12, absorb(market\_id t) cluster(market\_id) |
|   |   |   |   |   |   |   | draw | 0.0711 | 0.0077 | 0.008 |   |
|   |   |   |   |   |   |   | lnp | -0.6089 | 0.0856 | 0.1281 |   |
|   |   |   |   |   |   |   | lnr | 0.0131 | 0.1016 | 0.1215 |   |
| S5 | FY2024 by what happened to the draw: kept, moved in, moved out | FY2024 | OLS | lnq | market+period | 520 | kept | 0.1051 | 0.0057 | 0.0052 | reghdfe lnq kept movedin movedout lnp lnr if fy==2024, absorb(market\_id t) cluster(market\_id) |
|   |   |   |   |   |   |   | movedin | 0.1567 | 0.0075 | 0.0063 |   |
|   |   |   |   |   |   |   | movedout | -0.0433 | 0.0105 | 0.0117 |   |
|   |   |   |   |   |   |   | lnp | -0.6206 | 0.0608 | 0.0948 |   |
|   |   |   |   |   |   |   | lnr | -0.0003 | 0.0788 | 0.0883 |   |
| S6 | Shelf price on the flight, all years | All 65 periods | OLS | lnp | market+period | 2600 | flight | -0.0093 | 0.0022 | 0.0031 | reghdfe lnp flight, absorb(market\_id t) cluster(market\_id) |
| S7 | Shelf price on the flight, FY2024 draw as instrument | FY2024 | 2SLS | lnp | market+period | 520 | flight | -0.0006 | 0.0053 | 0.0047 | ivreghdfe lnp (flight=draw) if fy==2024, absorb(market\_id t) cluster(market\_id) |
| L1 | Lottery: same-period effect only | FY2024, periods 1-13 | 2SLS | lnq | market+period | 520 | flight | 0.0907 | 0.0074 | 0.0067 | ivreghdfe lnq lnp lnr (flight=draw) if fy==2024, absorb(market\_id t) cluster(market\_id) |
|   |   |   |   |   |   |   | lnp | -0.6131 | 0.0624 | 0.1005 |   |
|   |   |   |   |   |   |   | lnr | 0.0032 | 0.0814 | 0.0937 |   |
| L2 | Lottery: first stage for L1 | FY2024, periods 1-13 | OLS | flight | market+period | 520 | draw | 0.7597 | 0.0351 | 0.0475 | reghdfe flight draw lnp lnr if fy==2024, absorb(market\_id t) cluster(market\_id) |
|   |   |   |   |   |   |   | lnp | 0.1111 | 0.3741 | 0.321 |   |
|   |   |   |   |   |   |   | lnr | 0.0113 | 0.3868 | 0.433 |   |
| L3 | LOTTERY BASE: flight period and two periods after | FY2024, periods 3-13 | 2SLS | lnq | market+period | 440 | flight | 0.0939 | 0.0081 | 0.0073 | ivreghdfe lnq lnp lnr (flight L.flight L2.flight = draw L.draw L2.draw) if fy==2024 &amp; period&gt;=3, absorb(market\_id t) cluster(market\_id) ; lincom flight+L.flight+L2.flight |
|   |   |   |   |   |   |   | L1flight | -0.0296 | 0.0075 | 0.0076 |   |
|   |   |   |   |   |   |   | L2flight | -0.0177 | 0.0072 | 0.006 |   |
|   |   |   |   |   |   |   | lnp | -0.6325 | 0.0708 | 0.0942 |   |
|   |   |   |   |   |   |   | lnr | 0.1865 | 0.0933 | 0.1251 |   |
|   |   |   |   |   |   |   | Net | 0.0466 | 0.0125 | 0.0157 |   |
| L4 | As L3, all 13 periods; FY2023 lags enter as invoiced | FY2024, periods 1-13 | 2SLS | lnq | market+period | 520 | flight | 0.0904 | 0.0074 | 0.0065 | as L3 without period&gt;=3; FY2023 lags instrument themselves |
|   |   |   |   |   |   |   | L1flight | -0.0259 | 0.0068 | 0.0061 |   |
|   |   |   |   |   |   |   | L2flight | -0.0179 | 0.0067 | 0.0054 |   |
|   |   |   |   |   |   |   | lnp | -0.6228 | 0.0624 | 0.1019 |   |
|   |   |   |   |   |   |   | lnr | 0.0458 | 0.0834 | 0.1065 |   |
|   |   |   |   |   |   |   | Net | 0.0466 | 0.0105 | 0.013 |   |
| L5 | As L3, one period after only | FY2024, periods 2-13 | 2SLS | lnq | market+period | 480 | flight | 0.0928 | 0.0078 | 0.0066 | as L3, one lag, period&gt;=2 |

… (81 more rows in the original file)

**Sheet: Other checks**

| Discounting, the 35 cent proposal, break-even and other figures |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| A. Discounting at 5 percent (comment 6) |   |   |   |   |   |   |   |
| Item | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 | Five years | Note |
| Discount rate | 0.05 |   |   |   |   |   |   |
| Discount factor, to start of FY2022, mid-year | 0.9759 | 0.9294 | 0.8852 | 0.843 | 0.8029 |   |   |
| Draft: discounted gain (\$) | 9,615,121.80 | 11,669,921.33 | 9,662,695.01 | 9,956,602.94 | 9,664,017.45 | 50,568,358.53 |   |
| Draft: discounted cost (\$) | 724294 | 714224 | 709305 | 699402 | 692002 | 3,539,226.89 |   |
| Draft: return per dollar, discounted |   |   |   |   |   | 14.288 | Gain and cost fall in the same years, so both shrink together |
| Corrected: discounted gain (\$) | 490284 | 599856 | 487550 | 511094 | 491149 | 2,579,932.73 |   |
| Corrected: discounted cost (\$) | 1,083,490.13 | 1,042,803.13 | 1,094,997.94 | 1,025,571.61 | 1,091,734.72 | 5,338,597.53 |   |
| Corrected: return per dollar, discounted |   |   |   |   |   | 0.4833 | Gain and cost fall in the same years, so both shrink together |
| B. The 35 cent assessment (recommendation 3) |   |   |   |   |   |   |   |
| Item | FY2022 | FY2023 | FY2024 | FY2025 | FY2026 | Average | Note |
| Added rate (\$/cwt) | 0.1 |   |   |   |   |   |   |
| Added revenue at 35 cents (\$) | 871000 | 993000 | 907000 | 1141000 | 1031000 | 988600 |   |
| Draft: gain from an added \$500,000 a year (\$) |   |   |   |   |   | 7,140,276.28 | Draft prints about \$7.1 million |
| Same sum at the corrected return (\$) |   |   |   |   |   | 241216 | If added flights did as well as the present ones, which the study cannot show |
| Full added revenue at the corrected return (\$ a year) |   |   |   |   |   | 476933 |   |
| Flights per fiscal year (the same every year) | 130 | 130 | 130 | 130 | 130 |   | File 04. Ten markets in every one of the 65 periods. |
| C. Break-even |   |   |   |   |   |   |   |
| Net lift needed for a return of \$1.00, all else as corrected (log points) | 0.0991 |   |   |   |   |   | Ignores the second-order term (under 0.2 percent) |
| Same, as a multiple of the estimated net lift | 2.1273 |   |   |   |   |   |   |
| D. Log points to percent |   |   |   |   |   |   |   |
| Item | Log points | Percent |   |   |   |   |   |
| Draft lift | 0.1392 | 0.1494 |   |   |   |   |   |
| Lottery: in the flight period (run L3) | 0.0939 | 0.0985 |   |   |   |   |   |
| Lottery: one period after | -0.0296 | -0.0292 |   |   |   |   |   |
| Lottery: two periods after | -0.0177 | -0.0176 |   |   |   |   |   |
| Lottery: net | 0.0466 | 0.0477 |   |   |   |   |   |
| Lottery: same period, run L1 | 0.0907 | 0.095 |   |   |   |   |   |
| Ranking years: period before a flight (run S3) | 0.0164 | 0.0165 |   |   |   |   |   |
| FY2024 flights moved to undrawn markets (run S5) | 0.1567 | 0.1696 |   |   |   |   |   |
| FY2024 flights where drawn (run S5) | 0.1051 | 0.1108 |   |   |   |   |   |
| FY2024 drawn markets that lost the flight (run S5) | -0.0433 | -0.0424 |   |   |   |   |   |
| New chain step (run C1) | 0.1234 | 0.1314 |   |   |   |   |   |
| E. t-statistics |   |   |   |   |   |   |   |
| Item | Estimate | SE | t |   |   |   |   |
| Draft lift, draft errors | 0.1392 | 0.003 | 46.0073 |   |   |   |   |
| Draft lift, errors grouped by market | 0.1392 | 0.0039 | 35.3794 |   |   |   |   |
| Lottery net lift, errors grouped by market | 0.0466 | 0.0157 | 2.9697 |   |   |   |   |
| Lottery net lift, redraw SE | 0.0466 | 0.0187 | 2.4969 |   |   |   |   |
| Ranking years: sales before a flight (S3) | 0.0164 | 0.0034 | 4.7704 |   |   |   |   |
| FY2024: sales before a drawn flight (S4) | 0.0016 | 0.0061 | 0.2683 |   |   |   |   |
| Second period after a flight (L3) | -0.0177 | 0.006 | -2.9377 |   |   |   |   |
| F. Selection: chance of a flight when recent sales run 10 percent above normal |   |   |   |   |   |   |   |
| Ranking years: added chance of a flight (base 25%) (run S1) | 0.1929 |   |   |   |   |   |   |
| FY2024: added chance of being drawn (run S2) | 0.0309 | 0.8375 | t-statistic |   |   |   |   |
| G. Dates |   |   |   |   |   |   |   |
| Written comments sent, if the Committee acts at its meeting | 2026-10-22 |   |   |   |   |   |   |
| Final report due, 30 days on (scope of work 5.2) | 2026-11-21 |   |   |   |   |   |   |
| Ballot mails (file 03) | 2026-11-16 |   |   |   |   |   |   |

**Sheet: Lottery moves**

| FY2024: flights moved after the draw |   |   |   |
|---|---|---|---|
| Draw record (file 07) set against invoiced flights (file 04). |   |   |   |
| Period | Drawn but no flight ran | Flight ran but not drawn | Moved |
| 1 | Milwaukee | Boston | 1 |
| 2 | Philadelphia; St. Louis | Phoenix; Pittsburgh | 2 |
| 3 | Oklahoma City | Los Angeles | 1 |
| 4 | St. Louis | Cleveland-Akron | 1 |
| 5 | Pittsburgh; San Antonio | San Francisco-Oakland; Miami-Ft. Lauderdale | 2 |
| 6 | Houston; Sacramento-Stockton | Minneapolis-St. Paul; Portland OR | 2 |
| 7 | Detroit; Pittsburgh | Atlanta; Columbus OH | 2 |
| 8 | Houston; Fresno-Visalia | Portland OR; Milwaukee | 2 |
| 9 | Philadelphia; Fresno-Visalia | Atlanta; San Diego | 2 |
| 10 | Denver; San Antonio | Miami-Ft. Lauderdale; Indianapolis | 2 |
| 11 | St. Louis; Charlotte | San Francisco-Oakland; Omaha | 2 |
| 12 | San Antonio | Nashville | 1 |
| 13 | San Diego; San Antonio | Atlanta; Boston | 2 |
| Total |   |   | 22 |
| Flights |   |   | 130 |
| Share moved |   |   | 0.1692 |

**Sheet: New chain stores**

| Store counts when the new chain joined (comment 5) |   |   |   |   |   |
|---|---|---|---|---|---|
| File 04, stores\_reporting. P3 = period ending 24 Sep 2022; P4 = period ending 22 Oct 2022. |   |   |   |   |   |
| Market | Name | Stores, P3 | Stores, P4 | Change | Release note R22.4 |
| 103 | Chicago | 444 | 494 | 50 | 50 |
| 107 | Atlanta | 251 | 284 | 33 | 33 |
| 112 | Tampa-St. Petersburg | 227 | 251 | 24 | 24 |
| 114 | Detroit | 200 | 219 | 19 | 19 |
| 118 | Orlando | 188 | 212 | 24 | 24 |
| 119 | Cleveland-Akron | 146 | 164 | 18 | 18 |
| 123 | Charlotte | 145 | 159 | 14 | 14 |
| 127 | Nashville | 132 | 145 | 13 | 13 |
| 128 | Indianapolis | 141 | 154 | 13 | 13 |
| 133 | Columbus OH | 99 | 108 | 9 | 9 |
| 135 | Cincinnati | 113 | 126 | 13 | 13 |
| 138 | Oklahoma City | 95 | 102 | 7 | 7 |
|   | Total | 2181 | 2418 | 237 | 237 |
|   | Largest one-period change in the other 28 markets, any period |   |   | 4 |   |
|   | Share of market-periods with a flight, the twelve, before / after in FY2023 |   | 0.2344 | 0.35 |   |
|   | Same, other 28 markets |   | 0.2567 | 0.2071 |   |

**Sheet: FY2024 lottery data**

| FY2024 data for runs L1 to L12 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| File 04 joined to the draw record in file 07. 1 = drawn / flight ran. L1, L2 = one and two periods earlier. Draws did not exist before FY2024, so lagged draws are 0 in period 1 and (for L2) period 2; run L3 starts at period 3. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| market\_id | market | period | t | households\_000 | volume\_lb | avg\_price\_lb | rice\_price\_lb | draw | flight | L1draw | L1flight | L2draw | L2flight |
| 101 | New York | 1 | 27 | 7840 | 3299848 | 1.638 | 1.045 | 1 | 1 | 0 | 1 | 0 | 1 |
| 101 | New York | 2 | 28 | 7845 | 3024101 | 1.679 | 1.04 | 0 | 0 | 1 | 1 | 0 | 1 |
| 101 | New York | 3 | 29 | 7850 | 3195445 | 1.716 | 1.077 | 0 | 0 | 0 | 0 | 1 | 1 |
| 101 | New York | 4 | 30 | 7854 | 3621580 | 1.781 | 1.126 | 1 | 1 | 0 | 0 | 0 | 0 |
| 101 | New York | 5 | 31 | 7859 | 3826561 | 1.81 | 1.131 | 1 | 1 | 1 | 1 | 0 | 0 |
| 101 | New York | 6 | 32 | 7864 | 3561516 | 1.774 | 1.116 | 0 | 0 | 1 | 1 | 1 | 1 |
| 101 | New York | 7 | 33 | 7868 | 3692063 | 1.774 | 1.201 | 0 | 0 | 0 | 0 | 1 | 1 |
| 101 | New York | 8 | 34 | 7873 | 3626114 | 1.777 | 1.185 | 0 | 0 | 0 | 0 | 0 | 0 |
| 101 | New York | 9 | 35 | 7877 | 3290643 | 1.74 | 1.162 | 0 | 0 | 0 | 0 | 0 | 0 |
| 101 | New York | 10 | 36 | 7882 | 3220281 | 1.726 | 1.203 | 0 | 0 | 0 | 0 | 0 | 0 |
| 101 | New York | 11 | 37 | 7887 | 2977125 | 1.807 | 1.168 | 0 | 0 | 0 | 0 | 0 | 0 |
| 101 | New York | 12 | 38 | 7891 | 3121565 | 1.702 | 1.202 | 0 | 0 | 0 | 0 | 0 | 0 |
| 101 | New York | 13 | 39 | 7896 | 2942413 | 1.811 | 1.177 | 0 | 0 | 0 | 0 | 0 | 0 |
| 102 | Los Angeles | 1 | 27 | 5698 | 2495672 | 1.609 | 1.208 | 0 | 0 | 0 | 0 | 0 | 0 |
| 102 | Los Angeles | 2 | 28 | 5701 | 2555169 | 1.623 | 1.269 | 0 | 0 | 0 | 0 | 0 | 0 |
| 102 | Los Angeles | 3 | 29 | 5704 | 3169625 | 1.686 | 1.23 | 0 | 1 | 0 | 0 | 0 | 0 |
| 102 | Los Angeles | 4 | 30 | 5708 | 3087907 | 1.528 | 1.261 | 0 | 0 | 0 | 1 | 0 | 0 |
| 102 | Los Angeles | 5 | 31 | 5711 | 3269239 | 1.537 | 1.241 | 0 | 0 | 0 | 0 | 0 | 1 |
| 102 | Los Angeles | 6 | 32 | 5714 | 3184778 | 1.514 | 1.175 | 0 | 0 | 0 | 0 | 0 | 0 |
| 102 | Los Angeles | 7 | 33 | 5718 | 3137326 | 1.553 | 1.146 | 0 | 0 | 0 | 0 | 0 | 0 |
| 102 | Los Angeles | 8 | 34 | 5721 | 3129766 | 1.458 | 1.123 | 0 | 0 | 0 | 0 | 0 | 0 |
| 102 | Los Angeles | 9 | 35 | 5724 | 3158618 | 1.499 | 1.177 | 0 | 0 | 0 | 0 | 0 | 0 |
| 102 | Los Angeles | 10 | 36 | 5728 | 3010447 | 1.472 | 1.153 | 0 | 0 | 0 | 0 | 0 | 0 |
| 102 | Los Angeles | 11 | 37 | 5731 | 2759931 | 1.507 | 1.146 | 0 | 0 | 0 | 0 | 0 | 0 |
| 102 | Los Angeles | 12 | 38 | 5735 | 2762456 | 1.52 | 1.166 | 0 | 0 | 0 | 0 | 0 | 0 |
| 102 | Los Angeles | 13 | 39 | 5738 | 3080500 | 1.545 | 1.189 | 0 | 0 | 0 | 0 | 0 | 0 |
| 103 | Chicago | 1 | 27 | 3575 | 1203413 | 1.759 | 1.023 | 0 | 0 | 0 | 1 | 0 | 1 |
| 103 | Chicago | 2 | 28 | 3577 | 1421793 | 1.76 | 1.052 | 1 | 1 | 0 | 0 | 0 | 1 |
| 103 | Chicago | 3 | 29 | 3579 | 1496656 | 1.654 | 1.039 | 1 | 1 | 1 | 1 | 0 | 0 |
| 103 | Chicago | 4 | 30 | 3581 | 1379278 | 1.653 | 1.043 | 0 | 0 | 1 | 1 | 1 | 1 |
| 103 | Chicago | 5 | 31 | 3583 | 1471901 | 1.688 | 1.061 | 0 | 0 | 0 | 0 | 1 | 1 |
| 103 | Chicago | 6 | 32 | 3585 | 1488528 | 1.709 | 1.025 | 0 | 0 | 0 | 0 | 0 | 0 |
| 103 | Chicago | 7 | 33 | 3588 | 1519623 | 1.689 | 1.038 | 0 | 0 | 0 | 0 | 0 | 0 |
| 103 | Chicago | 8 | 34 | 3590 | 1734662 | 1.694 | 1.015 | 1 | 1 | 0 | 0 | 0 | 0 |
| 103 | Chicago | 9 | 35 | 3592 | 1497674 | 1.712 | 1.042 | 0 | 0 | 1 | 1 | 0 | 0 |
| 103 | Chicago | 10 | 36 | 3594 | 1631722 | 1.752 | 1.023 | 1 | 1 | 0 | 0 | 1 | 1 |
| 103 | Chicago | 11 | 37 | 3596 | 1388043 | 1.822 | 1.016 | 0 | 0 | 1 | 1 | 0 | 0 |
| 103 | Chicago | 12 | 38 | 3598 | 1324056 | 1.735 | 1.009 | 0 | 0 | 0 | 0 | 1 | 1 |
| 103 | Chicago | 13 | 39 | 3600 | 1403204 | 1.66 | 0.994 | 0 | 0 | 0 | 0 | 0 | 0 |
| 104 | Dallas-Ft. Worth | 1 | 27 | 3026 | 2110242 | 1.702 | 1.171 | 0 | 0 | 0 | 1 | 0 | 0 |
| 104 | Dallas-Ft. Worth | 2 | 28 | 3028 | 1872239 | 1.859 | 1.175 | 0 | 0 | 0 | 0 | 0 | 1 |
| 104 | Dallas-Ft. Worth | 3 | 29 | 3030 | 1978544 | 1.876 | 1.187 | 0 | 0 | 0 | 0 | 0 | 0 |
| 104 | Dallas-Ft. Worth | 4 | 30 | 3032 | 2122044 | 1.897 | 1.229 | 0 | 0 | 0 | 0 | 0 | 0 |
| 104 | Dallas-Ft. Worth | 5 | 31 | 3034 | 2464620 | 1.951 | 1.25 | 1 | 1 | 0 | 0 | 0 | 0 |
| 104 | Dallas-Ft. Worth | 6 | 32 | 3035 | 2272859 | 1.886 | 1.178 | 0 | 0 | 1 | 1 | 0 | 0 |
| 104 | Dallas-Ft. Worth | 7 | 33 | 3037 | 2368811 | 1.799 | 1.143 | 0 | 0 | 0 | 0 | 1 | 1 |
| 104 | Dallas-Ft. Worth | 8 | 34 | 3039 | 2361303 | 1.777 | 1.132 | 0 | 0 | 0 | 0 | 0 | 0 |
| 104 | Dallas-Ft. Worth | 9 | 35 | 3041 | 2356212 | 1.763 | 1.143 | 0 | 0 | 0 | 0 | 0 | 0 |
| 104 | Dallas-Ft. Worth | 10 | 36 | 3043 | 2346414 | 1.744 | 1.179 | 0 | 0 | 0 | 0 | 0 | 0 |
| 104 | Dallas-Ft. Worth | 11 | 37 | 3044 | 2388749 | 1.831 | 1.165 | 1 | 1 | 0 | 0 | 0 | 0 |
| 104 | Dallas-Ft. Worth | 12 | 38 | 3046 | 2103942 | 1.812 | 1.176 | 0 | 0 | 1 | 1 | 0 | 0 |
| 104 | Dallas-Ft. Worth | 13 | 39 | 3048 | 2110071 | 1.709 | 1.162 | 0 | 0 | 0 | 0 | 1 | 1 |
| 105 | Philadelphia | 1 | 27 | 3006 | 1154778 | 1.467 | 0.965 | 0 | 0 | 0 | 0 | 0 | 0 |
| 105 | Philadelphia | 2 | 28 | 3008 | 1162479 | 1.454 | 0.982 | 1 | 0 | 0 | 0 | 0 | 0 |
| 105 | Philadelphia | 3 | 29 | 3010 | 1127903 | 1.541 | 1.013 | 0 | 0 | 1 | 0 | 0 | 0 |
| 105 | Philadelphia | 4 | 30 | 3012 | 1309618 | 1.57 | 1.057 | 0 | 0 | 0 | 0 | 1 | 0 |
| 105 | Philadelphia | 5 | 31 | 3013 | 1405850 | 1.599 | 1.042 | 1 | 1 | 0 | 0 | 0 | 0 |

… (463 more rows in the original file)

## Review\_of\_Carver\_Point\_draft\_v3.docx

[Open the file](output/Review_of_Carver_Point_draft_v3.docx) · Word document, 94 KB

Carver Point Economics, draft v3, 25 September 2026. Contract C-2026-07. Work order WO-2026-0187.

**To:** Kathleen Thibodeaux, for the Evaluation Committee (meeting of 22 October 2026)

**From:** Staff economist **Date:** 16 October 2026

#### 1. Recommendation

**Return the draft for revision. Do not print \$14.28.** It is not the return the contract asks for, and the program’s own records show it is far too high. With four errors corrected, my estimate is that each dollar of program cost returned about **\$0.48** to the growers who pay the assessment. The 95 percent range is **\$0.16 to \$0.80**. That range reflects sampling error only. With the supply and demand assumptions also moved to the ends of the outlook desk’s ranges, it is \$0.11 to \$1.05.

Promotion does sell beans. Sales rise about 10 percent while a flight runs. But about half of that gain is lost in the next eight weeks, and most of what is left goes to growers outside the district.

I recommend return, not acceptance with corrections, for three reasons. The main estimate has to be redone by a different method, and the result falls by more than nine-tenths. None of the three recommendations follows from the results. And acceptance would release the last payment (30 percent of the contract price), while the contract gives the Council up to two rounds of revision at no added charge.

#### 2. What can be printed

Print no return figure now, neither \$14.28 nor \$0.48. Section 6 of the scope of work bars giving growers any result until the Committee has accepted the report. My \$0.48 is a review estimate for the Committee; Carver Point must produce and defend the final number. If the Committee returns the draft on 22 October, this wording can be used:

> **Annual report:** “Carver Point Economics is evaluating the Council’s retail promotion program for fiscal years 2022 through 2026. The Evaluation Committee reviewed a draft in October 2026 and returned it for revision. The Council will report what the program returned to growers after the Committee has accepted the final report.”
>
> **Ballot mailing:** “The evaluation of the retail promotion program is not complete. The Council does not yet have an accepted figure for what retail promotion returns to growers, and none should be assumed in deciding how to vote on the 35 cent assessment.”

The same bar covers the draft’s other results: 14.9 percent, \$57.2 million, 44 cents and \$7.1 million. Nothing in the mailing should say or suggest that promotion pays for itself.

**A date the Committee should weigh.** If comments go out on 22 October, the final report is due 21 November. The ballot mails 16 November. Growers would vote before the Council has an accepted figure, when the evidence in hand points below one dollar. The Committee should decide whether to ask for the final report sooner or to hold the ballot.

#### 3. From \$14.28 to \$0.48

I reproduced \$14.28 from Carver Point’s files, then corrected one thing at a time. The first column of figures shows what each correction does to the draft alone. The second shows the running result.

**Table 1. Effect of each correction on the return per dollar**

| **Correction**                                   | **Draft used** | **Should be**          | **Alone** | **Running** |
|--------------------------------------------------|----------------|------------------------|-----------|-------------|
| Draft v3                                         |                |                        | \$14.28   | \$14.28     |
| 1\. Added sales per flight, after the later fall | 14.9%          | 4.8%                   | \$5.00    | \$5.00      |
| 2\. Growers counted                              | All U.S.       | Assessed (38% of crop) | \$5.43    | \$1.90      |
| 3\. Response of supply and demand to price       | 0 and 0.478    | 0.9 and 0.35           | \$5.47    | \$0.73      |
| 4\. Program cost                                 | \$4.00 million | \$6.05 million         | \$9.46    | \$0.48      |
| **Corrected return**                             |                |                        |           | **\$0.48**  |

On the corrected basis the program added 276 thousand hundredweight of sales over five years, not 787 thousand. It raised the grower price by about 6 cents per hundredweight, not 44. Assessed growers gained \$2.9 million on cost of \$6.0 million.

**How firm is “below one dollar”?** The sales effect would have to be about twice my estimate for the program to break even. Seven other ways of running the sales estimate give \$0.46 to \$0.66. Leaving out any single market gives \$0.41 to \$0.54. Re-drawing the lottery 10,000 times by computer, to see how far chance alone can move the estimate, gives a range of \$0.11 to \$0.85. The result depends most on the supply assumption. If growers are assumed never to plant more in response to a better price, as the draft does, the corrected return is \$1.72. If their response is assumed to begin only in July 2021, it is \$0.82. I reject the first and use the second only as a check; finding 3 gives the reason.

**What rests on judgment.** I apply the fiscal 2024 sales effect to all five years. No clean estimate is possible for the other four, because the chains’ feature calendars are confidential and not in our files. The effect could be somewhat larger in big markets: weighting by households gives \$0.64. The supply and demand figures are our outlook desk’s, and I did not re-estimate them. The workbook’s “Report figures” sheet shows where every figure here is calculated.

#### 4. Findings, in order of effect on the return

##### Finding 1. The draft credits flights with sales they did not cause, and misses the fall in sales afterward

> **Where.** Sections 3.2, 4.1, 4.2 and 4.3; Tables 2 and 3.
>
> **Evidence: how markets were chosen.** Section 3.2 says flight timing is unrelated to other influences on sales. Peggy’s note says otherwise. In four of the five years the agency ranked markets on rising bean sales, and it timed flights to land on the first period of the chains’ own bean features. The data agree. In those years sales were already 1.7 percent above normal in the period before a flight (Figure 1 shows the same pattern). The draft therefore counts some of the chains’ own promotion as the Council’s.
>
> **Evidence: the lottery year.** In fiscal 2024 markets were drawn by lot, so drawn markets differ from the rest only by chance. That year is the one fair test in the file. The draft treats its lower result as a bad year; it is closest to the truth. Even that year needs care. The agency moved 22 of the 130 drawn flights, and not at random: sales ran 17 percent above normal in the markets that gained a flight, 11 percent above where flights ran as drawn, and 4 percent below in the markets that lost one. I therefore compared markets by the draw, adjusting for the moves. The effect during a flight falls from 14.9 to 9.5 percent.
>
> **Evidence: sales afterward.** Shoppers stock up, then buy less. In the lottery year sales rose 9.8 percent in the flight period, then ran 2.9 percent below normal in the next period and 1.8 percent below in the one after. No effect shows in the third. The net gain is 4.8 percent of one period’s sales. The draft tested one later period, in data where chain features lasting three or four periods hide the fall, and then left even that out.

**Figure 1. Sales before, during and after a flight, compared with normal**

(picture)

Bars are 95 percent intervals. Workbook, runs F1 and F2. The return uses run L3, which has fewer terms and differs slightly.

> **Effect.** \$14.28 falls to \$5.00. The choice of markets accounts for \$4.75 of the drop and the later fall for \$4.53.
>
> **Carver Point must:** estimate the effect from fiscal 2024, using the draw record (file 07) as the instrument for invoiced flights; include at least two later periods and carry the sum into the return; delete the statement that the base estimate is “conservative”; and state that applying the fiscal 2024 effect to the other four years is an assumption.

##### Finding 2. The draft counts every U.S. grower, not the growers who pay

> **Where.** Section 5.1 (Q is U.S. production); Table 5, farm value of crop.
>
> **Evidence.** Section 3 of the scope of work defines the return as the gain to assessed growers. They delivered 49.43 of 129.9 million hundredweight over the five years, or 38 percent. The flights promote beans in general, so a higher price goes to all growers, including the 62 percent of the crop that pays nothing.
>
> **Effect.** Alone, \$14.28 falls to \$5.43. For all U.S. growers together the fully corrected return is \$1.27, so the program may pay for the industry while not paying for the members.
>
> **Carver Point must:** use assessed volume by year from the outlook desk sheet. It may report the all-grower figure as a second, clearly labeled result.

##### Finding 3. The draft assumes growers never respond to price, and uses the wrong demand figure

> **Where.** Section 5.1 and Table 4.
>
> **Evidence: supply.** Zero is right for a single season, because the crop is already planted. It is wrong here. The contract takes the five years as a whole, and Peggy’s note shows ten flights a period, give or take one, since July 2016. Growers had five crops to adjust before the study began. When price rises they plant more, and the larger crop takes back most of the gain. The outlook desk’s figure for three or more crop years is 0.9: a 1 percent higher price brings 0.9 percent more production.
>
> **Evidence: demand.** The draft’s 0.478 measures how shoppers respond to the shelf price. The model needs the response of all buyers, including canners and exporters, to the grower price. Grower value is only about 22 percent of the shelf price, so the two are not interchangeable. The desk’s figure is 0.35.
>
> **Effect.** Together, \$14.28 falls to \$5.47. They pull in opposite directions: the supply change alone gives \$4.96, the demand change alone raises it to \$19.50. Over the desk’s ranges for both, see section 1.
>
> **Carver Point must:** use 0.9 and 0.35 as the base, show results over the desk’s ranges, and show the fixed-supply case only as a sensitivity.

##### Finding 4. The draft leaves out a third of program cost

> **Where.** Section 5.2; Tables 4 and 5, program cost.
>
> **Evidence.** The contract defines cost as all amounts charged to Program 420, net of credits. The ledger total is \$6,045,605. The draft uses media placement only, \$4,003,500. It omits agency commission, creative work, store set-up fees, staff, and measurement and evaluation. Leaving out measurement and evaluation, if anyone proposes it, would move the corrected return only to \$0.50. (Fiscal 2026 is closed but its audit is pending.)
>
> **Effect.** Alone, \$14.28 falls to \$9.46.
>
> **Carver Point must:** use the full ledger total by year.

##### Finding 5. The stated certainty is not real

> **Where.** Executive summary and section 5.2 (\$13.72 to \$14.84); notes to Tables 2 and 3.
>
> **Evidence.** The interval treats each four-week period in a market as separate evidence, and treats the supply and demand figures as known exactly. Grouping by market alone widens the draft’s own interval to \$13.52 to \$15.04. The larger problem is that it is centered on the wrong number.
>
> **Effect.** None on the return itself. The range becomes \$0.16 to \$0.80, or \$0.11 to \$1.05 with the assumptions varied.
>
> **Carver Point must:** group errors by market, report both ranges, and say which results rest on an assumption (scope of work, 5.3).

##### Finding 6. A new chain entered the data in October 2022

> **Where.** Section 3.1, which does not mention it.
>
> **Evidence.** Store counts jump in twelve markets in the period ending 22 October 2022, matching ShelfTrace’s release note. Measured sales there are about 13 percent higher from then on.
>
> **Effect.** Small. Allowing for it takes the draft’s \$14.28 to \$13.96. It does not touch the corrected figure, because the chain was present throughout fiscal 2024.
>
> **Carver Point must:** disclose it and add a step for the twelve markets to any estimate that spans October 2022.

#### 5. Do the draft’s recommendations follow?

| **Section 6.3**                                                          | **Follows?** | **Why**                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|--------------------------------------------------------------------------|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Report \$14.28 to growers                                            | No           | The figure fails on findings 1 to 4, and section 6 of the scope of work bars it until acceptance.                                                                                                                                                                                                                                                                                                                                                                        |
| 2\. Keep the package and the agency’s method of choosing markets         | No           | Every flight used the same package, so nothing was compared. The lower lift in fiscal 2024 does not show the lottery sold fewer beans. It shows that the agency’s method makes flights look better than they are. Whether ranking places flights well is unknown. Drawing at least some markets by lot, with a record of every move, would let the next evaluation find out.                                                                                             |
| 3\. Raise the assessment to 35 cents and spend the increase on promotion | No           | It rests on \$14.28. At \$0.48, an added \$500,000 a year would return about \$0.24 million, not \$7.1 million. The sum is also wrong: 10 cents would raise about \$989,000 a year on average, not \$500,000. And the program ran 130 flights every year, so the study cannot show what more flights would earn. This does not settle the rate question, since the assessment also pays for other work. The study gives no support for an increase for retail promotion. |

#### 6. Disposition of the eight committee comments

| **Comment**                                                          | **Disposition** | **Reason**                                                                                                                                                                                                                                                                                                                                                                             |
|----------------------------------------------------------------------|-----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Watkins: take out fiscal 2024, use 0.1446                        | Disagree        | Fiscal 2024 is the only year when chance, not expected sales, chose the markets. Dropping it raises the return to \$14.80 by removing the best evidence. The point about markets that were not ready is fair; it affected 22 flights, and using the draw deals with it.                                                                                                                |
| 2\. Wright: group errors by market; lift may not be significant      | Agree in part   | Grouping is right and is required. But the draft’s lift stays highly significant (its t-statistic falls from 46 to 35, where about 2 is enough), and the corrected net effect is significant too (3.0). The draft fails because its estimate is biased, not because it is imprecise.                                                                                                   |
| 3\. Lockhart: take price out                                         | Disagree        | Flights have not changed the shelf price since coupons ended in fiscal 2021, and in the lottery year price did not move with flights (0.1 percent lower, within chance). The 0.9 percent lower price seen over all five years fits the chains’ own features, not ours. So holding price fixed hides nothing. Without price the draft’s return is \$14.70 and the corrected one \$0.46. |
| 4\. Watkins: take period effects out, to credit growth               | Disagree        | Promotion has been level at ten markets a period, so it cannot explain growth. Period effects remove season and national trends that are not ours. The draft’s Table 2, column 1 already shows the result without them: a lift of 0.1441, or \$14.75. The corrected return would be \$0.51.                                                                                            |
| 5\. Lockhart: new stores drive the lift; drop twelve markets         | Agree in part   | The twelve markets and the jump are confirmed (finding 6). They are not the source of the large lift. Dropping them raises it, from 0.1392 to 0.1413. Keep them and add a step.                                                                                                                                                                                                        |
| 6\. Wright: discount at 5 percent                                    | Disagree        | No discounting was done, but gains and costs fall in the same years and shrink together. At 5 percent the draft’s return is \$14.29 and the corrected one is still \$0.48. The report should say so in a sentence.                                                                                                                                                                     |
| 7\. Wright: price elasticity needs an instrument; reject without one | Agree in part   | The objection is sound, and the draft should not call 0.478 a causal estimate. It is not a ground for rejection. The return should not use that figure at all (finding 3), and the sales effect barely depends on it: fixing the shelf elasticity anywhere from 0.35 to 0.65 leaves the corrected net effect at 4.6 to 4.8 percent.                                                    |
| 8\. Watkins: other boards report similar returns                     | Disagree        | Other programs’ results cannot check ours. The draft compares us with national programs, which collect from growers nationwide; ours collects on 38 percent of the crop. It also does not show that those studies count cost or choose markets as our contract requires. The test is our own data.                                                                                     |
