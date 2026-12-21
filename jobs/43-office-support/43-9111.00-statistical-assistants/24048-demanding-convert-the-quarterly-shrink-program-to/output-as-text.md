# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Q2\_2026\_shrink\_note.docx

[Open the file](output/Q2_2026_shrink_note.docx) · Word document, 40 KB

**To:** Marisol Fernandez and Graciela Peters **From:** Inventory Control Statistics **Date:** July 14, 2026

**The converted program gives a Q2 accrual of \$11,521,171 for the chain. That is what the old SAS program would have given from the same files. We recommend not booking it as it stands.** Two sets of Q2 counts came in laid out in a way the program misreads, and the program has some old errors of its own. With those put right the accrual is **\$12,472,677**, which is \$951,506 higher.

Checking this also showed that the Q1 accrual from April, \$9,539,200, was about **\$678,000 too low**. Both differences are over \$250,000, so under section 9 of the methods document (ICS-M-014) both go to the Controller, and Inventory Accounting decides how they are booked.

#### The Q2 number

| **Department**         | **Old program** | **Corrected**  |     | **Region**                                                                                                                                                       | **Old program** | **Corrected**  |
|------------------------|-----------------|----------------|-----|------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|----------------|
| 10 Cigarettes          | 772,755         | 854,332        |     | Region 1                                                                                                                                                         | 2,799,882       | 2,731,522      |
| 12 Other tobacco       | 469,093         | 515,107        |     | Region 2                                                                                                                                                         | 2,987,424       | 2,888,651      |
| 20 Beer                | 926,765         | 1,004,621      |     | Region 3                                                                                                                                                         | 1,137,249       | 1,172,937      |
| 22 Wine and spirits    | 391,925         | 432,395        |     | Region 4                                                                                                                                                         | 2,574,877       | 2,490,650      |
| 30 Packaged drinks     | 1,401,976       | 1,479,730      |     | Region 5                                                                                                                                                         | 1,324,498       | 1,579,021      |
| 32 Candy and snacks    | 1,547,058       | 1,703,113      |     | Region 6                                                                                                                                                         | 697,241         | 1,609,896      |
| 34 Dairy and grocery   | 604,977         | 645,207        |     | **Chain**                                                                                                                                                        | **11,521,171**  | **12,472,677** |
| 40 General merch       | 837,551         | 926,250        |     | “Old program” is what is in the four Q2 files. “Corrected” is our own calculation, with the fixes listed below. It is not in the files. All amounts are dollars. |                 |                |
| 42 Health and beauty   | 502,445         | 527,909        |     |                                                                                                                                                                  |                 |                |
| 50 Fountain and coffee | 1,151,281       | 1,306,472      |     |                                                                                                                                                                  |                 |                |
| 52 Prepared food       | 2,657,317       | 2,873,773      |     |                                                                                                                                                                  |                 |                |
| 60 Nicotine pouches    | 258,028         | 203,768        |     |                                                                                                                                                                  |                 |                |
| **Chain**              | **11,521,171**  | **12,472,677** |     |                                                                                                                                                                  |                 |                |
| High figure            | 12,663,664      | 13,719,649     |     |                                                                                                                                                                  |                 |                |

**Why it is well above April.** Marisol, you penciled in something close to April plus a bit for Halvorsen. Even the old-program figure is \$1.98 million above April. About \$1.6 million of that is higher second-quarter sales at the existing stores we did not count. The Halvorsen stores add about \$229,000, because only their sales since May 11 are in the file.

#### What is wrong with \$11,521,171

| **Cause**                                                                                                                                                                                                                                                 | **Dollars**    |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|
| **Old program, files as received**                                                                                                                                                                                                                        | **11,521,171** |
| **Midland’s counts, 14 Illinois stores.** Midland sent whole dollars with no cents. The program takes a number with no decimal point as cents, so \$2,601 was read as \$26.01 and these stores show almost no shrink.                                     | +783,410       |
| **Hand-typed counts, 7 Missouri stores (June 9–10).** The typed lines end a few spaces short of the standard layout. The program treats the physical count as blank and the shrink as zero.                                                               | +340,137       |
| **Same program, with those two sets of counts in the standard layout**                                                                                                                                                                                    | **12,644,718** |
| **Halvorsen stores treated as new.** They have no opening date on the store master, so the program puts all 72 with the new stores. The written method says acquired stores are never new. New stores run high on shrink, so this overstates the accrual. | –96,645        |
| **Nicotine pouches (dept 60).** It has no history yet. The program fills the gap with Prepared food’s rates, about 5%, against 0.9% for pouches.                                                                                                          | –17,534        |
| **Voided tags.** In 10 store-departments a void on the last tag drops the whole department. In 11, a void on the first tag adds in the department before it.                                                                                              | –66,432        |
| **Earlier quarters’ rates.** These feed the blend and are a little low, for the reason given under April. This assumes 2025 was run the same way.                                                                                                         | +8,570         |
| **Corrected accrual**                                                                                                                                                                                                                                     | **12,472,677** |

Each amount assumes the corrections above it have been made. One more error moves money only between regions: ten Nebraska stores counted before the June 1 move were mostly left in Region 3 instead of Region 4. The corrected region split fixes it.

#### April was too low

The first quarter had 90 days, or 12.86 weeks. The program drops the fraction and uses 12, which makes every rate 6.7% too low. Done the way the method is written, April would have been **\$10,217,582**, or **\$678,382** more. Q2 has 91 days, exactly 13 weeks, so its own counts are not affected. Any earlier first quarter run with this program would have the same problem, and third and fourth quarters would be about 1% low.

#### How we know the new program matches the old one

- **April matches.** Run on the Q1 files, the new program gives \$9,539,200. Every figure in April’s stratum, department and region tables and its 60 printed detail lines agrees to the last digit, as do the rates and margins of error on the statistical pages. That is over 1,000 printed values with no differences.

- **A second calculation agrees.** We worked out both quarters again with separately written code. Every department and region accrual came out the same.

- **What April cannot prove.** The Q2 problems above did not come up in the Q1 files. There we followed SAS’s published rules, but there is no SAS run of Q2 to compare with. If the auditors want that proof, one Q2 run on any licensed copy of SAS would give it.

#### To settle before booking on Monday, July 20

- **Marisol:** take both differences to the Controller and decide which Q2 figure to book and what to do about April. We suggest \$12,472,677 for Q2. It corrects errors against the written method, so it is not a method change.

- **Graciela:** confirm the errors above and say whether the program should be changed. We left them in because the job was to match SAS. Also decide which Q2 rates go into the rate history, since they feed the next four quarters.

- **Reggie Pierce (Field Inventory Control):** confirm with Midland that their figures are whole dollars, and reissue both sets of counts in the standard layout. We are fairly sure: read as dollars, those stores hold 4.4 weeks of sales, the same as the rest.

- **Before Q3:** the Halvorsen stores need original opening dates and a last-count date on the store master. Without them the program will throw out their first counts.

## shrink\_dept\_2026Q1.csv

