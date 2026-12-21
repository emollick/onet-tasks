# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KFWS\_2026Q1\_callbacks.xlsx

[Open the file](inputs/KFWS_2026Q1_callbacks.xlsx) · Excel workbook, 6 KB

**Sheet: Callbacks**

| date | op\_id | operation | item | question | result |
|---|---|---|---|---|---|
| 2026-02-25 | 10110 | D &amp; D Petrovich Orchards | Total workers | 64 workers on an operation we carry at 8. | Correct as reported. Took over pruning on two neighboring ranches in the fall, crew is on their own payroll. |
| 2026-02-26 | 12454 | L &amp; E Terronez Citrus LLC | Operator wages | 800.56 keyed, does not fit the count. | Misread on the form. Should be \$8,005.55 for the 1-week period. |
| 2026-02-27 | 13025 | Slayman Dairy | Supervisor line | Hours and wages blank. | Herd managers on salary. 172 hours and \$5,083.83 for the 2-week period per bookkeeper. |
| 2026-03-02 | 12727 | Johal Grape Co | Field line | Comment says contractor crew is in the count. | Take out the contractor crew. Own field workers 60, hours 2,879, gross wages \$50,462.36 for the 1-week period. Other lines OK. |
| 2026-03-03 | 13654 | Etcheberry Pistachio Partners | Field hours | About 21 hours a worker, looks light. | Correct. Rained out three days that week. |
| 2026-03-04 | 15087 | G &amp; J Palla Fruit Co | Field wages | Works out to \$16.50/hr, under the new minimum. | Confirmed as reported. Payroll had not moved to the 2026 rate yet for that check. Leave as is. |
| 2026-03-05 | 12813 | Bettencourt Ranch | Operator hours | 2,580 keyed, does not fit the count. | Pulled the form and called. Should be 258 hours for the 2-week period. |
| 2026-03-06 | 15051 | Romanini Ranches | Field line | Comment says contractor crew is in the count. | Take out the contractor crew. Own field workers 11, hours 438.5, gross wages \$7,712.88 for the 1-week period. Other lines OK. |
| 2026-03-09 | 16476 | Pond Ag Inc | H-2A count | Is the H-2A figure part of the field count or on top of it? | Part of the field count. No change. |
| 2026-03-10 | 14497 | Iturriria Cattle Co | Pay period | Q2 left blank. | Pays twice a month. |
| 2026-03-11 | 16452 | DeGroot Bros Farming | Total workers | 226 workers, frame has 41. | Correct as reported. Added winter carrot and onion ground this season, direct hire. |

## KFWS\_2026Q1\_questionnaire.pdf

[Open the file](inputs/KFWS_2026Q1_questionnaire.pdf) · PDF, 3 KB

```
Kern Farm Wage and Hours Survey
First quarter 2026
Operation ID and label
For the Southern Valley Farm Employers Council, by Poso Creek Farm Statistics, Bakersfield
Please answer for the pay period that includes January 12, 2026.
Count only workers on your own payroll. Do not count workers supplied by a labor contractor. Your answers are confidential.
1.  During that pay period, did this operation have hired workers on its payroll?
1   Yes
2   No, still farming but no hired workers that pay period  (skip to Comments)
3   No longer farming, sold or leased out  (skip to Comments)
2.  How long is the pay period?
1   One week
2   Two weeks
3   Twice a month
3 to 5.  Enter totals for all workers of each type for the whole pay period.
Gross wages are before deductions. Include overtime, piece rate and salary. Leave a line blank if you had no workers of that type.
Type of worker
Number of
workers
Total hours,
all workers
Total gross wages,
all workers
3.  Field and livestock workers
     Pruning, harvest, irrigation, milking, feeding, packing in field
$
4.  Equipment operators
     Tractor, sprayer, harvester, forklift, truck on farm
$
5.  Supervisors
     Foremen, crew leaders, ranch and herd managers
$
6.  Total hired workers (add lines 3, 4 and 5)
7.  Of the total, how many were H-2A workers?
Comments
Completed by ______________________________     Phone ____________________     Date ______________
Return in the postage-paid envelope by February 13, 2026, or answer on the web at the address on your label.
Questions: Robert Herrera, survey@posocreekstats.com
KFWS-1 (1/26)
```

## KFWS\_2026Q1\_returns\_raw.csv

[Open the file](inputs/KFWS_2026Q1_returns_raw.csv) · CSV table, 23 KB

