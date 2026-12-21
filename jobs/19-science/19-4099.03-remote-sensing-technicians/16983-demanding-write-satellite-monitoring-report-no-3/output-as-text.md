# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KIG-0417-R03\_Results.xlsx

[Open the file](output/KIG-0417-R03_Results.xlsx) · Excel workbook, 683 KB

**Sheet: Read\_me**

| KIG-0417-R03  Results workbook |   |
|---|---|
| Satellite Monitoring Report No. 3, Buzzard Point Pumping Station Replacement. Period 1 October 2025 to 31 January 2026. |   |
| Read first | Results\_by\_sector, Angular\_distortion and Review\_levels give the answers. Levelling\_comparison and Uncertainty show how good they are. The other sheets are the working. |
| How it runs | Every result is a live formula that starts from the delivered points (Asc\_points, Dsc\_points) and the levelled elevations. Change an input on Parameters and the results follow. |
| Colours | Blue text: input copied from a source file or the Monitoring Plan. Black text: formula or label. |
| Signs | Settlement and westward movement are negative. Line of sight (LOS) is positive toward the satellite. Baseline: mean of the last three scenes before 9 July 2025. |
| Corrections made | 1. Ascending values moved from the processor's reference (on S-12) to REF-A. 2. Coherence limit of 0.80 applied to both stacks. 3. One 15.5 mm cycle added at S-04A in ascending after 21 October 2025. 4. Temperature adjustment by point height. 5. S-09 solved with an east-west value taken from S-01. … |
| Sheet | Content |
| Results\_by\_sector | Movement since baseline by sector, last usable scenes 17 January (ascending) and 21 January 2026 (descending) |
| Angular\_distortion | Angular distortion between sectors A and B |
| Review\_levels | Review level of each structure |
| Levelling\_comparison | Satellite and levelling at the same dates |
| Uncertainty | Uncertainty at 95 percent confidence: what it rests on |
| Report2\_restated | Report No. 2 values restated: end of September 2025 (ascending 29 September, descending 22 September) |
| Step\_by\_step | What each correction does to the vertical value at the last scenes, mm |
| S-04A\_cycle | S-04A: the missing phase cycle in the ascending stack |
| S-09\_estimate | S-09 Marchetti Stone showroom: vertical movement from one geometry |
| Temperature | Temperature adjustment: how the coefficient was fitted |
| Parameters | Parameters used by every other sheet |
| Run\_settings | Processing settings as recorded in the run logs |
| Scenes | Scenes ordered, used and not used, with conditions at each acquisition |
| Vertical\_series | Vertical and east-west movement since baseline at each descending scene date, mm |
| Asc\_working | Ascending 043: from delivered points to the line-of-sight movement used |
| Dsc\_working | Descending 096: from delivered points to the line-of-sight movement used |
| Site\_dates | Site dates and groundwater readings used for context |
| Sectors | Sector, reference and check area outlines |
| Report\_index | Where each number in the report is found |
| Asc\_points | Ascending 043: persistent scatterer points as delivered |
| Dsc\_points | Descending 096: persistent scatterer points as delivered |

**Sheet: Results\_by\_sector**

| Movement since baseline by sector, last usable scenes 17 January (ascending) and 21 January 2026 (descending) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Settlement and westward movement negative. Level by settlement only; the structure level is on Review\_levels. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sector | Structure | Points asc. | Points desc. | LOS asc., mm | LOS desc., mm | Vertical, mm | Vertical, in | Vertical 95% +/-, mm | East-west, mm | East-west 95% +/-, mm | Vertical at end Sept 2025, mm | Change in this period, mm | Level by settlement | 95% range lies wholly inside that level? | Remark |
| S-01A | Old Pumping Station | 30 | 31 | -12.8319 | -3.7196 | -10.5178 | -0.4141 | 1.5 | 7.4737 | 2.0598 | -3.1755 | -7.3423 | Normal | yes |   |
| S-01B | Old Pumping Station | 25 | 29 | -3.4772 | 0.2514 | -2.0985 | -0.0826 | 1.5 | 3.1246 | 2.0598 | -1.0377 | -1.0608 | Normal | yes |   |
| S-02A | 2121 Half Street offices | 43 | 43 | -8.4699 | -15.2452 | -14.5754 | -0.5738 | 1.5 | -6.2327 | 2.0598 | -4.2396 | -10.3358 | Alert | yes |   |
| S-02B | 2121 Half Street offices | 32 | 44 | -5.6748 | -8.8228 | -8.9351 | -0.3518 | 1.5 | -2.9612 | 2.0598 | -2.5958 | -6.3393 | Normal | yes |   |
| S-03A | Carrollsburg Row, nos. 2110-2124 | 33 | 35 | -5.2671 | -8.3135 | -8.3674 | -0.3294 | 1.5 | -2.8572 | 2.0598 | -2.7717 | -5.5958 | Normal | yes |   |
| S-03B | Carrollsburg Row, nos. 2110-2124 | 28 | 37 | -2.8258 | -4.6079 | -4.5773 | -0.1802 | 1.5 | -1.6619 | 2.0598 | -1.3502 | -3.2271 | Normal | yes |   |
| S-04A | Firth Electrical Supply | 36 | 52 | -18.7464 | -26.9641 | -28.2146 | -1.1108 | 1.5 | -7.8775 | 2.0598 | -4.3695 | -23.8451 | Action | yes | One 15.5 mm cycle added in ascending (S-04A\_cycle) |
| S-04B | Firth Electrical Supply | 42 | 47 | -10.4668 | -15.6382 | -16.1013 | -0.6339 | 1.5 | -4.9074 | 2.0598 | -2.7025 | -13.3987 | Alert | yes |   |
| S-05A | V Street Lofts | 37 | 42 | -7.2273 | -6.4363 | -8.5148 | -0.3352 | 1.5 | 0.4193 | 2.0598 | -2.0996 | -6.4151 | Normal | yes |   |
| S-05B | V Street Lofts | 33 | 41 | -4.3399 | -4.3219 | -5.3857 | -0.212 | 1.5 | -0.147 | 2.0598 | -1.5588 | -3.8269 | Normal | yes |   |
| S-06A | Fleet maintenance garage | 25 | 36 | -8.2673 | -7.2641 | -9.6814 | -0.3812 | 1.5 | 0.5656 | 2.0598 | -3.1457 | -6.5357 | Normal | yes |   |
| S-06B | Fleet maintenance garage | 25 | 30 | -5.0794 | -4.5901 | -6.024 | -0.2372 | 1.5 | 0.2365 | 2.0598 | -1.8392 | -4.1848 | Normal | yes |   |
| S-07A | The Aldine | 108 | 118 | -6.006 | -3.9537 | -6.2434 | -0.2458 | 2.5058 | 1.5663 | 2.0598 | -2.9883 | -3.2551 | Normal | yes | Large temperature adjustment (Temperature) |
| S-07B | The Aldine | 34 | 40 | -4.8945 | -2.9401 | -4.9197 | -0.1937 | 1.5 | 1.5226 | 2.0598 | -2.6429 | -2.2768 | Normal | yes |   |
| S-08 | Buzzard Point boathouse | 32 | 38 | -3.8368 | -2.021 | -3.6873 | -0.1452 | 1.5 | 1.4412 | 2.0598 | -1.4311 | -2.2562 | Normal | yes |   |
| S-09 | Marchetti Stone showroom | 0 | 33 | n/a | -7.5781 | -13.4081 | -0.5279 | 2.7455 | 4.8643 | inferred | -4.2132 | -9.1948 | Alert | no | Estimate. One geometry, east-west inferred (S-09\_estimate) |
| S-10 | Substation 14 control house | 25 | 27 | -3.5722 | -3.8317 | -4.5968 | -0.181 | 1.5 | -0.3606 | 2.0598 | -1.406 | -3.1908 | Normal | yes |   |
| S-11 | Potomac Avenue garage | 47 | 55 | -2.2995 | -2.0117 | -2.6875 | -0.1058 | 1.5 | 0.1649 | 2.0598 | -1.0144 | -1.6732 | Normal | yes |   |
| S-12 | Tidewater Cold Storage | 52 | 61 | -6.269 | -4.6767 | -6.845 | -0.2695 | 1.5 | 1.1549 | 2.0598 | -3.2364 | -3.6086 | Normal | yes |   |
| Reference and check areas |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CK-1 | Check area | 27 | 28 | -1.1304 | -0.4444 | -0.9962 | -0.0392 | 1.5 | 0.5565 | 2.0598 |   |   |   |   |   |
| CK-2 | Check area | 22 | 31 | -0.8494 | -1.0919 | -1.2009 | -0.0473 | 1.5 | -0.2436 | 2.0598 |   |   |   |   |   |
| REF-A | Reference area | 33 | 41 | 0 | 0 | 0 | 0 | 1.5 | 0 | 2.0598 |   |   |   |   |   |

**Sheet: Angular\_distortion**

| Angular distortion between sectors A and B |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Difference in settlement divided by the distance between sector centres (Plan 6). |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Structure | Class | A to B, m | Vertical A, mm | Vertical B, mm | Difference, mm | Difference 95% +/-, mm | Distortion, 1 in | 1 in, at upper 95% | 1 in, at lower 95% | Alert at 1 in | Level by distortion |
| S-01 | Old Pumping Station | M | 12.5 | -10.5178 | -2.0985 | 8.4193 | 2.1213 | 1484.69 | 1185.89 | 1984.77 | 2000 | Alert |
| S-02 | 2121 Half Street offices | F | 18 | -14.5754 | -8.9351 | 5.6403 | 2.1213 | 3191.31 | 2319.1 | 5115.1 | 1000 | Normal |
| S-03 | Carrollsburg Row, nos. 2110-2124 | M | 18 | -8.3674 | -4.5773 | 3.7902 | 2.1213 | 4749.12 | 3044.91 | 10785.8 | 2000 | Normal |
| S-04 | Firth Electrical Supply | F | 18 | -28.2146 | -16.1013 | 12.1133 | 2.1213 | 1485.97 | 1264.52 | 1801.44 | 1000 | Normal |
| S-05 | V Street Lofts | F | 13 | -8.5148 | -5.3857 | 3.129 | 2.1213 | 4154.63 | 2476.02 | 12900.5 | 1000 | Normal |
| S-06 | Fleet maintenance garage | F | 13 | -9.6814 | -6.024 | 3.6574 | 2.1213 | 3554.44 | 2249.64 | 8463.14 | 1000 | Normal |
| S-07 | The Aldine | F | 21 | -6.2434 | -4.9197 | 1.3237 | 2.9205 | 15864.9 | 4947.98 | no limit | 1000 | Normal |
| S-01: difference that equals the class M Alert limit, mm |   |   |   |   |   | 6.25 |   |   |   |   |   |   |

