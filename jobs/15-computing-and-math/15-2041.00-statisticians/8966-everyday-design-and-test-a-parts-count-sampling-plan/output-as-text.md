# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MRO\_sample\_workbook\_2026.xlsx

[Open the file](output/MRO_sample_workbook_2026.xlsx) · Excel workbook, 1.3 MB

**Sheet: Strata and allocation**

| MRO count, December 2026: strata and allocation |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Owned lines in the 12/9/2026 on-hand file, stratified on book quantity × unit cost. Consignment lines are excluded. |   |   |   |   |   |   |   |   |   |
| Stratum | 12/9 book value of the line | Lines in stratum | Book value | Dec 2025 std. dev. of (count − book), \$ | Optimum split of the 540 sampled lines | Lines to count | Weight (lines ÷ counted) | Chance of selection | Share of planned variance |
| T1 | \$10,000 and over | 204 | 3,064,470.07 | count all | – | 204 | 1 | 1 | 0 |
| T2 | Negative balance | 9 | -2779.74 | count all | – | 9 | 1 | 1 | 0 |
| S0 | \$0 (zero balance) | 408 | 0 | 326.79 | 35.2564 | 40 | 10.2 | 0.098 | 0.0573 |
| S1 | \$0.01 – \$399.99 | 3286 | 669413 | 37.53 | 32.6103 | 40 | 82.15 | 0.0122 | 0.0537 |
| S2 | \$400 – \$899.99 | 2319 | 1,443,078.25 | 87.85 | 53.8705 | 55 | 42.1636 | 0.0237 | 0.1053 |
| S3 | \$900 – \$1,599.99 | 1740 | 2,118,170.85 | 149.85 | 68.9469 | 70 | 24.8571 | 0.0402 | 0.1332 |
| S4 | \$1,600 – \$2,599.99 | 1226 | 2,526,731.83 | 271.69 | 88.0791 | 85 | 14.4235 | 0.0693 | 0.1736 |
| S5 | \$2,600 – \$3,999.99 | 886 | 2,859,112.50 | 360.36 | 84.4266 | 80 | 11.075 | 0.0903 | 0.1657 |
| S6 | \$4,000 – \$6,199.99 | 611 | 3,010,234.09 | 578.63 | 93.487 | 90 | 6.7889 | 0.1473 | 0.1693 |
| S7 | \$6,200 – \$9,999.99 | 399 | 3,074,220.47 | 789.74 | 83.3232 | 80 | 4.9875 | 0.2005 | 0.1418 |
|   | Count-all lines | 213 | 3,061,690.33 |   |   | 213 |   |   |   |
|   | Sampled strata | 10875 | 15,700,960.55 |   |   | 540 |   |   |   |
|   | All owned lines | 11088 | 18,762,650.88 |   |   | 753 |   |   |   |
| Planned precision this year |   |   |   |   |   |   |   |   |   |
| Planned half-width, 95%, \$ |   |   | 163936 |   |   |   |   |   |   |
| Owned book value, 12/9 |   |   | 18,762,650.88 |   |   |   |   |   |   |
| Planned half-width as % of owned book value |   |   | 0.0087 |   |   |   |   |   |   |
| Requirement |   |   | 0.01 |   |   |   |   |   |   |
| Crew limit (lines) |   |   | 800 |   |   |   |   |   |   |
| Lines on the count list |   |   | 753 |   |   |   |   |   |   |
| Left for lines added or newly \$10,000+/negative by the lock |   |   | 47 |   |   |   |   |   |   |
| How the allocation was set: the 540 were split in proportion to lines × last year’s standard deviation (column F), then raised to a minimum of 40 and rounded to the nearest 5. |   |   |   |   |   |   |   |   |   |
| The two count-all strata have no sampling error, so they carry a weight of 1. |   |   |   |   |   |   |   |   |   |
| Lines by storeroom |   |   |   |   |   |   |   |   |   |
| Code | Storeroom | Owned lines | Book value | Lines on count list | Of which count-all | Of which sampled |   |   |   |
| AMN | Amnicola Hwy Tile Plant | 1729 | 3,068,284.89 | 144 | 33 | 111 |   |   |   |
| DL1 | Dalton Tufting No. 1 | 2141 | 3,844,983.27 | 144 | 45 | 99 |   |   |   |
| DL2 | Dalton Dyeing &amp; Finishing | 1853 | 3,189,264.90 | 126 | 40 | 86 |   |   |   |
| CAL | Calhoun Extrusion | 1602 | 2,572,375.36 | 95 | 27 | 68 |   |   |   |
| CHW | Chatsworth Backing &amp; Coating | 1263 | 2,092,671.63 | 84 | 25 | 59 |   |   |   |
| RNG | Ringgold Distribution Center | 414 | 563366 | 22 | 9 | 13 |   |   |   |
| DAY | Dayton Yarn | 784 | 1,348,301.08 | 57 | 13 | 44 |   |   |   |
| LAF | LaFayette Yarn | 693 | 1,008,588.47 | 34 | 9 | 25 |   |   |   |
| SCT | Scottsboro Rug | 609 | 1,074,815.30 | 47 | 12 | 35 |   |   |   |
|   | All nine | 11088 | 18,762,650.88 | 753 | 213 | 540 |   |   |   |

**Sheet: Test results**

| Test of the design on the December 2025 full count |   |   |   |   |
|---|---|---|---|---|
| The same strata, lines per stratum, estimator and interval, drawn 10,000 times from last year’s 10,916 owned lines. Every run is on the Test runs tab. |   |   |   |   |
| Measure | Result | Requirement |   |   |
| Owned book value, Dec 2025 | 18,027,784.38 |   |   |   |
| Owned counted value, Dec 2025 (the right answer) | 17,930,538.45 |   |   |   |
| Repeat samples | 10000 | 2,000 or more |   |   |
| Average estimate | 17,930,339.79 |   |   |   |
| Bias: average estimate − counted value, \$ | -198.662 | shown |   |   |
| Bias, % of counted value | -0 | shown |   |   |
| Average interval half-width, \$ | 159854 |   |   |   |
| Average interval half-width, % of book value | 0.0089 | 1.0% or better |   |   |
| Intervals that contain the counted value | 0.9475 | 93% or better |   |   |
| Missed because the whole interval was too high | 0.0377 |   |   |   |
| Missed because the whole interval was too low | 0.0148 |   |   |   |
| Runs whose own half-width came out over 1.0% | 0.2216 | see plan, section 6 |   |   |
| 90th percentile of the half-width, % of book value | 0.0108 |   |   |   |
| How many lines is enough? Same rules at other sample sizes (10,000 runs each) |   |   |   |   |
| Sampled lines | On the list this year (with 213 count-all) | Average half-width | Coverage | Runs over 1.0% |
| 400 | 613 | 0.0105 | 0.9394 | 0.594 |
| 440 | 653 | 0.01 | 0.9468 | 0.501 |
| 480 | 693 | 0.0095 | 0.9477 | 0.387 |
| 500 | 713 | 0.0092 | 0.9437 | 0.32 |
| 520 | 733 | 0.009 | 0.9487 | 0.263 |
| 540 | 753 | 0.0089 | 0.9475 | 0.222 |
| 560 | 773 | 0.0087 | 0.9462 | 0.181 |
| The plan uses 540 (shaded). |   |   |   |   |
| Checks on how far the result can be trusted |   |   |   |   |
| Check | Average half-width | Coverage | Runs over 1.0% |   |
| Expanding average counted value instead of differences (4,000 runs) | 0.0148 | 0.9525 | 1 |   |
| 8% of lines drawn in the stratum of a different date’s value, to copy movement between 12/9 and the lock | 0.009 | 0.946 | 0.2417 |   |
| This year’s file, 30 simulated patterns of last year’s errors (60,000 runs) | 0.0086 | 0.9447 | 0.1666 |   |
| same, count differences about 25% more frequent | 0.0094 | 0.9467 | 0.3542 |   |
| same, count differences about 50% more frequent | 0.0103 | 0.9461 | 0.5898 |   |
| Sample extended once whenever a run came in over 1.0% (10,000 runs) | 0.0085 | 0.9393 | 0.015 |   |
| Strata in the test | Lines, Dec 2025 | Counted per run | Weight |   |
| T1   \$10,000 and over | 181 | 181 | 1 |   |
| T2   Negative balance | 7 | 7 | 1 |   |
| S0   \$0 (zero balance) | 473 | 40 | 11.825 |   |
| S1   \$0.01 – \$399.99 | 3334 | 40 | 83.35 |   |
| S2   \$400 – \$899.99 | 2187 | 55 | 39.7636 |   |
| S3   \$900 – \$1,599.99 | 1615 | 70 | 23.0714 |   |
| S4   \$1,600 – \$2,599.99 | 1231 | 85 | 14.4824 |   |
| S5   \$2,600 – \$3,999.99 | 906 | 80 | 11.325 |   |
| S6   \$4,000 – \$6,199.99 | 610 | 90 | 6.7778 |   |
| S7   \$6,200 – \$9,999.99 | 372 | 80 | 4.65 |   |

