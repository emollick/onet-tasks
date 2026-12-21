# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Derrick\_Room\_model.xlsx

[Open the file](output/Derrick_Room_model.xlsx) · Excel workbook, 191 KB

**Sheet: Summary**

| Derrick Room: first-year result and Board limits |   |   |   |   |
|---|---|---|---|---|
| Every figure here is live. Change the shaded cells on Inputs. "What-if" starts as a copy of my version, for Michael to change. |   |   |   |   |
| First full year, expected | As asked for | As I would run it | What-if | Notes |
| Amount bet | 270464000 | 208663900 | 208663900 |   |
| Theoretical win, baccarat | 1,819,583.50 | 1,674,016.82 | 1,674,016.82 | About 1.13% of the amount bet |
| Theoretical win, blackjack | 466668 | 263328 | 263328 | About 0.43% to 0.44% with the requested rules, not the 1.5% in the rating system |
| Loss rebates | -882185 | -274949 | -274949 | 10% of what losing players actually lose, not 10% of theoretical win |
| Extra rebate for 20118 | -3147.5 | 0 | 0 | His side deal. Not allowed and not in my version |
| Comps | -1,250,363.10 | -485828 | -485828 | Food and soft drinks in the room (\$44,000) come out of this line |
| Room costs and unpaid-marker allowance | -550000 | -550000 | -550000 |   |
| What the room makes, before the prompt-pay discount | -399444 | 626568 | 626568 | The figure to compare with the \$1.0 million told to the Board |
| Prompt-pay discount, if CR-4 carries on | -242205 | 0 | 0 | Last year's discounts per dollar bet, carried forward. Nobody asked for it, but CR-4 pays it automatically |
| What the room makes, all in | -641650 | 626568 | 626568 |   |
| Against the \$1.0 million told to the Board | -1,641,649.55 | -373432 | -373432 |   |
| How far luck can move it |   |   |   |   |
| One-year swing, one standard deviation, either way | 1,046,472.88 | 856278 | 856278 | Two years in three land within this much of the expected figure |
| Chance the first year ends below zero | 0.7301 | 0.2322 | 0.2322 |   |
| Chance the first year reaches \$1.0 million | 0.0584 | 0.3314 | 0.3314 |   |
| Against the Board's limits (detail on Board limits) |   |   |   |   |
| 2. Quarterly loss: no more than 1 chance in 100 of worse than -\$650,000 | FAIL | PASS | PASS | The September resolution. Andrea is not asking for a waiver. |
| 3. One round: no more than \$250,000 | FAIL | PASS | PASS |   |
| 4. Value returned, baccarat: no more than 45% | FAIL | PASS | PASS |   |
| 4. Value returned, blackjack: no more than 45% | FAIL | PASS | PASS |   |
| 5. All credit lines: no more than \$1,000,000 | FAIL | PASS | PASS |   |
| 5. No line over \$250,000 without a vote | FAIL | PASS | PASS |   |
| New money |   |   |   |   |
| What these 22 players already make us on the main floor |   | 281754 |   | Theoretical win less comps and prompt-pay discounts, last 12 months. Main-floor table costs are not taken off. |
| So the room adds about |   | 344814 |   | If all their play moves to the room. The forecast counts all their trips, so I assume it does. |
| From Bradley's \$1.4 million to the real figure for the same package |   |   |   |   |
| Bradley's Room math tab | 1,414,856.30 |   |   | 1.2% and 1.5% house advantage, rebate at 10% of theoretical win |
| True house advantage, not the 2019 system figures | -1,286,214.30 |   |   | Blackjack is nearly all of this |
| Rebates on actual losses, not expected losses | -524939 |   |   | Players lose on about half their trips and win on the rest. We pay on the losses and get nothing back on the wins. |
| Extra rebate for 20118 | -3147.5 |   |   |   |
| As asked for, before the prompt-pay discount | -399444 |   |   | Comps do not change: the hosts' system pays on 1.2% and 1.5% either way |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Shaded cells can be changed. Everything else on this sheet is looked up. |   |   |   |   |
| Setting | As asked for | As I would run it | What-if | Source or reason |
| Baccarat |   |   |   |   |
| Table maximum, Player and Banker, per spot | 10000 | 10000 | 10000 | 3,000, 5,000 or 10,000 (the columns in the forecast) |
| Spots | 7 | 7 | 7 |   |
| Offer | 10% loss rebate, settled every trip | 10% loss rebate, settled quarterly | 10% loss rebate, settled quarterly | Pick from Bradley's Response table. Trips kept and rebate terms follow from it. |
| Trips kept | 1 | 0.92 | 0.92 | Looked up |
| Rebate rate | 0.1 | 0.1 | 0.1 | Looked up |
| Settlements a year (0 = every trip) | 0 | 4 | 4 | Looked up |
| Smallest loss that earns a rebate | 10000 | 10000 | 10000 | Bradley's list: \$10,000 and up. I kept the figure for the quarterly version. |
| Linked players netted as one (1 = yes) | 0 | 1 | 1 | See Last 12 months: 20702 and 20703 bet opposite sides |
| Comp rate | 0.35 | 0.25 | 0.25 | Andrea asked for 35% and will not go below 25% |
| House advantage comps are figured on | 0.012 | 0.0113 | 0.0113 | Asked: the 2019 system default. Mine: the true figure, rounded, as it should be set in the rating system |
| Prompt-pay discount, per \$1 bet | 0.0013 | 0 | 0 | Asked: CR-4 section 6.3 carries on; last year's discounts per dollar bet. Mine: discount ends. |
| Extra rebate for 20118: points on loss past the line below | 0.05 | 0 | 0 | He wants 15% in place of 10% past \$250,000 |
| Extra rebate starts at a trip loss of | 250000 | 250000 | 250000 |   |
| Tie: maximum | 1000 | 1000 | 1000 |   |
| Tie: pays (to 1) | 8 | 9 | 9 | 8 to 1 is over the 12% ceiling |
| Dragon 7: maximum | 1000 | 500 | 500 | At \$1,000 one Dragon 7 with seven spots full costs \$280,000 |
| Panda 8: maximum | 1000 | 500 | 500 |   |
| Blackjack |   |   |   |   |
| Table maximum, per spot | 10000 | 5000 | 5000 | 3,000, 5,000 or 10,000 |
| Spots | 7 | 6 | 6 | Six spots is the most that fits the one-round limit at \$5,000 |
| Offer | Requested rules, 10% rebate every trip | Requested rules, no rebate | Requested rules, no rebate | Pick from the Response table |
| Trips kept | 1 | 0.94 | 0.94 | Looked up |
| Rebate rate | 0.1 | 0 | 0 | Looked up |
| Settlements a year (0 = every trip) | 0 | 0 | 0 | Looked up |
| Rules | Requested | Requested | Requested | Looked up |
| House advantage against basic strategy | 0.0026 | 0.0026 | 0.0026 | Cost of errors is added player by player |
| St. dev. per \$1 bet | 1.14 | 1.14 | 1.14 |   |
| Comp rate | 0.35 | 0.25 | 0.25 |   |
| House advantage comps are figured on | 0.015 | 0.0044 | 0.0044 | Asked: the system default, 1.50%. Mine: 0.26% for the rules plus 0.18% for players' mistakes |
| Prompt-pay discount, per \$1 bet | 0.0003 | 0 | 0 | As above |
| Most one spot can lose, in table maximums | 8 | 8 | 8 | Split to four hands, each one doubled |
| Both games |   |   |   |   |
| Trips, up or down | 1 | 1 | 1 | 100% = Bradley's forecast after the Response table |
| Average bet, up or down | 1 | 1 | 1 |   |
| Room costs and unpaid-marker allowance | 550000 | 550000 | 550000 | M. Khoury, October 2. Settled |
| Credit lines, total | 1675000 | 405000 | 405000 | From the Credit lines sheet |
| Largest credit line | 500000 | 200000 | 200000 |   |
| Net contribution told to the Board in September | 1000000 | 1000000 | 1000000 | Andrea's memo |
| Board limits (Resolution 2026-31) |   |   |   |   |
| 2. Quarterly loss the room may not pass |   | 650000 |   |   |
| 2. Chance allowed |   | 0.01 |   |   |
| 3. One round, one table |   | 250000 |   |   |
| 4. Value returned, share of theoretical win |   | 0.45 |   |   |
| 5. All credit lines |   | 1000000 |   |   |
| 5. One line without a Board vote |   | 250000 |   |   |

**Sheet: Asked**

| Player-by-player year: As it was asked for |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per player. Normal approximation for each settlement period; checked by simulation (Game math). "Trip factor" is 1.00; change it to test one player. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Player no. | Game | Trip factor | Forecast trips | Trips kept | Hands per trip | Average bet | St. dev. of bets | Amount bet | House adv. | Theoretical win | Settle-ments a year | Expected loss per settlement | St. dev. per settlement | Loss if over threshold, expected | Same, squared |
| 20118 | Baccarat | 1 | 14 | 14 | 360 | 8000 | 1760 | 40320000 | 0.0113 | 454282 | 14 | 32448.7 | 146906 | 76121.6 | 15,150,554,044.42 |
| 20441 | Baccarat | 1 | 20 | 20 | 230 | 3400 | 1700 | 15640000 | 0.0113 | 176214 | 20 | 8810.72 | 54492 | 26062.6 | 1,905,807,639.83 |
| 20467 | Baccarat | 1 | 18 | 18 | 210 | 3000 | 1650 | 11340000 | 0.0113 | 127767 | 18 | 7098.15 | 46898 | 22047.8 | 1,388,692,031.23 |
| 20533 | Baccarat | 1 | 22 | 22 | 250 | 2100 | 1260 | 11550000 | 0.0113 | 130133 | 22 | 5915.13 | 36601.1 | 17205.8 | 857,181,240.83 |
| 20590 | Baccarat | 1 | 16 | 16 | 240 | 4000 | 1800 | 15360000 | 0.0113 | 173060 | 16 | 10816.2 | 64230.8 | 31085.2 | 2,676,158,227.44 |
| 20612 | Baccarat | 1 | 24 | 24 | 220 | 1500 | 900 | 7920000 | 0.0113 | 89233.9 | 24 | 3718.08 | 24524.9 | 10951.5 | 375,339,080.00 |
| 20688 | Baccarat | 1 | 16 | 16 | 210 | 3300 | 1650 | 11088000 | 0.0113 | 124928 | 16 | 7807.97 | 50537.5 | 23911.5 | 1,620,962,949.00 |
| 20702 | Baccarat | 1 | 16 | 16 | 190 | 3000 | 300 | 9120000 | 0.0113 | 102754 | 16 | 6422.14 | 39282 | 18584.4 | 990,961,308.66 |
| 20703 | Baccarat | 1 | 16 | 16 | 190 | 3000 | 300 | 9120000 | 0.0113 | 102754 | 16 | 6422.14 | 39282 | 18584.4 | 990,961,308.66 |
| 20755 | Baccarat | 1 | 18 | 18 | 260 | 2000 | 1200 | 9360000 | 0.0113 | 105458 | 18 | 5858.79 | 35548.5 | 16743.6 | 812,206,201.12 |
| 20816 | Baccarat | 1 | 15 | 15 | 240 | 4300 | 1940 | 15480000 | 0.0113 | 174412 | 15 | 11627.5 | 69078.1 | 33473.5 | 3,095,457,749.48 |
| 20861 | Baccarat | 1 | 20 | 20 | 200 | 1300 | 840 | 5200000 | 0.0113 | 58587.9 | 20 | 2929.4 | 20689.8 | 8858.82 | 260,599,537.19 |
| 20204 | Blackjack | 1 | 20 | 20 | 260 | 3800 | 2090 | 19760000 | 0.003 | 59280 | 20 | 2964 | 79719.4 | 33057.6 | 3,368,892,811.70 |
| 20239 | Blackjack | 1 | 18 | 18 | 240 | 2500 | 1380 | 10800000 | 0.0041 | 44280 | 18 | 2460 | 50432 | 20979.7 | 1,371,126,055.03 |
| 20277 | Blackjack | 1 | 22 | 22 | 230 | 1900 | 1140 | 9614000 | 0.0057 | 54799.8 | 22 | 2490.9 | 38308.2 | 16043.9 | 809,613,508.13 |
| 20305 | Blackjack | 1 | 16 | 16 | 280 | 3500 | 1750 | 15680000 | 0.0034 | 53312 | 16 | 3332 | 74646.1 | 31208.3 | 2,988,306,792.38 |
| 20352 | Blackjack | 1 | 18 | 18 | 250 | 1700 | 1020 | 7650000 | 0.0052 | 39780 | 18 | 2210 | 35735 | 14835.8 | 700,312,579.18 |
| 20388 | Blackjack | 1 | 20 | 20 | 220 | 1500 | 900 | 6600000 | 0.0064 | 42240 | 20 | 2112 | 29578.6 | 12221.8 | 485,149,097.33 |
| 20415 | Blackjack | 1 | 14 | 14 | 270 | 4200 | 2100 | 15876000 | 0.0037 | 58741.2 | 14 | 4195.8 | 87961.2 | 37002.6 | 4,170,461,211.73 |
| 20497 | Blackjack | 1 | 18 | 18 | 230 | 2100 | 1160 | 8694000 | 0.0048 | 41731.2 | 18 | 2318.4 | 41477.6 | 17254.7 | 936,473,129.43 |
| 20560 | Blackjack | 1 | 16 | 16 | 240 | 2300 | 1260 | 8832000 | 0.0045 | 39744 | 16 | 2484 | 46315.8 | 19317.5 | 1,164,648,016.18 |
| 20649 | Blackjack | 1 | 20 | 20 | 210 | 1300 | 780 | 5460000 | 0.006 | 32760 | 20 | 1638 | 25045.4 | 10054.8 | 342,581,207.76 |
| Baccarat |   |   |   | 215 |   |   |   | 161498000 | 0.0113 | 1,819,583.50 |   |   |   |   |   |
| Blackjack |   |   |   | 182 |   |   |   | 108966000 | 0.0043 | 466668 |   |   |   |   |   |
| Room |   |   |   | 397 |   |   |   | 270464000 | 0.0085 | 2,286,251.70 |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Recommended**