| seq | op\_id | operation | mode | recv\_date | keyer | q1\_status | q2\_period | q3\_workers | q3\_hours | q3\_wages | q4\_workers | q4\_hours | q4\_wages | q5\_workers | q5\_hours |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 13823 | Dulcich Pistachio Partners | P | 01/27/2026 | DS | 2 |   |   |   |   |   |   |   |   |   |
| 2 | 13839 | Palla Nut Co | P | 01/27/2026 | LO | 2 |   |   |   |   |   |   |   |   |   |
| 3 | 12737 | Radovich Ag LLC | W | 2026-01-27 |   | 1 | 1 | 5 | 214.5 | 4020.37 | 1 | 40.5 | 916.55 |   |   |
| 4 | 13705 | Markarian Farms | W | 2026-01-27 |   | 1 | 2 | 38 | 3060 |   | 7 | 670 | 14849.77 | 2 | 209.5 |
| 5 | 10561 | Romanini Farming Inc | W | 2026-01-27 |   | 1 | 1 | 192 | 7209 | 79821.59 | 34 | 1498 | 33508.99 | 18 | 765 |
| 6 | 11602 | JELACICH RANCHES | P | 01/27/2026 | LO | 1 | 1 | 15 | 604 | 10537.14 | 2 | 90.5 | 1,857.62 | 1 | 51 |
| 7 | 12380 | Mendiburu Farms | P | 01/28/2026 | DS | 1 |   |   |   |   |   |   |   |   |   |
| 8 | 12363 | Rexroat Dairy | P | 01/28/2026 | LO | 1 | 1 | 52 | 2550 | 50036.97 | 5 | 226 | 4625.50 | 3 | 166.5 |
| 9 | 14227 | Urrutia Farms | W | 2026-01-28 |   | 1 | 1 | 20 | 684 | 12216.09 | 4 | 169 | 3748.21 | 1 | 41.5 |
| 10 | 10257 | D &amp; B Jelacich Vegetable Co | W | 2026-01-28 |   | 1 | 1 | 5 | 261 | 4949.44 | 1 | 42.5 | 1029.96 | 1 | 47 |
| 11 | 12455 | Mello Nut Co | P | 01/28/2026 | DS | 1 | 2 | 25 | 1899 | 36,875.94 | 7 | 610 | 13788.56 | 2 | 166 |
| 12 | 10503 | POSO CITRUS | P | 01/28/2026 | DS | 1 | 1 | 28 | 978 | 1864628 | 7 | 277 | 623052 | 2 | 92 |
| 13 | 12596 | Tarabella Grape Co | P | 01/28/2026 | LO | 1 | 1 |   |   |   |   |   |   |   |   |
| 14 | 15285 | Gutierrez Farms | W | 2026-01-28 |   | 1 | 1 | 3 | 114.5 | 1946.50 | 1 | 51 | 1001.14 | 1 | 54 |
| 15 | 13759 | Silva Grape Co | P | 01/28/2026 | LO | 1 | 1 | 6 | 173 | 304767 | 1 | 47.5 | 97,338.00 |   |   |
| 16 | 11418 | Kirschenmann Vineyards | P | 01/28/2026 | DS | 1 | 2 | 22 | 1918 | 35,742.50 | 2 | 175 | 3907.90 | 1 | salary |
| 17 | 10379 | K &amp; M Thiessen &amp; Sons | W | 2026-01-28 |   | 1 | 1 | 30 | 35 | 19425.62 | 4 | 165 | 3426.97 | 3 | 154.5 |
| 18 | 13507 | A &amp; B Castellanos Ranch | P | 01/28/2026 | LO | 1 | 2 | 3 | 228.5 | 4,221.80 | 1 | 97 | 2,224.38 | 1 | 115 |
| 19 | 12155 | Mancini Ranch | W | 2026-01-28 |   | 1 | 1 | 15 | 663 | 12635.99 | 4 | 185.5 | 4461 | 1 | 50.5 |
| 20 | 13671 | Elk Grade Almonds | P | 01/29/2026 | DS | 1 | 2 | 5 | 413.5 | 8265.99 | 1 | 85.5 | 1946.76 | 1 | 104.5 |
| 21 | 12759 | Silva Citrus | W | 2026-01-29 |   | 1 | 3 | 59 | 94 | \$112212.95 | 9 | 695 | 16122.06 | 4 | 383 |
| 22 | 10240 | Mettler Citrus | W | 2026-01-29 |   | 1 | 1 | 60 | 1912 | 35243.95 | 9 | 420.5 | 9454.01 | 3 | 142 |
| 23 | 14981 | Goose Lake Ag LLC | P | 01/29/2026 | DS | 1 | 1 | 33 | 1406 | 24779.28 | 4 | 159.5 | 3440.36 | 2 | 117.5 |
| 24 | 12263 | Cottonwood Vineyard Co | P | 01/29/2026 | LO | 1 | 1 | 121 | 3809 | 67400.16 |   | 1027 | 21921.71 | 8 | 455 |
| 25 | 13164 | Castellanos Land Co | W | 2026-01-29 |   | 1 | 1 | 57 | 2117 | \$37919.97 | 11 | 483.5 | 11325.75 | 5 | 226 |
| 26 | 10204 | Brar Dairy | P | 01/30/2026 | DS | 1 | 3 | 2 | 204 | 3,826.61 |   |   |   |   |   |
| 27 | 15957 | G &amp; K Poso Farms | W | 2026-01-30 |   | 1 | 1 | 11 | 359.5 | 6910.61 | 3 | 124.5 | 2796.61 | 1 | 41 |
| 28 | 11421 | BRAR GROVES | P | 01/30/2026 | DS | 1 | 1 | 8 | 262 | 4763.03 | 2 | 86.5 | 1874.86 | 1 | 50.5 |
| 29 | 13644 | Valov Farming Co | W | 2026-01-30 |   | 1 | 1 | 59 | 2478 | 48832.39 | 11 | 499 | 11594.34 | 4 |   |
| 30 | 15744 | Etcheberry Citrus LLC | W | 2026-01-30 |   | 1 | 3 | 2 | 132.5 | 2454.11 | 0 | 0 | 0 |   |   |
| 31 | 10389 | Laxague Pistachio Partners | W | 2026-01-30 |   | 1 | 1 | 3 | 114 | 19.25 | 1 | 46.5 | 23 |   |   |
| 32 | 16536 | Rosedale Bros Farming | W | 2026-01-30 |   | 1 | 1 | 32 | 1314 | 25175.07 | 8 | 339 | 8133.99 | 2 | 105.5 |
| 33 | 11977 | Hiebert Ranch | W | 2026-01-30 |   | 1 | 1 | 1 | 38.5 | 761.18 |   |   |   | 0 |   |
| 34 | 14362 | Hiebert Livestock | W | 2026-01-31 |   | 1 | 1 | 38 | 2017 | 36154.92 | 5 | 252 | 5081.46 | 3 | 140 |
| 35 | 14672 | Panama Vineyard Co | W | 2026-01-31 |   | 1 | 2 | 9 | 704.5 | 14204.54 | 3 | 227.5 | 5387.88 | 1 | 91 |
| 36 | 10124 | Machado Vineyard Co | W | 2026-01-31 |   | 1 | 1 | 64 | 2345 | 43394.34 | 16 | 751 | 16946.63 | 4 | 209 |
| 37 | 10173 | Pruett Dairy Farms | P | 01/31/2026 | LO | 1 | 1 | 19 | 1109 | 21,646.96 | 5 | 185.5 | 4246.88 | 2 | 104 |
| 38 | 11585 | Wedel Pistachio Partners | W | 2026-01-31 |   | 1 | 1 | 128 | 5160 |   | 14 | 701 | 15826.62 | 11 | 472.5 |
| 39 | 13035 | S &amp; A Nickel Farms | P | 01/31/2026 | DS | 1 | 2 | 3 | 240 | 18.75 | 1 | 92.5 | 23 |   |   |
| 40 | 11957 | C &amp; M Panama Produce | W | 2026-01-31 |   | 1 | 1 | 7 | 244.5 | 4439.05 | 1 |   |   | 0 | 0 |
| 41 | 16364 | Gutierrez Groves | W | 2026-01-31 |   | 1 | 1 | 12 | 430 | 7789.09 | 1 | 52 | 1176.34 | 1 | 47 |
| 42 | 14568 | Mello Holsteins | W | 2026-01-31 |   | 1 | 1 | 6 | 266.5 | 5298.03 | 1 | 42.5 | 861.61 | 0 | 0 |
| 43 | 15458 | Palla Ag Inc | W | 2026-01-31 |   | 2 |   |   |   |   |   |   |   |   |   |
| 44 | 13884 | Rag Gulch Pistachio Partners | W | 2026-01-31 |   | 1 | 1 | 151 | 6021 | 115931.61 | 16 | 809 | 18664.22 | 9 | 466.5 |
| 45 | 11151 | Poso Bros Dairy | P | 01/31/2026 | DS | 1 | 2 | 10 | 1038.5 | 20.75 | 1 | 99 | 23.25 | 1 | 73.5 |
| 46 | 14349 | T &amp; E Garabedian Holsteins | W | 2026-02-02 |   | 1 | 3 | 6 | 671.5 | 13224.03 | 2 | 185.5 | 4039.79 |   |   |
| 47 | 14386 | COTTONWOOD DAIRY FARMS | P | 02/02/2026 | DS | 1 | 1 | 3 | 179.5 | 3509.76 | 0 | 0 | 0 |   |   |
| 48 | 16091 | Ricci Groves | P | 02/02/2026 | DS | 1 | 1 | 11 | 404 | 7031.51 | 2 | 79.5 | 1720.89 | 1 | 40.5 |
| 49 | 16674 | Vander Poel Holsteins | P | 02/02/2026 | DS | 1 | 1 | 23 | 1066 | 19 | 6 | 274 | 22.75 | 1 | 60 |
| 50 | 13424 | Garabedian Ag LLC | P | 02/02/2026 | LO | 1 | 2 | 10 | 825 | 14,980.89 | 1 | 106.5 | 2274.01 | 1 | 77.5 |
| 51 | 13110 | JARAMILLO CATTLE CO | P | 02/02/2026 | DS | 1 | 2 | 9 | 950.5 | 9379.28 | 3 | 276.5 | 6488.55 | 1 | 101 |
| 52 | 12541 | K &amp; T Urrutia Livestock | W | 2026-02-02 |   | 1 | 1 | 45 | 2098 | 44299.80 | 7 | 266 | 6306.65 | 4 | 207.5 |
| 53 | 13549 | ETCHEBERRY ORCHARDS | P | 02/02/2026 | LO | 1 | 1 | 7 | 286.5 | 5396.98 | 1 | 44 | 974.40 |   |   |
| 54 | 12035 | Voth Ranches | W | 2026-02-02 |   | 1 | 2 | 95 | 7446 | 126209.70 |   | 1221 | 24484.06 | 5 | 499 |
| 55 | 16867 | Breckenridge &amp; Sons Farming | W | 2026-02-02 |   | 1 | 2 | 17 | 1423 | \$26678.34 | 4 | 344 | 7324.70 | 1 | 96 |
| 56 | 10110 | D &amp; D Petrovich Orchards | W | 2026-02-02 |   | 1 | 2 | 48 | 4184 | 74264.59 | 13 | 1118 | 22968.67 | 3 | 269 |
| 57 | 13573 | Wallin Farms | W | 2026-02-02 |   | 1 | 1 | 48 | 1978 | 35263.13 | 10 | 536 | 12139.03 | 3 | 159 |
| 58 | 16333 | Jaramillo Groves | P | 02/02/2026 | LO | 1 | 1 | 19 | 784 | 14722.04 | 3 | 128.5 | 2955.85 | 2 | 107.5 |
| 59 | 10735 | Buena Vista Vineyards | P | 02/02/2026 | LO | 1 | 2 | 18 | 1541 | 26426.64 | 4 | 348 | 7414.12 | 1 | 103 |