**Sheet: Selected lines**

| Selected lines, with stratum and weight |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Contains book quantities and dollars. Not for count crews. Same order and line numbers as the Count list tab. Yellow columns are filled in after the lock and the count. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Storeroom | Bin | Item No | Description | Category | Unit | Stratum | Weight | Unit cost 12/9 | Book qty 12/9 | Book value 12/9 | Random number | Order in stratum | Unit cost at lock | Book qty at lock |
| 1 | AMN | A03-03-A | BRG-105617 | BRG, BALL, 6018-ZZ/C3, NTN | BRG | EA | S2 | 42.1636 | 171.45 | 3 | 514.35 | 0.0004 | 1 |   |   |
| 2 | AMN | A03-08-A | BLT-137739 | V-BELT, 5VX840 | BLT | EA | S1 | 82.15 | 9.2 | 6 | 55.2 | 0.0073 | 27 |   |   |
| 3 | AMN | A05-01-F | BRG-112003 | BRG, BALL, 6316-OPEN, SKF | BRG | EA | S1 | 82.15 | 30.26 | 3 | 90.78 | 0.0026 | 7 |   |   |
| 4 | AMN | A06-05-F | BLT-114590 | SHEAVE, 3-GRV, 3V, 18.1 IN | BLT | EA | S0 | 10.2 | 25.83 | 0 | 0 | 0.0394 | 20 |   |   |
| 5 | AMN | A08-05-D | BRG-137280 | BRG, BALL, 6202-ZZ, FAG | BRG | EA | S0 | 10.2 | 143.97 | 0 | 0 | 0.064 | 31 |   |   |
| 6 | AMN | A11-02-A | BRG-139471 | BRG, SPHER RLR, 22214 EK, SKF | BRG | EA | S1 | 82.15 | 26.14 | 4 | 104.56 | 0.0061 | 22 |   |   |
| 7 | AMN | A11-04-B | BLT-128228 | SHEAVE, 3-GRV, 5V, 5.9 IN | BLT | EA | S2 | 42.1636 | 33.49 | 15 | 502.35 | 0.0133 | 39 |   |   |
| 8 | AMN | A11-06-C | BRG-117022 | BRG, BALL, 6321-2RS, TIMKEN | BRG | EA | S1 | 82.15 | 90.04 | 3 | 270.12 | 0.008 | 29 |   |   |
| 9 | AMN | A12-07-B | BLT-136957 | SHEAVE, 3-GRV, 3V, 17.7 IN | BLT | EA | S2 | 42.1636 | 43.2 | 11 | 475.2 | 0.0025 | 6 |   |   |
| 10 | AMN | A14-06-F | BRG-100227 | BRG, BALL, 6206-OPEN, TIMKEN | BRG | EA | S0 | 10.2 | 78.18 | 0 | 0 | 0.0558 | 28 |   |   |
| 11 | AMN | B04-02-E | HOS-109785 | CHAIN, ROLLER, #60, RIV, 2445 | HOS | FT | S6 | 6.7889 | 71.32 | 60 | 4279.2 | 0.0643 | 43 |   |   |
| 12 | AMN | B05-06-A | HOS-104411 | HOSE, HYD, 3/8 IN, 2-WIRE, 6943 | HOS | FT | S6 | 6.7889 | 29.66 | 156 | 4626.96 | 0.1208 | 87 |   |   |
| 13 | AMN | B08-04-C | HOS-125194 | HOSE, HYD, 3/8 IN, 4-WIRE, 6606 | HOS | FT | S3 | 24.8571 | 23.19 | 61 | 1414.59 | 0.0011 | 2 |   |   |
| 14 | AMN | B10-04-C | FLT-105057 | FILTER, AIR, 20x20x2, MERV 8, 3698 | FLT | CS | S2 | 42.1636 | 47.44 | 18 | 853.92 | 0.0066 | 15 |   |   |
| 15 | AMN | B13-06-D | HOS-124183 | HOSE, AIR, 1/2 IN, 150 PSI, 8040 | HOS | FT | S2 | 42.1636 | 4.85 | 169 | 819.65 | 0.0098 | 28 |   |   |
| 16 | AMN | E01-04-C | DRV-102324 | DRIVE, VFD, 100 HP, 480V, YASKAWA 440 | DRV | EA | T1 | 1 | 6841.71 | 2 | 13683.4 | 0.3062 | – |   |   |
| 17 | AMN | E01-07-A | SNS-125685 | LOAD CELL, 250 LB, TURCK 5862 | SNS | EA | S4 | 14.4235 | 234.43 | 8 | 1875.44 | 0.0605 | 80 |   |   |
| 18 | AMN | E02-05-F | PLC-112084 | MODULE, DIG OUT, 16PT, A-B 1795-OB35 | PLC | EA | S5 | 11.075 | 485.44 | 6 | 2912.64 | 0.0947 | 75 |   |   |
| 19 | AMN | E02-06-D | ELC-123361 | DISC SW, 10A, 600V, 3P, SIEMENS 8130 | ELC | EA | S3 | 24.8571 | 189.53 | 5 | 947.65 | 0.0242 | 58 |   |   |
| 20 | AMN | E02-06-E | PLC-138333 | HMI PANEL, 7 IN, SIEMENS 6ES7365-4FA03 | PLC | EA | S5 | 11.075 | 2821.51 | 1 | 2821.51 | 0.0139 | 13 |   |   |
| 21 | AMN | E02-08-C | PLC-103916 | MODULE, ANLG IN, 8CH, SIEMENS 6ES7325-7BE05 | PLC | EA | S5 | 11.075 | 654.7 | 4 | 2618.8 | 0.016 | 14 |   |   |
| 22 | AMN | E03-03-E | DRV-109312 | DRIVE, VFD, 100 HP, 480V, ABB 622 | DRV | EA | T1 | 1 | 12068.5 | 1 | 12068.5 | 0.4894 | – |   |   |
| 23 | AMN | E03-04-E | PLC-102804 | CONTROLLER, CPU, A-B 1751-L335 | PLC | EA | T1 | 1 | 5700.15 | 2 | 11400.3 | 0.5421 | – |   |   |
| 24 | AMN | E03-07-B | PLC-120948 | COMM MODULE, ENET, A-B 1788-EN17 | PLC | EA | S3 | 24.8571 | 1568.19 | 1 | 1568.19 | 0.0006 | 1 |   |   |
| 25 | AMN | E03-08-F | PLC-136086 | HMI PANEL, 10 IN, A-B 1750-PV36 | PLC | EA | S7 | 4.9875 | 2424.93 | 3 | 7274.79 | 0.0407 | 21 |   |   |
| 26 | AMN | E04-01-A | PLC-121415 | CONTROLLER, CPU, A-B 1781-L327 | PLC | EA | T1 | 1 | 5788.88 | 2 | 11577.8 | 0.4834 | – |   |   |
| 27 | AMN | E04-01-F | PLC-104155 | MODULE, ANLG OUT, 8CH, A-B 1780-OF21 | PLC | EA | S6 | 6.7889 | 1388.28 | 3 | 4164.84 | 0.0402 | 26 |   |   |
| 28 | AMN | E04-03-D | PLC-114240 | MODULE, DIG IN, 16PT, A-B 1782-IB22 | PLC | EA | S0 | 10.2 | 412.72 | 0 | 0 | 0.0748 | 36 |   |   |
| 29 | AMN | E04-04-C | DRV-134632 | DRIVE, VFD, 7-1/2 HP, 480V, ABB 507 | DRV | EA | S5 | 11.075 | 1051.85 | 3 | 3155.55 | 0.0421 | 36 |   |   |
| 30 | AMN | E04-05-D | PLC-125106 | MODULE, DIG OUT, 16PT, A-B 1708-OB21 | PLC | EA | T2 | 1 | 224.15 | -4 | -896.6 | 0.1554 | – |   |   |
| 31 | AMN | E04-05-F | PLC-116971 | SERVO AMP, 10A, SIEMENS 6ES7334-4DF02 | PLC | EA | S7 | 4.9875 | 2073.04 | 3 | 6219.12 | 0.138 | 52 |   |   |
| 32 | AMN | E04-06-A | SNS-118593 | ENCODER, 1024 PPR, TURCK 7810 | SNS | EA | S5 | 11.075 | 329.95 | 11 | 3629.45 | 0.0347 | 32 |   |   |
| 33 | AMN | E05-05-C | PLC-100492 | COMM MODULE, ENET, A-B 1731-EN26 | PLC | EA | T1 | 1 | 2054.74 | 5 | 10273.7 | 0.645 | – |   |   |
| 34 | AMN | E05-06-E | DRV-114008 | DRIVE, VFD, 100 HP, 480V, A-B 331 (REPAIRABLE) | DRV | EA | T1 | 1 | 10404 | 1 | 10404 | 0.5239 | – |   |   |
| 35 | AMN | E05-08-E | SNS-114753 | ENCODER, 1024 PPR, OMRON 1076 | SNS | EA | S6 | 6.7889 | 603.42 | 8 | 4827.36 | 0.0436 | 30 |   |   |
| 36 | AMN | E06-07-B | PLC-108698 | MODULE, DIG OUT, 16PT, A-B 1726-OB27 | PLC | EA | S2 | 42.1636 | 366.42 | 2 | 732.84 | 0.0011 | 2 |   |   |
| 37 | AMN | E06-07-C | PLC-120175 | PWR SUPPLY, 24VDC, A-B 1746-PA23 | PLC | EA | S3 | 24.8571 | 369.64 | 3 | 1108.92 | 0.0249 | 60 |   |   |
| 38 | AMN | E06-08-A | ELC-109423 | XFMR, CONTROL, 100 VA, 480-120V, EATON 9498 | ELC | EA | S3 | 24.8571 | 257.04 | 6 | 1542.24 | 0.0089 | 20 |   |   |
| 39 | AMN | E07-03-B | SNS-129742 | PRESS XMTR, 0-150 PSI, IFM 7825 | SNS | EA | S4 | 14.4235 | 293.66 | 6 | 1761.96 | 0.0393 | 61 |   |   |
| 40 | AMN | E07-07-D | DRV-120399 | DRIVE, VFD, 5 HP, 480V, ABB 519 | DRV | EA | S4 | 14.4235 | 889.67 | 2 | 1779.34 | 0.0132 | 17 |   |   |
| 41 | AMN | E08-01-F | PLC-118681 | CONTROLLER, CPU, A-B 1765-L317 | PLC | EA | T1 | 1 | 3449.35 | 4 | 13797.4 | 0.3885 | – |   |   |
| 42 | AMN | E08-03-A | SNS-124206 | PROX SW, M12, IFM 2539 | SNS | EA | S2 | 42.1636 | 60.51 | 8 | 484.08 | 0.0131 | 38 |   |   |
| 43 | AMN | E08-05-F | SNS-105207 | LOAD CELL, 250 LB, TURCK 6227 | SNS | EA | S3 | 24.8571 | 352.48 | 3 | 1057.44 | 0.0188 | 44 |   |   |
| 44 | AMN | E09-04-F | PLC-137702 | MODULE, DIG OUT, 16PT, A-B 1701-OB27 | PLC | EA | S4 | 14.4235 | 847.5 | 3 | 2542.5 | 0.0441 | 63 |   |   |
| 45 | AMN | E09-08-E | DRV-130666 | DRIVE, VFD, 5 HP, 480V, ABB 600 | DRV | EA | S4 | 14.4235 | 829.64 | 2 | 1659.28 | 0.0206 | 27 |   |   |
| 46 | AMN | E10-02-B | SNS-113761 | ENCODER, 1024 PPR, OMRON 6260 | SNS | EA | S4 | 14.4235 | 422.4 | 4 | 1689.6 | 0.0264 | 37 |   |   |
| 47 | AMN | E10-03-D | DRV-126979 | DRIVE, VFD, 10 HP, 480V, YASKAWA 281 (REPAIRABLE) | DRV | EA | S6 | 6.7889 | 1099.66 | 5 | 5498.3 | 0.0752 | 54 |   |   |
| 48 | AMN | E10-04-A | PLC-125262 | HMI PANEL, 7 IN, SIEMENS 6ES7309-2FF04 | PLC | EA | S6 | 6.7889 | 2247.19 | 2 | 4494.38 | 0.0317 | 19 |   |   |
| 49 | AMN | E10-07-A | DRV-126350 | DRIVE, VFD, 100 HP, 480V, A-B 353 | DRV | EA | T1 | 1 | 11939.8 | 1 | 11939.8 | 0.6434 | – |   |   |
| 50 | AMN | E11-04-C | PLC-111129 | CONTROLLER, CPU, A-B 1777-L315 | PLC | EA | T1 | 1 | 3373.88 | 3 | 10121.6 | 0.3126 | – |   |   |
| 51 | AMN | E12-02-A | PLC-110072 | SERVO AMP, 10A, SIEMENS 6ES7367-8AB00 | PLC | EA | S5 | 11.075 | 1449.56 | 2 | 2899.12 | 0.0094 | 6 |   |   |
| 52 | AMN | E12-02-F | DRV-107376 | DRIVE, VFD, 3 HP, 480V, YASKAWA 549 (REPAIRABLE) | DRV | EA | S4 | 14.4235 | 796.55 | 3 | 2389.65 | 0.0623 | 82 |   |   |
| 53 | AMN | E12-06-D | PLC-104548 | HMI PANEL, 15 IN, SIEMENS 6ES7336-2EB00 | PLC | EA | T1 | 1 | 3849.58 | 3 | 11548.7 | 0.5371 | – |   |   |
| 54 | AMN | E13-04-A | ELC-138027 | OVERLOAD, 15A, 600V, 3P, A-B 2335 | ELC | EA | T2 | 1 | 84.76 | -4 | -339.04 | 0.4274 | – |   |   |
| 55 | AMN | E13-07-A | SNS-121509 | PRESS XMTR, 0-150 PSI, TURCK 8581 | SNS | EA | S4 | 14.4235 | 432.29 | 4 | 1729.16 | 0.0577 | 77 |   |   |
| 56 | AMN | E13-07-C | PLC-126347 | COMM MODULE, ENET, A-B 1717-EN29 | PLC | EA | S4 | 14.4235 | 1991.56 | 1 | 1991.56 | 0.0513 | 72 |   |   |
| 57 | AMN | E13-08-E | PLC-137648 | SERVO AMP, 20A, SIEMENS 6ES7386-8EE07 | PLC | EA | S7 | 4.9875 | 2266.02 | 3 | 6798.06 | 0.1457 | 54 |   |   |

