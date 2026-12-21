# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 25-117\_Ratio\_Study\_Spec.docx

[Open the file](inputs/25-117_Ratio_Study_Spec.docx) · Word document, 38 KB

**Genesee Ridge Valuation Services, Inc.**  
Rochester, New York

#### Ratio Study Specification

| **Client / project** | Town of Pellbrook, Wayne County: 2026 town-wide reassessment, Project 25-117        |
|----------------------|-------------------------------------------------------------------------------------|
| **Valuation date**   | July 1, 2025                                                                        |
| **Prepared by**      | Judith Banks, project supervisor. Agreed with B. Novak, Assessor, February 24, 2026 |
| **Copies**           | L. Day, project manager; T. Rahman, statistics                                      |

##### 1. Sales used

Sales dated July 1, 2023 through June 30, 2025 that the Assessor has marked usable. A parcel that sold twice counts once for each usable sale.

| **Group**   | **Property classes** |
|-------------|----------------------|
| Residential | 200s except 260      |
| Seasonal    | 260                  |
| Vacant land | 300s                 |
| Commercial  | 400s                 |

Agricultural sales (100s) are left out of this study. The groups are reported separately, with no all-class combined line.

##### 2. Sale price

Take personal property off the sale price, then adjust for time to July 1, 2025. Count months from the month of sale to July 2025, so a June 2025 sale is 1 month and a July 2023 sale is 24. Rates are simple, not compounded, and come from our trend analysis of February 19.

| **Group**             | **Rate per month**                                                                                                                       |
|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| Residential, Seasonal | 0.35% for each of the last 12 months (July 2024 on), 0.55% for each month before that. July 2023 sale: 12 x 0.35% + 12 x 0.55% = +10.80% |
| Vacant land           | 0.30% throughout                                                                                                                         |
| Commercial            | No adjustment                                                                                                                            |

##### 3. Outliers

Within each of the four groups, drop sales whose 2026 preliminary ratio is more than 3.0 x IQR below the first quartile or above the third (Excel QUARTILE.INC). One pass only. The same sales come out of the 2025 figures, so both rolls are measured on the same set. List what was dropped.

##### 4. Statistics

Run every line for both the 2025 final roll and the 2026 preliminary values, per the IAAO Standard on Ratio Studies:

- Number of sales; median, mean and weighted mean ratio

- 95% confidence interval for the median, distribution-free: the sales at ranks (n+1)/2 ± 0.98√n, rounded outward to whole ranks

- COD (about the median) and PRD

- PRB with its 95% confidence interval, for lines with 20 or more sales. Not run for price bands.

Show ratios, PRD and PRB to three decimals and COD to one. Carry full precision in between.

##### 5. Breakdowns

- Table 1: the four property groups

- Table 2: Residential by neighborhood

- Table 3: Residential by net time-adjusted sale price: under \$125,000; \$125,000 to \$199,999; \$200,000 to \$299,999; \$300,000 and up

Mark any line with fewer than 10 sales as a low count.

##### 6. Targets for the 2026 values

| **Measure**                       | **Target**                                                                                                              |
|-----------------------------------|-------------------------------------------------------------------------------------------------------------------------|
| Median, property groups           | 0.90 to 1.10                                                                                                            |
| Median, residential neighborhoods | 0.95 to 1.05                                                                                                            |
| COD                               | Residential 5.0 to 15.0; Seasonal and Commercial 5.0 to 20.0; Vacant land 5.0 to 25.0. Note anything under 5.0 as well. |
| PRD                               | 0.98 to 1.03                                                                                                            |
| PRB                               | -0.05 to +0.05. A value outside the range is a concern only if its confidence interval is clear of zero.                |

The 2025 roll is at a fractional level, so its median is shown for reference only. COD, PRD and PRB can be compared directly between the two rolls.

## Pellbrook\_2021\_final\_ratio\_study.pdf

[Open the file](inputs/Pellbrook_2021_final_ratio_study.pdf) · PDF, 4 KB

