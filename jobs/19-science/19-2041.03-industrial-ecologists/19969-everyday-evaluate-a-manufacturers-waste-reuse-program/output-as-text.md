# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RRP\_C3\_Analysis\_Workbook.xlsx

[Open the file](output/RRP_C3_Analysis_Workbook.xlsx) · Excel workbook, 855 KB

**Sheet: Guide**

| Residuals Reuse Program, Cohort 3: analysis workbook |   |
|---|---|
| Grant 24-117. Follows Evaluation Plan Rev. 2 (September 9, 2025). Companion to the results memo. |   |
| What this is |   |
|   | Plant-level data and calculations behind the Cohort 3 results memo. Start with “Memo numbers”: each line links to the sheet that produces it. |
| Sheets |   |
| Memo numbers | Every number in the memo, target verdicts, and reconciliation checks |
| Plants | Plant-year tons, hours, intensity, log change, analysis flag |
| Effects | Program and tier effects with 90% intervals and p-values |
| Tons avoided | Expected, actual and avoided tons by plant; tier totals; concentration |
| Claims | Recommendations log with the part-year rule applied |
| 3,594 to 2,344 | Steps from the log total to the evaluated tons |
| Costs | Cost lines, tier allocation, cost per ton |
| Balance | FY24 comparison of the groups and tiers |
| Robustness | Three required checks, plus extra checks on the tiers |
| Adjustments | Non-routine loads, excluded plants, missing months, judgments |
| Monthly | Disposal file as received, with adjustments |
| Bootstrap | 10,000 resamples behind the tons intervals |
| Panel | Panel regression working |
| Regression data | Inputs to the two regression-adjusted checks |
| Color code |   |
| Blue | Source data as received |
| Black | Text or live formula |
| Purple | Fixed value computed outside the workbook: random draws, panel residuals, median employees |
| Yellow fill | Headline results |
| Grey fill | Plant excluded from the analysis |
| Terms |   |
| Intensity | Landfill tons per 1,000 production hours |
| A / A+M | Assessment / Assessment + Match. A plant stays in the tier it enrolled in, whether or not it acted. |
| FY24, FY25, FY26 | Years from July 1 to June 30: baseline, service, and evaluation years |
| Avoided tons | Tons a plant would have sent had it only followed the comparison trend, minus tons it did send |
| Realization rate | Avoided tons ÷ claimed tons |
| Confidentiality |   |
|   | Plants appear by facility ID only, under the data-sharing agreement. Names, counties, plant employee counts, haulers and receiver names are not in this file. |

**Sheet: Memo numbers**

| Every number in the memo, and where it comes from |   |   |   |   |   |
|---|---|---|---|---|---|
| Values are live links to the calculation sheets. |   |   |   |   |   |
| Memo part | Number | Value | 90% low | 90% high | Source |
| Targets |   |   |   |   |   |
|   | Target | Result | 90% low | 90% high | Verdict on the point estimate |
|   | Reduction in intensity, 15% or more | 0.1822 | 0.104 | 0.2536 | Met; target lies inside the interval |
|   | Tons avoided in FY26, 2,500 or more | 2344.25 | 1393.86 | 3440.6 | MISSED; target lies inside the interval |
|   | Realization rate, 0.75 or more | 0.6673 | 0.3968 | 0.9793 | MISSED; target lies inside the interval |
|   | Cost per ton, five-year life, \$35 or less | 26.3266 | 17.9376 | 44.277 | Met; target lies inside the interval |
|   | Intervals for the last two are the tons interval carried through, with claims and costs held fixed. |   |   |   |   |
| Tier results |   |   |   |   |   |
| Tiers | A: reduction in intensity vs comparison | 0.0746 | -0.0293 | 0.1679 | Effects, row 7 |
| Tiers | A: p-value | 0.2231 |   |   | Effects, row 7 |
| Tiers | A: plants enrolled | 12 |   |   | Costs, row 6 |
| Tiers | A: plants analyzed | 11 |   |   | Tons avoided, row 34 |
| Tiers | A: tons avoided in FY26 | 244.602 | -38.0829 | 545.35 | Tons avoided, row 34; Bootstrap |
| Tiers | A: realization rate | 0.6001 |   |   | Tons avoided, row 34 |
| Tiers | A: cost per enrolled plant | 7394.47 |   |   | Costs, row 14 |
| Tiers | A: cost per ton, five-year life | 72.5534 | 32.5419 | no limit | Costs, rows 11 to 13 |
| Tiers | A: years of savings needed to reach \$35 a ton | 10.3648 |   |   | Costs, row 15 |
| Tiers | A+M: reduction in intensity vs comparison | 0.2579 | 0.1763 | 0.3315 | Effects, row 8 |
| Tiers | A+M: p-value | 0.0001 |   |   | Effects, row 8 |
| Tiers | A+M: plants enrolled | 14 |   |   | Costs, row 6 |
| Tiers | A+M: plants analyzed | 14 |   |   | Tons avoided, row 35 |
| Tiers | A+M: tons avoided in FY26 | 2099.65 | 1263.19 | 3079.71 | Tons avoided, row 35; Bootstrap |
| Tiers | A+M: realization rate | 0.6761 |   |   | Tons avoided, row 35 |
| Tiers | A+M: cost per enrolled plant | 15703.4 |   |   | Costs, row 14 |
| Tiers | A+M: cost per ton, five-year life | 20.9413 | 14.2771 | 34.8083 | Costs, rows 11 to 13 |
| Tiers | A+M: years of savings needed to reach \$35 a ton | 2.9916 |   |   | Costs, row 15 |
| Tiers | A: FY26 tons needed to reach \$35 a ton | 507.049 |   |   | Costs, row 16 |
| Tiers | A+M share of program tons | 0.8957 |   |   | Tons avoided, row 35 |
| Tiers | A+M vs A: further reduction in intensity | 0.1981 | 0.0937 | 0.2905 | Effects, row 9 |
| Tiers | A+M vs A: p-value | 0.0052 |   |   | Effects, row 9 |
| Tiers | A: cost per ton in direct costs only | 47.0531 |   |   | Costs, row 17 |
| Tiers | A: tons from the plant that declined every recommendation (R3-15) | 24.7108 |   |   | Tons avoided, row 42 |
| Tiers | Average change, comparison plants | -0.0592 |   |   | Effects, row 27 |
| Tiers | Average change, A plants | -0.1293 |   |   | Effects, row 28 |
| Tiers | Average change, A+M plants | -0.3018 |   |   | Effects, row 29 |
| The 3,594 figure |   |   |   |   |   |
| 3,594 | Implemented total in the recommendations log | 3594 |   |   | 3,594 to 2,344, row 5 |
| 3,594 | Less: part of the year not yet in place | -62.5 |   |   | 3,594 to 2,344, row 6 |
| 3,594 | Less: claims at the plant left out of the analysis (R3-23) | -18.3333 |   |   | 3,594 to 2,344, row 7 |
| 3,594 | Claimed tons under the plan | 3513.17 |   |   | 3,594 to 2,344, row 8 |
| 3,594 | Less: claimed but not seen in the disposal records | -510.247 |   |   | 3,594 to 2,344, row 9 |
| 3,594 | Measured drop at participating plants, adjusted for hours worked | 3002.92 |   |   | 3,594 to 2,344, row 10 |
| 3,594 | Less: drop that comparison plants made without the program | -658.67 |   |   | 3,594 to 2,344, row 11 |
| 3,594 | Evaluated tons avoided in FY26 | 2344.25 |   |   | 3,594 to 2,344, row 12 |
| 3,594 | Log total minus evaluated tons | 1249.75 |   |   | 3,594 to 2,344, row 16 |
| 3,594 | Evaluated tons as a share of the log total | 0.6523 |   |   | 3,594 to 2,344, row 15 |
| How far to trust it |   |   |   |   |   |
| Trust | Main result: p-value | 0.0006 |   |   | Effects, row 6 |
| Trust | Panel regression: reduction | 0.1824 | 0.1027 | 0.255 | Panel |
| Trust | Rank test: p-value | 0.0005 |   |   | Robustness, row 40 |
| Trust | Foundries left out: reduction | 0.1597 | 0.0821 | 0.2307 | Effects, row 12 |
| Trust | A: smallest and largest estimate across checks | 0.0246 |   | 0.1033 | Robustness, row 29 (range of estimates, not an interval) |
| Trust | A+M: smallest and largest estimate across checks | 0.2287 |   | 0.2595 | Robustness, row 30 (range of estimates, not an interval) |
| Trust | A+M vs A, FY24 intensity: ratio | 1.9198 |   |   | Balance, row 19 |
| Trust | FY24 intensity, participants (geometric mean) | 4.6999 |   |   | Balance, row 19 |
| Trust | FY24 intensity, comparison (geometric mean) | 4.4518 |   |   | Balance, row 19 |
| Trust | A vs comparison, change within FY24 before services | -0.0554 | -0.1013 | -0.0072 | Balance, row 29 |

… (22 more rows in the original file)

**Sheet: Plants**