… (696 more rows and more columns in the original file)

**Sheet: Count list**

| No. | Storeroom | Bin | Item No | Description | Unit | Count | Initials |
|---|---|---|---|---|---|---|---|
| 1 | AMN | A03-03-A | BRG-105617 | BRG, BALL, 6018-ZZ/C3, NTN | EA |   |   |
| 2 | AMN | A03-08-A | BLT-137739 | V-BELT, 5VX840 | EA |   |   |
| 3 | AMN | A05-01-F | BRG-112003 | BRG, BALL, 6316-OPEN, SKF | EA |   |   |
| 4 | AMN | A06-05-F | BLT-114590 | SHEAVE, 3-GRV, 3V, 18.1 IN | EA |   |   |
| 5 | AMN | A08-05-D | BRG-137280 | BRG, BALL, 6202-ZZ, FAG | EA |   |   |
| 6 | AMN | A11-02-A | BRG-139471 | BRG, SPHER RLR, 22214 EK, SKF | EA |   |   |
| 7 | AMN | A11-04-B | BLT-128228 | SHEAVE, 3-GRV, 5V, 5.9 IN | EA |   |   |
| 8 | AMN | A11-06-C | BRG-117022 | BRG, BALL, 6321-2RS, TIMKEN | EA |   |   |
| 9 | AMN | A12-07-B | BLT-136957 | SHEAVE, 3-GRV, 3V, 17.7 IN | EA |   |   |
| 10 | AMN | A14-06-F | BRG-100227 | BRG, BALL, 6206-OPEN, TIMKEN | EA |   |   |
| 11 | AMN | B04-02-E | HOS-109785 | CHAIN, ROLLER, #60, RIV, 2445 | FT |   |   |
| 12 | AMN | B05-06-A | HOS-104411 | HOSE, HYD, 3/8 IN, 2-WIRE, 6943 | FT |   |   |
| 13 | AMN | B08-04-C | HOS-125194 | HOSE, HYD, 3/8 IN, 4-WIRE, 6606 | FT |   |   |
| 14 | AMN | B10-04-C | FLT-105057 | FILTER, AIR, 20x20x2, MERV 8, 3698 | CS |   |   |
| 15 | AMN | B13-06-D | HOS-124183 | HOSE, AIR, 1/2 IN, 150 PSI, 8040 | FT |   |   |
| 16 | AMN | E01-04-C | DRV-102324 | DRIVE, VFD, 100 HP, 480V, YASKAWA 440 | EA |   |   |
| 17 | AMN | E01-07-A | SNS-125685 | LOAD CELL, 250 LB, TURCK 5862 | EA |   |   |
| 18 | AMN | E02-05-F | PLC-112084 | MODULE, DIG OUT, 16PT, A-B 1795-OB35 | EA |   |   |
| 19 | AMN | E02-06-D | ELC-123361 | DISC SW, 10A, 600V, 3P, SIEMENS 8130 | EA |   |   |
| 20 | AMN | E02-06-E | PLC-138333 | HMI PANEL, 7 IN, SIEMENS 6ES7365-4FA03 | EA |   |   |
| 21 | AMN | E02-08-C | PLC-103916 | MODULE, ANLG IN, 8CH, SIEMENS 6ES7325-7BE05 | EA |   |   |
| 22 | AMN | E03-03-E | DRV-109312 | DRIVE, VFD, 100 HP, 480V, ABB 622 | EA |   |   |
| 23 | AMN | E03-04-E | PLC-102804 | CONTROLLER, CPU, A-B 1751-L335 | EA |   |   |
| 24 | AMN | E03-07-B | PLC-120948 | COMM MODULE, ENET, A-B 1788-EN17 | EA |   |   |
| 25 | AMN | E03-08-F | PLC-136086 | HMI PANEL, 10 IN, A-B 1750-PV36 | EA |   |   |
| 26 | AMN | E04-01-A | PLC-121415 | CONTROLLER, CPU, A-B 1781-L327 | EA |   |   |
| 27 | AMN | E04-01-F | PLC-104155 | MODULE, ANLG OUT, 8CH, A-B 1780-OF21 | EA |   |   |
| 28 | AMN | E04-03-D | PLC-114240 | MODULE, DIG IN, 16PT, A-B 1782-IB22 | EA |   |   |
| 29 | AMN | E04-04-C | DRV-134632 | DRIVE, VFD, 7-1/2 HP, 480V, ABB 507 | EA |   |   |
| 30 | AMN | E04-05-D | PLC-125106 | MODULE, DIG OUT, 16PT, A-B 1708-OB21 | EA |   |   |
| 31 | AMN | E04-05-F | PLC-116971 | SERVO AMP, 10A, SIEMENS 6ES7334-4DF02 | EA |   |   |
| 32 | AMN | E04-06-A | SNS-118593 | ENCODER, 1024 PPR, TURCK 7810 | EA |   |   |
| 33 | AMN | E05-05-C | PLC-100492 | COMM MODULE, ENET, A-B 1731-EN26 | EA |   |   |
| 34 | AMN | E05-06-E | DRV-114008 | DRIVE, VFD, 100 HP, 480V, A-B 331 (REPAIRABLE) | EA |   |   |
| 35 | AMN | E05-08-E | SNS-114753 | ENCODER, 1024 PPR, OMRON 1076 | EA |   |   |
| 36 | AMN | E06-07-B | PLC-108698 | MODULE, DIG OUT, 16PT, A-B 1726-OB27 | EA |   |   |
| 37 | AMN | E06-07-C | PLC-120175 | PWR SUPPLY, 24VDC, A-B 1746-PA23 | EA |   |   |
| 38 | AMN | E06-08-A | ELC-109423 | XFMR, CONTROL, 100 VA, 480-120V, EATON 9498 | EA |   |   |
| 39 | AMN | E07-03-B | SNS-129742 | PRESS XMTR, 0-150 PSI, IFM 7825 | EA |   |   |
| 40 | AMN | E07-07-D | DRV-120399 | DRIVE, VFD, 5 HP, 480V, ABB 519 | EA |   |   |
| 41 | AMN | E08-01-F | PLC-118681 | CONTROLLER, CPU, A-B 1765-L317 | EA |   |   |
| 42 | AMN | E08-03-A | SNS-124206 | PROX SW, M12, IFM 2539 | EA |   |   |
| 43 | AMN | E08-05-F | SNS-105207 | LOAD CELL, 250 LB, TURCK 6227 | EA |   |   |
| 44 | AMN | E09-04-F | PLC-137702 | MODULE, DIG OUT, 16PT, A-B 1701-OB27 | EA |   |   |
| 45 | AMN | E09-08-E | DRV-130666 | DRIVE, VFD, 5 HP, 480V, ABB 600 | EA |   |   |
| 46 | AMN | E10-02-B | SNS-113761 | ENCODER, 1024 PPR, OMRON 6260 | EA |   |   |
| 47 | AMN | E10-03-D | DRV-126979 | DRIVE, VFD, 10 HP, 480V, YASKAWA 281 (REPAIRABLE) | EA |   |   |
| 48 | AMN | E10-04-A | PLC-125262 | HMI PANEL, 7 IN, SIEMENS 6ES7309-2FF04 | EA |   |   |
| 49 | AMN | E10-07-A | DRV-126350 | DRIVE, VFD, 100 HP, 480V, A-B 353 | EA |   |   |
| 50 | AMN | E11-04-C | PLC-111129 | CONTROLLER, CPU, A-B 1777-L315 | EA |   |   |
| 51 | AMN | E12-02-A | PLC-110072 | SERVO AMP, 10A, SIEMENS 6ES7367-8AB00 | EA |   |   |
| 52 | AMN | E12-02-F | DRV-107376 | DRIVE, VFD, 3 HP, 480V, YASKAWA 549 (REPAIRABLE) | EA |   |   |
| 53 | AMN | E12-06-D | PLC-104548 | HMI PANEL, 15 IN, SIEMENS 6ES7336-2EB00 | EA |   |   |
| 54 | AMN | E13-04-A | ELC-138027 | OVERLOAD, 15A, 600V, 3P, A-B 2335 | EA |   |   |
| 55 | AMN | E13-07-A | SNS-121509 | PRESS XMTR, 0-150 PSI, TURCK 8581 | EA |   |   |
| 56 | AMN | E13-07-C | PLC-126347 | COMM MODULE, ENET, A-B 1717-EN29 | EA |   |   |
| 57 | AMN | E13-08-E | PLC-137648 | SERVO AMP, 20A, SIEMENS 6ES7386-8EE07 | EA |   |   |
| 58 | AMN | E14-03-E | DRV-120170 | DRIVE, VFD, 2 HP, 230V, YASKAWA 631 (REPAIRABLE) | EA |   |   |
| 59 | AMN | M01-04-A | MTR-104835 | MOTOR, AC, 3 HP, 1750 RPM, 182T, WASHDOWN, LEESON 410 | EA |   |   |