[Open the file](output/shrink_dept_2026Q1.csv) · CSV table, 1 KB

| dept | n | rate | stderr | lowercl | uppercl | prior | z | brate | usales | accr | accrhi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 216 | 0.00529 | 0.000271 | 0.00476 | 0.00582 | 0.00522 | 1 | 0.00529 | 129065883 | 682759 | 740580 |
| 12 | 216 | 0.01692 | 0.001001 | 0.01495 | 0.0189 | 0.01839 | 1 | 0.01692 | 39485780 | 668099 | 733401 |
| 20 | 216 | 0.0096 | 0.000506 | 0.0086 | 0.0106 | 0.01016 | 1 | 0.0096 | 68396088 | 656602 | 713756 |
| 22 | 188 | 0.01395 | 0.000836 | 0.0123 | 0.01559 | 0.01432 | 1 | 0.01395 | 22171766 | 309296 | 339919 |
| 30 | 216 | 0.01322 | 0.00074 | 0.01176 | 0.01468 | 0.01356 | 1 | 0.01322 | 90734056 | 1199504 | 1310379 |
| 32 | 216 | 0.02244 | 0.001391 | 0.01969 | 0.02518 | 0.02391 | 0.9808 | 0.02247 | 54167101 | 1217135 | 1339208 |
| 34 | 216 | 0.01886 | 0.000988 | 0.01691 | 0.0208 | 0.01994 | 1 | 0.01886 | 25856588 | 487655 | 529865 |
| 40 | 216 | 0.03539 | 0.00216 | 0.03113 | 0.03964 | 0.03435 | 0.9959 | 0.03539 | 20918568 | 740308 | 814657 |
| 42 | 207 | 0.04466 | 0.002404 | 0.03992 | 0.0494 | 0.04831 | 1 | 0.04466 | 9863402 | 440500 | 479678 |
| 50 | 216 | 0.02736 | 0.001649 | 0.02411 | 0.03062 | 0.0274 | 1 | 0.02736 | 31888237 | 872462 | 959356 |
| 52 | 179 | 0.05252 | 0.003237 | 0.04614 | 0.0589 | 0.05257 | 0.9864 | 0.05252 | 43124147 | 2264880 | 2492342 |
| 99 | 2302 | 0.01789 | 0.000715 | 0.01648 | 0.0193 |   |   |   | 535671616 | 9539200 | 10453141 |

## shrink\_dept\_2026Q2.csv

[Open the file](output/shrink_dept_2026Q2.csv) · CSV table, 1 KB

| dept | n | rate | stderr | lowercl | uppercl | prior | z | brate | usales | accr | accrhi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 213 | 0.0052 | 0.000363 | 0.00448 | 0.00591 | 0.0053 | 0.8703 | 0.00521 | 148321567 | 772755 | 850217 |
| 12 | 211 | 0.01487 | 0.000997 | 0.01291 | 0.01684 | 0.0183 | 0.9066 | 0.01519 | 30881718 | 469093 | 515214 |
| 20 | 214 | 0.00986 | 0.000642 | 0.00859 | 0.01112 | 0.01011 | 0.9338 | 0.00988 | 93802154 | 926765 | 1019656 |
| 22 | 177 | 0.01471 | 0.001284 | 0.01218 | 0.01724 | 0.01475 | 0.6964 | 0.01472 | 26625315 | 391925 | 431261 |
| 30 | 212 | 0.01141 | 0.000811 | 0.00981 | 0.01301 | 0.01356 | 0.8551 | 0.01172 | 119622487 | 1401976 | 1539057 |
| 32 | 214 | 0.02409 | 0.001504 | 0.02113 | 0.02705 | 0.02391 | 0.9739 | 0.02409 | 64219933 | 1547058 | 1702436 |
| 34 | 213 | 0.01973 | 0.00141 | 0.01695 | 0.02251 | 0.01953 | 0.8508 | 0.0197 | 30709515 | 604977 | 665830 |
| 40 | 213 | 0.03357 | 0.002275 | 0.02909 | 0.03806 | 0.03493 | 0.897 | 0.03371 | 24845762 | 837551 | 921320 |
| 42 | 200 | 0.04181 | 0.002959 | 0.03597 | 0.04764 | 0.04752 | 0.8589 | 0.04262 | 11788944 | 502445 | 551948 |
| 50 | 214 | 0.03055 | 0.001901 | 0.0268 | 0.0343 | 0.02781 | 0.9767 | 0.03049 | 37759298 | 1151281 | 1267136 |
| 52 | 172 | 0.05084 | 0.003534 | 0.04387 | 0.05781 | 0.05264 | 0.8744 | 0.05107 | 52032831 | 2657317 | 2923000 |
| 60 | 214 | 0.0078 | 0.00051 | 0.00679 | 0.0088 | 0.05194 | 0.93 | 0.01089 | 23693999 | 258028 | 276589 |
| 99 | 2467 | 0.01701 | 0.000849 | 0.01534 | 0.01868 |   |   |   | 664303523 | 11521171 | 12663664 |

## shrink\_detail\_2026Q1.csv

[Open the file](output/shrink_detail_2026Q1.csv) · CSV table, 142 KB