**Sheet: Review\_levels**

| Review level of each structure |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The higher of the two measures (Plan 6). Reasons in words are in the report, Table 4-3. |   |   |   |   |   |   |   |   |
| No. | Structure | Class | Largest settlement, in | Level by settlement | Distortion, 1 in | Level by distortion | REVIEW LEVEL | Reason |
| S-01 | Old Pumping Station | M | 0.4141 | Normal | 1484.69 | Alert | Alert | Settlement 0.41 in (Normal); distortion 1/1,485, class M (Alert) |
| S-02 | 2121 Half Street offices | F | 0.5738 | Alert | 3191.31 | Normal | Alert | Settlement 0.57 in (Alert); distortion 1/3,191, class F (Normal) |
| S-03 | Carrollsburg Row, nos. 2110-2124 | M | 0.3294 | Normal | 4749.12 | Normal | Normal | Settlement 0.33 in (Normal); distortion 1/4,749, class M (Normal) |
| S-04 | Firth Electrical Supply | F | 1.1108 | Action | 1485.97 | Normal | Action | Settlement 1.11 in (Action); distortion 1/1,486, class F (Normal) |
| S-05 | V Street Lofts | F | 0.3352 | Normal | 4154.63 | Normal | Normal | Settlement 0.34 in (Normal); distortion 1/4,155, class F (Normal) |
| S-06 | Fleet maintenance garage | F | 0.3812 | Normal | 3554.44 | Normal | Normal | Settlement 0.38 in (Normal); distortion 1/3,554, class F (Normal) |
| S-07 | The Aldine | F | 0.2458 | Normal | 15864.9 | Normal | Normal | Settlement 0.25 in (Normal); distortion 1/15,865, class F (Normal) |
| S-08 | Buzzard Point boathouse | F | 0.1452 | Normal | one sector | n/a | Normal | Settlement 0.15 in (Normal); one sector, no distortion |
| S-09 | Marchetti Stone showroom | F | 0.5279 | Alert | one sector | n/a | Alert | Settlement 0.53 in (Alert); one sector, no distortion. Estimate from one geometry |
| S-10 | Substation 14 control house | F | 0.181 | Normal | one sector | n/a | Normal | Settlement 0.18 in (Normal); one sector, no distortion |
| S-11 | Potomac Avenue garage | F | 0.1058 | Normal | one sector | n/a | Normal | Settlement 0.11 in (Normal); one sector, no distortion |
| S-12 | Tidewater Cold Storage | F | 0.2695 | Normal | one sector | n/a | Normal | Settlement 0.27 in (Normal); one sector, no distortion |

**Sheet: Levelling\_comparison**

| Satellite and levelling at the same dates |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Both start at zero before dewatering: levelling on 25 June 2025 (round 1), satellite at the mean of the three baseline scenes. Satellite values interpolated in time to the day of each round. Round 8 (28 January 2026) was not run. |   |   |   |   |   |   |   |   |   |
| A. Elevations as levelled, US survey feet, NAVD88, held to DBM-1 |   |   |   |   |   |   |   |   |   |
| Point | Sector | 2025-06-25 | 2025-07-23 | 2025-08-20 | 2025-09-17 | 2025-10-22 | 2025-11-19 | 2025-12-17 |   |
| LP-01 | S-01A | 11.4204 | 11.4184 | 11.4154 | 11.4121 | 11.4065 | 11.3993 | 11.3939 |   |
| LP-02 | S-02A | 12.8746 | 12.8712 | 12.8678 | 12.8629 | 12.8553 | 12.8442 | 12.8349 |   |
| LP-04W | S-04A | 10.9605 | 10.9576 | 10.9544 | 10.9487 | 10.9401 | 10.8959 | 10.8855 |   |
| LP-04E | S-04B | 11.2094 | 11.2089 | 11.2064 | 11.2026 | 11.1977 | 11.1766 | 11.1689 |   |
| LP-05 | S-05A | 13.0559 | 13.0538 | 13.0516 | 13.0476 | 13.0424 | 13.0353 | 13.033 |   |
| LP-06 | S-06A | 9.3816 | 9.3802 | 9.377 | 9.3745 | 9.3695 | 9.3621 | 9.3571 |   |
| LP-10 | S-10 | 12.1406 | 12.1395 | 12.1391 | 12.1379 | 12.1351 | 12.131 | 12.1303 |   |
| LP-12 | S-12 | 8.772 | 8.7698 | 8.7659 | 8.7645 | 8.7615 | 8.759 | 8.7568 |   |
| DBM-2 | (check) | 21.3368 | 21.3366 | 21.3366 | 21.3362 | 21.3365 | 21.3372 | 21.337 |   |
| Loop misclosure, ft |   | -0.0008 | 0.0007 | 0.0002 | 0.0001 | -0.0017 | -0.0008 | -0.0015 |   |
| Allowable, ft |   | 0.004 | 0.004 | 0.004 | 0.004 | 0.004 | 0.004 | 0.004 |   |
| B. Levelled movement since round 1, mm (settlement negative) |   |   |   |   |   |   |   |   |   |
| Point | Sector | 2025-06-25 | 2025-07-23 | 2025-08-20 | 2025-09-17 | 2025-10-22 | 2025-11-19 | 2025-12-17 |   |
| LP-01 | S-01A | 0 | -0.6096 | -1.524 | -2.5298 | -4.2367 | -6.4313 | -8.0772 |   |
| LP-02 | S-02A | 0 | -1.0363 | -2.0726 | -3.5662 | -5.8827 | -9.2659 | -12.1006 |   |
| LP-04W | S-04A | 0 | -0.8839 | -1.8593 | -3.5966 | -6.2179 | -19.6901 | -22.86 |   |
| LP-04E | S-04B | 0 | -0.1524 | -0.9144 | -2.0726 | -3.5662 | -9.9975 | -12.3444 |   |
| LP-05 | S-05A | 0 | -0.6401 | -1.3106 | -2.5298 | -4.1148 | -6.2789 | -6.9799 |   |
| LP-06 | S-06A | 0 | -0.4267 | -1.4021 | -2.1641 | -3.6881 | -5.9436 | -7.4676 |   |
| LP-10 | S-10 | 0 | -0.3353 | -0.4572 | -0.823 | -1.6764 | -2.9261 | -3.1394 |   |
| LP-12 | S-12 | 0 | -0.6706 | -1.8593 | -2.286 | -3.2004 | -3.9624 | -4.633 |   |
| DBM-2 | (check) | 0 | -0.061 | -0.061 | -0.1829 | -0.0914 | 0.1219 | 0.061 |   |
| C. Position of each round between scenes |   |   |   |   |   |   |   |   |   |
| Point | Sector | 2025-06-25 | 2025-07-23 | 2025-08-20 | 2025-09-17 | 2025-10-22 | 2025-11-19 | 2025-12-17 |   |
| Ascending scene before (position) |   | 13 | 15 | 17 | 19 | 23 | 23 | 26 |   |
| Weight on the next scene |   | 0.2727 | 0.8182 | 0.6818 | 0.9091 | 0.0303 | 0.8788 | 0.1818 |   |
| Descending scene before (position) |   | 11 | 14 | 17 | 19 | 22 | 25 | 27 |   |
| Weight on the next scene |   | 0.9091 | 0.4545 | 0 | 0.5455 | 0.7273 | 0.2727 | 0.8182 |   |
| D. Satellite vertical movement at the same dates, mm |   |   |   |   |   |   |   |   |   |
| Point | Sector | 2025-06-25 | 2025-07-23 | 2025-08-20 | 2025-09-17 | 2025-10-22 | 2025-11-19 | 2025-12-17 |   |
| LP-01 | S-01A | -0.0394 | -0.6851 | -1.7475 | -2.5934 | -3.9778 | -7.0481 | -8.1041 |   |
| LP-02 | S-02A | -0.0659 | -0.8219 | -2.058 | -3.7447 | -5.7851 | -9.8976 | -11.4853 |   |
| LP-04W | S-04A | -0.0129 | -0.5979 | -1.918 | -3.3354 | -6.4483 | -19.8855 | -23.724 |   |
| LP-04E | S-04B | -0.0494 | -0.7124 | -1.5899 | -2.5781 | -3.9205 | -11.2127 | -13.3017 |   |
| LP-05 | S-05A | -0.1087 | -0.5822 | -1.1213 | -2.0523 | -3.5291 | -5.8789 | -6.5516 |   |
| LP-06 | S-06A | -0.0969 | -0.8549 | -1.8581 | -2.6171 | -3.7332 | -6.6806 | -7.9036 |   |
| LP-10 | S-10 | -0.1967 | -0.6111 | -0.7637 | -1.5118 | -1.3665 | -3.1635 | -3.7145 |   |
| LP-12 | S-12 | -0.2907 | -0.3615 | -2.388 | -2.7426 | -3.6637 | -5.4403 | -5.319 |   |
| E. Satellite minus levelling, mm (positive = satellite shows less settlement) |   |   |   |   |   |   |   |   |   |
| Point | Sector | 2025-06-25 | 2025-07-23 | 2025-08-20 | 2025-09-17 | 2025-10-22 | 2025-11-19 | 2025-12-17 | RMS, rounds 5 to 7 |
| LP-01 | S-01A | -0.0394 | -0.0755 | -0.2235 | -0.0635 | 0.2589 | -0.6168 | -0.0269 | 0.3865 |
| LP-02 | S-02A | -0.0659 | 0.2145 | 0.0146 | -0.1785 | 0.0976 | -0.6316 | 0.6153 | 0.5122 |
| LP-04W | S-04A | -0.0129 | 0.286 | -0.0588 | 0.2613 | -0.2304 | -0.1954 | -0.864 | 0.5284 |
| LP-04E | S-04B | -0.0494 | -0.56 | -0.6755 | -0.5055 | -0.3543 | -1.2152 | -0.9573 | 0.9163 |
| LP-05 | S-05A | -0.1087 | 0.0579 | 0.1893 | 0.4775 | 0.5858 | 0.4 | 0.4283 | 0.4784 |
| LP-06 | S-06A | -0.0969 | -0.4282 | -0.456 | -0.453 | -0.0451 | -0.7369 | -0.4359 | 0.495 |
| LP-10 | S-10 | -0.1967 | -0.2758 | -0.3065 | -0.6888 | 0.3099 | -0.2374 | -0.5751 | 0.4013 |
| LP-12 | S-12 | -0.2907 | 0.3091 | -0.5287 | -0.4566 | -0.4633 | -1.4779 | -0.686 | 0.978 |
| RMS of the eight points |   |   | 0.3173 | 0.3754 | 0.4295 | 0.3375 | 0.8092 | 0.6341 |   |
| Mean of the eight points |   |   | -0.059 | -0.2556 | -0.2009 | 0.0199 | -0.5889 | -0.3127 |   |
| RMS, rounds 5 to 7 (this period) |   | 0.6247 |   |   |   |   |   |   |   |
| RMS, rounds 2 to 7 |   | 0.5159 |   |   |   |   |   |   |   |
| Mean, rounds 5 to 7 |   | -0.2939 |   |   |   |   |   |   |   |
| Largest difference, either sign, rounds 2 to 7 |   | 1.4779 |   |   |   |   |   |   |   |
| F. As D but without the temperature adjustment, satellite minus levelling, mm |   |   |   |   |   |   |   |   |   |
| Point | Sector | 2025-06-25 | 2025-07-23 | 2025-08-20 | 2025-09-17 | 2025-10-22 | 2025-11-19 | 2025-12-17 |   |