… (694 more rows in the original file)

**Sheet: Estimate**

| From the counts to the total |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Stays blank until all lines on the list have a lock cost, lock quantity and count on the Selected lines tab, and the yellow cells below are filled in. |   |   |   |   |   |   |   |
| Status | Waiting: 0 of 753 lines complete |   |   |   |   |   |   |
| Owned book value at the lock, lines on the 12/9 file |   |   |   |   |   |   |   |
| Lines added since: book value at the lock (0 if none) |   |   |   |   |   |   |   |
| Lines added since: count × lock cost (0 if none) |   |   |   |   |   |   |   |
| Stratum | Lines in stratum, N | Lines counted, n | Sum of differences | Mean difference | Std. dev. of differences, s | Projected difference, N × mean | Variance, N² (1 − n/N) s² / n |
| T1 | 204 | 0 |   |   | none |   | 0 |
| T2 | 9 | 0 |   |   | none |   | 0 |
| S0 | 408 | 0 |   |   |   |   |   |
| S1 | 3286 | 0 |   |   |   |   |   |
| S2 | 2319 | 0 |   |   |   |   |   |
| S3 | 1740 | 0 |   |   |   |   |   |
| S4 | 1226 | 0 |   |   |   |   |   |
| S5 | 886 | 0 |   |   |   |   |   |
| S6 | 611 | 0 |   |   |   |   |   |
| S7 | 399 | 0 |   |   |   |   |   |
| Total | 11088 | 0 |   |   |   |   |   |
| Estimated physical value of owned stock |   |   |   |   |   |   |   |
| Standard error |   |   |   |   |   |   |   |
| 95% half-width (1.96 × standard error) |   |   |   |   |   |   |   |
| Low end of the 95% interval |   |   |   |   |   |   |   |
| High end of the 95% interval |   |   |   |   |   |   |   |
| Total owned book value at the lock |   |   |   |   |   |   |   |
| Estimated adjustment to book |   |   |   |   |   |   |   |
| Precision achieved, % of owned book value |   |   |   |   |   |   |   |
| Meets 1.0%? |   |   |   |   |   |   |   |
| Extra lines counted only because they reached \$10,000 or went negative by the lock are corrected one by one and are not entered here (plan, section 7). |   |   |   |   |   |   |   |

