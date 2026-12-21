# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Miss\_Adelines\_FY26\_Forecast.xlsx

[Open the file](output/Miss_Adelines_FY26_Forecast.xlsx) · Excel workbook, 770 KB

**Sheet: README**

| Miss Adeline's FY26 forecast workbook |   |
|---|---|
| Version 1, February 27, 2026. For Ashley Kowalski to take over and update each period. |   |
| How it works |   |
| In one line | Shipments = what shoppers buy + change in retailer stock. The Engine sheet does this by week for 18 customer-item pairs and adds it up to periods. |
| What shoppers buy | Stores x base rate x season x trend x shelf price effect x promotion uplift. |
| Retailer stock | Each retailer is steered to its normal weeks of stock. Harlow's extra stock is worked off from March 15 to mid-May. Pre-increase buying is added in P5 and used up in P6. |
| Net sales | Cases x list price x (1 - off-invoice terms). Promotion funding is not netted, as in the item master. |
| Colors | Yellow cell with blue text = input you can change. Green row = actual. Everything else is a formula or a note. |
| Updating each period |   |
| 1. Shipments | Ship\_FY26: paste the four new weeks into their columns. |
| 2. POS | POS\_data: paste the new weeks below the last row. Keep Item as text. |
| 3. On hand | OnHand\_data: paste the new weeks below the last row. |
| 4. Close the period | Assumptions, first row: change the last closed period from 2 to 3. The forecast restarts from the new actual stock. |
| 5. Checks | Checks sheet: every line should say OK. |
| 6. Tracking | Series sheet: look at Actual / model. If a row stays more than 3% off for two periods, enter a level adjustment. Compare Tri-Peak on shipments; it has no POS. |
| 7. Promotions | Promos sheet: update dates, depth, tactic and status as accounts confirm. |
| 8. Keep a record | Copy the new Cases and Net\_Sales values next to Locked\_v1 so accuracy can be measured. |
| Sheets |   |
| Summary | Full-year number, range, comparison with FY25 and the draft, by period, customer and item. |
| Cases, Net\_Sales | The forecast by customer, item and period, P1 to P13. |
| Detail | The same as a flat table, with sell-through and retailer stock. |
| Assumptions, Series, Promos, Season | All inputs. |
| Engine | Weekly calculation. No inputs. |
| Catawba | Number of blocks for fall Rolls. |
| Draft\_and\_Bridge | Draft against this forecast, and the bridge from FY25. |
| Accuracy | How past forecasts held up, and where the range comes from. |
| Sensitivity | What moves the number. Open questions. |
| Evidence | Where the estimates come from. |
| Locked\_v1 | This forecast as values. |
| Ship\_FY26, Ship\_FY25, POS\_data, OnHand\_data | Source data. |
| Checks | Reconciliation. |
| Good to know |   |
| Season and rates | The season index, trend, price and promotion figures were estimated outside this workbook and are entered here as inputs. Re-estimate them once a year or if tracking drifts. |
| Bridge and 'why' lines | Draft\_and\_Bridge lines 60 to 67 and the Sensitivity sheet are values from February 27. The rest is live. |
| Range | The 5% range is for a forecast locked at P2. Narrow it as periods close. |

**Sheet: Summary**

| Miss Adeline's frozen bread: FY26 forecast |   |   |   |   |   | Checks: | OK |   |
|---|---|---|---|---|---|---|---|---|
| P1 and P2 actual, P3 to P13 forecast. All figures are live unless marked. |   |   |   |   |   |   |   |   |
|   | This forecast | Low (80% range) | High (80% range) | FY25 actual | vs FY25 | Draft plan | vs draft |   |
| Cases shipped | 886963 | 842615 | 931311 | 1022253 | -0.1323 | 1063109 | -0.1657 |   |
| Net sales | 23,217,734.65 | 22,056,847.92 | 24,378,621.39 | 25,690,608.74 | -0.0963 | 28,042,274.13 | -0.172 |   |
| Moved since the February 27 lock: cases | 0 |   |   |   |   |   |   |   |
| Moved since the February 27 lock: net sales | 0 |   |   |   |   |   |   |   |
| Catawba blocks to sign | 9 | See the Catawba sheet. 11 if Sandra cannot hold early fall output. |   |   |   |   |   |   |
| By period | Status | This forecast, cases | FY25, cases | vs FY25 | Draft, cases | vs draft | Net sales \$ | FY25 net sales \$ |
| P1 | Actual | 75276 | 85504 | -0.1196 | 75276 | 0 | 1,877,018.11 | 2,133,027.66 |
| P2 | Actual | 70353 | 84008 | -0.1625 | 70353 | 0 | 1,754,491.11 | 2,091,881.04 |
| P3 | Forecast | 64076 | 69209 | -0.0742 | 72630 | -0.1178 | 1,602,443.64 | 1,736,900.02 |
| P4 | Forecast | 64019 | 75023 | -0.1467 | 78920 | -0.1888 | 1,627,360.17 | 1,908,157.25 |
| P5 | Forecast | 76113 | 58729 | 0.296 | 61490 | 0.2378 | 1,899,888.31 | 1,471,026.19 |
| P6 | Forecast | 27641 | 57375 | -0.5182 | 60030 | -0.5395 | 735940 | 1,436,560.62 |
| P7 | Forecast | 50525 | 55220 | -0.085 | 57790 | -0.1257 | 1,349,465.27 | 1,382,381.30 |
| P8 | Forecast | 59194 | 60802 | -0.0264 | 66200 | -0.1058 | 1,579,912.66 | 1,510,497.14 |
| P9 | Forecast | 63778 | 77832 | -0.1806 | 84780 | -0.2477 | 1,693,309.40 | 1,927,974.41 |
| P10 | Forecast | 63372 | 76837 | -0.1752 | 83680 | -0.2427 | 1,688,929.88 | 1,910,456.80 |
| P11 | Forecast | 79710 | 101977 | -0.2184 | 111710 | -0.2865 | 2,162,716.21 | 2,588,154.24 |
| P12 | Forecast | 105948 | 123887 | -0.1448 | 135950 | -0.2207 | 2,903,135.66 | 3,181,834.32 |
| P13 | Forecast | 86958 | 95850 | -0.0928 | 104300 | -0.1663 | 2,343,124.08 | 2,411,757.74 |
| Full year |   | 886963 | 1022253 | -0.1323 | 1063109 | -0.1657 | 23,217,734.65 | 25,690,608.74 |
| P5 is high and P6 is low because customers buy ahead of the May 17 price increase. Read the two together. |   |   |   |   |   |   |   |   |
| By customer | This forecast, cases | FY25, cases | Change | % change | This forecast, net sales \$ | FY25 net sales \$ | % change |   |
| Harlow's Supercenters | 410095 | 490614 | -80519 | -0.1641 | 10,601,484.76 | 12,188,025.42 | -0.1302 |   |
| Kessler Foods | 169982 | 211010 | -41028 | -0.1944 | 4,508,180.55 | 5,394,661.63 | -0.1643 |   |
| Piedmont Fresh Markets | 94958 | 103913 | -8955 | -0.0862 | 2,550,678.34 | 2,677,436.58 | -0.0473 |   |
| Penny Row Stores | 141447 | 139769 | 1678 | 0.012 | 3,632,760.98 | 3,414,175.19 | 0.064 |   |
| Tri-Peak Wholesale Grocers | 70481 | 76947 | -6466 | -0.084 | 1,924,630.03 | 2,016,309.92 | -0.0455 |   |
| By item | This forecast, cases | FY25, cases | Change | % change | This forecast, net sales \$ | FY25 net sales \$ | % change |   |
| 10112 Yeast Dinner Rolls 12 ct | 236878 | 283086 | -46208 | -0.1632 | 6,945,954.88 | 7,898,240.62 | -0.1206 |   |
| 10120 Buttermilk Biscuits 10 ct | 421859 | 466827 | -44968 | -0.0963 | 10,065,346.70 | 10,622,327.76 | -0.0524 |   |
| 10208 Garlic Texas Toast 8 ct | 99865 | 131717 | -31852 | -0.2418 | 2,679,414.65 | 3,449,114.32 | -0.2232 |   |
| 10316 Cinnamon Rolls 5 ct | 128361 | 140623 | -12262 | -0.0872 | 3,527,018.41 | 3,720,926.05 | -0.0521 |   |

(1 chart on this sheet)

**Sheet: Cases**

| Cases shipped by customer, item and period |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FY26. Green status = actual. Everything else is forecast from the Engine sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Status | Actual | Actual | Forecast | Forecast | Forecast | Forecast | Forecast | Forecast | Forecast | Forecast | Forecast | Forecast | Forecast |
| Customer | Item | Description | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 | P9 | P10 | P11 | P12 | P13 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 7347 | 6004 | 7556 | 9302 | 6727 | 2398 | 4156 | 5640 | 5752 | 5972 | 9864 | 13681 | 8735 |
| Harlow's Supercenters | 10120 | Buttermilk Biscuits 10 ct | 17051 | 13023 | 12683 | 10084 | 15558 | 6924 | 10512 | 13985 | 16015 | 12491 | 15887 | 18446 | 16658 |
| Harlow's Supercenters | 10208 | Garlic Texas Toast 8 ct | 6664 | 7898 | 5124 | 3450 | 5018 | 2678 | 4965 | 4985 | 4770 | 5032 | 5039 | 5542 | 5877 |
| Harlow's Supercenters | 10316 | Cinnamon Rolls 5 ct | 5329 | 6445 | 3831 | 3335 | 5021 | 1996 | 3966 | 4176 | 4885 | 5480 | 5471 | 9596 | 11071 |
| Harlow's Supercenters total |   |   | 36391 | 33370 | 29194 | 26171 | 32324 | 13996 | 23599 | 28786 | 31422 | 28975 | 36261 | 47265 | 42341 |
| Kessler Foods | 10112 | Yeast Dinner Rolls 12 ct | 3314 | 2261 | 3226 | 5424 | 4268 | 1044 | 2278 | 2231 | 2463 | 2510 | 6242 | 10152 | 3775 |
| Kessler Foods | 10120 | Buttermilk Biscuits 10 ct | 6476 | 6999 | 6611 | 5793 | 7669 | 2548 | 5257 | 4510 | 6559 | 8379 | 5866 | 7236 | 6591 |
| Kessler Foods | 10208 | Garlic Texas Toast 8 ct | 2592 | 2636 | 1019 | 992 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Kessler Foods | 10316 | Cinnamon Rolls 5 ct | 2706 | 2432 | 2470 | 2320 | 3031 | 783 | 1728 | 2128 | 2527 | 2070 | 2350 | 3747 | 4769 |
| Kessler Foods total |   |   | 15088 | 14328 | 13326 | 14529 | 14968 | 4375 | 9263 | 8869 | 11549 | 12959 | 14458 | 21135 | 15135 |
| Piedmont Fresh Markets | 10112 | Yeast Dinner Rolls 12 ct | 1451 | 1110 | 1526 | 2750 | 2050 | 481 | 934 | 1153 | 1220 | 1320 | 2953 | 5496 | 1795 |
| Piedmont Fresh Markets | 10120 | Buttermilk Biscuits 10 ct | 4047 | 3270 | 2854 | 3117 | 4482 | 1260 | 2279 | 2560 | 3253 | 2585 | 3298 | 4280 | 3504 |
| Piedmont Fresh Markets | 10208 | Garlic Texas Toast 8 ct | 1286 | 1414 | 1077 | 1039 | 1361 | 667 | 1271 | 877 | 911 | 929 | 1079 | 1043 | 1121 |
| Piedmont Fresh Markets | 10316 | Cinnamon Rolls 5 ct | 1196 | 1247 | 970 | 1154 | 1704 | 444 | 857 | 840 | 928 | 995 | 1121 | 1866 | 2533 |
| Piedmont Fresh Markets total |   |   | 7980 | 7041 | 6427 | 8060 | 9597 | 2852 | 5341 | 5430 | 6312 | 5829 | 8451 | 12685 | 8953 |
| Penny Row Stores | 10112 | Yeast Dinner Rolls 12 ct | 3133 | 2390 | 2804 | 3370 | 4036 | 1360 | 2598 | 4247 | 3121 | 3207 | 6103 | 7476 | 4597 |
| Penny Row Stores | 10120 | Buttermilk Biscuits 10 ct | 6686 | 7528 | 6849 | 6076 | 8048 | 2509 | 5437 | 7489 | 6829 | 7608 | 8749 | 10008 | 9189 |
| Penny Row Stores total |   |   | 9819 | 9918 | 9653 | 9446 | 12084 | 3869 | 8035 | 11736 | 9950 | 10815 | 14852 | 17484 | 13786 |
| Tri-Peak Wholesale Grocers | 10112 | Yeast Dinner Rolls 12 ct | 1671 | 1565 | 1591 | 1947 | 2172 | 754 | 1274 | 1330 | 1353 | 1393 | 1898 | 2816 | 2111 |
| Tri-Peak Wholesale Grocers | 10120 | Buttermilk Biscuits 10 ct | 2529 | 2370 | 2258 | 2260 | 2888 | 1035 | 1723 | 1738 | 1827 | 1954 | 2240 | 2756 | 2676 |
| Tri-Peak Wholesale Grocers | 10208 | Garlic Texas Toast 8 ct | 1058 | 981 | 944 | 912 | 1208 | 461 | 767 | 770 | 800 | 840 | 867 | 916 | 985 |
| Tri-Peak Wholesale Grocers | 10316 | Cinnamon Rolls 5 ct | 740 | 780 | 683 | 694 | 872 | 299 | 523 | 535 | 565 | 607 | 683 | 891 | 971 |
| Tri-Peak Wholesale Grocers total |   |   | 5998 | 5696 | 5476 | 5813 | 7140 | 2549 | 4287 | 4373 | 4545 | 4794 | 5688 | 7379 | 6743 |
| All customers | 10112 | Yeast Dinner Rolls 12 ct | 16916 | 13330 | 16703 | 22793 | 19253 | 6037 | 11240 | 14601 | 13909 | 14402 | 27060 | 39621 | 21013 |
| All customers | 10120 | Buttermilk Biscuits 10 ct | 36789 | 33190 | 31255 | 27330 | 38645 | 14276 | 25208 | 30282 | 34483 | 33017 | 36040 | 42726 | 38618 |
| All customers | 10208 | Garlic Texas Toast 8 ct | 11600 | 12929 | 8164 | 6393 | 7587 | 3806 | 7003 | 6632 | 6481 | 6801 | 6985 | 7501 | 7983 |
| All customers | 10316 | Cinnamon Rolls 5 ct | 9971 | 10904 | 7954 | 7503 | 10628 | 3522 | 7074 | 7679 | 8905 | 9152 | 9625 | 16100 | 19344 |
| Total Miss Adeline's |   |   | 75276 | 70353 | 64076 | 64019 | 76113 | 27641 | 50525 | 59194 | 63778 | 63372 | 79710 | 105948 | 86958 |