| Player-by-player year: As I would run it |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per player. Normal approximation for each settlement period; checked by simulation (Game math). "Trip factor" is 1.00; change it to test one player. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Player no. | Game | Trip factor | Forecast trips | Trips kept | Hands per trip | Average bet | St. dev. of bets | Amount bet | House adv. | Theoretical win | Settle-ments a year | Expected loss per settlement | St. dev. per settlement | Loss if over threshold, expected | Same, squared |
| 20118 | Baccarat | 1 | 14 | 12.88 | 360 | 8000 | 1760 | 37094400 | 0.0113 | 417939 | 4 | 104485 | 263613 | 165493 | 62,751,653,996.73 |
| 20441 | Baccarat | 1 | 20 | 18.4 | 230 | 3400 | 1700 | 14388800 | 0.0113 | 162117 | 4 | 40529.3 | 116872 | 69502.1 | 11,504,472,851.67 |
| 20467 | Baccarat | 1 | 18 | 16.56 | 210 | 3000 | 1650 | 10432800 | 0.0113 | 117545 | 4 | 29386.4 | 95423.4 | 54349.5 | 7,255,815,794.43 |
| 20533 | Baccarat | 1 | 22 | 20.24 | 250 | 2100 | 1260 | 10626000 | 0.0113 | 119722 | 4 | 29930.5 | 82332 | 49725.1 | 5,844,851,262.46 |
| 20590 | Baccarat | 1 | 16 | 14.72 | 240 | 4000 | 1800 | 14131200 | 0.0113 | 159215 | 4 | 39803.7 | 123216 | 71444.6 | 12,363,109,524.92 |
| 20612 | Baccarat | 1 | 24 | 22.08 | 220 | 1500 | 900 | 7286400 | 0.0113 | 82095.2 | 4 | 20523.8 | 57620.4 | 34356.1 | 2,831,818,772.62 |
| 20688 | Baccarat | 1 | 16 | 14.72 | 210 | 3300 | 1650 | 10200960 | 0.0113 | 114933 | 4 | 28733.3 | 96947.7 | 54529.1 | 7,365,896,450.41 |
| 20702 | Baccarat | 1 | 16 | 14.72 | 190 | 3000 | 300 | 8390400 | 0.0113 | 94533.9 | 4 | 23633.5 | 75355.9 | 43087.9 | 4,560,957,159.06 |
| 20703 | Baccarat | 1 | 16 | 14.72 | 190 | 3000 | 300 | 8390400 | 0.0113 | 94533.9 | 4 | 23633.5 | 75355.9 | 43087.9 | 4,560,957,159.06 |
| 20755 | Baccarat | 1 | 18 | 16.56 | 260 | 2000 | 1200 | 8611200 | 0.0113 | 97021.6 | 4 | 24255.4 | 72330.5 | 42323.2 | 4,334,121,799.65 |
| 20816 | Baccarat | 1 | 15 | 13.8 | 240 | 4300 | 1940 | 14241600 | 0.0113 | 160459 | 4 | 40114.7 | 128307 | 73575.7 | 13,208,216,098.63 |
| 20861 | Baccarat | 1 | 20 | 18.4 | 200 | 1300 | 840 | 4784000 | 0.0113 | 53900.9 | 4 | 13475.2 | 44374.8 | 24807 | 1,556,785,175.55 |
| 20204 | Blackjack | 1 | 20 | 18.8 | 260 | 2000 | 1100 | 9776000 | 0.003 | 29328 | 18.8 | 1560 | 41957.6 | 17059.1 | 930,537,983.68 |
| 20239 | Blackjack | 1 | 18 | 16.92 | 240 | 1500 | 830 | 6091200 | 0.0041 | 24973.9 | 16.92 | 1476 | 30276.3 | 12183.5 | 490,788,844.66 |
| 20277 | Blackjack | 1 | 22 | 20.68 | 230 | 1250 | 750 | 5945500 | 0.0057 | 33889.3 | 20.68 | 1638.75 | 25202.8 | 10122.5 | 346,788,024.04 |
| 20305 | Blackjack | 1 | 16 | 15.04 | 280 | 1900 | 950 | 8001280 | 0.0034 | 27204.4 | 15.04 | 1808.8 | 40522.1 | 16598.6 | 877,913,892.94 |
| 20352 | Blackjack | 1 | 18 | 16.92 | 250 | 1100 | 660 | 4653000 | 0.0052 | 24195.6 | 16.92 | 1430 | 23122.6 | 9120.58 | 289,211,395.98 |
| 20388 | Blackjack | 1 | 20 | 18.8 | 220 | 1000 | 600 | 4136000 | 0.0064 | 26470.4 | 18.8 | 1408 | 19719 | 7621.12 | 211,182,117.94 |
| 20415 | Blackjack | 1 | 14 | 13.16 | 270 | 2200 | 1100 | 7817040 | 0.0037 | 28923 | 13.16 | 2197.8 | 46074.9 | 19070.7 | 1,141,825,985.16 |
| 20497 | Blackjack | 1 | 18 | 16.92 | 230 | 1300 | 720 | 5059080 | 0.0048 | 24283.6 | 16.92 | 1435.2 | 25692.6 | 10226.1 | 355,500,619.52 |
| 20560 | Blackjack | 1 | 16 | 15.04 | 240 | 1400 | 770 | 5053440 | 0.0045 | 22740.5 | 15.04 | 1512 | 28218.1 | 11336.7 | 428,734,315.89 |
| 20649 | Blackjack | 1 | 20 | 18.8 | 210 | 900 | 540 | 3553200 | 0.006 | 21319.2 | 18.8 | 1134 | 17339.1 | 6414.99 | 159,535,028.86 |
| Baccarat |   |   |   | 197.8 |   |   |   | 148578160 | 0.0113 | 1,674,016.82 |   |   |   |   |   |
| Blackjack |   |   |   | 171.08 |   |   |   | 60085740 | 0.0044 | 263328 |   |   |   |   |   |
| Room |   |   |   | 368.88 |   |   |   | 208663900 | 0.0093 | 1,937,344.75 |   |   |   |   |   |

… (more columns in the original file)

**Sheet: What-if**

| Player-by-player year: What-if: starts as a copy of my version |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per player. Normal approximation for each settlement period; checked by simulation (Game math). "Trip factor" is 1.00; change it to test one player. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Player no. | Game | Trip factor | Forecast trips | Trips kept | Hands per trip | Average bet | St. dev. of bets | Amount bet | House adv. | Theoretical win | Settle-ments a year | Expected loss per settlement | St. dev. per settlement | Loss if over threshold, expected | Same, squared |
| 20118 | Baccarat | 1 | 14 | 12.88 | 360 | 8000 | 1760 | 37094400 | 0.0113 | 417939 | 4 | 104485 | 263613 | 165493 | 62,751,653,996.73 |
| 20441 | Baccarat | 1 | 20 | 18.4 | 230 | 3400 | 1700 | 14388800 | 0.0113 | 162117 | 4 | 40529.3 | 116872 | 69502.1 | 11,504,472,851.67 |
| 20467 | Baccarat | 1 | 18 | 16.56 | 210 | 3000 | 1650 | 10432800 | 0.0113 | 117545 | 4 | 29386.4 | 95423.4 | 54349.5 | 7,255,815,794.43 |
| 20533 | Baccarat | 1 | 22 | 20.24 | 250 | 2100 | 1260 | 10626000 | 0.0113 | 119722 | 4 | 29930.5 | 82332 | 49725.1 | 5,844,851,262.46 |
| 20590 | Baccarat | 1 | 16 | 14.72 | 240 | 4000 | 1800 | 14131200 | 0.0113 | 159215 | 4 | 39803.7 | 123216 | 71444.6 | 12,363,109,524.92 |
| 20612 | Baccarat | 1 | 24 | 22.08 | 220 | 1500 | 900 | 7286400 | 0.0113 | 82095.2 | 4 | 20523.8 | 57620.4 | 34356.1 | 2,831,818,772.62 |
| 20688 | Baccarat | 1 | 16 | 14.72 | 210 | 3300 | 1650 | 10200960 | 0.0113 | 114933 | 4 | 28733.3 | 96947.7 | 54529.1 | 7,365,896,450.41 |
| 20702 | Baccarat | 1 | 16 | 14.72 | 190 | 3000 | 300 | 8390400 | 0.0113 | 94533.9 | 4 | 23633.5 | 75355.9 | 43087.9 | 4,560,957,159.06 |
| 20703 | Baccarat | 1 | 16 | 14.72 | 190 | 3000 | 300 | 8390400 | 0.0113 | 94533.9 | 4 | 23633.5 | 75355.9 | 43087.9 | 4,560,957,159.06 |
| 20755 | Baccarat | 1 | 18 | 16.56 | 260 | 2000 | 1200 | 8611200 | 0.0113 | 97021.6 | 4 | 24255.4 | 72330.5 | 42323.2 | 4,334,121,799.65 |
| 20816 | Baccarat | 1 | 15 | 13.8 | 240 | 4300 | 1940 | 14241600 | 0.0113 | 160459 | 4 | 40114.7 | 128307 | 73575.7 | 13,208,216,098.63 |
| 20861 | Baccarat | 1 | 20 | 18.4 | 200 | 1300 | 840 | 4784000 | 0.0113 | 53900.9 | 4 | 13475.2 | 44374.8 | 24807 | 1,556,785,175.55 |
| 20204 | Blackjack | 1 | 20 | 18.8 | 260 | 2000 | 1100 | 9776000 | 0.003 | 29328 | 18.8 | 1560 | 41957.6 | 17059.1 | 930,537,983.68 |
| 20239 | Blackjack | 1 | 18 | 16.92 | 240 | 1500 | 830 | 6091200 | 0.0041 | 24973.9 | 16.92 | 1476 | 30276.3 | 12183.5 | 490,788,844.66 |
| 20277 | Blackjack | 1 | 22 | 20.68 | 230 | 1250 | 750 | 5945500 | 0.0057 | 33889.3 | 20.68 | 1638.75 | 25202.8 | 10122.5 | 346,788,024.04 |
| 20305 | Blackjack | 1 | 16 | 15.04 | 280 | 1900 | 950 | 8001280 | 0.0034 | 27204.4 | 15.04 | 1808.8 | 40522.1 | 16598.6 | 877,913,892.94 |
| 20352 | Blackjack | 1 | 18 | 16.92 | 250 | 1100 | 660 | 4653000 | 0.0052 | 24195.6 | 16.92 | 1430 | 23122.6 | 9120.58 | 289,211,395.98 |
| 20388 | Blackjack | 1 | 20 | 18.8 | 220 | 1000 | 600 | 4136000 | 0.0064 | 26470.4 | 18.8 | 1408 | 19719 | 7621.12 | 211,182,117.94 |
| 20415 | Blackjack | 1 | 14 | 13.16 | 270 | 2200 | 1100 | 7817040 | 0.0037 | 28923 | 13.16 | 2197.8 | 46074.9 | 19070.7 | 1,141,825,985.16 |
| 20497 | Blackjack | 1 | 18 | 16.92 | 230 | 1300 | 720 | 5059080 | 0.0048 | 24283.6 | 16.92 | 1435.2 | 25692.6 | 10226.1 | 355,500,619.52 |
| 20560 | Blackjack | 1 | 16 | 15.04 | 240 | 1400 | 770 | 5053440 | 0.0045 | 22740.5 | 15.04 | 1512 | 28218.1 | 11336.7 | 428,734,315.89 |
| 20649 | Blackjack | 1 | 20 | 18.8 | 210 | 900 | 540 | 3553200 | 0.006 | 21319.2 | 18.8 | 1134 | 17339.1 | 6414.99 | 159,535,028.86 |
| Baccarat |   |   |   | 197.8 |   |   |   | 148578160 | 0.0113 | 1,674,016.82 |   |   |   |   |   |
| Blackjack |   |   |   | 171.08 |   |   |   | 60085740 | 0.0044 | 263328 |   |   |   |   |   |
| Room |   |   |   | 368.88 |   |   |   | 208663900 | 0.0093 | 1,937,344.75 |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Board limits**