| Plant-level data, change in intensity, and who is in the analysis |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per plant. Intensity = landfill tons per 1,000 production hours, complete months only, non-routine loads removed. Grey rows are excluded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Facility | Tier | Sector | Weight basis | FY24 months | FY24 tons | FY24 hours | FY25 months | FY25 tons | FY25 hours | FY26 months | FY26 tons | FY26 hours | In analysis? | Intensity FY24 | Intensity FY25 |
| R3-03 | A | Wood | S | 12 | 343.06 | 41076 | 11 | 273.18 | 37068 | 12 | 210.27 | 37274 | Yes | 8.3518 | 7.3697 |
| R3-05 | A | Metal fab | S | 12 | 123.73 | 60532 | 12 | 130.35 | 61982 | 12 | 105.79 | 63188 | Yes | 2.044 | 2.103 |
| R3-08 | A | Wood | S | 12 | 222.36 | 36441 | 12 | 210.32 | 36022 | 12 | 189.82 | 34856 | Yes | 6.1019 | 5.8387 |
| R3-10 | A | Metal fab | S | 12 | 67.81 | 46742 | 12 | 75.78 | 47803 | 12 | 84.72 | 50063 | Yes | 1.4507 | 1.5853 |
| R3-12 | A | Paper/print | S | 12 | 445.85 | 113898 | 12 | 415.83 | 114598 | 11 | 341.12 | 109599 | Yes | 3.9145 | 3.6286 |
| R3-15 | A | Metal fab | V | 12 | 166.7 | 83854 | 12 | 141.2 | 81612 | 12 | 126 | 80578 | Yes | 1.988 | 1.7301 |
| R3-17 | A | Plastics | S | 12 | 311.02 | 75455 | 12 | 342.19 | 78643 | 12 | 371.12 | 77711 | Yes | 4.1219 | 4.3512 |
| R3-20 | A | Metal fab | S | 11 | 143.31 | 51545 | 12 | 166.44 | 59617 | 12 | 157.53 | 61871 | Yes | 2.7803 | 2.7918 |
| R3-21 | A | Paper/print | V | 12 | 146.1 | 49252 | 12 | 137.7 | 48571 | 12 | 113.9 | 46821 | Yes | 2.9664 | 2.835 |
| R3-23 | A | Wood | S | 7 | 132.69 | 19485 | 12 | 219.02 | 33015 | 12 | 216.16 | 33930 | No | 6.8099 | 6.634 |
| R3-24 | A | Food | S | 12 | 554.59 | 91067 | 12 | 539.24 | 93168 | 12 | 425.06 | 92234 | Yes | 6.0899 | 5.7878 |
| R3-25 | A | Metal fab | S | 12 | 200.79 | 109943 | 12 | 197.69 | 113568 | 12 | 198.63 | 118334 | Yes | 1.8263 | 1.7407 |
| R3-01 | A+M | Wood | S | 12 | 581.29 | 119703 | 12 | 562.36 | 114778 | 12 | 381.73 | 109209 | Yes | 4.8561 | 4.8995 |
| R3-02 | A+M | Wood | S | 12 | 377.74 | 52746 | 12 | 384.27 | 51309 | 12 | 277.09 | 50737 | Yes | 7.1615 | 7.4893 |
| R3-04 | A+M | Food | S | 12 | 768.18 | 173463 | 12 | 727.18 | 187327 | 12 | 697.59 | 200594 | Yes | 4.4285 | 3.8819 |
| R3-06 | A+M | Foundry | S | 12 | 1746.19 | 90801 | 12 | 1573.06 | 92296 | 12 | 1208.51 | 93481 | Yes | 19.231 | 17.0436 |
| R3-07 | A+M | Plastics | S | 12 | 324.24 | 95059 | 12 | 296.45 | 87763 | 12 | 207.62 | 82212 | Yes | 3.4109 | 3.3778 |
| R3-09 | A+M | Food | S | 11 | 784.05 | 134909 | 12 | 947.69 | 153461 | 12 | 696.72 | 158899 | Yes | 5.8117 | 6.1754 |
| R3-11 | A+M | Wood | S | 12 | 366.75 | 74638 | 12 | 306.85 | 68643 | 12 | 229.94 | 60676 | Yes | 4.9137 | 4.4702 |
| R3-13 | A+M | Food | S | 12 | 871.54 | 125748 | 12 | 792.2 | 126080 | 12 | 487.39 | 120176 | Yes | 6.9308 | 6.2833 |
| R3-14 | A+M | Wood | S | 12 | 358.53 | 67138 | 12 | 383.26 | 69177 | 12 | 319.12 | 68662 | Yes | 5.3402 | 5.5403 |
| R3-16 | A+M | Wood | V | 12 | 316.5 | 69928 | 12 | 293.2 | 69544 | 12 | 252.2 | 68997 | Yes | 4.5261 | 4.216 |
| R3-18 | A+M | Food | S | 12 | 482.51 | 61744 | 12 | 360.61 | 56886 | 11 | 257.67 | 48271 | Yes | 7.8147 | 6.3392 |
| R3-19 | A+M | Stone/concrete | S | 12 | 521.71 | 40502 | 12 | 411.27 | 41379 | 12 | 275.51 | 42129 | Yes | 12.8811 | 9.9391 |
| R3-22 | A+M | Foundry | S | 12 | 632.74 | 63722 | 12 | 444.66 | 61905 | 12 | 259.85 | 57885 | Yes | 9.9297 | 7.1829 |
| R3-26 | A+M | Plastics | S | 12 | 251.59 | 85227 | 12 | 229.08 | 84713 | 12 | 201.63 | 84091 | Yes | 2.952 | 2.7042 |
| NC-01 | Comparison | Wood | S | 12 | 483.97 | 90232 | 12 | 478.45 | 92685 | 12 | 431.19 | 95708 | Yes | 5.3636 | 5.1621 |
| NC-02 | Comparison | Wood | S | 11 | 248.14 | 35213 | 12 | 273.98 | 37290 | 12 | 270.83 | 37643 | Yes | 7.0468 | 7.3473 |
| NC-03 | Comparison | Wood | V | 12 | 276.6 | 48058 | 12 | 311.3 | 49398 | 12 | 357.9 | 51184 | Yes | 5.7555 | 6.3019 |
| NC-04 | Comparison | Wood | S | 12 | 469.56 | 106894 | 12 | 450.38 | 110240 | 12 | 445.26 | 114260 | Yes | 4.3928 | 4.0854 |
| NC-05 | Comparison | Wood | V | 12 | 262.4 | 30244 | 12 | 250.6 | 29548 | 12 | 228.3 | 28838 | Yes | 8.6761 | 8.4811 |
| NC-06 | Comparison | Wood | V | 12 | 298.5 | 60938 | 12 | 312.7 | 59872 | 12 | 318.7 | 59320 | Yes | 4.8984 | 5.2228 |
| NC-07 | Comparison | Wood | S | 12 | 482.21 | 74658 | 12 | 588.91 | 81830 | 12 | 661.2 | 87155 | Yes | 6.4589 | 7.1967 |
| NC-08 | Comparison | Food | S | 12 | 731.65 | 148796 | 12 | 722.24 | 140923 | 12 | 647.41 | 128793 | Yes | 4.9171 | 5.1251 |
| NC-09 | Comparison | Food | V | 12 | 606.8 | 100616 | 12 | 610.8 | 105702 | 12 | 562.1 | 108120 | Yes | 6.0308 | 5.7785 |
| NC-10 | Comparison | Food | S | 12 | 569.12 | 80292 | 12 | 538.9 | 76027 | 12 | 438.3 | 74897 | Yes | 7.0881 | 7.0883 |
| NC-11 | Comparison | Food | S | 12 | 1011.05 | 172416 | 12 | 919.26 | 164424 | 10 | 593.55 | 128787 | Yes | 5.864 | 5.5908 |
| NC-12 | Comparison | Food | S | 12 | 344.48 | 69813 | 12 | 317.84 | 68379 | 12 | 266.29 | 69862 | Yes | 4.9343 | 4.6482 |
| NC-13 | Comparison | Metal fab | S | 12 | 104.96 | 58630 | 12 | 96.84 | 58882 | 12 | 97.81 | 58471 | Yes | 1.7902 | 1.6446 |
| NC-14 | Comparison | Metal fab | V | 12 | 60.5 | 41659 | 12 | 62.3 | 41946 | 12 | 57.8 | 41574 | Yes | 1.4523 | 1.4852 |
| NC-15 | Comparison | Metal fab | S | 12 | 194.69 | 80472 | 12 | 166.52 | 88555 | 12 | 164.57 | 94031 | Yes | 2.4194 | 1.8804 |
| NC-16 | Comparison | Metal fab | S | 11 | 157.19 | 48153 | 12 | 170.8 | 54699 | 12 | 177.52 | 57271 | Yes | 3.2644 | 3.1225 |
| NC-17 | Comparison | Metal fab | S | 12 | 121.38 | 93287 | 12 | 123.02 | 93707 | 12 | 126.11 | 97025 | Yes | 1.3011 | 1.3128 |
| NC-18 | Comparison | Foundry | S | 12 | 1225.17 | 71455 | 12 | 1081.26 | 68560 | 12 | 1028.04 | 66295 | Yes | 17.146 | 15.771 |
| NC-19 | Comparison | Plastics | V | 12 | 238.6 | 66935 | 12 | 222.6 | 67625 | 5 | 90.9 | 25719 | No | 3.5647 | 3.2917 |
| NC-20 | Comparison | Plastics | S | 12 | 390.43 | 119993 | 12 | 350.11 | 128082 | 12 | 292.89 | 134018 | Yes | 3.2538 | 2.7335 |
| NC-21 | Comparison | Plastics | S | 12 | 225.55 | 81497 | 12 | 197.88 | 80817 | 11 | 172.43 | 73104 | Yes | 2.7676 | 2.4485 |
| NC-22 | Comparison | Paper/print | V | 12 | 138.6 | 45823 | 12 | 151.5 | 45513 | 12 | 170.7 | 45287 | Yes | 3.0247 | 3.3287 |
| NC-23 | Comparison | Paper/print | S | 12 | 379.59 | 94084 | 12 | 421.4 | 93612 | 12 | 435.4 | 91004 | Yes | 4.0346 | 4.5016 |
| NC-24 | Comparison | Stone/concrete | S | 12 | 351.24 | 34204 | 12 | 345.12 | 32761 | 12 | 359.98 | 32121 | Yes | 10.269 | 10.5345 |

… (more columns in the original file)

**Sheet: Effects**