```
Genesee Ridge Valuation Services, Inc.
Town of Pellbrook: Final Ratio Study, 2021 Reassessment
Project 20-064. Valuation date July 1, 2020. Usable sales July 1, 2018 through June 30, 2020, net of personal property and adjusted for time. 2021 final
values. 254 usable sales; 4 dropped as outliers (3.0 x IQR). April 16, 2021.
Table 1. Property groups
Group
Sales
Median
Mean
Wtd mean
95% low
95% high
COD
PRD
PRB
Residential
189
0.991
0.996
0.990
0.974
1.012
9.4
1.006
-0.004
Seasonal
25
1.010
1.027
1.021
0.921
1.067
12.8
1.006
0.030
Vacant land
23
0.946
0.965
0.939
0.844
1.055
15.5
1.028
-0.033
Commercial
13
0.953
0.952
0.946
0.826
1.096
10.8
1.007
-
Table 2. Residential by neighborhood
Neighborhood
Sales
Median
Mean
Wtd mean
95% low
95% high
COD
PRD
PRB
101 Village - old core
32
1.005
1.006
0.993
0.913
1.118
14.2
1.013
0.020
102 Village - east side
26
0.987
0.991
0.989
0.944
1.057
7.1
1.003
0.022
110 Canal St corridor *
7
1.028
1.033
1.028
0.939
1.212
6.8
1.005
-
120 Ridge Rd corridor
20
1.006
1.005
1.000
0.921
1.075
9.9
1.005
-0.008
130 Orchard Meadows
22
1.007
1.009
1.005
0.974
1.063
4.9
1.003
-0.052
140 Whitbeck Farms
16
0.996
0.985
0.979
0.932
1.076
7.1
1.006
-
150 Rural north
27
0.963
1.003
0.994
0.916
1.080
9.5
1.008
-0.027
160 Rural south
20
0.966
0.966
0.983
0.871
1.096
11.4
0.983
0.126
170 Lakeshore
19
0.985
0.982
0.976
0.904
1.066
7.8
1.006
-
Table 3. Residential by net time-adjusted sale price
Price band
Sales
Median
Mean
Wtd mean
95% low
95% high
COD
PRD
PRB
Under $125,000
63
1.011
1.025
1.018
0.965
1.057
10.7
1.006
-
$125,000 to $199,999
56
0.977
0.970
0.973
0.921
1.017
10.8
0.996
-
$200,000 to $299,999
58
1.002
0.994
0.992
0.971
1.013
6.5
1.002
-
$300,000 and up
12
0.973
0.984
0.980
0.899
1.066
7.5
1.003
-
* Low count, fewer than 10 sales. PRB is run only for Tables 1 and 2, on lines with 20 or more sales.
```

## Pellbrook\_sales\_0723-0625.xlsx

[Open the file](inputs/Pellbrook_sales_0723-0625.xlsx) · Excel workbook, 42 KB

**Sheet: Sales**