… (more columns in the original file)

**Sheet: Net\_Sales**

| Net sales by customer, item and period (\$) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cases x list price x (1 - off-invoice terms). New list prices from May 17 (first day of P6). Promotion funding is not netted. Closed periods use the same formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Status | Actual | Actual | Forecast | Forecast | Forecast | Forecast | Forecast | Forecast | Forecast | Forecast | Forecast | Forecast | Forecast |
| Customer | Item | Description | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 | P9 | P10 | P11 | P12 | P13 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 201962 | 165044 | 207707 | 255703 | 184919 | 71187.6 | 123376 | 167430 | 170755 | 177286 | 292825 | 406138 | 259309 |
| Harlow's Supercenters | 10120 | Buttermilk Biscuits 10 ct | 382624 | 292236 | 284607 | 226285 | 349122 | 167805 | 254760 | 338929 | 388127 | 302722 | 385025 | 447042 | 403710 |
| Harlow's Supercenters | 10208 | Garlic Texas Toast 8 ct | 171971 | 203816 | 132230 | 89030.7 | 129495 | 72563.9 | 134533 | 135075 | 129249 | 136349 | 136538 | 150168 | 159245 |
| Harlow's Supercenters | 10316 | Cinnamon Rolls 5 ct | 139015 | 168127 | 99937.4 | 86998.5 | 130980 | 55185.3 | 109652 | 115458 | 135060 | 151511 | 151262 | 265310 | 306090 |
| Harlow's Supercenters total |   |   | 895572 | 829223 | 724481 | 658017 | 794515 | 366741 | 622321 | 756893 | 823192 | 767868 | 965650 | 1,268,657.51 | 1,128,354.76 |
| Kessler Foods | 10112 | Yeast Dinner Rolls 12 ct | 93534.3 | 63814.5 | 91050.6 | 153087 | 120460 | 31821.1 | 69433.4 | 68000.9 | 75072.2 | 76504.8 | 190256 | 309433 | 115062 |
| Kessler Foods | 10120 | Buttermilk Biscuits 10 ct | 149207 | 161257 | 152317 | 133471 | 176694 | 63402.4 | 130811 | 112223 | 163209 | 208496 | 145965 | 180055 | 164005 |
| Kessler Foods | 10208 | Garlic Texas Toast 8 ct | 68677.6 | 69843.5 | 26999.4 | 26284 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Kessler Foods | 10316 | Cinnamon Rolls 5 ct | 72477.5 | 65138.7 | 66156.5 | 62138.9 | 81182.3 | 22227.2 | 49053.1 | 60408 | 71734.5 | 58761.5 | 66709.9 | 106367 | 135379 |
| Kessler Foods total |   |   | 383897 | 360054 | 336524 | 374981 | 378336 | 117451 | 249298 | 240632 | 310016 | 343763 | 402931 | 595855 | 414446 |
| Piedmont Fresh Markets | 10112 | Yeast Dinner Rolls 12 ct | 41379.6 | 31655 | 43518.5 | 78424.5 | 58461.9 | 14813.6 | 28764.9 | 35509.5 | 37572.9 | 40652.7 | 90945 | 169263 | 55281.5 |
| Piedmont Fresh Markets | 10120 | Buttermilk Biscuits 10 ct | 94214.2 | 76125.6 | 66441.1 | 72563.8 | 104341 | 31679.4 | 57299.5 | 64364.5 | 81788.2 | 64993.1 | 82919.6 | 107609 | 88099 |
| Piedmont Fresh Markets | 10208 | Garlic Texas Toast 8 ct | 34428.8 | 37855.6 | 28833.4 | 27816.1 | 36436.7 | 18749.8 | 35728.6 | 24653 | 25608.8 | 26114.7 | 30331.3 | 29319.4 | 31512 |
| Piedmont Fresh Markets | 10316 | Cinnamon Rolls 5 ct | 32367.3 | 33747.6 | 26251.1 | 31230.7 | 46115.4 | 12735.2 | 24581.2 | 24093.6 | 26617.7 | 28539.5 | 32153.5 | 53522.3 | 72653.8 |
| Piedmont Fresh Markets total |   |   | 202390 | 179384 | 165044 | 210035 | 245355 | 77978 | 146374 | 148621 | 171588 | 160300 | 236350 | 359714 | 247546 |
| Penny Row Stores | 10112 | Yeast Dinner Rolls 12 ct | 87044.1 | 66401.4 | 77903.5 | 93628.7 | 112132 | 40805.1 | 77949.7 | 127426 | 93641.7 | 96222 | 183113 | 224308 | 137927 |
| Penny Row Stores | 10120 | Buttermilk Biscuits 10 ct | 151638 | 170735 | 155335 | 137804 | 182529 | 61456.4 | 133176 | 183439 | 167272 | 186353 | 214302 | 245140 | 225079 |
| Penny Row Stores total |   |   | 238683 | 237136 | 233239 | 231432 | 294661 | 102262 | 211126 | 310864 | 260914 | 282575 | 397414 | 469448 | 363006 |
| Tri-Peak Wholesale Grocers | 10112 | Yeast Dinner Rolls 12 ct | 48144.9 | 45090.8 | 45839.9 | 56097 | 62579.7 | 23460.7 | 39640.5 | 41382.9 | 42098.6 | 43343.2 | 59056.3 | 87619.8 | 65683.8 |
| Tri-Peak Wholesale Grocers | 10120 | Buttermilk Biscuits 10 ct | 59482.1 | 55742.4 | 53108.2 | 53155.2 | 67925.8 | 26290.7 | 43767 | 44148 | 46408.7 | 49634.7 | 56899.6 | 70006.8 | 67974.7 |
| Tri-Peak Wholesale Grocers | 10208 | Garlic Texas Toast 8 ct | 28616.8 | 26534.1 | 25533.3 | 24667.8 | 32674 | 13092.6 | 21783.1 | 21868.3 | 22720.3 | 23856.3 | 24623.1 | 26014.8 | 27974.4 |
| Tri-Peak Wholesale Grocers | 10316 | Cinnamon Rolls 5 ct | 20233.1 | 21326.8 | 18674.6 | 18975.3 | 23842.2 | 8664.6 | 15155.8 | 15503.6 | 16372.9 | 17590 | 19792.4 | 25819.9 | 28138.2 |
| Tri-Peak Wholesale Grocers total |   |   | 156477 | 148694 | 143156 | 152895 | 187022 | 71508.6 | 120346 | 122903 | 127601 | 134424 | 160371 | 209461 | 189771 |
| All customers | 10112 | Yeast Dinner Rolls 12 ct | 472065 | 372006 | 466019 | 636940 | 538552 | 182088 | 339165 | 439750 | 419141 | 434009 | 816196 | 1,196,761.48 | 633264 |
| All customers | 10120 | Buttermilk Biscuits 10 ct | 837166 | 756096 | 711809 | 623278 | 880611 | 350633 | 619814 | 743104 | 846805 | 812199 | 885110 | 1,049,853.57 | 948868 |
| All customers | 10208 | Garlic Texas Toast 8 ct | 303694 | 338049 | 213596 | 167799 | 198605 | 104406 | 192045 | 181596 | 177578 | 186320 | 191493 | 205502 | 218731 |
| All customers | 10316 | Cinnamon Rolls 5 ct | 264093 | 288341 | 211020 | 199343 | 282120 | 98812.3 | 198442 | 215463 | 249785 | 256402 | 269918 | 451019 | 542261 |
| Total Miss Adeline's |   |   | 1,877,018.11 | 1,754,491.11 | 1,602,443.64 | 1,627,360.17 | 1,899,888.31 | 735940 | 1,349,465.27 | 1,579,912.66 | 1,693,309.40 | 1,688,929.88 | 2,162,716.21 | 2,903,135.66 | 2,343,124.08 |

… (more columns in the original file)

**Sheet: Detail**