… (185 more rows and more columns in the original file)

## KFWS\_2026Q1\_sample\_control.xlsx

[Open the file](inputs/KFWS_2026Q1_sample_control.xlsx) · Excel workbook, 29 KB

**Sheet: Sample**

| op\_id | operation | city | group | size\_class | frame\_workers | mailed | disp | disp\_date | remarks |
|---|---|---|---|---|---|---|---|---|---|
| 10105 | Dhaliwal Citrus | Edison | CI | A | 2 | 2026-01-21 | 40 | 2026-02-26 | Out of farming |
| 10110 | D &amp; D Petrovich Orchards | McFarland | TN | A | 8 | 2026-01-21 | 10 | 2026-02-02 |   |
| 10117 | Bidart Ranch | Lost Hills | TN | B | 18 | 2026-01-21 | 10 | 2026-02-03 |   |
| 10119 | Fanucci Holsteins | Wasco | DL | A | 7 | 2026-01-21 | 41 | 2026-02-20 | Same operation as another list record |
| 10124 | Machado Vineyard Co | Delano | GR | C | 94 | 2026-01-21 | 10 | 2026-01-31 |   |
| 10125 | Yurosek Cattle Co | McFarland | DL | B | 17 | 2026-01-21 | 10 | 2026-02-02 |   |
| 10173 | Pruett Dairy Farms | Buttonwillow | DL | B | 20 | 2026-01-21 | 10 | 2026-01-30 |   |
| 10195 | Whitten Citrus LLC | Delano | CI | C | 76 | 2026-01-21 | 31 | 2026-02-06 | Undeliverable |
| 10199 | Nahal &amp; Sons | Delano | GR | B | 14 | 2026-01-21 | 30 | 2026-03-04 | No answer x5 |
| 10204 | Brar Dairy | Wasco | DL | A | 2 | 2026-01-21 | 10 | 2026-01-30 |   |
| 10221 | T &amp; L Goertzen Citrus LLC | Edison | CI | D | 200 | 2026-01-21 | 10 | 2026-02-02 |   |
| 10240 | Mettler Citrus | Arvin | CI | C | 87 | 2026-01-21 | 10 | 2026-01-29 |   |
| 10257 | D &amp; B Jelacich Vegetable Co | Maricopa | VR | A | 8 | 2026-01-21 | 10 | 2026-01-28 |   |
| 10265 | D &amp; J Coelho &amp; Sons | McFarland | GR | B | 10 | 2026-01-21 | 10 | 2026-02-05 |   |
| 10283 | Sarabian Fruit Co | Edison | CI | A | 4 | 2026-01-21 | 30 | 2026-03-05 | Mailbox full |
| 10295 | R &amp; D Poso Farms | Buttonwillow | TN | A | 1 | 2026-01-21 | 30 | 2026-03-06 | Mailbox full |
| 10341 | J &amp; G Hoekstra Cattle Co | Shafter | DL | C | 137 | 2026-01-21 | 20 | 2026-02-27 | Not interested |
| 10365 | Toor Vineyards | Arvin | GR | C | 63 | 2026-01-21 | 10 | 2026-02-20 |   |
| 10379 | K &amp; M Thiessen &amp; Sons | Delano | GR | B | 37 | 2026-01-21 | 10 | 2026-01-28 |   |
| 10386 | Pereira Fruit Co | Bakersfield | CI | A | 5 | 2026-01-21 | 30 | 2026-03-03 | No answer x5 |
| 10389 | Laxague Pistachio Partners | Shafter | TN | A | 5 | 2026-01-21 | 10 | 2026-01-30 |   |
| 10398 | Neufeld Nut Co | Bakersfield | TN | A | 1 | 2026-01-21 | 31 | 2026-02-06 | PO returned, no fwd |
| 10448 | Hoekstra Ranches | Bakersfield | GR | C | 126 | 2026-01-21 | 21 | 2026-02-12 | Promised by Friday |
| 10476 | Azevedo Farming Inc | Arvin | GR | C | 119 | 2026-01-21 | 31 | 2026-02-06 | PO returned, no fwd |
| 10479 | Zamora Grape Co | Lamont | GR | A | 1 | 2026-01-21 | 10 | 2026-02-17 |   |
| 10503 | Poso Citrus | Delano | CI | B | 36 | 2026-01-21 | 10 | 2026-01-28 |   |
| 10529 | Ricci Orchards | McFarland | TN | A | 6 | 2026-01-21 | 10 | 2026-02-14 |   |
| 10550 | Quintana Ag LLC | Lost Hills | TN | A | 4 | 2026-01-21 | 21 | 2026-02-20 | Wants web link resent, sent 2/24 |
| 10557 | Johal Vegetable Co | Lamont | VR | C | 95 | 2026-01-21 | 20 | 2026-02-09 | Office mgr declined |
| 10561 | Romanini Farming Inc | Edison | GR | D | 200 | 2026-01-21 | 10 | 2026-01-27 |   |
| 10566 | DeGroot Nut Co | Shafter | TN | B | 33 | 2026-01-21 | 10 | 2026-02-06 |   |
| 10578 | Borba Vegetable Co | Maricopa | VR | A | 8 | 2026-01-21 | 41 | 2026-02-06 | Same operation as another list record |
| 10642 | Fagundes Pistachio Partners | Shafter | TN | C | 71 | 2026-01-21 | 30 | 2026-03-05 | No answer x5 |
| 10666 | Urrutia Pistachio Partners | McFarland | TN | B | 17 | 2026-01-21 | 10 | 2026-02-12 |   |
| 10711 | A &amp; J Kasparian Livestock | Shafter | DL | B | 32 | 2026-01-21 | 10 | 2026-02-17 |   |
| 10728 | Famoso Family Dairy | McFarland | DL | B | 20 | 2026-01-21 | 10 | 2026-02-09 |   |
| 10732 | Thiessen Farming Inc | Bakersfield | GR | D | 288 | 2026-01-21 | 31 | 2026-02-06 | PO returned, no fwd |
| 10735 | Buena Vista Vineyards | Bakersfield | GR | B | 20 | 2026-01-21 | 10 | 2026-02-02 |   |
| 10756 | Wallin Land Co | Maricopa | VR | D | 429 | 2026-01-21 | 20 | 2026-02-09 | Office mgr declined |
| 10771 | Slayman Ranch | Wasco | TN | B | 15 | 2026-01-21 | 21 | 2026-02-26 | Promised by Friday |
| 10776 | Elk Grade Farming Co | Arvin | VR | C | 62 | 2026-01-21 | 10 | 2026-02-17 |   |
| 10796 | Weedpatch Dairy | Wasco | DL | B | 12 | 2026-01-21 | 41 | 2026-02-19 | Same operation as another list record |
| 10819 | Ricci Vineyards | Lamont | GR | B | 11 | 2026-01-21 | 30 | 2026-03-06 |   |
| 10864 | Bloemhof Cattle Co | McFarland | DL | A | 4 | 2026-01-21 | 40 | 2026-02-16 | Out of farming |
| 10913 | K &amp; M Stenderup Land Co | Buttonwillow | VR | B | 36 | 2026-01-21 | 20 | 2026-02-16 | Office mgr declined |
| 10925 | Urrutia Holsteins | McFarland | DL | B | 41 | 2026-01-21 | 10 | 2026-03-02 |   |
| 10931 | Saldana Dairy Farms | Wasco | DL | B | 34 | 2026-01-21 | 30 | 2026-03-06 | 4 calls, vm |
| 10936 | Slayman Orchards | Buttonwillow | TN | A | 2 | 2026-01-21 | 10 | 2026-02-13 |   |
| 10976 | Saldana Farming Inc | Lamont | GR | D | 200 | 2026-01-21 | 10 | 2026-02-19 |   |
| 10981 | Echeverria Ag LLC | Wasco | TN | A | 3 | 2026-01-21 | 10 | 2026-02-03 |   |
| 11016 | Terronez Citrus | McFarland | CI | A | 3 | 2026-01-21 | 40 | 2026-02-12 | Out of farming |
| 11017 | Ybarra Cattle Co | Wasco | DL | B | 28 | 2026-01-21 | 10 | 2026-02-23 |   |
| 11022 | Markarian Holsteins | Shafter | DL | A | 1 | 2026-01-21 | 10 | 2026-02-06 |   |
| 11023 | Breckenridge Orchards | Buttonwillow | TN | A | 5 | 2026-01-21 | 41 | 2026-02-20 | Same operation as another list record |
| 11025 | Ochoa Produce | Shafter | VR | B | 37 | 2026-01-21 | 10 | 2026-02-16 |   |
| 11065 | Mettler Vegetable Co | Maricopa | VR | B | 49 | 2026-01-21 | 10 | 2026-02-14 |   |
| 11069 | Markarian Orchards | Bakersfield | TN | B | 21 | 2026-01-21 | 20 | 2026-02-18 |   |
| 11091 | Sarabian Land Co | Bakersfield | VR | A | 3 | 2026-01-21 | 10 | 2026-02-23 |   |
| 11123 | Palla Bros Farming | Lamont | VR | B | 10 | 2026-01-21 | 10 | 2026-02-18 |   |