| Resolution 2026-31: each limit, each version |   |   |   |   |   |
|---|---|---|---|---|---|
| Limits are from the September 17 resolution. Only the Board can waive one. |   |   |   |   |   |
| Test | As asked for | As I would run it | What-if | Limit | How it is worked out |
| Item 2. Quarterly loss limit |   |   |   |   |   |
| Expected table result, one quarter | 289678 | 415599 | 415599 |   | Win less rebates and marker discounts, before comps and costs |
| Swing, one quarter, one standard deviation | 523236 | 428139 | 428139 |   |   |
| Result | FAIL | PASS | PASS |   |   |
| Worst quarter in 100 | -927552 | -580402 | -580402 | -650000 | Must not be below the limit |
| Chance of a quarter worse than the limit | 0.0363 | 0.0064 | 0.0064 | 0.01 | Checked by simulation on Game math |
| Item 3. One-round limit |   |   |   |   |   |
| Baccarat: Player wins with a three-card 8 | 245000 | 157500 | 157500 |   | Every spot holds maximum Player and Panda 8. No credit taken for losing bets on the other side. |
| Baccarat: Banker wins with a three-card 7 | 280000 | 140000 | 140000 |   | Dragon 7 at 40 to 1. The Banker bet pushes. If maximum losing bets are taken off it is \$196,000 as asked for, but nobody has to make those bets. |
| Baccarat: tie | 56000 | 63000 | 63000 |   |   |
| Blackjack: every spot split to four hands, all doubled, all win | 560000 | 240000 | 240000 |   | Spots x maximum x 8 |
| Worst case | 560000 | 240000 | 240000 | 250000 |   |
| Result | FAIL | PASS | PASS |   |   |
| Item 4. Reinvestment limit, baccarat |   |   |   |   |   |
| Loss rebates and extra deals, share of theoretical win | 0.2809 | 0.1642 | 0.1642 |   |   |
| Comps and prompt-pay discount, share of theoretical win | 0.4896 | 0.2507 | 0.2507 |   |   |
| Total | 0.7706 | 0.415 | 0.415 | 0.45 | Expected cost. Actual rebates vary: see Decisions and assumptions |
| Result | FAIL | PASS | PASS |   |   |
| Item 4. Reinvestment limit, blackjack |   |   |   |   |   |
| Loss rebates, comps and prompt-pay discount, share of theoretical win | 2.091 | 0.251 | 0.251 | 0.45 | Comps alone are more than theoretical win as asked for, because the system counts blackjack at 1.5% |
| of which loss rebates | 0.8017 | 0 | 0 |   |   |
| Result | FAIL | PASS | PASS |   |   |
| Item 5. Credit limit |   |   |   |   |   |
| Total of all lines | 1675000 | 405000 | 405000 | 1000000 | Whether or not drawn |
| Result | FAIL | PASS | PASS |   |   |
| Largest line | 500000 | 200000 | 200000 | 250000 |   |
| Result | FAIL | PASS | PASS |   |   |

**Sheet: Options**

| Every offer and table maximum in Bradley's file, tested |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row changes one game and leaves the other as recommended. Comps at the recommended rate on true theoretical win. Live. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Baccarat (blackjack held at \$5,000, requested rules, no rebate) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Maximum | Offer | Trips kept | Spots that fit | Theoretical win | Loss rebates | Rebates, % of theo | Comps, % of theo | Total returned (limit 45%) | Worst quarter in 100 (limit -\$650,000) | Room makes | 45% limit | Quarter limit | All limits | My call |
| 3000 | 10% loss rebate, settled every trip | 1 | 7 | 811894 | 177358 | 0.2184 | 0.25 | 0.4684 | -379745 | 78795.8 | FAIL | PASS | FAIL |   |
| 3000 | 10% loss rebate, settled monthly | 0.97 | 7 | 787537 | 168721 | 0.2142 | 0.25 | 0.4642 | -379632 | 69164.8 | FAIL | PASS | FAIL |   |
| 3000 | 10% loss rebate, settled quarterly | 0.92 | 7 | 746942 | 118812 | 0.1591 | 0.25 | 0.4091 | -369930 | 88628.6 | PASS | PASS | PASS |   |
| 3000 | 5% loss rebate, settled every trip | 0.8 | 7 | 649515 | 70943.2 | 0.1092 | 0.25 | 0.3592 | -373419 | 63426.6 | PASS | PASS | PASS |   |
| 3000 | No rebate | 0.6 | 7 | 487136 | 0 | 0 | 0.25 | 0.25 | -372843 | 12585.7 | PASS | PASS | PASS |   |
| 5000 | 10% loss rebate, settled every trip | 1 | 7 | 1,159,094.68 | 287536 | 0.2481 | 0.25 | 0.4981 | -444422 | 229018 | FAIL | PASS | FAIL |   |
| 5000 | 10% loss rebate, settled monthly | 0.97 | 7 | 1,124,321.84 | 250520 | 0.2228 | 0.25 | 0.4728 | -436903 | 239955 | FAIL | PASS | FAIL |   |
| 5000 | 10% loss rebate, settled quarterly | 0.92 | 7 | 1,066,367.10 | 172286 | 0.1616 | 0.25 | 0.4116 | -418817 | 274723 | PASS | PASS | PASS |   |
| 5000 | 5% loss rebate, settled every trip | 0.8 | 7 | 927276 | 115015 | 0.124 | 0.25 | 0.374 | -424141 | 227676 | PASS | PASS | PASS |   |
| 5000 | No rebate | 0.6 | 7 | 695457 | 0 | 0 | 0.25 | 0.25 | -411693 | 168826 | PASS | PASS | PASS |   |
| 10000 | 10% loss rebate, settled every trip | 1 | 7 | 1,819,583.50 | 469130 | 0.2578 | 0.25 | 0.5078 | -631178 | 542791 | FAIL | PASS | FAIL | What Andrea asked for. Breaks the 45% limit even with comps at 25% |
| 10000 | 10% loss rebate, settled monthly | 0.97 | 7 | 1,764,996.00 | 406808 | 0.2305 | 0.25 | 0.4805 | -616024 | 564173 | FAIL | PASS | FAIL | Breaks the 45% limit with comps at 25% |
| 10000 | 10% loss rebate, settled quarterly | 0.92 | 7 | 1,674,016.82 | 274949 | 0.1642 | 0.25 | 0.4142 | -580402 | 627797 | PASS | PASS | PASS | CHOSEN. Best result that passes |
| 10000 | 5% loss rebate, settled every trip | 0.8 | 7 | 1,455,666.80 | 187652 | 0.1289 | 0.25 | 0.3789 | -585676 | 551332 | PASS | PASS | PASS |   |
| 10000 | No rebate | 0.6 | 7 | 1,091,750.10 | 0 | 0 | 0.25 | 0.25 | -548623 | 466046 | PASS | PASS | PASS |   |
| Blackjack (baccarat held at \$10,000, 10% rebate settled quarterly) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Maximum | Offer | Trips kept | Spots that fit | Theoretical win | Loss rebates | Rebates, % of theo | Comps, % of theo | Total returned (limit 45%) | Worst quarter in 100 (limit -\$650,000) | Room makes | 45% limit | Quarter limit | All limits | My call |
| 3000 | Requested rules, 10% rebate every trip | 1 | 7 | 196101 | 138597 | 0.7068 | 0.25 | 0.9568 | -569946 | 437813 | FAIL | PASS | FAIL |   |
| 3000 | Requested rules, 10% rebate settled quarterly | 0.97 | 7 | 190218 | 76155.5 | 0.4004 | 0.25 | 0.6504 | -553885 | 495842 | FAIL | PASS | FAIL |   |
| 3000 | Requested rules, no rebate | 0.94 | 7 | 184335 | 0 | 0 | 0.25 | 0.25 | -540393 | 567586 | PASS | PASS | PASS |   |
| 3000 | Main floor rules, 10% rebate every trip | 0.8 | 7 | 291090 | 120088 | 0.4125 | 0.25 | 0.6625 | -532493 | 527564 | FAIL | PASS | FAIL |   |
| 3000 | Main floor rules, 10% rebate settled quarterly | 0.55 | 7 | 200125 | 60301.4 | 0.3013 | 0.25 | 0.5513 | -526566 | 519127 | FAIL | PASS | FAIL |   |
| 3000 | Main floor rules, no rebate | 0.45 | 7 | 163738 | 0 | 0 | 0.25 | 0.25 | -518106 | 552139 | PASS | PASS | PASS |   |
| 5000 | Requested rules, 10% rebate every trip | 1 | 6 | 280136 | 212610 | 0.759 | 0.25 | 1.009 | -624793 | 426827 | FAIL | PASS | FAIL |   |
| 5000 | Requested rules, 10% rebate settled quarterly | 0.97 | 6 | 271732 | 111404 | 0.41 | 0.25 | 0.66 | -597902 | 521729 | FAIL | PASS | FAIL |   |
| 5000 | Requested rules, no rebate | 0.94 | 6 | 263328 | 0 | 0 | 0.25 | 0.25 | -580402 | 626831 | PASS | PASS | PASS | CHOSEN, with six spots |
| 5000 | Main floor rules, 10% rebate every trip | 0.8 | 6 | 418429 | 183431 | 0.4384 | 0.25 | 0.6884 | -564507 | 559725 | FAIL | PASS | FAIL |   |
| 5000 | Main floor rules, 10% rebate settled quarterly | 0.55 | 6 | 287670 | 88986.2 | 0.3093 | 0.25 | 0.5593 | -545473 | 556101 | FAIL | PASS | FAIL |   |
| 5000 | Main floor rules, no rebate | 0.45 | 6 | 235366 | 0 | 0 | 0.25 | 0.25 | -531159 | 605859 | PASS | PASS | PASS |   |
| 10000 | Requested rules, 10% rebate every trip | 1 | 3 | 466668 | 374136 | 0.8017 | 0.25 | 1.0517 | -814740 | 405200 | FAIL | FAIL | FAIL | What was asked for. The rebate alone takes about four fifths of theoretical win |
| 10000 | Requested rules, 10% rebate settled quarterly | 0.97 | 3 | 452668 | 190565 | 0.421 | 0.25 | 0.671 | -763130 | 578271 | FAIL | FAIL | FAIL |   |
| 10000 | Requested rules, no rebate | 0.94 | 3 | 438668 | 0 | 0 | 0.25 | 0.25 | -740039 | 758336 | PASS | FAIL | FAIL | Breaks the quarterly limit |
| 10000 | Main floor rules, 10% rebate every trip | 0.8 | 3 | 704591 | 321955 | 0.4569 | 0.25 | 0.7069 | -694555 | 635823 | FAIL | FAIL | FAIL |   |
| 10000 | Main floor rules, 10% rebate settled quarterly | 0.55 | 3 | 484406 | 153111 | 0.3161 | 0.25 | 0.5661 | -632491 | 639528 | FAIL | PASS | FAIL |   |
| 10000 | Main floor rules, no rebate | 0.45 | 3 | 396333 | 0 | 0 | 0.25 | 0.25 | -602143 | 726584 | PASS | PASS | PASS | Passes with three spots and shows about \$100,000 a year more on paper. I passed it up: it turns down the rules, which are the first thing these players want, it keeps 45% of their trips where the rules keep 94%, and it leaves a three-seat table. We can raise the maximum after a quarter of results. … |
| "Spots that fit" is the most spots the one-round limit allows at that maximum (seven at most). Comps here are the recommended rate on true theoretical win, so the two chosen rows differ from Summary by a little under \$1,500: the rating system will use rounded house advantages. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Credit lines**