| TOWN OF PELLBROOK - SALES FILE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sales dated 7/1/2023 - 6/30/2025.  Exported 3/13/2026 by B. Novak.  2026 Prelim = value run of 3/12/2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Print Key | Location | Prop Class | Nbhd | Yr Blt | Bldg SF | Acres | Style | Sale Date | Sale Price | Pers Prop | Cond | Usable | 2025 AV | 2026 Prelim | Note |
| 061.00-1-2 | 6098 Lake Rd | 270 | 150 | 1983 | 1615 | 5.1 | Manufactured | 2023-07-03 | 84500 |   | A | N | 91800 | 132800 | parent to child |
| 067.00-2-17.3 | 7844 Furnace Rd | 240 | 120 | 1904 | 2215 | 27.5 | Old style | 2023-07-03 | 36000 |   | E | N | 276300 | 382300 | quitclaim |
| 068.11-3-33 | 105 Maple Ave | 210 | 101 | 1874 | 1940 | 0.2 | Cape cod | 2023-07-03 | 54500 |   | A | N | 106900 | 178900 | parent to child |
| 069.05-2-87.2 | 145 Northern Spy Ln | 210 | 130 | 2007 | 2057 | 0.55 | Colonial | 2023-07-06 | 251000 |   | J | Y | 215800 | 320600 |   |
| 058.14-3-82 | 180 Lakeshore Dr | 260 | 170 | 1967 | 998 | 0.28 | Cottage | 2023-07-07 | 169000 |   | J | Y | 107600 | 167000 |   |
| 061.00-1-72 | 4351 Redman Rd | 210 | 150 | 1935 | 2014 | 2.43 | Old style | 2023-07-10 | 134500 |   | A | N | 183700 | 218300 | parent to child |
| 062.00-2-77 | 5450 Fisher Rd | 240 | 150 | 2006 | 1811 | 19.1 | Contemporary | 2023-07-10 | 84000 |   | A | N | 116000 | 147500 | parent to child |
| 072.00-3-54 | 0 Pilgrimport Rd | 322 | 160 |   |   | 50.75 |   | 2023-07-11 | 201900 |   | J | Y | 115000 | 166900 |   |
| 069.06-1-49 | 7 Cortland Cir | 210 | 130 | 2005 | 2448 | 0.42 | Colonial | 2023-07-13 | 347000 |   | J | Y | 278300 | 379800 |   |
| 073.00-2-51 | 3526 Welcher Rd | 270 | 160 | 1999 | 1259 | 4.13 | Manufactured | 2023-07-14 | 95000 |   | J | Y | 91600 | 135400 |   |
| 068.15-3-34 | 154 Fairlane Dr | 210 | 102 | 1957 | 1728 | 0.19 | Split level | 2023-07-17 | 207000 |   | J | Y | 154300 | 210800 |   |
| 069.09-4-3.3 | 23 Haywagon Cir | 210 | 140 | 2013 | 2187 | 0.28 | Colonial | 2023-07-18 | 320500 |   | J | Y | 241100 | 328100 |   |
| 068.16-1-77 | 219 Park Dr | 210 | 102 | 1961 | 1287 | 0.44 | Raised ranch | 2023-07-19 | 136000 |   | J | Y | 112400 | 150700 |   |
| 067.20-4-15.3 | 165 Canal St | 421 | 110 | 1958 | 2608 | 1.2 |   | 2023-07-20 | 176000 | 12000 | J | Y | 118500 | 149100 |   |
| 068.00-3-74 | 0 Furnace Rd | 314 | 120 |   |   | 7.41 |   | 2023-07-20 | 38000 |   | J | Y | 27300 | 40500 |   |
| 072.00-1-35 | 0 Welcher Rd | 314 | 160 |   |   | 1.32 |   | 2023-07-20 | 20000 |   | J | Y | 12900 | 27100 |   |
| 068.12-2-72 | 177 Academy St | 220 | 101 | 1880 | 1950 | 0.19 | Old style | 2023-07-21 | 200000 |   | J | Y | 133700 | 212800 |   |
| 068.11-4-66 | 169 W Main St | 220 | 101 | 1868 | 1553 | 0.13 | Old style | 2023-07-24 | 19000 |   | E | N | 154000 | 111900 | quitclaim |
| 058.17-4-9 | 207 Willow Pt | 260 | 180 | 1920 | 537 | 0.16 | Cottage | 2023-07-25 | 161000 |   | J | Y | 120500 | 197900 |   |
| 058.13-4-30 | 39 Lakeshore Dr | 210 | 170 | 1973 | 2597 | 0.67 | Ranch | 2023-07-27 | 546000 |   | J | Y | 346700 | 481700 |   |
| 072.00-3-59 | 6813 Zurich Rd | 240 | 160 | 1892 | 2942 | 34.5 | Cape cod | 2023-07-27 | 360000 |   | J | Y | 286000 | 431400 |   |
| 068.12-1-84 | 168 Cuyler St | 210 | 101 | 1880 | 1455 | 0.29 | Cape cod | 2023-07-28 | 95000 |   | J | Y | 88100 | 114800 |   |
| 069.10-3-69 | 189 Barn Owl Ln | 311 | 140 |   |   | 0.37 |   | 2023-07-28 | 34000 |   | J | Y | 27200 | 37100 |   |
| 058.17-4-59 | 216 Bayview Ter | 260 | 180 | 1967 | 764 | 0.26 | Cottage | 2023-08-03 | 165000 |   | J | Y | 127300 | 165600 |   |
| 069.10-3-34 | 105 Whitbeck Blvd | 311 | 140 |   |   | 0.24 |   | 2023-08-03 | 50000 |   | J | Y | 38100 | 40300 |   |
| 058.14-4-55 | 194 Lighthouse Ln | 210 | 170 | 1956 | 2415 | 0.7 | Ranch | 2023-08-09 | 220500 |   | D | N | 427600 | 600200 | Co. tax auction |
| 058.14-4-8 | 16 Bluff Point Rd | 210 | 170 | 1925 | 2054 | 0.75 | Colonial | 2023-08-09 | 399400 |   | J | Y | 202300 | 359800 |   |
| 067.00-4-57 | 5268 Townline Rd | 215 | 120 | 1943 | 1590 | 1.01 | Colonial | 2023-08-14 | 24000 |   | E | N | 152500 | 205600 | quitclaim |
| 067.19-4-70 | 205 Lock Rd | 220 | 110 | 1904 | 1698 | 0.43 | Old style | 2023-08-15 | 64500 |   | A | N | 103500 | 157400 | parent to child |
| 068.16-3-43 | 193 Dunham Dr | 210 | 102 | 1974 | 1309 | 0.25 | Split level | 2023-08-15 | 156000 | 2000 | J | Y | 116500 | 180700 |   |
| 058.13-3-83 | 169 Lakeshore Dr | 210 | 170 | 1998 | 1328 | 0.32 | Colonial | 2023-08-16 | 165000 |   | A | N | 149200 | 225800 | parent to child |
| 058.14-2-82.1 | 162 Lighthouse Ln | 210 | 170 | 1951 | 2544 | 0.35 | Cape cod | 2023-08-21 | 600700 |   | J | Y | 409000 | 552400 |   |
| 061.00-2-70 | 7677 Lake Rd | 210 | 150 | 1995 | 1672 | 3.45 | Colonial | 2023-08-21 | 180000 |   | J | Y | 161900 | 196600 |   |
| 067.00-4-84 | 1304 Townline Rd | 210 | 120 | 1987 | 1545 | 1.61 | Contemporary | 2023-08-21 | 138100 |   | J | Y | 97300 | 159700 |   |
| 069.09-1-45 | 0 Whitbeck Blvd | 311 | 140 |   |   | 0.88 |   | 2023-08-21 | 29500 |   | J | Y | 24100 | 34700 |   |
| 058.13-2-19 | 60 Lighthouse Ln | 210 | 170 | 2016 | 1905 | 0.8 | Colonial | 2023-08-25 | 317000 |   | J | Y | 279200 | 324700 |   |
| 069.05-4-86 | 97 Macoun Way | 210 | 130 | 2005 | 2625 | 0.47 | Ranch | 2023-08-25 | 300200 |   | J | Y | 269400 | 363700 |   |
| 072.00-2-15 | 2331 Pilgrimport Rd | 210 | 160 | 1951 | 1672 | 4.62 | Split level | 2023-08-25 | 62000 |   | F | N | 163200 | 231900 | 1/2 int |
| 058.13-3-59 | 36 Lighthouse Ln | 210 | 170 | 1973 | 2527 | 0.43 | Split level | 2023-08-28 | 483000 |   | J | Y | 373700 | 524500 |   |
| 067.00-4-12 | 5737 Furnace Rd | 240 | 120 | 1930 | 1584 | 26.2 | Cape cod | 2023-08-28 | 42000 |   | F | N | 99200 | 126700 | 1/2 int |
| 072.00-3-58 | 7216 Smith Hill Rd | 105 | 160 |   |   | 85.9 |   | 2023-08-28 | 390000 |   | J | Y | 285800 | 418700 |   |
| 061.00-1-52 | 4553 Boller Rd | 120 | 150 | 1910 | 2140 | 93.2 | Old style | 2023-08-29 | 678400 |   | J | Y | 380500 | 581100 |   |
| 068.11-3-41 | 15 N Clinton St | 210 | 101 | 1891 | 1682 | 0.39 | Colonial | 2023-08-30 | 100000 |   | J | Y | 67100 | 92000 |   |
| 062.00-2-81 | 0 Salmon Creek Rd | 322 | 150 |   |   | 12.15 |   | 2023-08-31 | 47600 |   | J | Y | 34800 | 41800 |   |
| 068.12-1-14 | 8 Cuyler St | 210 | 101 | 1886 | 1425 | 0.43 | Old style | 2023-09-01 | 120000 |   | J | Y | 113900 | 144800 |   |
| 069.09-2-57 | 18 Haywagon Cir | 210 | 140 | 2017 | 2308 | 0.42 | Colonial | 2023-09-01 | 330000 |   | J | Y | 257700 | 344800 |   |
| 068.00-2-22 | 4970 Ridge Rd | 240 | 120 | 1987 | 1946 | 23.7 | Colonial | 2023-09-08 | 225500 |   | I | N | 195700 | 328600 | not listed, sold to tenant |
| 068.16-1-78.1 | 10 Fairlane Dr | 210 | 102 | 1952 | 1286 | 0.39 | Cape cod | 2023-09-08 | 210000 |   | I | N | 97000 | 166800 | incl adj lot |
| 058.13-3-9 | 205 Lakeshore Dr | 210 | 170 | 1983 | 1551 | 0.4 | Split level | 2023-09-12 | 303900 |   | J | Y | 223600 | 282800 |   |
| 061.00-1-8 | 5239 Redman Rd | 314 | 150 |   |   | 3.97 |   | 2023-09-12 | 35000 |   | J | Y | 21600 | 23500 |   |
| 067.19-1-47 | 29 Basin St | 433 | 110 | 1985 | 7670 | 1.49 |   | 2023-09-12 | 641300 | 18500 | J | Y | 342300 | 480800 |   |
| 058.14-1-84 | 79 Lakeshore Dr | 210 | 170 | 1970 | 2314 | 0.29 | Ranch | 2023-09-14 | 572000 |   | J | Y | 400600 | 566800 |   |
| 068.12-3-29 | 139 N Clinton St | 210 | 101 | 1878 | 2217 | 0.41 | Old style | 2023-09-14 | 156000 |   | J | Y | 115100 | 186400 |   |
| 068.12-2-4 | 64 Mill St | 215 | 101 | 1872 | 1209 | 0.36 | Cape cod | 2023-09-18 | 81500 |   | J | Y | 74900 | 100000 |   |
| 068.16-3-73 | 236 Catherine St | 210 | 102 | 1963 | 1712 | 0.23 | Ranch | 2023-09-18 | 185000 |   | E | Y | 183600 | 185800 | trustee deed, listed - OK |
| 073.00-2-27 | 4063 Welcher Rd | 210 | 160 | 1991 | 2002 | 5.3 | Contemporary | 2023-09-19 | 210300 |   | J | Y | 131100 | 228000 |   |
| 062.00-2-59 | 5244 Pease Rd | 210 | 150 | 1873 | 3169 | 2.82 | Cape cod | 2023-09-20 | 526000 |   | J | Y | 227900 | 495900 |   |