| store | dept | state | region | strat | wt | ntag | tbook | tshr | wksince | cvsales | pct | capped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 00108 | 10 | IL | R6 | LOW | 8.5 | 2 | 15067.53 | 478.27 | 16 | 56856 | 0.00841 | 0 |
| 00108 | 12 | IL | R6 | LOW | 8.5 | 5 | 2544.27 | 81.06 | 16 | 13625.33 | 0.00595 | 0 |
| 00108 | 20 | IL | R6 | LOW | 8.5 | 6 | 6610.68 | 405.2 | 16 | 32325.33 | 0.01254 | 0 |
| 00108 | 22 | IL | R6 | LOW | 8.5 | 3 | 4214.08 | 96.02 | 16 | 14213.33 | 0.00676 | 0 |
| 00108 | 30 | IL | R6 | LOW | 8.5 | 5 | 11006.92 | 170.97 | 16 | 46292 | 0.00369 | 0 |
| 00108 | 32 | IL | R6 | LOW | 8.5 | 5 | 8378.48 | 960.78 | 16 | 31204 | 0.03079 | 0 |
| 00108 | 34 | IL | R6 | LOW | 8.5 | 3 | 2979.46 | 192 | 16 | 14389.33 | 0.01334 | 0 |
| 00108 | 40 | IL | R6 | LOW | 8.5 | 4 | 3563.09 | 491.64 | 16 | 11657.33 | 0.04217 | 0 |
| 00108 | 42 | IL | R6 | LOW | 8.5 | 3 | 903.46 | 392.81 | 16 | 4513.33 | 0.08703 | 0 |
| 00108 | 50 | IL | R6 | LOW | 8.5 | 3 | 3950.55 | 723.95 | 16 | 16040 | 0.04513 | 0 |
| 00112 | 10 | MO | R5 | LOW | 8.5 | 3 | 9823.38 | 533.19 | 26 | 73525.83 | 0.00725 | 0 |
| 00112 | 12 | MO | R5 | LOW | 8.5 | 5 | 8061.54 | 147.25 | 26 | 43567.33 | 0.00338 | 0 |
| 00112 | 20 | MO | R5 | LOW | 8.5 | 2 | 10340.79 | 204.64 | 26 | 55289 | 0.0037 | 0 |
| 00112 | 22 | MO | R5 | LOW | 8.5 | 6 | 2431.22 | 79.94 | 26 | 16542.5 | 0.00483 | 0 |
| 00112 | 30 | MO | R5 | LOW | 8.5 | 2 | 11799.17 | 507.18 | 26 | 66939.17 | 0.00758 | 0 |
| 00112 | 32 | MO | R5 | LOW | 8.5 | 2 | 10075.67 | 751.49 | 26 | 62844.17 | 0.01196 | 0 |
| 00112 | 34 | MO | R5 | LOW | 8.5 | 2 | 3442.48 | 251.68 | 26 | 18286.67 | 0.01376 | 0 |
| 00112 | 40 | MO | R5 | LOW | 8.5 | 3 | 3791.56 | 173.47 | 26 | 19337.5 | 0.00897 | 0 |
| 00112 | 42 | MO | R5 | LOW | 8.5 | 2 | 1389.85 | 225.99 | 26 | 8523.67 | 0.02651 | 0 |
| 00112 | 50 | MO | R5 | LOW | 8.5 | 3 | 3750.85 | 53.27 | 26 | 26067.17 | 0.00204 | 0 |
| 00112 | 52 | MO | R5 | LOW | 8.5 | 2 | 7524.29 | 2124.97 | 26 | 43036.5 | 0.04938 | 0 |
| 00116 | 10 | SD | R3 | MID | 13.1951 | 5 | 15616.4 | 605.72 | 11 | 47278 | 0.01281 | 0 |
| 00116 | 12 | SD | R3 | MID | 13.1951 | 6 | 7695.65 | 957.42 | 11 | 19657 | 0.04871 | 0 |
| 00116 | 20 | SD | R3 | MID | 13.1951 | 3 | 12749.26 | 507.11 | 11 | 32048.5 | 0.01582 | 0 |
| 00116 | 22 | SD | R3 | MID | 13.1951 | 6 | 2937.28 | 791.78 | 11 | 9259.25 | 0.08551 | 1 |
| 00116 | 30 | SD | R3 | MID | 13.1951 | 3 | 11631.53 | 143.93 | 11 | 39446.92 | 0.00365 | 0 |
| 00116 | 32 | SD | R3 | MID | 13.1951 | 2 | 8387.42 | 618.66 | 11 | 27646.67 | 0.02238 | 0 |
| 00116 | 34 | SD | R3 | MID | 13.1951 | 4 | 3520.19 | 302.01 | 11 | 10315.25 | 0.02928 | 0 |
| 00116 | 40 | SD | R3 | MID | 13.1951 | 5 | 2698.08 | 587.15 | 11 | 7837.5 | 0.07492 | 0 |
| 00116 | 42 | SD | R3 | MID | 13.1951 | 3 | 2045.15 | 106.87 | 11 | 5135.17 | 0.02081 | 0 |
| 00116 | 50 | SD | R3 | MID | 13.1951 | 5 | 3923.96 | 446.57 | 11 | 13670.25 | 0.03267 | 0 |
| 00116 | 52 | SD | R3 | MID | 13.1951 | 2 | 10697.16 | 2156.53 | 11 | 28160.92 | 0.07658 | 0 |
| 00124 | 10 | IA | R1 | LOW | 8.5 | 2 | 13423.27 | 527.85 | 28 | 103919.67 | 0.00508 | 0 |
| 00124 | 12 | IA | R1 | LOW | 8.5 | 3 | 4164.65 | 975.64 | 28 | 37328.67 | 0.02614 | 0 |
| 00124 | 20 | IA | R1 | LOW | 8.5 | 4 | 7840.17 | 1448.27 | 28 | 69790 | 0.02075 | 0 |
| 00124 | 22 | IA | R1 | LOW | 8.5 | 6 | 4993.75 | 740.09 | 28 | 27883.33 | 0.02654 | 0 |
| 00124 | 30 | IA | R1 | LOW | 8.5 | 5 | 10385.74 | -992.92 | 28 | 78465.33 | -0.01265 | -1 |
| 00124 | 32 | IA | R1 | LOW | 8.5 | 2 | 5875.13 | 2554.4 | 28 | 46937.33 | 0.05442 | 0 |
| 00124 | 34 | IA | R1 | LOW | 8.5 | 3 | 4232.46 | 1202.34 | 28 | 24462.67 | 0.04915 | 0 |
| 00124 | 40 | IA | R1 | LOW | 8.5 | 2 | 3527.76 | 722.71 | 28 | 21534.33 | 0.03356 | 0 |
| 00124 | 42 | IA | R1 | LOW | 8.5 | 2 | 1269.15 | 460.68 | 28 | 8785 | 0.05244 | 0 |
| 00124 | 50 | IA | R1 | LOW | 8.5 | 3 | 4926.72 | 1610.16 | 28 | 27423.67 | 0.05871 | 0 |
| 00124 | 52 | IA | R1 | LOW | 8.5 | 6 | 9136.73 | 3972.49 | 28 | 38322.67 | 0.10366 | 0 |
| 00139 | 10 | WI | R2 | LOW | 8.5 | 2 | 12366.11 | 810.74 | 19 | 78354.42 | 0.01035 | 0 |
| 00139 | 12 | WI | R2 | LOW | 8.5 | 2 | 3158.63 | 139.46 | 19 | 16564.83 | 0.00842 | 0 |
| 00139 | 20 | WI | R2 | LOW | 8.5 | 3 | 8200.32 | 672.6 | 19 | 38864.5 | 0.01731 | 0 |
| 00139 | 22 | WI | R2 | LOW | 8.5 | 2 | 2827.16 | 286.19 | 19 | 15561 | 0.01839 | 0 |
| 00139 | 30 | WI | R2 | LOW | 8.5 | 4 | 15331 | 2099.84 | 19 | 57843.92 | 0.0363 | 0 |
| 00139 | 32 | WI | R2 | LOW | 8.5 | 2 | 5397.05 | 884.58 | 19 | 25596.17 | 0.03456 | 0 |
| 00139 | 34 | WI | R2 | LOW | 8.5 | 2 | 1779.01 | 317.05 | 19 | 10741.33 | 0.02952 | 0 |
| 00139 | 40 | WI | R2 | LOW | 8.5 | 6 | 2435.77 | 823.66 | 19 | 11160.92 | 0.0738 | 0 |
| 00139 | 42 | WI | R2 | LOW | 8.5 | 3 | 3157.97 | 1373.03 | 19 | 6809.92 | 0.20162 | 1 |
| 00139 | 50 | WI | R2 | LOW | 8.5 | 4 | 4594.45 | 589.47 | 19 | 18395.17 | 0.03204 | 0 |
| 00139 | 52 | WI | R2 | LOW | 8.5 | 4 | 7543.95 | 3279.98 | 19 | 29940.83 | 0.10955 | 0 |
| 00146 | 10 | KS | R4 | HIG | 7.8 | 2 | 28777.27 | 840.4 | 19 | 120567.67 | 0.00697 | 0 |
| 00146 | 12 | KS | R4 | HIG | 7.8 | 2 | 10128.7 | 340.49 | 19 | 42395.33 | 0.00803 | 0 |
| 00146 | 20 | KS | R4 | HIG | 7.8 | 4 | 17520.6 | 1210.97 | 19 | 83873.92 | 0.01444 | 0 |
| 00146 | 22 | KS | R4 | HIG | 7.8 | 6 | 4983.47 | 342.26 | 19 | 25490.08 | 0.01343 | 0 |
| 00146 | 30 | KS | R4 | HIG | 7.8 | 2 | 23750.24 | 1017.45 | 19 | 91092.33 | 0.01117 | 0 |