| Flat table for loading or pivots |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One row per customer, item and period. |   |   |   |   |   |   |   |   |
| Customer | Item | Description | Period | Status | Cases shipped | Net sales \$ | Sell-through, cases | Retailer stock at period end, cases |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | P1 | Actual | 7347 | 201962 | 7065.33 | 17524.8 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | P2 | Actual | 6004 | 165044 | 7110.83 | 16417.9 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | P3 | Forecast | 7556 | 207707 | 6800.98 | 17172.9 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | P4 | Forecast | 9302 | 255703 | 15166.3 | 11308.7 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | P5 | Forecast | 6727 | 184919 | 6544.08 | 11491.6 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | P6 | Forecast | 2398 | 71187.6 | 6276.52 | 7613.07 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | P7 | Forecast | 4156 | 123376 | 5751.08 | 6017.99 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | P8 | Forecast | 5640 | 167430 | 5759.77 | 5898.21 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | P9 | Forecast | 5752 | 170755 | 5801.84 | 5848.38 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | P10 | Forecast | 5972 | 177286 | 5908.6 | 5911.78 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | P11 | Forecast | 9864 | 292825 | 6023.62 | 9752.16 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | P12 | Forecast | 13681 | 406138 | 14455.5 | 8977.63 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | P13 | Forecast | 8735 | 259309 | 9476.1 | 8236.53 |
| Harlow's Supercenters | 10120 | Buttermilk Biscuits 10 ct | P1 | Actual | 17051 | 382624 | 15093.1 | 28412.5 |
| Harlow's Supercenters | 10120 | Buttermilk Biscuits 10 ct | P2 | Actual | 13023 | 292236 | 15177.1 | 26258.4 |
| Harlow's Supercenters | 10120 | Buttermilk Biscuits 10 ct | P3 | Forecast | 12683 | 284607 | 14742.7 | 24198.7 |
| Harlow's Supercenters | 10120 | Buttermilk Biscuits 10 ct | P4 | Forecast | 10084 | 226285 | 15242.4 | 19040.2 |
| Harlow's Supercenters | 10120 | Buttermilk Biscuits 10 ct | P5 | Forecast | 15558 | 349122 | 14127 | 20471.3 |
| Harlow's Supercenters | 10120 | Buttermilk Biscuits 10 ct | P6 | Forecast | 6924 | 167805 | 14318.2 | 13077 |
| Harlow's Supercenters | 10120 | Buttermilk Biscuits 10 ct | P7 | Forecast | 10512 | 254760 | 11251.4 | 12337.6 |
| Harlow's Supercenters | 10120 | Buttermilk Biscuits 10 ct | P8 | Forecast | 13985 | 338929 | 11188.6 | 15134 |
| Harlow's Supercenters | 10120 | Buttermilk Biscuits 10 ct | P9 | Forecast | 16015 | 388127 | 18268.3 | 12880.7 |
| Harlow's Supercenters | 10120 | Buttermilk Biscuits 10 ct | P10 | Forecast | 12491 | 302722 | 12135.4 | 13236.4 |
| Harlow's Supercenters | 10120 | Buttermilk Biscuits 10 ct | P11 | Forecast | 15887 | 385025 | 12714.4 | 16408.9 |
| Harlow's Supercenters | 10120 | Buttermilk Biscuits 10 ct | P12 | Forecast | 18446 | 447042 | 19195.5 | 15659.4 |
| Harlow's Supercenters | 10120 | Buttermilk Biscuits 10 ct | P13 | Forecast | 16658 | 403710 | 17189.8 | 15127.7 |
| Harlow's Supercenters | 10208 | Garlic Texas Toast 8 ct | P1 | Actual | 6664 | 171971 | 6142.5 | 10626.2 |
| Harlow's Supercenters | 10208 | Garlic Texas Toast 8 ct | P2 | Actual | 7898 | 203816 | 7997.75 | 10526.5 |
| Harlow's Supercenters | 10208 | Garlic Texas Toast 8 ct | P3 | Forecast | 5124 | 132230 | 5691.25 | 9959.25 |
| Harlow's Supercenters | 10208 | Garlic Texas Toast 8 ct | P4 | Forecast | 3450 | 89030.7 | 5614.8 | 7794.45 |
| Harlow's Supercenters | 10208 | Garlic Texas Toast 8 ct | P5 | Forecast | 5018 | 129495 | 5289.83 | 7522.62 |
| Harlow's Supercenters | 10208 | Garlic Texas Toast 8 ct | P6 | Forecast | 2678 | 72563.9 | 5031.56 | 5169.06 |
| Harlow's Supercenters | 10208 | Garlic Texas Toast 8 ct | P7 | Forecast | 4965 | 134533 | 4963.36 | 5170.7 |
| Harlow's Supercenters | 10208 | Garlic Texas Toast 8 ct | P8 | Forecast | 4985 | 135075 | 5222.4 | 4933.3 |
| Harlow's Supercenters | 10208 | Garlic Texas Toast 8 ct | P9 | Forecast | 4770 | 129249 | 4744.82 | 4958.48 |
| Harlow's Supercenters | 10208 | Garlic Texas Toast 8 ct | P10 | Forecast | 5032 | 136349 | 4940.46 | 5050.02 |
| Harlow's Supercenters | 10208 | Garlic Texas Toast 8 ct | P11 | Forecast | 5039 | 136538 | 5067.4 | 5021.62 |
| Harlow's Supercenters | 10208 | Garlic Texas Toast 8 ct | P12 | Forecast | 5542 | 150168 | 5171.9 | 5391.73 |
| Harlow's Supercenters | 10208 | Garlic Texas Toast 8 ct | P13 | Forecast | 5877 | 159245 | 5821.12 | 5447.6 |
| Harlow's Supercenters | 10316 | Cinnamon Rolls 5 ct | P1 | Actual | 5329 | 139015 | 6066.12 | 11175.5 |
| Harlow's Supercenters | 10316 | Cinnamon Rolls 5 ct | P2 | Actual | 6445 | 168127 | 5914.88 | 11705.6 |
| Harlow's Supercenters | 10316 | Cinnamon Rolls 5 ct | P3 | Forecast | 3831 | 99937.4 | 5573.09 | 9963.53 |
| Harlow's Supercenters | 10316 | Cinnamon Rolls 5 ct | P4 | Forecast | 3335 | 86998.5 | 5902.59 | 7395.94 |
| Harlow's Supercenters | 10316 | Cinnamon Rolls 5 ct | P5 | Forecast | 5021 | 130980 | 4948.23 | 7468.71 |
| Harlow's Supercenters | 10316 | Cinnamon Rolls 5 ct | P6 | Forecast | 1996 | 55185.3 | 4690.65 | 4774.06 |
| Harlow's Supercenters | 10316 | Cinnamon Rolls 5 ct | P7 | Forecast | 3966 | 109652 | 4257.41 | 4482.65 |
| Harlow's Supercenters | 10316 | Cinnamon Rolls 5 ct | P8 | Forecast | 4176 | 115458 | 4245.49 | 4413.16 |
| Harlow's Supercenters | 10316 | Cinnamon Rolls 5 ct | P9 | Forecast | 4885 | 135060 | 4383.51 | 4914.65 |
| Harlow's Supercenters | 10316 | Cinnamon Rolls 5 ct | P10 | Forecast | 5480 | 151511 | 5648.34 | 4746.31 |
| Harlow's Supercenters | 10316 | Cinnamon Rolls 5 ct | P11 | Forecast | 5471 | 151262 | 4779.17 | 5438.14 |
| Harlow's Supercenters | 10316 | Cinnamon Rolls 5 ct | P12 | Forecast | 9596 | 265310 | 6108.87 | 8925.27 |
| Harlow's Supercenters | 10316 | Cinnamon Rolls 5 ct | P13 | Forecast | 11071 | 306090 | 13186.2 | 6810.1 |
| Kessler Foods | 10112 | Yeast Dinner Rolls 12 ct | P1 | Actual | 3314 | 93534.3 | 3107.42 | 4472.75 |
| Kessler Foods | 10112 | Yeast Dinner Rolls 12 ct | P2 | Actual | 2261 | 63814.5 | 2952 | 3781.75 |
| Kessler Foods | 10112 | Yeast Dinner Rolls 12 ct | P3 | Forecast | 3226 | 91050.6 | 2908.81 | 4098.94 |
| Kessler Foods | 10112 | Yeast Dinner Rolls 12 ct | P4 | Forecast | 5424 | 153087 | 6500.5 | 3022.44 |
| Kessler Foods | 10112 | Yeast Dinner Rolls 12 ct | P5 | Forecast | 4268 | 120460 | 2753.25 | 4537.19 |

… (179 more rows in the original file)

**Sheet: Assumptions**

| Assumptions |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Yellow cells are inputs. Change one and every sheet recalculates. The notes on the right say where each value came from. |   |   |   |   |   |   |   |   |
| 1. General |   |   |   |   |   |   |   |   |
| Assumption | Value | Source and reason |   |   |   |   |   |   |
| Last closed period (number) | 2 | P1 and P2 are closed. Change to 3 after P3 data is pasted in, and so on. |   |   |   |   |   |   |
| Last closed fiscal week | 8 | Calculated. |   |   |   |   |   |   |
| Week ending, fiscal week 1 of FY26 | 2026-01-03 | Item\_customer\_master, Fiscal calendar. |   |   |   |   |   |   |
| Week ending, last closed week | 2026-02-21 | Calculated. |   |   |   |   |   |   |
| New list prices: first ship date | 2026-05-17 | Notice PN-26-01. Orders through May 16 are invoiced at current prices. |   |   |   |   |   |   |
| Share of the list % increase that reaches the shelf | 1 | In 2024 all four retailers moved shelf prices by the full 7% to 8%. Same assumed for 2026. |   |   |   |   |   |   |
| Saturday before Easter | 2026-04-04 | Easter is April 5, 2026. It was April 20, 2025. |   |   |   |   |   |   |
| Promotion: sales response to the discount itself | 1.95 | Estimated from 164 weeks of POS. Uplift = (1 - discount)^-1.95, before ad or display. See Evidence. |   |   |   |   |   |   |
| Promotion: extra log uplift for a feature ad | 0.21 | Same estimate. About +23%. |   |   |   |   |   |   |
| Promotion: extra log uplift for feature plus display | 0.48 | Same estimate. About +62%. |   |   |   |   |   |   |
| Promotion: log change in the week after an event | -0.066 | Same estimate. About -6%. |   |   |   |   |   |   |
| Retailer stock rule: share set on the next 4 weeks of sales | 0.45 | Fitted to the on-hand file. The rest is set on the last 13 weeks of sales. Fits to within 0.1 week. |   |   |   |   |   |   |
| Part of normal stock held in stores, weeks | 1.4 | On-hand file, all four retailers. |   |   |   |   |   |   |
| Weeks for a retailer to clear a small stock gap | 4 | Judgment. Applies to everyone except where a trim schedule is set in table 2. |   |   |   |   |   |   |
| Pre-increase buying: first fiscal week | 17 | Week ending April 25. The notice allows extra product from April 19. |   |   |   |   |   |   |
| Pre-increase buying: last fiscal week | 20 | Week ending May 16. |   |   |   |   |   |   |
| Weeks to use up the extra stock after the increase | 4 | In 2024 about 3 weeks of extra stock ran off in 8 weeks. Same pace on 1.5 weeks. |   |   |   |   |   |   |
| Range around the full-year total (+/-) | 0.05 | 80% range. From ten years of P2-locked forecasts, FY20 and FY24 left out. See Accuracy. |   |   |   |   |   |   |
| 2. Customers |   |   |   |   |   |   |   |   |
| Customer | Off-invoice terms | Normal stock, weeks | New shelf price: first week ending | Pre-increase extra buying, weeks | Stock trim: first week ending | Stock trim: done by week ending | POS and on-hand feed? | Source and reason |
| Harlow's Supercenters | 0.065 | 4 | 2026-06-20 | 1.5 | 2026-03-21 | 2026-05-16 | Y | Account notes 2/12: trims start week of March 15, done by mid-May, back to the weeks they ran before the small-store rollout (4.0). Shelf price moved 4 weeks after ours in 2024. Extra buying assumed even though freezers are tight; it moves cases from P6 to P5, not the year. |
| Kessler Foods | 0.04 | 3.5 | 2026-06-13 | 1.5 |   |   | Y | Shelf price moved 3 weeks after ours in 2024. No extra buying on Garlic Toast (delisted). |
| Piedmont Fresh Markets | 0.03 | 3 | 2026-06-27 | 1.5 |   |   | Y | Shelf price moved 5 weeks after the first new-price week in 2024. |
| Penny Row Stores | 0.055 | 5 | 2026-07-11 | 1.5 |   |   | Y | Slow on shelf tags. The 2024 price showed up the week ending July 13. |
| Tri-Peak Wholesale Grocers | 0.02 | 3 | 2026-06-27 | 1.5 |   |   | N | No POS or on-hand feed. About three weeks in the warehouse (notes 2/10). Shelf price timing assumed the same as Piedmont. |
| 3. Items |   |   |   |   |   |   |   |   |
| Item | Retail units per case | List \$ per case, current | List \$ per case, from May 17 | List change | Price sensitivity (elasticity) | Underlying trend per year |   | Source and reason |
| 10112  Yeast Dinner Rolls 12 ct | 12 | 29.4 | 31.75 | 0.0799 | -1.16 | -0.009 |   | Price: how unit sales moved when everyday shelf prices rose in June-July 2024, with promotions, season and trend held apart. 95% range -1.07 to -1.26. Trend: same estimate. |
| 10120  Buttermilk Biscuits 10 ct | 8 | 24 | 25.92 | 0.08 | -1.16 | -0.016 |   | As above. |
| 10208  Garlic Texas Toast 8 ct | 12 | 27.6 | 28.98 | 0.05 | -1.16 | -0.029 |   | As above. |
| 10316  Cinnamon Rolls 5 ct | 8 | 27.9 | 29.57 | 0.0599 | -1.16 | -0.014 |   | As above. |
| 4. Penny Row new stores (Rolls and Biscuits) |   |   |   |   |   |   |   |   |
| Set week ending | Stores added | Stores open after | Source and reason |   |   |   |   |   |
| 2026-07-18 | 600 | 600 | Account notes 2/11. Sets run the weeks of July 12, 19 and 26. |   |   |   |   |   |
| 2026-07-25 | 200 | 800 | Account notes 2/11. Sets run the weeks of July 12, 19 and 26. |   |   |   |   |   |
| 2026-08-01 | 200 | 1000 | Account notes 2/11. Sets run the weeks of July 12, 19 and 26. |   |   |   |   |   |
| New-store sales rate as a share of the original 1,948 stores | 0.55 |   | The 400 similar stores added in September 2023 have sold at about 55% of the original stores. The draft uses 100% of the chain average. |   |   |   |   |   |
| Same, as a share of today's chain average | 0.5957 |   | Calculated. Today's average already includes the 400 slower stores. |   |   |   |   |   |
| Opening order, cases per item per store | 1 |   | Account notes 2/11. Treated as shelf stock that stays in place. |   |   |   |   |   |
| 5. Harlow's small-format stores (already in the base rate; used only in the bridge) |   |   |   |   |   |   |   |   |
| Small-format stores added August 2025 | 380 |   | Account notes 2/5. |   |   |   |   |   |
| Stores before the rollout | 1150 |   | POS file. |   |   |   |   |   |
| Small-format sales rate as a share of a supercenter | 0.43 |   | Change in sales per store after August 2025. |   |   |   |   |   |