**Sheet: Test runs**

| 10,000 repeat samples from the December 2025 count |   |   |   |   |
|---|---|---|---|---|
| Simple random samples without replacement within each stratum (numpy default\_rng, seed 20251228). Estimate and half-width as defined in the plan. |   |   |   |   |
| Counted value | 17,930,538.45 |   |   |   |
| Run | Estimated total | Half-width, 95% | Estimate − counted value | Interval contains it? |
| 1 | 18,073,162.60 | 150798 | 142624 | Yes |
| 2 | 17,910,607.89 | 140108 | -19930.6 | Yes |
| 3 | 17,856,380.42 | 206345 | -74158 | Yes |
| 4 | 17,956,149.33 | 157930 | 25610.9 | Yes |
| 5 | 17,861,910.06 | 168699 | -68628.4 | Yes |
| 6 | 17,954,749.18 | 159746 | 24210.7 | Yes |
| 7 | 17,826,610.06 | 148576 | -103928 | Yes |
| 8 | 17,996,144.97 | 191341 | 65606.5 | Yes |
| 9 | 17,634,453.61 | 209468 | -296085 | No |
| 10 | 17,945,696.86 | 152796 | 15158.4 | Yes |
| 11 | 17,818,825.25 | 157659 | -111713 | Yes |
| 12 | 18060859 | 114806 | 130321 | No |
| 13 | 17,958,205.03 | 177098 | 27666.6 | Yes |
| 14 | 18022126 | 197114 | 91587.6 | Yes |
| 15 | 17,986,457.60 | 163986 | 55919.2 | Yes |
| 16 | 17,875,016.21 | 161178 | -55522.2 | Yes |
| 17 | 17,869,901.73 | 163446 | -60636.7 | Yes |
| 18 | 18,037,011.92 | 179456 | 106473 | Yes |
| 19 | 17,913,134.96 | 169252 | -17403.5 | Yes |
| 20 | 17,776,044.37 | 165800 | -154494 | Yes |
| 21 | 17,753,336.23 | 182578 | -177202 | Yes |
| 22 | 17,929,214.50 | 177717 | -1323.95 | Yes |
| 23 | 17,768,511.53 | 202982 | -162027 | Yes |
| 24 | 17,811,791.46 | 177565 | -118747 | Yes |
| 25 | 17,936,829.72 | 191599 | 6291.27 | Yes |
| 26 | 17,852,471.92 | 166919 | -78066.5 | Yes |
| 27 | 17,943,975.66 | 135636 | 13437.2 | Yes |
| 28 | 17,784,690.30 | 184059 | -145848 | Yes |
| 29 | 18,041,614.89 | 111999 | 111076 | Yes |
| 30 | 17,955,804.50 | 146167 | 25266 | Yes |
| 31 | 17,971,927.41 | 162465 | 41389 | Yes |
| 32 | 18,021,132.22 | 112362 | 90593.8 | Yes |
| 33 | 17,990,953.33 | 127910 | 60414.9 | Yes |
| 34 | 17,882,440.16 | 145212 | -48098.3 | Yes |
| 35 | 17,792,892.66 | 194564 | -137646 | Yes |
| 36 | 17,838,313.88 | 241708 | -92224.6 | Yes |
| 37 | 18,012,537.64 | 193308 | 81999.2 | Yes |
| 38 | 18,015,016.21 | 118663 | 84477.8 | Yes |
| 39 | 17,930,477.34 | 156930 | -61.11 | Yes |
| 40 | 17,904,614.25 | 170496 | -25924.2 | Yes |
| 41 | 17,836,669.59 | 165994 | -93868.9 | Yes |
| 42 | 18,079,131.17 | 155180 | 148593 | Yes |
| 43 | 17,940,788.19 | 151011 | 10249.7 | Yes |
| 44 | 17,875,994.27 | 179166 | -54544.2 | Yes |
| 45 | 17,845,048.53 | 148812 | -85489.9 | Yes |
| 46 | 17,938,430.79 | 133481 | 7892.34 | Yes |
| 47 | 17,941,712.72 | 197855 | 11174.3 | Yes |
| 48 | 17,936,741.79 | 208985 | 6203.34 | Yes |
| 49 | 18,003,788.10 | 144726 | 73249.6 | Yes |
| 50 | 17,860,811.90 | 150542 | -69726.6 | Yes |
| 51 | 17,928,333.91 | 161692 | -2204.54 | Yes |
| 52 | 17,894,684.69 | 171321 | -35853.8 | Yes |
| 53 | 17,891,130.79 | 161988 | -39407.7 | Yes |
| 54 | 17,915,700.62 | 153926 | -14837.8 | Yes |
| 55 | 17,978,185.19 | 154704 | 47646.7 | Yes |
| 56 | 18,066,439.66 | 142567 | 135901 | Yes |