| Credit: the line for each of the ten applicants |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Confidential. The line is my recommendation; two signatures from outside Player Development are still needed under Regulation 7.04. Bank and bureau checks date from October 1 to 5. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| File no. | Player no. | Host | Line asked for | LINE | Share of ask | Reason | What has to happen | Line today | Account | 12-month average balance | Balance at bank call | Lower of the two | Owed at other casinos | Share used | Rule 1: share x (lower balance - owed) |
| CA-261 | 20118 | VP desk | 500000 | 200000 | 0.4 | Clean with us since 2019, so he gets the 75% share. The bank supports \$208,500 after the \$120,000 he owes elsewhere. Twice his line today is \$200,000. The \$500,000 he wants is more than his bank balance, more than one line may be without a Board vote, and half of what the whole room may lend. | Marker M50537 (\$80,000) is due October 11 and must be paid on time. 30 days, not 60. Host is the VP desk, so Bradley Vargas may not sign. | 100000 | Personal checking, 8820 | 412000 | 398000 | 398000 | 120000 | 0.75 | 208500 |
| CA-262 | 20441 | Host 2 | 150000 | 65000 | 0.4333 | Nine years, never late. The bank balance (\$88,000) is the limit, not the record. \$150,000 would be 1.7 times what is in the account. | Raise only when the balance supports it. | 50000 | Personal checking, 0417 | 88000 | 91000 | 88000 | 0 | 0.75 | 66000 |
| CA-263 | 20467 | Host 3 | 100000 | 0 | 0 | Had a line under old number 10467. A \$45,000 marker from May 2023 was settled for half and we wrote off \$22,500. The change of player numbers in February 2025 hid it. | Front money only. Can apply again once the \$22,500 is repaid in full. | 0 | Personal savings, 6632 | 131000 | 127000 | 127000 | 0 | 0.5 | 63500 |
| CA-264 | 20204 | VP desk | 200000 | 0 | 0 | The account averages \$258,000 but held \$31,000 when Elijah called. Six bureau inquiries in 30 days, and \$180,000 already owed on \$350,000 of lines elsewhere. The signs point to someone short of cash. | Front money for opening weekend. Can apply again after six months with a steady balance and less owed. | 0 | Personal checking, 3054 | 258000 | 31000 | 31000 | 180000 | 0.5 | 0 |
| CA-265 | 20305 | Host 3 | 100000 | 80000 | 0.8 | Clean record, nothing owed elsewhere, and a strong balance. Doubled from \$40,000, which is the most we raise in one step. | Can ask for the rest after two clean quarters. | 40000 | Personal checking, 9175 | 142000 | 150000 | 142000 | 0 | 0.75 | 106500 |
| CA-266 | 20702 | Host 5 | 100000 | 0 | 0 | Same joint account (4471) as 20703. Two \$100,000 requests rest on one \$149,000 balance. The two also bet opposite sides of the same hands (Last 12 months). That is one for Emily Stephens before anyone lends them anything. | No room line. Do not write markers on today's \$30,000 line until Emily Stephens has finished. Do not give the player or the host a reason beyond "under review". | 30000 | Joint checking, 4471 | 155000 | 149000 | 149000 | 0 | 0.5 | 74500 |
| CA-267 | 20703 | Host 5 | 100000 | 0 | 0 | See 20702. One account can carry one line at most, and this is not the time for it. | As 20702. | 30000 | Joint checking, 4471 | 155000 | 149000 | 149000 | 0 | 0.5 | 74500 |
| CA-268 | 20590 | Host 2 | 150000 | 60000 | 0.4 | Paid 47 days after issue in the spring, so no raise for 12 months. Was also let go to \$85,000 on a \$60,000 line in September. The bank supports today's line and no reason to go beyond it. | Marker M50536 (\$60,000) falls due October 9. The line opens only if it is paid on time. If not, the line is \$0. | 60000 | Personal checking, 2290 | 214000 | 188000 | 188000 | 25000 | 0.5 | 81500 |
| CA-269 | 20816 | VP desk | 250000 | 0 | 0 | The only account given is an LLC account that needs two signers. One player cannot pledge it alone, and it is not personal money. The player may well be good for a line. We cannot tell yet. | Decide again when the personal statement (asked for September 30) is in. First step would be no more than \$50,000. Stop writing markers on the LLC account now. | 25000 | Business checking, LLC, two signers, 7708 | 395000 | 402000 | 395000 | 0 | 0.5 | 197500 |
| CA-270 | 20612 | Host 2 | 25000 | 0 | 0 | Signed Form RG-7 on June 18, 2026. No credit until June 18, 2027, and the form cannot be cancelled early. His host sent this application in. | Close the \$10,000 line today. Four markers (\$25,000) have been written since; \$5,000 is still open. Emily Stephens to report it to the Commission. Cage collects, not the host. | 10000 | Personal checking, 5146 | 41000 | 38000 | 38000 | 0 | 0.5 | 19000 |
| Total |   |   | 1675000 | 405000 | 0.2418 | Board limit \$1,000,000. Room left for later: \$595,000 |   | 345000 |   |   |   |   |   |   |   |
| How the line is set: the lowest of what was asked for, rule 1, rule 2 and rule 3, rounded down to \$5,000. Barred players get \$0 whatever the bank says. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rule 1: 75% of the lower balance less what is owed elsewhere for players with 24 months of credit here and no late marker; 50% for everyone else. CR-4 allowed 100% of the average balance because "the Casino can recover through the courts". Our own file says otherwise: see Credit evidence. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| \*Rule 2: a line may at most double in one step. A first line may not be over \$50,000. A player who was late in the last 12 months gets no raise. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Timing: the checks are good for 30 days before approval (Regulation 7.03). The oldest bank calls run out on October 31. Sign after the policy is filed and before that date, or do the checks again. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Credit evidence**

| What the marker file shows |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Source: E. Harvey credit file, FY26 markers and old accounts. |   |   |   |   |   |   |   |
| Markers written past the line, FY26 (all markers open on the day, against the line) |   |   |   |   |   |   |   |
| Marker no. | Player no. | Issued | Marker | All open that day | Line | Over the line by | Note |
| M50383 | 20612 | 2026-02-13 | 10000 | 20000 | 10000 | 10000 |   |
| M50407 | 20612 | 2026-05-01 | 10000 | 20000 | 10000 | 10000 |   |
| M50416 | 20612 | 2026-05-09 | 10000 | 20000 | 10000 | 10000 |   |
| M50436 | 20305 | 2026-06-05 | 40000 | 80000 | 40000 | 40000 |   |
| M50461 | 20703 | 2026-06-10 | 30000 | 60000 | 30000 | 30000 |   |
| M50463 | 20702 | 2026-06-10 | 30000 | 60000 | 30000 | 30000 |   |
| M50486 | 20441 | 2026-07-24 | 50000 | 75000 | 50000 | 25000 |   |
| M50501 | 20816 | 2026-08-14 | 20000 | 45000 | 25000 | 20000 |   |
| M50532 | 20612 | 2026-09-07 | 10000 | 20000 | 10000 | 10000 | Signed Form RG-7 June 18, 2026 |
| M50537 | 20118 | 2026-09-11 | 80000 | 120000 | 100000 | 20000 |   |
| M50539 | 20590 | 2026-09-13 | 25000 | 85000 | 60000 | 25000 |   |
| M50542 | 20612 | 2026-09-28 | 5000 | 25000 | 10000 | 15000 | Signed Form RG-7 June 18, 2026 |
| 12 cases. Cause: nobody checks open markers against the line at the table. Policy section 8.8 makes the cage confirm the balance before each marker. |   |   |   |   |   |   |   |
| Markers open today (October 8) |   |   |   |   |   |   |   |
| Marker no. | Player no. | Issued | Amount | Due (30 days) |   |   | Note |
| M50536 | 20590 | 2026-09-09 | 60000 | 2026-10-09 |   |   | Due tomorrow |
| M50537 | 20118 | 2026-09-11 | 80000 | 2026-10-11 |   |   | Due Sunday |
| M50542 | 20612 | 2026-09-28 | 5000 | 2026-10-28 |   |   | Written after the RG-7 was signed. Cage collects |
| Prompt-pay discount, FY26 (CR-4 section 6.3: 5% if paid within seven days) |   |   |   |   |   |   |   |
| Group | Markers | Markers \$ | Discount \$ |   |   |   | Note |
| 20702, 20703 | 20 | 600000 | 30000 |   |   |   | \$1,500 each time, two to six days after drawing. Half of all discounts |
| All others | 46 | 1555000 | 27250 |   |   |   |   |
| Total | 66 | 2155000 | 57250 |   |   |   |   |
| Game | Discounts \$ |   | Amount bet, FY26 | Discount per \$1 bet |   |   |   |
| Baccarat | 53250 |   | 40449805 | 0.0013 |   |   |   |
| Blackjack | 4000 |   | 14724266 | 0.0003 |   |   |   |
| What we got back on unpaid markers, 2023 to date |   |   |   |   |   |   |   |
| Old number | Issued | Amount | Recovered | Written off | Share recovered |   | What collection did |
| 10091 | 2023-02-11 | 30000 | 0 | 30000 | 0 |   | Outside counsel 6/2023. File returned 8/2023, no action taken. |
| 10467 | 2023-05-20 | 45000 | 22500 | 22500 | 0.5 |   | Agreed 50% settlement 11/2023, balance written off. This is applicant 20467. |
| 10322 | 2024-01-13 | 20000 | 0 | 20000 | 0 |   | Letters returned. DA bad-check unit declined 7/2024. |
| 10718 | 2024-09-07 | 25000 | 10000 | 15000 | 0.4 |   | Paid in installments, stopped. Counsel 3/2025, file returned, no action taken. |
| 20155 | 2025-06-21 | 15000 | 0 | 15000 | 0 |   | Counsel 12/2025, file returned 2/2026, no action taken. |
| Total |   | 135000 | 32500 | 102500 | 0.2407 |   | The file shows no lawsuit on any of the five. The District Attorney declined the one sent over. |