**Sheet: Series**

| Customer and item set-up |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per customer and item. Base rate and level adjustment drive the forecast. Tracking columns show how the model is running against closed weeks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Customer | Item | Description | Units per case | Stores selling now | Base rate, cases per store per week | Level adjustment | Rate used | Normal stock, weeks | Last selling week ending (if delisted) | Average weekly purchases, 52 weeks to Feb 21, 2026 | Extra buying allowed, weeks | Extra buying, cases | Stock on hand at last close | Normal stock at last close | Stock gap (+ = too much) |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 12 | 1530 | 1.2112 | 0 | 1.2112 | 4 |   | 2362.12 | 1.5 | 3543.17 | 16417.9 | 9371.37 | 7046.55 |
| Harlow's Supercenters | 10120 | Buttermilk Biscuits 10 ct | 8 | 1530 | 2.364 | 0 | 2.364 | 4 |   | 3938.98 | 1.5 | 5908.47 | 26258.4 | 16363.4 | 9894.99 |
| Harlow's Supercenters | 10208 | Garlic Texas Toast 8 ct | 12 | 1530 | 0.8984 | 0 | 0.8984 | 4 |   | 1462.65 | 1.5 | 2193.98 | 10526.5 | 6269.8 | 4256.7 |
| Harlow's Supercenters | 10316 | Cinnamon Rolls 5 ct | 8 | 1530 | 0.9031 | 0 | 0.9031 | 4 |   | 1556.63 | 1.5 | 2334.95 | 11705.6 | 7299.73 | 4405.9 |
| Kessler Foods | 10112 | Yeast Dinner Rolls 12 ct | 12 | 640 | 1.2384 | 0 | 1.2384 | 3.5 |   | 1063.85 | 1.5 | 1595.77 | 3781.75 | 3760.57 | 21.182 |
| Kessler Foods | 10120 | Buttermilk Biscuits 10 ct | 8 | 640 | 2.322 | 0 | 2.322 | 3.5 |   | 1664.12 | 1.5 | 2496.17 | 6543.75 | 6359.32 | 184.433 |
| Kessler Foods | 10208 | Garlic Texas Toast 8 ct | 12 | 640 | 0.7657 | 0 | 0.7657 | 3.5 | 2026-04-18 | 572.442 | 0 | 0 | 2020.33 | 2013.8 | 6.5296 |
| Kessler Foods | 10316 | Cinnamon Rolls 5 ct | 8 | 640 | 0.9324 | 0 | 0.9324 | 3.5 |   | 670.731 | 1.5 | 1006.1 | 2794.38 | 2920.33 | -125.955 |
| Piedmont Fresh Markets | 10112 | Yeast Dinner Rolls 12 ct | 12 | 208 | 1.8108 | 0 | 1.8108 | 3 |   | 501.269 | 1.5 | 751.904 | 1549.5 | 1569.7 | -20.1984 |
| Piedmont Fresh Markets | 10120 | Buttermilk Biscuits 10 ct | 8 | 208 | 3.6336 | 0 | 3.6336 | 3 |   | 836.962 | 1.5 | 1255.44 | 2776 | 2776.77 | -0.7731 |
| Piedmont Fresh Markets | 10208 | Garlic Texas Toast 8 ct | 12 | 208 | 1.264 | 0 | 1.264 | 3 |   | 285.442 | 1.5 | 428.163 | 887.5 | 888.597 | -1.0968 |
| Piedmont Fresh Markets | 10316 | Cinnamon Rolls 5 ct | 8 | 208 | 1.3899 | 0 | 1.3899 | 3 |   | 324.365 | 1.5 | 486.548 | 1218.12 | 1143.79 | 74.3333 |
| Penny Row Stores | 10112 | Yeast Dinner Rolls 12 ct | 12 | 2348 | 0.3416 | 0 | 0.3416 | 5 |   | 856.615 | 1.5 | 1284.92 | 4516.75 | 4566.31 | -49.5569 |
| Penny Row Stores | 10120 | Buttermilk Biscuits 10 ct | 8 | 2348 | 0.6839 | 0 | 0.6839 | 5 |   | 1665.12 | 1.5 | 2497.67 | 9658.62 | 9505.05 | 153.571 |
| Tri-Peak Wholesale Grocers | 10112 | Yeast Dinner Rolls 12 ct | 12 | 1 | 434.771 | 0 | 434.771 | 3 |   | 447.269 | 1.5 | 670.904 | 1441.89 | 1441.89 | 0 |
| Tri-Peak Wholesale Grocers | 10120 | Buttermilk Biscuits 10 ct | 8 | 1 | 571.332 | 0 | 571.332 | 3 |   | 578.327 | 1.5 | 867.49 | 1907.75 | 1907.75 | 0 |
| Tri-Peak Wholesale Grocers | 10208 | Garlic Texas Toast 8 ct | 12 | 1 | 230.918 | 0 | 230.918 | 3 |   | 233.846 | 1.5 | 350.769 | 745.076 | 745.076 | 0 |
| Tri-Peak Wholesale Grocers | 10316 | Cinnamon Rolls 5 ct | 8 | 1 | 176.3 | 0 | 176.3 | 3 |   | 178.692 | 1.5 | 268.038 | 605.863 | 605.863 | 0 |
| Harlow's store count includes the 380 small-format stores, so its base rate is a blended rate. Tri-Peak has no store count; its rate is total cases per week. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Base rates are set so the model matches actual sell-through over the 52 weeks to February 21, 2026 (Tri-Peak: actual shipments). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Use Level adjustment when Actual / model stays more than 3% off for two periods. Example: 103% for two periods, enter 3%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Promos**