… (15 more rows in the original file)

**Sheet: Uncertainty**

| Uncertainty at 95 percent confidence: what it rests on |   |   |
|---|---|---|
| The levelling is an independent measurement from a different benchmark. The differences therefore carry the errors of both methods, including any movement of REF-A. |   |   |
| Vertical movement of a sector seen in both geometries | Value | Working |
| RMS satellite minus levelling, rounds 5 to 7, mm | 0.6247 | 8 points x 3 rounds = 24 differences |
| Number of independent points | 8 | Rounds at one point are not independent, so the count is points, not differences |
| Student t, 95%, two-sided | 2.306 |   |
| 95% uncertainty, mm (calculated) | 1.4406 | t x RMS |
| 95% uncertainty adopted, mm | 1.5 | Rounded up. Named U\_95 in the workbook |
| Largest single difference in rounds 2 to 7, mm | 1.4779 | Check on the adopted value |
| Differences in rounds 5 to 7 larger than the adopted value, count | 0 | Out of 24 |
| Check areas (should read zero) | Value | Working |
| CK-1 vertical at the last scenes, mm | -0.9962 |   |
| CK-1 largest vertical reading in the period, either sign, mm | 1.2396 |   |
| CK-1 largest east-west reading in the period, either sign, mm | 0.8218 |   |
| CK-2 vertical at the last scenes, mm | -1.2009 |   |
| CK-2 largest vertical reading in the period, either sign, mm | 1.2009 |   |
| CK-2 largest east-west reading in the period, either sign, mm | 1.0455 |   |
| Values derived from it | Value | Working |
| East-west movement, 95%, mm | 2.0598 | Same line-of-sight error through the east-west multipliers. Not checked by an independent measurement |
| Difference between two sectors, 95%, mm | 2.1213 | Errors of A and B taken as independent |
| The Aldine: coefficient uncertainty, per deg C (x 1e-6) | 1 | Temperature sheet |
| The Aldine: effect of that on the sector, mm | 0.7665 | coefficient x height x temperature change |
| The Aldine: RMS of the adjusted vertical before dewatering, mm | 0.9276 | What the adjustment leaves behind when nothing was happening |
| The Aldine S-07A, 95%, mm | 2.5058 | Root sum of squares. No levelling check at this building |
| S-09 (one geometry), 95%, mm | 2.7455 | S-09\_estimate |
| Possible north-south effect on vertical, mm per mm | 0.1332 | Not included above. Matters most north and south of the shaft (S-05, S-06) |
| North-south effect for 7.5 mm of movement, mm | 0.9993 | 7.5 mm is about the largest east-west value away from S-04 |

**Sheet: Report2\_restated**

| Report No. 2 values restated: end of September 2025 (ascending 29 September, descending 22 September) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Issued = as printed in KIG-0417-R02 Table 3-1. Recomputed = today's stacks by the Report No. 2 method. Restated = with the temperature adjustment, and for S-09 with an east-west value. |   |   |   |   |   |   |   |   |   |   |
| Sector | Structure | Issued, vertical, mm | Issued, east-west, mm | Recomputed, vertical, mm | Recomputed minus issued, mm | Restated, east-west, mm | Restated, vertical, mm | Restated minus issued, mm | Restated, in | Level, restated |
| S-01A | Old Pumping Station | -3.6 | 2.1 | -3.5817 | 0.0183 | 2.2873 | -3.1755 | 0.4245 | -0.125 | Normal |
| S-01B | Old Pumping Station | -1.4 | 0.6 | -1.377 | 0.023 | 0.7384 | -1.0377 | 0.3623 | -0.0409 | Normal |
| S-02A | 2121 Half Street offices | -4.6 | -2 | -4.5454 | 0.0546 | -1.85 | -4.2396 | 0.3604 | -0.1669 | Normal |
| S-02B | 2121 Half Street offices | -2.9 | -1.4 | -2.8865 | 0.0135 | -1.2687 | -2.5958 | 0.3042 | -0.1022 | Normal |
| S-03A | Carrollsburg Row, nos. 2110-2124 | -3.2 | -1 | -3.1897 | 0.0103 | -0.8052 | -2.7717 | 0.4283 | -0.1091 | Normal |
| S-03B | Carrollsburg Row, nos. 2110-2124 | -1.9 | -1.2 | -1.7688 | 0.1312 | -1.1029 | -1.3502 | 0.5498 | -0.0532 | Normal |
| S-04A | Firth Electrical Supply | -4.9 | -1.3 | -4.9067 | -0.0067 | -1.0259 | -4.3695 | 0.5305 | -0.172 | Normal |
| S-04B | Firth Electrical Supply | -3.3 | -1 | -3.2855 | 0.0145 | -0.7836 | -2.7025 | 0.5975 | -0.1064 | Normal |
| S-05A | V Street Lofts | -2.8 | -0.2 | -2.7312 | 0.0688 | 0.0471 | -2.0996 | 0.7004 | -0.0827 | Normal |
| S-05B | V Street Lofts | -2 | -0.4 | -2.1884 | -0.1884 | 0.0421 | -1.5588 | 0.4412 | -0.0614 | Normal |
| S-06A | Fleet maintenance garage | -3.3 | -0.4 | -3.3796 | -0.0796 | -0.2376 | -3.1457 | 0.1543 | -0.1238 | Normal |
| S-06B | Fleet maintenance garage | -2.2 | -0.5 | -2.0678 | 0.1322 | -0.6317 | -1.8392 | 0.3608 | -0.0724 | Normal |
| S-07A | The Aldine | -5.6 | -1.1 | -5.5668 | 0.0332 | -0.06 | -2.9883 | 2.6117 | -0.1176 | Normal |
| S-07B | The Aldine | -2.8 | 0 | -2.9216 | -0.1216 | 0.2549 | -2.6429 | 0.1571 | -0.1041 | Normal |
| S-08 | Buzzard Point boathouse | -1.6 | 0.4 | -1.6851 | -0.0851 | 0.4788 | -1.4311 | 0.1689 | -0.0563 | Normal |
| S-09 | Marchetti Stone showroom | -3.4 | n/a | -3.3974 | 0.0026 | 1.358 | -4.2132 | -0.8132 | -0.1659 | Normal |
| S-10 | Substation 14 control house | -1.8 | -0.6 | -1.5922 | 0.2078 | -0.7014 | -1.406 | 0.394 | -0.0554 | Normal |
| S-11 | Potomac Avenue garage | -1.4 | -1 | -1.5145 | -0.1145 | -0.7403 | -1.0144 | 0.3856 | -0.0399 | Normal |
| S-12 | Tidewater Cold Storage | -3.6 | 0.1 | -3.4144 | 0.1856 | -0.0394 | -3.2364 | 0.3636 | -0.1274 | Normal |
| Largest recomputed minus issued, either sign, mm |   |   |   |   | 0.2078 |   |   |   |   |   |
| S-01 distortion, restated, 1 in |   |   |   |   | 5847.36 |   |   |   |   |   |
| Smallest 1 in N of the seven two-sector structures, restated |   |   |   |   | 5847.36 |   |   |   |   |   |

**Sheet: Step\_by\_step**