… (339 more rows in the original file)

**Sheet: Strata**

| stratum | group | group\_name | size\_class | frame\_N | sample\_n |
|---|---|---|---|---|---|
| TN-A | TN | Tree nuts | A | 318 | 40 |
| TN-B | TN | Tree nuts | B | 142 | 48 |
| TN-C | TN | Tree nuts | C | 31 | 20 |
| TN-D | TN | Tree nuts | D | 6 | 6 |
| GR-A | GR | Grapes | A | 96 | 24 |
| GR-B | GR | Grapes | B | 88 | 32 |
| GR-C | GR | Grapes | C | 42 | 24 |
| GR-D | GR | Grapes | D | 11 | 11 |
| CI-A | CI | Citrus &amp; other tree fruit | A | 74 | 20 |
| CI-B | CI | Citrus &amp; other tree fruit | B | 51 | 22 |
| CI-C | CI | Citrus &amp; other tree fruit | C | 18 | 12 |
| CI-D | CI | Citrus &amp; other tree fruit | D | 4 | 4 |
| VR-A | VR | Vegetables &amp; row crops | A | 82 | 20 |
| VR-B | VR | Vegetables &amp; row crops | B | 67 | 26 |
| VR-C | VR | Vegetables &amp; row crops | C | 29 | 16 |
| VR-D | VR | Vegetables &amp; row crops | D | 8 | 8 |
| DL-A | DL | Dairy &amp; livestock | A | 118 | 24 |
| DL-B | DL | Dairy &amp; livestock | B | 96 | 32 |
| DL-C | DL | Dairy &amp; livestock | C | 9 | 9 |
| Total |   |   |   | 1290 | 398 |