| FY26 promotion calendar |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trade calendar as updated February 20, 2026. Change the yellow cells. "First week ending, used" drives the forecast. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Retailer | Event | Item | Description | First week ending, calendar | First week ending, used | Weeks | Last week ending | Discount off shelf | Tactic | Status | Include? (Y/N) | Log uplift | Uplift multiple | Extra cases sold | Note |
| Harlow's Supercenters | Big Game Rollback | 10208 | Garlic Texas Toast 8 ct | 2026-01-31 | 2026-01-31 | 2 | 2026-02-07 | 0.15 | Feature | Run | Y | 0.5269 | 1.6937 | 2111.93 |   |
| Harlow's Supercenters | Easter Table | 10112 | Yeast Dinner Rolls 12 ct | 2026-03-28 | 2026-03-28 | 2 | 2026-04-04 | 0.12 | Feature+Display | Confirmed | Y | 0.7293 | 2.0736 | 6181.07 |   |
| Harlow's Supercenters | Summer Breakfast Rollback | 10120 | Buttermilk Biscuits 10 ct | 2026-05-16 | 2026-05-16 | 3 | 2026-05-30 | 0.12 | TPR | Confirmed | Y | 0.2493 | 1.2831 | 2704.71 |   |
| Harlow's Supercenters | Grill Season Rollback | 10208 | Garlic Texas Toast 8 ct | 2026-07-11 | 2026-07-11 | 3 | 2026-07-25 | 0.12 | TPR | Confirmed | Y | 0.2493 | 1.2831 | 981.017 |   |
| Harlow's Supercenters | Back to Routine | 10120 | Buttermilk Biscuits 10 ct | 2026-08-22 | 2026-08-22 | 2 | 2026-08-29 | 0.15 | Feature+Display | Confirmed | Y | 0.7969 | 2.2187 | 6943.22 |   |
| Harlow's Supercenters | Fall Rollback | 10316 | Cinnamon Rolls 5 ct | 2026-09-19 | 2026-09-19 | 3 | 2026-10-03 | 0.12 | TPR | Confirmed | Y | 0.2493 | 1.2831 | 989.873 |   |
| Harlow's Supercenters | Thanksgiving Rollback | 10112 | Yeast Dinner Rolls 12 ct | 2026-11-21 | 2026-11-21 | 2 | 2026-11-28 | 0.12 | TPR | Confirmed | Y | 0.2493 | 1.2831 | 2412.59 | FY25 had a three-week endcap at 15% off. Harlow's gives that space to its own label this year. |
| Harlow's Supercenters | Thanksgiving Rollback | 10120 | Buttermilk Biscuits 10 ct | 2026-11-21 | 2026-11-21 | 2 | 2026-11-28 | 0.12 | TPR | Confirmed | Y | 0.2493 | 1.2831 | 2705.22 |   |
| Harlow's Supercenters | Christmas Morning | 10316 | Cinnamon Rolls 5 ct | 2026-12-12 | 2026-12-12 | 2 | 2026-12-19 | 0.15 | Feature+Display | Confirmed | Y | 0.7969 | 2.2187 | 5311.55 |   |
| Kessler Foods | Big Game Ad | 10208 | Garlic Texas Toast 8 ct | 2026-01-24 | 2026-01-24 | 2 | 2026-01-31 | 0.2 | Feature | Run | Y | 0.6451 | 1.9062 | 985.24 |   |
| Kessler Foods | Frozen Food Month | 10120 | Buttermilk Biscuits 10 ct | 2026-02-28 | 2026-02-28 | 1 | 2026-02-28 | 0.2 | Feature | Submitted | Y | 0.6451 | 1.9062 | 1389.91 | Submitted, not signed by Kessler. |
| Kessler Foods | Frozen Food Month | 10316 | Cinnamon Rolls 5 ct | 2026-03-07 | 2026-03-07 | 1 | 2026-03-07 | 0.2 | Feature | Submitted | Y | 0.6451 | 1.9062 | 550.461 | Submitted, not signed by Kessler. |
| Kessler Foods | Easter Feature | 10112 | Yeast Dinner Rolls 12 ct | 2026-04-11 | 2026-04-11 | 2 | 2026-04-18 | 0.25 | Feature+Display | Submitted | Y | 1.041 | 2.832 | 2612.16 | WRONG DATES. Easter is April 5. These weeks fall after it. If Kessler agrees to move, enter March 28, 2026 in column F (+1,900 cases for the year). Ad desk closes March 6. |
| Kessler Foods | Summer Breakfast | 10120 | Buttermilk Biscuits 10 ct | 2026-06-20 | 2026-06-20 | 2 | 2026-06-27 | 0.2 | TPR | Submitted | Y | 0.4351 | 1.5452 | 1265.53 | Submitted, not signed by Kessler. |
| Kessler Foods | July 4th | 10112 | Yeast Dinner Rolls 12 ct | 2026-07-04 | 2026-07-04 | 1 | 2026-07-04 | 0.2 | TPR | Submitted | Y | 0.4351 | 1.5452 | 335.383 | Submitted, not signed by Kessler. |
| Kessler Foods | Back to School | 10316 | Cinnamon Rolls 5 ct | 2026-08-15 | 2026-08-15 | 2 | 2026-08-22 | 0.2 | Feature | Submitted | Y | 0.6451 | 1.9062 | 842.559 | Submitted, not signed by Kessler. |
| Kessler Foods | Biscuit Month | 10120 | Buttermilk Biscuits 10 ct | 2026-09-26 | 2026-09-26 | 2 | 2026-10-03 | 0.25 | Feature+Display | Submitted | Y | 1.041 | 2.832 | 4583.36 | Submitted, not signed by Kessler. |
| Kessler Foods | Thanksgiving Feature | 10112 | Yeast Dinner Rolls 12 ct | 2026-11-21 | 2026-11-21 | 2 | 2026-11-28 | 0.25 | Feature+Display | Submitted | Y | 1.041 | 2.832 | 6677.59 | Submitted, not signed by Kessler. |
| Kessler Foods | Christmas Morning | 10316 | Cinnamon Rolls 5 ct | 2026-12-19 | 2026-12-19 | 1 | 2026-12-19 | 0.25 | Feature+Display | Submitted | Y | 1.041 | 2.832 | 2069.81 | Submitted, not signed by Kessler. |
| Piedmont Fresh Markets | New Year Breakfast | 10120 | Buttermilk Biscuits 10 ct | 2026-01-10 | 2026-01-10 | 1 | 2026-01-10 | 0.2 | Feature | Run | Y | 0.6451 | 1.9062 | 738.063 |   |
| Piedmont Fresh Markets | Big Game Circular | 10208 | Garlic Texas Toast 8 ct | 2026-01-31 | 2026-01-31 | 1 | 2026-01-31 | 0.25 | Feature | Run | Y | 0.771 | 2.1619 | 336.792 |   |
| Piedmont Fresh Markets | Easter Circular | 10112 | Yeast Dinner Rolls 12 ct | 2026-03-28 | 2026-03-28 | 2 | 2026-04-04 | 0.25 | Feature | Confirmed | Y | 0.771 | 2.1619 | 1359.64 |   |
| Piedmont Fresh Markets | Spring Savings | 10120 | Buttermilk Biscuits 10 ct | 2026-05-02 | 2026-05-02 | 2 | 2026-05-09 | 0.2 | TPR | Confirmed | Y | 0.4351 | 1.5452 | 752.279 |   |
| Piedmont Fresh Markets | Mother's Day | 10316 | Cinnamon Rolls 5 ct | 2026-05-09 | 2026-05-09 | 1 | 2026-05-09 | 0.25 | Feature | Confirmed | Y | 0.771 | 2.1619 | 298.377 |   |
| Piedmont Fresh Markets | Cookout Circular | 10208 | Garlic Texas Toast 8 ct | 2026-06-27 | 2026-06-27 | 2 | 2026-07-04 | 0.25 | Feature | Confirmed | Y | 0.771 | 2.1619 | 517.798 |   |
| Piedmont Fresh Markets | Back to School | 10120 | Buttermilk Biscuits 10 ct | 2026-08-15 | 2026-08-15 | 1 | 2026-08-15 | 0.25 | Feature+Display | Confirmed | Y | 1.041 | 2.832 | 1090.51 |   |
| Piedmont Fresh Markets | Sunday Supper | 10112 | Yeast Dinner Rolls 12 ct | 2026-09-12 | 2026-09-12 | 1 | 2026-09-12 | 0.2 | TPR | Confirmed | Y | 0.4351 | 1.5452 | 162.166 |   |
| Piedmont Fresh Markets | Pasta Night | 10208 | Garlic Texas Toast 8 ct | 2026-10-17 | 2026-10-17 | 1 | 2026-10-17 | 0.2 | TPR | Confirmed | Y | 0.4351 | 1.5452 | 129.947 |   |
| Piedmont Fresh Markets | Thanksgiving Circular | 10112 | Yeast Dinner Rolls 12 ct | 2026-11-21 | 2026-11-21 | 2 | 2026-11-28 | 0.3 | Feature+Display | Confirmed | Y | 1.1755 | 3.2398 | 3879.67 |   |
| Piedmont Fresh Markets | Thanksgiving Circular | 10120 | Buttermilk Biscuits 10 ct | 2026-11-28 | 2026-11-28 | 1 | 2026-11-28 | 0.2 | Feature | Confirmed | Y | 0.6451 | 1.9062 | 991.815 |   |
| Piedmont Fresh Markets | Christmas Circular | 10316 | Cinnamon Rolls 5 ct | 2026-12-19 | 2026-12-19 | 2 | 2026-12-26 | 0.25 | Feature | Confirmed | Y | 0.771 | 2.1619 | 1199.91 |   |
| Penny Row Stores | Penny Pincher | 10120 | Buttermilk Biscuits 10 ct | 2026-03-07 | 2026-03-07 | 2 | 2026-03-14 | 0.15 | TPR | Confirmed | Y | 0.3169 | 1.3729 | 1215.77 |   |
| Penny Row Stores | Penny Pincher | 10120 | Buttermilk Biscuits 10 ct | 2026-10-03 | 2026-10-03 | 2 | 2026-10-10 | 0.15 | TPR | Confirmed | Y | 0.3169 | 1.3729 | 1018.17 |   |
| Penny Row Stores | Holiday Table | 10112 | Yeast Dinner Rolls 12 ct | 2026-11-21 | 2026-11-21 | 2 | 2026-11-28 | 0.15 | TPR | Confirmed | Y | 0.3169 | 1.3729 | 1375.34 |   |
|   |   |   |   |   |   |   |   |   |   |   |   | 0 | 1 |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   | 0 | 1 |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   | 0 | 1 |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   | 0 | 1 |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   | 0 | 1 |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   | 0 | 1 |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   | 0 | 1 |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   | 0 | 1 |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   | 0 | 1 |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   | 0 | 1 |   |   |
| Rows 39 to 48 are spare for new events. Do not overlap two events for the same retailer and item in one week. "Extra cases sold" is sell-through, not shipments. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Season**

| Season index by fiscal week |   |   |   |   |   |
|---|---|---|---|---|---|
| 1.00 = average week. Estimated from three years of POS with promotions, price and store counts taken out. Easter is handled separately because it moves. |   |   |   |   |   |
| Fiscal week | Period | 10112 Yeast Dinner Rolls 12 ct | 10120 Buttermilk Biscuits 10 ct | 10208 Garlic Texas Toast 8 ct | 10316 Cinnamon Rolls 5 ct |
| 1 | P1 | 0.9616 | 1.0785 | 1.0968 | 1.0693 |
| 2 | P1 | 0.9752 | 1.0756 | 1.097 | 1.0826 |
| 3 | P1 | 0.9581 | 1.0773 | 1.1149 | 1.0835 |
| 4 | P1 | 0.9572 | 1.061 | 1.1134 | 1.0879 |
| 5 | P2 | 0.9487 | 1.0593 | 1.1007 | 1.0808 |
| 6 | P2 | 0.9428 | 1.0539 | 1.1111 | 1.0719 |
| 7 | P2 | 0.9269 | 1.0445 | 1.0807 | 1.059 |
| 8 | P2 | 0.933 | 1.0546 | 1.0684 | 1.0462 |
| 9 | P3 | 0.9255 | 1.0324 | 1.041 | 1.0431 |
| 10 | P3 | 0.9144 | 1.0234 | 1.052 | 1.0185 |
| 11 | P3 | 0.9109 | 1.0086 | 1.0238 | 0.997 |
| 12 | P3 | 0.9208 | 1.0148 | 1.0294 | 0.9776 |
| 13 | P4 | 0.9106 | 1.0127 | 1.0438 | 0.9876 |
| 14 | P4 | 0.8979 | 0.9869 | 1.0155 | 0.9718 |
| 15 | P4 | 0.9013 | 0.9568 | 1.0052 | 0.9507 |
| 16 | P4 | 0.9048 | 0.9587 | 1.0098 | 0.9433 |
| 17 | P5 | 0.9039 | 0.9517 | 0.9741 | 0.9106 |
| 18 | P5 | 0.8771 | 0.9206 | 0.9569 | 0.8979 |
| 19 | P5 | 0.8711 | 0.9111 | 0.9748 | 0.8909 |
| 20 | P5 | 0.8857 | 0.8847 | 0.9652 | 0.892 |
| 21 | P6 | 0.8648 | 0.8898 | 0.9341 | 0.8788 |
| 22 | P6 | 0.8516 | 0.8776 | 0.9336 | 0.8635 |
| 23 | P6 | 0.8476 | 0.894 | 0.9197 | 0.8408 |
| 24 | P6 | 0.8315 | 0.8716 | 0.9028 | 0.825 |
| 25 | P7 | 0.8429 | 0.8665 | 0.9111 | 0.8281 |
| 26 | P7 | 0.8528 | 0.8507 | 0.9075 | 0.8232 |
| 27 | P7 | 0.8514 | 0.8472 | 0.9049 | 0.8343 |
| 28 | P7 | 0.8568 | 0.8563 | 0.8865 | 0.8271 |
| 29 | P8 | 0.8601 | 0.8479 | 0.9009 | 0.8156 |
| 30 | P8 | 0.853 | 0.8516 | 0.9119 | 0.8269 |
| 31 | P8 | 0.8383 | 0.8536 | 0.8916 | 0.8232 |
| 32 | P8 | 0.86 | 0.8527 | 0.9104 | 0.8413 |
| 33 | P9 | 0.8472 | 0.8678 | 0.9225 | 0.832 |
| 34 | P9 | 0.8556 | 0.8602 | 0.9241 | 0.8463 |
| 35 | P9 | 0.8675 | 0.8762 | 0.9234 | 0.8522 |
| 36 | P9 | 0.8684 | 0.9052 | 0.9373 | 0.8877 |
| 37 | P10 | 0.8678 | 0.9152 | 0.947 | 0.9066 |
| 38 | P10 | 0.8746 | 0.9292 | 0.9646 | 0.8933 |
| 39 | P10 | 0.8777 | 0.9214 | 0.9783 | 0.9226 |
| 40 | P10 | 0.8843 | 0.9373 | 0.9789 | 0.914 |
| 41 | P11 | 0.8835 | 0.9406 | 0.9599 | 0.9081 |
| 42 | P11 | 0.8822 | 0.9687 | 0.9778 | 0.9253 |
| 43 | P11 | 0.8966 | 0.974 | 1.0142 | 0.9614 |
| 44 | P11 | 0.9128 | 1.0013 | 1.0252 | 0.998 |
| 45 | P12 | 0.9229 | 0.989 | 1.0142 | 1.0007 |
| 46 | P12 | 1.1678 | 1.1316 | 1.0199 | 1.0798 |
| 47 | P12 | 2.0058 | 1.3212 | 1.0426 | 1.2415 |
| 48 | P12 | 3.0567 | 1.6029 | 0.9914 | 1.4572 |
| 49 | P13 | 0.9074 | 1.0403 | 1.0845 | 1.0528 |
| 50 | P13 | 1.2276 | 1.1963 | 1.1405 | 1.3643 |
| 51 | P13 | 1.844 | 1.5675 | 1.18 | 2.0491 |
| 52 | P13 | 1.7112 | 1.5275 | 1.1841 | 1.8172 |
| Easter multipliers (on top of the index) |   | 10112 | 10120 | 10208 | 10316 |
| Week before Easter week |   | 1.353 | 1.1028 | 0.9931 | 1.1021 |
| Easter week (ends Saturday before Easter) |   | 2.0914 | 1.2206 | 1.0253 | 1.3197 |
| Week after |   | 0.9947 | 0.985 | 1.0068 | 1.0152 |