**Sheet: Game math**

| House advantage of every wager, and how I got it |   |   |   |   |   |
|---|---|---|---|---|---|
| Baccarat: exact count of all eight-deck hands. Blackjack: Sierra Pacific report SP-26-1187. |   |   |   |   |   |
| Baccarat, eight decks: results of a hand | Combinations | Chance |   |   |   |
| Player wins | 2230518282592256 | 0.4462 |   |   |   |
| Banker wins | 2292252566437888 | 0.4586 |   |   |   |
| Tie | 475627426473216 | 0.0952 |   |   |   |
| Banker wins with a three-card 7 (Dragon 7) | 112633011329024 | 0.0225 |   |   |   |
| Player wins with a three-card 8 (Panda 8) | 172660763262976 | 0.0345 |   |   |   |
| Method: every ordered deal of up to six cards from a full eight-deck shoe, under the standard drawing rules, counted exactly by computer. No simulation. |   |   |   |   |   |
| Wager | Pays | House advantage | St. dev. per \$1 | Under 12.00% (Reg. 5.05) | Note |
| Player | 1 to 1 | 0.0124 | 0.9512 | PASS | Ties push |
| Banker, no commission | 1 to 1; three-card 7 pushes | 0.0102 | 0.9393 | PASS | The format I chose |
| Banker, 5% commission | 0.95 to 1 | 0.0106 | 0.9274 | PASS | Main floor today, for comparison |
| Tie at 8 to 1 | 8 to 1 | 0.1436 | 2.6409 | FAIL | As asked for. Cannot be dealt at this price |
| Tie at 9 to 1 | 9 to 1 | 0.0484 | 2.9343 | PASS | What I put in the policy |
| Dragon 7 | 40 to 1 | 0.0761 | 6.0849 | PASS |   |
| Panda 8 | 25 to 1 | 0.1019 | 4.7481 | PASS |   |
| Insurance (blackjack, six decks) | 2 to 1 | 0.074 |   | PASS | 96 ten-value cards left in 311 once the dealer shows an ace |
| Share of main bets placed on Banker | 0.5 |   |   |   | Assumed. We do not record which side players bet. All Banker or all Player moves theoretical win by about 10% either way. |
| Main-game house advantage used, no commission |   | 0.0113 | 0.9452 |   |   |
| Main-game house advantage, 5% commission (today) |   | 0.0115 |   |   |   |
| Blackjack rules (Sierra Pacific, Sept. 8) | Effect | Requested | Main floor |   |   |
| Six decks, 3 to 2, H17, DAS, no surrender | 0.0064 | 1 | 1 |   |   |
| Dealer stands on soft 17 | -0.0022 | 1 | 0 |   |   |
| Late surrender | -0.0008 | 1 | 0 |   |   |
| Resplit aces to four hands | -0.0008 | 1 | 0 |   |   |
| House advantage against basic strategy |   | 0.0026 | 0.0064 |   | The lab says adding single changes is good to under 0.02. My own simulation gave 0.29% and 0.63%, with a slightly simplified strategy. |
| St. dev. per \$1 of first bet (my simulation, over 170 million hands each) |   | 1.14 | 1.16 |   | The lab report does not give a standard deviation, so I simulated it. |
| What a card counter takes out, requested rules | \$ per 100 hands | Max | Units per 100 hands |   |   |
| Cut card half a deck from the back, sits through the shoe | 1895 | 5000 | 3.79 |   | Simulated: Hi-Lo count, bets from one tenth of the maximum up to the maximum. The half-deck cut costs about 75% more than 1.5 decks. Jumping in mid-shoe is worth almost five times as much to a counter as sitting through it. |
| Cut card 1.5 decks from the back, sits through the shoe (policy) | 1090 | 5000 | 2.18 |   |   |
| Cut card 2 decks from the back, sits through the shoe | 760 | 5000 | 1.52 |   |   |
| Cut card 1.5 decks, jumps in mid-shoe only when the count is good | 5190 | 5000 | 10.38 |   |   |
| What a counter takes from the baccarat side bets | Dragon 7, units per shoe | Panda 8, units per shoe | \$ per shoe at \$500 |   |   |
| Cut card 14 cards from the back (today) | 0.547 | 0.211 | 379 |   | Simulated, 2 million shoes each, perfect count, bets only when ahead. One deck back cuts the leak by more than half. |
| Cut card 52 cards from the back (policy) | 0.256 | 0.07 | 163 |   |   |
| Cut card 78 cards from the back | 0.157 | 0.035 | 96 |   |   |
| Side-bet income is not in the forecast. Each \$10 average on Dragon 7, every baccarat hand, adds per year | 34844.1 |   |   |   |   |
| Simulation check of the quarterly test (200,000 quarters, whole trips) | Mean quarter | St. dev. | 1-in-100 quarter | Chance below -\$650,000 | Matches |
| As asked for, before the prompt-pay discount | 351458 | 524248 | -870528 | 0.0283 | Formula version on Board limits also takes off the prompt-pay discount |
| As I would run it | 415533 | 429126 | -597851 | 0.0072 | Formula version is on Board limits; slightly more cautious |

**Sheet: Last 12 months**

| What these 22 players do for us today, on the main floor |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: FY26 ratings, closed ratings only (3 void ratings left out), gaming dates October 5, 2025 to September 29, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Player no. | Game | Trips | Hands | Amount bet | Actual win | Held | True house adv. | True theoretical win | Comps given | Theo less comps | Typical swing | Actual less theo |
| 20118 | Baccarat | 8 | 2801 | 6524212 | 3500 | 0.0005 | 0.0115 | 74799.7 | 27402 | 47397.7 | 117980 | -71299.7 |
| 20441 | Baccarat | 12 | 2805 | 3820952 | 43400 | 0.0114 | 0.0115 | 43807 | 16045 | 27762 | 74416.4 | -406.969 |
| 20467 | Baccarat | 11 | 2276 | 2872498 | -32225 | -0.0112 | 0.0115 | 32933 | 12064 | 20869 | 63194.1 | -65158 |
| 20533 | Baccarat | 13 | 3167 | 3498209 | -72000 | -0.0206 | 0.0115 | 40106.7 | 14691 | 25415.7 | 66859.6 | -112107 |
| 20590 | Baccarat | 10 | 2425 | 3529885 | 39200 | 0.0111 | 0.0115 | 40469.9 | 14826 | 25643.9 | 72962.5 | -1269.9 |
| 20612 | Baccarat | 14 | 3126 | 2714922 | 52075 | 0.0192 | 0.0115 | 31126.4 | 11404 | 19722.4 | 52514.4 | 20948.6 |
| 20688 | Baccarat | 10 | 2118 | 2635455 | 25250 | 0.0096 | 0.0115 | 30215.3 | 11070 | 19145.3 | 59183.6 | -4965.32 |
| 20702 | Baccarat | 10 | 1765 | 3529456 | -37200 | -0.0105 | 0.0115 | 40465 | 14821 | 25644 | 79278.7 | -77665 |
| 20703 | Baccarat | 10 | 1765 | 3529456 | 119725 | 0.0339 | 0.0115 | 40465 | 14821 | 25644 | 79278.7 | 79260 |
| 20755 | Baccarat | 11 | 2739 | 2651288 | 64400 | 0.0243 | 0.0115 | 30396.8 | 11135 | 19261.8 | 54910.7 | 34003.2 |
| 20816 | Baccarat | 9 | 2092 | 3284157 | -37675 | -0.0115 | 0.0115 | 37652.6 | 13794 | 23858.6 | 72870.4 | -75327.6 |
| 20861 | Baccarat | 12 | 2441 | 1859315 | 33375 | 0.018 | 0.0115 | 21316.9 | 7808 | 13508.9 | 41933.1 | 12058.1 |
| 20204 | Blackjack | 9 | 2207 | 2025667 | 102900 | 0.0508 | 0.0068 | 13774.5 | 10636 | 3138.54 | 55444.3 | 89125.5 |
| 20239 | Blackjack | 8 | 1888 | 1500644 | -18050 | -0.012 | 0.0079 | 11855.1 | 7879 | 3976.09 | 44776.2 | -29905.1 |
| 20277 | Blackjack | 10 | 2262 | 1550625 | -24975 | -0.0161 | 0.0095 | 14730.9 | 8139 | 6591.94 | 43288.3 | -39705.9 |
| 20305 | Blackjack | 7 | 2084 | 1850446 | 49125 | 0.0265 | 0.0072 | 13323.2 | 9713 | 3610.21 | 51632.4 | 35801.8 |
| 20352 | Blackjack | 8 | 2062 | 1328334 | 16050 | 0.0121 | 0.009 | 11955 | 6971 | 4984.01 | 38838.5 | 4094.99 |
| 20388 | Blackjack | 9 | 2115 | 1271610 | 27375 | 0.0215 | 0.0102 | 12970.4 | 6679 | 6291.42 | 37064.2 | 14404.6 |
| 20415 | Blackjack | 6 | 1619 | 1599768 | 74175 | 0.0464 | 0.0075 | 11998.3 | 8400 | 3598.26 | 50397.4 | 62176.7 |
| 20497 | Blackjack | 8 | 1667 | 1159520 | 61375 | 0.0529 | 0.0086 | 9971.87 | 6089 | 3882.87 | 37040.9 | 51403.1 |
| 20560 | Blackjack | 7 | 1838 | 1356305 | 33225 | 0.0245 | 0.0083 | 11257.3 | 7120 | 4137.33 | 41506.3 | 21967.7 |
| 20649 | Blackjack | 9 | 1974 | 1081347 | 11275 | 0.0104 | 0.0098 | 10597.2 | 5677 | 4920.2 | 32494.4 | 677.799 |
| Baccarat |   | 130 | 29520 | 40449805 | 201825 | 0.005 | 0.0115 | 463754 | 169881 | 293873 | 249317 | -261929 |
| Blackjack |   | 81 | 19716 | 14724266 | 332475 | 0.0226 | 0.0083 | 122434 | 77303 | 45130.9 | 138534 | 210041 |
| Both games, theoretical win less comps and prompt-pay discounts |   |   |   |   |   |   |   |   |   | 281754 |   |   |
| Bradley says blackjack is where we make it, because it held 2.3% and baccarat 0.5%. That is one year of luck. Blackjack ran about 1.5 typical swings above what the rules earn and baccarat about one below. The rules say blackjack earns us about 0.8% today and baccarat about 1.15%. With the requested … |   |   |   |   |   |   |   |   |   |   |   |   |
| Players 20702 and 20703: same table, same hands, opposite results |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Table | Hands | Avg bet | 20702 result to us | 20703 result to us | Sum |   |   |   |   |   |   |
| 2025-10-17 | BAC-1 | 34 | 1956 | -2500 | 3950 | 1450 |   |   |   |   |   |   |
| 2025-10-17 | BAC-1 | 39 | 1987 | 4000 | -2100 | 1900 |   |   |   |   |   |   |
| 2025-10-17 | BAC-2 | 101 | 2000 | 4500 | 275 | 4775 |   |   |   |   |   |   |
| 2026-01-30 | BAC-3 | 128 | 2004 | 11500 | -5500 | 6000 |   |   |   |   |   |   |
| 2026-01-30 | BAC-2 | 71 | 1986 | 27500 | -23575 | 3925 |   |   |   |   |   |   |
| 2026-03-19 | BAC-4 | 105 | 2024 | 25500 | -20050 | 5450 |   |   |   |   |   |   |
| 2026-03-19 | BAC-4 | 45 | 1989 | 1500 | 575 | 2075 |   |   |   |   |   |   |
| 2026-05-02 | BAC-4 | 40 | 2012 | 1500 | 300 | 1800 |   |   |   |   |   |   |
| 2026-05-02 | BAC-4 | 74 | 2000 | -6000 | 9300 | 3300 |   |   |   |   |   |   |
| 2026-05-02 | BAC-1 | 69 | 1986 | -15000 | 18000 | 3000 |   |   |   |   |   |   |
| 2026-05-21 | BAC-3 | 45 | 1967 | -500 | 2600 | 2100 |   |   |   |   |   |   |
| 2026-05-21 | BAC-3 | 113 | 2031 | -5000 | 10150 | 5150 |   |   |   |   |   |   |
| 2026-05-26 | BAC-4 | 32 | 2031 | -8275 | 10000 | 1725 |   |   |   |   |   |   |
| 2026-05-26 | BAC-2 | 124 | 2016 | -1950 | 8000 | 6050 |   |   |   |   |   |   |
| 2026-06-09 | BAC-2 | 95 | 1968 | 1050 | 3000 | 4050 |   |   |   |   |   |   |
| 2026-06-09 | BAC-1 | 95 | 1984 | -5525 | 10000 | 4475 |   |   |   |   |   |   |
| 2026-06-10 | BAC-3 | 29 | 1983 | 1500 | -325 | 1175 |   |   |   |   |   |   |
| 2026-06-10 | BAC-4 | 41 | 2012 | -20000 | 21400 | 1400 |   |   |   |   |   |   |
| 2026-06-10 | BAC-3 | 74 | 1986 | -3000 | 6225 | 3225 |   |   |   |   |   |   |
| 2026-06-16 | BAC-1 | 107 | 2019 | -47650 | 54000 | 6350 |   |   |   |   |   |   |
| 2026-06-16 | BAC-2 | 97 | 2015 | 14150 | -10000 | 4150 |   |   |   |   |   |   |
| 2026-07-26 | BAC-2 | 139 | 2011 | -9500 | 15600 | 6100 |   |   |   |   |   |   |
| 2026-07-26 | BAC-1 | 68 | 1941 | -5000 | 7900 | 2900 |   |   |   |   |   |   |
| Correlation of the two results |   |   |   | -0.9935 |   |   |   |   |   |   |   |   |
| Every one of their rated sessions is together, at the same average bet. When one wins the other loses. They share joint account 4471 and opened accounts on the same day. Between them the house keeps its small edge, but each separately collects comps, a 5% marker discount and, under the offer as … |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sensitivity**