**Sheet: Codes**

| disp | meaning |
|---|---|
| 10 | Form returned |
| 20 | Refused, confirmed hiring farm |
| 21 | Confirmed hiring farm, promised, not returned |
| 30 | No contact after full call schedule |
| 31 | Mail undeliverable, no working phone |
| 40 | Out of business / no longer farming |
| 41 | Duplicate of another list record |
| 42 | Not a farm employer |
| Frame: KFWS list frame, November 2025 refresh. Sample drawn 01/08/2026. |   |
| Dispositions closed 03/06/2026, R. Herrera. |   |

## KFWS\_employment\_controls\_Jan2026.xlsx

[Open the file](inputs/KFWS_employment_controls_Jan2026.xlsx) · Excel workbook, 6 KB

**Sheet: Controls**

| Kern County farm employment controls, direct-hire workers |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Workers on payroll, pay period including the 12th. Excludes farm labor contractors (NAICS 115115) and other support activities. |   |   |   |   |   |   |   |
| January 2026 = QCEW January 2025 moved by the EDD farm series. Prepared 03/13/2026, N. Hudson. |   |   |   |   |   |   |   |
| NAICS | Industry | KFWS group | Jan 2025 | Apr 2025 | Jul 2025 | Oct 2025 | Jan 2026 |
| 111335 | Tree nut farming | TN | 7547 | 8850 | 10046 | 8273 | 7333 |
| 111336 | Fruit and tree nut combination farming | TN | 563 | 668 | 768 | 613 | 552 |
| 111332 | Grape vineyards | GR | 8504 | 13263 | 16591 | 9859 | 8168 |
| 111310 | Orange groves | CI | 1337 | 1421 | 1193 | 1270 | 1305 |
| 111320 | Citrus (except orange) groves | CI | 1538 | 1640 | 1380 | 1498 | 1516 |
| 111334 | Berry (except strawberry) farming | CI | 603 | 647 | 536 | 581 | 590 |
| 111339 | Other noncitrus fruit farming | CI | 809 | 868 | 731 | 788 | 800 |
| 111211 | Potato farming | VR | 846 | 1080 | 1009 | 892 | 831 |
| 111219 | Other vegetable and melon farming | VR | 5139 | 6670 | 6136 | 5507 | 5060 |
| 111920 | Cotton farming | VR | 388 | 491 | 460 | 408 | 378 |
| 111940 | Hay farming | VR | 534 | 692 | 651 | 567 | 529 |
| 111998 | All other misc. crop farming | VR | 771 | 980 | 921 | 821 | 754 |
| 112111 | Beef cattle ranching and farming | DL | 202 | 201 | 199 | 201 | 201 |
| 112120 | Dairy cattle and milk production | DL | 2473 | 2476 | 2472 | 2493 | 2472 |
| 112410 | Sheep farming | DL | 87 | 87 | 86 | 85 | 86 |
| 112990 | All other animal production | DL | 117 | 116 | 116 | 117 | 116 |
| Total |   |   | 31458 | 40150 | 43295 | 33973 | 30691 |