**Sheet: Engine**

| Weekly engine |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No inputs here. Shipments = what shoppers buy + change in retailer stock. Weeks -11 to 0 are FY25 history used for averages. Filter on column A or B. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Customer | Item | Description | Fiscal week | Week ending | Period | Closed? (1 = actual) | Stores | Rate, cases per store | Season index | Trend index | Shelf price effect | Promo log uplift | Post-promo log dip | Promo factor | Sell-through, model, current stores |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | -11 | 2025-10-11 | FY25 | 1 | 1530 | 1.2112 | 0.8835 | 1.0033 | 1 | 0 | 0 | 1 | 1642.62 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | -10 | 2025-10-18 | FY25 | 1 | 1530 | 1.2112 | 0.8822 | 1.0031 | 1 | 0 | 0 | 1 | 1639.92 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | -9 | 2025-10-25 | FY25 | 1 | 1530 | 1.2112 | 0.8966 | 1.0029 | 1 | 0 | 0 | 1 | 1666.4 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | -8 | 2025-11-01 | FY25 | 1 | 1530 | 1.2112 | 0.9128 | 1.0028 | 1 | 0 | 0 | 1 | 1696.22 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | -7 | 2025-11-08 | FY25 | 1 | 1530 | 1.2112 | 0.9229 | 1.0026 | 1 | 0 | 0 | 1 | 1714.69 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | -6 | 2025-11-15 | FY25 | 1 | 1530 | 1.2112 | 1.1678 | 1.0024 | 1 | 0 | 0 | 1 | 2169.32 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | -5 | 2025-11-22 | FY25 | 1 | 1530 | 1.2112 | 2.0058 | 1.0023 | 1 | 0 | 0 | 1 | 3725.36 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | -4 | 2025-11-29 | FY25 | 1 | 1530 | 1.2112 | 3.0567 | 1.0021 | 1 | 0 | 0 | 1 | 5676.21 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | -3 | 2025-12-06 | FY25 | 1 | 1530 | 1.2112 | 0.9074 | 1.0019 | 1 | 0 | 0 | 1 | 1684.73 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | -2 | 2025-12-13 | FY25 | 1 | 1530 | 1.2112 | 1.2276 | 1.0017 | 1 | 0 | 0 | 1 | 2278.83 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | -1 | 2025-12-20 | FY25 | 1 | 1530 | 1.2112 | 1.844 | 1.0016 | 1 | 0 | 0 | 1 | 3422.48 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 0 | 2025-12-27 | FY25 | 1 | 1530 | 1.2112 | 1.7112 | 1.0014 | 1 | 0 | 0 | 1 | 3175.45 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 1 | 2026-01-03 | P1 | 1 | 1530 | 1.2112 | 0.9616 | 1.0012 | 1 | 0 | 0 | 1 | 1784.12 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 2 | 2026-01-10 | P1 | 1 | 1530 | 1.2112 | 0.9752 | 1.001 | 1 | 0 | 0 | 1 | 1809.04 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 3 | 2026-01-17 | P1 | 1 | 1530 | 1.2112 | 0.9581 | 1.0009 | 1 | 0 | 0 | 1 | 1777.01 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 4 | 2026-01-24 | P1 | 1 | 1530 | 1.2112 | 0.9572 | 1.0007 | 1 | 0 | 0 | 1 | 1775.04 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 5 | 2026-01-31 | P2 | 1 | 1530 | 1.2112 | 0.9487 | 1.0005 | 1 | 0 | 0 | 1 | 1758.97 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 6 | 2026-02-07 | P2 | 1 | 1530 | 1.2112 | 0.9428 | 1.0003 | 1 | 0 | 0 | 1 | 1747.73 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 7 | 2026-02-14 | P2 | 1 | 1530 | 1.2112 | 0.9269 | 1.0002 | 1 | 0 | 0 | 1 | 1717.95 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 8 | 2026-02-21 | P2 | 1 | 1530 | 1.2112 | 0.933 | 1 | 1 | 0 | 0 | 1 | 1728.96 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 9 | 2026-02-28 | P3 | 0 | 1530 | 1.2112 | 0.9255 | 0.9998 | 1 | 0 | 0 | 1 | 1714.77 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 10 | 2026-03-07 | P3 | 0 | 1530 | 1.2112 | 0.9144 | 0.9997 | 1 | 0 | 0 | 1 | 1693.91 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 11 | 2026-03-14 | P3 | 0 | 1530 | 1.2112 | 0.9109 | 0.9995 | 1 | 0 | 0 | 1 | 1687.13 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 12 | 2026-03-21 | P3 | 0 | 1530 | 1.2112 | 0.9208 | 0.9993 | 1 | 0 | 0 | 1 | 1705.17 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 13 | 2026-03-28 | P4 | 0 | 1530 | 1.2112 | 1.232 | 0.9991 | 1 | 0.7293 | 0 | 2.0736 | 4730.13 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 14 | 2026-04-04 | P4 | 0 | 1530 | 1.2112 | 1.8779 | 0.999 | 1 | 0.7293 | 0 | 2.0736 | 7208.38 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 15 | 2026-04-11 | P4 | 0 | 1530 | 1.2112 | 0.8965 | 0.9988 | 1 | 0 | -0.066 | 0.9361 | 1553.37 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 16 | 2026-04-18 | P4 | 0 | 1530 | 1.2112 | 0.9048 | 0.9986 | 1 | 0 | 0 | 1 | 1674.38 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 17 | 2026-04-25 | P5 | 0 | 1530 | 1.2112 | 0.9039 | 0.9984 | 1 | 0 | 0 | 1 | 1672.43 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 18 | 2026-05-02 | P5 | 0 | 1530 | 1.2112 | 0.8771 | 0.9983 | 1 | 0 | 0 | 1 | 1622.56 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 19 | 2026-05-09 | P5 | 0 | 1530 | 1.2112 | 0.8711 | 0.9981 | 1 | 0 | 0 | 1 | 1611.18 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 20 | 2026-05-16 | P5 | 0 | 1530 | 1.2112 | 0.8857 | 0.9979 | 1 | 0 | 0 | 1 | 1637.9 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 21 | 2026-05-23 | P6 | 0 | 1530 | 1.2112 | 0.8648 | 0.9978 | 1 | 0 | 0 | 1 | 1598.98 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 22 | 2026-05-30 | P6 | 0 | 1530 | 1.2112 | 0.8516 | 0.9976 | 1 | 0 | 0 | 1 | 1574.3 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 23 | 2026-06-06 | P6 | 0 | 1530 | 1.2112 | 0.8476 | 0.9974 | 1 | 0 | 0 | 1 | 1566.63 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 24 | 2026-06-13 | P6 | 0 | 1530 | 1.2112 | 0.8315 | 0.9972 | 1 | 0 | 0 | 1 | 1536.61 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 25 | 2026-06-20 | P7 | 0 | 1530 | 1.2112 | 0.8429 | 0.9971 | 0.9147 | 0 | 0 | 1 | 1424.5 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 26 | 2026-06-27 | P7 | 0 | 1530 | 1.2112 | 0.8528 | 0.9969 | 0.9147 | 0 | 0 | 1 | 1440.98 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 27 | 2026-07-04 | P7 | 0 | 1530 | 1.2112 | 0.8514 | 0.9967 | 0.9147 | 0 | 0 | 1 | 1438.37 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 28 | 2026-07-11 | P7 | 0 | 1530 | 1.2112 | 0.8568 | 0.9965 | 0.9147 | 0 | 0 | 1 | 1447.24 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 29 | 2026-07-18 | P8 | 0 | 1530 | 1.2112 | 0.8601 | 0.9964 | 0.9147 | 0 | 0 | 1 | 1452.56 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 30 | 2026-07-25 | P8 | 0 | 1530 | 1.2112 | 0.853 | 0.9962 | 0.9147 | 0 | 0 | 1 | 1440.32 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 31 | 2026-08-01 | P8 | 0 | 1530 | 1.2112 | 0.8383 | 0.996 | 0.9147 | 0 | 0 | 1 | 1415.25 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 32 | 2026-08-08 | P8 | 0 | 1530 | 1.2112 | 0.86 | 0.9959 | 0.9147 | 0 | 0 | 1 | 1451.64 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 33 | 2026-08-15 | P9 | 0 | 1530 | 1.2112 | 0.8472 | 0.9957 | 0.9147 | 0 | 0 | 1 | 1429.78 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 34 | 2026-08-22 | P9 | 0 | 1530 | 1.2112 | 0.8556 | 0.9955 | 0.9147 | 0 | 0 | 1 | 1443.71 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 35 | 2026-08-29 | P9 | 0 | 1530 | 1.2112 | 0.8675 | 0.9953 | 0.9147 | 0 | 0 | 1 | 1463.54 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 36 | 2026-09-05 | P9 | 0 | 1530 | 1.2112 | 0.8684 | 0.9952 | 0.9147 | 0 | 0 | 1 | 1464.8 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 37 | 2026-09-12 | P10 | 0 | 1530 | 1.2112 | 0.8678 | 0.995 | 0.9147 | 0 | 0 | 1 | 1463.54 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 38 | 2026-09-19 | P10 | 0 | 1530 | 1.2112 | 0.8746 | 0.9948 | 0.9147 | 0 | 0 | 1 | 1474.75 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 39 | 2026-09-26 | P10 | 0 | 1530 | 1.2112 | 0.8777 | 0.9946 | 0.9147 | 0 | 0 | 1 | 1479.72 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 40 | 2026-10-03 | P10 | 0 | 1530 | 1.2112 | 0.8843 | 0.9945 | 0.9147 | 0 | 0 | 1 | 1490.59 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 41 | 2026-10-10 | P11 | 0 | 1530 | 1.2112 | 0.8835 | 0.9943 | 0.9147 | 0 | 0 | 1 | 1488.98 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 42 | 2026-10-17 | P11 | 0 | 1530 | 1.2112 | 0.8822 | 0.9941 | 0.9147 | 0 | 0 | 1 | 1486.54 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 43 | 2026-10-24 | P11 | 0 | 1530 | 1.2112 | 0.8966 | 0.994 | 0.9147 | 0 | 0 | 1 | 1510.54 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 44 | 2026-10-31 | P11 | 0 | 1530 | 1.2112 | 0.9128 | 0.9938 | 0.9147 | 0 | 0 | 1 | 1537.57 |
| Harlow's Supercenters | 10112 | Yeast Dinner Rolls 12 ct | 45 | 2026-11-07 | P12 | 0 | 1530 | 1.2112 | 0.9229 | 0.9936 | 0.9147 | 0 | 0 | 1 | 1554.31 |

… (1,167 more rows and more columns in the original file)

**Sheet: Catawba**