… (9,944 more rows in the original file)

**Sheet: Population**

| Storeroom | Item No | Book qty 12/9 | Unit cost 12/9 | Book value 12/9 | Stratum | Random number | Order in stratum | Count list no. |
|---|---|---|---|---|---|---|---|---|
| AMN | BLT-100154 | 15 | 26.58 | 398.7 | S1 | 0.2877 | 947 |   |
| AMN | BLT-100725 | 8 | 101.15 | 809.2 | S2 | 0.7685 | 1814 |   |
| AMN | BLT-100861 | 1 | 21.87 | 21.87 | S1 | 0.3746 | 1203 |   |
| AMN | BLT-100868 | 10 | 43.97 | 439.7 | S2 | 0.9755 | 2261 |   |
| AMN | BLT-101671 | 3 | 41.36 | 124.08 | S1 | 0.5425 | 1756 |   |
| AMN | BLT-101913 | 23 | 16.89 | 388.47 | S1 | 0.2755 | 909 |   |
| AMN | BLT-102199 | 6 | 23.86 | 143.16 | S1 | 0.6337 | 2085 |   |
| AMN | BLT-102399 | 7 | 31.31 | 219.17 | S1 | 0.7697 | 2557 |   |
| AMN | BLT-102743 | 6 | 61.85 | 371.1 | S1 | 0.3312 | 1080 |   |
| AMN | BLT-103545 | 35 | 13.35 | 467.25 | S2 | 0.7949 | 1872 |   |
| AMN | BLT-104166 | 43 | 13.1 | 563.3 | S2 | 0.7703 | 1821 |   |
| AMN | BLT-104173 | 14 | 29.77 | 416.78 | S2 | 0.8444 | 1989 |   |
| AMN | BLT-104385 | 4 | 469.52 | 1878.08 | S4 | 0.1927 | 242 |   |
| AMN | BLT-105054 | 13 | 25.02 | 325.26 | S1 | 0.1918 | 633 |   |
| AMN | BLT-105104 | 3 | 50.37 | 151.11 | S1 | 0.8843 | 2932 |   |
| AMN | BLT-105214 | 7 | 52.48 | 367.36 | S1 | 0.1581 | 504 |   |
| AMN | BLT-105392 | 39 | 85.83 | 3347.37 | S5 | 0.9055 | 794 |   |
| AMN | BLT-105726 | 1 | 22.73 | 22.73 | S1 | 0.7352 | 2432 |   |
| AMN | BLT-105762 | 15 | 67.99 | 1019.85 | S3 | 0.4293 | 765 |   |
| AMN | BLT-106011 | 8 | 24.65 | 197.2 | S1 | 0.6281 | 2063 |   |
| AMN | BLT-106295 | 5 | 21.47 | 107.35 | S1 | 0.2754 | 908 |   |
| AMN | BLT-106398 | 4 | 45.74 | 182.96 | S1 | 0.565 | 1826 |   |
| AMN | BLT-107236 | 20 | 14.19 | 283.8 | S1 | 0.4368 | 1422 |   |
| AMN | BLT-108021 | 8 | 20.27 | 162.16 | S1 | 0.2509 | 831 |   |
| AMN | BLT-108624 | 15 | 86.49 | 1297.35 | S3 | 0.27 | 490 |   |
| AMN | BLT-108646 | 0 | 34.46 | 0 | S0 | 0.2386 | 106 |   |
| AMN | BLT-108770 | 4 | 17.69 | 70.76 | S1 | 0.8106 | 2705 |   |
| AMN | BLT-109193 | 1 | 64.26 | 64.26 | S1 | 0.1508 | 478 |   |
| AMN | BLT-109659 | 13 | 12.31 | 160.03 | S1 | 0.7547 | 2495 |   |
| AMN | BLT-109933 | 7 | 35.94 | 251.58 | S1 | 0.5762 | 1864 |   |
| AMN | BLT-110013 | 3 | 41.47 | 124.41 | S1 | 0.5897 | 1918 |   |
| AMN | BLT-110015 | 11 | 35.05 | 385.55 | S1 | 0.894 | 2968 |   |
| AMN | BLT-110046 | 2 | 33.12 | 66.24 | S1 | 0.8966 | 2975 |   |
| AMN | BLT-110455 | 10 | 77.34 | 773.4 | S2 | 0.3774 | 902 |   |
| AMN | BLT-110672 | 13 | 37.18 | 483.34 | S2 | 0.0364 | 87 |   |
| AMN | BLT-110759 | 8 | 23.44 | 187.52 | S1 | 0.5773 | 1873 |   |
| AMN | BLT-110912 | 4 | 51.43 | 205.72 | S1 | 0.7947 | 2657 |   |
| AMN | BLT-110928 | 6 | 50.5 | 303 | S1 | 0.5022 | 1618 |   |
| AMN | BLT-110986 | 20 | 6 | 120 | S1 | 0.5873 | 1907 |   |
| AMN | BLT-111062 | 4 | 47.54 | 190.16 | S1 | 0.1885 | 617 |   |
| AMN | BLT-111092 | 24 | 14.06 | 337.44 | S1 | 0.3406 | 1106 |   |
| AMN | BLT-111148 | 22 | 52.94 | 1164.68 | S3 | 0.1896 | 330 |   |
| AMN | BLT-111287 | 14 | 5.82 | 81.48 | S1 | 0.5821 | 1892 |   |
| AMN | BLT-111892 | 23 | 86.78 | 1995.94 | S4 | 0.0819 | 101 |   |
| AMN | BLT-111916 | 9 | 45.92 | 413.28 | S2 | 0.7517 | 1771 |   |
| AMN | BLT-112065 | 14 | 16.93 | 237.02 | S1 | 0.3923 | 1275 |   |
| AMN | BLT-112098 | 3 | 93.82 | 281.46 | S1 | 0.9257 | 3072 |   |
| AMN | BLT-112265 | 18 | 33.7 | 606.6 | S2 | 0.9115 | 2139 |   |
| AMN | BLT-112335 | 12 | 14.79 | 177.48 | S1 | 0.13 | 406 |   |
| AMN | BLT-112657 | 3 | 24.27 | 72.81 | S1 | 0.7111 | 2362 |   |
| AMN | BLT-112700 | 14 | 16.53 | 231.42 | S1 | 0.9299 | 3090 |   |
| AMN | BLT-112936 | 6 | 33.53 | 201.18 | S1 | 0.4962 | 1600 |   |
| AMN | BLT-113426 | 17 | 42.09 | 715.53 | S2 | 0.6318 | 1506 |   |
| AMN | BLT-113555 | 4 | 79.07 | 316.28 | S1 | 0.9808 | 3240 |   |
| AMN | BLT-113653 | 8 | 18.07 | 144.56 | S1 | 0.7869 | 2631 |   |
| AMN | BLT-113810 | 8 | 18.79 | 150.32 | S1 | 0.1089 | 341 |   |
| AMN | BLT-113880 | 14 | 20.29 | 284.06 | S1 | 0.1941 | 645 |   |
| AMN | BLT-114000 | 12 | 42.83 | 513.96 | S2 | 0.385 | 922 |   |
| AMN | BLT-114460 | 1 | 43.51 | 43.51 | S1 | 0.7763 | 2578 |   |