## KFWS\_processing\_manual\_rev6.docx

[Open the file](inputs/KFWS_processing_manual_rev6.docx) · Word document, 41 KB

**Kern Farm Wage and Hours Survey (KFWS)**

Processing Manual, Rev. 6

Poso Creek Farm Statistics, Bakersfield. October 2025. Maintained by J. Price. Replaces Rev. 5 (January 2025).

#### 1. The survey

KFWS is a quarterly mail and web survey of Kern County farms that hire workers directly. It is paid for by the Southern Valley Farm Employers Council. Each return covers the pay period that includes the 12th of the first month of the quarter. The survey estimates workers, weekly hours and average gross hourly wage for field and livestock workers (fl), equipment operators (eq) and supervisors (su).

The sample is a stratified simple random sample from the list frame. Strata are commodity group by size class. Class D is taken in full.

| **Group** | **Commodities**             | **Size class** | **Workers** |
|-----------|-----------------------------|----------------|-------------|
| TN        | Tree nuts                   | A              | 1 to 9      |
| GR        | Grapes                      | B              | 10 to 49    |
| CI        | Citrus and other tree fruit | C              | 50 to 199   |
| VR        | Vegetables and row crops    | D              | 200 or more |
| DL        | Dairy and livestock         |                |             |

#### 2. Getting to one return per operation