| Effect on disposal intensity (plan section 6) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Difference in mean log change, FY24 to FY26; Welch two-sample t, 90% interval. Negative = intensity fell more than in the comparison group. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Comparison | n, first group | Mean log change | Variance | n, second group | Mean log change | Variance | Difference | Std. error | Welch df | t | t critical (90%) | 90% low, log | 90% high, log | Effect, % | 90% low, % |
| Main result and tiers |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All participants vs comparison (main result) | 25 | -0.2621 | 0.0434 | 23 | -0.061 | 0.0281 | -0.2012 | 0.0544 | 45.2227 | -3.6995 | 1.6793 | -0.2925 | -0.1098 | -0.1822 | -0.2536 |
| Assessment (A) vs comparison | 11 | -0.1385 | 0.0283 | 23 | -0.061 | 0.0281 | -0.0775 | 0.0616 | 19.7112 | -1.258 | 1.7259 | -0.1838 | 0.0288 | -0.0746 | -0.1679 |
| Assessment + Match (A+M) vs comparison | 14 | -0.3593 | 0.0352 | 23 | -0.061 | 0.0281 | -0.2983 | 0.0611 | 25.1671 | -4.8798 | 1.7077 | -0.4027 | -0.1939 | -0.2579 | -0.3315 |
| A+M vs A | 14 | -0.3593 | 0.0352 | 11 | -0.1385 | 0.0283 | -0.2208 | 0.0714 | 22.5382 | -3.0944 | 1.7153 | -0.3432 | -0.0984 | -0.1981 | -0.2905 |
| Foundries left out of both groups |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All participants vs comparison | 23 | -0.2331 | 0.0328 | 22 | -0.0592 | 0.0293 | -0.174 | 0.0525 | 42.9954 | -3.3121 | 1.6811 | -0.2623 | -0.0857 | -0.1597 | -0.2307 |
| A vs comparison | 11 | -0.1385 | 0.0283 | 22 | -0.0592 | 0.0293 | -0.0793 | 0.0625 | 20.426 | -1.2684 | 1.723 | -0.187 | 0.0284 | -0.0762 | -0.1706 |
| A+M vs comparison | 12 | -0.3199 | 0.0226 | 22 | -0.0592 | 0.0293 | -0.2607 | 0.0567 | 25.3905 | -4.5945 | 1.7071 | -0.3576 | -0.1639 | -0.2295 | -0.3007 |
| Extra: plants weighed by container volume left out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All participants vs comparison | 22 | -0.2682 | 0.0492 | 17 | -0.0956 | 0.0263 | -0.1726 | 0.0615 | 36.9134 | -2.806 | 1.6872 | -0.2764 | -0.0688 | -0.1585 | -0.2415 |
| A vs comparison | 9 | -0.1205 | 0.0333 | 17 | -0.0956 | 0.0263 | -0.0249 | 0.0724 | 14.7859 | -0.3437 | 1.7547 | -0.152 | 0.1022 | -0.0246 | -0.141 |
| A+M vs comparison | 13 | -0.3705 | 0.0363 | 17 | -0.0956 | 0.0263 | -0.2748 | 0.0658 | 23.5546 | -4.1743 | 1.7122 | -0.3876 | -0.1621 | -0.2403 | -0.3213 |
| Extra: the two excluded plants put back in, using the months they have |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All participants vs comparison | 26 | -0.2546 | 0.0431 | 24 | -0.0588 | 0.027 | -0.1958 | 0.0527 | 46.9302 | -3.7123 | 1.678 | -0.2843 | -0.1073 | -0.1778 | -0.2475 |
| A vs comparison | 12 | -0.1325 | 0.0262 | 24 | -0.0588 | 0.027 | -0.0737 | 0.0575 | 22.4033 | -1.2819 | 1.7158 | -0.1723 | 0.0249 | -0.071 | -0.1583 |
| A+M vs comparison | 14 | -0.3593 | 0.0352 | 24 | -0.0588 | 0.027 | -0.3005 | 0.0603 | 24.4433 | -4.9806 | 1.7096 | -0.4036 | -0.1973 | -0.2595 | -0.3321 |
| Average change by group, % |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Comparison plants | -0.0592 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A plants | -0.1293 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A+M plants | -0.3018 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| How small an effect could tier A have had and still be missed? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Smallest reduction detectable 8 times in 10 | 0.1473 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Uses the tier A standard error above, a 10% two-sided test and 80% power. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The t critical values and p-values use BETAINV and BETADIST so that the fractional Welch degrees of freedom are not rounded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Tons avoided**

| Tons avoided in FY26, plant by plant (plan section 6) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Expected tons = FY24 intensity × exp(mean log change of comparison plants) × FY26 hours ÷ 1,000. Avoided = (expected − actual) × 12 ÷ complete months. |   |   |   |   |   |   |   |   |   |   |   |   |
| Comparison trend, exp(mean log change): |   |   |   |   | 0.9408 |   |   |   |   |   |   |   |
| Facility | Tier | Sector | FY24 intensity | FY26 hours | FY26 complete months | Expected tons | Actual FY26 tons | Avoided tons | Claimed tons | Realization rate | Hours-adjusted drop, before comparison trend | Implemented any recommendation? |
| R3-03 | A | Wood | 8.3518 | 37274 | 12 | 292.89 | 210.27 | 82.6197 | 70.25 | 1.1761 | 101.036 | Yes |
| R3-05 | A | Metal fab | 2.044 | 63188 | 12 | 121.518 | 105.79 | 15.7281 | 21 | 0.749 | 23.369 | Yes |
| R3-08 | A | Wood | 6.1019 | 34856 | 12 | 200.106 | 189.82 | 10.286 | 39 | 0.2637 | 22.8685 | Yes |
| R3-10 | A | Metal fab | 1.4507 | 50063 | 12 | 68.3313 | 84.72 | -16.3887 | 6 | -2.7315 | -12.0921 | Yes |
| R3-12 | A | Paper/print | 3.9145 | 109599 | 11 | 403.641 | 341.12 | 68.2049 | 91 | 0.7495 | 95.8928 | Yes |
| R3-15 | A | Metal fab | 1.988 | 80578 | 12 | 150.711 | 126 | 24.7108 | 0 | no claim | 34.1874 | No |
| R3-17 | A | Plastics | 4.1219 | 77711 | 12 | 301.369 | 371.12 | -69.7507 | 53 | -1.3161 | -50.8009 | Yes |
| R3-20 | A | Metal fab | 2.7803 | 61871 | 12 | 161.843 | 157.53 | 4.3128 | 35.3333 | 0.1221 | 14.4893 | Yes |
| R3-21 | A | Paper/print | 2.9664 | 46821 | 12 | 130.672 | 113.9 | 16.7722 | 21 | 0.7987 | 24.9887 | Yes |
| R3-23 | A | Wood | 6.8099 | 33930 | 12 |   | 216.16 |   |   |   |   | Yes |
| R3-24 | A | Food | 6.0899 | 92234 | 12 | 528.467 | 425.06 | 103.407 | 48 | 2.1543 | 136.637 | Yes |
| R3-25 | A | Metal fab | 1.8263 | 118334 | 12 | 203.329 | 198.63 | 4.6994 | 23 | 0.2043 | 17.4846 | Yes |
| R3-01 | A+M | Wood | 4.8561 | 109209 | 12 | 498.956 | 381.73 | 117.226 | 222.083 | 0.5278 | 148.6 | Yes |
| R3-02 | A+M | Wood | 7.1615 | 50737 | 12 | 341.857 | 277.09 | 64.767 | 192 | 0.3373 | 86.2626 | Yes |
| R3-04 | A+M | Food | 4.4285 | 200594 | 12 | 835.777 | 697.59 | 138.187 | 272.333 | 0.5074 | 190.739 | Yes |
| R3-06 | A+M | Foundry | 19.231 | 93481 | 12 | 1691.38 | 1208.51 | 482.867 | 463 | 1.0429 | 589.219 | Yes |
| R3-07 | A+M | Plastics | 3.4109 | 82212 | 12 | 263.83 | 207.62 | 56.2104 | 114.333 | 0.4916 | 72.7997 | Yes |
| R3-09 | A+M | Food | 5.8117 | 158899 | 12 | 868.841 | 696.72 | 172.121 | 255 | 0.675 | 226.753 | Yes |
| R3-11 | A+M | Wood | 4.9137 | 60676 | 12 | 280.507 | 229.94 | 50.5667 | 180 | 0.2809 | 68.2047 | Yes |
| R3-13 | A+M | Food | 6.9308 | 120176 | 12 | 783.646 | 487.39 | 296.257 | 426 | 0.6954 | 345.531 | Yes |
| R3-14 | A+M | Wood | 5.3402 | 68662 | 12 | 344.977 | 319.12 | 25.8567 | 154 | 0.1679 | 47.5485 | Yes |
| R3-16 | A+M | Wood | 4.5261 | 68997 | 12 | 293.812 | 252.2 | 41.6117 | 58.3333 | 0.7133 | 60.0862 | Yes |
| R3-18 | A+M | Food | 7.8147 | 48271 | 11 | 354.907 | 257.67 | 106.076 | 199 | 0.533 | 130.421 | Yes |
| R3-19 | A+M | Stone/concrete | 12.8811 | 42129 | 12 | 510.564 | 275.51 | 235.054 | 235.5 | 0.9981 | 267.158 | Yes |
| R3-22 | A+M | Foundry | 9.9297 | 57885 | 12 | 540.777 | 259.85 | 280.927 | 280 | 1.0033 | 314.93 | Yes |
| R3-26 | A+M | Plastics | 2.952 | 84091 | 12 | 233.551 | 201.63 | 31.9211 | 54 | 0.5911 | 46.6065 | Yes |
| Summary |   |   | Plants analyzed | Avoided tons, FY26 | 90% low | 90% high | Share of program tons | Claimed tons | Realization rate | Avoided per analyzed plant |   |   |
| A |   |   | 11 | 244.602 | -38.0829 | 545.35 | 0.1043 | 407.583 | 0.6001 | 22.2366 |   |   |
| A+M |   |   | 14 | 2099.65 | 1263.19 | 3079.71 | 0.8957 | 3105.58 | 0.6761 | 149.975 |   |   |
| Program |   |   | 25 | 2344.25 | 1393.86 | 3440.6 | 1 | 3513.17 | 0.6673 | 93.77 |   |   |
| Where the tons are concentrated |   |   |   |   |   |   |   |   |   |   |   |   |
| Item |   |   |   |   |   | Tons | Share of program |   |   |   |   |   |
| Two foundries (R3-06, R3-22) |   |   |   |   |   | 763.794 | 0.3258 |   |   |   |   |   |
| Four food plants sending organics to one digester (RCV-2) |   |   |   |   |   | 712.64 | 0.304 |   |   |   |   |   |
| R3-15, tier A, which declined every recommendation |   |   |   |   |   | 24.7108 | 0.0105 |   |   |   |   |   |
| R3-03 and R3-24, the two largest tier A results |   |   |   |   |   | 186.027 | 0.0794 |   |   |   |   |   |
| Two foundries as a share of A+M tons |   |   |   |   |   |   | 0.3638 |   |   |   |   |   |
| R3-15 as a share of tier A tons |   |   |   |   |   |   | 0.101 |   |   |   |   |   |

