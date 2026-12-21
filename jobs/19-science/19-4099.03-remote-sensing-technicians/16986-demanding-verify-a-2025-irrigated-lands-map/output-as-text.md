# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OFGWD\_2025\_map\_check.xlsx

[Open the file](output/OFGWD_2025_map_check.xlsx) · Excel workbook, 323 KB

**Sheet: Summary**

| Independent check of the 2025 irrigated lands map (land cover v2) |   |   |   |   |
|---|---|---|---|---|
| Owinza Flat Ground Water District. For Brenda Mensah, Manager. February 12, 2026. Every figure on this sheet is linked to the sheet named beside it. |   |   |   |   |
| Result | Figure |   |   | Sheet |
| Exhibit A items met | 2 of 6 |   |   | A-5 checks |
| Overall accuracy of the delivered map (needs 90%) | 0.853 | ± | 0.0318 | Accuracy |
| Share of mapped irrigated ground that was irrigated (user's, needs 90%) | 0.9316 | ± | 0.0273 | Accuracy |
| Share of irrigated ground that is mapped (producer's, needs 90%) | 0.8346 | ± | 0.0414 | Accuracy |
| East tile displacement (limit 30 m) | 108.166 |   |   | Registration |
| Acres irrigated in 2025 | 185952 | ± | 6634.35 | Acres and rate |
| 95 percent range | 179318 | to | 192586 | Acres and rate |
| Acres irrigated on the delivered map | 165105 |   |   | Divisions |
| Rate on reported map acres (\$/acre) | 8.9634 |   |   | Acres and rate |
| Rate on estimated acres (\$/acre) | 7.959 |   |   | Acres and rate |
| range | 7.6849 | to | 8.2535 | Acres and rate |
| Reference labels changed or settled | 38 |   |   | Points |
| not irrigated, changed to irrigated | 30 |   |   | Points |
| unsettled, now irrigated | 3 |   |   | Points |
| unsettled, now not irrigated | 5 |   |   | Points |
| Method in brief |   |   |   |   |
| 1. Labels. Each point was labeled from its NDVI curve for April to October, the aerial notes and, where close by, the meter rounds. Rule: irrigated if peak NDVI is 0.75 or more and the aerial note does not show natural wetland or river trees. This is the A-2 definition, which covers any part of the … |   |   |   |   |
| 2. Map class. Read from the delivered raster at each point, since A-2 defines the delivered map as the file transmitted. |   |   |   |   |
| 3. Estimates. Weighted by the draft map, because the sample was drawn from it. |   |   |   |   |
| 4. Not done. No field visits. The aerial imagery was not supplied, so interpretation relies on the NDVI series and the notes. NDVI shows a crop too green for rain alone; it does not measure water applied. |   |   |   |   |
| Sheets |   |   |   |   |
| A-5 checks | Each acceptance item, reported and checked |   |   |   |
| Points | Record for each of the 600 reference points |   |   |   |
| NDVI curves | Why early crops were missed, with chart |   |   |   |
| Accuracy | Full calculation, and the steps from the reported figures |   |   |   |
| Acres and rate | Acreage, range, rate and billing effects |   |   |   |
| Registration | Position test for each tile |   |   |   |
| Divisions | Completeness, division table, acres by division |   |   |   |
| Training overlap | 52 reference points used in training |   |   |   |
| Meter rounds | 61 metered fields against the maps |   |   |   |
| Corrections | What needs to be fixed, in order |   |   |   |
| NDVI | Satellite series as delivered |   |   |   |
| Inputs | Cost, constants, thresholds and cell counts |   |   |   |

**Sheet: A-5 checks**

| Exhibit A, section A-5: requirement, reported figure and checked figure |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Accuracy is for the two-way legend (irrigated / not irrigated). A-5 applies the 90 percent test to the point estimate; the 95 percent interval is shown beside it. |   |   |   |   |   |   |   |
| Ref. | Criterion | Requirement | Reported | Checked | ± (95%) | Result | How it was checked |
| A-5.1 | Overall accuracy | 90% or better | 0.967 | 0.853 | 0.0318 | Does not meet | Delivered raster at 600 points, checked labels, draft map weights (Accuracy, headline). With the training points removed or neutralized it is still under 90%. |
| A-5.2 | User's accuracy, irrigated | 90% or better | 0.976 | 0.9316 | 0.0273 | Meets | Same. Of the ground mapped as irrigated, the share that was irrigated. |
| A-5.3 | Producer's accuracy, irrigated | 90% or better | 0.967 | 0.8346 | 0.0414 | Does not meet | Same. Of the ground that was irrigated, the share the map shows as irrigated. |
| A-5.4 | Registration to the aerial imagery, any part of the map | 30 m RMSE or better | 11.8 m | 108.166 |   | Does not meet | East tile. West tile: no displacement found. Measured against pre-export data because the aerial imagery was not supplied (Registration). |
| A-5.5 | Completeness | Every cell in the District coded 1 to 5 | 0 blank cells | 0 |   | Meets | 1,289,575 cells inside the boundary, all coded; none coded outside (Divisions). |
| A-5.6 | Division acreage table | Agrees with the delivered map | Stated source: v2 | 4 |   | Does not meet | Number of the six divisions that differ by more than rounding. Irrigated acres in the District differ by only 12; the largest single difference is 203 acres (Division 6, non-irrigated cropland). |
| The result for A-5.1 and A-5.3 depends on the labels. On Pahsimeroi's own labels the delivered raster scores 90 percent or better on all three measures (Accuracy, calculation 6). Those labels leave out crops irrigated in spring and finished before the August imagery. A-2 counts land irrigated "at … |   |   |   |   |   |   |   |

**Sheet: Points**

| Record for each of the 600 reference points |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A-D, J, O-S: as delivered (accuracy\_points\_v2.csv). Columns G, I, K, L, N: read from the rasters. Column Y: judgment from the aerial notes. All other columns are formulas. Filter on column AB to see every label that changed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | Stratum (draft class) | Easting (m) | Northing (m) | Grid column | Grid row | Division | Tile | Draft map v1 class | Pahsimeroi "map\_class" | Delivered v2 class at the point | Delivered v2 class 3 rows S, 2 cols E (east tile only) | Used to train v2? | Delivered class if training effect is removed | Interp. 1 | Interp. 2 |
| AA-0001 | 1 | 2547285 | 1313895 | 1042 | 270 | 3 | East | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0002 | 1 | 2538225 | 1291365 | 740 | 1021 | 5 | West | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0003 | 1 | 2550735 | 1298025 | 1157 | 799 | 6 | East | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0004 | 1 | 2518155 | 1295115 | 71 | 896 | 4 | West | 1 | 4 | 4 | 4 | Yes | 1 | N | N |
| AA-0005 | 2 | 2518335 | 1298475 | 77 | 784 | 4 | West | 2 | 2 | 2 | 2 | No | 2 | N | N |
| AA-0006 | 1 | 2535885 | 1302135 | 662 | 662 | 5 | West | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0007 | 3 | 2545785 | 1289355 | 992 | 1088 | 5 | East | 3 | 3 | 3 | 3 | No | 3 | N | N |
| AA-0008 | 2 | 2552265 | 1300005 | 1208 | 733 | 6 | East | 2 | 2 | 1 | 2 | No | 1 | N | N |
| AA-0009 | 1 | 2520345 | 1297575 | 144 | 814 | 4 | West | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0010 | 1 | 2533845 | 1289145 | 594 | 1095 | 5 | West | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0011 | 1 | 2539425 | 1315995 | 780 | 200 | 2 | West | 1 | 2 | 2 | 2 | Yes | 1 | I | N |
| AA-0012 | 1 | 2546745 | 1304475 | 1024 | 584 | 6 | East | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0013 | 2 | 2527815 | 1289565 | 393 | 1081 | 4 | West | 2 | 2 | 2 | 2 | No | 2 | N | N |
| AA-0014 | 2 | 2546655 | 1299495 | 1021 | 750 | 6 | East | 2 | 2 | 2 | 2 | No | 2 | N | N |
| AA-0015 | 1 | 2541105 | 1302405 | 836 | 653 | 5 | West | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0016 | 2 | 2535345 | 1290465 | 644 | 1051 | 5 | West | 2 | 2 | 2 | 2 | No | 2 | N | N |
| AA-0017 | 3 | 2534055 | 1316025 | 601 | 199 | 2 | West | 3 | 1 | 1 | 1 | Yes | 3 | I | I |
| AA-0018 | 4 | 2555925 | 1294725 | 1330 | 909 | 6 | East | 4 | 4 | 4 | 0 | No | 4 | N | N |
| AA-0019 | 3 | 2550945 | 1299465 | 1164 | 751 | 6 | East | 3 | 1 | 2 | 1 | Yes | 2 | I | I |
| AA-0020 | 1 | 2531565 | 1302795 | 518 | 640 | 4 | West | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0021 | 1 | 2559195 | 1315665 | 1439 | 211 | 3 | East | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0022 | 3 | 2543115 | 1311915 | 903 | 336 | 2 | East | 3 | 1 | 1 | 1 | Yes | 3 | I | I |
| AA-0023 | 2 | 2525655 | 1304205 | 321 | 593 | 4 | West | 2 | 2 | 2 | 2 | No | 2 | N | N |
| AA-0024 | 3 | 2559315 | 1298625 | 1443 | 779 | 6 | East | 3 | 3 | 1 | 3 | No | 1 | N | N |
| AA-0025 | 1 | 2547855 | 1315965 | 1061 | 201 | 3 | East | 1 | 2 | 2 | 2 | Yes | 1 | N | N |
| AA-0026 | 1 | 2524635 | 1313115 | 287 | 296 | 1 | West | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0027 | 3 | 2542125 | 1320135 | 870 | 62 | 2 | East | 3 | 3 | 3 | 3 | No | 3 | N | N |
| AA-0028 | 1 | 2527005 | 1311375 | 366 | 354 | 1 | West | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0029 | 2 | 2544855 | 1289295 | 961 | 1090 | 5 | East | 2 | 2 | 2 | 2 | No | 2 | N | N |
| AA-0030 | 2 | 2523105 | 1295055 | 236 | 898 | 4 | West | 2 | 2 | 2 | 2 | No | 2 | N | N |
| AA-0031 | 2 | 2525955 | 1313145 | 331 | 295 | 1 | West | 2 | 2 | 2 | 2 | No | 2 | N | N |
| AA-0032 | 1 | 2535765 | 1314075 | 658 | 264 | 2 | West | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0033 | 1 | 2535285 | 1315545 | 642 | 215 | 2 | West | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0034 | 4 | 2521035 | 1295085 | 167 | 897 | 4 | West | 4 | 4 | 4 | 4 | No | 4 | N | N |
| AA-0035 | 3 | 2537655 | 1303275 | 721 | 624 | 5 | West | 3 | 3 | 3 | 3 | No | 3 | N | N |
| AA-0036 | 2 | 2525655 | 1297425 | 321 | 819 | 4 | West | 2 | 2 | 2 | 2 | No | 2 | N | N |
| AA-0037 | 1 | 2530455 | 1305945 | 481 | 535 | 4 | West | 1 | 2 | 2 | 2 | Yes | 1 | N | I |
| AA-0038 | 3 | 2541765 | 1320345 | 858 | 55 | 2 | West | 3 | 3 | 3 | 3 | No | 3 | N | N |
| AA-0039 | 2 | 2530125 | 1297485 | 470 | 817 | 4 | West | 2 | 1 | 1 | 1 | Yes | 2 | I | I |
| AA-0040 | 3 | 2551485 | 1314045 | 1182 | 265 | 3 | East | 3 | 1 | 1 | 1 | Yes | 3 | I | I |
| AA-0041 | 4 | 2535075 | 1298895 | 635 | 770 | 5 | West | 4 | 4 | 4 | 4 | No | 4 | N | N |
| AA-0042 | 1 | 2532195 | 1292415 | 539 | 986 | 4 | West | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0043 | 1 | 2533815 | 1291125 | 593 | 1029 | 5 | West | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0044 | 3 | 2558745 | 1309125 | 1424 | 429 | 3 | East | 3 | 3 | 3 | 0 | No | 3 | N | N |
| AA-0045 | 1 | 2529285 | 1312185 | 442 | 327 | 1 | West | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0046 | 1 | 2539485 | 1291095 | 782 | 1030 | 5 | West | 1 | 1 | 1 | 1 | No | 1 | N | I |
| AA-0047 | 1 | 2533815 | 1317735 | 593 | 142 | 2 | West | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0048 | 1 | 2539515 | 1302285 | 783 | 657 | 5 | West | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0049 | 1 | 2553405 | 1299135 | 1246 | 762 | 6 | East | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0050 | 4 | 2545485 | 1300215 | 982 | 726 | 5 | East | 4 | 4 | 4 | 4 | No | 4 | N | N |
| AA-0051 | 1 | 2531865 | 1300395 | 528 | 720 | 4 | West | 1 | 1 | 1 | 1 | No | 1 | N | I |
| AA-0052 | 1 | 2542365 | 1292805 | 878 | 973 | 5 | East | 1 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0053 | 4 | 2545005 | 1300455 | 966 | 718 | 5 | East | 4 | 4 | 4 | 4 | No | 4 | N | N |
| AA-0054 | 2 | 2521005 | 1301595 | 166 | 680 | 4 | West | 2 | 2 | 2 | 2 | No | 2 | I | N |
| AA-0055 | 3 | 2534205 | 1315905 | 606 | 203 | 2 | West | 3 | 1 | 1 | 1 | No | 1 | I | I |
| AA-0056 | 3 | 2549835 | 1314285 | 1127 | 257 | 3 | East | 3 | 3 | 2 | 3 | No | 2 | N | N |
| AA-0057 | 4 | 2530485 | 1296075 | 482 | 864 | 4 | West | 4 | 4 | 4 | 4 | No | 4 | N | N |

… (543 more rows and more columns in the original file)

**Sheet: NDVI curves**

| Why the checked labels differ: average NDVI through the season |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Averages of the NDVI sheet by group, using the Points sheet. An August photograph shows stubble for both early irrigated grain and unirrigated grain; the spring curve separates them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | Points | 2025-04-07 | 2025-04-22 | 2025-05-07 | 2025-05-17 | 2025-05-27 | 2025-06-06 | 2025-06-16 | 2025-06-26 | 2025-07-06 | 2025-07-16 | 2025-07-26 | 2025-08-05 | 2025-08-15 | 2025-08-25 |
| Early crop, Pahsimeroi labeled irrigated | 24 | 0.2636 | 0.3134 | 0.4815 | 0.6317 | 0.7529 | 0.8405 | 0.8413 | 0.7533 | 0.5577 | 0.3453 | 0.224 | 0.1885 | 0.1879 | 0.1891 |
| Early crop, Pahsimeroi labeled not irrigated | 30 | 0.2775 | 0.3653 | 0.5111 | 0.6555 | 0.7877 | 0.85 | 0.8357 | 0.7309 | 0.5061 | 0.3226 | 0.2117 | 0.192 | 0.1852 | 0.1834 |
| Unirrigated small grain (peak 0.40 to 0.69) | 54 | 0.324 | 0.3952 | 0.4647 | 0.4945 | 0.4766 | 0.3751 | 0.2697 | 0.1989 | 0.1714 | 0.1705 | 0.1631 | 0.1646 | 0.1558 | 0.1565 |
| Summer irrigated crop | 237 | 0.2806 | 0.3587 | 0.4328 | 0.4608 | 0.4874 | 0.4674 | 0.5854 | 0.7407 | 0.7463 | 0.7454 | 0.82 | 0.8058 | 0.7197 | 0.7483 |
| Wetland and river trees | 45 | 0.3066 | 0.4026 | 0.496 | 0.5614 | 0.6138 | 0.6706 | 0.7192 | 0.7339 | 0.7251 | 0.717 | 0.7073 | 0.7098 | 0.6965 | 0.6907 |
| What to look for: the first two rows are the same curve. Both are full green crops in June that are dry by late July. Pahsimeroi labeled the first group irrigated, in every case where the note mentions regrowth, volunteer growth or a pivot, and the second group not irrigated. Unirrigated grain … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Separation between early irrigated crops and unirrigated ground |   | Lowest early irrigated |   |   | Highest unirrigated |   |   |   |   |   |   |   |   |   |   |
| NDVI June 16 |   | 0.744 |   |   | 0.426 |   |   |   |   |   |   |   |   |   |   |
| NDVI June 26 |   | 0.497 |   |   | 0.303 |   |   |   |   |   |   |   |   |   |   |
| Peak NDVI |   | 0.819 |   |   | 0.685 |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Accuracy**

| Accuracy of the delivered map, and what moves it from the reported figures |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Method: stratified estimator for a sample whose strata come from a different map than the one tested (Stehman 2014). The strata are the DRAFT map classes, so the weights are the draft map cell counts. |   |   |   |   |   |   |   |   |   |   |
| n = points, a = mapped irrigated and irrigated, b = mapped irrigated but not, c = irrigated but not mapped, d = neither. Share = sum of Nh x count / nh, over the District. User's = a/(a+b); producer's = a/(a+c), both after weighting. |   |   |   |   |   |   |   |   |   |   |
| Interval = 1.96 x standard error. Ratio variances use u = y - Rx in each stratum, with the finite population correction. |   |   |   |   |   |   |   |   |   |   |
| Summary of the calculations below | Overall | ± | User's | ± | Producer's | ± | Irrigated acres | ± | Points |   |
| HEADLINE. Delivered raster, checked labels, all 600 points | 0.853 | 0.0318 | 0.9316 | 0.0273 | 0.8346 | 0.0414 | 185952 | 6634.35 | 600 |   |
| 1. Pahsimeroi's figures reproduced | 0.9673 | 0.0156 | 0.9764 | 0.0187 | 0.9671 | 0.0187 | 166703 | 4462.55 | 592 |   |
| 2. Same points and labels, weights from the draft map the sample was drawn from | 0.9635 | 0.0177 | 0.9752 | 0.0196 | 0.9613 | 0.0237 | 166046 | 6645.23 | 592 |   |
| 3. Checked labels, including the 8 points left out | 0.8939 | 0.0284 | 0.9758 | 0.0193 | 0.8576 | 0.0387 | 185952 | 6634.35 | 600 |   |
| 4. Headline with the 52 training points removed | 0.8761 | 0.0293 | 0.9269 | 0.0285 | 0.8693 | 0.0375 | 178331 | 6103.36 | 548 |   |
| 5. Headline with the training effect taken out of the 52 points | 0.846 | 0.0301 | 0.9269 | 0.0285 | 0.8277 | 0.0367 | 185952 | 6634.35 | 600 |   |
| 6. Delivered raster with Pahsimeroi's own labels | 0.9215 | 0.0244 | 0.9296 | 0.028 | 0.9352 | 0.0306 | 166046 | 6645.23 | 592 |   |
| 7. Draft map (v1) with checked labels | 0.9019 | 0.0231 | 0.9818 | 0.0177 | 0.8647 | 0.0278 | 185952 | 6634.35 | 600 |   |
| Reading the table: the labels cost the map most on producer's accuracy (calculation 2 to 3); the misplaced east tile costs a further 4 points overall (calculation 3 to the headline). The acreage in calculation 4 should not be used: the removed points were not a random subset. The acreage in … |   |   |   |   |   |   |   |   |   |   |
| HEADLINE. Delivered raster, checked labels, all 600 points |   |   |   |   |   |   |   |   |   |   |
| Tests the file the District received (A-2) against the checked labels. |   |   |   |   |   |   |   |   |   |   |
| Stratum | Cells Nh | n | a | b | c | d | Variance: overall | Variance: user's | Variance: producer's | Variance: area |
| 1 Draft irrigated | 736374 | 220 | 196 | 3 | 20 | 1 | 231,724,368.83 | 33,853,037.10 | 204,423,082.98 | 44,186,681.67 |
| 2 Draft non-irrigated cropland | 414605 | 160 | 6 | 13 | 26 | 115 | 199,211,464.17 | 70,613,244.39 | 105,342,296.88 | 172,911,667.14 |
| 3 Draft rangeland / other dry | 111714 | 170 | 40 | 9 | 6 | 115 | 5,931,878.22 | 3,387,515.94 | 2,280,678.80 | 14,552,874.57 |
| 4 Draft water, wetland, developed | 26882 | 50 | 0 | 3 | 0 | 47 | 830229 | 720507 | 0 | 0 |
| Total | 1289575 | 600 | 242 | 28 | 52 | 278 | 437,697,939.74 | 108,574,304.50 | 312,046,058.66 | 231,651,223.39 |
| Overall accuracy |   | 0.853 | ± | 0.0318 |   |   |   |   |   |   |
| User's accuracy, irrigated |   | 0.9316 | ± | 0.0273 |   |   |   |   |   |   |
| Producer's accuracy, irrigated |   | 0.8346 | ± | 0.0414 |   |   |   |   |   |   |
| Irrigated acres, estimated |   | 185952 | ± | 6634.35 |   |   |   |   |   |   |
| 1. Pahsimeroi's figures reproduced |   |   |   |   |   |   |   |   |   |   |
| Their counts and weights: points grouped by v2 class as if v2 had been the sampling frame. 592 points. |   |   |   |   |   |   |   |   |   |   |
| Stratum | Cells Nh | n | a | b | c | d | Variance: overall | Variance: user's | Variance: producer's | Variance: area |
| 1 v2 irrigated | 742448 | 254 | 248 | 6 | 0 | 0 | 50,234,080.55 | 50,234,080.55 | 54428 | 50,234,080.55 |
| 2 v2 non-irrigated cropland | 423526 | 163 | 0 | 0 | 8 | 155 | 51,656,435.92 | 0 | 48,311,719.92 | 51,656,435.92 |
| 3 v2 rangeland / other dry | 96398 | 124 | 0 | 0 | 5 | 119 | 2,919,749.04 | 0 | 2,730,697.45 | 2,919,749.04 |
| 4+5 v2 water, wetland, developed | 27203 | 51 | 0 | 0 | 0 | 51 | 0 | 0 | 0 | 0 |
| Total | 1289575 | 592 | 248 | 6 | 13 | 325 | 104,810,265.50 | 50,234,080.55 | 51,096,845.37 | 104,810,265.50 |
| Overall accuracy |   | 0.9673 | ± | 0.0156 |   |   |   |   |   |   |
| User's accuracy, irrigated |   | 0.9764 | ± | 0.0187 |   |   |   |   |   |   |
| Producer's accuracy, irrigated |   | 0.9671 | ± | 0.0187 |   |   |   |   |   |   |
| Irrigated acres, estimated |   | 166703 | ± | 4462.55 |   |   |   |   |   |   |
| 2. Same points and labels, weights from the draft map the sample was drawn from |   |   |   |   |   |   |   |   |   |   |
| Only the weighting changes. |   |   |   |   |   |   |   |   |   |   |
| Stratum | Cells Nh | n | a | b | c | d | Variance: overall | Variance: user's | Variance: producer's | Variance: area |
| 1 Draft irrigated | 736374 | 219 | 199 | 3 | 6 | 11 | 97,990,684.87 | 33,574,989.02 | 66,146,082.94 | 148,800,669.62 |
| 2 Draft non-irrigated cropland | 414605 | 153 | 8 | 3 | 2 | 140 | 35,736,666.98 | 20,759,526.65 | 13,619,254.52 | 69,058,694.30 |
| 3 Draft rangeland / other dry | 111714 | 170 | 41 | 0 | 5 | 124 | 2,104,860.01 | 8267.53 | 2,004,261.16 | 14,552,874.57 |
| 4 Draft water, wetland, developed | 26882 | 50 | 0 | 0 | 0 | 50 | 0 | 0 | 0 | 0 |
| Total | 1289575 | 592 | 248 | 6 | 13 | 325 | 135,832,211.87 | 54,342,783.19 | 81,769,598.62 | 232,412,238.49 |
| Overall accuracy |   | 0.9635 | ± | 0.0177 |   |   |   |   |   |   |
| User's accuracy, irrigated |   | 0.9752 | ± | 0.0196 |   |   |   |   |   |   |
| Producer's accuracy, irrigated |   | 0.9613 | ± | 0.0237 |   |   |   |   |   |   |
| Irrigated acres, estimated |   | 166046 | ± | 6645.23 |   |   |   |   |   |   |
| 3. Checked labels, including the 8 points left out |   |   |   |   |   |   |   |   |   |   |
| Still the map class Pahsimeroi extracted on January 8, before the east tile was written again. |   |   |   |   |   |   |   |   |   |   |
| Stratum | Cells Nh | n | a | b | c | d | Variance: overall | Variance: user's | Variance: producer's | Variance: area |
| 1 Draft irrigated | 736374 | 220 | 200 | 3 | 16 | 1 | 195,311,270.04 | 33,270,695.78 | 166,891,045.35 | 44,186,681.67 |
| 2 Draft non-irrigated cropland | 414605 | 160 | 8 | 3 | 24 | 125 | 151,593,212.09 | 19,008,949.62 | 104,370,028.82 | 172,911,667.14 |
| 3 Draft rangeland / other dry | 111714 | 170 | 41 | 0 | 5 | 124 | 2,104,860.01 | 7929.58 | 1,949,412.67 | 14,552,874.57 |
| 4 Draft water, wetland, developed | 26882 | 50 | 0 | 0 | 0 | 50 | 0 | 0 | 0 | 0 |
| Total | 1289575 | 600 | 249 | 6 | 45 | 300 | 349,009,342.14 | 52,287,574.98 | 273,210,486.84 | 231,651,223.39 |
| Overall accuracy |   | 0.8939 | ± | 0.0284 |   |   |   |   |   |   |
| User's accuracy, irrigated |   | 0.9758 | ± | 0.0193 |   |   |   |   |   |   |

… (50 more rows in the original file)

**Sheet: Acres and rate**

| Irrigated acres in 2025 and what they mean for the rate |   |   |   |   |   |
|---|---|---|---|---|---|
| Acreage comes from the headline block of the Accuracy sheet. The interval covers sampling error only. |   |   |   |   |   |
| 1. Irrigated acres | Estimate | ± | Low (95%) | High (95%) | How |
| Irrigated in 2025, District | 185952 | 6634.35 | 179318 | 192586 | Checked labels, all 600 points, draft map strata |
| Irrigated on the delivered map | 165105 |   |   |   | Count of class 1 cells |
| Reported by Pahsimeroi | 165117 |   |   |   | D-5, D-6 |
| Estimate less delivered map | 20847.3 |   |   |   |   |
| Estimate as a share of the District | 0.6484 |   |   |   |   |
| 2. Where the delivered map is wrong | Estimate | ± | Low (95%) | High (95%) | How |
| Irrigated but not mapped as irrigated | 30748.1 | 8203.09 | 22545.1 | 38951.2 | Column c of the headline block |
| of which early-season crops | 22187.3 | 7037.62 | 15149.7 | 29224.9 | Type = Early-season crop on the Points sheet |
| Mapped as irrigated but not irrigated | 11398.9 | 4744.9 | 6654.02 | 16143.8 | Column b of the headline block |
| All early-season irrigated crops in the District | 38395.8 | 9281.43 | 29114.3 | 47677.2 | Mapped or not |
| Early-season crops missed before the east tile was displaced | 21611 | 6971.77 | 14639.2 | 28582.8 | Uses Pahsimeroi "map\_class" (January 8) |
| 3. Rate per acre | Acres | Rate (\$/acre) | Difference from map rate | Percent |   |
| Rate on the reported map acres | 165117 | 8.9634 |   |   |   |
| Rate on the estimated acres | 185952 | 7.959 | -1.0043 | -0.112 |   |
| Rate at the high end of the acreage range | 192586 | 7.6849 | -1.2785 | -0.1426 |   |
| Rate at the low end of the acreage range | 179318 | 8.2535 | -0.7099 | -0.0792 |   |
| How much the map rate is above the estimated rate |   | 1.0043 |   | 0.1262 | Share by which correctly mapped members would overpay |
| 4. What billing on the delivered map would do | Acres | Rate (\$/acre) | Dollars |   |   |
| Charged to ground that was not irrigated | 11398.9 | 8.9634 | 102173 |   | At the map rate |
| Share owed by irrigated ground that gets no bill | 30748.1 | 7.959 | 244726 |   | At the estimated rate; other members would pay it |
| Collected if the estimated rate is used with the delivered map acres | 165105 | 7.959 | 1,314,075.79 |   |   |
| shortfall against the cost to recover |   |   | 165924 |   | Why the rate and the billed acres must come from the same corrected map |
| Example: a 120-acre pivot, correctly mapped, at the map rate | 120 | 8.9634 | 1075.6 |   |   |
| the same pivot at the estimated rate | 120 | 7.959 | 955.085 |   |   |
| difference |   |   | 120.519 |   |   |
| 5. How much the acreage depends on the labels | Acres | ± | Change |   |   |
| If Pahsimeroi's August labels were kept (592 points) | 166046 | 6645.23 | -19906.2 |   | Leaves out crops finished before August, which A-2 counts |
| If all 8 unsettled points were irrigated | 188834 |   | 2881.44 |   | The 5 with checked label N are all in stratum 2 |
| If all 8 unsettled points were not irrigated | 184055 |   | -1896.97 |   |   |

**Sheet: Registration**

| A-5.4: position of the east tile |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The project aerial imagery was not among the files supplied. Position was tested three ways against data that predate the January 12 export. |   |   |   |   |   |   |
| Result | South (m) | East (m) | Distance (m) |   |   |   |
| East tile content is displaced by (3 rows, 2 columns) | 90 | 60 | 108.166 |   |   |   |
| West tile | 0 | 0 | 0 |   |   |   |
| Allowed by A-5.4 (RMSE, any part of the map) |   |   | 30 |   |   |   |
| Reported (24 points, January 8, before the tile was replaced) |   |   | 11.8 |   |   |   |
| How to read the tables: each cell compares the known class at a location with the delivered class found that many cells south and east of it. A correctly placed map peaks at 0 south, 0 east. In test 1 the 4 east points that do not match at the peak land outside the District boundary. A uniform … |   |   |   |   |   |   |
| Test 1, east tile: share of points where the delivered class equals Pahsimeroi's January 8 "map\_class" (n = 256) |   |   |   |   |   |   |
| Cells south  \\  cells east | -1 | 0 | 1 | 2 | 3 | 4 |
| -1 | 0.8242 | 0.8398 | 0.875 | 0.9023 | 0.8633 | 0.8242 |
| 0 | 0.8242 | 0.8633 | 0.8984 | 0.9102 | 0.8867 | 0.8633 |
| 1 | 0.8594 | 0.8906 | 0.9062 | 0.9297 | 0.9141 | 0.8789 |
| 2 | 0.8633 | 0.9102 | 0.9297 | 0.9375 | 0.9219 | 0.8906 |
| 3 | 0.8867 | 0.9141 | 0.9453 | 0.9844 | 0.9414 | 0.8984 |
| 4 | 0.8633 | 0.8867 | 0.9141 | 0.9414 | 0.9023 | 0.8789 |
| 5 | 0.8203 | 0.8438 | 0.8633 | 0.8711 | 0.8398 | 0.8242 |
| Test 1, west tile: same comparison (n = 344) |   |   |   |   |   |   |
| Cells south  \\  cells east | -1 | 0 | 1 | 2 | 3 | 4 |
| -1 | 0.9215 | 0.9477 | 0.9331 | 0.8953 | 0.8634 | 0.8372 |
| 0 | 0.939 | 1 | 0.9709 | 0.9273 | 0.875 | 0.8547 |
| 1 | 0.8983 | 0.9244 | 0.9215 | 0.907 | 0.8663 | 0.8343 |
| 2 | 0.8605 | 0.9012 | 0.9012 | 0.8721 | 0.843 | 0.8169 |
| 3 | 0.8372 | 0.8692 | 0.8517 | 0.8198 | 0.8052 | 0.782 |
| 4 | 0.8169 | 0.8401 | 0.8169 | 0.7849 | 0.7733 | 0.7703 |
| 5 | 0.8052 | 0.8169 | 0.7936 | 0.7762 | 0.7616 | 0.7529 |
| Test 2, east tile: agreement with the interpreters' labels, read from the aerial imagery (training points left out) (n = 234) |   |   |   |   |   |   |
| Cells south  \\  cells east | -1 | 0 | 1 | 2 | 3 | 4 |
| -1 | 0.8205 | 0.8333 | 0.8675 | 0.8932 | 0.8632 | 0.8632 |
| 0 | 0.8205 | 0.8547 | 0.8932 | 0.9017 | 0.8803 | 0.8803 |
| 1 | 0.8419 | 0.8675 | 0.8974 | 0.9145 | 0.9231 | 0.9017 |
| 2 | 0.8462 | 0.8889 | 0.906 | 0.9316 | 0.9274 | 0.906 |
| 3 | 0.8761 | 0.8974 | 0.9316 | 0.9658 | 0.9487 | 0.9274 |
| 4 | 0.859 | 0.8889 | 0.9274 | 0.9487 | 0.9188 | 0.906 |
| 5 | 0.8419 | 0.8675 | 0.8889 | 0.906 | 0.8803 | 0.8718 |
| Test 2, west tile: same comparison (n = 306) |   |   |   |   |   |   |
| Cells south  \\  cells east | -1 | 0 | 1 | 2 | 3 | 4 |
| -1 | 0.8856 | 0.915 | 0.902 | 0.8758 | 0.8627 | 0.8464 |
| 0 | 0.9052 | 0.9641 | 0.9379 | 0.9118 | 0.8758 | 0.8595 |
| 1 | 0.8725 | 0.9052 | 0.9052 | 0.8922 | 0.866 | 0.8431 |
| 2 | 0.8497 | 0.8824 | 0.8791 | 0.8529 | 0.8399 | 0.8203 |
| 3 | 0.8399 | 0.8627 | 0.8464 | 0.817 | 0.8105 | 0.7908 |
| 4 | 0.8105 | 0.8431 | 0.8137 | 0.7908 | 0.781 | 0.7745 |
| 5 | 0.8105 | 0.8235 | 0.8007 | 0.7908 | 0.7745 | 0.7614 |
| Test 3, east tile: agreement of delivered v2 with draft v1, all cells inside the District |   |   |   |   |   |   |
| Cells south  \\  cells east | -1 | 0 | 1 | 2 | 3 | 4 |
| -1 | 0.786 | 0.8037 | 0.8207 | 0.8364 | 0.8191 | 0.8005 |
| 0 | 0.8048 | 0.8262 | 0.8454 | 0.8626 | 0.8441 | 0.8237 |
| 1 | 0.824 | 0.8493 | 0.8729 | 0.8921 | 0.8726 | 0.8493 |
| 2 | 0.8412 | 0.8706 | 0.9016 | 0.9265 | 0.903 | 0.8723 |
| 3 | 0.8568 | 0.8892 | 0.9252 | 0.9734 | 0.925 | 0.8887 |
| 4 | 0.8431 | 0.8735 | 0.9039 | 0.9272 | 0.902 | 0.8706 |
| 5 | 0.8267 | 0.8511 | 0.8742 | 0.8935 | 0.874 | 0.85 |
| Test 3, west tile: same comparison |   |   |   |   |   |   |
| Cells south  \\  cells east | -1 | 0 | 1 | 2 | 3 | 4 |
| -1 | 0.8967 | 0.9221 | 0.8988 | 0.8693 | 0.84 | 0.813 |
| 0 | 0.9198 | 0.9679 | 0.9202 | 0.8853 | 0.854 | 0.8261 |
| 1 | 0.8987 | 0.9224 | 0.8973 | 0.8672 | 0.8385 | 0.8122 |
| 2 | 0.87 | 0.8895 | 0.8694 | 0.8461 | 0.8216 | 0.7975 |
| 3 | 0.8429 | 0.8612 | 0.8429 | 0.8236 | 0.8025 | 0.782 |

… (14 more rows in the original file)

**Sheet: Divisions**

| A-5.5 and A-5.6: completeness and the division acreage table |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Cell counts: delivered v2 raster laid over OFGWD\_divisions.tif. D-5 acres: OFGWD\_acres\_by\_division\_v2.xlsx. |   |   |   |   |   |   |   |   |
| Cells in the delivered map |   |   |   |   |   |   |   |   |
| Division | Irrigated | Non-irrigated cropland | Rangeland / other dry | Water / wetland | Developed | Code 0 inside | Total cells | Cells in division raster |
| 1 | 79717 | 40677 | 3433 | 0 | 0 | 0 | 123827 | 123827 |
| 2 | 99128 | 46596 | 9802 | 0 | 0 | 0 | 155526 | 155526 |
| 3 | 72666 | 66995 | 20251 | 0 | 1392 | 0 | 161304 | 161304 |
| 4 | 197438 | 107140 | 15740 | 8786 | 2037 | 0 | 331141 | 331141 |
| 5 | 182866 | 106269 | 24911 | 6877 | 1310 | 0 | 322233 | 322233 |
| 6 | 110580 | 56569 | 21746 | 6316 | 333 | 0 | 195544 | 195544 |
| District | 742395 | 424246 | 95883 | 21979 | 5072 | 0 | 1289575 | 1289575 |
| Cells with a code outside the District: 0 |   |   |   |   |   |   |   |   |
| Acres in the delivered map |   |   |   |   |   |   |   |   |
| Division | Irrigated | Non-irrigated cropland | Rangeland / other dry | Water / wetland | Developed | Total |   |   |
| 1 | 17728.6 | 9046.35 | 763.481 | 0 | 0 | 27538.5 |   |   |
| 2 | 22045.6 | 10362.7 | 2179.91 | 0 | 0 | 34588.2 |   |   |
| 3 | 16160.5 | 14899.3 | 4503.72 | 0 | 309.574 | 35873.2 |   |   |
| 4 | 43909.2 | 23827.4 | 3500.49 | 1953.96 | 453.018 | 73644.1 |   |   |
| 5 | 40668.5 | 23633.7 | 5540.08 | 1529.41 | 291.337 | 71663 |   |   |
| 6 | 24592.4 | 12580.7 | 4836.2 | 1404.65 | 74.0575 | 43488 |   |   |
| District | 165105 | 94350.1 | 21323.9 | 4888.02 | 1127.99 | 286795 |   |   |
| Acres in D-5 |   |   |   |   |   |   |   |   |
| Division | Irrigated | Non-irrigated cropland | Rangeland / other dry | Water / wetland | Developed | Total |   |   |
| 1 | 17728.6 | 9046.4 | 763.5 | 0 | 0 | 27538.5 |   |   |
| 2 | 22078.7 | 10371.6 | 2137.9 | 0 | 0 | 34588.2 |   |   |
| 3 | 16227.7 | 14864.6 | 4468.6 | 0 | 312.2 | 35873.1 |   |   |
| 4 | 43909.2 | 23827.4 | 3500.5 | 1954 | 453 | 73644.1 |   |   |
| 5 | 40570.2 | 23702 | 5572.8 | 1526.5 | 291.6 | 71663.1 |   |   |
| 6 | 24602.2 | 12378.1 | 4995.2 | 1441.3 | 71.2 | 43488 |   |   |
| District | 165117 | 94190.1 | 21438.5 | 4921.8 | 1128 | 286795 |   |   |
| D-5 less delivered map (acres) |   |   |   |   |   |   |   |   |
| Division | Irrigated | Non-irrigated cropland | Rangeland / other dry | Water / wetland | Developed | Total | Any class differs by more than 0.1? |   |
| 1 | -0.0497 | 0.045 | 0.0185 | 0 | 0 | 0.0137 | No |   |
| 2 | 33.144 | 8.8899 | -42.0143 | 0 | 0 | 0.0196 | Yes |   |
| 3 | 67.1563 | -34.7425 | -35.118 | 0 | 2.6264 | -0.0778 | Yes |   |
| 4 | 0.0069 | 0.0165 | 0.0052 | 0.0389 | -0.0183 | 0.0492 | No |   |
| 5 | -98.2554 | 68.3224 | 32.7221 | -2.9093 | 0.2628 | 0.1425 | Yes |   |
| 6 | 9.7782 | -202.554 | 159.002 | 36.6542 | -2.8575 | 0.0228 | Yes |   |
| District | 11.7803 | -160.023 | 114.615 | 33.7837 | 0.0134 | 0.1699 |   |   |
| Divisions 1 and 4 lie in the west tile and match. Divisions 2, 3, 5 and 6 reach into the east tile and do not. When the east tile is moved back 3 rows north and 2 columns west, irrigated acres match D-5 in all six divisions, so D-5 was made from the January 7 version and not from the delivered file. |   |   |   |   |   |   |   |   |
| Estimated irrigated acres by division (indicative only: few points, wide ranges; not for billing) |   |   |   |   |   |   |   |   |
| Division | Points | Points irrigated | Estimated acres | ± | D-5 acres | Estimate less D-5 | Labels changed to irrigated |   |
| 1 | 49 | 30 | 19172.4 | 6883.66 | 17728.6 | 1443.77 | 1 |   |
| 2 | 65 | 40 | 19867.5 | 6786.53 | 22078.7 | -2211.23 | 5 |   |
| 3 | 76 | 30 | 20032.7 | 7051.97 | 16227.7 | 3804.95 | 1 |   |
| 4 | 148 | 78 | 49558.4 | 10209.2 | 43909.2 | 5649.23 | 17 |   |
| 5 | 143 | 67 | 45370 | 9864.43 | 40570.2 | 4799.78 | 7 |   |
| 6 | 119 | 49 | 31951.2 | 8547 | 24602.2 | 7348.99 | 2 |   |
| District | 600 | 294 | 185952 |   | 165117 | 20835.5 | 33 |   |

**Sheet: Training overlap**

| Reference points that were also used to train the final map |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Set B training samples (training\_samples\_v2.csv) whose coordinates equal a reference point. The log of January 6 shows each object holding a training sample kept that sample's class. |   |   |   |   |   |   |   |   |
| Training ID | Point | Stratum | Training class | Draft v1 class | v2 class (Jan 8) | Pahsimeroi label | Checked label | Training class correct? |
| TS-0345 | AA-0004 | 1 | 4 | 1 | 4 | N | N | Yes |
| TS-0299 | AA-0011 | 1 | 2 | 1 | 2 | N | I | No |
| TS-0346 | AA-0017 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0347 | AA-0019 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0324 | AA-0022 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0363 | AA-0025 | 1 | 2 | 1 | 2 | N | I | No |
| TS-0322 | AA-0037 | 1 | 2 | 1 | 2 | N | I | No |
| TS-0334 | AA-0039 | 2 | 1 | 2 | 1 | I | I | Yes |
| TS-0310 | AA-0040 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0360 | AA-0087 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0313 | AA-0088 | 2 | 1 | 2 | 1 | I | I | Yes |
| TS-0331 | AA-0101 | 1 | 2 | 1 | 2 | N | I | No |
| TS-0320 | AA-0103 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0362 | AA-0134 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0325 | AA-0156 | 1 | 2 | 1 | 2 | N | I | No |
| TS-0292 | AA-0157 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0348 | AA-0163 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0335 | AA-0182 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0307 | AA-0185 | 2 | 1 | 2 | 1 | I | I | Yes |
| TS-0366 | AA-0188 | 2 | 1 | 2 | 1 | I | I | Yes |
| TS-0308 | AA-0197 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0328 | AA-0203 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0287 | AA-0213 | 2 | 1 | 2 | 1 | I | I | Yes |
| TS-0305 | AA-0224 | 1 | 2 | 1 | 2 | N | I | No |
| TS-0294 | AA-0258 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0340 | AA-0275 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0288 | AA-0280 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0355 | AA-0298 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0332 | AA-0304 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0318 | AA-0329 | 2 | 1 | 2 | 1 | I | I | Yes |
| TS-0312 | AA-0334 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0364 | AA-0344 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0365 | AA-0345 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0296 | AA-0359 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0338 | AA-0383 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0289 | AA-0394 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0350 | AA-0409 | 1 | 2 | 1 | 2 | N | I | No |
| TS-0352 | AA-0417 | 2 | 1 | 2 | 1 | I | I | Yes |
| TS-0293 | AA-0426 | 1 | 2 | 1 | 2 | N | I | No |
| TS-0291 | AA-0430 | 1 | 2 | 1 | 2 | N | I | No |
| TS-0311 | AA-0434 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0354 | AA-0471 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0333 | AA-0481 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0358 | AA-0486 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0361 | AA-0488 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0309 | AA-0503 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0351 | AA-0505 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0359 | AA-0551 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0330 | AA-0552 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0315 | AA-0563 | 1 | 2 | 1 | 2 | N | I | No |
| TS-0336 | AA-0568 | 3 | 1 | 3 | 1 | I | I | Yes |
| TS-0314 | AA-0583 | 2 | 1 | 2 | 1 | I | I | Yes |
| Overlapping points |   |   | 52 |   |   |   |   |   |
| where Pahsimeroi's label and the draft map disagreed |   |   | 52 |   |   |   |   |   |
| where v2 agrees with Pahsimeroi's label |   |   | 52 |   |   |   |   |   |
| where the training class was wrong (early irrigated crop trained as not irrigated) |   |   | 10 |   |   |   |   |   |
| Other set B samples (not on a reference point) |   |   | 29 |   |   |   |   |   |

… (1 more rows in the original file)

**Sheet: Meter rounds**

| Meter rounds, May 28 to June 18, 2025, against the maps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Latitude and longitude (WGS84) converted to Idaho Transverse Mercator (EPSG:8826). Support only: meters are not a random sample, so they do not enter the accuracy figures. Crop is as Dana Bailey recorded it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Meter | Division | Latitude | Longitude | Crop | Pump that day | Easting (m) | Northing (m) | Grid column / row | Remarks | Small grain? | Draft v1 class | v2 class (D-5 version) | Reference point within 150 m |
| 2025-05-28 | OF-1241 | 1 | 43.019 | -113.774 | barley | off | 2518395 | 1313175 | 79 / 294 | moved to other pivot | Yes | 1 | 1 |   |
| 2025-05-28 | OF-1288 | 1 | 43.0297 | -113.729 | corn | on | 2522055 | 1314374 | 201 / 254 |   | No | 1 | 1 |   |
| 2025-05-28 | OF-1157 | 1 | 43.0296 | -113.67 | alfalfa | on | 2526885 | 1314375 | 362 / 254 |   | No | 1 | 1 |   |
| 2025-05-28 | OF-1256 | 1 | 43.0583 | -113.63 | hay | on | 2530095 | 1317585 | 469 / 147 |   | No | 1 | 1 |   |
| 2025-05-28 | OF-2213 | 2 | 43.0583 | -113.621 | silage corn | on | 2530905 | 1317585 | 496 / 147 |   | No | 1 | 1 |   |
| 2025-05-28 | OF-2270 | 2 | 43.022 | -113.594 | silage corn | on | 2533095 | 1313565 | 569 / 281 |   | No | 1 | 1 |   |
| 2025-05-28 | OF-2188 | 2 | 43.0727 | -113.569 | corn | on | 2535105 | 1319205 | 636 / 93 |   | No | 1 | 1 |   |
| 2025-05-28 | OF-2195 | 2 | 43.0581 | -113.564 | alfalfa | on | 2535525 | 1317585 | 650 / 147 |   | No | 1 | 1 |   |
| 2025-05-29 | OF-2317 | 2 | 43.0434 | -113.542 | barley | on | 2537325 | 1315966 | 710 / 201 |   | Yes | 1 | 2 |   |
| 2025-05-29 | OF-2252 | 2 | 43.0364 | -113.532 | spuds | off | 2538135 | 1315185 | 737 / 227 | waiting on parts | No | 1 | 1 |   |
| 2025-05-29 | OF-2325 | 2 | 43.0291 | -113.525 | wheat | on | 2538735 | 1314375 | 757 / 254 |   | Yes | 1 | 1 |   |
| 2025-05-29 | OF-2365 | 2 | 43.0506 | -113.512 | barley | off | 2539755 | 1316775 | 791 / 174 | moved to other pivot | Yes | 1 | 1 |   |
| 2025-05-29 | OF-2318 | 2 | 43.0433 | -113.502 | barley | on | 2540535 | 1315965 | 817 / 201 |   | Yes | 1 | 1 |   |
| 2025-05-29 | OF-3330 | 3 | 42.9706 | -113.444 | alfalfa | on | 2545365 | 1307925 | 978 / 469 |   | No | 1 | 1 |   |
| 2025-05-29 | OF-3278 | 3 | 43.0429 | -113.413 | wheat | on | 2547795 | 1315965 | 1059 / 201 |   | Yes | 1 | 2 | AA-0025 (60 m): N, checked I |
| 2025-05-29 | OF-3205 | 3 | 43.0354 | -113.335 | alfalfa | on | 2554215 | 1315185 | 1273 / 227 |   | No | 1 | 1 |   |
| 2025-06-03 | OF-3104 | 3 | 43.0353 | -113.312 | malt barley | on | 2556015 | 1315185 | 1333 / 227 | headed out | Yes | 1 | 1 |   |
| 2025-06-03 | OF-3207 | 3 | 43.0352 | -113.305 | malt barley | on | 2556645 | 1315185 | 1354 / 227 | full canopy | Yes | 1 | 1 |   |
| 2025-06-03 | OF-3103 | 3 | 43.0351 | -113.285 | hay | on | 2558265 | 1315185 | 1408 / 227 |   | No | 1 | 1 |   |
| 2025-06-03 | OF-4141 | 4 | 42.8777 | -113.779 | barley | on | 2518005 | 1297486 | 66 / 817 |   | Yes | 1 | 1 |   |
| 2025-06-03 | OF-4188 | 4 | 42.8413 | -113.78 | pasture | on | 2518005 | 1293435 | 66 / 952 |   | No | 1 | 1 |   |
| 2025-06-03 | OF-4396 | 4 | 42.8847 | -113.777 | winter wheat | on | 2518215 | 1298265 | 73 / 791 |   | Yes | 2 | 2 | AA-0374 (134 m): UNR, checked I |
| 2025-06-03 | OF-4225 | 4 | 42.8485 | -113.772 | corn | off | 2518605 | 1294245 | 86 / 925 | waiting on parts | No | 1 | 1 |   |
| 2025-06-04 | OF-4111 | 4 | 42.8704 | -113.77 | barley | off | 2518815 | 1296675 | 93 / 844 | moved to other pivot | Yes | 1 | 2 | AA-0101 (85 m): N, checked I |
| 2025-06-04 | OF-4227 | 4 | 42.9209 | -113.769 | alfalfa | on | 2518815 | 1302285 | 93 / 657 |   | No | 1 | 1 |   |
| 2025-06-04 | OF-4123 | 4 | 42.8993 | -113.76 | potatoes | on | 2519625 | 1299885 | 120 / 737 |   | No | 1 | 1 |   |
| 2025-06-04 | OF-4312 | 4 | 42.9209 | -113.76 | beets | on | 2519625 | 1302285 | 120 / 657 |   | No | 1 | 1 |   |
| 2025-06-04 | OF-4176 | 4 | 42.8485 | -113.75 | beets | on | 2520435 | 1294245 | 147 / 925 |   | No | 1 | 1 |   |
| 2025-06-04 | OF-4362 | 4 | 42.8919 | -113.72 | malt barley | on | 2522835 | 1299075 | 227 / 764 |   | Yes | 2 | 2 |   |
| 2025-06-04 | OF-4358 | 4 | 42.8919 | -113.701 | silage corn | on | 2524455 | 1299075 | 281 / 764 |   | No | 1 | 1 |   |
| 2025-06-04 | OF-4317 | 4 | 42.9318 | -113.695 | barley | on | 2524845 | 1303515 | 294 / 616 | headed out | Yes | 1 | 1 |   |
| 2025-06-10 | OF-4352 | 4 | 42.8629 | -113.691 | potatoes | on | 2525265 | 1295865 | 308 / 871 |   | No | 1 | 1 |   |
| 2025-06-10 | OF-4321 | 4 | 42.9498 | -113.631 | corn | on | 2530095 | 1305526 | 469 / 549 |   | No | 1 | 1 |   |
| 2025-06-10 | OF-4217 | 4 | 42.8591 | -113.597 | wheat | on | 2532885 | 1295475 | 562 / 884 |   | Yes | 1 | 1 |   |
| 2025-06-10 | OF-4295 | 4 | 42.8337 | -113.593 | potatoes | on | 2533305 | 1292655 | 576 / 978 |   | No | 1 | 1 |   |
| 2025-06-10 | OF-5191 | 5 | 42.8737 | -113.578 | silage corn | on | 2534505 | 1297095 | 616 / 830 |   | No | 1 | 1 |   |
| 2025-06-10 | OF-5342 | 5 | 42.9711 | -113.562 | spuds | on | 2535735 | 1307925 | 657 / 469 |   | No | 1 | 1 |   |
| 2025-06-10 | OF-5236 | 5 | 42.8841 | -113.562 | corn | off | 2535735 | 1298266 | 657 / 791 | waiting on parts | No | 1 | 1 |   |
| 2025-06-10 | OF-5228 | 5 | 42.993 | -113.559 | malt barley | off | 2535915 | 1310355 | 663 / 388 | between sets | Yes | 2 | 2 |   |
| 2025-06-11 | OF-5314 | 5 | 42.8551 | -113.526 | malt barley | off | 2538735 | 1295055 | 757 / 898 | waiting on parts | Yes | 1 | 1 |   |
| 2025-06-11 | OF-5206 | 5 | 42.9856 | -113.522 | malt barley | off | 2538945 | 1309545 | 764 / 415 | moved to other pivot | Yes | 1 | 1 |   |
| 2025-06-11 | OF-5339 | 5 | 42.9492 | -113.493 | barley | on | 2541345 | 1305525 | 844 / 549 |   | Yes | 2 | 2 |   |
| 2025-06-11 | OF-5163 | 5 | 42.8549 | -113.484 | hay | on | 2542155 | 1295055 | 871 / 898 |   | No | 1 | 1 |   |
| 2025-06-11 | OF-5352 | 5 | 42.9491 | -113.473 | potatoes | on | 2542965 | 1305525 | 898 / 549 |   | No | 1 | 1 |   |
| 2025-06-11 | OF-5169 | 5 | 42.891 | -113.464 | corn | on | 2543775 | 1299075 | 925 / 764 |   | No | 1 | 1 |   |
| 2025-06-11 | OF-5271 | 5 | 42.949 | -113.454 | potatoes | on | 2544585 | 1305524 | 952 / 549 |   | No | 1 | 1 |   |
| 2025-06-17 | OF-5114 | 5 | 42.9779 | -113.453 | beets | on | 2544585 | 1308735 | 952 / 442 |   | No | 1 | 1 |   |
| 2025-06-17 | OF-6123 | 6 | 42.8727 | -113.421 | pasture | on | 2547255 | 1297065 | 1041 / 831 |   | No | 1 | 1 |   |
| 2025-06-17 | OF-6346 | 6 | 42.927 | -113.414 | malt barley | on | 2547795 | 1303095 | 1059 / 630 |   | Yes | 1 | 1 |   |
| 2025-06-17 | OF-6272 | 6 | 42.9343 | -113.414 | wheat | on | 2547795 | 1303905 | 1059 / 603 | good stand | Yes | 2 | 2 |   |
| 2025-06-17 | OF-6235 | 6 | 42.8981 | -113.415 | beets | on | 2547795 | 1299885 | 1059 / 737 |   | No | 1 | 1 |   |
| 2025-06-17 | OF-6374 | 6 | 42.9269 | -113.404 | malt barley | on | 2548605 | 1303095 | 1086 / 630 |   | Yes | 1 | 1 |   |
| 2025-06-17 | OF-6311 | 6 | 42.9415 | -113.404 | alfalfa | on | 2548605 | 1304716 | 1086 / 576 |   | No | 1 | 1 |   |
| 2025-06-17 | OF-6254 | 6 | 42.8872 | -113.4 | silage corn | on | 2548995 | 1298685 | 1099 / 777 |   | No | 1 | 1 |   |
| 2025-06-18 | OF-6109 | 6 | 42.8472 | -113.398 | hay | on | 2549205 | 1294245 | 1106 / 925 |   | No | 1 | 1 | AA-0215 (123 m): I, checked I |
| 2025-06-18 | OF-6168 | 6 | 42.9269 | -113.397 | alfalfa | on | 2549205 | 1303095 | 1106 / 630 |   | No | 1 | 1 |   |
| 2025-06-18 | OF-6340 | 6 | 42.9196 | -113.394 | malt barley | on | 2549415 | 1302285 | 1113 / 657 |   | Yes | 2 | 2 |   |

… (8 more rows in the original file)

**Sheet: Corrections**

| Corrections needed, most important first |   |   |   |   |
|---|---|---|---|---|
| Each item names the sheet that holds the evidence. |   |   |   |   |
| No. | Problem | Evidence | Correction | Exhibit A |
| 1 | Early-season irrigated crops are missing | Composite uses July 15 to September 15 only, and labels were read from August imagery. Early crops are stubble by then. 35 of 57 early irrigated points are not mapped as irrigated. Sheets: NDVI curves, Points, Meter rounds. | Classify with imagery from the whole April to October season. Relabel training samples against the season curve; remove the 10 wrong set B labels. | A-2, A-5.1, A-5.3 |
| 2 | East tile is displaced 90 m south and 60 m east | 252 of 256 east points match Pahsimeroi's January 8 values when read 3 rows south and 2 columns east; the other 4 land outside the District boundary. The west tile needs no shift. Log, January 12. Sheet: Registration. | Export the east tile on the District grid. Repeat the registration test on the final file, each tile reported separately. | A-5.4 |
| 3 | Accuracy test is not independent | 52 of 600 reference points were used to train v2. All 52 then scored as correct. Sheet: Training overlap. | Test the corrected map on a new probability sample of at least 500 points that is kept from the mapping team. The 600 labels in this workbook are now known to the team and cannot serve for the retest. | A-5 |
| 4 | Accuracy figures use the wrong weights | Sample was drawn from v1 classes but weighted by v2 classes as if v2 were the frame. Intervals are too narrow. Sheet: Accuracy, calculations 1 and 2. | Weight by the map the sample was drawn from. | A-5 |
| 5 | Division table does not match the delivered map | Four of six divisions differ. Sheet: Divisions. | Calculate D-5 from the final file after it is written. | A-5.6 |
| 6 | NDVI series leaves out Landsat | 10 usable Landsat dates (under 20 percent cloud) in the scene inventory are not in the series. No effect on this check. | Add them, or state why they are not usable. | D-4 |

**Sheet: NDVI**

| NDVI at each reference point, 18 Sentinel-2 dates, 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As delivered (accuracy\_points\_ndvi\_2025.csv). Blank = cloud. NDVI is satellite greenness: about 0.15 is bare ground or stubble, above 0.8 is a full green crop. Row order matches the Points sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | 2025-04-07 | 2025-04-22 | 2025-05-07 | 2025-05-17 | 2025-05-27 | 2025-06-06 | 2025-06-16 | 2025-06-26 | 2025-07-06 | 2025-07-16 | 2025-07-26 | 2025-08-05 | 2025-08-15 | 2025-08-25 | 2025-09-09 |
| AA-0001 | 0.454 | 0.522 | 0.669 | 0.722 | 0.735 | 0.804 | 0.815 | 0.806 | 0.762 | 0.767 | 0.786 | 0.765 | 0.779 | 0.74 | 0.735 |
| AA-0002 | 0.496 | 0.553 | 0.733 | 0.778 | 0.853 | 0.872 |   | 0.814 | 0.394 | 0.659 | 0.818 |   | 0.496 | 0.758 | 0.631 |
| AA-0003 | 0.431 | 0.586 | 0.744 | 0.839 |   | 0.583 | 0.793 | 0.891 | 0.4 | 0.674 | 0.816 | 0.854 | 0.435 | 0.731 | 0.854 |
| AA-0004 | 0.301 | 0.396 | 0.513 | 0.552 | 0.58 | 0.692 | 0.736 | 0.762 | 0.727 | 0.74 | 0.72 | 0.707 | 0.72 | 0.701 | 0.621 |
| AA-0005 | 0.448 | 0.621 | 0.717 | 0.787 | 0.88 | 0.876 | 0.872 | 0.783 | 0.513 | 0.352 | 0.222 | 0.21 | 0.179 | 0.184 | 0.209 |
| AA-0006 | 0.163 | 0.168 | 0.184 | 0.194 | 0.224 | 0.221 | 0.329 | 0.526 | 0.694 | 0.862 | 0.874 | 0.863 | 0.814 | 0.792 | 0.696 |
| AA-0007 | 0.156 | 0.27 |   | 0.282 | 0.231 | 0.218 | 0.175 | 0.127 | 0.138 | 0.158 | 0.148 |   | 0.146 | 0.127 | 0.129 |
| AA-0008 | 0.127 | 0.151 | 0.154 | 0.154 | 0.177 | 0.15 | 0.147 | 0.164 | 0.153 | 0.146 | 0.142 | 0.128 | 0.139 | 0.079 | 0.153 |
| AA-0009 | 0.15 | 0.191 | 0.196 | 0.176 | 0.205 | 0.256 | 0.363 | 0.519 | 0.668 | 0.86 | 0.867 | 0.836 |   | 0.831 | 0.707 |
| AA-0010 | 0.152 | 0.209 | 0.202 | 0.185 | 0.225 | 0.356 | 0.525 | 0.697 | 0.851 | 0.85 | 0.831 | 0.844 | 0.807 | 0.786 | 0.553 |
| AA-0011 | 0.126 | 0.199 | 0.332 | 0.545 | 0.677 | 0.861 | 0.85 | 0.822 | 0.612 | 0.397 | 0.233 |   | 0.181 | 0.163 | 0.17 |
| AA-0012 | 0.403 | 0.558 |   | 0.804 |   | 0.346 | 0.641 | 0.822 | 0.777 | 0.577 | 0.807 | 0.819 | 0.864 | 0.492 | 0.853 |
| AA-0013 | 0.307 | 0.42 | 0.512 | 0.512 | 0.558 | 0.372 | 0.26 | 0.211 | 0.164 | 0.155 | 0.167 | 0.151 | 0.17 | 0.149 |   |
| AA-0014 | 0.129 | 0.12 | 0.176 | 0.161 | 0.185 | 0.169 | 0.12 | 0.17 | 0.144 | 0.167 | 0.146 | 0.176 | 0.132 | 0.161 | 0.141 |
| AA-0015 | 0.14 | 0.177 | 0.171 | 0.207 | 0.215 | 0.209 | 0.238 | 0.391 | 0.56 | 0.731 | 0.84 | 0.874 | 0.88 | 0.849 | 0.816 |
| AA-0016 | 0.103 | 0.113 | 0.125 | 0.163 | 0.163 | 0.137 |   | 0.168 | 0.159 | 0.113 |   | 0.139 | 0.115 | 0.13 | 0.133 |
| AA-0017 | 0.128 | 0.167 | 0.173 | 0.189 | 0.246 | 0.254 | 0.441 | 0.618 | 0.797 | 0.851 | 0.853 | 0.86 | 0.829 | 0.819 | 0.675 |
| AA-0018 | 0.316 | 0.421 | 0.499 |   | 0.598 | 0.688 | 0.717 | 0.728 | 0.741 | 0.735 | 0.667 | 0.678 | 0.663 | 0.658 | 0.607 |
| AA-0019 | 0.447 | 0.573 | 0.696 | 0.754 | 0.763 | 0.799 | 0.796 | 0.793 | 0.738 | 0.765 | 0.738 | 0.737 | 0.749 | 0.743 | 0.727 |
| AA-0020 | 0.132 | 0.193 | 0.199 | 0.223 | 0.303 | 0.455 |   | 0.873 | 0.861 | 0.83 | 0.841 | 0.799 | 0.771 | 0.502 |   |
| AA-0021 |   | 0.569 | 0.761 | 0.827 | 0.861 | 0.449 | 0.712 | 0.901 | 0.54 | 0.836 | 0.856 |   | 0.604 | 0.816 | 0.866 |
| AA-0022 | 0.121 | 0.151 | 0.175 | 0.212 | 0.253 | 0.465 | 0.685 | 0.824 | 0.823 | 0.821 |   | 0.812 |   |   | 0.25 |
| AA-0023 | 0.249 | 0.293 | 0.32 | 0.382 | 0.334 | 0.278 | 0.228 | 0.191 | 0.214 | 0.217 | 0.217 | 0.207 | 0.207 | 0.164 | 0.163 |
| AA-0024 | 0.229 | 0.236 | 0.347 | 0.284 | 0.267 | 0.19 | 0.151 | 0.169 | 0.144 | 0.147 | 0.179 | 0.147 | 0.127 | 0.124 | 0.143 |
| AA-0025 | 0.493 |   | 0.795 | 0.829 | 0.904 | 0.874 | 0.787 | 0.569 | 0.349 | 0.216 | 0.179 | 0.161 | 0.16 | 0.172 | 0.165 |
| AA-0026 | 0.401 | 0.591 |   | 0.825 | 0.851 | 0.436 | 0.718 | 0.862 | 0.389 | 0.615 | 0.858 | 0.851 | 0.549 | 0.822 | 0.855 |
| AA-0027 | 0.178 | 0.21 | 0.21 | 0.218 | 0.212 | 0.195 | 0.171 | 0.123 | 0.162 | 0.174 | 0.188 | 0.15 | 0.164 | 0.147 |   |
| AA-0028 | 0.443 | 0.598 | 0.739 | 0.832 | 0.851 | 0.504 | 0.831 | 0.846 | 0.442 | 0.661 | 0.849 | 0.622 | 0.594 | 0.844 | 0.737 |
| AA-0029 | 0.225 | 0.262 | 0.383 | 0.385 | 0.334 | 0.288 | 0.249 | 0.203 | 0.191 | 0.224 | 0.152 | 0.203 | 0.207 | 0.21 | 0.188 |
| AA-0030 | 0.243 | 0.269 | 0.311 | 0.336 | 0.298 |   | 0.237 | 0.214 | 0.213 | 0.165 |   | 0.167 |   | 0.184 | 0.175 |
| AA-0031 | 0.22 | 0.263 | 0.337 | 0.331 | 0.315 | 0.265 | 0.228 | 0.195 | 0.19 | 0.208 | 0.197 | 0.19 | 0.177 | 0.197 | 0.187 |
| AA-0032 | 0.173 | 0.143 | 0.18 | 0.218 | 0.197 | 0.256 | 0.433 | 0.577 | 0.721 | 0.835 | 0.869 | 0.858 | 0.841 | 0.829 | 0.654 |
| AA-0033 | 0.445 | 0.561 | 0.662 |   | 0.757 | 0.762 | 0.772 | 0.799 | 0.764 | 0.749 | 0.759 | 0.737 | 0.782 | 0.74 | 0.703 |
| AA-0034 | 0.326 | 0.416 | 0.474 | 0.562 | 0.608 | 0.695 | 0.767 | 0.795 | 0.794 | 0.802 | 0.808 | 0.798 | 0.774 | 0.782 | 0.692 |
| AA-0035 | 0.157 | 0.213 | 0.255 | 0.233 | 0.221 | 0.133 | 0.154 | 0.163 | 0.214 | 0.18 | 0.149 | 0.155 | 0.15 | 0.147 | 0.126 |
| AA-0036 | 0.091 | 0.114 | 0.161 | 0.138 | 0.144 | 0.152 | 0.136 | 0.14 | 0.138 | 0.161 | 0.156 | 0.145 | 0.135 | 0.105 | 0.131 |
| AA-0037 | 0.162 | 0.248 | 0.493 | 0.701 | 0.868 | 0.839 | 0.83 |   | 0.403 | 0.262 | 0.185 | 0.217 | 0.205 | 0.184 | 0.153 |
| AA-0038 | 0.128 | 0.223 | 0.25 | 0.255 | 0.203 | 0.192 | 0.152 | 0.143 | 0.171 | 0.158 | 0.146 | 0.127 | 0.163 | 0.181 | 0.142 |
| AA-0039 | 0.18 | 0.163 | 0.181 | 0.235 | 0.191 | 0.388 | 0.523 |   | 0.857 | 0.81 | 0.853 | 0.853 | 0.813 |   | 0.595 |
| AA-0040 | 0.135 | 0.167 | 0.199 | 0.149 |   | 0.424 | 0.618 | 0.748 | 0.833 | 0.826 | 0.843 | 0.854 | 0.835 | 0.847 | 0.852 |
| AA-0041 | 0.317 | 0.412 | 0.5 |   | 0.589 | 0.649 | 0.659 | 0.729 | 0.697 | 0.651 | 0.685 | 0.678 | 0.629 | 0.613 | 0.576 |
| AA-0042 | 0.38 | 0.54 | 0.746 | 0.804 | 0.85 | 0.757 |   | 0.827 | 0.438 | 0.716 | 0.854 | 0.371 | 0.653 | 0.825 |   |
| AA-0043 | 0.135 | 0.144 | 0.174 | 0.198 | 0.246 | 0.365 | 0.509 | 0.686 | 0.865 | 0.818 | 0.9 | 0.84 | 0.835 | 0.792 | 0.59 |
| AA-0044 | 0.19 | 0.186 | 0.187 | 0.243 | 0.186 | 0.142 | 0.17 | 0.148 | 0.177 | 0.129 | 0.17 |   | 0.151 | 0.165 | 0.136 |
| AA-0045 | 0.401 | 0.573 | 0.765 | 0.849 | 0.855 | 0.374 | 0.635 | 0.832 | 0.581 | 0.809 | 0.814 | 0.856 | 0.482 | 0.767 | 0.853 |
| AA-0046 | 0.451 | 0.634 | 0.752 | 0.81 | 0.839 | 0.483 | 0.731 | 0.866 | 0.456 | 0.705 | 0.833 | 0.577 | 0.605 | 0.806 | 0.86 |
| AA-0047 | 0.413 | 0.622 | 0.765 | 0.851 | 0.841 | 0.574 | 0.789 | 0.882 | 0.382 | 0.651 | 0.831 | 0.885 | 0.48 | 0.704 | 0.849 |
| AA-0048 | 0.366 | 0.566 | 0.743 | 0.835 | 0.837 | 0.482 | 0.592 | 0.812 | 0.849 | 0.526 | 0.789 | 0.858 | 0.391 | 0.607 | 0.854 |
| AA-0049 | 0.135 |   | 0.184 | 0.199 | 0.175 | 0.326 | 0.487 | 0.624 |   | 0.859 | 0.831 |   | 0.834 | 0.77 | 0.646 |
| AA-0050 | 0.282 | 0.38 | 0.515 | 0.572 | 0.635 | 0.676 | 0.724 | 0.747 | 0.706 | 0.704 | 0.669 | 0.701 |   | 0.683 | 0.583 |
| AA-0051 | 0.417 | 0.574 | 0.728 | 0.792 | 0.87 | 0.476 | 0.759 | 0.858 | 0.691 | 0.556 | 0.839 | 0.859 | 0.469 | 0.691 | 0.848 |
| AA-0052 | 0.144 | 0.16 | 0.162 | 0.178 | 0.211 | 0.198 | 0.373 |   | 0.695 | 0.839 | 0.835 | 0.842 | 0.829 | 0.843 | 0.731 |
| AA-0053 | -0.129 | -0.164 | -0.128 | -0.11 | -0.101 | -0.119 | -0.106 | -0.117 | -0.112 | -0.138 |   | -0.13 | -0.134 | -0.126 | -0.1 |
| AA-0054 | 0.155 | 0.222 | 0.48 | 0.651 | 0.806 | 0.838 | 0.834 | 0.729 | 0.406 | 0.281 | 0.204 | 0.207 | 0.236 | 0.188 | 0.173 |
| AA-0055 | 0.145 | 0.183 | 0.178 | 0.172 | 0.204 | 0.284 | 0.459 | 0.597 | 0.761 | 0.857 | 0.836 | 0.823 |   | 0.826 | 0.64 |
| AA-0056 | 0.108 | 0.143 | 0.151 | 0.19 | 0.2 | 0.147 | 0.147 | 0.176 | 0.175 |   | 0.165 | 0.174 | 0.153 | 0.133 | 0.113 |
| AA-0057 | 0.311 | 0.414 | 0.518 | 0.567 | 0.629 | 0.733 | 0.731 | 0.784 | 0.788 |   | 0.745 | 0.745 | 0.733 | 0.752 | 0.604 |

… (543 more rows and more columns in the original file)

… (1 more sheets in the original file: Inputs)

## OFGWD\_2025\_map\_check\_memo.docx

[Open the file](output/OFGWD_2025_map_check_memo.docx) · Word document, 110 KB

**MEMO**

**To:** Brenda Mensah, Manager, Owinza Flat Ground Water District **Cc:** Maxine Garrett  
**From:** Crystal Gibson **Date:** February 12, 2026  
**Subject:** Independent check of the 2025 irrigated lands map

##### Answers

- **Do not accept the map. Send Pahsimeroi written notice by Friday, February 13.** The map meets two of the six items in section A-5. If no notice is given within 30 days of delivery, the contract treats the map as accepted: the \$18,600 comes due and you lose the free correction. You can give notice yourself; the February 19 board meeting is too late.

- **About 186,000 acres were irrigated in 2025; the range is 179,300 to 192,600.** The map shows 165,117.

- **Do not use this map to set the rate or to bill anyone.** It would set \$8.96 an acre. The acreage I found supports about \$7.96.

- **A corrected map is due 21 days after notice,** in time for the March 19 meeting and the April 1 bills.

##### 1. Does the map meet section A-5?

| **Item**                                           | **Required**    | **They reported** | **I found**         | **Result**        |
|----------------------------------------------------|-----------------|-------------------|---------------------|-------------------|
| A-5.1 Overall accuracy                             | 90% or better   | 96.7%             | 85.3% (± 3.2)       | **Does not meet** |
| A-5.2 Of the mapped land, share that was irrigated | 90% or better   | 97.6%             | 93.2% (± 2.7)       | **Meets**         |
| A-5.3 Of the irrigated land, share that is mapped  | 90% or better   | 96.7%             | 83.5% (± 4.1)       | **Does not meet** |
| A-5.4 Position, any part of the map                | Within 30 m     | 11.8 m            | 108 m off in east   | **Does not meet** |
| A-5.5 Every cell coded                             | No blanks       | No blanks         | No blanks           | **Meets**         |
| A-5.6 Division acreage table                       | Agrees with map | –                 | 4 of 6 do not agree | **Does not meet** |

Three things went wrong.

- **Early grain is missing.** They mapped from July 15 to September 15 images and checked against August photographs. Grain watered in spring is stubble by then, as the chart shows. Of 57 check points on early irrigated crops, the map misses 35. Dana’s rounds agree: the map misses 9 of 23 metered barley and wheat fields, and no other metered crop.

- **The eastern part of the map is out of place.** In the eastern 40 percent of the District, everything sits 90 m too far south and 60 m too far east. The tile was replaced on January 12, after they had tested its position. A typical 118-acre pivot there has about 21 acres off its true location.

- **The accuracy test was not independent.** They used 52 of the 600 check points to build the final map, then scored it on them. With those points left out, or their effect undone, overall accuracy is 85 to 88 percent and still fails.

(picture)

Expect Mr. Green to say the map passes on his labels. On accuracy alone it does: 92, 93 and 94 percent. But his labels leave out spring-watered crops, and the contract counts land irrigated “at any time between April 1 and October 31 … for the full season or part of it.” I changed 30 of his 600 labels for that reason and settled the 8 he left open. A-5.4 and A-5.6 fail on either set of labels.

##### 2. How many acres were irrigated?

**185,952 acres, plus or minus 6,634,** or 65 percent of the District. This comes from the 600 random points, not from the map, so the map’s errors do not affect it. The range is the usual 95 percent range for a sample. If a member challenges it, the workbook shows the record for every point. It defends the District total only; it cannot show how many acres one member irrigated.

##### 3. Can you use the map for the rate and the bills?

**No, for either.** Charging \$8.96 on this map would:

- overcharge correctly mapped members about \$1.00 an acre (13 percent), or \$121 on a 120-acre pivot;

- bill about \$102,000 to some 11,400 acres that were not irrigated; and

- send no bill for some 30,700 irrigated acres, whose share, about \$245,000, other members would pay.

Do not pair my \$7.96 with this map either. It would collect \$1,314,000, which is \$166,000 short. The rate and the billed acres must come from the same corrected map.

**What to do instead**

- **February 19:** do not adopt a rate. Give the board a planning figure of \$7.96, with a range of \$7.68 to \$8.25.

- **Before March 19:** once the corrected map passes, send each member their acres and a map and take corrections. A map can pass at 90 percent and still be wrong on one field.

- **March 19:** set the rate as \$1,480,000 divided by the corrected billed acres. If that total is outside 179,300 to 192,600, find out why first.

- **If no map has passed by March 19:** hold the April 1 bills, or send provisional bills to be trued up later. Ask your attorney which your rules allow.

##### 4. What to do about Pahsimeroi

**Hold the \$18,600.** Section A-7 makes it payable only after acceptance. Nothing I found affects the \$43,400 that was payable on delivery. Have them fix, in this order:

1.  **Early crops:** remap using April through October images, and correct the training data and labels to match. Early crops are about 22,200 of the 30,700 missed acres.

2.  **East side:** put it back in position, then retest the position of the final file, east and west separately.

3.  **Accuracy test:** retest on at least 500 new random points that Pahsimeroi has not seen. They will have my 600 labels, so those cannot be reused.

4.  **Report and division table:** redo both from the final file, with the sample weighted correctly.

**Dates.** Notice on February 12 makes the new map due March 5 and your 10-day review end March 15; notice on February 13 makes each one day later. Ten days is short, so have someone outside Pahsimeroi choose and label the new points now.

**Suggested notice:** “Under section A-6 of Exhibit A, PSA OFGWD 2025-04, the District gives notice that the final map delivered January 14, 2026 does not meet A-5.1, A-5.3, A-5.4 and A-5.6. Details are in the attached workbook. Please correct and redeliver within 21 calendar days.”

##### What I assumed

I made no field visits and did not have the aerial photographs. I judged irrigation from each point’s satellite greenness through the season, their photo notes and Dana’s rounds; greenness that high in June is more than rain alone supports here. I measured the east-side shift against Pahsimeroi’s own earlier data. I counted 30 days from January 14 and read the contract as written; your attorney should confirm both.