… (2,243 more rows in the original file)

## shrink\_detail\_2026Q2.csv

[Open the file](output/shrink_detail_2026Q2.csv) · CSV table, 153 KB

| store | dept | state | region | strat | wt | ntag | tbook | tshr | wksince | cvsales | pct | capped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 00126 | 10 | MN | R2 | HIG | 8.9592 | 3 | 44458.66 | 404.46 | 19 | 161577.46 | 0.0025 | 0 |
| 00126 | 12 | MN | R2 | HIG | 8.9592 | 5 | 7676.51 | 214.65 | 19 | 29119.69 | 0.00737 | 0 |
| 00126 | 20 | MN | R2 | HIG | 8.9592 | 2 | 18798.98 | 206.52 | 19 | 89340.92 | 0.00231 | 0 |
| 00126 | 22 | MN | R2 | HIG | 8.9592 | 5 | 9128.93 | 141.33 | 19 | 36013.77 | 0.00392 | 0 |
| 00126 | 30 | MN | R2 | HIG | 8.9592 | 4 | 21527.71 | 552.87 | 19 | 123109.77 | 0.00449 | 0 |
| 00126 | 32 | MN | R2 | HIG | 8.9592 | 5 | 20838.76 | 948.26 | 19 | 87243.62 | 0.01087 | 0 |
| 00126 | 34 | MN | R2 | HIG | 8.9592 | 3 | 12337.53 | 343.44 | 19 | 44104.85 | 0.00779 | 0 |
| 00126 | 40 | MN | R2 | HIG | 8.9592 | 3 | 4468.24 | 350.2 | 19 | 21171.85 | 0.01654 | 0 |
| 00126 | 42 | MN | R2 | HIG | 8.9592 | 2 | 3600.45 | 235.57 | 19 | 18449 | 0.01277 | 0 |
| 00126 | 50 | MN | R2 | HIG | 8.9592 | 5 | 11624.62 | 268.12 | 19 | 48777.38 | 0.0055 | 0 |
| 00126 | 52 | MN | R2 | HIG | 8.9592 | 3 | 15052.97 | 2279.28 | 19 | 65519.31 | 0.03479 | 0 |
| 00126 | 60 | MN | R2 | HIG | 8.9592 | 2 | 8611.72 | 143.36 | 19 | 32639.08 | 0.00439 | 0 |
| 00133 | 10 | WI | R2 | LOW | 8.3684 | 3 | 9806.13 | 719.48 | 29 | 73874.15 | 0.00974 | 0 |
| 00133 | 12 | WI | R2 | LOW | 8.3684 | 5 | 2090.72 | 177.33 | 29 | 12483.38 | 0.01421 | 0 |
| 00133 | 20 | WI | R2 | LOW | 8.3684 | 4 | 4153.22 | 451.62 | 29 | 32207.85 | 0.01402 | 0 |
| 00133 | 22 | WI | R2 | LOW | 8.3684 | 3 | 1541.53 | 42.88 | 29 | 10071.92 | 0.00426 | 0 |
| 00133 | 30 | WI | R2 | LOW | 8.3684 | 6 | 8118.62 | 665.71 | 29 | 51403.62 | 0.01295 | 0 |
| 00133 | 32 | WI | R2 | LOW | 8.3684 | 2 | 3488.31 | 306.47 | 29 | 22441.54 | 0.01366 | 0 |
| 00133 | 34 | WI | R2 | LOW | 8.3684 | 6 | 2018.2 | 548.35 | 29 | 13676.85 | 0.04009 | 0 |
| 00133 | 40 | WI | R2 | LOW | 8.3684 | 6 | 1636.04 | 583.25 | 29 | 11785.15 | 0.04949 | 0 |
| 00133 | 42 | WI | R2 | LOW | 8.3684 | 2 | 830.43 | 361.06 | 29 | 5001.38 | 0.07219 | 0 |
| 00133 | 50 | WI | R2 | LOW | 8.3684 | 2 | 2293.17 | 997.03 | 29 | 15468.15 | 0.06446 | 0 |
| 00133 | 52 | WI | R2 | LOW | 8.3684 | 3 | 4289.85 | 1170.32 | 29 | 25002.46 | 0.04681 | 0 |
| 00133 | 60 | WI | R2 | LOW | 8.3684 | 4 | 1627.2 | 63.65 | 29 | 10232.54 | 0.00622 | 0 |
| 00138 | 10 | OK | R4 | MID | 12.75 | 6 | 15336.84 | 311.85 | 12 | 47250.46 | 0.0066 | 0 |
| 00138 | 12 | OK | R4 | MID | 12.75 | 3 | 4170.19 | 121.44 | 12 | 10171.38 | 0.01194 | 0 |
| 00138 | 20 | OK | R4 | MID | 12.75 | 4 | 8240.12 | 536.92 | 12 | 30343.38 | 0.01769 | 0 |
| 00138 | 22 | OK | R4 | MID | 12.75 | 5 | 3641.54 | 137.43 | 12 | 11812.62 | 0.01163 | 0 |
| 00138 | 30 | OK | R4 | MID | 12.75 | 2 | 13023.03 | 461.03 | 12 | 43582.15 | 0.01058 | 0 |
| 00138 | 32 | OK | R4 | MID | 12.75 | 3 | 7759.67 | 351.91 | 12 | 22006.15 | 0.01599 | 0 |
| 00138 | 34 | OK | R4 | MID | 12.75 | 2 | 3854.89 | 340.51 | 12 | 11536.62 | 0.02952 | 0 |
| 00138 | 42 | OK | R4 | MID | 12.75 | 2 | 2840.34 | 209.22 | 12 | 6378.46 | 0.0328 | 0 |
| 00138 | 50 | OK | R4 | MID | 12.75 | 6 | 3978.41 | 246.01 | 12 | 11589.23 | 0.02123 | 0 |
| 00138 | 60 | OK | R4 | MID | 12.75 | 3 | 3003.28 | 5.73 | 12 | 6929.54 | 0.00083 | 0 |
| 00144 | 10 | MN | R2 | MID | 12.75 | 3 | 14749.11 | 183.87 | 13 | 40597 | 0.00453 | 0 |
| 00144 | 12 | MN | R2 | MID | 12.75 | 2 | 5606.08 | 229.56 | 13 | 13763 | 0.01668 | 0 |
| 00144 | 20 | MN | R2 | MID | 12.75 | 5 | 9223.07 | 430.87 | 13 | 36334 | 0.01186 | 0 |
| 00144 | 22 | MN | R2 | MID | 12.75 | 5 | 4928.13 | 233 | 13 | 13862 | 0.01681 | 0 |
| 00144 | 30 | MN | R2 | MID | 12.75 | 6 | 16406.78 | 258.05 | 13 | 58299 | 0.00443 | 0 |
| 00144 | 32 | MN | R2 | MID | 12.75 | 6 | 7011.65 | 593.33 | 13 | 23367 | 0.02539 | 0 |
| 00144 | 34 | MN | R2 | MID | 12.75 | 6 | 4250.8 | 92.18 | 13 | 10410 | 0.00885 | 0 |
| 00144 | 40 | MN | R2 | MID | 12.75 | 4 | 4256.79 | 322.49 | 13 | 11783 | 0.02737 | 0 |
| 00144 | 42 | MN | R2 | MID | 12.75 | 3 | 1643.82 | 147.5 | 13 | 4925 | 0.02995 | 0 |
| 00144 | 50 | MN | R2 | MID | 12.75 | 2 | 4596.09 | 63.86 | 13 | 14160 | 0.00451 | 0 |
| 00144 | 52 | MN | R2 | MID | 12.75 | 5 | 7430.65 | 1325.67 | 13 | 20321 | 0.06524 | 0 |
| 00144 | 60 | MN | R2 | MID | 12.75 | 4 | 3060.39 | 30.68 | 13 | 10965 | 0.0028 | 0 |
| 00156 | 10 | AR | R5 | HIG | 8.9592 | 5 | 48982.54 | 1056.77 | 15 | 137010 | 0.00771 | 0 |
| 00156 | 12 | AR | R5 | HIG | 8.9592 | 2 | 6616.96 | 259.62 | 15 | 26271.92 | 0.00988 | 0 |
| 00156 | 20 | AR | R5 | HIG | 8.9592 | 5 | 27521.97 | 598.18 | 15 | 86058.46 | 0.00695 | 0 |
| 00156 | 22 | AR | R5 | HIG | 8.9592 | 10 | 33762.35 | 844.57 | 15 | 23198.08 | 0.03641 | 0 |
| 00156 | 30 | AR | R5 | HIG | 8.9592 | 2 | 26689.47 | 584.06 | 15 | 81664.62 | 0.00715 | 0 |
| 00156 | 32 | AR | R5 | HIG | 8.9592 | 3 | 13407.07 | 1199.33 | 15 | 45435 | 0.0264 | 0 |
| 00156 | 34 | AR | R5 | HIG | 8.9592 | 2 | 6202.65 | 372.63 | 15 | 18521.54 | 0.02012 | 0 |
| 00156 | 40 | AR | R5 | HIG | 8.9592 | 3 | 6672.38 | 696.6 | 15 | 18880.38 | 0.0369 | 0 |
| 00156 | 42 | AR | R5 | HIG | 8.9592 | 4 | 3300.22 | 510.35 | 15 | 9537.69 | 0.05351 | 0 |
| 00156 | 50 | AR | R5 | HIG | 8.9592 | 4 | 7920.75 | 653.32 | 15 | 25436.54 | 0.02568 | 0 |
| 00156 | 52 | AR | R5 | HIG | 8.9592 | 3 | 12886.29 | 5602.74 | 15 | 45192.69 | 0.12397 | 0 |
| 00156 | 60 | AR | R5 | HIG | 8.9592 | 3 | 4881.63 | 240.37 | 15 | 18414.23 | 0.01305 | 0 |
| 00157 | 10 | OK | R4 | HIG | 8.9592 | 4 | 32183.82 | 819.64 | 15 | 107433.46 | 0.00763 | 0 |