**Sheet: Claims**

| Recommendations log and claimed tons |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Log estimates for Implemented recommendations, with the Rev. 2 part-year rule. Receivers are coded; names are held in our office. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rec. no. | Facility | Report date | Recommendation | Waste stream | Type | Receiver | Est. tons/yr | Status | Date implemented | FY26 share counted | Plant in analysis? | Tons after part-year rule | Claimed tons |
| R3-01-1 | R3-01 | 2025-03-31 | Hardwood offcuts to pellet feedstock | Wood offcuts | Match | RCV-1 | 215 | Implemented | 2025-07-18 | 0.9167 | Yes | 197.083 | 197.083 |
| R3-01-2 | R3-01 | 2025-03-31 | Pallet repair and return loop with supplier | Pallets | Reduce/segregate |   | 25 | Implemented | 2025-05-28 | 1 | Yes | 25 | 25 |
| R3-02-1 | R3-02 | 2025-04-02 | Hardwood offcuts to pellet feedstock | Wood offcuts | Match | RCV-1 | 155 | Implemented | 2025-06-23 | 1 | Yes | 155 | 155 |
| R3-02-2 | R3-02 | 2025-04-02 | Segregate clean from finished wood scrap at the saws | Wood offcuts | Reduce/segregate |   | 25 | Implemented | 2025-06-18 | 1 | Yes | 25 | 25 |
| R3-02-3 | R3-02 | 2025-04-02 | Pallet repair and return loop with supplier | Pallets | Reduce/segregate |   | 12 | Implemented | 2025-06-02 | 1 | Yes | 12 | 12 |
| R3-03-1 | R3-03 | 2024-11-08 | Bale corrugated from hardware deliveries | OCC | Reduce/segregate |   | 18 | Implemented | 2024-12-16 | 1 | Yes | 18 | 18 |
| R3-03-2 | R3-03 | 2024-11-08 | Segregate clean from finished wood scrap at the saws | Wood offcuts | Reduce/segregate |   | 33 | Implemented | 2024-12-02 | 1 | Yes | 33 | 33 |
| R3-03-3 | R3-03 | 2024-11-08 | Re-nest panel cut lists to cut offcuts | Panel trim | Reduce/segregate |   | 33 | Implemented | 2025-11-10 | 0.5833 | Yes | 19.25 | 19.25 |
| R3-04-1 | R3-04 | 2024-09-30 | Process organics to farm digester | Organics | Match | RCV-2 | 215 | Implemented | 2024-12-30 | 1 | Yes | 215 | 215 |
| R3-04-2 | R3-04 | 2024-09-30 | Bale corrugated at receiving dock | OCC | Reduce/segregate |   | 34 | Implemented | 2024-12-02 | 1 | Yes | 34 | 34 |
| R3-04-3 | R3-04 | 2024-09-30 | Switch ingredient bags to returnable totes | Bags/packaging | Reduce/segregate |   | 35 | Implemented | 2025-10-30 | 0.6667 | Yes | 23.3333 | 23.3333 |
| R3-05-1 | R3-05 | 2025-04-08 | Pallet repair and return loop with supplier | Pallets | Reduce/segregate |   | 8 | Implemented | 2025-05-26 | 1 | Yes | 8 | 8 |
| R3-05-2 | R3-05 | 2025-04-08 | Return steel banding and dunnage to supplier | Dunnage | Reduce/segregate |   | 13 | Implemented | 2025-05-26 | 1 | Yes | 13 | 13 |
| R3-06-1 | R3-06 | 2025-02-04 | Spent sand to block plant aggregate | Spent sand | Match | RCV-3 | 410 | Implemented | 2025-03-17 | 1 | Yes | 410 | 410 |
| R3-06-2 | R3-06 | 2025-02-04 | Separate core butts from general trash | Core sand | Reduce/segregate |   | 53 | Implemented | 2025-04-14 | 1 | Yes | 53 | 53 |
| R3-06-3 | R3-06 | 2025-02-04 | Tune sand reclaim to cut new sand additions | Spent sand | Reduce/segregate |   | 70 | Declined |   | 0 | Yes | 0 | 0 |
| R3-07-1 | R3-07 | 2025-02-14 | Purge and off-color scrap to regrinder | Plastic purge | Match | RCV-4 | 105 | Implemented | 2025-04-21 | 1 | Yes | 105 | 105 |
| R3-07-2 | R3-07 | 2025-02-14 | Gaylord reuse loop with customers | OCC | Reduce/segregate |   | 16 | Declined |   | 0 | Yes | 0 | 0 |
| R3-07-3 | R3-07 | 2025-02-14 | Schedule color changes light to dark | Purge | Reduce/segregate |   | 14 | Implemented | 2025-10-27 | 0.6667 | Yes | 9.3333 | 9.3333 |
| R3-08-1 | R3-08 | 2024-11-26 | Pallet repair and return loop with supplier | Pallets | Reduce/segregate |   | 13 | Declined |   | 0 | Yes | 0 | 0 |
| R3-08-2 | R3-08 | 2024-11-26 | Bale corrugated from hardware deliveries | OCC | Reduce/segregate |   | 17 | Implemented | 2025-01-21 | 1 | Yes | 17 | 17 |
| R3-08-3 | R3-08 | 2024-11-26 | Segregate clean from finished wood scrap at the saws | Wood offcuts | Reduce/segregate |   | 22 | Implemented | 2025-01-29 | 1 | Yes | 22 | 22 |
| R3-09-1 | R3-09 | 2025-03-31 | Process organics to farm digester | Organics | Match | RCV-2 | 255 | Implemented | 2025-06-16 | 1 | Yes | 255 | 255 |
| R3-09-2 | R3-09 | 2025-03-31 | Switch ingredient bags to returnable totes | Bags/packaging | Reduce/segregate |   | 51 | Declined |   | 0 | Yes | 0 | 0 |
| R3-09-3 | R3-09 | 2025-03-31 | Bale corrugated at receiving dock | OCC | Reduce/segregate |   | 32 | In progress |   | 0 | Yes | 0 | 0 |
| R3-10-1 | R3-10 | 2025-03-03 | Pallet repair and return loop with supplier | Pallets | Reduce/segregate |   | 8 | Declined |   | 0 | Yes | 0 | 0 |
| R3-10-2 | R3-10 | 2025-03-03 | Evaporate rinse sludge water before haul-off | Sludge | Reduce/segregate |   | 6 | Implemented | 2025-04-25 | 1 | Yes | 6 | 6 |
| R3-11-1 | R3-11 | 2024-10-18 | Hardwood offcuts to pellet feedstock | Wood offcuts | Match | RCV-1 | 180 | Implemented | 2025-01-29 | 1 | Yes | 180 | 180 |
| R3-11-2 | R3-11 | 2024-10-18 | Segregate clean from finished wood scrap at the saws | Wood offcuts | Reduce/segregate |   | 12 | In progress |   | 0 | Yes | 0 | 0 |
| R3-12-1 | R3-12 | 2025-01-08 | Segregate core stock and trim by grade | Trim | Reduce/segregate |   | 36 | Declined |   | 0 | Yes | 0 | 0 |
| R3-12-2 | R3-12 | 2025-01-08 | Returnable cores with mill | Cores | Reduce/segregate |   | 32 | Implemented | 2025-02-11 | 1 | Yes | 32 | 32 |
| R3-12-3 | R3-12 | 2025-01-08 | Make-ready waste tracking by press | Make-ready | Reduce/segregate |   | 28 | Implemented | 2025-03-31 | 1 | Yes | 28 | 28 |
| R3-12-4 | R3-12 | 2025-01-08 | Bale film wrap | Film | Reduce/segregate |   | 31 | Implemented | 2025-03-04 | 1 | Yes | 31 | 31 |
| R3-13-1 | R3-13 | 2025-01-29 | Process organics to farm digester | Organics | Match | RCV-2 | 380 | Implemented | 2025-03-11 | 1 | Yes | 380 | 380 |
| R3-13-2 | R3-13 | 2025-01-29 | Switch ingredient bags to returnable totes | Bags/packaging | Reduce/segregate |   | 46 | Implemented | 2025-02-20 | 1 | Yes | 46 | 46 |
| R3-13-3 | R3-13 | 2025-01-29 | Dewater sludge before haul-off | Sludge | Reduce/segregate |   | 31 | In progress |   | 0 | Yes | 0 | 0 |
| R3-14-1 | R3-14 | 2024-11-20 | Clean sawdust and shavings to poultry bedding | Sawdust/shavings | Match | RCV-5 | 135 | Implemented | 2025-01-20 | 1 | Yes | 135 | 135 |
| R3-14-2 | R3-14 | 2024-11-20 | Re-nest panel cut lists to cut offcuts | Panel trim | Reduce/segregate |   | 14 | Deferred |   | 0 | Yes | 0 | 0 |
| R3-14-3 | R3-14 | 2024-11-20 | Pallet repair and return loop with supplier | Pallets | Reduce/segregate |   | 19 | Implemented | 2025-01-21 | 1 | Yes | 19 | 19 |
| R3-15-1 | R3-15 | 2024-09-09 | Return steel banding and dunnage to supplier | Dunnage | Reduce/segregate |   | 18 | Declined |   | 0 | Yes | 0 | 0 |
| R3-15-2 | R3-15 | 2024-09-09 | Segregate OCC and film from shop trash | OCC/film | Reduce/segregate |   | 18 | Declined |   | 0 | Yes | 0 | 0 |
| R3-16-1 | R3-16 | 2024-10-31 | Clean sawdust and shavings to poultry bedding | Sawdust/shavings | Match | RCV-5 | 40 | Implemented | 2024-12-16 | 1 | Yes | 40 | 40 |
| R3-16-2 | R3-16 | 2024-10-31 | Pallet repair and return loop with supplier | Pallets | Reduce/segregate |   | 22 | Implemented | 2025-08-25 | 0.8333 | Yes | 18.3333 | 18.3333 |
| R3-17-1 | R3-17 | 2024-12-09 | Regrind runners in-house at the press | Runners | Reduce/segregate |   | 18 | Implemented | 2025-01-09 | 1 | Yes | 18 | 18 |
| R3-17-2 | R3-17 | 2024-12-09 | Segregate film from mixed trash | Film | Reduce/segregate |   | 35 | Implemented | 2025-01-13 | 1 | Yes | 35 | 35 |
| R3-18-1 | R3-18 | 2024-11-11 | Process organics to farm digester | Organics | Match | RCV-2 | 170 | Implemented | 2024-12-18 | 1 | Yes | 170 | 170 |
| R3-18-2 | R3-18 | 2024-11-11 | Meter ingredient dumps at changeover | Organics | Reduce/segregate |   | 29 | Implemented | 2025-01-30 | 1 | Yes | 29 | 29 |
| R3-18-3 | R3-18 | 2024-11-11 | Dewater sludge before haul-off | Sludge | Reduce/segregate |   | 20 | Declined |   | 0 | Yes | 0 | 0 |
| R3-19-1 | R3-19 | 2025-01-29 | Cull block crushed to road base | Cull block | Match | RCV-6 | 225 | Implemented | 2025-03-11 | 1 | Yes | 225 | 225 |
| R3-19-2 | R3-19 | 2025-01-29 | Reclaim wash-out fines into mix | Fines | Reduce/segregate |   | 18 | Implemented | 2025-11-14 | 0.5833 | Yes | 10.5 | 10.5 |
| R3-20-1 | R3-20 | 2024-09-19 | Screen and reuse blast media | Spent media | Reduce/segregate |   | 8 | Implemented | 2024-12-17 | 1 | Yes | 8 | 8 |
| R3-20-2 | R3-20 | 2024-09-19 | Pallet repair and return loop with supplier | Pallets | Reduce/segregate |   | 15 | Declined |   | 0 | Yes | 0 | 0 |
| R3-20-3 | R3-20 | 2024-09-19 | Evaporate rinse sludge water before haul-off | Sludge | Reduce/segregate |   | 10 | Implemented | 2025-08-18 | 0.8333 | Yes | 8.3333 | 8.3333 |
| R3-20-4 | R3-20 | 2024-09-19 | Return steel banding and dunnage to supplier | Dunnage | Reduce/segregate |   | 19 | Implemented | 2024-12-02 | 1 | Yes | 19 | 19 |
| R3-21-1 | R3-21 | 2025-01-20 | Make-ready waste tracking by press | Make-ready | Reduce/segregate |   | 14 | Implemented | 2025-03-17 | 1 | Yes | 14 | 14 |
| R3-21-2 | R3-21 | 2025-01-20 | Returnable cores with mill | Cores | Reduce/segregate |   | 10 | In progress |   | 0 | Yes | 0 | 0 |
| R3-21-3 | R3-21 | 2025-01-20 | Segregate core stock and trim by grade | Trim | Reduce/segregate |   | 7 | Implemented | 2025-03-03 | 1 | Yes | 7 | 7 |

