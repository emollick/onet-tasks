# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SP-07\_elasticity\_test.xlsx

[Open the file](output/SP-07_elasticity_test.xlsx) · Excel workbook, 155 KB

**Sheet: Summary**

| SP-07 replacement: elasticity test |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Run to test plan v1.2, April 13, 2026. Ridership through March 2026. Service change log updated 04/06/2026. |   |   |   |   |   |   |   |   |
| Result: replace SP-07 Section 4 with Candidate 2, a separate headway elasticity for each of three headway groups. |   |   |   |   |   |   |   |   |
| Test set, 13 cases | MAPE | Bias | RMSE (boardings) | Within 10% | Group A MAPE | Group B MAPE | Group C MAPE | Passes? |
| Current SP-07 (+0.50) | 0.0656 | 0.057 | 104.414 | 10 | 0.0738 | 0.084 | 0.0344 | n/a |
| Candidate 1: one value | 0.0477 | -0.001 | 61.0034 | 11 | 0.0364 | 0.0354 | 0.0745 | FAIL |
| Candidate 2: three groups | 0.0268 | 0.0088 | 41.801 | 13 | 0.0284 | 0.0312 | 0.0197 | PASS |
| Values for SP-07 (all usable cases) |   |   |   |   | Tabs |   |   |   |
| Headway before the change | Elasticity | Standard error | Cases |   | Calculator | For Lucas and Sophia. August changes are already in. |   |   |
| A  20 minutes or better | -0.297 | 0.0387 | 11 |   | Test | Results, pass criteria and the 13 test forecasts |   |   |
| B  Over 20, up to 40 | -0.355 | 0.0359 | 14 |   | Estimates | Elasticities, counts and standard errors |   |   |
| C  Over 40 minutes | -0.536 | 0.028 | 11 |   | Cases | 36 usable cases: before, after, trend, elasticity |   |   |
|   |   |   |   |   | Log | All 68 entries, used or left out, with the reason |   |   |
| Log entries |   |   |   |   | Control | Background trend and who is in the control group |   |   |
| Total | 68 |   |   |   | August check | Hand check of the six August forecasts |   |   |
| Used | 36 |   |   |   | Side checks | Outside the plan. Feeds nothing |   |   |
| Estimation set | 23 |   |   |   | Settings | Plan limits and SP-07 constants |   |   |
| Test set | 13 |   |   |   | Ridership | Ridership file, unchanged, same line numbers |   |   |
| Left out | 32 |   |   |   |   |   |   |   |
| Not coded FREQ alone | 19 |   |   |   | Reading the cells |   |   |   |
| Express route | 3 |   |   |   | Blue = typed in. Black = formula. Yellow = enter your own figures. |   |   |   |
| Trips changed by under 10% | 1 |   |   |   | To trace a number: Test &gt; Cases &gt; Ridership, by route and month. |   |   |   |
| After window not yet in the file | 5 |   |   |   |   |   |   |   |
| Fewer than two good months | 1 |   |   |   |   |   |   |   |
| Another change in the window | 3 |   |   |   |   |   |   |   |
| How I read the plan where it left room |   |   |   |   |   |   |   |   |
| Current method in the test: SP-07 Section 4 as written, but with no rounding, as plan s.6 asks. |   |   |   |   |   |   |   |   |
| Arc forecasts solve the arc elasticity formula for after ridership. They do not multiply a percentage change by the elasticity. |   |   |   |   |   |   |   |   |
| A flag E on either side drops that calendar month from both sides and from the control totals. October 2024 and Rtes 30, 41 and 55 are affected. |   |   |   |   |   |   |   |   |
| "Another change" means any non-RTA entry for the route dated from the first day of the first before month to the last day of the last after month. |   |   |   |   |   |   |   |   |
| SP-07 and the calculator use the all-case values to three decimals and the test MAPE to 0.1%. Forecasts come out the same with unrounded values. |   |   |   |   |   |   |   |   |

**Sheet: Calculator**