| What moves the answer |   |   |   |   |
|---|---|---|---|---|
| Each line is the What-if version re-run with one change. Values, not formulas. To repeat one, make the change on Inputs or the What-if sheet. |   |   |   |   |
| Change | What the room makes | Difference | Worst quarter in 100 | Comment |
| My version, nothing changed | 626568 | 0 | -580402 |   |
| 20118 never comes | 379618 | -246951 | -486723 | He brings about a fifth of the theoretical win, and about \$247,000 of what is left after rebate and comps. No other player matters as much |
| 20702 and 20703 do not play in the room | 503813 | -122755 | -591594 | Possible, depending on what Compliance finds |
| Every player makes 10% fewer trips | 501116 | -125452 | -573302 |   |
| Average bets come in 10% lower | 509101 | -117467 | -522310 |   |
| Blackjack players make 20% fewer trips | 587122 | -39446.7 | -571657 | Blackjack matters much less than baccarat |
| All main baccarat bets on Banker | 477382 | -149186 | -613716 | The half-and-half split is my assumption. At this extreme baccarat just goes over the 45% limit, so have supervisors note which side players bet |
| All main baccarat bets on Player | 775604 | 149036 | -547109 |   |
| Blackjack comps at 35% instead of 25% | 600131 | -26437.7 | -580402 | Inside the 45% limit. First thing to try if blackjack trips fall short |
| Baccarat comps at 35% | 458675 | -167893 | -580402 | Breaks the 45% limit |
| Baccarat rebate paid every trip | 541455 | -85113 | -631178 | Breaks the 45% limit |
| Blackjack at \$10,000 with main floor rules and three spots | 726372 | 99803.7 | -602143 | Passes every limit. Why I did not choose it is on Options |
| Prompt-pay discount kept at 5% | 414650 | -211918 | -633381 | Last year's pattern carried forward. Baccarat goes over the 45% limit |

… (3 more sheets in the original file: Decisions and assumptions, Forecast data, Options calc)

## Derrick\_Room\_Policy.docx

[Open the file](output/Derrick_Room_Policy.docx) · Word document, 52 KB

House rules and operating policy

| **Where and when** | Former gift shop, Temblor Flats Casino. Two baccarat tables and one blackjack table. Thursday to Sunday, 4 p.m. to 4 a.m. |
|--------------------|---------------------------------------------------------------------------------------------------------------------------|
| **Takes effect**   | Friday, December 4, 2026, once the Gaming Commission has accepted the house rules                                         |
| **Filed under**    | Commission Regulations 5.03 (house rules), 7.02 (credit), 9.01 (rebates) and 9.02 (comps)                                 |
| **Replaces**       | Credit Policy CR-4 (2019), for Derrick Room players. CR-4 stays in force for everyone else                                |
| **Owner**          | Director of Table Games. Credit sections: Credit Manager                                                                  |

#### At the table at 1 a.m.

Find what is happening on the left. Do what is on the right. The section number has the full rule.

| **If this comes up**                                          | **Do this**                                                                                                                 | **Section** |
|---------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|-------------|
| Player wants to bet over the maximum                          | No. Baccarat \$10,000. Blackjack \$5,000. Nobody in the building can raise it.                                              | 2.2, 2.3    |
| Player wants to join blackjack mid-shoe                       | Seat them. First bet is on the next shoe.                                                                                   | 4.6         |
| Player asks when the loss rebate is paid                      | By the 15th of the month after the quarter ends. Baccarat only. Nobody on the floor can pay it tonight.                     | 6           |
| Player wants a marker                                         | Call the cage. No authorization number from the cage, no marker.                                                            | 8.8         |
| Player wants a bigger line tonight                            | No. Every raise is a new application, with new bank checks and two signatures.                                              | 8.7         |
| Player wants more days to pay, or a discount for paying early | No. 30 days for everyone. No discount.                                                                                      | 8.9         |
| Player wants an alcoholic drink                               | None in the room. Soft drinks, coffee and water are free. The Lounge Bar and main floor serve to 1 a.m.; drinks stay there. | 9           |
| Player seems drunk or impaired                                | Stop dealing to them, stop credit, log the time. Call the Shift Manager.                                                    | 10.1        |
| Host wants comps past the schedule                            | Not yours or the host's to give. Director of Table Games or General Manager.                                                | 7.5         |
| Cards dealt wrong, or a payout is argued                      | Stop. Leave the cards where they are. Call the Shift Manager.                                                               | 5           |
| Player is still unhappy after the decision                    | Give them the dispute slip. They may go to the Gaming Commission.                                                           | 5.3         |
| Something about the money looks wrong                         | Tell the Compliance Officer. Never tell the player or the host.                                                             | 10.4        |

#### 1. Who decides

| **Decision**                              | **Who**                                                                |
|-------------------------------------------|------------------------------------------------------------------------|
| Irregular hands and disputes              | Shift Manager                                                          |
| Game rules, pays, limits, spots, cut card | Nobody. There are no exceptions (2.3)                                  |
| Switch to the lower limits in Schedule B  | General Manager                                                        |
| Credit lines                              | Two signatures from different departments (8.6)                        |
| Comps over the schedule                   | Director of Table Games up to \$500 a trip; General Manager above that |
| Rebate payments                           | Chief Financial Officer; also the General Manager over \$25,000        |
| A change to this policy                   | General Manager, then the Commission (12.2)                            |

Player Development staff, and anyone paid on a player's play, may not approve credit, rebates or comps over the schedule. If a signer is paid on a player's play, the General Manager names another signer from a different department.

#### 2. House rules for every table

##### Limits

**2.1** Only the wagers below are offered. Every result is decided by cards alone. No wheel, ball or dice is used.

**2.2** **Schedule A limits (normal).** Per spot.

| **Game and wager**          | **Minimum** | **Maximum**           | **Spots** |
|-----------------------------|-------------|-----------------------|-----------|
| Baccarat: Player, Banker    | \$300       | \$10,000              | 7         |
| Baccarat: Tie               | \$25        | \$1,000               | 7         |
| Baccarat: Dragon 7, Panda 8 | \$25        | \$500 each            | 7         |
| Blackjack                   | \$300       | \$5,000               | 6         |
| Blackjack: insurance        | \$25        | Half the original bet | 6         |

**Schedule B limits (lower).** Baccarat Player and Banker \$5,000. Blackjack \$3,000. Everything else as Schedule A. The General Manager may put Schedule B in place for all tables and all players, from the start of a gaming day. Section 11.3 says when. The gaming day runs from 6 a.m. to 5:59 a.m.

**2.3** **No exceptions.** Rules, pays, limits, spots and cut-card positions are the same for every player. No one, including the General Manager, may agree other terms with a player, in writing or by word.

**2.4** A player may play more than one spot. The player's bets on one wager, all spots added together, may not be more than the maximum for that wager. Blackjack splits and doubles do not count toward this.

**2.5** Bets are closed when the dealer says "no more bets". Blackjack bets are in multiples of \$100. The minimum and maximum are posted at each table with the rules, the pays and the problem gambling helpline. A full copy of sections 2 to 5 is given to any player who asks.

**2.6** No phone, device or written count may be used to track cards at the blackjack table. Baccarat players may keep score on the cards we provide.

##### House advantage

The share of each bet the house keeps on average over the long run.

| **Wager**            | **Pays**                                 | **House advantage** | **Method** |
|----------------------|------------------------------------------|---------------------|------------|
| Baccarat: Player     | 1 to 1                                   | 1.24%               | A          |
| Baccarat: Banker     | 1 to 1; pushes on a winning three-card 7 | 1.02%               | A          |
| Baccarat: Tie        | 9 to 1                                   | 4.84%               | A          |
| Baccarat: Dragon 7   | 40 to 1                                  | 7.61%               | A          |
| Baccarat: Panda 8    | 25 to 1                                  | 10.19%              | A          |
| Blackjack            | 1 to 1; blackjack 3 to 2                 | 0.26%               | B          |
| Blackjack: insurance | 2 to 1                                   | 7.40%               | C          |

**Method A.** Exact count of every possible hand from a full eight-deck shoe under the drawing rules in section 3 (4,998,398,275,503,360 card orders). Player wins 44.62%, Banker wins 45.86%, tie 9.52%, Dragon 7 2.25%, Panda 8 3.45%. Ties counted as pushes on Player and Banker.

**Method B.** Sierra Pacific Gaming Labs, report SP-26-1187, September 8, 2026. Six decks, basic strategy: 0.64% base game, less 0.22 (dealer stands on soft 17), less 0.08 (late surrender), less 0.08 (resplit aces). The lab puts the error from adding these at under 0.02.

**Method C.** Six decks, dealer showing an ace, no other card known: 96 of the 311 unseen cards are worth ten. 1 - (3 x 96 / 311) = 7.40%.

#### 3. Baccarat

**3.1** **Decks.** Eight decks, 416 cards. After the shuffle the dealer turns over the first card and burns that many cards face down (ace 1; ten, jack, queen, king 10).

**3.2** **Cut card.** 52 cards (one deck) from the back. When it comes out, finish the hand and deal one more. That is the last hand of the shoe.