… (21 more rows in the original file)

**Sheet: 3,594 to 2,344**

| From the log total to the evaluated tons |   |   |
|---|---|---|
| Why the Implemented total in the log is not the program result. |   |   |
| Step | Tons per year | Why |
| Implemented total in the recommendations log | 3594 | Engineering estimates made at the time of the assessment, at full-year rates. Nobody measured them. |
| Less: part of the year not yet in place | -62.5 | Eight recommendations were implemented during FY26. The plan (Rev. 2) counts only the full months left in the year. |
| Less: claims at the plant left out of the analysis (R3-23) | -18.3333 | No usable FY24 baseline. |
| Claimed tons under the plan | 3513.17 | The denominator of the realization rate. |
| Less: claimed but not seen in the disposal records | -510.247 | Difference between the estimates and the measured drop per production hour. |
| Measured drop at participating plants, adjusted for hours worked | 3002.92 | FY24 intensity × FY26 hours − actual FY26 tons, with no comparison group. |
| Less: drop that comparison plants made without the program | -658.67 | Comparison plants cut intensity about 6% on their own. The program cannot claim that part. |
| Evaluated tons avoided in FY26 | 2344.25 | The program result. |
| Check: steps add to the evaluated figure (should be 0) | 0 |   |
| Evaluated tons as a share of the log total | 0.6523 |   |
| Log total minus evaluated tons | 1249.75 |   |
| Share of claimed tons that came from A+M plants | 0.884 |   |

**Sheet: Costs**

| Costs and cost per ton |   |   |   |   |   |
|---|---|---|---|---|---|
| All funding sources, FY25 and FY26. Evaluation and data collection left out, as the plan requires. Five-year life, no discounting. |   |   |   |   |   |
| Summary | A | A+M | Shared | Evaluation (excluded) | Total |
| Cost as booked | 57546.4 | 183462 | 67572.3 | 18742.5 | 327323 |
| Plants enrolled | 12 | 14 |   |   | 26 |
| Share of shared costs, by plants enrolled | 31187.2 | 36385.1 |   |   | 67572.3 |
| Program cost, evaluation left out | 88733.6 | 219847 |   |   | 308581 |
| Avoided tons, FY26 | 244.602 | 2099.65 |   |   | 2344.25 |
| Assumed life, years | 5 | 5 |   |   | 5 |
| Cost per ton, five-year life | 72.5534 | 20.9413 |   |   | 26.3266 |
| at the high end of the tons interval | 32.5419 | 14.2771 |   |   | 17.9376 |
| at the low end of the tons interval | no limit | 34.8083 |   |   | 44.277 |
| Cost per enrolled plant | 7394.47 | 15703.4 |   |   | 11868.5 |
| Years of savings needed to reach \$35 a ton | 10.3648 | 2.9916 |   |   | 3.7609 |
| FY26 tons needed to reach \$35 a ton over five years | 507.049 | 1256.27 |   |   | 1763.32 |
| Cost per ton in direct costs only, no shared costs | 47.0531 | 17.4755 |   |   |   |
| Reading the A column: its tons interval includes zero, so no upper limit can be put on cost per ton. |   |   |   |   |   |
| The A column carries the cost of all 12 enrolled plants but the tons of the 11 that could be measured. |   |   |   |   |   |
| Cost by category |   |   |   |   |   |
| Category | A | A+M | Shared |   |   |
| Assessment labor and follow-up visits | 29546.4 | 38094.7 | 0 |   |   |
| Match brokerage and lab work | 0 | 66867.2 | 0 |   |   |
| Equipment mini-grants | 28000 | 78500 | 0 |   |   |
| Outreach, management and travel | 0 | 0 | 67572.3 |   |   |
| Total | 57546.4 | 183462 | 67572.3 |   |   |
| Cost lines as received |   |   |   |   |   |
| Category | Account | Tier | Period | Amount |   |
| Assessment labor | 5110 | A | FY25 Q1 | 4226.14 |   |
| Assessment labor | 5110 | A+M | FY25 Q1 | 5653.52 |   |
| Match brokerage labor | 5120 | A+M | FY25 Q1 | 2160.85 |   |
| Mileage and travel | 5410 | Shared | FY25 Q1 | 860.98 |   |
| Outreach and enrollment | 5510 | Shared | FY25 Q1 | 8160.09 |   |
| Program management | 5610 | Shared | FY25 Q1 | 6320.32 |   |
| Evaluation and data collection | 5710 | Evaluation | FY25 Q1 | 1887.38 |   |
| Assessment labor | 5110 | A | FY25 Q2 | 7544.87 |   |
| Assessment labor | 5110 | A+M | FY25 Q2 | 8622.82 |   |
| Match brokerage labor | 5120 | A+M | FY25 Q2 | 9576.97 |   |
| Lab characterization of by-products | 5240 | A+M | FY25 Q2 | 6245.64 |   |
| Equipment mini-grants | 5310 | A | FY25 Q2 | 4000 |   |
| Equipment mini-grants | 5310 | A+M | FY25 Q2 | 12000 |   |
| Mileage and travel | 5410 | Shared | FY25 Q2 | 1603.25 |   |
| Outreach and enrollment | 5510 | Shared | FY25 Q2 | 2655.92 |   |
| Program management | 5610 | Shared | FY25 Q2 | 6408.91 |   |
| Evaluation and data collection | 5710 | Evaluation | FY25 Q2 | 1964.68 |   |
| Assessment labor | 5110 | A | FY25 Q3 | 8237.8 |   |
| Assessment labor | 5110 | A+M | FY25 Q3 | 10379.1 |   |
| Match brokerage labor | 5120 | A+M | FY25 Q3 | 11479.7 |   |
| Follow-up visits | 5130 | A | FY25 Q3 | 939.2 |   |
| Follow-up visits | 5130 | A+M | FY25 Q3 | 1185.49 |   |
| Lab characterization of by-products | 5240 | A+M | FY25 Q3 | 7847.04 |   |
| Equipment mini-grants | 5310 | A | FY25 Q3 | 11500 |   |
| Equipment mini-grants | 5310 | A+M | FY25 Q3 | 31000 |   |
| Mileage and travel | 5410 | Shared | FY25 Q3 | 1600.7 |   |
| Outreach and enrollment | 5510 | Shared | FY25 Q3 | 915.59 |   |
| Program management | 5610 | Shared | FY25 Q3 | 6713.72 |   |
| Evaluation and data collection | 5710 | Evaluation | FY25 Q3 | 1633.17 |   |
| Assessment labor | 5110 | A | FY25 Q4 | 2906.39 |   |
| Assessment labor | 5110 | A+M | FY25 Q4 | 3471.03 |   |
| Match brokerage labor | 5120 | A+M | FY25 Q4 | 12593.7 |   |
| Follow-up visits | 5130 | A | FY25 Q4 | 1664.04 |   |