1.  Match every return to the sample control file. If a keyed op_id is not in the sample, match on operation name and correct the ID.

2.  Nonnumeric entries in a numeric field (for example "salary") are treated as blank. Dollar signs and commas are ignored.

3.  Where an operation returned more than once, keep the return with the most numeric entries in Q3 to Q6. If tied, keep the later one.

4.  Apply the callback log before any other edit. A callback result overrides what was keyed, and a value the respondent confirmed is not edited further.

5.  If Q1 is blank but worker data are present, set Q1 to 1.

A return is usable if Q1 = 2 (farming, no hired workers that period), or if Q1 = 1 and at least one worker line has a count with hours or wages. A Q1 = 1 return that falls short of this is an eligible nonresponse (disposition 20). Q1 = 3 is disposition 40. Whatever the control file says, a usable return is disposition 10. Phones stop before the mail does, so a few always come in after the control file closes.

#### 3. Edits

Work line by line (Q3, Q4, Q5).

- A line that is entirely blank means no workers of that type. Set count, hours and wages to 0.

- A line with hours or wages but no count: take the count as Q6 less the other lines.

- The total for the operation is the sum of the lines. Where Q6 disagrees, the lines stand. Q6 is not carried to the final file.

- Blank Q7 is 0.

Then test each line that has both hours and wages. Hours per worker are put on a weekly basis first.

| **Line** | **Weekly hours per worker** | **Gross wages / hours** |
|----------|-----------------------------|-------------------------|
| fl (Q3)  | 8 to 84                     | \$16.90 to \$45.00      |
| eq (Q4)  | 8 to 84                     | \$16.90 to \$55.00      |
| su (Q5)  | 8 to 84                     | \$16.90 to \$90.00      |

The lower wage limit is the state minimum wage for 2026. When a line fails, look for one of these reporting errors and correct it if the corrected line passes both tests.

| **Code** | **What happened**                                                                                                 | **Correction**                              |
|----------|-------------------------------------------------------------------------------------------------------------------|---------------------------------------------|
| PP       | Two weeks of data reported as weekly: every line on the return is over 84 hours per worker and passes when halved | Change pay period to 2 for the whole return |
| RATE     | Hourly rate entered in place of gross wages (entry of 100 or less)                                                | Wages = entry x hours                       |
| HPW      | Hours for one worker entered in place of total hours                                                              | Hours = entry x workers                     |
| GPW      | Gross pay for one worker entered in place of total wages                                                          | Wages = entry x workers                     |
| CENTS    | Decimal point missed in keying wages                                                                              | Wages = entry / 100                         |