**3.3** **Card values.** Ace 1. Two to nine at face value. Ten, jack, queen, king 0. A hand's total is the last digit of the sum.

**3.4** **Deal.** Player and Banker get two cards each: Player, Banker, Player, Banker. If either has 8 or 9, both stand. If not, the Player hand draws one card on 0 to 5 and stands on 6 or 7. Then the Banker hand follows this table.

| **Banker total**           | **Banker draws when the Player's third card is** | **Banker stands when it is** |
|----------------------------|--------------------------------------------------|------------------------------|
| 0, 1, 2                    | Any card                                         | Never                        |
| 3                          | 0, 1, 2, 3, 4, 5, 6, 7, 9                        | 8                            |
| 4                          | 2, 3, 4, 5, 6, 7                                 | 0, 1, 8, 9                   |
| 5                          | 4, 5, 6, 7                                       | 0, 1, 2, 3, 8, 9             |
| 6                          | 6, 7                                             | 0, 1, 2, 3, 4, 5, 8, 9       |
| 7                          | Never                                            | Any card                     |
| **Player stood on 6 or 7** | Banker draws on 0 to 5                           | Banker stands on 6 or 7      |

**3.5** **What wins.**

| **Wager** | **Wins when**                                                                                   | **Pays** |
|-----------|-------------------------------------------------------------------------------------------------|----------|
| Player    | Player hand is higher. Ties push.                                                               | 1 to 1   |
| Banker    | Banker hand is higher. Ties push. **Banker winning with a three-card 7 pushes.** No commission. | 1 to 1   |
| Tie       | The hands are equal                                                                             | 9 to 1   |
| Dragon 7  | Banker wins with a three-card total of 7                                                        | 40 to 1  |
| Panda 8   | Player wins with a three-card total of 8                                                        | 25 to 1  |

**3.6** Tie, Dragon 7 and Panda 8 may only be bet with a Player or Banker bet on the same spot. One player may not bet on both Player and Banker in the same hand.

**3.7** Players may join at any time.

#### 4. Blackjack

**4.1** **Decks.** Six decks, 312 cards. First card burned face down.

**4.2** **Cut card.** 78 cards (one and a half decks) from the back. When it comes out, finish the round and shuffle.

**4.3** **Dealer.** Takes a face-down card and checks it for blackjack when showing an ace or a ten-value card. Draws to 16 and **stands on every 17, soft 17 included**.

**4.4** **Player.**

- Blackjack pays 3 to 2. It pushes against a dealer blackjack.

- Double on any first two cards, and after a split, for an amount equal to the original bet. One card only.

- Split any two cards of the same value, up to four hands. Each split bet equals the original.

- Aces may be split and resplit, up to four hands. Split aces get one card each and may not be doubled. Ace and ten after a split is 21, not blackjack.

- **Late surrender:** after the dealer has checked for blackjack, a player may give up the first two cards and half the bet. Not after a hit, double or split.

- Insurance, when the dealer shows an ace: up to half the original bet, pays 2 to 1.

**4.5** A player who has not acted when asked twice stands.

**4.6** **No mid-shoe entry.** A new player, or a player who sits out a round, bets again only after the next shuffle. A player may not add a spot during a shoe.

**4.7** The Shift Manager may have the shoe shuffled early, at the end of a round, for the whole table. The Shift Manager may also end a person's blackjack play. No one may give one player a different limit, cut card or rule.

#### 5. Irregular hands, misdeals and disputes

**5.1** **First step, always.** Stop the game. Touch nothing. Call the Shift Manager, who may have Surveillance review the hand before deciding.

**5.2** **How hands are settled.**

| **What happened**                                                                    | **What we do**                                                                                                                |
|--------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| Both games: a card is missing, there is an extra card, or the shoe or shuffler fails | The hand in play is void and bets go back. Finished hands stand. The shoe is taken out and counted. Surveillance is told.     |
| Both games: a wrong payout                                                           | Corrected if the cards or cameras show the right result, up to the end of the same gaming day.                                |
| Both games: a bet is over the maximum                                                | If seen before a card is dealt, it is cut back. If seen later, only the maximum plays. The rest goes back, win or lose.       |
| Both games: a bet is under the minimum                                               | It plays for that hand, then must be raised.                                                                                  |
| Both games: cameras or power fail                                                    | Stop dealing after the hand in play. Wait for Surveillance to clear the table.                                                |
| Baccarat: cards dealt to the wrong hand or in the wrong order                        | If the right order can be rebuilt from the cards, it is. If not, the hand is void.                                            |
| Baccarat: a card is drawn that should not have been                                  | It is burned. The hand is settled without it.                                                                                 |
| Baccarat: a card that should have been drawn was not                                 | It is drawn now, if no card from the next hand has left the shoe. If one has, the hand is void.                               |
| Blackjack: a card is exposed or misdealt before anyone has acted                     | All hands are void and bets go back.                                                                                          |
| Blackjack: an extra card is dealt after play has begun                               | It is burned. Hands go on.                                                                                                    |
| Blackjack: the dealer did not check and has blackjack                                | Players lose only their original bets. Doubles and splits go back.                                                            |
| Blackjack: the dealer drew on 17 or more                                             | The extra cards are burned. The dealer's hand stands.                                                                         |
| Blackjack: a player was skipped                                                      | If no later card has been dealt, the player acts now. If one has, the player may keep the hand as it is or take the bet back. |

**5.3** **Disputes.** The Shift Manager decides and tells the player why. The player gets a dispute slip that night with the date, table, time, amount and decision. The slip says: **"You have the right to take this to the Temblor Flats Gaming Commission, Office of the Executive Director, whether or not you accept our decision."** The cage holds the Commission's contact details for any player who asks.

**5.4** Surveillance keeps the recording until the Commission says it is no longer needed. The Shift Manager logs every void hand and every dispute before the end of the shift.

#### 6. Baccarat loss rebate

**6.1** **What it is.** Ten percent of a player's net baccarat loss in the Derrick Room over a calendar quarter, if the net loss is \$10,000 or more. This is the only loss rebate in the room. There is none on blackjack.

**6.2** **First period.** December 4, 2026 to March 31, 2027. After that, calendar quarters.

**6.3** **Who can have it.** Invited, rated players who have signed the agreement in Appendix A. Play before the player signs does not count.

**6.4** **How the loss is counted.** Chips bought plus markers, less chips cashed and chips turned back in, for every rated baccarat visit in the period. Winning visits and losing visits are added together. Blackjack, main-floor play and unrated play do not count.

| **Example**              | **Result**                    |
|--------------------------|-------------------------------|
| January visit            | Loses \$120,000               |
| February visit           | Wins \$45,000                 |
| March visit              | Loses \$15,000                |
| Net loss for the quarter | \$90,000                      |
| **Rebate at 10%**        | **\$9,000, paid by April 15** |

**6.5** **Linked players are one player.** Players who share a household, a bank account or a bankroll, or who bet together, have their results added together before the 10% is worked out. One person's loss is set against the other's win.

**6.6** **Payment.** By the 15th of the month after the period ends, by check or by deposit at the cage. If the player has an open marker, the rebate pays that first. Nothing is paid while a marker is past due.

**6.7** **Nothing else.** No other rate, no early payment, no extra for larger losses, no payment by trip. Terms do not change during a period.

**6.8** **File.** For each payment the cage keeps the ratings used, the calculation, the signed agreement and the approval. Cage and Credit prepares it, Table Games checks it, and the Chief Financial Officer approves it. Over \$25,000 the General Manager signs too.

#### 7. Comps

**7.1** **The rate is 25% of theoretical win, on both games.** Theoretical win is amount bet x house advantage. Amount bet is average bet x hands. Winning or losing makes no difference.

**7.2** **Rating system settings for the room.** Baccarat 1.13%. Blackjack 0.44%: 0.26% for the rules plus 0.18% for the mistakes these players make. The old settings (1.20% and 1.50%) may not be used here.

| **Game**  | **Earned per \$100,000 bet** | **Example visit**                      | **Comps earned** |
|-----------|------------------------------|----------------------------------------|------------------|
| Baccarat  | \$282.50                     | 200 hands at \$2,000 = \$400,000 bet   | \$1,130          |
| Baccarat  | \$282.50                     | 360 hands at \$8,000 = \$2,880,000 bet | \$8,136          |
| Blackjack | \$110.00                     | 240 hands at \$1,400 = \$336,000 bet   | \$370            |
| Blackjack | \$110.00                     | 260 hands at \$2,000 = \$520,000 bet   | \$572            |

**7.3** **Everything counts.** Rooms, meals, cars, gifts, tickets, promotional chips, and food in the Derrick Room, at the price a guest would pay. Alcohol is never a comp. Tie, Dragon 7 and Panda 8 bets do not earn comps.

**7.4** A host may give up to what the player has earned and not used. The host enters it before giving it.

**7.5** **Over the schedule.** The Director of Table Games may approve up to \$500 a trip. The General Manager approves more. Neither may do so if it would take the game over the Board's 45% (11.1). On baccarat the rebate is counted at its expected 16%, so there are only about three points to spare.

#### 8. Credit

**8.1** **Who this covers.** Any player who has, or asks for, a credit line and plays in the Derrick Room. The player has one line for the whole casino, under these rules. These players' old lines under CR-4 end when this policy takes effect, and no line opens until it is approved here. Markers already signed are paid on the terms they were signed on.

**8.2** **What counts as credit.** A marker, a counter check, a held personal check, a late wire, or any chips or play given on a promise to pay later. Front money on deposit is not credit. It is always welcome, and it is always used first.

##### Getting a line

**8.3** **Application.** Signed, with legal name, home address, photo ID, every player number the applicant has had, and a personal bank account in the applicant's own name. Business accounts are not accepted. A joint account supports one line only, and both holders sign.

**8.4** **Checks, for every line of any size, no more than 30 days before approval:**

- The bank confirms the account, the balance that day and the 12-month average.

- A gaming credit bureau report.

- A search of unpaid and written-off markers under every current and former player number.

- A search of the self-exclusion list, the Form RG-7 list, and the list of Board members, Commissioners and employees.

> **Stop signs.** Any one of these means no line until the Credit Manager has written down a good explanation, and both the General Manager and the Chief Financial Officer have signed it: the balance is less than half the 12-month average; four or more bureau inquiries in 30 days; more than half the balance is already owed elsewhere.

**8.5** **How big.** The lowest of these, rounded down to \$5,000:

- what the player asked for;