… (34 more rows in the original file)

**Sheet: Balance**

| How alike were the groups in FY24? (plan section 3) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Plants in the analysis only. |   |   |   |   |   |   |   |   |
| Sector mix (number of plants) |   |   |   |   |   |   |   |   |
| Sector | A | A+M | All participants | Comparison |   |   |   |   |
| Food | 1 | 4 | 5 | 5 |   |   |   |   |
| Foundry | 0 | 2 | 2 | 1 |   |   |   |   |
| Metal fab | 5 | 0 | 5 | 5 |   |   |   |   |
| Paper/print | 2 | 0 | 2 | 2 |   |   |   |   |
| Plastics | 1 | 2 | 3 | 2 |   |   |   |   |
| Stone/concrete | 0 | 1 | 1 | 1 |   |   |   |   |
| Wood | 2 | 5 | 7 | 7 |   |   |   |   |
| Total | 11 | 14 | 25 | 23 |   |   |   |   |
| Size and intensity |   |   |   |   |   |   |   |   |
| FY24 measure | A | A+M | All participants | Comparison |   |   |   |   |
| Median production employees (from roster; not shown by plant) | 31 | 43 | 39 | 38 |   |   |   |   |
| Average production hours | 69073.2 | 89666.3 | 80605.3 | 77714.2 |   |   |   |   |
| Geometric mean intensity, tons per 1,000 hours | 3.2618 | 6.2621 | 4.6999 | 4.4518 |   |   |   |   |
| Average FY24 tons, complete months | 247.756 | 598.826 | 444.355 | 397.121 |   |   |   |   |
| Tests: was intensity different in FY24, and was it already moving differently? |   |   |   |   |   |   |   |   |
| Comparison | Difference, log | Std. error | Welch df | t critical (90%) | Difference, % | 90% low, % | 90% high, % | p-value |
| FY24 intensity: all participants vs comparison | 0.0542 | 0.1788 | 45.7137 | 1.6789 | 0.0557 | -0.218 | 0.4253 | 0.763 |
| FY24 intensity: A vs comparison | -0.311 | 0.2146 | 21.3193 | 1.7196 | -0.2673 | -0.4934 | 0.0597 | 0.1618 |
| FY24 intensity: A+M vs comparison | 0.3412 | 0.1875 | 31.6359 | 1.6945 | 0.4067 | 0.0238 | 0.9326 | 0.0782 |
| FY24 intensity: A+M vs A | 0.6522 | 0.2193 | 20.3563 | 1.7233 | 0.9198 | 0.3157 | 1.8015 | 0.0074 |
| H1 to H2 change: all participants vs comparison | -0.0381 | 0.0294 | 45.5484 | 1.679 | -0.0374 | -0.0838 | 0.0113 | 0.2011 |
| H1 to H2 change: A vs comparison | -0.057 | 0.0293 | 28.747 | 1.6996 | -0.0554 | -0.1013 | -0.0072 | 0.0616 |
| H1 to H2 change: A+M vs comparison | -0.0233 | 0.039 | 23.9451 | 1.711 | -0.0231 | -0.0861 | 0.0443 | 0.5552 |
| What this shows |   |   |   |   |   |   |   |   |
| Taken together, participants looked like comparison plants in FY24: similar size, similar intensity, broadly similar sector mix (foundries are 2 of 25 against 1 of 23). |   |   |   |   |   |   |   |   |
| The tiers did not look like each other. A+M plants sent nearly twice as many tons per hour to landfill as A plants, so the A+M vs A contrast is not like for like. |   |   |   |   |   |   |   |   |
| A plants were already falling relative to comparison plants during FY24, before any service. Part of their later drop may be that earlier trend. |   |   |   |   |   |   |   |   |

**Sheet: Robustness**

| Robustness checks and extra sensitivity checks |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The first block is required by the plan. The second block was added to test the tier result. |   |   |   |   |   |   |   |
| Required by the plan | n, first | n, second | Effect, % | 90% low, % | 90% high, % | p-value | Note |
| Main result, program | 25 | 23 | -0.1822 | -0.2536 | -0.104 | 0.0006 |   |
| A | 11 | 23 | -0.0746 | -0.1679 | 0.0293 | 0.2231 |   |
| A+M | 14 | 23 | -0.2579 | -0.3315 | -0.1763 | 0.0001 |   |
| Monthly panel regression, program |   |   | -0.1824 | -0.255 | -0.1027 | 0.0007 | 1,143 plant-months; plant and calendar-month effects |
| A |   |   | -0.0745 | -0.1658 | 0.0268 | 0.2174 |   |
| A+M |   |   | -0.2582 | -0.3305 | -0.178 | 0 |   |
| Rank test (Mann-Whitney), program |   |   |   |   |   | 0.0005 | p-value only; worked below |
| A |   |   |   |   |   | 0.1618 |   |
| A+M |   |   |   |   |   | 0 |   |
| Foundries left out, program | 23 | 22 | -0.1597 | -0.2307 | -0.0821 | 0.0019 |   |
| A | 11 | 22 | -0.0762 | -0.1706 | 0.0288 | 0.2189 |   |
| A+M | 12 | 22 | -0.2295 | -0.3007 | -0.1511 | 0.0001 |   |
| Extra checks on the tier result | n, first | n, second | Effect, % | 90% low, % | 90% high, % | p-value | Note |
| Adjusted for the FY24 half-year trend: A |   |   | -0.045 | -0.1401 | 0.0608 | 0.4656 | Least squares on tier and the plant’s own H1 to H2 change |
| A+M |   |   | -0.2483 | -0.3165 | -0.1733 | 0 |   |
| Adjusted for sector: A |   |   | -0.1033 | -0.1968 | 0.0011 | 0.1033 | Least squares on tier and sector |
| A+M |   |   | -0.2287 | -0.3039 | -0.1455 | 0.0001 |   |
| Volume-basis plants left out: A | 9 | 17 | -0.0246 | -0.141 | 0.1076 | 0.7359 | Tons for these plants are converted from container volume |
| A+M | 13 | 17 | -0.2403 | -0.3213 | -0.1497 | 0.0003 |   |
| Excluded plants put back in: A | 12 | 24 | -0.071 | -0.1583 | 0.0253 | 0.213 | R3-23 (7 months of FY24) and NC-19 (5 months of FY26) |
| A+M | 14 | 24 | -0.2595 | -0.3321 | -0.1791 | 0 |   |
| Range of the tier estimates across every check above |   |   |   |   |   |   |   |
| A: smallest and largest reduction |   |   | 0.0246 | 0.1033 |   |   |   |
| A+M: smallest and largest reduction |   |   | 0.2287 | 0.2595 |   |   |   |
| A: number of these checks, rank test included, with p below 0.10 |   |   | 0 |   |   |   |   |
| Rank test working |   |   |   |   |   |   |   |
| Contrast | n, first | n, second | U | Mean of U | SD of U | p-value | Note |
| All participants vs comparison | 25 | 23 | 118 | 287.5 | 48.4553 | 0.0005 | U = number of participant-comparison pairs where the participant fell less |
| A vs comparison | 11 | 23 | 88 | 126.5 | 27.1646 | 0.1618 |   |
| A+M vs comparison | 14 | 23 | 30 | 161 | 31.9322 | 0 |   |
| Facility | Log change | Comparison plants with a lower value |   |   |   |   |   |
| R3-03 | -0.3924 | 1 |   |   |   |   |   |
| R3-05 | -0.1996 | 4 |   |   |   |   |   |
| R3-08 | -0.1138 | 9 |   |   |   |   |   |
| R3-10 | 0.154 | 19 |   |   |   |   |   |
| R3-12 | -0.2293 | 4 |   |   |   |   |   |
| R3-15 | -0.2401 | 4 |   |   |   |   |   |
| R3-17 | 0.1472 | 19 |   |   |   |   |   |
| R3-20 | -0.088 | 11 |   |   |   |   |   |
| R3-21 | -0.1984 | 4 |   |   |   |   |   |
| R3-23 |   |   |   |   |   |   |   |
| R3-24 | -0.2787 | 2 |   |   |   |   |   |
| R3-25 | -0.0844 | 11 |   |   |   |   |   |
| R3-01 | -0.3288 | 1 |   |   |   |   |   |
| R3-02 | -0.271 | 2 |   |   |   |   |   |
| R3-04 | -0.2417 | 3 |   |   |   |   |   |
| R3-06 | -0.3971 | 1 |   |   |   |   |   |
| R3-07 | -0.3006 | 2 |   |   |   |   |   |
| R3-09 | -0.2818 | 2 |   |   |   |   |   |
| R3-11 | -0.2598 | 2 |   |   |   |   |   |
| R3-13 | -0.5359 | 0 |   |   |   |   |   |
| R3-14 | -0.1389 | 8 |   |   |   |   |   |
| R3-16 | -0.2137 | 4 |   |   |   |   |   |
| R3-18 | -0.3812 | 1 |   |   |   |   |   |
| R3-19 | -0.6779 | 0 |   |   |   |   |   |
| R3-22 | -0.7939 | 0 |   |   |   |   |   |
| R3-26 | -0.2079 | 4 |   |   |   |   |   |

**Sheet: Adjustments**