… (11,029 more rows in the original file)

## MRO\_sampling\_plan\_2026.docx

[Open the file](output/MRO_sampling_plan_2026.docx) · Word document, 43 KB

Ridgedale, nine MRO storerooms. Count dates December 29–30, 2026. Plan dated December 11, 2026.

For William Papadakis, Hollis Brandt LLP, and Regina Greene. Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

We will count **753 of the 11,088 owned lines**: all 213 that are \$10,000 or more or show a negative balance, plus a random sample of 540 from the rest. Planned precision is ±\$164,000 at 95% confidence, or **0.87% of the \$18,762,651 owned book value**, against the 1.0% required.

We tested the design by drawing it 10,000 times from the December 2025 full count. It showed no meaningful bias, an average half-width of 0.89%, and intervals that contained the actual counted value 94.8% of the time, against the 93% required.

The result can still come out wider than 1.0%. In the test that happened in 22% of samples. Section 6 says what we do if it does. **William, please confirm one item before the count starts:** how we treat lines that reach \$10,000 or go negative between 12/9 and the lock (section 7, second row).

#### 1. What is being estimated (point 1)

The target is the total physical value, at cost, of owned MRO stock across all nine storerooms as of the lock at close on Sunday, December 27. Confidence is two-sided 95%. There are no separate results by storeroom.

The population is every owned line in Marvin Larson’s 12/9/2026 on-hand file. A line is one item in one storeroom. The file has 11,275 lines; 187 are vendor consignment and are excluded, which leaves 11,088. Both the line counts and the dollar total agree to the file’s own control totals. Obsolete stock is included at cost, because it is on the books at cost.

#### 2. Strata and sample sizes (points 2, 3 and 4)

| **Stratum** | **12/9 book value of line** | **Lines**  | **Book value**   | **Lines counted** | **Weight** |
|-------------|-----------------------------|------------|------------------|-------------------|------------|
| T1          | \$10,000 and over           | 204        | \$3,064,470      | 204 (all)         | 1.00       |
| T2          | Negative balance            | 9          | -\$2,780         | 9 (all)           | 1.00       |
| S0          | \$0 (zero balance)          | 408        | \$0              | 40                | 10.20      |
| S1          | \$0.01 – \$399.99           | 3,286      | \$669,413        | 40                | 82.15      |
| S2          | \$400 – \$899.99            | 2,319      | \$1,443,078      | 55                | 42.16      |
| S3          | \$900 – \$1,599.99          | 1,740      | \$2,118,171      | 70                | 24.86      |
| S4          | \$1,600 – \$2,599.99        | 1,226      | \$2,526,732      | 85                | 14.42      |
| S5          | \$2,600 – \$3,999.99        | 886        | \$2,859,113      | 80                | 11.08      |
| S6          | \$4,000 – \$6,199.99        | 611        | \$3,010,234      | 90                | 6.79       |
| S7          | \$6,200 – \$9,999.99        | 399        | \$3,074,220      | 80                | 4.99       |
| **Total**   |                             | **11,088** | **\$18,762,651** | **753**           |            |

**Zero-balance lines** have their own stratum and about a 1 in 10 chance of selection each. Last year 21 of 473 turned up stock, worth \$17,083.

**Boundaries** come from the cumulative square-root-of-frequency rule applied to the 12/9 book values, rounded to the nearest \$100. **The 540 sampled lines** are split in proportion to the number of lines times last year’s standard deviation of the count differences (optimum allocation). Each stratum was then raised to at least 40 lines and rounded to the nearest 5.

**Why not fewer lines?** At 440 sampled lines the average half-width in the test was right at 1.0%, so half the samples missed it. At 540 it is 0.89% and 22% miss. Going to 560 would only cut that to 18%, and we need the space: 753 leaves 47 lines inside Maria Allen’s limit of 800 for lines added or changed before the lock.

Every storeroom is on the list, from 22 lines at Ringgold to 144 each at Amnicola and Dalton Tufting No. 1. No adjustment to the random draw was needed to get there.