If none of these fits, set both hours and wages on that line to missing and impute them.

Last, put hours and wages on a weekly basis: multiply by 1 for weekly, 1/2 for every two weeks, 24/52 for twice a month. Worker counts are not converted.

#### 4. Imputation

Imputation cells are commodity group by worker type, all size classes together. Donors are lines with workers where hours and wages are both reported, corrected, or supplied by callback. Imputed lines never donate. From the donors take two unweighted medians: hourly wage (wages / hours) and weekly hours per worker. If a cell has fewer than 5 donors, use all groups for that worker type.

| **Missing** | **Impute**                                                                               |
|-------------|------------------------------------------------------------------------------------------|
| Wages only  | Hours x median hourly wage                                                               |
| Hours only  | Wages / median hourly wage                                                               |
| Both        | Hours = workers x median hours per worker, then wages = those hours x median hourly wage |

Carry full precision until the file is written. Each line gets one flag. If more than one applies, use the first in this order: I imputed, K a callback about that line supplied or confirmed a value, C corrected by a rule in sections 2 or 3, R as reported. Z is a line with no workers.

#### 5. Weighting

Every sampled operation is in the weighting, using its final disposition after section 2.

| **Dispositions** | **Status**             |
|------------------|------------------------|
| 10               | Usable respondent      |
| 20, 21           | Eligible nonrespondent |
| 30, 31           | Eligibility unknown    |
| 40, 41, 42       | Ineligible             |

1.  **Base weight.** N / n for the stratum the operation was sampled in, whatever size it reports.

2.  **Unknown eligibility.** Within weighting class, the base weight of unknowns is spread over all cases of known status, ineligibles included. Unknowns drop to zero.

3.  **Nonresponse.** Within weighting class, the adjusted weight of eligible nonrespondents is spread over usable respondents. Ineligibles keep the weight from step 2 and leave the file.

4.  **Atypical operations.** A respondent whose reported total workers puts it two or more size classes above its frame class represents only itself. Its final weight is 1.0000.

5.  **Benchmark.** Within commodity group, weighted workers are ratio-adjusted to the employment control for the reference month. Take the atypical operations' workers out of the control first. The factor applies to every other respondent in the group, including those with no workers. Atypical operations carry a factor of 1.

Weighting classes are the strata. A stratum is collapsed when it has fewer than 5 usable respondents, or when the product of its step 2 and step 3 factors is over 2.50. D collapses with C, C with B, B with A, and A with B, within commodity group. Compute both factors again for the combined class from the sums of base weights. Base weights do not change. Name the combined class with both letters, such as TN-AB.

#### 6. Final file

CSV, one record per usable respondent, header row, sorted by op_id. No operation names. File name KFWS_yyyyQq_final.csv. Columns in this order:

| **Column**                                  | **Content**                                                           |
|---------------------------------------------|-----------------------------------------------------------------------|
| op_id                                       | Five digits                                                           |
| stratum, group, size_frame                  | As sampled, such as TN-A, TN, A                                       |
| size_rep                                    | Size class from reported total workers. 0 if none                     |
| mode                                        | W or P, from the return kept                                          |
| q1_status                                   | 1 or 2                                                                |
| pay_period                                  | 1, 2 or 3 after edits. Blank if q1_status is 2                        |
| wrk_fl, hrs_fl, wag_fl                      | Workers, weekly hours (1 decimal), weekly gross wages (whole dollars) |
| wrk_eq, hrs_eq, wag_eq                      | Same                                                                  |
| wrk_su, hrs_su, wag_su                      | Same                                                                  |
| wrk_tot, hrs_tot, wag_tot                   | Sum of the three lines                                                |
| h2a_wrk                                     | Q7                                                                    |
| flag_fl, flag_eq, flag_su                   | I, K, C, R or Z                                                       |
| atypical                                    | 1 or 0                                                                |
| wt_class                                    | Weighting class used, after any collapsing                            |
| wt_base, adj_unk, adj_nr, adj_bmk, wt_final | 4 decimals. wt_final is computed at full precision, then rounded      |

#### 7. Processing record

Excel workbook, KFWS_yyyyQq_processing_record.xlsx, filed with the final file every quarter. Sheets:

- Dispositions: final counts by stratum and status, adding to the sample, with a list of cases whose disposition changed from the control file.

- Edit log: one row for each value changed or imputed (op_id, item, reported, final, code or source), plus ID corrections and returns dropped as duplicates. Conversion to a weekly basis is not logged.

- Imputation: donors and both medians for each cell.

- Weights: the factors by stratum and weighting class, the benchmark by group, and the check that weighted workers equal the control.