| Adjustments and exclusions |   |   |   |   |
|---|---|---|---|---|
| Everything that was removed from, or missing in, the disposal file. |   |   |   |   |
| 1. Confirmed non-routine loads, subtracted from that month’s tons |   |   |   |   |
| Facility | Month | Tons removed | What it was | Effect on the analysis |
| NC-03 | 2025-02-01 | 22.7 | Dust collector and ductwork tear-out | FY25 only; no effect on the FY24 to FY26 comparison |
| NC-07 | 2024-01-01 | 28.3 | Old racking and obsolete inventory cleared out | Lowers FY24 baseline |
| NC-14 | 2025-10-01 | 14.5 | Concrete and debris from pit removal | Lowers FY26 |
| R3-05 | 2026-03-01 | 41.6 | Roof tear-off | Lowers FY26 |
| R3-16 | 2023-08-01 | 19.4 | Water-damaged stock after the August storm | Lowers FY24 baseline |
| Total |   | 126.5 |   |   |
| Source: data coordinator’s handoff note of July 13, 2026; each load confirmed with the plant. Weights are scale tickets, or the hauler’s container conversion for volume-basis plants. |   |   |   |   |
| 2. Plants left out of the analysis (fewer than 9 complete months in FY24 or FY26) |   |   |   |   |
| Facility | Tier | Complete months FY24 / FY26 | Reason | Consequence |
| R3-23 | A | 7 / 12 | Shared a dumpster with a neighbor until December 2023, so no separate weights for July to November 2023 | Tier A is analyzed on 11 of 12 plants. Its claims are left out; its share of tier A cost stays in, because the plan divides by plants enrolled. |
| NC-19 | Comparison | 12 / 5 | Plant closed in November 2025 | Comparison group is 23 of 24 plants. |
| 3. Incomplete months, left out and not filled in |   |   |   |   |
| Facility | Month | Missing | Reason in the file | In a plant that is analyzed? |
| R3-03 | 2024-10-01 | Hours | Hours not reported | Yes |
| R3-09 | 2023-12-01 | Tons | No ticket file from hauler | Yes |
| R3-12 | 2025-11-01 | Tons | No ticket file from hauler | Yes |
| R3-18 | 2025-09-01 | Hours | Hours not reported | Yes |
| R3-20 | 2024-05-01 | Tons | No ticket file from hauler | Yes |
| R3-23 | 2023-07-01 | Tons | Shared dumpster, no separate weights | No |
| R3-23 | 2023-08-01 | Tons | Shared dumpster, no separate weights | No |
| R3-23 | 2023-09-01 | Tons | Shared dumpster, no separate weights | No |
| R3-23 | 2023-10-01 | Tons | Shared dumpster, no separate weights | No |
| R3-23 | 2023-11-01 | Tons | Shared dumpster, no separate weights | No |
| NC-02 | 2024-04-01 | Tons | No ticket file from hauler | Yes |
| NC-11 | 2026-01-01 | Tons | No ticket file from hauler | Yes |
| NC-11 | 2026-02-01 | Tons | No ticket file from hauler | Yes |
| NC-16 | 2023-10-01 | Hours | Hours not reported | Yes |
| NC-21 | 2025-12-01 | Hours | Hours not reported | Yes |
| 4. Judgments made in applying the plan |   |   |   |   |
| 1. | Plants whose hauler converts container volume to tons (basis V) are used as reported, per the plan. The same conversion factors were used all three years. Dropping them is tested on the Robustness sheet. |   |   |   |
| 2. | Intervals for the realization rate and cost per ton are not called for in the plan. They are the tons interval divided through, holding claims and costs fixed. |   |   |   |
| 3. | Panel regression: “month” is read as calendar month (24 separate month effects), not month of the year. |   |   |   |
| 4. | The partial month of November 2025 at NC-19 was left as reported; the plant is excluded either way. |   |   |   |

**Sheet: Monthly**

| Monthly disposal file, with adjustments applied |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| All 1,793 plant-months received. Short tons to landfill; production hours, all shifts. |   |   |   |   |   |   |   |   |   |   |   |
| Facility | Month | Fiscal year | FY half | Tons reported | Production hours | Non-routine tons | Complete month? (1 = yes) | Tons used | Hours used | Weight basis | Remark |
| R3-01 | 2023-07-01 | FY24 | H1 | 52.48 | 9252 | 0 | 1 | 52.48 | 9252 | S |   |
| R3-01 | 2023-08-01 | FY24 | H1 | 61.64 | 11790 | 0 | 1 | 61.64 | 11790 | S |   |
| R3-01 | 2023-09-01 | FY24 | H1 | 53.86 | 9544 | 0 | 1 | 53.86 | 9544 | S |   |
| R3-01 | 2023-10-01 | FY24 | H1 | 56.55 | 10824 | 0 | 1 | 56.55 | 10824 | S |   |
| R3-01 | 2023-11-01 | FY24 | H1 | 46.79 | 9366 | 0 | 1 | 46.79 | 9366 | S |   |
| R3-01 | 2023-12-01 | FY24 | H1 | 37.75 | 8890 | 0 | 1 | 37.75 | 8890 | S |   |
| R3-01 | 2024-01-01 | FY24 | H2 | 41.43 | 10398 | 0 | 1 | 41.43 | 10398 | S |   |
| R3-01 | 2024-02-01 | FY24 | H2 | 38.98 | 9594 | 0 | 1 | 38.98 | 9594 | S |   |
| R3-01 | 2024-03-01 | FY24 | H2 | 44 | 9926 | 0 | 1 | 44 | 9926 | S |   |
| R3-01 | 2024-04-01 | FY24 | H2 | 56.16 | 10543 | 0 | 1 | 56.16 | 10543 | S |   |
| R3-01 | 2024-05-01 | FY24 | H2 | 41.94 | 10334 | 0 | 1 | 41.94 | 10334 | S |   |
| R3-01 | 2024-06-01 | FY24 | H2 | 49.71 | 9242 | 0 | 1 | 49.71 | 9242 | S |   |
| R3-01 | 2024-07-01 | FY25 | H1 | 46.02 | 10126 | 0 | 1 | 46.02 | 10126 | S |   |
| R3-01 | 2024-08-01 | FY25 | H1 | 47.81 | 10107 | 0 | 1 | 47.81 | 10107 | S |   |
| R3-01 | 2024-09-01 | FY25 | H1 | 51.87 | 9044 | 0 | 1 | 51.87 | 9044 | S |   |
| R3-01 | 2024-10-01 | FY25 | H1 | 50.87 | 10359 | 0 | 1 | 50.87 | 10359 | S |   |
| R3-01 | 2024-11-01 | FY25 | H1 | 40.56 | 9042 | 0 | 1 | 40.56 | 9042 | S |   |
| R3-01 | 2024-12-01 | FY25 | H1 | 41.38 | 8701 | 0 | 1 | 41.38 | 8701 | S |   |
| R3-01 | 2025-01-01 | FY25 | H2 | 41.36 | 10096 | 0 | 1 | 41.36 | 10096 | S |   |
| R3-01 | 2025-02-01 | FY25 | H2 | 50.43 | 9145 | 0 | 1 | 50.43 | 9145 | S |   |
| R3-01 | 2025-03-01 | FY25 | H2 | 48.22 | 9021 | 0 | 1 | 48.22 | 9021 | S |   |
| R3-01 | 2025-04-01 | FY25 | H2 | 46.53 | 9992 | 0 | 1 | 46.53 | 9992 | S |   |
| R3-01 | 2025-05-01 | FY25 | H2 | 56.23 | 10121 | 0 | 1 | 56.23 | 10121 | S |   |
| R3-01 | 2025-06-01 | FY25 | H2 | 41.08 | 9024 | 0 | 1 | 41.08 | 9024 | S |   |
| R3-01 | 2025-07-01 | FY26 | H1 | 37.77 | 9797 | 0 | 1 | 37.77 | 9797 | S |   |
| R3-01 | 2025-08-01 | FY26 | H1 | 34.17 | 9564 | 0 | 1 | 34.17 | 9564 | S |   |
| R3-01 | 2025-09-01 | FY26 | H1 | 38.89 | 9519 | 0 | 1 | 38.89 | 9519 | S |   |
| R3-01 | 2025-10-01 | FY26 | H1 | 34.11 | 9905 | 0 | 1 | 34.11 | 9905 | S |   |
| R3-01 | 2025-11-01 | FY26 | H1 | 25.78 | 7777 | 0 | 1 | 25.78 | 7777 | S |   |
| R3-01 | 2025-12-01 | FY26 | H1 | 25.25 | 8383 | 0 | 1 | 25.25 | 8383 | S |   |
| R3-01 | 2026-01-01 | FY26 | H2 | 32.11 | 9082 | 0 | 1 | 32.11 | 9082 | S |   |
| R3-01 | 2026-02-01 | FY26 | H2 | 25.3 | 9019 | 0 | 1 | 25.3 | 9019 | S |   |
| R3-01 | 2026-03-01 | FY26 | H2 | 32.95 | 9234 | 0 | 1 | 32.95 | 9234 | S |   |
| R3-01 | 2026-04-01 | FY26 | H2 | 28.55 | 8797 | 0 | 1 | 28.55 | 8797 | S |   |
| R3-01 | 2026-05-01 | FY26 | H2 | 34.19 | 8531 | 0 | 1 | 34.19 | 8531 | S |   |
| R3-01 | 2026-06-01 | FY26 | H2 | 32.66 | 9601 | 0 | 1 | 32.66 | 9601 | S |   |
| R3-02 | 2023-07-01 | FY24 | H1 | 28.04 | 4245 | 0 | 1 | 28.04 | 4245 | S |   |
| R3-02 | 2023-08-01 | FY24 | H1 | 28.47 | 4901 | 0 | 1 | 28.47 | 4901 | S |   |
| R3-02 | 2023-09-01 | FY24 | H1 | 26.57 | 4280 | 0 | 1 | 26.57 | 4280 | S |   |
| R3-02 | 2023-10-01 | FY24 | H1 | 34.56 | 4891 | 0 | 1 | 34.56 | 4891 | S |   |
| R3-02 | 2023-11-01 | FY24 | H1 | 30.87 | 4258 | 0 | 1 | 30.87 | 4258 | S |   |
| R3-02 | 2023-12-01 | FY24 | H1 | 29.6 | 3781 | 0 | 1 | 29.6 | 3781 | S |   |
| R3-02 | 2024-01-01 | FY24 | H2 | 36.01 | 4666 | 0 | 1 | 36.01 | 4666 | S |   |
| R3-02 | 2024-02-01 | FY24 | H2 | 32.96 | 4244 | 0 | 1 | 32.96 | 4244 | S |   |
| R3-02 | 2024-03-01 | FY24 | H2 | 25.45 | 4172 | 0 | 1 | 25.45 | 4172 | S |   |
| R3-02 | 2024-04-01 | FY24 | H2 | 31.83 | 4585 | 0 | 1 | 31.83 | 4585 | S |   |
| R3-02 | 2024-05-01 | FY24 | H2 | 45.15 | 4651 | 0 | 1 | 45.15 | 4651 | S |   |
| R3-02 | 2024-06-01 | FY24 | H2 | 28.23 | 4072 | 0 | 1 | 28.23 | 4072 | S |   |
| R3-02 | 2024-07-01 | FY25 | H1 | 34.65 | 4530 | 0 | 1 | 34.65 | 4530 | S |   |
| R3-02 | 2024-08-01 | FY25 | H1 | 31.71 | 4564 | 0 | 1 | 31.71 | 4564 | S |   |
| R3-02 | 2024-09-01 | FY25 | H1 | 31.89 | 4267 | 0 | 1 | 31.89 | 4267 | S |   |
| R3-02 | 2024-10-01 | FY25 | H1 | 32.5 | 4605 | 0 | 1 | 32.5 | 4605 | S |   |
| R3-02 | 2024-11-01 | FY25 | H1 | 25.59 | 3943 | 0 | 1 | 25.59 | 3943 | S |   |
| R3-02 | 2024-12-01 | FY25 | H1 | 27.22 | 3965 | 0 | 1 | 27.22 | 3965 | S |   |
| R3-02 | 2025-01-01 | FY25 | H2 | 37.55 | 4693 | 0 | 1 | 37.55 | 4693 | S |   |
| R3-02 | 2025-02-01 | FY25 | H2 | 31.31 | 4129 | 0 | 1 | 31.31 | 4129 | S |   |
| R3-02 | 2025-03-01 | FY25 | H2 | 28.47 | 4294 | 0 | 1 | 28.47 | 4294 | S |   |