#### 3. How the lines were drawn (point 5)

Selection is simple random sampling without replacement within each stratum:

1.  Sort the owned lines by storeroom code, then item number, both as plain A–Z text.

2.  Give each line, in that order, one random number between 0 and 1 from Python’s standard generator (random.Random) with **seed 20261209**, the date of the file.

3.  In each sampled stratum, take the lines with the lowest random numbers until the stratum’s sample size is reached.

The sample was drawn once. The Population tab of the workbook lists all 11,088 lines with their random numbers, so the draw can be checked by sorting in Excel. The short program at the end of this plan repeats it from the original file; we ran it separately and got the same 753 lines.

#### 4. Test on the December 2025 full count (point 7)

We applied the same strata, sample sizes and formulas to last year’s 10,916 owned lines and drew 10,000 samples. Last year had 188 count-all lines, so each test sample was 728 lines. The right answer was the posted count of \$17,930,538, against book value of \$18,027,784.

| **Measure**                                 | **Result**                        | **Required**   |
|---------------------------------------------|-----------------------------------|----------------|
| Bias (average estimate minus counted value) | -\$199, or -0.001%                | Shown          |
| Average half-width of the 95% interval      | \$159,854, or 0.89% of book value | 1.0% or better |
| Intervals containing the counted value      | 94.8%                             | 93% or better  |
| Samples with a half-width over 1.0%         | 22%                               | See section 6  |

Two things to know about this result:

- **Misses lean one way.** The interval was entirely too high in 3.8% of samples and entirely too low in 1.5%. That happens when the sample misses the few large shortages, which makes the estimate too high and the interval too narrow.

- **Last year’s errors were used both to set the sample sizes and to test them**, which flatters the test a little. As a separate check we placed 30 simulated patterns of last year’s errors on this year’s file. Average half-width was 0.86% and coverage 94.5% (93.1% to 95.8% across the patterns). With count differences 50% more frequent than last year, coverage held at 94.6% but the half-width rose to 1.03%.

#### 5. From the counts to the total (point 6)

The estimator is the **stratified difference estimator**. The interval is the normal-approximation 95% interval with the stratified variance and finite population correction. These are fixed now and will be used after the count.

Difference for a line = unit cost at the lock × (count quantity − book quantity at the lock). Then:

> Estimated total = B + A + Σ_(count-all) d + Σ_(h) N_(h) m_(h)
>
> SE² = Σ_(h) N_(h)² (1 − n_(h) / N_(h)) s_(h)² / n_(h)
>
> 95% interval = Estimated total ± 1.96 × SE

B is total owned book value at the lock for the lines that were on the 12/9 file. A is the counted value of lines added since. d is the difference for a line. N and n are the lines in stratum h and the lines counted in it. m and s are the mean and standard deviation of the differences among those counted lines, with lines that agree entered as zero. SE is the standard error. The sums over h cover S0 to S7. Precision achieved is the half-width divided by total owned book value at the lock, including added lines.

For example, the first test sample took book value of \$18,027,784, added \$19,944 for differences on count-all lines and \$25,434 projected from the sampled strata, and gave \$18,073,163 ± \$150,798. That interval contains the actual \$17,930,538.

We chose differences because most lines agree with the book. Projecting average counted value instead, from the same 540 lines, gave a half-width of 1.48% in the test.

Last year’s final counts were taken after recounts, so this plan assumes the same: any line that disagrees with the book is recounted, still blind, before its count is final. If errors run like last year’s, expect about 75 recounts. The Estimate tab of the workbook has these formulas set up and stays blank until every line is in. Counted lines are corrected individually. How to book the rest of the estimated adjustment is for Regina and William to agree.

#### 6. If the precision achieved is wider than 1.0% (point 8)

We report the estimate and interval as they come out, and Regina calls William before anything is posted. The strata, formulas and lines stay as they are. Regina and William then either accept the wider interval or extend the sample once, before the storerooms reopen on January 4.

An extension takes the next lines in the random order already on the Population tab, from every sampled stratum in the same proportions, and uses the same formulas. The number of extra lines is 540 × (1.05 × (achieved % ÷ 1.0%)² − 1); an achieved 1.1% would need about 146. In the test, this rule left only 2% of samples over 1.0%, with coverage of 93.9%. The extra lines would go beyond Maria’s 800, so they need Regina’s approval and people, and the first result has to be ready by Thursday, December 31.

#### 7. Changes before the lock, and judgment calls

| **Situation**                                                                                 | **What we do**                                                                                                                                                                                                                                                                                                                                                                                 |
|-----------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A line’s quantity or cost changes after 12/9                                                  | It stays in the stratum it was drawn in, with the same weight. Its difference uses the quantity and cost Marvin re-pulls at the lock.                                                                                                                                                                                                                                                          |
| A line not on the list reaches \$10,000 or goes negative by the lock. **William to confirm.** | We count it as well, to honor point 2. It is corrected individually and reported to William separately. It is not entered in the estimate, because its original stratum’s sample already represents it. At last year’s pace, expect about 3 such lines.                                                                                                                                        |
| A line is added after 12/9                                                                    | Every owned one is counted and goes in at its counted value (A in section 5), with no sampling error. Marvin expects a handful. However, 727 owned lines on the 12/9 file were not in last December’s count, a pace of about 38 over the 18 days from 12/9 to the lock. Marvin should send Maria the list on Monday, December 28. More than 47 extra lines in total would break the 800 limit. |
| A line on the 12/9 file is gone at the lock                                                   | It stays in its stratum with a book quantity of zero, at its 12/9 cost.                                                                                                                                                                                                                                                                                                                        |
| A selected item cannot be found                                                               | It is recorded as zero after a recount. No other line is substituted.                                                                                                                                                                                                                                                                                                                          |
| An item sits in more than one place in a storeroom                                            | The count covers all of it in that storeroom, because the book has one line per item per storeroom.                                                                                                                                                                                                                                                                                            |
| Stock is found with no line on file                                                           | The sample cannot cover it, since it had no chance of selection. Crews should write it down and Regina will decide on it separately.                                                                                                                                                                                                                                                           |

#### Program to repeat the draw

import random, openpyxl  
ws = openpyxl.load_workbook("MRO_onhand_2026-12-09.xlsx")\["On hand"\]  
rows = \[r for r in ws.iter_rows(min_row=2, values_only=True) if r\[6\] == "O"\]  
rows.sort(key=lambda r: (r\[0\], r\[1\])) \# storeroom code, item no.  
cuts = \[0.01, 400, 900, 1600, 2600, 4000, 6200, 10000\]  
take = \[40, 40, 55, 70, 85, 80, 90, 80\] \# S0 to S7  
strata, chosen = \[\[\] for \_ in take\], \[\]  
rnd = random.Random(20261209)  
for r in rows:  
u, value = rnd.random(), round(r\[8\] \* r\[9\], 2)  
if value \< 0 or value \>= 10000:  
chosen.append((r\[0\], r\[1\])) \# count all  
else:  
strata\[sum(value \>= c for c in cuts)\].append((u, r\[0\], r\[1\]))  
for group, n in zip(strata, take):  
chosen += \[(s, i) for u, s, i in sorted(group)\[:n\]\]  
print(len(chosen)) \# 753