| What each correction does to the vertical value at the last scenes, mm |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Step 0 is the two delivered files used as they are (all points, processor's own reference, S-09 as LOS / cos incidence). |   |   |   |   |   |   |   |   |   |
| Sector | Structure | LOS asc. as delivered | LOS desc. as delivered | Step 0. As delivered | Step 1. REF-A and coherence 0.80 | Step 2. Cycle at S-04A | Step 3. Temperature (S-09: east-west too). FINAL | Level by settlement, step 0 | Part of step 1 due to the 0.80 limit |
| S-01A | Old Pumping Station | -7.9059 | -4.7441 | -7.9437 | -11.7785 | -11.7785 | -10.5178 | Normal | -0.0178 |
| S-01B | Old Pumping Station | 1.6756 | -0.6046 | 0.7227 | -3.1519 | -3.1519 | -2.0985 | Normal | -0.0575 |
| S-02A | 2121 Half Street offices | -3.2572 | -16.0419 | -11.68 | -15.513 | -15.513 | -14.5754 | Normal | -0.0159 |
| S-02B | 2121 Half Street offices | -0.3504 | -9.5303 | -5.9142 | -9.8519 | -9.8519 | -8.9351 | Normal | -0.1206 |
| S-03A | Carrollsburg Row, nos. 2110-2124 | -0.3026 | -9.3829 | -5.7953 | -9.6568 | -9.6568 | -8.3674 | Normal | -0.0444 |
| S-03B | Carrollsburg Row, nos. 2110-2124 | 1.8907 | -5.6559 | -2.1527 | -5.8804 | -5.8804 | -4.5773 | Normal | 0.0894 |
| S-04A | Firth Electrical Supply | 1.4236 | -28.3212 | -15.9812 | -19.8329 | -29.8788 | -28.2146 | Alert | -0.0346 |
| S-04B | Firth Electrical Supply | -5.8895 | -17.1312 | -14.0323 | -17.8964 | -17.8964 | -16.1013 | Alert | -0.047 |
| S-05A | V Street Lofts | -2.9924 | -7.9611 | -6.6862 | -10.5061 | -10.5061 | -8.5148 | Normal | -0.0028 |
| S-05B | V Street Lofts | -0.141 | -5.8715 | -3.5953 | -7.3562 | -7.3562 | -5.3857 | Normal | 0.0562 |
| S-06A | Fleet maintenance garage | -2.7828 | -7.8546 | -6.4871 | -10.4093 | -10.4093 | -9.6814 | Normal | -0.1051 |
| S-06B | Fleet maintenance garage | 0.3602 | -5.1611 | -2.8472 | -6.7386 | -6.7386 | -6.024 | Normal | -0.0743 |
| S-07A | The Aldine | -6.5967 | -10.2977 | -10.4114 | -14.2971 | -14.2971 | -6.2434 | Normal | -0.0685 |
| S-07B | The Aldine | 0.3234 | -3.6525 | -1.9706 | -5.7812 | -5.7812 | -4.9197 | Normal | 0.0065 |
| S-08 | Buzzard Point boathouse | 1.5635 | -2.593 | -0.5364 | -4.5127 | -4.5127 | -3.6873 | Normal | -0.1592 |
| S-09 | Marchetti Stone showroom | n/a | -8.0253 | -10.2121 | -10.1987 | -10.1987 | -13.4081 | Normal |   |
| S-10 | Substation 14 control house | 1.8736 | -4.3198 | -1.3664 | -5.1682 | -5.1682 | -4.5968 | Normal | 0.0154 |
| S-11 | Potomac Avenue garage | 2.5086 | -3.2248 | -0.3023 | -4.2628 | -4.2628 | -2.6875 | Normal | -0.1434 |
| S-12 | Tidewater Cold Storage | -0.7198 | -5.1432 | -3.5349 | -7.3916 | -7.3916 | -6.845 | Normal | -0.0396 |
| CK-1 | Check area | 4.8856 | -0.4452 | 2.8936 | -0.9792 | -0.9792 | -0.9962 |   |   |
| CK-2 | Check area | 5.2173 | -1.0989 | 2.718 | -1.2028 | -1.2028 | -1.2009 |   |   |
| REF-A | Reference area | 5.9125 | -0.0106 | 3.8171 | 0 | 0 | 0 |   |   |
| Movement of the delivered ascending reference: LOS since baseline read at areas that should not move, mm |   |   |   |   |   |   |   |   |   |
| REF-A |   | 5.9125 |   |   |   |   |   |   |   |
| CK-1 |   | 4.8856 |   |   |   |   |   |   |   |
| CK-2 |   | 5.2173 |   |   |   |   |   |   |   |
| Points at or above 0.75 delivered, ascending |   |   |   | 1259 |   |   |   |   |   |
| Points at or above 0.80, ascending |   |   |   | 1043 |   |   |   |   |   |
| Points at or above 0.80, descending |   |   |   | 1269 |   |   |   |   |   |
| Points removed by the 0.80 limit, ascending |   |   |   | 216 |   |   |   |   |   |
| Distance of the delivered ascending reference from the centre of S-12, m |   |   |   | 0.8544 |   |   |   |   |   |
| Effect of the reference change on vertical, at any sector, mm |   |   |   | -3.8234 |   |   |   |   |   |

**Sheet: S-04A\_cycle**

| S-04A: the missing phase cycle in the ascending stack |   |   |   |   |   |
|---|---|---|---|---|---|
| No ascending scene was acquired between 21 October and 23 November 2025 (33 days). The processor can follow at most a quarter wavelength between scenes. |   |   |   |   |   |
| Step | Value |   |   |   |   |
| Ascending step 21 Oct to 23 Nov at S-04A as delivered, REF-A removed, mm | 4.1952 |   |   |   |   |
| Same step in the processor's own reference, mm | 5.6528 |   |   |   |   |
| Same, with one cycle added, mm | -9.8822 |   |   |   |   |
| Largest step the processor can follow, mm | 7.7675 |   |   |   |   |
| Same step with one cycle added, REF-A removed, mm | -11.3398 |   |   |   |   |
| Ascending step at S-04B, REF-A removed, mm | -6.6552 |   |   |   |   |
| Descending step 25 Oct to 27 Nov at S-04A, mm (three scenes inside the gap) | -14.8981 |   |   |   |   |
| Largest descending step between scenes at S-04A, mm | -6.7986 |   |   |   |   |
| Test of the number of cycles at S-04A, vertical mm | 0 cycles | -1 cycle | -2 cycles | +1 cycle | Levelling LP-04W |
| Round 6, 19 Nov 2025 | -11.0572 | -19.8855 | -28.7137 | -2.229 | -19.6901 |
| Round 7, 17 Dec 2025 | -13.6781 | -23.724 | -33.77 | -3.6322 | -22.86 |
| Satellite minus levelling, mm | 0 cycles | -1 cycle | -2 cycles | +1 cycle |   |
| Round 6, 19 Nov 2025 | 8.6329 | -0.1954 | -9.0236 | 17.4611 |   |
| Round 7, 17 Dec 2025 | 9.182 | -0.864 | -10.9099 | 19.2279 |   |
| S-04A at the last scenes | 0 cycles | -1 cycle (used) |   |   |   |
| Vertical, mm | -18.1687 | -28.2146 |   |   |   |
| East-west, mm | -20.8569 | -7.8775 |   |   |   |
| Effect of one cycle on vertical, mm | 10.0459 |   |   |   |   |
| Check that no other sector lost a cycle. Ascending step 21 Oct to 23 Nov as delivered (REF-A removed) against the descending step between the same two dates, mm. A lost cycle would show as a difference near 15.5. |   |   |   |   |   |
| Sector | Ascending step | Descending step, same dates | Difference |   |   |
| S-01A | -4.0876 | -2.1208 | -1.9668 |   |   |
| S-01B | -1.5896 | -0.6756 | -0.914 |   |   |
| S-02A | -3.3413 | -4.7484 | 1.4071 |   |   |
| S-02B | -2.0295 | -3.1584 | 1.129 |   |   |
| S-03A | -2.1818 | -2.8604 | 0.6786 |   |   |
| S-03B | -1.8004 | -2.0591 | 0.2586 |   |   |
| S-04A | 4.1952 | -14.2461 | 18.4413 |   |   |
| S-04B | -6.6552 | -7.7651 | 1.1099 |   |   |
| S-05A | -2.8089 | -2.4316 | -0.3773 |   |   |
| S-05B | -2.997 | -2.4102 | -0.5868 |   |   |
| S-06A | -2.8176 | -2.8428 | 0.0252 |   |   |
| S-06B | -1.8656 | -2.1864 | 0.3208 |   |   |
| S-07A | -4.0289 | -4.4747 | 0.4458 |   |   |
| S-07B | -1.1958 | -1.5757 | 0.3799 |   |   |
| S-08 | -1.0701 | -1.118 | 0.0479 |   |   |
| S-10 | -1.8496 | -1.586 | -0.2636 |   |   |
| S-11 | -1.5554 | -1.5312 | -0.0243 |   |   |
| S-12 | -1.4057 | -1.9192 | 0.5136 |   |   |

**Sheet: S-09\_estimate**

| S-09 Marchetti Stone showroom: vertical movement from one geometry |   |   |
|---|---|---|
| Only the descending stack sees S-09. LOS desc = east part x east-west + up part x vertical, so an east-west value is needed. It is taken from S-01A and S-01B, which lie at similar distance from the west wall. |   |   |
| Item | Value | Working |
| Easting of S-01A centre, m | 399050 | Sectors |
| Easting of S-01B centre, m | 399038 | Sectors |
| Easting of S-09 centre, m | 399042 | Sectors |
| Easting of the west wall, m | 399065 | Sectors (excavation outline) |
| Weight on S-01A | 0.4 | Linear in distance from the west wall |
| LOS descending, temperature adjusted, mm | -7.5781 | Dsc\_working block 5, last scene |
| East-west at S-01A, mm | 7.4737 | Vertical\_series |
| East-west at S-01B, mm | 3.1246 | Vertical\_series |
| East-west taken for S-09, mm | 4.8643 | Interpolated |
| Vertical, best estimate, mm | -13.4081 | Used in the results |
| Vertical if S-09 moved east only as much as S-01B, mm | -12.0616 | Lower bracket |
| Vertical if S-09 moved east as much as S-01A, mm | -15.4278 | Upper bracket |
| Vertical if there were no east-west movement, mm | -9.6432 | The Report No. 2 method. Not supported by S-01A and S-01B |
| Same, without the temperature adjustment, mm | -10.1987 | For comparison with the first look at the data |
| East-west movement at which S-09 reaches 0.50 in, mm | 3.9494 | Eastward |
| 95% uncertainty from line-of-sight measurement, mm | 2.1691 | U\_95 for two geometries converted to one |
| 95% uncertainty from the east-west value, mm | 1.6831 | Half the difference between S-01A and S-01B |
| 95% uncertainty, combined, mm | 2.7455 | Root sum of squares |

**Sheet: Temperature**

| Temperature adjustment: how the coefficient was fitted |   |   |   |   |   |
|---|---|---|---|---|---|
| Steel and concrete lengthen in summer and shorten in winter. A point high on a building moves; the foundation does not. Slope = change of line-of-sight movement per metre of point height, within one sector, on one scene. |   |   |   |   |   |
| Scene | Temp minus baseline, C | S-07A slope, mm/m | Slope minus baseline mean, mm/m | Up component | Used in fit (before 9 July 2025) |
| 2025-02-10 | -23.8611 | 0 | -0.1978 | 0.8211 | 1 |
| 2025-02-21 | -20.45 | 0.0217 | -0.1761 | 0.8211 | 1 |
| 2025-03-04 | -20.6944 | 0.004 | -0.1938 | 0.8211 | 1 |
| 2025-03-15 | -15 | 0.054 | -0.1438 | 0.8211 | 1 |
| 2025-03-26 | -16.6 | 0.0538 | -0.144 | 0.8211 | 1 |
| 2025-04-06 | -12.5056 | 0.0883 | -0.1095 | 0.8211 | 1 |
| 2025-04-17 | -7.4722 | 0.1449 | -0.0529 | 0.8211 | 1 |
| 2025-04-28 | -9.6333 | 0.1259 | -0.0719 | 0.8211 | 1 |
| 2025-05-09 | -8.1333 | 0.1305 | -0.0673 | 0.8211 | 1 |
| 2025-05-20 | -4.8778 | 0.1864 | -0.0114 | 0.8211 | 1 |
| 2025-05-31 | -4.8556 | 0.1553 | -0.0425 | 0.8211 | 1 |
| 2025-06-11 | -3.6833 | 0.1633 | -0.0346 | 0.8211 | 1 |
| 2025-06-22 | 1.9833 | 0.2079 | 0.0101 | 0.8211 | 1 |
| 2025-07-03 | 1.7 | 0.2223 | 0.0245 | 0.8211 | 1 |
| 2025-07-14 | 4.7833 | 0.2528 | 0.055 | 0.8211 | 0 |
| 2025-07-25 | 2.7389 | 0.2298 | 0.0319 | 0.8211 | 0 |
| 2025-08-05 | -3.0833 | 0.1834 | -0.0144 | 0.8211 | 0 |
| 2025-08-27 | -2.0167 | 0.2045 | 0.0067 | 0.8211 | 0 |
| 2025-09-07 | 4.2222 | 0.2322 | 0.0344 | 0.8211 | 0 |
| 2025-09-18 | -10.4056 | 0.1087 | -0.0891 | 0.8211 | 0 |
| 2025-09-29 | -5.9667 | 0.1293 | -0.0686 | 0.8211 | 0 |
| 2025-10-10 | -9.7889 | 0.1213 | -0.0765 | 0.8211 | 0 |
| 2025-10-21 | -10.4 | 0.1079 | -0.0899 | 0.8211 | 0 |
| 2025-11-23 | -19.85 | 0.0222 | -0.1756 | 0.8211 | 0 |
| 2025-12-04 | -22.4611 | -0.0012 | -0.1991 | 0.8211 | 0 |
| 2025-12-15 | -21.3833 | -0.0092 | -0.207 | 0.8211 | 0 |
| 2025-12-26 | -20.6278 | 0.0196 | -0.1782 | 0.8211 | 0 |
| 2026-01-06 | -21.0444 | 0.0136 | -0.1842 | 0.8211 | 0 |
| 2026-01-17 | -26.0833 | -0.0263 | -0.2241 | 0.8211 | 0 |
| 2025-02-14 | -23.3519 | 0 | -0.1991 | 0.7859 | 1 |
| 2025-02-25 | -17.5963 | 0.0559 | -0.1432 | 0.7859 | 1 |
| 2025-03-08 | -20.4241 | 0.0212 | -0.1779 | 0.7859 | 1 |
| 2025-03-19 | -16.6741 | 0.0607 | -0.1384 | 0.7859 | 1 |
| 2025-03-30 | -19.9963 | 0.0303 | -0.1688 | 0.7859 | 1 |
| 2025-04-21 | -11.5019 | 0.1094 | -0.0897 | 0.7859 | 1 |
| 2025-05-02 | -12.4407 | 0.0952 | -0.1039 | 0.7859 | 1 |
| 2025-05-13 | -10.1574 | 0.1376 | -0.0615 | 0.7859 | 1 |
| 2025-05-24 | -4.2185 | 0.1796 | -0.0195 | 0.7859 | 1 |
| 2025-06-04 | -1.6241 | 0.2069 | 0.0078 | 0.7859 | 1 |
| 2025-06-15 | -1.4852 | 0.1852 | -0.0139 | 0.7859 | 1 |
| 2025-06-26 | 0.7037 | 0.2079 | 0.0088 | 0.7859 | 1 |
| 2025-07-07 | 0.7815 | 0.2043 | 0.0052 | 0.7859 | 1 |
| 2025-07-18 | -1.1574 | 0.1883 | -0.0108 | 0.7859 | 0 |
| 2025-07-29 | -1.8074 | 0.1826 | -0.0165 | 0.7859 | 0 |
| 2025-08-09 | 4.5704 | 0.2658 | 0.0667 | 0.7859 | 0 |
| 2025-08-20 | 1.5704 | 0.2303 | 0.0312 | 0.7859 | 0 |
| 2025-08-31 | -3.6407 | 0.177 | -0.0221 | 0.7859 | 0 |
| 2025-09-11 | -1.7741 | 0.1966 | -0.0025 | 0.7859 | 0 |
| 2025-09-22 | -10.9019 | 0.098 | -0.1011 | 0.7859 | 0 |
| 2025-10-03 | -8.6407 | 0.148 | -0.0511 | 0.7859 | 0 |
| 2025-10-14 | -5.5296 | 0.1513 | -0.0478 | 0.7859 | 0 |
| 2025-10-25 | -13.4796 | 0.0665 | -0.1326 | 0.7859 | 0 |
| 2025-11-05 | -10.4463 | 0.1099 | -0.0892 | 0.7859 | 0 |
| 2025-11-16 | -20.6463 | -0.0051 | -0.2042 | 0.7859 | 0 |
| 2025-11-27 | -22.4463 | -0.0143 | -0.2134 | 0.7859 | 0 |
| 2025-12-08 | -21.3463 | -0.0062 | -0.2053 | 0.7859 | 0 |
| 2025-12-19 | -22.0907 | -0.0188 | -0.2179 | 0.7859 | 0 |

… (79 more rows in the original file)

**Sheet: Parameters**

| Parameters used by every other sheet |   |   |   |
|---|---|---|---|
| Blue = input taken from a source file or the Monitoring Plan. Black = formula. Change an input here and the whole workbook follows. |   |   |   |
| Item | Ascending 043 | Descending 096 | Source |
| Platform heading, deg | 349.6 | 190.4 | Run logs |
| Incidence angle, deg | 34.8 | 38.2 | Run logs |
| Line of sight, east component | -0.5613 | 0.6082 | Ground-to-satellite unit vector, right-looking; positive = toward the satellite |
| Line of sight, north component | -0.103 | -0.1116 | Ground-to-satellite unit vector, right-looking; positive = toward the satellite |
| Line of sight, up component | 0.8211 | 0.7859 | Ground-to-satellite unit vector, right-looking; positive = toward the satellite |
| Multiplier for vertical | 0.6467 | 0.5968 | Vertical = B10 x LOS asc + C10 x LOS desc, north-south taken as zero |
| Multiplier for east-west | -0.8355 | 0.873 | East-west = B11 x LOS asc + C11 x LOS desc, east positive |
| Vertical error per mm of real northward movement, mm | -0.1332 |   | Neither geometry separates north-south movement |
| Item | Value |   | Source |
| Temporal coherence accepted, at least | 0.8 |   | Plan 4.4 |
| Radar wavelength, mm | 31.07 |   | Run logs |
| One phase cycle in line of sight, mm | 15.535 |   | Half the wavelength |
| Largest step the processor can follow between scenes, mm | 7.7675 |   | Quarter wavelength; unwrapping limit (-pi, +pi\] in the run logs |
| Temperature coefficient used, per deg C (x 1e-6) | 10.5 |   | Fitted on sheet Temperature |
| Mean height of REF-A points, m | 0.7182 |   | Asc\_working |
| Mean height of REF-A points, descending, m | 0.678 |   | Dsc\_working |
| Millimetres per inch | 25.4 |   | Definition |
| Millimetres per US survey foot | 304.801 |   | Definition (1200/3937 m) |
| Settlement, Alert, in | 0.5 |   | Plan 6 |
| Settlement, Action, in | 1 |   | Plan 6 |
| Angular distortion, class M, Alert, 1/ | 2000 |   | Plan 6 |
| Angular distortion, class M, Action, 1/ | 1000 |   | Plan 6 |
| Angular distortion, class F, Alert, 1/ | 1000 |   | Plan 6 |
| Angular distortion, class F, Action, 1/ | 500 |   | Plan 6 |

… (10 more sheets in the original file: Run\_settings, Scenes, Vertical\_series, Asc\_working, Dsc\_working, Site\_dates, Sectors, Report\_index, Asc\_points, Dsc\_points)

## KIG-0417-R03\_Satellite\_Monitoring\_Report\_3.docx

[Open the file](output/KIG-0417-R03_Satellite_Monitoring_Report_3.docx) · Word document, 1.5 MB

Buzzard Point Pumping Station Replacement, Washington, DC  
Period 1 October 2025 to 31 January 2026  
KIG-0417-R03, issued 20 February 2026

Prepared for Buzzard Point Constructors JV (BPC). Copy to the Engineer, Kenneth King, PE, Stannard King Associates  
Prepared by Kenilworth Instrumentation & Geomonitoring, Inc. (KIG)  
Author: Mei Boyd Reviewed and signed: Regina Hansen, see the end of section 8

#### 1 Summary

This report says how far twelve structures near the Buzzard Point excavation have moved since early July 2025, just before groundwater pumping started. The movement was measured by radar from satellites. Surveyors checked seven of the structures with precise levels.

**One structure is at review level Action, three are at Alert and eight are at Normal.** A review level is a trigger set in the Monitoring Plan. It says how much movement was measured. It does not say that a building is safe, unsafe or damaged. That judgment belongs to the Engineer.

- **Firth Electrical Supply is at Action.** The side nearer the excavation has settled 1.11 in (28.2 mm). The Action level starts at 1.00 in. Of this, 0.94 in came during this period, most of it between late October and late November.

- **2121 Half Street offices is at Alert.** The side nearer the excavation has settled 0.57 in (14.6 mm). The Alert level starts at 0.50 in.

- **Old Pumping Station is at Alert because it has settled unevenly.** One end has settled 0.41 in and the other 0.08 in, with about 41 ft between the centers of the two parts. The limit for uneven settlement is tighter for brick buildings.

- **Marchetti Stone showroom is at Alert on an estimate.** Only one of the two satellite views can see it, and there are no survey points on it. The best estimate is 0.53 in. The true value is likely to lie between 0.42 and 0.64 in, so it could be a little below the Alert level.

- The other eight structures are at Normal. The most any of them has settled is 0.38 in, at the Fleet maintenance garage.

**Settlement had not stopped** when the last images were taken. Firth Electrical Supply settled a further 0.18 in (4.6 mm) between 19 December and 21 January.

**How sure we are.** For most structures the settlement is good to ±0.06 in (±1.5 mm), 19 times out of 20. For the tower of The Aldine it is ±0.10 in and for Marchetti Stone ±0.11 in. The last satellite images are from 17 and 21 January 2026 and the last survey is from 17 December 2025. This report contains no measurement of anything that happened later.

**Report No. 2 is corrected.** Its accuracy of ±1 mm is withdrawn and some of its values change (section 7). Every structure was at Normal at the end of September 2025, and that stands.

Table 1-1 Review level of each structure, January 2026

| **No.** | **Structure**                    | **Review level** | **Largest settlement, in** | **mm** | **Reason**                                                           |
|---------|----------------------------------|------------------|----------------------------|--------|----------------------------------------------------------------------|
| S-01    | Old Pumping Station              | **Alert**        | 0.41                       | 10.5   | Uneven settlement of a brick building                                |
| S-02    | 2121 Half Street offices         | **Alert**        | 0.57                       | 14.6   | Settlement above 0.50 in                                             |
| S-03    | Carrollsburg Row, nos. 2110-2124 | **Normal**       | 0.33                       | 8.4    | Below both limits                                                    |
| S-04    | Firth Electrical Supply          | **Action**       | 1.11                       | 28.2   | Settlement above 1.00 in                                             |
| S-05    | V Street Lofts                   | **Normal**       | 0.34                       | 8.5    | Below both limits                                                    |
| S-06    | Fleet maintenance garage         | **Normal**       | 0.38                       | 9.7    | Below both limits                                                    |
| S-07    | The Aldine                       | **Normal**       | 0.25                       | 6.2    | Below both limits, after allowing for winter shortening of the tower |
| S-08    | Buzzard Point boathouse          | **Normal**       | 0.15                       | 3.7    | Below the limit                                                      |
| S-09    | Marchetti Stone showroom         | **Alert**        | 0.53                       | 13.4   | Best estimate above 0.50 in; less certain than the others            |
| S-10    | Substation 14 control house      | **Normal**       | 0.18                       | 4.6    | Below the limit                                                      |
| S-11    | Potomac Avenue garage            | **Normal**       | 0.11                       | 2.7    | Below the limit                                                      |
| S-12    | Tidewater Cold Storage           | **Normal**       | 0.27                       | 6.8    | Below the limit                                                      |

**Contents**

[1 Summary 1](#summary)

[2 Background 3](#background)

[3 Methods 5](#methods)

[4 Results 9](#results)

[5 Comparison with levelling 15](#comparison-with-levelling)

[6 Uncertainty 16](#uncertainty)

[7 Changes to Report No. 2 17](#changes-to-report-no.-2)

[8 Conclusions 18](#conclusions)

[Appendix A Scenes and conditions 19](#appendix-a-scenes-and-conditions)

[Appendix B Effect of each correction 20](#appendix-b-effect-of-each-correction)

[Appendix C Where section 7 of the Plan is answered 20](#appendix-c-where-section-7-of-the-plan-is-answered)

#### 2 Background

##### 2.1 Site and structures

BPC is building a pumping station in an excavation 98 ft by 171 ft in plan and 53 ft deep. A secant pile wall with four levels of struts holds the sides. Deep wells lower the groundwater. Fill and soft clay and silt lie over dense gravel and hard clay. The Monitoring Plan (BPC-MP-006, Revision C, "the Plan") lists twelve structures to be watched. Seven are split into two sectors: A is nearer the excavation and B is farther from it. Figure 2-1 shows them.

Table 2-1 Structures (from section 3 of the Plan)

| **No.** | **Structure**                    | **Construction**                                          | **Foundation**                            | **Class** | **A to B, m** |
|---------|----------------------------------|-----------------------------------------------------------|-------------------------------------------|-----------|---------------|
| S-01    | Old Pumping Station              | 1-story brick, 1907 engine house (A) and 1938 annex (B)   | A: brick spread footings. B: timber piles | M         | 12.5          |
| S-02    | 2121 Half Street offices         | 2-story reinforced concrete                               | Spread footings                           | F         | 18.0          |
| S-03    | Carrollsburg Row, nos. 2110-2124 | 2-story brick rowhouses, 1915                             | Brick strip footings                      | M         | 18.0          |
| S-04    | Firth Electrical Supply          | 3-story reinforced concrete warehouse                     | Spread footings on fill                   | F         | 18.0          |
| S-05    | V Street Lofts                   | 4-story reinforced concrete                               | Mat foundation                            | F         | 13.0          |
| S-06    | Fleet maintenance garage         | 1-story steel frame                                       | Spread footings                           | F         | 13.0          |
| S-07    | The Aldine                       | A: 12-story steel-framed tower, 131 ft. B: 2-story podium | Driven H-piles to gravel                  | F         | 21.0          |
| S-08    | Buzzard Point boathouse          | 1-story timber and steel                                  | Short timber piles                        | F         | one sector    |
| S-09    | Marchetti Stone showroom         | 1-story steel portal frame                                | Strip footings on fill                    | F         | one sector    |
| S-10    | Substation 14 control house      | 1-story concrete                                          | Mat foundation                            | F         | one sector    |
| S-11    | Potomac Avenue garage            | 4-level precast parking structure                         | Auger-cast piles                          | F         | one sector    |
| S-12    | Tidewater Cold Storage           | 1-story warehouse                                         | Slab on grade, fill over soft alluvium    | F         | one sector    |

Class M is load-bearing masonry. Class F is framed or other construction. A to B is the distance between sector centers.

(picture: Two maps. Upper: the twelve structures and their sectors around the excavation. Lower: the site with reference area REF-A to the north-east and check areas CK-1 and CK-2 to the north.)

Figure 2-1 Structures, sectors, reference area and check areas

##### 2.2 What is reported

**Baseline.** All movement is measured from the mean of the last three scenes in each stack before 9 July 2025, when dewatering started. **Sign.** Settlement and westward movement are negative in the tables. In the text, "settled 10 mm" means −10 mm. **Current value.** The last usable scene in each stack: 17 January 2026 (ascending) and 21 January 2026 (descending).

**Review levels** apply to vertical movement of the foundation since baseline. There are two measures: settlement of a sector, and angular distortion, which is the difference in settlement between sectors A and B divided by the distance between their centers. A structure takes the higher level of the two.

Table 2-2 Review levels (section 6 of the Plan)

| **Level**  | **Settlement, any sector** | **Angular distortion, class M** | **Angular distortion, class F** |
|------------|----------------------------|---------------------------------|---------------------------------|
| **Normal** | Below 0.50 in (12.7 mm)    | Below 1/2000                    | Below 1/1000                    |
| **Alert**  | 0.50 in or more            | 1/2000 or more                  | 1/1000 or more                  |
| **Action** | 1.00 in (25.4 mm) or more  | 1/1000 or more                  | 1/500 or more                   |

#### 3 Methods

A radar satellite measures how much the distance to a fixed, bright point on a building has changed since the last pass. Points that stay bright and stable are called persistent scatterers. One pass looks from the west (ascending orbit) and one from the east (descending orbit). Together they separate up-and-down movement from east-west movement.

##### 3.1 Satellite data

TerraSAR-X class StripMap scenes were ordered every 11 days from ascending orbit 043 and descending orbit 096. Table A-1 lists every scene.

Table 3-1 Scenes, 10 February 2025 to 28 January 2026

|                                      | **Ascending 043**                         | **Descending 096**              |
|--------------------------------------|-------------------------------------------|---------------------------------|
| First and last scene used            | 10 Feb 2025, 17 Jan 2026                  | 14 Feb 2025, 21 Jan 2026        |
| Ordered                              | 33                                        | 32                              |
| Not acquired                         | 2 (1 and 12 Nov 2025, tasking conflict)   | 0                               |
| Rejected                             | 2 (16 Aug 2025, storm; 28 Jan 2026, snow) | 1 (10 Apr 2025, downlink loss)  |
| Used                                 | 29                                        | 31                              |
| Used in this period                  | 8                                         | 11                              |
| Longest interval between used scenes | 33 days (21 Oct to 23 Nov 2025)           | 22 days (30 Mar to 21 Apr 2025) |
| Acquisition time                     | 23:01 UTC (18:01 EST)                     | 11:14 UTC (06:14 EST)           |
| Platform heading; incidence angle    | 349.6°; 34.8°                             | 190.4°; 38.2°                   |

No snow lay on the ground at any scene used (site weather station MET-1).

##### 3.2 Processing

The two stacks were not processed in the same way. The descending stack is an update of the October 2025 project. The ascending stack was processed again from the first scene because the disk that held the earlier project failed in January 2026. It used a newer version of the software, and three of its settings differ from the Plan or from the descending stack: the reference point, the coherence limit and the length of the atmospheric filter. Table 3-2 gives the settings as the run logs record them. Section 3.3 says what was done about the differences.

Table 3-2 Processing settings as run

| **Setting**                  | **Ascending 043**                                                                                                       | **Descending 096**                                  |
|------------------------------|-------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------|
| Software                     | KPSI 4.4.0, build 2026-01-12                                                                                            | KPSI 4.2.1, build 2025-03-28                        |
| Run finished                 | 3 February 2026                                                                                                         | 30 January 2026                                     |
| Run type                     | Full reprocessing, 29 scenes                                                                                            | Update, 11 scenes added to the October 2025 project |
| Platform and mode            | TerraSAR-X / TanDEM-X StripMap, HH, right-looking                                                                       | Same                                                |
| Centre frequency; wavelength | 9.65 GHz; 31.07 mm                                                                                                      | 9.65 GHz; 31.07 mm                                  |
| Master scene                 | 3 July 2025                                                                                                             | 26 June 2025                                        |
| Interferograms               | 28, single master                                                                                                       | 30, single master                                   |
| Perpendicular baseline       | −212 m to +187 m                                                                                                        | −176 m to +231 m                                    |
| Coregistration               | Geometric with amplitude refinement, 1/16 pixel; largest residual 0.041 pixel                                           | Same; largest residual 0.038 pixel                  |
| Resampled spacing            | 0.9 m range by 1.9 m azimuth                                                                                            | 0.9 m range by 1.9 m azimuth                        |
| Elevation model              | USGS 3DEP 1 m, resampled to 2 m, GEOID18                                                                                | Same                                                |
| Candidate test               | Amplitude dispersion below 0.30; 4,118 candidates                                                                       | Amplitude dispersion below 0.25; 3,266 candidates   |
| Coherence limit in the run   | 0.75; 1,259 points                                                                                                      | 0.80; 1,269 points                                  |
| Atmospheric filter           | 250 m spatial; 90-day triangular temporal                                                                               | 250 m spatial; 120-day triangular temporal          |
| Unwrapping                   | Weighted least squares on Delaunay arcs by sector; linear model with smallest step in time; 3.1 percent of arcs dropped | Same; 1.8 percent of arcs dropped                   |
| Reference in the run         | Automatic: E 398889.2, N 133118.7; 20 points                                                                            | Fixed: REF-A, E 399640.0, N 133500.0; 41 points     |

##### 3.3 Corrections to the ascending stack

**Reference.** Movement in a stack is relative to a reference area that is taken not to move. The Plan requires REF-A (center E 399640.0, N 133500.0, EPSG:26985, radius 22 m). In the new ascending run the software chose its own reference, 0.9 m from the center of S-12, Tidewater Cold Storage. S-12 is itself settling, and groundwater there had fallen by 11.3 ft at the end of January (piezometer PZ-4). In the delivered data the stable areas therefore appear to rise along the line of sight: REF-A by 5.9 mm, CK-1 by 4.9 mm and CK-2 by 5.2 mm. We subtracted the mean of the accepted REF-A points from every point on each scene. This makes every settlement seen in both views 3.8 mm larger than the delivered data show.

As a check, we computed September 2025 from the new stacks by the method of Report No. 2. The values agree with those issued to 0.2 mm at every sector. The re-referenced ascending stack therefore reproduces the lost one, in spite of the newer software and the shorter atmospheric filter.

**Coherence.** The run accepted points at a coherence of 0.75. The Plan sets 0.80. We removed the 216 points below 0.80, which leaves 1,043 of 1,259.

**A missing cycle at S-04A.** Radar measures distance within a repeating cycle of half a wavelength, 15.5 mm. The software can follow a point only if it moves less than 7.8 mm between scenes. No ascending scene exists for the 33 days from 21 October to 23 November 2025. In that gap the data, once referred to REF-A, show S-04A moving 4.2 mm toward the satellite, while every other sector moved away from it. In the descending stack, which has three scenes inside the gap, S-04A moved −14.9 mm between 25 October and 27 November, in steps of 6.8 mm or less. The true ascending step was 11.3 mm away from the satellite relative to REF-A, and 9.9 mm relative to the reference the software was using. That is too large to follow, and the software placed it one cycle too high.

We added one cycle (−15.5 mm in line of sight, −10.0 mm in vertical) to S-04A on every ascending scene after the gap. The levelling at LP-04W, which owes nothing to the radar, decides the number of cycles (Table 3-3). At every other sector the two stacks agree across the gap to 2.0 mm or better, so no other cycle was lost.

Table 3-3 Vertical movement at S-04A for different numbers of added cycles, mm

| **Levelling round**                | **No cycle** | **One cycle (used)** | **Two cycles** | **Levelling LP-04W** |
|------------------------------------|--------------|----------------------|----------------|----------------------|
| Round 6, 19 Nov 2025               | −11.1        | **−19.9**            | −28.7          | −19.7                |
| Round 7, 17 Dec 2025               | −13.7        | **−23.7**            | −33.8          | −22.9                |
| Satellite minus levelling, round 6 | +8.6         | **−0.2**             | −9.0           |                      |
| Satellite minus levelling, round 7 | +9.2         | **−0.9**             | −10.9          |                      |

(picture: Two plots for S-04A from September 2025 to January 2026. Left: line-of-sight movement with and without the added cycle. Right: vertical movement; only the version with the cycle passes through the levelling values.)

Figure 3-1 The missing cycle at S-04A

Without the cycle S-04A would read 18.2 mm of settlement, below the Action level, and 20.9 mm of westward movement.

##### 3.4 Temperature adjustment

Review levels apply to the foundation. Most radar points are on roofs and upper walls, and a building shortens in cold weather. The current scenes were about 26 °C colder than the baseline. At the tower of The Aldine, where the points are on average 30 m above ground, this matters more than the settlement itself. Report No. 2 made no adjustment.

We adjusted every point height by height: adjusted movement = measured movement − coefficient × (height − mean height of REF-A) × temperature change × up component of the line of sight. Temperature is the mean of the 24 hours up to each scene at MET-1. The coefficient is 10.5 × 10⁻⁶ per °C. It was fitted at The Aldine from the scenes before 9 July 2025 only, so it contains nothing from the construction period. The two stacks gave 10.5 and 10.5, and all other sectors together gave 10.4. Figure 3-2 shows the fit.

At S-07A the adjustment removes 8.1 mm of winter shortening and leaves 6.2 mm of settlement. Without it the tower would read 14.3 mm (0.56 in), which is above the Alert level. A second route gives the same answer without using temperature: a straight line through movement against height, read at ground level, gives 5.9 mm. At the other sectors with both views the adjustment is 0.5 to 2.0 mm. It brings the satellite values closer to the levelling: over rounds 5 to 7 the root-mean-square (RMS) difference falls from 1.3 mm to 0.6 mm.

(picture: Left: line-of-sight movement of the points on the tower of The Aldine against their height; higher points moved more. Right: the height effect on every scene against temperature, on a straight line.)

Figure 3-2 Effect of height and temperature at The Aldine, sector S-07A

##### 3.5 Vertical and east-west movement

The adjusted line-of-sight (LOS) values were averaged over the accepted points of each sector and solved for two components. LOS is positive toward the satellite. The unit vectors (east, north, up) are (−0.561, −0.103, 0.821) ascending and (+0.608, −0.112, 0.786) descending. With north-south movement taken as zero:

Vertical = 0.647 × LOS ascending + 0.597 × LOS descending  
East-west = −0.835 × LOS ascending + 0.873 × LOS descending

Neither orbit measures north-south movement. Each millimeter of it puts 0.13 mm into the vertical value: settlement reads too small where a building moves south and too large where it moves north. For values at a given date, such as a levelling round, each stack was interpolated in a straight line between its scenes. The current values are 4 days apart and were used as they are.

##### 3.6 S-09, Marchetti Stone showroom

The tower of The Aldine hides S-09 from the ascending orbit. One geometry cannot separate vertical from east-west movement, so an east-west value has to be assumed. Report No. 2 in effect assumed zero. That is no longer reasonable: the two sectors next to it on the same side of the excavation, S-01A and S-01B, have moved 7.5 mm and 3.1 mm east. Eastward movement hides settlement in the descending view.

We took 4.9 mm for S-09, interpolated by distance from the west wall of the excavation (15.0 m for S-01A, 22.5 m for S-09, 27.5 m for S-01B). This gives 13.4 mm of settlement. With the S-01B value it would be 12.1 mm and with the S-01A value 15.4 mm. With no east-west movement it would be 9.6 mm (0.38 in). S-09 reaches 0.50 in if it has moved east by 3.9 mm or more.

##### 3.7 Precise levelling

Eight bolts on seven structures are levelled from deep benchmark DBM-1 with a Leica LS15 and invar staves. Rounds 5, 6 and 7 fall in this period (22 October, 19 November and 17 December 2025). Every loop closed within 0.0017 ft against an allowable 0.004 ft. A second deep benchmark, DBM-2, stayed within 0.2 mm of its first value. LP-04W and LP-04E were run twice in rounds 6 and 7 and the runs agreed within 0.0004 ft. Round 8, due on 28 January 2026, was not run because of snow and ice. S-07 has no bolts because the owner declined, and S-09 has none because right of entry is not signed. S-03, S-08 and S-11 are not in the levelling scope.

##### 3.8 Departures from the Plan

Section 4.6 of the Plan requires the written agreement of the Engineer for changes to sections 4.1 through 4.5. Through this report KIG asks for that agreement on items 1, 2 and 3. Items 4 and 5 were put right before any result was computed.

Table 3-4 Departures from sections 4 and 5 of the Plan

|     | **The Plan**                                                                             | **This period**                                                             | **Effect on the results**                                                                                                  |
|-----|------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| 1   | 4.3: at least 30 usable scenes in 12 months; no interval over 22 days                    | Ascending: 29 scenes; one interval of 33 days. Descending complies          | One cycle lost at S-04A and restored, 10.0 mm vertical. Values between 21 Oct and 23 Nov 2025 lean on the descending stack |
| 2   | 4.1: vertical from two geometries together                                               | S-09 from the descending stack and an assumed east-west value (section 3.6) | S-09 is an estimate: ±2.7 mm instead of ±1.5 mm                                                                            |
| 3   | 4.4: results are the mean of the accepted points. Section 4 does not mention temperature | Points adjusted for temperature before averaging (section 3.4)              | 8.1 mm less settlement at S-07A; 0.5 to 2.0 mm less at the other sectors with both views                                   |
| 4   | 4.2: both stacks referenced to REF-A                                                     | Ascending run on another reference; moved to REF-A                          | 3.8 mm more settlement at every sector seen in both views. Corrected in full                                               |
| 5   | 4.4: coherence 0.80 or more                                                              | Ascending run at 0.75; 216 points removed                                   | 0.2 mm or less at any sector. Corrected in full                                                                            |
| 6   | 5: monthly levelling                                                                     | Round 8 not run                                                             | No levelling check after 17 December 2025                                                                                  |
| 7   | 5: S-07 and S-09 levelled when owners permit                                             | Not permitted                                                               | No levelling check at S-07 and S-09                                                                                        |

The shorter atmospheric filter in the ascending run (90 days against 120) is not a departure, because the Plan sets no length. It cannot be undone without a new run. Its effect is inside the September check in section 3.3 and the levelling comparison in section 5.

#### 4 Results

##### 4.1 Movement since baseline

Table 4-1 gives the current values and Figures 4-1 and 4-2 map them. Change in the period is the difference from the end of September 2025 (ascending 29 September, descending 22 September), recomputed by the methods of this report.

Table 4-1 Movement since baseline by sector. Settlement and westward movement are negative

| **Sector** | **Structure**               | **Points asc. / desc.** | **LOS asc., mm** | **LOS desc., mm** | **Vertical, mm** | **Vertical, in** | **95%, mm** | **Change in period, mm** | **East-west, mm** | **Level by settlement** |
|------------|-----------------------------|-------------------------|------------------|-------------------|------------------|------------------|-------------|--------------------------|-------------------|-------------------------|
| S-01A      | Old Pumping Station         | 30 / 31                 | −12.8            | −3.7              | **−10.5**        | **−0.41**        | ±1.5        | −7.3                     | +7.5              | Normal                  |
| S-01B      | Old Pumping Station         | 25 / 29                 | −3.5             | 0.3               | **−2.1**         | **−0.08**        | ±1.5        | −1.1                     | +3.1              | Normal                  |
| S-02A      | 2121 Half Street offices    | 43 / 43                 | −8.5             | −15.2             | **−14.6**        | **−0.57**        | ±1.5        | −10.3                    | −6.2              | Alert                   |
| S-02B      | 2121 Half Street offices    | 32 / 44                 | −5.7             | −8.8              | **−8.9**         | **−0.35**        | ±1.5        | −6.3                     | −3.0              | Normal                  |
| S-03A      | Carrollsburg Row            | 33 / 35                 | −5.3             | −8.3              | **−8.4**         | **−0.33**        | ±1.5        | −5.6                     | −2.9              | Normal                  |
| S-03B      | Carrollsburg Row            | 28 / 37                 | −2.8             | −4.6              | **−4.6**         | **−0.18**        | ±1.5        | −3.2                     | −1.7              | Normal                  |
| S-04A      | Firth Electrical Supply     | 36 / 52                 | −18.7            | −27.0             | **−28.2**        | **−1.11**        | ±1.5        | −23.8                    | −7.9              | Action                  |
| S-04B      | Firth Electrical Supply     | 42 / 47                 | −10.5            | −15.6             | **−16.1**        | **−0.63**        | ±1.5        | −13.4                    | −4.9              | Alert                   |
| S-05A      | V Street Lofts              | 37 / 42                 | −7.2             | −6.4              | **−8.5**         | **−0.34**        | ±1.5        | −6.4                     | +0.4              | Normal                  |
| S-05B      | V Street Lofts              | 33 / 41                 | −4.3             | −4.3              | **−5.4**         | **−0.21**        | ±1.5        | −3.8                     | −0.1              | Normal                  |
| S-06A      | Fleet maintenance garage    | 25 / 36                 | −8.3             | −7.3              | **−9.7**         | **−0.38**        | ±1.5        | −6.5                     | +0.6              | Normal                  |
| S-06B      | Fleet maintenance garage    | 25 / 30                 | −5.1             | −4.6              | **−6.0**         | **−0.24**        | ±1.5        | −4.2                     | +0.2              | Normal                  |
| S-07A      | The Aldine                  | 108 / 118               | −6.0             | −4.0              | **−6.2**         | **−0.25**        | ±2.5        | −3.3                     | +1.6              | Normal                  |
| S-07B      | The Aldine                  | 34 / 40                 | −4.9             | −2.9              | **−4.9**         | **−0.19**        | ±1.5        | −2.3                     | +1.5              | Normal                  |
| S-08       | Buzzard Point boathouse     | 32 / 38                 | −3.8             | −2.0              | **−3.7**         | **−0.15**        | ±1.5        | −2.3                     | +1.4              | Normal                  |
| S-09       | Marchetti Stone showroom    | 0 / 33                  | n/a              | −7.6              | **−13.4**        | **−0.53**        | ±2.7        | −9.2                     | +4.9 \*           | Alert                   |
| S-10       | Substation 14 control house | 25 / 27                 | −3.6             | −3.8              | **−4.6**         | **−0.18**        | ±1.5        | −3.2                     | −0.4              | Normal                  |
| S-11       | Potomac Avenue garage       | 47 / 55                 | −2.3             | −2.0              | **−2.7**         | **−0.11**        | ±1.5        | −1.7                     | +0.2              | Normal                  |
| S-12       | Tidewater Cold Storage      | 52 / 61                 | −6.3             | −4.7              | **−6.8**         | **−0.27**        | ±1.5        | −3.6                     | +1.2              | Normal                  |

LOS values are after the corrections in section 3. East-west uncertainty is ±2.1 mm at 95 percent confidence. \* Inferred from S-01, not measured. The level of the structure also depends on angular distortion (Tables 4-2 and 4-3).

(picture: Map of the sectors colored by settlement since baseline. The largest value is at S-04A, east of the excavation.)

Figure 4-1 Vertical movement since baseline, mm, 17 and 21 January 2026. Dashed outline: estimate

(picture: Map of the sectors with arrows for east-west movement. Sectors on both sides of the excavation moved toward it.)

Figure 4-2 East-west movement since baseline, mm, east positive, 17 and 21 January 2026. Arrows are drawn for movement of 1 mm or more

East-west movement is larger than its uncertainty at seven sectors: S-01A and S-01B moved east, and S-02A, S-02B, S-03A, S-04A and S-04B moved west. In each case the direction is toward the excavation. The largest is 7.9 mm, at S-04A.

##### 4.2 Angular distortion

Table 4-2 Angular distortion between sectors A and B

| **No.** | **Structure**            | **Class** | **A to B, m** | **Vertical A, mm** | **Vertical B, mm** | **Difference, mm** | **95%, mm** | **Distortion** | **Alert limit** | **Level by distortion** |
|---------|--------------------------|-----------|---------------|--------------------|--------------------|--------------------|-------------|----------------|-----------------|-------------------------|
| S-01    | Old Pumping Station      | M         | 12.5          | −10.5              | −2.1               | 8.4                | ±2.1        | **1/1,480**    | 1/2000          | Alert                   |
| S-02    | 2121 Half Street offices | F         | 18.0          | −14.6              | −8.9               | 5.6                | ±2.1        | **1/3,190**    | 1/1000          | Normal                  |
| S-03    | Carrollsburg Row         | M         | 18.0          | −8.4               | −4.6               | 3.8                | ±2.1        | **1/4,750**    | 1/2000          | Normal                  |
| S-04    | Firth Electrical Supply  | F         | 18.0          | −28.2              | −16.1              | 12.1               | ±2.1        | **1/1,490**    | 1/1000          | Normal                  |
| S-05    | V Street Lofts           | F         | 13.0          | −8.5               | −5.4               | 3.1                | ±2.1        | **1/4,150**    | 1/1000          | Normal                  |
| S-06    | Fleet maintenance garage | F         | 13.0          | −9.7               | −6.0               | 3.7                | ±2.1        | **1/3,550**    | 1/1000          | Normal                  |
| S-07    | The Aldine               | F         | 21.0          | −6.2               | −4.9               | 1.3                | ±2.9        | **1/15,900**   | 1/1000          | Normal                  |

At S-01 the difference of 8.4 mm exceeds the 6.25 mm that corresponds to 1/2000. At the two ends of its 95 percent range the distortion is 1/1,980 and 1/1,190. Both lie between the Alert and Action limits. S-01A has a levelling bolt and S-01B has none, so the difference itself is not checked by levelling.

##### 4.3 Movement over time

Figures 4-3 and 4-4 show every sector from February 2025. The dates marked on Figure 4-3 (wells started 9 July, excavation started 4 August, excavation below strut level 2 resumed 27 October 2025) are from BPC construction data issue 8 and are shown for timing only.

At S-04A the fastest movement was between 25 October and 27 November 2025, when it settled 14.8 mm. It continued at a lower rate and added 4.6 mm between 19 December and 21 January. Levelling at LP-04W had passed the Alert level by 19 November (19.7 mm, 0.78 in) and read 22.9 mm (0.90 in) on 17 December. The satellite series passes the Action level between 30 December and 10 January. At S-02A it passes the Alert level between 19 and 30 December.

(picture: Time plots for S-04, S-02, S-01 and S-09, February 2025 to January 2026, with Alert and Action levels and levelling values.)

Figure 4-3 Vertical movement at the four structures at Alert or Action. Shaded: period of this report. S-09 is an estimate

(picture: Time plots for S-03, S-05, S-06, S-07, S-08, S-10, S-11 and S-12, all above the Alert level line.)

Figure 4-4 Vertical movement at the eight structures at Normal. Shaded: period of this report

##### 4.4 Review levels and the reason for each

Table 4-3 Review level of each structure

| **No.** | **Structure**                    | **Level**  | **Reason**                                                                                                                                                                       |
|---------|----------------------------------|------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| S-01    | Old Pumping Station              | **Alert**  | Settlement 0.41 in is Normal. Distortion 1/1,480 is between 1/2000 and 1/1000 for class M: Alert. The 95 percent range stays within Alert                                        |
| S-02    | 2121 Half Street offices         | **Alert**  | Settlement 0.57 in at S-02A is between 0.50 and 1.00 in: Alert. The 95 percent range stays within Alert. Distortion 1/3,190 is Normal                                            |
| S-03    | Carrollsburg Row, nos. 2110-2124 | **Normal** | Settlement 0.33 in and distortion 1/4,750: both Normal                                                                                                                           |
| S-04    | Firth Electrical Supply          | **Action** | Settlement 1.11 in at S-04A is above 1.00 in: Action. The 95 percent range stays above 1.00 in. S-04B at 0.63 in is at Alert by itself. Distortion 1/1,490 is Normal for class F |
| S-05    | V Street Lofts                   | **Normal** | Settlement 0.34 in and distortion 1/4,150: both Normal                                                                                                                           |
| S-06    | Fleet maintenance garage         | **Normal** | Settlement 0.38 in and distortion 1/3,550: both Normal                                                                                                                           |
| S-07    | The Aldine                       | **Normal** | Settlement 0.25 in at S-07A after the temperature adjustment and distortion 1/15,900: both Normal. No levelling check                                                            |
| S-08    | Buzzard Point boathouse          | **Normal** | Settlement 0.15 in: Normal. One sector, so no distortion                                                                                                                         |

… (the rest is in the original file)