… (2,408 more rows in the original file)

## shrink\_region\_2026Q1.csv

[Open the file](output/shrink_region_2026Q1.csv) · CSV table, 1 KB

| region | n | rate | stderr | lowercl | uppercl | usales | alloc |
|---|---|---|---|---|---|---|---|
| R1 | 480 | 0.01916 | 0.001663 | 0.01588 | 0.02244 | 107015119 | 2000024 |
| R2 | 472 | 0.0167 | 0.001847 | 0.01306 | 0.02034 | 103345721 | 1683380 |
| R3 | 421 | 0.01608 | 0.001466 | 0.01319 | 0.01897 | 87317826 | 1369993 |
| R4 | 247 | 0.02268 | 0.002618 | 0.01751 | 0.02784 | 85482663 | 1890975 |
| R5 | 425 | 0.0144 | 0.001329 | 0.01178 | 0.01702 | 83290212 | 1169899 |
| R6 | 257 | 0.0211 | 0.001887 | 0.01738 | 0.02482 | 69220075 | 1424929 |

## shrink\_region\_2026Q2.csv

[Open the file](output/shrink_region_2026Q2.csv) · CSV table, 1 KB

| region | n | rate | stderr | lowercl | uppercl | usales | alloc |
|---|---|---|---|---|---|---|---|
| R1 | 466 | 0.02008 | 0.001833 | 0.01647 | 0.02369 | 134548309 | 2799882 |
| R2 | 530 | 0.0217 | 0.001948 | 0.01786 | 0.02554 | 132838944 | 2987424 |
| R3 | 238 | 0.02131 | 0.002514 | 0.01636 | 0.02627 | 51483372 | 1137249 |
| R4 | 584 | 0.01569 | 0.001133 | 0.01346 | 0.01793 | 158317059 | 2574877 |
| R5 | 344 | 0.01235 | 0.0021 | 0.00821 | 0.01649 | 103469097 | 1324498 |
| R6 | 305 | 0.00804 | 0.002406 | 0.0033 | 0.01279 | 83646742 | 697241 |

## shrink\_strata\_2026Q1.csv

[Open the file](output/shrink_strata_2026Q1.csv) · CSV table, 1 KB

| strat | \_total\_ | nstores | wt | ntag | tshr | cvsales |
|---|---|---|---|---|---|---|
| HIG | 390 | 50 | 7.8 | 2141 | 638240.89 | 40141025.33 |
| LOW | 493 | 58 | 8.5 | 2340 | 419108.5 | 17622360.5 |
| MID | 1082 | 82 | 13.1951 | 3394 | 619695.94 | 39069842.5 |
| NEW | 118 | 26 | 4.5385 | 1087 | 529847.62 | 12419424.17 |

## shrink\_strata\_2026Q2.csv

[Open the file](output/shrink_strata_2026Q2.csv) · CSV table, 1 KB