… (338 more rows in the original file)

**Sheet: Codes**

| Neighborhoods |   |
|---|---|
| 101 | Village - old core |
| 102 | Village - east side |
| 110 | Canal St corridor |
| 120 | Ridge Rd corridor |
| 130 | Orchard Meadows |
| 140 | Whitbeck Farms |
| 150 | Rural north |
| 160 | Rural south |
| 170 | Lakeshore |
| 180 | Salmon Creek Bay (seasonal only) |
| Sale condition (RP-5217) |   |
| A | Sale between relatives or former relatives |
| B | Sale between related companies or partners |
| C | One of the buyers is also a seller |
| D | Buyer or seller is government agency or lending institution |
| E | Deed type not warranty or bargain and sale |
| F | Sale of fractional or less than fee interest |
| G | Significant change in property between taxable status and sale dates |
| H | Sale of business included in sale price |
| I | Other unusual factors |
| J | None |
| Property class (codes in this file) |   |
| 105 | Vacant farmland |
| 112 | Dairy farm |
| 120 | Field crops |
| 151 | Fruit crops |
| 210 | One family year-round |
| 215 | One family w/ accessory apt |
| 220 | Two family |
| 230 | Three family |
| 240 | Rural residence w/ acreage |
| 260 | Seasonal residence |
| 270 | Mobile home |
| 311 | Residential vacant land |
| 312 | Residential land w/ small improvement |
| 314 | Rural vacant, 10 acres or less |
| 322 | Residential vacant, over 10 acres |
| 411 | Apartments |
| 421 | Restaurant |
| 433 | Auto body / repair |
| 449 | Warehouse / storage |
| 482 | Row building |
| 483 | Converted residence |
| 484 | One-story small structure |
| 485 | One-story, multiple occupants |
| 486 | Mini-mart |
| Columns |   |
| Pers Prop | Personal property included in Sale Price, from the RP-5217 |
| Usable | Y = arm's length and usable for ratio work (assessor's call, after review) |
| 2025 AV | 2025 final roll, total assessed value |
| 2026 Prelim | Preliminary 2026 total value, run of 3/12/2026 |