| Ridership estimate for a weekday frequency change |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Local routes, frequency-only changes. Fill the yellow cells in part 2. Everything else calculates. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Method in use: Candidate 2, three headway groups. It passed the test on the Test tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A  20 min or better |   |   | B  Over 20 to 40 min |   |   | C  Over 40 min |   |   |   | Low / high, plus or minus |   |   |   |   |   |
| -0.297 |   |   | -0.355 |   |   | -0.536 |   |   |   | 0.027 |   |   |   |   |   |
| 1. August 2026 proposals (Draft 3, 04/16/2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ITEM | ROUTE | ROUTE NAME | BASE RIDERSHIP | TRIPS BEFORE | TRIPS AFTER | HEADWAY BEFORE | HEADWAY AFTER | GROUP | ELASTICITY | NEW ESTIMATE | CHANGE IN BOARDINGS | LOW | HIGH | UNROUNDED | SP-07 ESTIMATE |
| 26-08-01 | 30 | Kennedy Blvd / Airport | 2099.67 | 48 | 60 | 15 | 12 | A | -0.297 | 2240 | 140.333 | 2180 | 2300 | 2242.97 | 2360 |
| 26-08-02 | 34 | Hillsborough Ave | 2515 | 48 | 60 | 15 | 12 | A | -0.297 | 2690 | 175 | 2610 | 2760 | 2686.65 | 2830 |
| 26-08-03 | 42 | University Area / 131st Ave | 610 | 24 | 36 | 30 | 20 | B | -0.355 | 700 | 90 | 680 | 720 | 703.24 | 760 |
| 26-08-04 | 16 | Waters Ave | 1318 | 24 | 18 | 30 | 40 | B | -0.355 | 1190 | -128 | 1160 | 1220 | 1190.77 | 1150 |
| 26-08-05 | 51 | New Tampa | 400.333 | 16 | 24 | 45 | 30 | C | -0.536 | 500 | 99.6667 | 480 | 510 | 496.471 | 500 |
| 26-08-06 | 60 | Town N Country | 812 | 12 | 18 | 60 | 40 | C | -0.536 | 1010 | 198 | 980 | 1030 | 1007 | 1020 |
|   |   | All six | 7755 |   |   |   |   |   |   | 8330 | 575 |   |   |   | 8620 |
| Base = average of January, February and March 2026, read from the Ridership tab. It shows whole boardings but is not rounded. Trips are typed from the August proposals file. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Your own changes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ITEM | ROUTE | ROUTE NAME | BASE RIDERSHIP | TRIPS BEFORE | TRIPS AFTER | HEADWAY BEFORE | HEADWAY AFTER | GROUP | ELASTICITY | NEW ESTIMATE | CHANGE IN BOARDINGS | LOW | HIGH | UNROUNDED | SP-07 ESTIMATE |
| 3. Base ridership lookup |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ROUTE |   | ROUTE NAME | MONTH 1 | MONTH 2 | MONTH 3 | BASE | FLAGGED E |   |   |   |   |   |   |   |   |
| 30 |   | Kennedy Blvd / Airport | 2038 | 2111 | 2150 | 2099.67 | 0 |   |   |   |   |   |   |   |   |
| Type a route number in the yellow cell, then enter the base in part 2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Notes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| New estimate = base x (1 + c) / (1 - c), where c = elasticity x (headway after - headway before) / (headway after + headway before). Headway = 720 / trips. The group is set by the headway before. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Estimates are rounded to the nearest 10, once, at the end. Change in boardings = rounded estimate less base, so it ties to the published figures. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Low and high = unrounded estimate plus or minus the overall test MAPE, then rounded to 10. This is the average miss in the test, not an outer limit: 4 of the 13 test cases missed by more, the worst by 9.9%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The estimate makes no allowance for system-wide growth or decline. Not for new routes, realignments, span changes, weekend or express service (SP-07 s.2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CHECK, routes starting at 15 min: our three such cases (Rtes 1, 12 and 22) responded more strongly than the group A value, so a gain or a loss may be understated. Rtes 30 and 34 are uncertain either way: their own last changes drew a weak response (Side checks 1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Test**

| Test results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 13 test cases, forecast from before ridership with the estimation-set values. Error = (forecast - actual) / actual, where actual is trend-adjusted after ridership. Nothing is rounded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Results by method |   |   |   |   |   |   |   | 2. Pass criteria (plan s.7) |   |   |   |   |   |   |   |
|   | METHOD / GROUP | CASES | MAPE | BIAS (MEAN % ERROR) | RMSE (BOARDINGS) | WITHIN 10% |   | CRITERION |   |   |   | PASS MARK | CANDIDATE 1 | CANDIDATE 2 | CAND. 1 MET? |
|   | Overall |   |   |   |   |   |   | Overall MAPE: points below current, at least |   |   |   | 0.02 | 0.0178 | 0.0388 | No |
|   | Current SP-07 | 13 | 0.0656 | 0.057 | 104.414 | 10 |   | Overall bias: within plus or minus |   |   |   | 0.03 | -0.001 | 0.0088 | Yes |
|   | Candidate 1 | 13 | 0.0477 | -0.001 | 61.0034 | 11 |   | Group A MAPE: no worse than current |   |   |   | 0.0738 | 0.0364 | 0.0284 | Yes |
|   | Candidate 2 | 13 | 0.0268 | 0.0088 | 41.801 | 13 |   | Group B MAPE: no worse than current |   |   |   | 0.084 | 0.0354 | 0.0312 | Yes |
|   | Group A: 20 min or better |   |   |   |   |   |   | Group C MAPE: no worse than current |   |   |   | 0.0344 | 0.0745 | 0.0197 | No |
|   | Current SP-07 | 4 | 0.0738 | 0.0738 | 143.502 | 3 |   | Passes? |   |   |   |   | FAIL | PASS |   |
|   | Candidate 1 | 4 | 0.0364 | 0.0353 | 83.5938 | 4 |   | Method to adopt |   |   |   |   | Candidate 2 |   |   |
|   | Candidate 2 | 4 | 0.0284 | 0.0083 | 56.1793 | 4 |   |   |   |   |   |   |   |   |   |
|   | Group B: over 20 to 40 min |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Current SP-07 | 5 | 0.084 | 0.0718 | 107.165 | 3 |   | 3. Values used in the test (estimation cases only) |   |   |   |   |   |   |   |
|   | Candidate 1 | 5 | 0.0354 | 0.0288 | 50.635 | 4 |   | Current: elasticity on trips |   |   |   | 0.5 |   |   |   |
|   | Candidate 2 | 5 | 0.0312 | 0.023 | 43.7031 | 5 |   | Candidate 1: all routes |   |   |   | -0.4022 |   |   |   |
|   | Group C: over 40 min |   |   |   |   |   |   | Candidate 2: group A |   |   |   | -0.3048 |   |   |   |
|   | Current SP-07 | 4 | 0.0344 | 0.0218 | 22.004 | 4 |   | Candidate 2: group B |   |   |   | -0.3791 |   |   |   |
|   | Candidate 1 | 4 | 0.0745 | -0.0745 | 43.6096 | 3 |   | Candidate 2: group C |   |   |   | -0.5294 |   |   |   |
|   | Candidate 2 | 4 | 0.0197 | -0.0084 | 11.6289 | 4 |   |   |   |   |   |   |   |   |   |
| 4. Case by case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TEST CASE | LOG NO AND ROUTE | ROUTE | GROUP | HEADWAY BEFORE | HEADWAY AFTER | TRIPS BEFORE | TRIPS AFTER | BEFORE AVG | ACTUAL (TREND-ADJ. AFTER) | FORECAST: CURRENT | FORECAST: CAND. 1 | FORECAST: CAND. 2 | ERROR: CURRENT | ERROR: CAND. 1 | ERROR: CAND. 2 |
| 1 | SC-24-07  West Tampa / Citrus Park | 7 | A | 20 | 15 | 36 | 48 | 1547.33 | 1594.5 | 1805.22 | 1736 | 1688.22 | 0.1322 | 0.0887 | 0.0588 |
| 2 | SC-24-08  Sligh Ave | 41 | B | 30 | 24 | 24 | 30 | 800.667 | 870.249 | 900.75 | 875.581 | 871.077 | 0.035 | 0.0061 | 0.001 |
| 3 | SC-24-09  University Area / 131st Ave | 42 | C | 60 | 30 | 12 | 24 | 430.333 | 607.778 | 645.5 | 563.594 | 614.767 | 0.0621 | -0.0727 | 0.0115 |
| 4 | SC-24-12  Dale Mabry Hwy | 22 | A | 15 | 12 | 48 | 60 | 1896.33 | 2078.41 | 2133.38 | 2073.76 | 2029.28 | 0.0264 | -0.0022 | -0.0236 |
| 5 | SC-24-13  40th St | 5 | B | 30 | 20 | 24 | 36 | 1345 | 1512.25 | 1681.25 | 1580.33 | 1565.66 | 0.1118 | 0.045 | 0.0353 |
| 6 | SC-24-14  Morris Bridge Rd | 57 | C | 60 | 30 | 12 | 24 | 402.667 | 587.356 | 604 | 527.36 | 575.243 | 0.0283 | -0.1021 | -0.0206 |
| 7 | SC-25-01  22nd St | 12 | A | 20 | 15 | 36 | 48 | 1880.5 | 2022.34 | 2193.92 | 2109.78 | 2051.72 | 0.0848 | 0.0432 | 0.0145 |
| 8 | SC-25-02  Armenia Ave | 14 | A | 20 | 15 | 36 | 48 | 1296 | 1437.77 | 1512 | 1454.02 | 1414 | 0.0516 | 0.0113 | -0.0165 |
| 9 | SC-25-03  Columbus Dr | 15 | B | 30 | 20 | 24 | 36 | 985 | 1158.97 | 1231.25 | 1157.34 | 1146.6 | 0.0624 | -0.0014 | -0.0107 |
| 10 | SC-25-04  Seffner / Mango | 21 | C | 60 | 40 | 12 | 18 | 316.5 | 387.17 | 395.625 | 371.876 | 391.462 | 0.0218 | -0.0395 | 0.0111 |
| 11 | SC-25-07  Lois Ave | 53 | B | 30 | 20 | 24 | 36 | 761.667 | 806.767 | 952.083 | 894.931 | 886.628 | 0.1801 | 0.1093 | 0.099 |
| 12 | SC-25-08  15th St | 9 | B | 24 | 30 | 30 | 24 | 1408.67 | 1307.67 | 1267.8 | 1288.14 | 1294.8 | -0.0305 | -0.0149 | -0.0098 |
| 13 | SC-25-09  Riverview | 55 | C | 60 | 40 | 12 | 18 | 397.5 | 509.728 | 496.875 | 467.048 | 491.647 | -0.0252 | -0.0837 | -0.0355 |
| Arc forecast = before x (1 + c) / (1 - c), where c = elasticity x (headway after - headway before) / (headway after + headway before). This is the arc elasticity formula solved for after ridership. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Red = more than 10% from actual. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Estimates**

| Estimated elasticities |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Simple mean of the case elasticities on the Cases tab. Standard error = standard deviation of the cases / square root of the count. |   |   |   |   |   |   |
| 1. Estimation cases only (April 2022 to January 2024): used in the test |   |   |   |   |   |   |
| Value | Cases | Elasticity | Standard error | Strongest response | Weakest response | How to read it |
| Candidate 1: all local routes | 23 | -0.4022 | 0.0329 | -0.6759 | -0.0818 | The current SP-07 value is +0.50 on trips. These are on headway, so they are negative, and they are midpoint (arc) values. The two are not directly comparable number for number; compare the forecasts instead. |
| Candidate 2: A, 20 min or better | 7 | -0.3048 | 0.0508 | -0.5479 | -0.1953 |   |
| Candidate 2: B, over 20 to 40 min | 9 | -0.3791 | 0.0496 | -0.5921 | -0.0818 |   |
| Candidate 2: C, over 40 min | 7 | -0.5294 | 0.0428 | -0.6759 | -0.3427 |   |
| 2. All usable cases: values for SP-07 and the calculator (plan s.8) |   |   |   |   |   |   |
| Value | Cases | Elasticity | Standard error | Strongest response | Weakest response |   |
| Candidate 1: all local routes | 36 | -0.3925 | 0.0257 | -0.6759 | -0.0818 |   |
| Candidate 2: A, 20 min or better | 11 | -0.2971 | 0.0387 | -0.5479 | -0.1051 |   |
| Candidate 2: B, over 20 to 40 min | 14 | -0.3545 | 0.0359 | -0.5921 | -0.0818 |   |
| Candidate 2: C, over 40 min | 11 | -0.5363 | 0.028 | -0.6759 | -0.3427 |   |
| 3. Values as they appear in SP-07 and the calculator |   |   |   |   |   |   |
| Group | Elasticity |   |   |   |   |   |
| A  20 minutes or better | -0.297 |   |   |   |   |   |
| B  Over 20, up to and including 40 | -0.355 |   |   |   |   |   |
| C  Over 40 minutes | -0.536 |   |   |   |   |   |
| Test MAPE for low and high | 0.027 |   |   |   |   |   |
| Three decimals so a hand calculation from SP-07 matches the calculator. The standard errors show they are not that precise. |   |   |   |   |   |   |
| 4. Range covered by the usable cases (used for the calculator checks) |   |   |   |   |   |   |
| Fewest trips before | 12 |   |   |   |   |   |
| Most trips before | 48 |   |   |   |   |   |
| Largest reduction in trips | -0.3333 |   |   |   |   |   |
| Largest increase in trips | 1 |   |   |   |   |   |

**Sheet: Cases**

| Usable cases: before, after and elasticity |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Everything here is a formula. Boardings come from the Ridership tab by route and month. Struck-through months are dropped from both sides (a flag E on either side). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CASE | LOG NO | EFFECTIVE | ROUTE | ROUTE NAME | SET | GROUP | TRIPS BEFORE | TRIPS AFTER | CHANGE IN TRIPS | HEADWAY BEFORE (MIN) | HEADWAY AFTER (MIN) | PERIODS CHANGED | BEFORE MONTH 1 | BEFORE MONTH 2 | BEFORE MONTH 3 |
| 1 | SC-22-01 | 2022-04-10 | 5 | 40th St | Estimation | A | 36 | 24 | -0.3333 | 20 | 30 | Both | 202201 | 202202 | 202203 |
| 2 | SC-22-02 | 2022-04-10 | 12 | 22nd St | Estimation | A | 48 | 36 | -0.25 | 15 | 20 | Both | 202201 | 202202 | 202203 |
| 3 | SC-22-03 | 2022-04-10 | 8 | Progress Village / Brandon | Estimation | B | 24 | 18 | -0.25 | 30 | 40 | Both | 202201 | 202202 | 202203 |
| 4 | SC-22-04 | 2022-04-10 | 42 | University Area / 131st Ave | Estimation | C | 16 | 12 | -0.25 | 45 | 60 | Both | 202201 | 202202 | 202203 |
| 5 | SC-22-07 | 2022-08-14 | 1 | Florida Ave | Estimation | A | 48 | 60 | 0.25 | 15 | 12 | Peak | 202205 | 202206 | 202207 |
| 6 | SC-22-08 | 2022-08-14 | 7 | West Tampa / Citrus Park | Estimation | B | 24 | 36 | 0.5 | 30 | 20 | Both | 202205 | 202206 | 202207 |
| 7 | SC-22-09 | 2022-08-14 | 36 | Dale Mabry / Himes | Estimation | B | 24 | 18 | -0.25 | 30 | 40 | Midday | 202205 | 202206 | 202207 |
| 8 | SC-22-10 | 2022-08-14 | 15 | Columbus Dr | Estimation | C | 12 | 24 | 1 | 60 | 30 | Both | 202205 | 202206 | 202207 |
| 9 | SC-22-11 | 2022-08-14 | 48 | Temple Terrace | Estimation | C | 12 | 18 | 0.5 | 60 | 40 | Peak | 202205 | 202206 | 202207 |
| 10 | SC-23-01 | 2023-01-15 | 2 | Nebraska Ave | Estimation | A | 36 | 48 | 0.3333 | 20 | 15 | Both | 202210 | 202211 | 202212 |
| 11 | SC-23-02 | 2023-01-15 | 9 | 15th St | Estimation | B | 24 | 30 | 0.25 | 30 | 24 | Peak | 202210 | 202211 | 202212 |
| 12 | SC-23-03 | 2023-01-15 | 24 | Gandy Blvd | Estimation | C | 12 | 18 | 0.5 | 60 | 40 | Both | 202210 | 202211 | 202212 |
| 13 | SC-23-06 | 2023-04-16 | 6 | 56th St | Estimation | A | 36 | 42 | 0.1667 | 20 | 17.1429 | Peak | 202301 | 202302 | 202303 |
| 14 | SC-23-07 | 2023-04-16 | 14 | Armenia Ave | Estimation | B | 24 | 36 | 0.5 | 30 | 20 | Peak | 202301 | 202302 | 202303 |
| 15 | SC-23-08 | 2023-04-16 | 17 | Manhattan Ave | Estimation | C | 12 | 18 | 0.5 | 60 | 40 | Peak | 202301 | 202302 | 202303 |
| 16 | SC-23-10 | 2023-08-13 | 30 | Kennedy Blvd / Airport | Estimation | A | 36 | 48 | 0.3333 | 20 | 15 | Both | 202305 | 202306 | 202307 |
| 17 | SC-23-11 | 2023-08-13 | 16 | Waters Ave | Estimation | B | 18 | 24 | 0.3333 | 40 | 30 | Midday | 202305 | 202306 | 202307 |
| 18 | SC-23-12 | 2023-08-13 | 39 | Busch Blvd | Estimation | B | 24 | 36 | 0.5 | 30 | 20 | Both | 202305 | 202306 | 202307 |
| 19 | SC-23-13 | 2023-08-13 | 33 | Fletcher Ave | Estimation | C | 16 | 24 | 0.5 | 45 | 30 | Both | 202305 | 202306 | 202307 |
| 20 | SC-24-01 | 2024-01-14 | 34 | Hillsborough Ave | Estimation | A | 36 | 48 | 0.3333 | 20 | 15 | Midday | 202310 | 202311 | 202312 |
| 21 | SC-24-02 | 2024-01-14 | 32 | Dr. MLK Jr. Blvd | Estimation | B | 30 | 36 | 0.2 | 24 | 20 | Midday | 202310 | 202311 | 202312 |
| 22 | SC-24-03 | 2024-01-14 | 45 | Rome Ave | Estimation | B | 18 | 24 | 0.3333 | 40 | 30 | Both | 202310 | 202311 | 202312 |
| 23 | SC-24-04 | 2024-01-14 | 37 | Brandon / Netpark | Estimation | C | 12 | 24 | 1 | 60 | 30 | Both | 202310 | 202311 | 202312 |
| 24 | SC-24-07 | 2024-04-14 | 7 | West Tampa / Citrus Park | Test | A | 36 | 48 | 0.3333 | 20 | 15 | Both | 202401 | 202402 | 202403 |
| 25 | SC-24-08 | 2024-04-14 | 41 | Sligh Ave | Test | B | 24 | 30 | 0.25 | 30 | 24 | Peak | 202401 | 202402 | 202403 |
| 26 | SC-24-09 | 2024-04-14 | 42 | University Area / 131st Ave | Test | C | 12 | 24 | 1 | 60 | 30 | Both | 202401 | 202402 | 202403 |
| 27 | SC-24-12 | 2024-08-11 | 22 | Dale Mabry Hwy | Test | A | 48 | 60 | 0.25 | 15 | 12 | Peak | 202405 | 202406 | 202407 |
| 28 | SC-24-13 | 2024-08-11 | 5 | 40th St | Test | B | 24 | 36 | 0.5 | 30 | 20 | Both | 202405 | 202406 | 202407 |
| 29 | SC-24-14 | 2024-08-11 | 57 | Morris Bridge Rd | Test | C | 12 | 24 | 1 | 60 | 30 | Both | 202405 | 202406 | 202407 |
| 30 | SC-25-01 | 2025-01-12 | 12 | 22nd St | Test | A | 36 | 48 | 0.3333 | 20 | 15 | Both | 202410 | 202411 | 202412 |
| 31 | SC-25-02 | 2025-01-12 | 14 | Armenia Ave | Test | A | 36 | 48 | 0.3333 | 20 | 15 | Midday | 202410 | 202411 | 202412 |
| 32 | SC-25-03 | 2025-01-12 | 15 | Columbus Dr | Test | B | 24 | 36 | 0.5 | 30 | 20 | Both | 202410 | 202411 | 202412 |
| 33 | SC-25-04 | 2025-01-12 | 21 | Seffner / Mango | Test | C | 12 | 18 | 0.5 | 60 | 40 | Both | 202410 | 202411 | 202412 |
| 34 | SC-25-07 | 2025-04-13 | 53 | Lois Ave | Test | B | 24 | 36 | 0.5 | 30 | 20 | Peak | 202501 | 202502 | 202503 |
| 35 | SC-25-08 | 2025-04-13 | 9 | 15th St | Test | B | 30 | 24 | -0.2 | 24 | 30 | Peak | 202501 | 202502 | 202503 |
| 36 | SC-25-09 | 2025-04-13 | 55 | Riverview | Test | C | 12 | 18 | 0.5 | 60 | 40 | Peak | 202501 | 202502 | 202503 |
| Elasticity = \[(after - before) / average of the two\] / \[(headway after - headway before) / average of the two\], using trend-adjusted after ridership. Negative: shorter headway, more riders. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check: cases listed here less entries marked Used in the Log (should be 0) |   |   |   |   |   |   |   |   |   | 0 |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Log**

| Service change log: every entry, used or left out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to O are the log as received (same row numbers). Columns P to AD are added. They are formulas, except the typed detail in AD. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LOG NO | EFFECTIVE | ROUTE | ROUTE NAME | CLASS | TYPE | PEAK HW BEFORE | MIDDAY HW BEFORE | TRIPS BEFORE | PEAK HW AFTER | MIDDAY HW AFTER | TRIPS AFTER | SPAN BEFORE | SPAN AFTER | NOTES | BEFORE MONTH 1 |
| SC-22-01 | 2022-04-10 | 5 | 40th St | Local | FREQ | 20 | 20 | 36 | 30 | 30 | 24 | 5:05a-10:15p | 5:05a-10:15p | Operator shortage. Temporary reduction, see G. Smith memo 3/2/22 | 202201 |
| SC-22-02 | 2022-04-10 | 12 | 22nd St | Local | FREQ | 15 | 15 | 48 | 20 | 20 | 36 | 4:50a-11:50p | 4:50a-11:50p | Operator shortage. Artics reassigned | 202201 |
| SC-22-03 | 2022-04-10 | 8 | Progress Village / Brandon | Local | FREQ | 30 | 30 | 24 | 40 | 40 | 18 | 5:20a-8:45p | 5:20a-8:45p | Operator shortage. | 202201 |
| SC-22-04 | 2022-04-10 | 42 | University Area / 131st Ave | Local | FREQ | 45 | 45 | 16 | 60 | 60 | 12 | 5:15a-9:30p | 5:15a-9:30p | Operator shortage. Clockface hourly | 202201 |
| SC-22-05 | 2022-04-10 | 10 | Cypress St | Local | RTA | 30 | 30 | 24 | 30 | 30 | 24 | 5:30a-8:30p | 5:30a-8:30p | Running time +3 min outbound PM | 202201 |
| SC-22-06 | 2022-04-10 | 25X | South Brandon / MacDill Express | Express | FREQ | 60 |   | 6 | 90 |   | 4 | 5:45a-6:40p | 5:45a-6:40p | Operator shortage. One AM and one PM trip cut | 202201 |
| SC-22-07 | 2022-08-14 | 1 | Florida Ave | Local | FREQ | 15 | 15 | 48 | 10 | 15 | 60 | 4:45a-12:15a | 4:45a-12:15a | Peak 10-min service, FDOT corridor grant | 202205 |
| SC-22-08 | 2022-08-14 | 7 | West Tampa / Citrus Park | Local | FREQ | 30 | 30 | 24 | 20 | 20 | 36 | 5:30a-8:30p | 5:30a-8:30p | TDP Yr 1 | 202205 |
| SC-22-09 | 2022-08-14 | 36 | Dale Mabry / Himes | Local | FREQ | 30 | 30 | 24 | 30 | 60 | 18 | 5:15a-9:30p | 5:15a-9:30p | Midday cut, low productivity | 202205 |
| SC-22-10 | 2022-08-14 | 15 | Columbus Dr | Local | FREQ | 60 | 60 | 12 | 30 | 30 | 24 | 5:15a-9:30p | 5:15a-9:30p | TDP Yr 1 | 202205 |
| SC-22-11 | 2022-08-14 | 48 | Temple Terrace | Local | FREQ | 60 | 60 | 12 | 30 | 60 | 18 | 5:15a-9:30p | 5:15a-9:30p | Peak only | 202205 |
| SC-22-12 | 2022-08-14 | 41 | Sligh Ave | Local | FREQ | 40 | 40 | 18 | 30 | 30 | 24 | 5:05a-10:15p | 5:05a-10:15p | TDP Yr 1 | 202205 |
| SC-22-13 | 2022-08-14 | 23 | Temple Crest Circulator | Local | DISC | 60 | 60 | 12 |   |   |   | 5:05a-10:15p |   | Discontinued. Riders to Rte 6 / flex zone | 202205 |
| SC-22-14 | 2022-08-14 | 30 | Kennedy Blvd / Airport | Local | RTA | 20 | 20 | 36 | 20 | 20 | 36 | 4:30a-12:00a | 4:30a-12:00a | Airport terminal dwell adj. | 202205 |
| SC-23-01 | 2023-01-15 | 2 | Nebraska Ave | Local | FREQ | 20 | 20 | 36 | 15 | 15 | 48 | 4:40a-12:20a | 4:40a-12:20a | TDP Yr 1 (deferred from Aug) | 202210 |
| SC-23-02 | 2023-01-15 | 9 | 15th St | Local | FREQ | 30 | 30 | 24 | 20 | 30 | 30 | 5:15a-9:30p | 5:15a-9:30p | Peak only | 202210 |
| SC-23-03 | 2023-01-15 | 24 | Gandy Blvd | Local | FREQ | 60 | 60 | 12 | 40 | 40 | 18 | 5:15a-9:30p | 5:15a-9:30p | Interlined w/ 45 | 202210 |
| SC-23-04 | 2023-01-15 | 57 | Morris Bridge Rd | Local | ALIGN | 60 | 60 | 12 | 60 | 60 | 12 | 5:15a-9:30p | 5:15a-9:30p | Realigned via Cross Creek Blvd | 202210 |
| SC-23-05 | 2023-01-15 | 46 | Davis Rd / Harbour Island | Local | RTA | 60 | 60 | 12 | 60 | 60 | 12 | 5:30a-8:30p | 5:30a-8:30p | Recovery moved to Marion TC | 202210 |
| SC-23-06 | 2023-04-16 | 6 | 56th St | Local | FREQ | 20 | 20 | 36 | 15 | 20 | 42 | 4:50a-11:40p | 4:50a-11:40p | Peak only, no added midday veh. | 202301 |
| SC-23-07 | 2023-04-16 | 14 | Armenia Ave | Local | FREQ | 30 | 30 | 24 | 15 | 30 | 36 | 5:05a-10:15p | 5:05a-10:15p | Peak only. Board item 2023-03-06 | 202301 |
| SC-23-08 | 2023-04-16 | 17 | Manhattan Ave | Local | FREQ | 60 | 60 | 12 | 30 | 60 | 18 | 5:05a-10:15p | 5:05a-10:15p | Peak only | 202301 |
| SC-23-09 | 2023-04-16 | 20X | Pasco / Lutz Express | Express | FREQ | 30 |   | 12 | 20 |   | 18 | 5:45a-6:40p | 5:45a-6:40p | 1 trip added each peak | 202301 |
| SC-23-10 | 2023-08-13 | 30 | Kennedy Blvd / Airport | Local | FREQ | 20 | 20 | 36 | 15 | 15 | 48 | 4:30a-12:00a | 4:30a-12:00a | TDP Yr 2 | 202305 |
| SC-23-11 | 2023-08-13 | 16 | Waters Ave | Local | FREQ | 30 | 60 | 18 | 30 | 30 | 24 | 5:15a-9:00p | 5:15a-9:00p | Midday now matches peak | 202305 |
| SC-23-12 | 2023-08-13 | 39 | Busch Blvd | Local | FREQ | 30 | 30 | 24 | 20 | 20 | 36 | 5:15a-9:30p | 5:15a-9:30p | TDP Yr 2 | 202305 |
| SC-23-13 | 2023-08-13 | 33 | Fletcher Ave | Local | FREQ | 45 | 45 | 16 | 30 | 30 | 24 | 5:15a-9:30p | 5:15a-9:30p | USF area package | 202305 |
| SC-23-14 | 2023-08-13 | 26 | Hillsborough Ave West | Local | FREQ+ALIGN | 30 | 60 | 18 | 30 | 30 | 24 | 5:05a-10:15p | 5:05a-10:15p | Extended to NW Transfer Ctr, midday 30 | 202305 |
| SC-23-15 | 2023-08-13 | 28 | Wimauma / Ruskin | Local | NEW |   |   |   | 60 | 60 | 12 |   | 5:30a-8:30p | New route, replaces flex zone | 202305 |
| SC-23-16 | 2023-08-13 | 7 | West Tampa / Citrus Park | Local | RTA | 20 | 20 | 36 | 20 | 20 | 36 | 5:30a-8:30p | 5:30a-8:30p | Citrus Park layover | 202305 |
| SC-24-01 | 2024-01-14 | 34 | Hillsborough Ave | Local | FREQ | 15 | 30 | 36 | 15 | 15 | 48 | 4:45a-11:45p | 4:45a-11:45p | Midday now matches peak | 202310 |
| SC-24-02 | 2024-01-14 | 32 | Dr. MLK Jr. Blvd | Local | FREQ | 20 | 30 | 30 | 20 | 20 | 36 | 5:05a-10:15p | 5:05a-10:15p | Midday now matches peak | 202310 |
| SC-24-03 | 2024-01-14 | 45 | Rome Ave | Local | FREQ | 40 | 40 | 18 | 30 | 30 | 24 | 5:15a-9:30p | 5:15a-9:30p | TDP Yr 2 (deferred) | 202310 |
| SC-24-04 | 2024-01-14 | 37 | Brandon / Netpark | Local | FREQ | 60 | 60 | 12 | 30 | 30 | 24 | 5:30a-8:30p | 5:30a-8:30p | TDP Yr 2 (deferred) | 202310 |
| SC-24-05 | 2024-01-14 | 36 | Dale Mabry / Himes | Local | FREQ | 30 | 60 | 18 | 30 | 30 | 24 | 5:15a-9:30p | 5:15a-9:30p | Midday restored | 202310 |
| SC-24-06 | 2024-01-14 | 31 | South County | Local | RTA | 60 | 60 | 12 | 60 | 60 | 12 | 5:30a-8:30p | 5:30a-8:30p | US 41 construction | 202310 |
| SC-24-07 | 2024-04-14 | 7 | West Tampa / Citrus Park | Local | FREQ | 20 | 20 | 36 | 15 | 15 | 48 | 5:30a-8:30p | 5:30a-8:30p | TDP Yr 3 | 202401 |
| SC-24-08 | 2024-04-14 | 41 | Sligh Ave | Local | FREQ | 30 | 30 | 24 | 20 | 30 | 30 | 5:05a-10:15p | 5:05a-10:15p | Peak only | 202401 |
| SC-24-09 | 2024-04-14 | 42 | University Area / 131st Ave | Local | FREQ | 60 | 60 | 12 | 30 | 30 | 24 | 5:15a-9:30p | 5:15a-9:30p | University Area package | 202401 |
| SC-24-10 | 2024-04-14 | 2 | Nebraska Ave | Local | FREQ | 15 | 15 | 48 | 15 | 15 | 51 | 4:40a-12:20a | 4:40a-12:20a | 3 PM trippers each direction, headway not reposted | 202401 |
| SC-24-11 | 2024-04-14 | 14 | Armenia Ave | Local | RTA | 15 | 30 | 36 | 15 | 30 | 36 | 5:05a-10:15p | 5:05a-10:15p | Running time +2 min | 202401 |
| SC-24-12 | 2024-08-11 | 22 | Dale Mabry Hwy | Local | FREQ | 15 | 15 | 48 | 10 | 15 | 60 | 5:00a-11:30p | 5:00a-11:30p | Peak 10-min service | 202405 |
| SC-24-13 | 2024-08-11 | 5 | 40th St | Local | FREQ | 30 | 30 | 24 | 20 | 20 | 36 | 5:05a-10:15p | 5:05a-10:15p | Restores pre-2022 level | 202405 |
| SC-24-14 | 2024-08-11 | 57 | Morris Bridge Rd | Local | FREQ | 60 | 60 | 12 | 30 | 30 | 24 | 5:15a-9:30p | 5:15a-9:30p | TDP Yr 3 | 202405 |
| SC-24-15 | 2024-08-11 | 1 | Florida Ave | Local | FREQ | 10 | 15 | 60 | 10 | 10 | 72 | 4:45a-12:15a | 4:45a-12:15a | All-day 10-min service | 202405 |
| SC-24-16 | 2024-08-11 | 36 | Dale Mabry / Himes | Local | ALIGN | 30 | 30 | 24 | 30 | 30 | 24 | 5:15a-9:30p | 5:15a-9:30p | Off Himes, stays on Dale Mabry to Hillsborough | 202405 |
| SC-24-17 | 2024-08-11 | 24 | Gandy Blvd | Local | DETOUR | 40 | 40 | 18 | 40 | 40 | 18 | 5:15a-9:30p | 5:15a-9:30p | Gandy br. approach work, through Dec 2024 | 202405 |
| SC-25-01 | 2025-01-12 | 12 | 22nd St | Local | FREQ | 20 | 20 | 36 | 15 | 15 | 48 | 4:50a-11:50p | 4:50a-11:50p | Restores pre-2022 level | 202410 |
| SC-25-02 | 2025-01-12 | 14 | Armenia Ave | Local | FREQ | 15 | 30 | 36 | 15 | 15 | 48 | 5:05a-10:15p | 5:05a-10:15p | Midday now matches peak | 202410 |
| SC-25-03 | 2025-01-12 | 15 | Columbus Dr | Local | FREQ | 30 | 30 | 24 | 20 | 20 | 36 | 5:15a-9:30p | 5:15a-9:30p | TDP Yr 3 (deferred) | 202410 |
| SC-25-04 | 2025-01-12 | 21 | Seffner / Mango | Local | FREQ | 60 | 60 | 12 | 40 | 40 | 18 | 5:15a-9:30p | 5:15a-9:30p | Added 1 veh. | 202410 |
| SC-25-05 | 2025-01-12 | 33 | Fletcher Ave | Local | FREQ | 30 | 30 | 24 | 20 | 20 | 36 | 5:15a-9:30p | 5:15a-9:30p | USF area package ph. 2 | 202410 |
| SC-25-06 | 2025-01-12 | 6 | 56th St | Local | ALIGN | 15 | 20 | 42 | 15 | 20 | 42 | 4:50a-11:40p | 4:50a-11:40p | Netpark TC bay move, via Harney Rd | 202410 |
| SC-25-07 | 2025-04-13 | 53 | Lois Ave | Local | FREQ | 30 | 30 | 24 | 15 | 30 | 36 | 5:05a-10:15p | 5:05a-10:15p | Peak only | 202501 |
| SC-25-08 | 2025-04-13 | 9 | 15th St | Local | FREQ | 20 | 30 | 30 | 30 | 30 | 24 | 5:15a-9:30p | 5:15a-9:30p | Peak vehs. moved to 53 | 202501 |
| SC-25-09 | 2025-04-13 | 55 | Riverview | Local | FREQ | 60 | 60 | 12 | 30 | 60 | 18 | 5:30a-8:30p | 5:30a-8:30p | Peak only | 202501 |
| SC-25-10 | 2025-04-13 | 1 | Florida Ave | Local | ALIGN | 10 | 10 | 72 | 10 | 10 | 72 | 4:45a-12:15a | 4:45a-12:15a | Terminal moved to Fowler Ave | 202501 |

… (14 more rows and more columns in the original file)

**Sheet: Control**

| Background trend: control group |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every local route with no log entry since January 2022 other than RTA (plan s.4). Monthly figures read from the Ridership tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   | Who is in the group |   |   |   |   |
| MONTH | 4 | 10 | 19 | 31 | 38 | 46 | 51 | 60 | CONTROL TOTAL | FLAGGED E | ROUTE | NAME | CLASS | LOG ENTRIES | OF WHICH NOT RTA |
| 202201 | 412 | 620 | 725 | 374 | 506 | 409 | 343 | 563 | 3952 | 0 | 1 | Florida Ave | Local | 3 | 3 |
| 202202 | 420 | 655 | 768 | 399 | 566 | 440 | 362 | 620 | 4230 | 0 | 2 | Nebraska Ave | Local | 2 | 2 |
| 202203 | 431 | 628 | 757 | 402 | 563 | 439 | 362 | 626 | 4208 | 0 | 4 | Palma Ceia / South Howard | Local | 0 | 0 |
| 202204 | 412 | 636 | 765 | 403 | 536 | 428 | 355 | 628 | 4163 | 0 | 5 | 40th St | Local | 2 | 2 |
| 202205 | 398 | 614 | 752 | 392 | 552 | 427 | 347 | 609 | 4091 | 0 | 6 | 56th St | Local | 2 | 2 |
| 202206 | 402 | 628 | 729 | 400 | 530 | 430 | 338 | 626 | 4083 | 0 | 7 | West Tampa / Citrus Park | Local | 3 | 2 |
| 202207 | 396 | 628 | 739 | 395 | 547 | 437 | 349 | 632 | 4123 | 0 | 8 | Progress Village / Brandon | Local | 2 | 2 |
| 202208 | 431 | 686 | 806 | 425 | 600 | 456 | 373 | 677 | 4454 | 0 | 9 | 15th St | Local | 2 | 2 |
| 202209 | 442 | 692 | 886 | 436 | 606 | 482 | 376 | 698 | 4618 | 0 | 10 | Cypress St | Local | 1 | 0 |
| 202210 | 473 | 725 | 865 | 434 | 626 | 488 | 402 | 711 | 4724 | 0 | 12 | 22nd St | Local | 2 | 2 |
| 202211 | 461 | 719 | 836 | 422 | 595 | 466 | 376 | 700 | 4575 | 0 | 14 | Armenia Ave | Local | 3 | 2 |
| 202212 | 449 | 701 | 826 | 410 | 568 | 460 | 358 | 649 | 4421 | 0 | 15 | Columbus Dr | Local | 2 | 2 |
| 202301 | 456 | 721 | 813 | 411 | 582 | 447 | 372 | 688 | 4490 | 0 | 16 | Waters Ave | Local | 2 | 2 |
| 202302 | 473 | 758 | 841 | 444 | 627 | 482 | 398 | 729 | 4752 | 0 | 17 | Manhattan Ave | Local | 1 | 1 |
| 202303 | 479 | 769 | 852 | 440 | 645 | 476 | 401 | 709 | 4771 | 0 | 19 | Port Tampa | Local | 0 | 0 |
| 202304 | 486 | 761 | 870 | 437 | 607 | 499 | 402 | 719 | 4781 | 0 | 20X | Pasco / Lutz Express | Express | 1 | 1 |
| 202305 | 459 | 749 | 824 | 449 | 580 | 468 | 387 | 682 | 4598 | 0 | 21 | Seffner / Mango | Local | 1 | 1 |
| 202306 | 460 | 745 | 831 | 429 | 588 | 449 | 379 | 690 | 4571 | 0 | 22 | Dale Mabry Hwy | Local | 2 | 1 |
| 202307 | 454 | 744 | 833 | 427 | 596 | 449 | 391 | 689 | 4583 | 0 | 23 | Temple Crest Circulator | Local | 1 | 1 |
| 202308 | 498 | 819 | 874 | 469 | 636 | 496 | 409 | 753 | 4954 | 0 | 24 | Gandy Blvd | Local | 2 | 2 |
| 202309 | 490 | 848 | 887 | 481 | 646 | 487 | 421 | 766 | 5026 | 0 | 24X | FishHawk / MacDill Express | Express | 0 | 0 |
| 202310 | 499 | 827 | 913 | 475 | 709 | 504 | 441 | 805 | 5173 | 0 | 25X | South Brandon / MacDill Express | Express | 1 | 1 |
| 202311 | 483 | 793 | 888 | 469 | 627 | 470 | 415 | 767 | 4912 | 0 | 26 | Hillsborough Ave West | Local | 1 | 1 |
| 202312 | 485 | 787 | 868 | 454 | 617 | 448 | 412 | 756 | 4827 | 0 | 28 | Wimauma / Ruskin | Local | 2 | 2 |
| 202401 | 479 | 785 | 875 | 446 | 634 | 458 | 413 | 743 | 4833 | 0 | 30 | Kennedy Blvd / Airport | Local | 2 | 1 |
| 202402 | 474 | 829 | 930 | 478 | 640 | 484 | 434 | 800 | 5069 | 0 | 31 | South County | Local | 1 | 0 |
| 202403 | 480 | 827 | 913 | 472 | 653 | 480 | 423 | 788 | 5036 | 0 | 32 | Dr. MLK Jr. Blvd | Local | 2 | 2 |
| 202404 | 493 | 838 | 955 | 479 | 632 | 462 | 421 | 804 | 5084 | 0 | 33 | Fletcher Ave | Local | 3 | 3 |
| 202405 | 489 | 833 | 902 | 478 | 619 | 467 | 408 | 777 | 4973 | 0 | 34 | Hillsborough Ave | Local | 1 | 1 |
| 202406 | 460 | 784 | 891 | 455 | 615 | 450 | 415 | 778 | 4848 | 0 | 36 | Dale Mabry / Himes | Local | 3 | 3 |
| 202407 | 454 | 821 | 890 | 476 | 599 | 465 | 408 | 775 | 4888 | 0 | 37 | Brandon / Netpark | Local | 2 | 1 |
| 202408 | 475 | 890 | 964 | 497 | 642 | 508 | 424 | 835 | 5235 | 0 | 38 | Mango / Progress Village | Local | 0 | 0 |
| 202409 | 480 | 889 | 1002 | 500 | 646 | 482 | 442 | 879 | 5320 | 0 | 39 | Busch Blvd | Local | 2 | 2 |
| 202410 | 398 | 713 | 814 | 413 | 531 | 413 | 370 | 671 | 4323 | 8 | 41 | Sligh Ave | Local | 2 | 2 |
| 202411 | 468 | 865 | 1020 | 494 | 621 | 494 | 427 | 817 | 5206 | 0 | 42 | University Area / 131st Ave | Local | 2 | 2 |
| 202412 | 452 | 883 | 961 | 480 | 609 | 480 | 417 | 786 | 5068 | 0 | 45 | Rome Ave | Local | 2 | 2 |
| 202501 | 467 | 889 | 983 | 490 | 601 | 483 | 416 | 816 | 5145 | 0 | 46 | Davis Rd / Harbour Island | Local | 1 | 0 |
| 202502 | 475 | 898 | 981 | 496 | 617 | 500 | 432 | 863 | 5262 | 0 | 48 | Temple Terrace | Local | 2 | 2 |
| 202503 | 467 | 909 | 968 | 500 | 627 | 514 | 436 | 861 | 5282 | 0 | 51 | New Tampa | Local | 0 | 0 |
| 202504 | 456 | 905 | 986 | 495 | 628 | 509 | 422 | 838 | 5239 | 0 | 53 | Lois Ave | Local | 1 | 1 |
| 202505 | 451 | 878 | 945 | 458 | 584 | 499 | 408 | 812 | 5035 | 0 | 55 | Riverview | Local | 1 | 1 |
| 202506 | 465 | 894 | 942 | 467 | 595 | 485 | 412 | 797 | 5057 | 0 | 57 | Morris Bridge Rd | Local | 2 | 2 |
| 202507 | 447 | 866 | 913 | 475 | 579 | 487 | 393 | 782 | 4942 | 0 | 60 | Town N Country | Local | 0 | 0 |
| 202508 | 470 | 943 | 987 | 519 | 613 | 505 | 417 | 840 | 5294 | 0 | 75X | Bloomingdale / Downtown Express | Express | 1 | 1 |
| 202509 | 478 | 957 | 970 | 512 | 644 | 517 | 425 | 879 | 5382 | 0 |   |   |   |   |   |
| 202510 | 482 | 969 | 1051 | 504 | 638 | 543 | 442 | 869 | 5498 | 0 | Check: routes marked Yes |   |   | 8 |   |
| 202511 | 468 | 911 | 1007 | 476 | 601 | 499 | 412 | 822 | 5196 | 0 | Check: of the 8 columns at left, how many are marked Yes |   |   |   |   |
| 202512 | 440 | 847 | 930 | 476 | 565 | 485 | 392 | 766 | 4901 | 0 |   |   |   |   |   |
| 202601 | 448 | 880 | 954 | 461 | 592 | 489 | 394 | 794 | 5012 | 0 |   |   |   |   |   |
| 202602 | 480 | 924 | 1039 | 490 | 611 | 517 | 400 | 836 | 5297 | 0 |   |   |   |   |   |
| 202603 | 461 | 922 | 1011 | 487 | 603 | 519 | 407 | 806 | 5216 | 0 |   |   |   |   |   |

… (more columns in the original file)

**Sheet: August check**

| August forecasts checked by hand |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Part 1 was worked separately from the workbook formulas. Blue figures are typed, not linked; the last columns compare them with the Calculator. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Step by step |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ROUTE | NAME | JAN 2026 | FEB 2026 | MAR 2026 | BASE (SUM / 3) | HEADWAY BEFORE | HEADWAY AFTER | GROUP AND VALUE | C (TO 6 DP) | (1+C)/(1-C) | ESTIMATE | ROUNDED | SP-07 FACTOR | SP-07 ROUNDED | CALCULATOR: NEW |
| 30 | Kennedy Blvd / Airport | 2038 | 2111 | 2150 | 2099.67 | 15 | 12 | A  -0.297 | 0.033 | 1.0683 | 2242.97 | 2240 | 1.125 | 2360 | 2240 |
| 34 | Hillsborough Ave | 2403 | 2610 | 2532 | 2515 | 15 | 12 | A  -0.297 | 0.033 | 1.0683 | 2686.65 | 2690 | 1.125 | 2830 | 2690 |
| 42 | University Area / 131st Ave | 603 | 614 | 613 | 610 | 30 | 20 | B  -0.355 | 0.071 | 1.1529 | 703.24 | 700 | 1.25 | 760 | 700 |
| 16 | Waters Ave | 1318 | 1304 | 1332 | 1318 | 30 | 40 | B  -0.355 | -0.0507 | 0.9035 | 1190.77 | 1190 | 0.875 | 1150 | 1190 |
| 51 | New Tampa | 394 | 400 | 407 | 400.33 | 45 | 30 | C  -0.536 | 0.1072 | 1.2401 | 496.47 | 500 | 1.25 | 500 | 500 |
| 60 | Town N Country | 794 | 836 | 806 | 812 | 60 | 40 | C  -0.536 | 0.1072 | 1.2401 | 1007 | 1010 | 1.25 | 1020 | 1010 |
| 2. Does the size look right? The same step in trips elsewhere on our system |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ROUTE | NAME | TRIPS BEFORE | TRIPS AFTER | NEW METHOD CHANGE | SP-07 CHANGE | SAME STEP: CASES | SAME STEP: AVG CHANGE | SAME STEP: LOWEST | SAME STEP: HIGHEST | WHAT IT SHOWS |   |   |   |   |   |
| 30 | Kennedy Blvd / Airport | 48 | 60 | 0.0683 | 0.125 | 2 | 0.1128 | 0.096 | 0.1297 | Uncertain either way. Rtes 1 and 22 (peak only) gained more than the new method gives. But Rte 30's own last change, 36 to 48 trips all day, gained only 5.7%, elasticity −0.195 (SC-23-10). See Side checks 1. |   |   |   |   |   |
| 34 | Hillsborough Ave | 48 | 60 | 0.0683 | 0.125 | 2 | 0.1128 | 0.096 | 0.1297 | Uncertain either way. The same two cases, and the same kind of change (peak to 10 min), point higher. But Rte 34's own last change, 36 to 48 trips midday, gained only 5.9%, elasticity −0.200 (SC-24-01). |   |   |   |   |   |
| 42 | University Area / 131st Ave | 24 | 36 | 0.1529 | 0.25 | 6 | 0.1602 | 0.0592 | 0.2188 | Six cases. In line. |   |   |   |   |   |
| 16 | Waters Ave | 24 | 18 | -0.0965 | -0.125 | 2 | -0.1023 | -0.1228 | -0.0818 | Two cuts, Rtes 8 and 36. In line. Rte 16 itself gained 9.6% when this midday service went in (SC-23-11). |   |   |   |   |   |
| 51 | New Tampa | 16 | 24 | 0.2401 | 0.25 | 1 | 0.2614 | 0.2614 | 0.2614 | One case, Rte 33. In line. 45 min is close to the group B limit; see Side checks. |   |   |   |   |   |
| 60 | Town N Country | 12 | 18 | 0.2401 | 0.25 | 5 | 0.215 | 0.1472 | 0.2823 | Five cases. In line, toward the upper half. |   |   |   |   |   |
| Same step = usable cases with the same trips before and after, trend-adjusted change in ridership. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Input checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trips in the proposals match the posted headways (360 peak minutes and 360 midday minutes) on all six routes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trips now match the last log entry on Rtes 30, 34, 42 and 16. Rtes 51 and 60 have no log entries. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| None of the 18 base months is flagged E. All six routes are Local and all six proposals are frequency-only, so SP-07 applies. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Side checks**

| Side checks: outside the test plan |   |   |   |   |   |
|---|---|---|---|---|---|
| For information only. Done after the results were known. Nothing on this tab feeds the test, the pass decision or the calculator. |   |   |   |   |   |
| 1. Group A: routes starting at 15 min and routes starting at 20 min |   |   |   |   |   |
| All usable cases | Cases | Mean elasticity | Standard error |   |   |
| Before headway 15 min (48 trips) | 3 | -0.458 | 0.0449 |   |   |
| Before headway 20 min (36 trips) | 8 | -0.2368 | 0.0287 |   |   |
| August routes that start at 15 min | Plan method | With 15-min mean | SP-07 | Own last elasticity | With own last value |
| Rte 30, 48 to 60 trips | 2240 | 2320 | 2360 | -0.1953 | 2190 |
| Rte 34, 48 to 60 trips | 2690 | 2780 | 2830 | -0.1997 | 2630 |
| Three cases only (Rtes 12, 1 and 22), and a split nobody planned for. But it is the headway both routes start from. |   |   |   |   |   |
| Own last changes: Rte 30 in SC-23-10 and Rte 34 in SC-24-01, both 36 to 48 trips, so from a 20-min start. They point lower, so the two forecasts are uncertain either way. |   |   |   |   |   |
| 2. Are three groups needed, or would two do? |   |   |   |   |   |
| All usable cases | Cases | Mean elasticity | Standard error |   |   |
| A | 11 | -0.2971 | 0.0387 |   |   |
| B | 14 | -0.3545 | 0.0359 |   |   |
| C | 11 | -0.5363 | 0.028 |   |   |
| A and B together, 40 min or better | 25 | -0.3293 | 0.0264 |   |   |
| Gap A to B, and its size in standard errors | 0.0574 | 1.0873 | not clear of chance |   |   |
| Gap A+B to C, and its size in standard errors | 0.207 | 5.3766 | clear |   |   |
| Two-group version run through the same 13 test cases |   |   |   |   |   |
| Estimation-set value, A and B together | -0.3466 |   |   |   |   |
| Estimation-set value, C | -0.5294 |   |   |   |   |
| Test case | Group | Actual | Two-group forecast | Two-group error | Three-group error |
| SC-24-07  West Tampa / Citrus Park | A | 1594.5 | 1708.53 | 0.0715 | 0.0588 |
| SC-24-08  Sligh Ave | B | 870.249 | 864.801 | -0.0063 | 0.001 |
| SC-24-09  University Area / 131st Ave | C | 607.778 | 614.767 | 0.0115 | 0.0115 |
| SC-24-12  Dale Mabry Hwy | A | 2078.41 | 2048.23 | -0.0145 | -0.0236 |
| SC-24-13  40th St | B | 1512.25 | 1545.34 | 0.0219 | 0.0353 |
| SC-24-14  Morris Bridge Rd | C | 587.356 | 575.243 | -0.0206 | -0.0206 |
| SC-25-01  22nd St | A | 2022.34 | 2076.41 | 0.0267 | 0.0145 |
| SC-25-02  Armenia Ave | A | 1437.77 | 1431.02 | -0.0047 | -0.0165 |
| SC-25-03  Columbus Dr | B | 1158.97 | 1131.72 | -0.0235 | -0.0107 |
| SC-25-04  Seffner / Mango | C | 387.17 | 391.462 | 0.0111 | 0.0111 |
| SC-25-07  Lois Ave | B | 806.767 | 875.12 | 0.0847 | 0.099 |
| SC-25-08  15th St | B | 1307.67 | 1304.2 | -0.0027 | -0.0098 |
| SC-25-09  Riverview | C | 509.728 | 491.647 | -0.0355 | -0.0355 |
| MAPE |   |   |   | 0.0258 | 0.0268 |
| One value (Candidate 1) MAPE |   |   |   | 0.0477 |   |
| 3. How wide is the low to high range? |   |   |   |   |   |
| Test cases that missed by more than the MAPE | 4 |   |   |   |   |
| Largest miss | 0.099 |   |   |   |   |
| 4. Increases and reductions, and which periods changed |   |   |   |   |   |
| All usable cases | Cases | Mean elasticity | Standard error |   |   |
| Increases | 30 | -0.3873 | 0.029 |   |   |
| Reductions | 6 | -0.4185 | 0.0569 |   |   |
| of which in the test set | 1 | -0.3346 | n/a |   |   |
| Group B: peak only | 5 | -0.3734 | 0.0723 |   |   |
| Group B: midday only | 3 | -0.3579 | 0.0506 |   |   |
| Group B: both | 6 | -0.337 | 0.0607 |   |   |
| 5. The step at 40 minutes |   |   |   |   |   |
| Rte 51 (45 min before): estimate as group C | 500 |   |   |   |   |
| Rte 51 if it were group B | 460 |   |   |   |   |
| Two cases started at 45 min (Rtes 42 and 33): mean | -0.6269 |   |   |   |   |

**Sheet: Settings**

| Settings |   |   |
|---|---|---|
| Values typed from test plan v1.2 and SP-07 Rev. 2. The other tabs read them from here. Blue = typed. |   |   |
| Setting | Value | Source |
| Minutes in the trip window, 6 am to 6 pm | 720 | Plan s.1 |
| Group A upper limit, headway before (minutes) | 20 | Plan s.1. A = 20 or better |
| Group B upper limit, headway before (minutes) | 40 | Plan s.1. B = over 20, up to and including 40; C = over 40 |
| Smallest change in trips that counts | 0.1 | Plan s.3 |
| Fewest good months on each side | 2 | Plan s.2 |
| Estimation set: first month | 2022-04-01 | Plan s.5 |
| Estimation set: last month | 2024-01-01 | Plan s.5 |
| Test set: first month | 2024-04-01 | Plan s.5 |
| Test set: last month | 2025-04-01 | Plan s.5 |
| Pass mark: overall MAPE at least this far below current (points) | 0.02 | Plan s.7 |
| Pass mark: overall bias within plus or minus | 0.03 | Plan s.7 |
| "Close" forecast: within this share of actual | 0.1 | Plan s.6 |
| SP-07 service elasticity (trips) | 0.5 | SP-07 Rev. 2, 4.2 |
| Rounding of published estimates (boardings) | 10 | SP-07 Rev. 2, 4.4 |
| Base period month 1 | 202601 | SP-07 s.3: three most recent months of final data |
| Base period month 2 | 202602 | As above |
| Base period month 3 | 202603 | As above. To roll forward, add the new months to the Ridership tab first |
| Last month in the ridership file | 202603 | Read from the Ridership tab |

**Sheet: Ridership**

| ROUTE | ROUTE\_NAME | CLASS | YYYYMM | AVG\_WKDY\_BRDGS | WKDYS\_OPER | APC\_SAMPLE\_PCT | FLAG | Copy of ridership\_avg\_weekday\_2022-01\_2026-03.csv, extract of 04/14/2026, unchanged. Row numbers here are line numbers in the CSV. |
|---|---|---|---|---|---|---|---|---|
| 1 | Florida Ave | Local | 202201 | 2110 | 21 | 22 |   |   |
| 1 | Florida Ave | Local | 202202 | 2116 | 20 | 26 |   |   |
| 1 | Florida Ave | Local | 202203 | 2299 | 23 | 32 |   |   |
| 1 | Florida Ave | Local | 202204 | 2187 | 21 | 31 |   |   |
| 1 | Florida Ave | Local | 202205 | 2137 | 21 | 38 |   |   |
| 1 | Florida Ave | Local | 202206 | 2150 | 22 | 41 |   |   |
| 1 | Florida Ave | Local | 202207 | 2154 | 20 | 43 |   |   |
| 1 | Florida Ave | Local | 202208 | 2287 | 23 | 25 |   |   |
| 1 | Florida Ave | Local | 202209 | 2544 | 18 | 42 |   |   |
| 1 | Florida Ave | Local | 202210 | 2614 | 21 | 32 |   |   |
| 1 | Florida Ave | Local | 202211 | 2547 | 21 | 35 |   |   |
| 1 | Florida Ave | Local | 202212 | 2482 | 21 | 20 |   |   |
| 1 | Florida Ave | Local | 202301 | 2575 | 21 | 31 |   |   |
| 1 | Florida Ave | Local | 202302 | 2742 | 20 | 34 |   |   |
| 1 | Florida Ave | Local | 202303 | 2730 | 23 | 24 |   |   |
| 1 | Florida Ave | Local | 202304 | 2871 | 20 | 28 |   |   |
| 1 | Florida Ave | Local | 202305 | 2708 | 22 | 36 |   |   |
| 1 | Florida Ave | Local | 202306 | 2703 | 22 | 23 |   |   |
| 1 | Florida Ave | Local | 202307 | 2726 | 20 | 24 |   |   |
| 1 | Florida Ave | Local | 202308 | 2958 | 23 | 39 |   |   |
| 1 | Florida Ave | Local | 202309 | 3016 | 20 | 40 |   |   |
| 1 | Florida Ave | Local | 202310 | 3056 | 22 | 19 |   |   |
| 1 | Florida Ave | Local | 202311 | 2956 | 21 | 21 |   |   |
| 1 | Florida Ave | Local | 202312 | 2853 | 20 | 43 |   |   |
| 1 | Florida Ave | Local | 202401 | 2845 | 22 | 20 |   |   |
| 1 | Florida Ave | Local | 202402 | 3053 | 21 | 31 |   |   |
| 1 | Florida Ave | Local | 202403 | 2982 | 21 | 23 |   |   |
| 1 | Florida Ave | Local | 202404 | 2953 | 22 | 40 |   |   |
| 1 | Florida Ave | Local | 202405 | 2898 | 22 | 19 |   |   |
| 1 | Florida Ave | Local | 202406 | 2857 | 20 | 38 |   |   |
| 1 | Florida Ave | Local | 202407 | 2876 | 22 | 33 |   |   |
| 1 | Florida Ave | Local | 202408 | 3093 | 22 | 35 |   |   |
| 1 | Florida Ave | Local | 202409 | 3153 | 18 | 32 |   |   |
| 1 | Florida Ave | Local | 202410 | 2620 | 18 | 21 | E |   |
| 1 | Florida Ave | Local | 202411 | 3167 | 20 | 31 |   |   |
| 1 | Florida Ave | Local | 202412 | 2978 | 21 | 25 |   |   |
| 1 | Florida Ave | Local | 202501 | 3166 | 22 | 24 |   |   |
| 1 | Florida Ave | Local | 202502 | 3294 | 20 | 21 |   |   |
| 1 | Florida Ave | Local | 202503 | 3290 | 21 | 39 |   |   |
| 1 | Florida Ave | Local | 202504 | 3288 | 22 | 19 |   |   |
| 1 | Florida Ave | Local | 202505 | 3088 | 21 | 31 |   |   |
| 1 | Florida Ave | Local | 202506 | 3068 | 21 | 19 |   |   |
| 1 | Florida Ave | Local | 202507 | 3151 | 22 | 29 |   |   |
| 1 | Florida Ave | Local | 202508 | 3190 | 21 | 20 |   |   |
| 1 | Florida Ave | Local | 202509 | 3281 | 21 | 18 |   |   |
| 1 | Florida Ave | Local | 202510 | 3491 | 23 | 28 |   |   |
| 1 | Florida Ave | Local | 202511 | 3231 | 19 | 42 |   |   |
| 1 | Florida Ave | Local | 202512 | 2979 | 22 | 43 |   |   |
| 1 | Florida Ave | Local | 202601 | 3036 | 21 | 34 |   |   |
| 1 | Florida Ave | Local | 202602 | 3191 | 20 | 34 |   |   |
| 1 | Florida Ave | Local | 202603 | 3089 | 22 | 21 |   |   |
| 2 | Nebraska Ave | Local | 202201 | 2437 | 21 | 23 |   |   |
| 2 | Nebraska Ave | Local | 202202 | 2455 | 20 | 20 |   |   |
| 2 | Nebraska Ave | Local | 202203 | 2470 | 23 | 30 |   |   |
| 2 | Nebraska Ave | Local | 202204 | 2591 | 21 | 18 |   |   |
| 2 | Nebraska Ave | Local | 202205 | 2378 | 21 | 39 |   |   |
| 2 | Nebraska Ave | Local | 202206 | 2378 | 22 | 18 |   |   |
| 2 | Nebraska Ave | Local | 202207 | 2401 | 20 | 40 |   |   |
| 2 | Nebraska Ave | Local | 202208 | 2510 | 23 | 39 |   |   |

… (2,123 more rows in the original file)

## SP-07\_technical\_note.docx

[Open the file](output/SP-07_technical_note.docx) · Word document, 99 KB

To: Curtis Bergstrom, Director of Planning & Scheduling From: Kai Bennett Cc: Julia Walker  
Date: April 24, 2026 Test plan v1.2 Workbook: SP-07_elasticity_test.xlsx

**Yes, replace Section 4, with Candidate 2: a separate headway elasticity for each of three headway groups.** It met every pass criterion. Candidate 1, one value for all local routes, did not. Over 13 changes made from April 2024 to April 2025, Candidate 2 missed actual ridership by 2.7% on average. SP-07 missed by 6.6%, and was too high on 11 of the 13.

#### 1. The evidence

| **Test set, 13 cases**                     | **Pass mark**          | **SP-07 (+0.50)** | **Candidate 1** | **Candidate 2** |
|--------------------------------------------|------------------------|-------------------|-----------------|-----------------|
| Average error (MAPE)                       | 2.0 points below SP-07 | 6.6%              | 4.8%            | **2.7%**        |
| Bias                                       | within ±3.0%           | +5.7%             | −0.1%           | **+0.9%**       |
| MAPE, group A, 20 min or better (4 cases)  | no worse than SP-07    | 7.4%              | 3.6%            | **2.8%**        |
| MAPE, group B, over 20 to 40 min (5 cases) | no worse than SP-07    | 8.4%              | 3.5%            | **3.1%**        |
| MAPE, group C, over 40 min (4 cases)       | no worse than SP-07    | 3.4%              | 7.5%            | **2.0%**        |
| RMSE, boardings                            | none                   | 104               | 61              | **42**          |
| Cases within 10% of actual                 | none                   | 10                | 11              | **13**          |
| **Result**                                 |                        |                   | **Fail**        | **Pass**        |

Candidate 1 failed twice: it beat SP-07 by 1.8 points where 2.0 were needed, and it did worse than SP-07 on group C. Of the 68 log entries, 36 were usable: 23 set the test values and 13 tested them. The other 32 were left out: 19 were not frequency-only changes, 5 do not yet have a full after period, 3 were express routes, 3 had another change in the window, 1 changed trips by under 10% and 1 had too few good months.

As the plan requires, I then re-estimated the values on all 36 cases. These are the ones for SP-07:

| **Headway before the change**             | **Elasticity** | **Standard error** | **Cases** | **Value used in the test** |
|-------------------------------------------|----------------|--------------------|-----------|----------------------------|
| A 20 minutes or better                    | **−0.297**     | 0.039              | 11        | −0.305                     |
| B Over 20, up to and including 40 minutes | **−0.355**     | 0.036              | 14        | −0.379                     |
| C Over 40 minutes                         | **−0.536**     | 0.028              | 11        | −0.529                     |

#### 2. Are three groups worth having over one value?

**Yes. But the groups that matter are routes over 40 minutes and everyone else.** A single value came in low on all four group C tests, by 7.5% on average. The three-group version was within 4% on each of them. The split between A and B is not proven: the two values are about one standard error apart. As a side check outside the plan, I merged A and B and ran the same tests. The average error was 2.6%, against 2.7% for three groups. Three groups are what we tested and what passed, so I would adopt them, and look at A and B again when there are more cases.

(picture: Dot plot of the 36 case elasticities by headway group, with the group value marked. Groups A and B overlap. Group C is stronger. The three group A cases that started at 15 minutes sit at the strong end.)

*Figure 1. Elasticity for each of the 36 usable cases. Groups A and B overlap. C stands apart.*

#### 3. Where the new method is weak

- **Routes already at 15 minutes.** Our three such cases (Rtes 1, 12 and 22) average −0.458, and the eight that started at 20 minutes average −0.237. The group A value of −0.297 may therefore be too weak for a 15-minute route, which would understate a gain or a loss. Three cases are too few to set a value. Two August routes start at 15 minutes, and their own past results point the other way (Section 4).

- **The low to high range is too narrow.** This is the rule in the plan I think is wrong. Plus or minus 2.7% is the average miss, not a limit: 4 of the 13 tests missed by more, the worst (Rte 53) by 9.9%. A range of ±10% would have covered all 13. I have kept 2.7% in the numbers, as the plan says.

- **Reductions.** Only 6 of the 36 cases are cuts, 5 of them from 2022, and only 1 was in the test.

- **The step at 40 minutes.** The value jumps from −0.355 to −0.536. Rte 51, at 45 minutes, gets 500; as a group B route it would get 460. Our two cases that started at 45 minutes support the higher figure.

- **Small numbers.** The test has four or five cases per group, and 10 of the 36 cases rest on two months because a month was flagged.

#### 4. What changes for August

| **Route**            | **Trips** | **Minutes** | **Group** | **Base**  | **SP-07** | **New**   | **Low to high** | **New less SP-07** | **New, % change** | **Our own cases\*** |
|----------------------|-----------|-------------|-----------|-----------|-----------|-----------|-----------------|--------------------|-------------------|---------------------|
| 30 Kennedy / Airport | 48 to 60  | 15 to 12    | A         | 2,100     | 2,360     | **2,240** | 2,180 to 2,300  | −120               | +6.8%             | +11.3% (2)          |
| 34 Hillsborough Ave  | 48 to 60  | 15 to 12    | A         | 2,515     | 2,830     | **2,690** | 2,610 to 2,760  | −140               | +6.8%             | +11.3% (2)          |
| 42 University Area   | 24 to 36  | 30 to 20    | B         | 610       | 760       | **700**   | 680 to 720      | −60                | +15.3%            | +16.0% (6)          |
| 16 Waters Ave        | 24 to 18  | 30 to 40    | B         | 1,318     | 1,150     | **1,190** | 1,160 to 1,220  | +40                | −9.7%             | −10.2% (2)          |
| 51 New Tampa         | 16 to 24  | 45 to 30    | C         | 400       | 500       | **500**   | 480 to 510      | 0                  | +24.0%            | +26.1% (1)          |
| 60 Town N Country    | 12 to 18  | 60 to 40    | C         | 812       | 1,020     | **1,010** | 980 to 1,030    | −10                | +24.0%            | +21.5% (5)          |
| **All six**          |           |             |           | **7,755** | **8,620** | **8,330** |                 | **−290**           |                   |                     |

\*Average trend-adjusted change where we made the same change in trips before, with the number of cases. Base is January to March 2026.

The six changes together add 575 boardings a day, not the 865 SP-07 gives. Rtes 30 and 34 account for most of the difference, and theirs are the weakest estimates. The other four are in line with our own cases. The Rte 16 cut now costs 128 boardings rather than 168.

**The Rte 30 and 34 figures are uncertain either way.** Rtes 1 and 22 made the same step, 48 to 60 trips, and gained 13.0% and 9.6%; the new method gives 6.8%. Those two changes were peak only, as Rte 34’s is; Rte 30’s is all day. But when Rtes 30 and 34 themselves last went up, from 36 to 48 trips, they gained only 5.7% and 5.9%. Those are elasticities of −0.195 and −0.200, weaker than the group’s −0.297, though from a 20-minute start. Each route’s own value gives about 2,190 for Rte 30 and 2,630 for Rte 34; the 15-minute average gives about 2,320 and 2,780. The published 2,240 and 2,690 sit between. Under 4.7 below, both should be marked uncertain in the board package and the Title VI file.

**Before the August figures are used:** SP-07 is approved by Gerald Smith, so the new method needs his sign-off as Rev. 3 first. If SP-07 figures have already gone into the Rte 34 corridor grant application or to Council District 7 for Rte 51, they should be checked against this table.

**Next check.** Five more changes can be tested as their after months come in: three after July 2026 and two after December 2026. None of them starts at 15 minutes, so Rtes 30 and 34 themselves will be the next evidence on that point, once May to July 2027 is final. Rtes 51 and 60 are in the control group now and will have to leave it, which cuts the group from eight routes to six.

#### 5. Replacement wording for SP-07

*Paste the text below over Sections 4 and 5 of SP-07. Section 5 has to change too, because its example uses +0.50. Section 7 will need a line for Rev. 3.*

##### 4. Method

4.1 Work out the average daytime headway before and after the change:

> Headway = 720 minutes / Trips per direction, 6:00 am to 6:00 pm

4.2 Take the headway elasticity from this table, using the headway before the change. Use the same value for increases and reductions.

| **Group**      | **Headway before the change**           | **Elasticity** |
|----------------|-----------------------------------------|----------------|
| A Frequent     | 20 minutes or better                    | −0.297         |
| B Intermediate | Over 20, up to and including 40 minutes | −0.355         |
| C Infrequent   | Over 40 minutes                         | −0.536         |

4.3 Work out the change factor, c, and apply it to base ridership. Do not round c.

> c = Elasticity x (Headway after - Headway before) / (Headway after + Headway before)
>
> Estimate = Base ridership x (1 + c) / (1 - c)

4.4 Round the estimate to the nearest 10 boardings.

4.5 Give a low and a high figure with the estimate: the estimate before rounding, less 2.7% and plus 2.7%, each rounded to the nearest 10. This is the average error found in the April 2026 test. It is not an outer limit.

4.6 The estimate is for the first full year after the change, once riders have adjusted. It makes no allowance for system-wide growth or decline.

4.7 The elasticities come from changes in trips of 10% or more, from a cut of one third to a doubling, on routes with 12 to 48 trips per direction before the change. Outside those limits, or where the headway before is 15 minutes or better, do not adjust the estimate, but mark it as uncertain wherever it is used.

##### 5. Worked example

A route carries 1,200 average weekday boardings with 24 trips per direction between 6 am and 6 pm. Service is raised to 36 trips.

> Headway before = 720 / 24 = 30 minutes (group B, elasticity −0.355)
>
> Headway after = 720 / 36 = 20 minutes
>
> c = −0.355 x (20 - 30) / (20 + 30) = 0.071
>
> Estimate = 1,200 x 1.071 / 0.929 = 1,383, rounded to 1,380 average weekday boardings
>
> Low = 1,383 x 0.973 = 1,346, rounded to 1,350. High = 1,383 x 1.027 = 1,420