… (1,736 more rows in the original file)

… (3 more sheets in the original file: Bootstrap, Panel, Regression data)

## RRP\_C3\_Results\_Memo.docx

[Open the file](output/RRP_C3_Results_Memo.docx) · Word document, 137 KB

**To:** Amanda Oliver, Blue Juniata Foundation  
**From:** Kwame Mensah, Shade Mountain Resource Partnership  
**Date:** July 22, 2026  
**Subject:** Residuals Reuse Program, Cohort 3 evaluation (Grant 24-117)

#### The short answer

**Put the Cohort 4 money into Assessment + Match, and do not pay for Assessment-only as its own tier again.** One condition: a match needs a by-product that someone will take. Fund plants that have one, and size the cohort to the number you can find.

- **The program worked overall.** Participating plants cut landfill waste per hour of production 18% more than similar plants that did not join. That kept about 2,340 tons out of landfill in the year that ended June 30, 2026.

- **Assessment + Match produced 90% of those tons.** The Assessment-only result was too small to tell apart from no effect, and each ton cost about twice the target.

- **We met two of our four targets and missed two.** We fell short on total tons, and on how much of our own estimates came true.

- **This is not proof that assessments do nothing.** The group was small, and plants picked their own tier.

|                    | **Plants enrolled** | **Extra cut in waste per production hour** | **Tons kept out, FY26** | **Cost per plant** | **Cost per ton\*** |
|--------------------|---------------------|--------------------------------------------|-------------------------|--------------------|--------------------|
| Assessment only    | 12                  | 7% (could be zero)                         | 245                     | \$7,400            | \$73               |
| Assessment + Match | 14                  | 26%                                        | 2,100                   | \$15,700           | \$21               |
| **Whole program**  | **26**              | **18%**                                    | **2,344**               | **\$11,900**       | **\$26**           |

\*Assumes each year’s savings last five years. Target: \$35 or less. Costs are from all funding sources, not only the Foundation, and leave out evaluation. One Assessment-only plant is in the costs but could not be measured.

#### Results against the grant targets

| **Target**                                         | **Result** | **90% interval**    | **Verdict**             |
|----------------------------------------------------|------------|---------------------|-------------------------|
| Cut in disposal intensity: 15% or more             | 18.2%      | 10.4% to 25.4%      | **Met**                 |
| Landfill tons avoided in FY26: 2,500 or more       | 2,344      | 1,394 to 3,441      | **Missed, by 156 tons** |
| Realization rate (avoided ÷ claimed): 0.75 or more | 0.67       | 0.40 to 0.98†       | **Missed**              |
| Cost per ton, five-year life: \$35 or less         | \$26.33    | \$17.94 to \$44.28† | **Met**                 |

†The plan does not call for these two. They are the tons interval carried through, with claims and costs held fixed.

FY24 (July 2023 to June 2024) is the baseline and FY26 the evaluation year. Verdicts use the point estimate, as the plan requires. All four targets fall inside their intervals, so none of the four is settled: the two we met could be misses, and the two we missed could be hits. That the program cut disposal at all is much firmer (p = 0.0006).

#### Is Assessment-only worth paying for again?

**Not on this evidence.** Its plants cut intensity 7.5% more than comparison plants, with a 90% interval running from a 16.8% cut to a 2.9% increase (p = 0.22). In tons, that is 245, with an interval from −38 to 545. To reach \$35 a ton, the savings would have to last more than ten years. Two details weaken it further. These plants were already falling about 5.5% relative to comparison plants during FY24, before any service. And 25 of the 245 tons came from a plant that declined every recommendation.

Assessment + Match cut intensity 25.8% (17.6% to 33.1%, p \< 0.001) and met the \$35 target across its whole interval (\$14 to \$35). Its cut was 19.8% deeper than Assessment-only’s (9.4% to 29.1%, p = 0.005). All 14 recommended matches were implemented.

Three things the numbers cannot tell you:

- **That assessments do nothing.** With 11 plants, we would often miss a true cut smaller than about 15%.

- **That Assessment-only plants would have done as well with a match.** Plants chose their tier, partly on whether they had a by-product a receiver would take. Assessment + Match plants also started with nearly twice the waste per production hour.

- **That the match alone made the difference.** Assessment + Match plants also received more equipment grant money, about \$5,600 a plant against \$2,300.

Figure 1. Every Assessment + Match plant beat the comparison average; Assessment-only was mixed

(picture: Bar chart of change in landfill tons per production hour from FY24 to FY26 for 48 plants in three groups. Averages: comparison minus 6 percent, Assessment only minus 13 percent, Assessment + Match minus 30 percent.)

Change in landfill tons per 1,000 production hours. One bar per plant, by facility ID. Dashed line: group average (geometric mean).

#### Why the number is 2,344 tons and not 3,594

**The evaluated result is 2,344 tons in FY26.** You may also hear 3,594 tons a year, which we have quoted from our recommendations log. That figure adds up engineering estimates made when each plant was assessed. It was never measured, and it should not be used as the program’s result.

| **From the log to the result**                                                   | **Tons**  |
|----------------------------------------------------------------------------------|-----------|
| Log total for recommendations marked Implemented                                 | 3,594     |
| Changes made partway through FY26 (63), and one plant we could not measure (18)  | −81       |
| **Claimed tons under the plan**                                                  | **3,513** |
| Claimed, but not found in the disposal records                                   | −510      |
| **Measured drop at participating plants, adjusted for hours worked**             | **3,003** |
| Drop we would have expected anyway: comparison plants fell about 6% on their own | −659      |
| **Evaluated tons avoided**                                                       | **2,344** |

We can see the 510-ton gap but cannot say which estimates were too high. The shortfall is similar in both tiers (realization rates of 0.60 and 0.68).

#### How far to trust these results

- **The overall result holds up.** Participants and comparison plants were alike in FY24 in size, sector mix and intensity (4.7 and 4.5 tons per 1,000 hours). Participants’ intensity drifted down 3.7% more during FY24, which is within the range of chance (−8.4% to +1.1%). A monthly panel regression gives the same 18.2% (10.3% to 25.5%), a rank test agrees (p = 0.0005), and leaving out foundries gives 16.0% (8.2% to 23.1%).

- **So does the tier result.** Across every check, Assessment-only came out between 2% and 10% and was never clearly different from zero. Assessment + Match stayed between 23% and 26%.

- **Plants were not assigned at random.** Those that enrolled may have been readier to change, which would flatter the program.

- **The tons are concentrated.** Two foundries account for 33%. Four food plants that send organics to a single digester account for 30%. Losing either would hurt.

- **We have measured one year, not five.** Savings must last about 3.8 years for the program to reach \$35 a ton, and 3.0 years for Assessment + Match.

- **Data limits are small.** Two of 50 plants lacked enough months and were left out (R3-23 and NC-19, which closed). We removed five confirmed one-time loads. Nine plants’ tons are converted from container volume. We ran the program and also evaluated it; the workbook lets anyone recheck us.

#### What this means for Cohort 4

1.  **Fund Assessment + Match, and screen first.** Confirm a usable by-product and a likely receiver before a plant enrolls. At about \$15,700 a plant, the count of such plants should set the budget. We do not have that count yet.

2.  **Do not move Assessment-only plants across by default.** If your board wants to serve plants with nothing to match, treat it as a trial with enough plants to give a clear answer.

3.  **Discount the estimates.** Plan on about two-thirds of what the recommendations log promises.

4.  **Check Cohort 3 again after FY27.** That would test the five-year assumption. We should also look for a second outlet for the food plants.