- 50% of (the lower of today's balance and the 12-month average, less what is owed at other casinos). Use 75% for a player with 24 months of credit here and no late marker;

- twice the player's current line, or \$50,000 for a first line;

- **\$250,000**. A higher line needs a vote of the Board.

> A player who paid late in the last 12 months gets no raise. We set the line on the footing that a court will not collect an unpaid marker for us.

**8.6** **Two signatures, every line.** The Credit Manager confirms in writing that all approved lines, drawn or not, stay at or under **\$1,000,000**.

| **Line**               | **Both must sign**                                                                          |
|------------------------|---------------------------------------------------------------------------------------------|
| Up to \$50,000         | Credit Manager and Director of Table Games                                                  |
| \$50,001 to \$100,000  | Credit Manager and General Manager                                                          |
| \$100,001 to \$250,000 | General Manager and Chief Financial Officer, on the Credit Manager's written recommendation |
| Over \$250,000         | Not available without a Board vote                                                          |

**8.7** **Raises.** A raise of any size, even for one trip, is a new application with new checks and two signatures. No one on the floor can raise a line.

> **No credit at all for:** anyone on the self-exclusion list; anyone with a Form RG-7 on file, until it runs out; Board members, Commissioners, and employees of the Authority, the Casino or the Commission; anyone with a marker past due; anyone with a marker written off and not repaid in full; anyone who seems impaired.

##### Writing a marker

**8.8** **The steps, in order:**

| **1** | Is the player sober? If in doubt, stop (10.1).                                                                                                                                                                        |
|-------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **2** | Has the front money been used? Use it first.                                                                                                                                                                          |
| **3** | Call the cage with the player number and amount. The cage checks the no-credit lists, past-due markers and holds. It adds up **all open markers, from every table and every trip**, and takes the total off the line. |
| **4** | If the new marker fits in what is left, the cage gives an authorization number. **No number, no marker.**                                                                                                             |
| **5** | Write the marker in units of \$1,000, with the number on it. Player, dealer and supervisor sign.                                                                                                                      |
| **6** | Pass the chips. Send the marker to the cage at once. Chips from a marker are for play. A player who stops playing uses them to pay the marker first.                                                                  |

##### Paying a marker

**8.9** **30 days from the date of issue. Everyone.** On day 31 the cage sends the marker to the bank, or the next banking day if the bank is closed. No one may hold a marker, extend it or replace it with a new one. There is no discount for paying early.

**8.10** Cash, chips, wire, cashier's check or personal check. Payments go to the oldest marker first. The line opens up again only when the money has cleared.

**8.11** **When a marker is not paid.**

| **Day**                   | **What happens**                                                                                          | **Who**                                                                    |
|---------------------------|-----------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| 31                        | Marker goes to the bank. If it comes back, all credit stops that day.                                     | Cage                                                                       |
| Return day                | Call the player. Send a letter asking for payment in 10 days.                                             | Credit Manager                                                             |
| Return day + 10           | Second letter. Offer a written plan of no more than 90 days, for the full amount.                         | Credit Manager; plan signed by General Manager and Chief Financial Officer |
| Day 150, or a broken plan | Write it off. Enter it under every player number the person has had. It stays there until repaid in full. | Chief Financial Officer                                                    |

**8.12** Hosts do not collect. No one may threaten a lawsuit, arrest or the District Attorney. No marker is settled for less than its full amount: that would be a discount this policy does not offer.

**8.13** A player who pays late gets no raise for 12 months, and needs a new approval before the line reopens. A second late marker within 12 months closes the line.

**8.14** **Reviews.** New bank and bureau checks every 12 months, and every 6 months for lines over \$100,000. A line not used for 12 months is closed.

**8.15** **Form RG-7.** When a player signs one, the cage closes the line in the system in the same gaming day and tells the Compliance Officer. The cage checks every open line against the RG-7 and self-exclusion lists before the room opens each day. No host may offer credit to the player or bring in an application. The form cannot be cancelled early.

#### 9. Food and drink

**9.1** **No alcohol in the room when it opens.** The Derrick Room is not a licensed area under our state license (47-618204). No alcohol may be sold, served, carried in or drunk here. Guests finish drinks where they bought them.

**9.2** **On the house.** Soft drinks, coffee, tea and water at all hours, for players and one guest each. For rated players, the Grill menu to 2 a.m., then noodles, congee and sandwiches to 4 a.m. All of it is charged to comps.

**9.3** **Alcohol may start only when** the Department of Alcoholic Beverage Control has approved the room in writing, the approval is on file, and the General Manager has given written notice to the floor. From then on:

- Guests pay menu price. Alcohol is never free and never a comp.

- By the glass only. No bottle is left at a table or side table.

- Last order 12:30 a.m. Every glass is picked up by **1 a.m.** None is served before 4 p.m., when the room opens.

- Only our own servers, with a current certificate on file before their first shift, may serve a player at a table.

- Full-menu food stays available for as long as alcohol is served.

#### 10. Looking after players

**10.1** **Impaired players.** A player who shows signs of intoxication is not dealt to, served alcohol or given credit. The supervisor logs the time and what was done, and calls the Shift Manager. The player may come back when the Shift Manager agrees, on a later gaming day.

**10.2** **Age.** No one under 21 may be in the room. Check ID if in doubt.

**10.3** **Help.** We offer self-exclusion, Form RG-7 (no credit) and Form RG-8 (no marketing). The state helpline, 1-800-GAMBLER, is posted at each table. No one in Player Development may contact a self-excluded player.

**10.4** **Money reporting.** Federal currency reporting, recordkeeping and suspicious activity rules apply to all cash, credit, front money, rebates and payments. If something looks wrong (for example, two players betting opposite sides of the same hands, or a marker drawn and repaid with little play), tell the Compliance Officer, Emily Stephens. Do not tell the player or the host.

#### 11. Board limits and reports

**11.1** These limits come from Board Resolution 2026-31. Only the Board can waive them.

| **Limit**                                                              | **How this policy keeps to it**                                                                                                           |
|------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| No more than 1 chance in 100 of a quarterly table loss over \$650,000  | Schedule A limits; quarterly rebate; no marker discount                                                                                   |
| No more than \$250,000 lost in one round at one table                  | Most at blackjack: \$240,000 (6 spots x \$5,000 x 8). Most at baccarat: \$157,500 (7 x \$10,000, plus 7 Panda 8 bets of \$500 at 25 to 1) |
| No more than 45% of theoretical win returned to players, for each game | Comps 25%. Baccarat rebate expected at about 16%. No blackjack rebate                                                                     |
| No more than \$1,000,000 in credit lines; none over \$250,000          | Sections 8.5 and 8.6                                                                                                                      |

**11.2** **Each gaming day** the cage reports the quarter-to-date table result, after rebates owed, to the Director of Table Games and the Chief Financial Officer. **Each week** Table Games reports comps given and rebates owed, for each game, as a share of theoretical win.

**11.3** **Trigger points**, quarter to date:

| **Table result**  | **Action**                                                                                                   |
|-------------------|--------------------------------------------------------------------------------------------------------------|
| Loss of \$400,000 | General Manager is told the same day and decides whether Schedule B starts                                   |
| Loss of \$650,000 | Schedule B starts the next gaming day for the rest of the quarter. General Manager tells the Board Secretary |

**11.4** **Each quarter** the General Manager reports to the Board on all four limits.

**11.5** **How the 45% is tested.** Rebate terms are set on expected cost. The quarterly report shows expected and actual. Actual rebates run above 16% in quarters when players lose more than usual. Those are the quarters when the room wins more.

#### 12. Records and changes

**12.1** Applications, checks, approvals, markers, ratings, rebate files, comp approvals, dispute slips and logs are kept for five years.

**12.2** No new game, wager, pay, limit or rule is dealt until the Commission has accepted it. The filing must reach the Commission at least 45 days before the first day of play. Changes to the credit or rebate sections are filed before they are used.

#### Approval

I approve this policy for filing with the Temblor Flats Gaming Commission.

[TABLE]

#### Appendix A. Baccarat loss rebate agreement

To be signed before the first hand of the period it covers. One copy to the player, one to the cage.

**1.** The Casino will pay you 10% of your net baccarat loss in the Derrick Room for each rebate period, if that net loss is \$10,000 or more.

**2.** The first period runs from December 4, 2026 to March 31, 2027. After that each calendar quarter is a period. If you sign during a period, only play after you sign counts.

**3.** Your net loss is chips bought plus markers, less chips cashed or turned in, over all your rated baccarat visits in the period. Wins and losses are added together. Blackjack, main-floor play and unrated play do not count.

**4.** If you share a household, bank account or bankroll with another player, or bet together, your results are added together.

**5.** We pay by the 15th of the month after the period ends. The rebate first pays any open marker. Nothing is paid while a marker is past due.

**6.** These terms do not change during a period, and no one at the Casino can offer you others. Either of us may end this agreement at the end of a period.

**7.** If you disagree with a calculation, you may ask the Casino to review it, and you may go to the Temblor Flats Gaming Commission.

[TABLE]

#### Appendix B. Where each Commission requirement is met

| **Regulation**   | **Requirement**                                                    | **Section**                  |
|------------------|--------------------------------------------------------------------|------------------------------|
| 5.02             | Results decided by cards only                                      | 2.1                          |
| 5.03(1)          | Decks, drawing and playing rules, cut card                         | 3.1 to 3.4; 4.1 to 4.6       |
| 5.03(2)          | Wagers, what wins, what it pays                                    | 3.5, 4.4                     |
| 5.03(3)          | House advantage to two decimals, with method                       | 2, House advantage           |
| 5.03(4)          | Minimum, maximum and spots                                         | 2.2                          |
| 5.03(5)          | Who may approve an exception; rules with none                      | 1, 2.3                       |
| 5.03(6)          | Irregular hands, misdeals, disputes, right to go to the Commission | 5                            |
| 5.05             | No wager over 12.00%                                               | 2 (highest: Panda 8, 10.19%) |
| 5.06             | Posting and copies                                                 | 2.5                          |
| 5.07             | No separate terms for one player                                   | 2.3                          |
| 7.02, 7.03, 7.04 | Written credit policy, application, checks, approval               | 8.3 to 8.7                   |
| 7.05, 12.02      | Who may not have credit; Form RG-7                                 | 8.7, 8.15, 10.3              |
| 7.06             | Federal reporting                                                  | 10.4                         |
| 9.01             | Written rebate program, terms before play, payment file            | 6; Appendix A                |
| 9.02             | Written comp schedule; approval over it                            | 7                            |
| 11.01 to 11.03   | Alcohol, age, impaired players                                     | 9, 10.1, 10.2                |
| 12.01            | Responsible gaming tools and helpline                              | 2.5, 10.3                    |

## Memo\_to\_Andrea\_Washington.docx

[Open the file](output/Memo_to_Andrea_Washington.docx) · Word document, 37 KB

#### Derrick Room: what I decided and what it makes

To: Andrea Washington \| From: Table Games, for Christian Hansen \| October 8, 2026

**The room makes about \$627,000 in its first year, not \$1.0 million.** About \$280,000 of that is what these players already make us on the main floor, so the new money is nearer \$345,000. Luck can swing a year by \$850,000 either way. There is about a one in four chance the first year ends below zero.

**The package as asked for loses about \$400,000** and breaks all four Board limits. Bradley's \$1.4 million counts blackjack at a 1.5% house advantage. With the rules the players want it is about 0.44%. He also costs the rebate at 10% of what players should lose. We would pay it on what they do lose.

##### What you get

- **\$10,000 maximum on baccarat.**

- **10% loss rebate on baccarat,** paid each quarter. Paid every trip, it breaks the Board's 45% limit.

- **The blackjack rules:** dealer stands on soft 17, late surrender, resplit aces.

- **Comps at 25%** of true theoretical win, your floor. The hosts' 35% is figured on the old system numbers. Baccarat has no room for more.

- **Credit for four players,** \$405,000 in all, the largest \$200,000.

- **Free soft drinks, coffee and food.**

##### What you don't

- **\$10,000 on blackjack.** It is \$5,000 with six seats. At \$10,000 one round could cost \$560,000, and the Board allows \$250,000. Main-floor rules with three seats would pass, and show \$100,000 more on paper. I chose the rules: they bring twice the trips, and we can raise the maximum later.

- **A blackjack rebate.** It would eat 40% to 80% of what the game earns.

- **Alcohol at opening.** The gift shop is not on our liquor license. Once it is, guests pay, by the glass, until 1 a.m. No bottles.

- **A special deal for 20118.** He gets the same terms as everyone, \$200,000 and 30 days. Without him the room makes about \$380,000, so Bradley should call him this week.

- **Credit for the other six.** The reasons are in the workbook. Emily needs two of these cases today. One player signed a no-credit form in June, and we have written four markers since. Two others share one bank account and bet against each other on the same hands. Please say nothing about that one to them or their host.

##### What I need from you

1.  **Sign the policy by Wednesday, October 14.** The Commission must have it by **Tuesday, October 20** to open December 4. If they send it back, the 45 days start again.

2.  **Give the Board the \$627,000 now.** Tell them the 45% limit is measured on expected cost. In about one quarter in four, actual baccarat rebates and comps will run over it, because players lost more than usual and we won it.

3.  **Have Ruben start the liquor license change,** and stop any plan for bottle service.