| strat | \_total\_ | nstores | wt | ntag | tshr | cvsales |
|---|---|---|---|---|---|---|
| HIG | 439 | 49 | 8.9592 | 2170 | 724454.61 | 41867584 |
| LOW | 477 | 57 | 8.3684 | 2549 | 237943.79 | 17638315.15 |
| MID | 1071 | 84 | 12.75 | 3737 | 788729.37 | 42305229.23 |
| NEW | 171 | 24 | 7.125 | 1076 | 293124.08 | 12607894.62 |

## shrinkq.py

[Open the file](output/shrinkq.py) · Python code, 23 KB

```
#!/usr/bin/env python3
"""
shrinkq.py    Quarterly shrink estimate and inventory accrual

    python shrinkq.py 2026Q2

A straight conversion of SHRINKQ.SAS and SHRINKQ_MACROS.SAS (L. Dubois,
03/2009, last changed 03/2026).  It is meant to give the number SAS would
have given, including where the SAS program departs from the written method
(ICS-M-014).  Those places are marked  AS SAS  below.  Do not "fix" one here
without a decision from Statistical Review: it changes the accrual.

IN   counts_<qtr>.dat         shelf counts, one line per tag
     storemst_<qtr>.csv       store master as of quarter end
     deptsales_<year>.csv     quarterly retail sales, store x dept (SAS had
                              2026 typed in; here it follows the quarter)
     ratehist.csv             department rates from earlier quarters
OUT  shrink_detail_<qtr>.csv  one line per counted store x dept
     shrink_strata_<qtr>.csv  frame, sample and weight by stratum
     shrink_dept_<qtr>.csv    rates and accrual by department (99 = all)
     shrink_region_<qtr>.csv  rates and accrual by region

BEFORE EACH RUN: last quarter's department rates (the "rate" column of
shrink_dept, not "brate") have to be in ratehist.csv.  As before, somebody
adds them by hand after sign-off.

Lines on the screen that start with CHECK are things SAS let through without
stopping.  They do not change the numbers.  Read them before the accrual goes
to Inventory Accounting.

Needs Python 3.11 with pandas, numpy and scipy.
"""
import argparse
import calendar
import datetime as dt
import math
import os
import re
import sys

import numpy as np
import pandas as pd
from scipy import stats

# ----------------------------------------------------------------- SETTINGS
# A relative folder is taken from the folder the job is started in, so for a
# scheduled job put full paths here, or give --in and --out on the command.
IN_DIR = "inputs"
OUT_DIR = "output"
HIST_DIR = None            # folder holding ratehist.csv; None = same as IN_DIR
# --------------------------------------------------------------------------

NEWMO = 18                 # a store is NEW until its 18th month
YEARCUTOFF = 1930          # two-digit years are 1930-2029, as in the SAS options
NAN = float("nan")

checks = []


def check(msg):
    """Keep a warning for the end of the run."""
    checks.append(msg)


# ==========================================================================
# SAS functions and informats that pandas does not match out of the box
# ==========================================================================
def sas_round(x, places=0):
    """ROUND(x, 10**-places).  Halves go away from zero, and a value that is a
    half except for floating-point dust counts as a half.  (Python's own
    round() sends halves to the even digit.)"""
    if x is None or math.isnan(x):
        return NAN
    scale = 10 ** places
    y = abs(x) * scale
    r = math.floor(y + 0.5 + max(y, 1.0) * 1e-14) / scale
    return -r if x < 0 and r != 0 else r


def rounded(s, places):
    return s.map(lambda v: sas_round(v, places))


def best12(x):
    """The BEST12. format, which is what PROC EXPORT writes numbers with.
    A missing number is an empty field."""
    if isinstance(x, str):
        return x
    if x is None or math.isnan(x):
        return ""
    if x == int(x) and abs(x) < 1e11:
        return str(int(x))
    for digits in range(12, 0, -1):
        s = format(x, ".%dg" % digits)
        if "e" in s:
            s = format(float(s), ".15f").rstrip("0").rstrip(".")
        if len(s) <= 12:
            return s
    return format(x, ".5e")


def mmddyy8(s):
    """MMDDYY8. informat.  Blank or impossible date = missing (None)."""
    m = re.fullmatch(r"(\d\d?)/(\d\d?)/(\d\d|\d{4})", s.strip()[:8])
    if not m:
        return None
    mo, dy, yr = (int(g) for g in m.groups())
    if yr < 100:
        yr += YEARCUTOFF // 100 * 100
        if yr < YEARCUTOFF:
            yr += 100
    try:
        return dt.date(yr, mo, dy)
    except ValueError:
        return None


def num(s):
    """Plain numeric informat: blank or unreadable = missing."""
    try:
        return float(s)
    except ValueError:
        return NAN


def num_10_2(line, start, width=10):
    """The 10.2 informat under INFILE MISSOVER, for columns start..start+9.

    AS SAS, twice over:
      * a number with no decimal point is divided by 100;
      * if the line stops before the last column of the field, the whole value
        is missing, even when the digits are there."""
    if len(line) < start - 1 + width:
        return NAN
    txt = line[start - 1:start - 1 + width].strip()
    v = num(txt)
    return v if "." in txt else v / 100


def intck_month(a, b):
    """INTCK('month',a,b): month boundaries crossed."""
    return (b.year - a.year) * 12 + b.month - a.month


def intck_week(a, b):
    """INTCK('week',a,b): Sundays passed.  Missing if either date is."""
    if a is None or b is None:
        return NAN
    return b.toordinal() // 7 - a.toordinal() // 7    # ordinal 7, 14.. = Sunday


def pctl5(values, p):
    """Percentile by PROC MEANS default definition 5: with n values sorted,
    take n*p/100; a whole number averages that value and the next, otherwise
    take the next one up."""
    v = sorted(values)
    whole, part = divmod(len(v) * p, 100)
    return (v[whole - 1] + v[whole]) / 2 if part == 0 else v[whole]


# ==========================================================================
# Steps, in the order of the SAS program
# ==========================================================================
def quarter_dates(qtr):
    """%QDATES: last day of the quarter, and weeks in the quarter."""
    yy, qn = int(qtr[:4]), int(qtr[5])
    start = dt.date(yy, qn * 3 - 2, 1)
    end = dt.date(yy, qn * 3, calendar.monthrange(yy, qn * 3)[1])
    days = (end - start).days + 1
    # AS SAS: %EVAL(days/7) drops the fraction, so a 90-day quarter is 12 weeks
    # and a 92-day quarter 13.  The written method says days divided by 7.
    wks = days // 7
    if days % 7:
        check(f"{qtr} has {days} days. Weeks in the quarter are cut from "
              f"{days / 7:.3f} to {wks}, as in SAS, which lowers every rate by "
              f"{1 - wks * 7 / days:.1%}.")
    return end, wks


def read_csv(path, names):
    """INFILE DSD MISSOVER FIRSTOBS=2, everything as text."""
    d = pd.read_csv(path, header=None, skiprows=1, dtype=str, sep=",",
                    keep_default_na=False, usecols=range(len(names)))
    d.columns = names
    return d.fillna("").apply(lambda c: c.str.strip())


def read_master(path, qend):
    """1. Store master: a stratum for every open store."""
    m = read_csv(path, ["store", "city", "state", "region", "status",
                        "opendt", "lastcnt", "awsales"])
    m = m[m["status"] != "C"].copy()
    m["opendt"] = pd.Series([mmddyy8(s) for s in m["opendt"]], m.index, dtype=object)
    m["lastcnt"] = pd.Series([mmddyy8(s) for s in m["lastcnt"]], m.index, dtype=object)
    m["awsales"] = m["awsales"].map(num)
    m["strat"] = [stratum(o, a, qend) for o, a in zip(m["opendt"], m["awsales"])]
    # never counted before: measured from the opening date
    m["lastcnt"] = pd.Series([o if l is None else l
                              for l, o in zip(m["lastcnt"], m["opendt"])],
                             m.index, dtype=object)
    blank = m.loc[[o is None for o in m["opendt"]], "store"]
    if len(blank):
        check(f"{len(blank)} open stores have no opening date ({blank.min()} to "
              f"{blank.max()}). They go in the NEW stratum, as in SAS.")
    if m["store"].duplicated().any():
        check("The store master lists a store more than once.")
    return m.sort_values("store", kind="stable")


def stratum(opendt, awsales, qend):
    # AS SAS: a missing number is lower than any other, so a store with no
    # opening date passes the "under 18 months" test and lands in NEW.
    if opendt is None or intck_month(opendt, qend) < NEWMO:
        return "NEW"
    if math.isnan(awsales):
        sys.exit("STOPPED: a store on the master has no weekly sales (AWSALES).")
    if awsales < 17500:
        return "LOW"
    if awsales < 31000:
        return "MID"
    return "HIG"           # AS SAS: the variable is three characters long


def read_counts(path):
    """2. Counts.  Book and physical are at retail."""
    rows, short, nodec = [], set(), set()
    nshort = nnodec = 0
    with open(path, encoding="latin-1", newline=None) as f:
        for line in f:
            line = line.rstrip("\n")[:80]
            store = line[0:5].strip()
            book, phys = num_10_2(line, 33), num_10_2(line, 44)
            if len(line) < 53:
                nshort += 1
                short.add(store)
            elif "." not in line[32:42] or "." not in line[43:53]:
                nnodec += 1
                nodec.add(store)
            rows.append((store, num(line[6:8]), line[9:13].strip(),
                         num(line[14:17]), mmddyy8(line[18:26]),
                         line[27:29].strip(), line[30:31], book, phys,
                         book - phys))
    if nshort:
        check(f"{nshort} count lines at {len(short)} stores stop short of column "
              f"53. Physical reads as missing and their shrink as zero, as in SAS. "
              f"Stores: {' '.join(sorted(short))}")
    if nnodec:
        check(f"{nnodec} count lines at {len(nodec)} stores have no decimal point. "
              f"They are read as cents (divided by 100), as in SAS. "
              f"Stores: {' '.join(sorted(nodec))}")
    c = pd.DataFrame(rows, columns=["store", "dept", "tag", "batch", "cntdt",
                                    "region", "stat", "book", "phys", "shr"])
    # a recounted tag comes through twice - keep the latest batch
    c = c.sort_values(["store", "dept", "tag", "batch"], kind="stable",
                      ascending=[True, True, True, False])
    return c.drop_duplicates(["store", "dept", "tag"], keep="first")


def roll_up(cnt):
    """Roll tags up to store x dept, the way the SAS data step does it.

    AS SAS: a voided tag is dropped before the first/last tests are made.
      * Void on the first tag of a department: the totals are never set back
        to zero, so the department before it is added in.
      * Void on the last tag: the department is never written out."""
    key = list(zip(cnt["store"], cnt["dept"]))
    out, carried, lost = [], [], []
    ntag, tbook, tshr = 0, 0.0, 0.0
    for i, r in enumerate(cnt.itertuples(index=False)):
        first = i == 0 or key[i - 1] != key[i]
        last = i == len(key) - 1 or key[i + 1] != key[i]
        if r.stat == "V":
            if first and not last:
                carried.append(key[i])
            if last:
                lost.append(key[i])
            continue
        if first:
            ntag, tbook, tshr = 0, 0.0, 0.0
        ntag += 1
        if not math.isnan(r.book):         # a sum statement skips missing
            tbook += r.book
        if not math.isnan(r.shr):
            tshr += r.shr
        if last:
            out.append((r.store, r.dept, r.region, r.cntdt, ntag, tbook, tshr))
    carried = [k for k in carried if k not in lost]
    if carried:
        check(f"{len(carried)} store-departments start with a voided tag and have "
              f"the department before them added in, as in SAS: {names(carried)}")
    if lost:
        check(f"{len(lost)} store-departments end with a voided tag and are left "
              f"out altogether, as in SAS: {names(lost)}")
    return pd.DataFrame(out, columns=["store", "dept", "region", "cntdt",
                                      "ntag", "tbook", "tshr"])


def names(keys):
    return " ".join(f"{s}/{d:.0f}" for s, d in keys)


def attach_master(cntsum, mst):
    """3. Counts with the store master."""
    e = cntsum.merge(mst[["store", "state", "region", "strat", "lastcnt"]],
                     on="store", how="inner", suffixes=("", "_mst"))
    # AS SAS: REGION is on both files.  In a one-to-many MERGE the master's
    # value only reaches the first department of each store; the rest keep the
    # region on the count file, which is the region on the count date.
    moved = e.loc[e["region"] != e["region_mst"], "store"].nunique()
    if moved:
        check(f"{moved} counted stores have a different region on the count file "
              f"and on the master. First department goes to the master's region, "
              f"the rest to the count file's, as in SAS.")
    first = ~e["store"].duplicated()
    e["region"] = e["region"].where(~first, e["region_mst"])
    e["wksince"] = [intck_week(a, b) for a, b in zip(e["lastcnt"], e["cntdt"])]
    return e.drop(columns=["region_mst"])


def read_sales(path, qtr):
    s = read_csv(path, ["qtr", "store", "dept", "sales"])
    s = s[s["qtr"] == qtr].copy()
    if s.empty:
        sys.exit(f"STOPPED: there are no {qtr} sales in {path}.")
    s["dept"] = s["dept"].map(num)
    s["sales"] = s["sales"].map(num)
    if s.duplicated(["store", "dept"]).any():
        sys.exit(f"STOPPED: {path} has the same store and department twice for "
                 f"{qtr}. Was the quarter added to the file twice?")
    return s[["store", "dept", "sales"]].sort_values(["store", "dept"])


def cover_and_cap(est0, sales, wks):
    """Covered sales, shrink percent, and the P5/P95 caps by department."""
    e = est0.merge(sales, on=["store", "dept"], how="left")
    e["cvsales"] = e["sales"] / wks * e["wksince"]
    bad = ~(e["cvsales"] > 0)
    if bad.any():
        check(f"{int(bad.sum())} counted store-departments have no covered sales "
              f"and are left out, as in SAS: "
              f"{names(list(zip(e['store'][bad], e['dept'][bad]))[:20])}")
    e = e[~bad].copy()
    e["pct"] = e["tshr"] / e["cvsales"]
    by = e.groupby("dept")["pct"]
    p5 = e["dept"].map(by.apply(lambda v: pctl5(v, 5)))
    p95 = e["dept"].map(by.apply(lambda v: pctl5(v, 95)))
    hi, lo = e["pct"] > p95, e["pct"] < p5
    e["capped"] = np.where(lo, -1, np.where(hi, 1, 0))
    e["shrink"] = np.where(lo, p5 * e["cvsales"],
                           np.where(hi, p95 * e["cvsales"], e["tshr"]))
    return e


def weights(est2, mst):
    """4. Weight = open stores in the stratum over stores counted."""
    strata = est2.groupby("strat").agg(
        nstores=("store", "nunique"), ntag=("ntag", "sum"),
        tshr=("tshr", "sum"), cvsales=("cvsales", "sum")).reset_index()
    strata["_total_"] = strata["strat"].map(mst["strat"].value_counts())
    strata["wt"] = strata["_total_"] / strata["nstores"]
    unseen = sorted(set(mst["strat"]) - set(strata["strat"]))
    if unseen:
        check(f"No store was counted in stratum {' '.join(unseen)}. "
              f"Those stores carry no weight.")
    return strata


def survey_ratio(est3, strata, domain=None):
    """5. PROC SURVEYMEANS, RATIO shrink / cvsales, for the whole sample or for
    each level of a domain.

    Stratified sample of stores, Taylor linearization, finite population
    correction.  A domain uses the full design: a counted store with nothing
    in the domain counts as a zero."""
    stores = est3.drop_duplicates("store").set_index("store")["strat"]
    info = strata.set_index("strat")
    df = len(stores) - stores.nunique()
    t = stats.t.ppf(0.975, df)
    groups = [(None, est3)] if domain is None else est3.groupby(domain)
    rows = []
    for level, g in groups:
        sumx = (g["wt"] * g["cvsales"]).sum()
        ratio = (g["wt"] * g["shrink"]).sum() / sumx
        resid = g["wt"] * (g["shrink"] - ratio * g["cvsales"]) / sumx
        z = resid.groupby(g["store"]).sum().reindex(stores.index, fill_value=0.0)
        var = 0.0
        for h, zh in z.groupby(stores):
            n = len(zh)
            if n > 1:
                fpc = 1 - n / info.at[h, "_total_"]
                var += fpc * n / (n - 1) * ((zh - zh.mean()) ** 2).sum()
        se = math.sqrt(var)
        rows.append((level, len(g), ratio, se, ratio - t * se, ratio + t * se))
    return pd.DataFrame(rows, columns=[domain or "level", "n", "rate", "stderr",
                                       "lowercl", "uppercl"]), df


def blend_rates(rdept, hist_path, qtr):
    """6. Credibility blend with the prior four quarters.  Full credibility
    when the 90% interval is inside +/-10% of the rate."""
    h = read_csv(hist_path, ["qtr", "dept", "rate"])
    h = h[h["qtr"] < qtr].copy()
    h["dept"], h["rate"] = h["dept"].map(num), h["rate"].map(num)
    prev = f"{int(qtr[:4]) - 1}Q4" if qtr[5] == "1" else f"{qtr[:4]}Q{int(qtr[5]) - 1}"
    if prev not in set(h["qtr"]):
        check(f"ratehist.csv has no rates for {prev}. The blend used older "
              f"quarters. Add them and run again.")
    if h.duplicated(["qtr", "dept"]).any():
        check("ratehist.csv has the same quarter and department more than once.")

    s = pd.concat([h, rdept.assign(qtr=qtr)], ignore_index=True)
    s["rate"] = rounded(s["rate"], 5)
    s = s.sort_values(["dept", "qtr"], kind="stable").reset_index(drop=True)
    # AS SAS: LAG1-LAG4 are simply the four lines above, whatever department
    # they belong to.  A department with under four prior quarters borrows the
    # last rates of the department before it.
    lags = pd.concat([s["rate"].shift(k) for k in (1, 2, 3, 4)], axis=1)
    s["prior"] = lags.mean(axis=1)                      # skips missing
    b = s[s["qtr"] == qtr].copy()
    past = h.groupby("dept").size()
    for d in b["dept"]:
        if past.get(d, 0) < 4:
            check(f"Dept {d:.0f} has {past.get(d, 0)} earlier quarters in "
                  f"ratehist.csv. The rest of its prior rate comes from the "
                  f"department listed before it, as in SAS.")
    with np.errstate(divide="ignore", invalid="ignore"):
        zz = 0.10 * b["rate"] / (1.645 * b["stderr"].replace(0.0, NAN))
    b["z"] = np.fmin(1.0, zz)
    b["brate"] = rounded(b["z"] * b["rate"] + (1 - b["z"]) * b["prior"], 5)
    return b


def accrue(blend, rall, sales, mst, cntsum, df):
    """7. Accrual on the stores that were not counted, by department."""
    unc = sales[~sales["store"].isin(cntsum["store"])].merge(
        mst[["store", "region"]], on="store", how="inner")
    udept = unc.groupby("dept", as_index=False)["sales"].sum()
    uregion = unc.groupby("region", as_index=False)["sales"].sum()

    d = blend.merge(udept.rename(columns={"sales": "usales"}), on="dept",
                    how="outer").sort_values("dept")
    d["accr"] = rounded(d["brate"] * d["usales"], 0)
    t95 = stats.t.ppf(0.95, df)
    d["accrhi"] = rounded((d["brate"] + t95 * d["z"] * d["stderr"]) * d["usales"], 0)
    if d["accr"].isna().any():
        check("A department with uncounted sales has no accrual: "
              + " ".join(f"{x:.0f}" for x in d.loc[d["accr"].isna(), "dept"]))
    total = rall.drop(columns="level").assign(
        dept=99.0, prior=NAN, z=NAN, brate=NAN, usales=d["usales"].sum(),
        accr=d["accr"].sum(), accrhi=d["accrhi"].sum())
    cols = ["dept", "n", "rate", "stderr", "lowercl", "uppercl", "prior", "z",
            "brate", "usales", "accr", "accrhi"]
    return pd.concat([d[cols], total[cols]], ignore_index=True), uregion


def split_regions(rregion, uregion, totacc):
    """Chain accrual shared out by regional rate x regional uncounted sales."""
    r = rregion.merge(uregion.rename(columns={"sales": "usales"}), on="region",
                      how="outer").sort_values("region").reset_index(drop=True)
    raw = r["rate"] * r["usales"]
    r["alloc"] = rounded(totacc * raw / raw.sum(), 0)
    last = len(r) - 1                          # last region takes the rounding
    r.loc[last, "alloc"] = totacc - r["alloc"].iloc[:last].sum()
    return r


def write_csv(d, places, cols, path):
    """%OUTCSV: round, then write the columns in the order asked for."""
    d = d[cols].copy()
    for c, p in places.items():

… (the rest is in the original file)
```