| Dinner Rolls P10 to P12: how many Catawba blocks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Compares the cost of signing for too much (\$1.85 a case) with the cost of being short (lost margin plus the customer charge). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Inputs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Swannanoa, good cases a week | 4900 | S. Thompson email, February 23 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Weeks, P10 to P12 | 12 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Late-summer build carried into P10 | 6000 | "All the freezer space I have" |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Our own supply if every case can be used | 64800 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block size, cases | 2500 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Most blocks offered | 14 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Catawba price, \$ a case delivered | 23.1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Charge on committed cases not taken, \$ | 1.85 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Customer charge when we ship short, \$ a case | 1.1 | From 2024 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Net price of a case of Rolls, \$ | 30.1785 | New list less off-invoice terms, forecast mix. Promotion funding not deducted. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cost of one case short, \$ | 8.1785 | Margin lost plus charge. The order does not come back. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cost of one case too many, \$ | 1.85 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cover this share of likely outcomes | 0.8155 | Short cost / (short cost + over cost) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Our Rolls forecast, P10 to P12, cases | 81083 | Engine |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Draft plan, same periods | 117360 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Forecast by week |   |   |   | P10 wk 1 | P10 wk 2 | P10 wk 3 | P10 wk 4 | P11 wk 1 | P11 wk 2 | P11 wk 3 | P11 wk 4 | P12 wk 1 | P12 wk 2 | P12 wk 3 | P12 wk 4 |
| Week ending |   |   |   | 2026-09-12 | 2026-09-19 | 2026-09-26 | 2026-10-03 | 2026-10-10 | 2026-10-17 | 2026-10-24 | 2026-10-31 | 2026-11-07 | 2026-11-14 | 2026-11-21 | 2026-11-28 |
| Rolls shipments forecast, cases |   |   |   | 3660 | 3547 | 3598 | 3597 | 3678 | 4108 | 8037 | 11237 | 3657 | 5051 | 12920 | 17993 |
| Swannanoa output |   |   |   | 4900 | 4900 | 4900 | 4900 | 4900 | 4900 | 4900 | 4900 | 4900 | 4900 | 4900 | 4900 |
| Freezer at week end if it can hold only the build amount |   |   |   | 6000 | 6000 | 6000 | 6000 | 6000 | 6000 | 2863 | 0 | 1243 | 1092 | 0 | 0 |
| Swannanoa output lost because the freezer is full |   |   |   | 1240 | 1353 | 1302 | 1303 | 1222 | 792 | 0 | 0 | 0 | 0 | 0 | 0 |
| How far off past forecasts were (Rolls, P10 to P12, locked at P2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Year |   |   |   | FY14 | FY15 | FY16 | FY17 | FY18 | FY19 | FY20 | FY21 | FY22 | FY23 | FY24 | FY25 |
| Statistical baseline |   |   |   | 58200 | 65900 | 70900 | 64800 | 69600 | 77700 | 74200 | 91800 | 92700 | 83900 | 89400 | 96500 |
| Actual |   |   |   | 61800 | 63100 | 66200 | 69500 | 70900 | 72800 | 97400 | 88900 | 85600 | 89419 | 42719 | 104554 |
| Actual / baseline |   |   |   | 1.0619 | 0.9575 | 0.9337 | 1.0725 | 1.0187 | 0.9369 | 1.3127 | 0.9684 | 0.9234 | 1.0658 | 0.4778 | 1.0835 |
| Use this year? (Y/N) |   |   |   | Y | Y | Y | Y | Y | Y | N | Y | Y | Y | N | Y |
| Demand this year if we miss by the same % |   |   |   | 86098.4 | 77637.9 | 75708 | 86964 | 82597.5 | 75969.7 | 106435 | 78521.6 | 74872.8 | 86416.7 | 38744.8 | 87850.3 |
| Cases needed from Catawba, all own supply usable |   |   |   | 21298.4 | 12837.9 | 10908 | 22164 | 17797.5 | 11169.7 | 41635.1 | 13721.6 | 10072.8 | 21616.7 | 0 | 23050.3 |
| Cases needed from Catawba, freezer holds only the build amount |   |   |   | 27138 | 20992.6 | 19590.8 | 27766.7 | 24595.1 | 19780.9 | 42402.1 | 21634.5 | 18984.2 | 27369.2 | 0 | 28410.4 |
| FY20 (COVID) and FY24 (Helene) are left out. Putting FY20 back does not change the answer. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Expected cost by number of blocks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Blocks | Cases committed | Expected cost: all own supply usable | Expected cost: freezer holds only the build amount | Total supply | Supply vs forecast |   |   |   |   |   |   |   |   |   |   |
| 0 | 0 | 134649 | 193228 | 64800 | -0.2008 |   |   |   |   |   |   |   |   |   |   |
| 1 | 2500 | 114202 | 172782 | 67300 | -0.17 |   |   |   |   |   |   |   |   |   |   |
| 2 | 5000 | 93756 | 152335 | 69800 | -0.1392 |   |   |   |   |   |   |   |   |   |   |
| 3 | 7500 | 73309.7 | 131889 | 72300 | -0.1083 |   |   |   |   |   |   |   |   |   |   |
| 4 | 10000 | 52863.4 | 111443 | 74800 | -0.0775 |   |   |   |   |   |   |   |   |   |   |
| 5 | 12500 | 37781.9 | 90996.3 | 77300 | -0.0467 |   |   |   |   |   |   |   |   |   |   |
| 6 | 15000 | 28307.4 | 70549.9 | 79800 | -0.0158 |   |   |   |   |   |   |   |   |   |   |
| 7 | 17500 | 20396.7 | 50103.6 | 82300 | 0.015 |   |   |   |   |   |   |   |   |   |   |
| 8 | 20000 | 14694.8 | 31306.1 | 84800 | 0.0458 |   |   |   |   |   |   |   |   |   |   |
| 9 | 22500 | 11719.1 | 20760.8 | 87300 | 0.0767 |   |   |   |   |   |   |   |   |   |   |
| 10 | 25000 | 15792.2 | 13256.2 | 89800 | 0.1075 |   |   |   |   |   |   |   |   |   |   |
| 11 | 27500 | 20417.2 | 8346.97 | 92300 | 0.1383 |   |   |   |   |   |   |   |   |   |   |
| 12 | 30000 | 25042.2 | 11791.5 | 94800 | 0.1692 |   |   |   |   |   |   |   |   |   |   |
| 13 | 32500 | 29667.2 | 16416.5 | 97300 | 0.2 |   |   |   |   |   |   |   |   |   |   |
| 14 | 35000 | 34292.2 | 21041.5 | 99800 | 0.2308 |   |   |   |   |   |   |   |   |   |   |
| Lowest-cost blocks, all own supply usable | 9 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lowest-cost blocks, freezer holds only the build amount | 11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Recommended blocks to sign | 9 | Set by hand. Sign for 9 if Sandra can hold or ship early the Swannanoa output in row 27 (about 7,200 cases in September and early October). If she cannot, sign for 11. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The weekly check matters because Rolls orders are low until mid-October. Swannanoa makes 4,900 a week and customers take about 3,600. With the freezer already full, the extra has nowhere to go. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Promotion funding is not counted here. If it takes up to \$3.00 off the margin on a case, the answer is still 9 blocks. At \$4.00 to \$5.00 it is 8. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The forecast assumes Harlow's has finished trimming stock by mid-May and the Thanksgiving endcap does not return. With the endcap back, the Rolls forecast rises about 12,100 cases, close to five more blocks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Working: Catawba cases needed when the freezer holds only the build amount |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each column is one past year's miss applied to the weekly forecast. Left block: freezer stock at week end. Right block: unmet need, summed in row 84. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week |   |   |   | FY14 | FY15 | FY16 | FY17 | FY18 | FY19 | FY20 | FY21 | FY22 | FY23 | FY24 | FY25 |

… (13 more rows and more columns in the original file)

**Sheet: Draft\_and\_Bridge**

| Draft plan compared with this forecast, and the bridge from FY25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Draft = consensus v3, February 19, 2026. It has no net sales, so they are calculated here at FY25 customer mix and the same price dates. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Draft, cases | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 | P9 | P10 | P11 | P12 | P13 | FY26 |
| 10112 | Yeast Dinner Rolls 12 ct | 16916 | 13330 | 21030 | 28510 | 15220 | 14440 | 14040 | 14260 | 18560 | 18670 | 41540 | 57150 | 24150 | 297816 |
| 10120 | Buttermilk Biscuits 10 ct | 36789 | 33190 | 34400 | 32350 | 29020 | 28250 | 27320 | 33420 | 44040 | 41630 | 45640 | 48810 | 44750 | 479609 |
| 10208 | Garlic Texas Toast 8 ct | 11600 | 12929 | 9250 | 8960 | 9120 | 9860 | 8670 | 9810 | 10980 | 10880 | 11710 | 11150 | 12220 | 137139 |
| 10316 | Cinnamon Rolls 5 ct | 9971 | 10904 | 7950 | 9100 | 8130 | 7480 | 7760 | 8710 | 11200 | 12500 | 12820 | 18840 | 23180 | 148545 |
| Total |   | 75276 | 70353 | 72630 | 78920 | 61490 | 60030 | 57790 | 66200 | 84780 | 83680 | 111710 | 135950 | 104300 | 1063109 |
| Item | This forecast, cases | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 | P9 | P10 | P11 | P12 | P13 | FY26 |
| 10112 | Yeast Dinner Rolls 12 ct | 16916 | 13330 | 16703 | 22793 | 19253 | 6037 | 11240 | 14601 | 13909 | 14402 | 27060 | 39621 | 21013 | 236878 |
| 10120 | Buttermilk Biscuits 10 ct | 36789 | 33190 | 31255 | 27330 | 38645 | 14276 | 25208 | 30282 | 34483 | 33017 | 36040 | 42726 | 38618 | 421859 |
| 10208 | Garlic Texas Toast 8 ct | 11600 | 12929 | 8164 | 6393 | 7587 | 3806 | 7003 | 6632 | 6481 | 6801 | 6985 | 7501 | 7983 | 99865 |
| 10316 | Cinnamon Rolls 5 ct | 9971 | 10904 | 7954 | 7503 | 10628 | 3522 | 7074 | 7679 | 8905 | 9152 | 9625 | 16100 | 19344 | 128361 |
| Total |   | 75276 | 70353 | 64076 | 64019 | 76113 | 27641 | 50525 | 59194 | 63778 | 63372 | 79710 | 105948 | 86958 | 886963 |
| Item | This forecast minus draft, cases | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 | P9 | P10 | P11 | P12 | P13 | FY26 |
| 10112 | Yeast Dinner Rolls 12 ct | 0 | 0 | -4327 | -5717 | 4033 | -8403 | -2800 | 341 | -4651 | -4268 | -14480 | -17529 | -3137 | -60938 |
| 10120 | Buttermilk Biscuits 10 ct | 0 | 0 | -3145 | -5020 | 9625 | -13974 | -2112 | -3138 | -9557 | -8613 | -9600 | -6084 | -6132 | -57750 |
| 10208 | Garlic Texas Toast 8 ct | 0 | 0 | -1086 | -2567 | -1533 | -6054 | -1667 | -3178 | -4499 | -4079 | -4725 | -3649 | -4237 | -37274 |
| 10316 | Cinnamon Rolls 5 ct | 0 | 0 | 4 | -1597 | 2498 | -3958 | -686 | -1031 | -2295 | -3348 | -3195 | -2740 | -3836 | -20184 |
| Total |   | 0 | 0 | -8554 | -14901 | 14623 | -32389 | -7265 | -7006 | -21002 | -20308 | -32000 | -30002 | -17342 | -176146 |
| Item | Draft, net sales \$ | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 | P9 | P10 | P11 | P12 | P13 | FY26 |
| 10112 | Yeast Dinner Rolls 12 ct | 472065 | 372006 | 586747 | 795443 | 424646 | 435086 | 423034 | 429663 | 559225 | 562539 | 1,251,626.82 | 1,721,966.12 | 727655 | 8,761,701.74 |
| 10120 | Buttermilk Biscuits 10 ct | 837166 | 756096 | 782748 | 736102 | 660330 | 694234 | 671380 | 821285 | 1,082,267.95 | 1,023,043.02 | 1,121,587.40 | 1,199,489.07 | 1,099,715.96 | 11,485,445.13 |
| 10208 | Garlic Texas Toast 8 ct | 303694 | 338049 | 242219 | 234625 | 238814 | 271102 | 238382 | 269727 | 301896 | 299147 | 321967 | 306570 | 335990 | 3,702,181.90 |
| 10316 | Cinnamon Rolls 5 ct | 264093 | 288341 | 210359 | 240789 | 215122 | 209770 | 217622 | 244264 | 314094 | 350551 | 359526 | 528351 | 650063 | 4,092,945.37 |
| Total |   | 1,877,018.11 | 1,754,491.11 | 1,822,073.81 | 2,006,958.66 | 1,538,912.41 | 1,610,192.09 | 1,550,418.60 | 1,764,939.07 | 2,257,482.80 | 2,235,280.09 | 3,054,707.26 | 3,756,376.58 | 2,813,423.54 | 28,042,274.13 |
| P1 and P2 are actual in both. Draft P6 to P13 is priced at the new list. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bridge: FY25 to FY26 in cases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step |   | Cases | Source |   |   |   |   |   |   |   |   |   |   |   |   |
| FY25 cases shipped |   | 1022253 | Shipments file. |   |   |   |   |   |   |   |   |   |   |   |   |
| Less: stock Harlow's added in FY25 |   | -45336.6 | On-hand file, December 27, 2025 less December 28, 2024. Part is the refill after Hurricane Helene; most is the fall build for the small stores. |   |   |   |   |   |   |   |   |   |   |   |   |
| Less: stock the other three retailers added in FY25 |   | -17434.2 | Same. Mostly the refill after Helene. Tri-Peak sends no data, so its refill (about 1,900 cases) is not shown. |   |   |   |   |   |   |   |   |   |   |   |   |
| FY25 sell-through (what shoppers bought) |   | 959482 | Tri-Peak is counted at what we shipped. |   |   |   |   |   |   |   |   |   |   |   |   |
| May price increase |   | -42055.9 | Price effect on sell-through after shelf prices move in June and July. |   |   |   |   |   |   |   |   |   |   |   |   |
| Kessler drops Garlic Toast |   | -20326.9 | FY25 sales in the weeks after the April reset. |   |   |   |   |   |   |   |   |   |   |   |   |
| Harlow's Thanksgiving endcap lost (Rolls) |   | -10369.7 | FY25 ran three weeks at 15% off with ad and endcap. FY26 is two weeks at 12% off, shelf tag only. |   |   |   |   |   |   |   |   |   |   |   |   |
| Penny Row, 1,000 new stores |   | 14416.5 | Sell-through in new stores from July 12. |   |   |   |   |   |   |   |   |   |   |   |   |
| Harlow's small-format stores, first full year |   | 31434.6 | Weeks 1 to 31, before the August anniversary. |   |   |   |   |   |   |   |   |   |   |   |   |
| Underlying trend, promotion timing and other |   | -14372 | Balancing line. |   |   |   |   |   |   |   |   |   |   |   |   |
| FY26 sell-through |   | 918209 | Engine. |   |   |   |   |   |   |   |   |   |   |   |   |
| Harlow's stock comes down |   | -30093.2 | FY26 shipments less FY26 sell-through. |   |   |   |   |   |   |   |   |   |   |   |   |
| Kessler Garlic Toast stock runs to zero |   | -2119.6 | No returns. Stock gone by the reset. |   |   |   |   |   |   |   |   |   |   |   |   |
| All other stock changes, including Penny Row opening orders |   | 966.975 | Balancing line. |   |   |   |   |   |   |   |   |   |   |   |   |
| FY26 cases shipped, this forecast |   | 886963 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bridge: FY25 to FY26 in net sales |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FY25 net sales |   | 25,690,608.74 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Volume and mix |   | -3,464,745.28 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| New list prices from May 17 |   | 991871 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FY26 net sales, this forecast |   | 23,217,734.65 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Why this forecast is below FY25 and below the draft |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Driver |   | vs FY25, cases | vs draft, cases | Reason |   |   |   |   |   |   |   |   |   |   |   |
| Harlow's extra stock: added in FY25 |   | -45300 | -24600 | It ended FY25 about 24,600 cases above normal stock. The draft carries the fall build forward as if it repeats. FY25 also had a refill after Helene, which is in the 45,300. |   |   |   |   |   |   |   |   |   |   |   |
| Harlow's extra stock: comes out March to May |   | -25600 | -25600 | Account notes 2/12. Not in the draft. |   |   |   |   |   |   |   |   |   |   |   |
| Other retailers refilled after Helene in FY25 |   | -17400 |   | P1 and P2 of FY25. The draft already has FY26 actuals for those periods. |   |   |   |   |   |   |   |   |   |   |   |
| May price increase |   | -48400 | -48400 | Sell-through per store fell about 8% after the 7.5% increase in 2024. The draft has no volume effect. |   |   |   |   |   |   |   |   |   |   |   |
| Kessler drops Garlic Toast in April |   | -22400 | -22500 | The draft says growth elsewhere covers it. Sell-through is drifting down 1% to 3% a year, so there is none. |   |   |   |   |   |   |   |   |   |   |   |
| Harlow's Thanksgiving endcap lost (Rolls) |   | -12100 | -12100 | The calendar has the two-week Rollback only. Not mentioned in the draft. |   |   |   |   |   |   |   |   |   |   |   |
| Penny Row, 1,000 new stores |   | 18700 | -11300 | New stores are in both. The draft has them selling at the chain average; the 400 similar stores added in 2023 sell at 55% of the original stores. |   |   |   |   |   |   |   |   |   |   |   |
| Harlow's small stores, first full year |   | 31400 |   | Sell-through, weeks 1 to 31. |   |   |   |   |   |   |   |   |   |   |   |
| Trend and everything else |   | -14190 | -31646 | vs draft: growth with no source in the data. The draft needs P3 to P13 to run 7.6% above last year. |   |   |   |   |   |   |   |   |   |   |   |

… (3 more rows in the original file)

… (9 more sheets in the original file: Accuracy, Sensitivity, Evidence, Locked\_v1, Ship\_FY26, Ship\_FY25, POS\_data, OnHand\_data, Checks)

## Miss\_Adelines\_FY26\_Memo.docx

[Open the file](output/Miss_Adelines_FY26_Memo.docx) · Word document, 104 KB

**Memo**

**To:** Frances Collins, SVP Retail Brands  
**From:** Consumer Insights and Forecasting  
**Date:** February 27, 2026  
**Subject:** Miss Adeline’s FY26 volume: our forecast for Monday’s committee

**We forecast 887,000 cases and \$23.2 million in net sales for FY26.** That is 13% fewer cases than last year and 17% fewer than the draft plan. We recommend the committee lock 887,000, not the draft’s 1,063,000. The draft is well above the top of our range.

|               | **Our forecast** | **Range (8 in 10)** | **FY25 actual** | **Change** | **Draft plan** | **Difference** |
|---------------|------------------|---------------------|-----------------|------------|----------------|----------------|
| Cases shipped | 887,000          | 843,000 to 931,000  | 1,022,000       | -13%       | 1,063,000      | -17%           |
| Net sales     | \$23.2M          | \$22.1M to \$24.4M  | \$25.7M         | -10%       | \$28.0M\*      | -17%           |

\*The draft has no net sales figure. This is our calculation from its cases. Net sales are after off-invoice terms and before promotion funding. P1 and P2 are actual.

##### Why we are lower

**Last year’s shipments overstated demand.** We shipped 1,022,000 cases, but shoppers bought about 959,000. The other 63,000 went into retailers’ stock. Retailers first refilled after Hurricane Helene. Then Harlow’s stocked up for 380 small stores as if they were supercenters; they sell about 43% as much. Harlow’s now holds 5.8 weeks of stock against its usual 4, and plans to cut back from mid-March to mid-May.

P1 and P2 show the same thing. Shipments were 14% below last year, yet shoppers at the four retailers that send us sales data bought 6% more.

| **What changes full-year cases**                                                | **vs FY25**  | **vs draft** |
|---------------------------------------------------------------------------------|--------------|--------------|
| Harlow’s extra stock: built last year, worked off this year                     | -70,900      | -50,200      |
| May 17 price increase (5% to 8%)                                                | -48,400      | -48,400      |
| Kessler drops Garlic Toast in April                                             | -22,400      | -22,500      |
| Other retailers’ refill after Helene, not repeated                              | -17,400      | none         |
| Harlow’s gives our Thanksgiving Rolls endcap to its own label                   | -12,100      | -12,100      |
| Penny Row adds 1,000 stores in July (the draft has them selling too fast)       | +18,700      | -11,300      |
| Harlow’s small stores, first full year                                          | +31,400      | none         |
| Slow decline and everything else (vs draft: growth we cannot find a source for) | -14,200      | -31,600      |
| **Total**                                                                       | **-135,300** | **-176,100** |

**Price.** The draft assumes no volume loss. When shelf prices rose 7.5% in 2024, sales per store fell about 8%. We expect a loss of 5.5% to 8.5% by item once shelf prices move in June and July. The January Tillery report suggests a loss of about 24%, which would take out another 89,000 cases. We did not use it. It measured promotions, many of them with ads and displays, not everyday prices.

##### How last year’s forecasts held up

The FY25 plan of 1,035,900 cases finished within 1.3% of shipments, but only because retailers added stock. It was 8% above what shoppers bought. Forecasts made three periods ahead missed by 11% on average, against 9% for the statistical baseline they started from. Sales and finance changes raised that baseline 51 times out of 52. Leaving out FY20 (COVID) and FY24 (Helene), the plan has been too high in all ten years since FY14, by 6% on average. The baseline has been about even.

We should do three things differently:

- Forecast what shoppers buy, then add or subtract retailer stock.

- Review each retailer’s weeks of stock every period. This would have flagged Harlow’s by the end of August.

- Change the baseline only for a named event, with a size in cases and an owner, and score those changes.

##### Catawba: sign for 9 blocks (22,500 cases), not 14

We expect to ship 81,100 cases of Rolls in P10 to P12. Swannanoa can supply 64,800 of them, which leaves 16,300. Running short costs about \$8.18 a case in lost margin and customer charges. A committed case we do not take costs \$1.85. So it pays to sign for more than we expect to need, and 9 blocks covers demand up to 8% above forecast. At 14 blocks we would expect to leave about 18,500 cases unused, at a cost of about \$34,000.

**Sandra needs to check one thing before she signs.** Rolls orders run about 3,600 a week until mid-October, and Swannanoa makes 4,900. Her freezer will already be full, so about 7,200 cases have nowhere to go. If she cannot store them elsewhere or ship them early, she should sign for **11 blocks**.

##### What needs action now

| **By**   | **Who**         | **Action**                                                                                                                                                                                                                                           |
|----------|-----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| March 6  | Linh Fields     | **Move Kessler’s Easter Rolls ad.** It is set for the weeks ending April 11 and 18. Easter is April 5. It should run the weeks ending March 28 and April 4. Worth about 1,900 cases (\$53,000), not in our number. Kessler’s ad desk closes March 6. |
| March 6  | Linh Fields     | **Get Kessler’s promotions signed.** None was signed as of February 18, and the first is due this week. Our number counts on 21,400 cases from them over the rest of the year.                                                                       |
| March 13 | Sandra Thompson | Confirm storage, then sign with Catawba: 9 blocks, or 11.                                                                                                                                                                                            |
| March 15 | Jean James      | **Agree the stock cut with Harlow’s.** The plan came from its replenishment lead; the buyer did not mention it. It takes 25,600 cases (\$640,000) out of P3 to P5.                                                                                   |
| April 19 | Ngozi Peters    | **Plan supply for a swing.** Customers may buy 1.5 weeks extra before the price increase. We expect 76,000 cases in P5 and 28,000 in P6. Neither is a change in demand.                                                                              |

(picture: Line chart of cases shipped by period: our forecast, FY25 and the draft plan. Our forecast rises to 76,000 in P5, falls to 28,000 in P6 and stays below the draft from P6 on.)

##### What could move the number

The range comes from how far full-year forecasts missed in the ten normal years since FY14. It does not cover another Helene. Price is the largest open question: a weaker or stronger shopper response moves the year by +10,000 or -13,000 cases. We have not allowed for shoppers switching to Harlow’s own-label rolls at Thanksgiving.
