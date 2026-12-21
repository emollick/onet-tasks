# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026\_reappraisal\_summary.docx

[Open the file](inputs/2026_reappraisal_summary.docx) · Word document, 38 KB

#### San Bernard County Appraisal District

2026 Reappraisal Summary (internal)  
Prepared by Kevin Dunn, Residential, and Kelly Li, Commercial  
March 27, 2026  
Valuation date January 1, 2026. Values posted to the roll March 20, 2026. Notices mail April 15.

##### 1. Residential (Kevin)

No field reappraisal was scheduled in these areas this year, so every parcel carries its 2025 value times an area factor unless an appraiser worked it individually or it has new improvements. The factor goes on land and improvements alike. New houses were priced from the residential cost model and then leveled to the area.

Factors come from the change in median verified sale price, calendar 2024 to calendar 2025, rounded, with judgment where noted.

| Area | Name                     | Parcels | 2024 sales | 2024 median | 2025 sales | 2025 median | Change | 2026 factor |
|------|--------------------------|---------|------------|-------------|------------|-------------|--------|-------------|
| 110  | Courthouse / Old Town    | 905     | 41         | \$182,300   | 44         | \$188,000   | +3.1%  | 1.030       |
| 120  | Pecan Bend               | 1,122   | 33         | \$290,700   | 69         | \$304,030   | +4.6%  | 1.045       |
| 130  | Brazos Crossing          | 948     | 44         | \$346,100   | 55         | \$370,000   | +6.9%  | 1.010       |
| 140  | Live Oak Bayou           | 806     | 45         | \$248,300   | 43         | \$253,500   | +2.1%  | 1.020       |
| 150  | North County Rural       | 163     | 3          | \$371,400   | 4          | \$402,250   | +8.3%  | 1.000       |
| 160  | Lakes of San Bernard     | 1,004   | 49         | \$403,800   | 48         | \$449,000   | +11.2% | 1.110       |
| 170  | Eastside / Mill District | 1,096   | 52         | \$197,300   | 57         | \$201,000   | +1.9%  | 1.020       |

- 110 Courthouse / Old Town. Older stock, condition varies a lot. Nothing unusual.

- 120 Pecan Bend. Two builders are active in the new section (Pecan Bend Sec. 6). 112 houses were finished in 2025.

- 130 Brazos Crossing. Factor held to 1.010 until we finish the field canvass planned for this fall. The median change looked high to me.

- 140 Live Oak Bayou. The county sent its preliminary flood map parcel list in September. The maps are not adopted and the effective maps have not changed, so no adjustment was made. List is in the file.

- 150 North County Rural. Too few sales to set a factor. Left at 1.000.

- 160 Lakes of San Bernard. Largest increase on the roll. We expect a heavy protest load.

- 170 Eastside / Mill District. Mixed area, mill houses up through newer brick. One factor for the whole area, same as prior years.

##### 2. Warehouses and light industrial (Kelly)

74 parcels, cost approach. Our warehouse tables came out of the 2023 cycle, so I brought them forward from January 2023 to January 2026 with the Houston indexes in the Gulf Coast Building Cost Bulletin: 1.136 for Class S and 1.117 for Class C. Each building also took one more year of depreciation. Land was left at 2025 values; there were no land sales that said otherwise.

##### 3. Apartments (Kelly)

22 properties, income approach. Asking rents in our survey were up a little over 3% from 4Q24 to 4Q25, and the model uses 4Q25 asking rents. Vacancy and loss stays at 5%, same as prior years. Expenses are from owners' 2025 operating statements: operating costs, reserves and real estate taxes (2025 market value at the combined rate). Base cap rates are by vintage, from the five sales on the Sales tab, plus a tax load of 1.95%, the combined rate for county, city, school and college. All 22 are inside the same four taxing units. A 12-month lease is standard in this market.

##### 4. Ratio check

2026 value divided by sale price, verified 2025 sales, as recorded.

| Area | Name                     | Sales | Median ratio | COD  |
|------|--------------------------|-------|--------------|------|
| 110  | Courthouse / Old Town    | 44    | 1.006        | 10.2 |
| 120  | Pecan Bend               | 69    | 1.029        | 4.9  |
| 130  | Brazos Crossing          | 55    | 1.001        | 2.2  |
| 140  | Live Oak Bayou           | 43    | 1.003        | 4.8  |
| 150  | North County Rural       | 4     | 0.855        | 13.6 |
| 160  | Lakes of San Bernard     | 48    | 1.030        | 5.8  |
| 170  | Eastside / Mill District | 57    | 1.007        | 9.2  |
| W01  | Warehouses               | 7     | 1.084        | 3.6  |
| M01  | Apartments               | 4     | 1.028        | 2.1  |

All groups fall between 0.90 and 1.10 except 150, which has four sales. 130 has the tightest COD we have ever posted. Warehouses run a little high but on seven sales I would not chase it (KL).

## apartment\_income\_model\_2026.xlsx

[Open the file](inputs/apartment_income_model_2026.xlsx) · Excel workbook, 13 KB

**Sheet: 2026 model**

| 2026 APARTMENT INCOME MODEL |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rent: 4Q25 survey. Vacancy &amp; loss 5%. Expenses from 2025 owner statements. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Acct | Property | Vintage | Year built | Units | Avg unit sf | Rent / month | Potential rent | Vacancy &amp; loss | Other income | Effective gross | Operating exp | Reserves | RE taxes | NOI | Base cap |
| R073593 | Avalon Prairie | A | 2020 | 231 | 951 | 1570 | 4352040 | -217602 | 238392 | 4372830 | 1464078 | 69300 | 542373 | 2297079 | 0.0575 |
| R050960 | Cypress Landing | A | 2022 | 235 | 891 | 1505 | 4244100 | -212205 | 241815 | 4273710 | 1494130 | 70500 | 520533 | 2188547 | 0.0575 |
| R035559 | Lakeshore Station | A | 2019 | 220 | 915 | 1560 | 4118400 | -205920 | 242440 | 4154920 | 1405360 | 66000 | 507370 | 2176190 | 0.0575 |
| R049542 | Parkline 59 | A | 2017 | 232 | 913 | 1610 | 4482240 | -224112 | 258216 | 4516344 | 1485032 | 69600 | 575991 | 2385721 | 0.0575 |
| R078749 | The Harlow at Lakes | A | 2019 | 278 | 958 | 1505 | 5020680 | -251034 | 314696 | 5084342 | 1711090 | 83400 | 644338 | 2645514 | 0.0575 |
| R047126 | The Mercer | A | 2019 | 205 | 889 | 1545 | 3800700 | -190035 | 226730 | 3837395 | 1240455 | 61500 | 481514 | 2053926 | 0.0575 |
| R039843 | Vantage Brazos | A | 2019 | 303 | 946 | 1530 | 5563080 | -278154 | 327543 | 5612469 | 1871934 | 90900 | 688018 | 2961617 | 0.0575 |
| R036826 | Bernard Oaks | B | 2005 | 237 | 884 | 1215 | 3455460 | -172773 | 181305 | 3463992 | 1331940 | 71100 | 380367 | 1680585 | 0.0625 |
| R070893 | Crossing at Mill Creek | B | 2009 | 179 | 844 | 1180 | 2534640 | -126732 | 139441 | 2547349 | 1002937 | 53700 | 287996 | 1202716 | 0.0625 |
| R056228 | Heritage Square | B | 2004 | 177 | 885 | 1200 | 2548800 | -127440 | 133458 | 2554818 | 998811 | 53100 | 278928 | 1223979 | 0.0625 |
| R035289 | Meadow Ridge | B | 1996 | 188 | 827 | 1185 | 2673360 | -133668 | 156604 | 2696296 | 1038136 | 56400 | 297843 | 1303917 | 0.0625 |
| R043818 | Pecan Grove Commons | B | 2003 | 216 | 891 | 1245 | 3227040 | -161352 | 160272 | 3225960 | 1187136 | 64800 | 352736 | 1621288 | 0.0625 |
| R050967 | Stonebridge Trace | B | 2003 | 166 | 886 | 1270 | 2529840 | -126492 | 138444 | 2541792 | 911672 | 49800 | 297999 | 1282321 | 0.0625 |
| R065471 | The Arbors | B | 1996 | 136 | 824 | 1205 | 1966560 | -98328 | 100776 | 1969008 | 721208 | 40800 | 219063 | 987937 | 0.0625 |
| R057843 | Willow Run | B | 2000 | 173 | 837 | 1245 | 2584620 | -129231 | 135459 | 2590848 | 975720 | 51900 | 290199 | 1273029 | 0.0625 |
| R063981 | Casa Linda | C | 1976 | 103 | 790 | 980 | 1211280 | -60564 | 49440 | 1200156 | 493164 | 30900 | 115928 | 560164 | 0.07 |
| R050280 | Colonial House | C | 1968 | 163 | 731 | 955 | 1867980 | -93399 | 78240 | 1852821 | 783704 | 48900 | 167115 | 853102 | 0.07 |
| R052738 | Courtyard Village | C | 1984 | 118 | 775 | 1010 | 1430160 | -71508 | 60298 | 1418950 | 552122 | 35400 | 144046 | 687382 | 0.07 |
| R068956 | Eastgate Manor | C | 1978 | 92 | 818 | 1045 | 1153680 | -57684 | 53360 | 1149356 | 460460 | 27600 | 107835 | 553461 | 0.07 |
| R054795 | Magnolia Gardens | C | 1977 | 84 | 754 | 1070 | 1078560 | -53928 | 49812 | 1074444 | 408576 | 25200 | 108108 | 532560 | 0.07 |
| R031450 | Royal Palms | C | 1981 | 137 | 786 | 1055 | 1734420 | -86721 | 73706 | 1721405 | 654860 | 41100 | 177528 | 847917 | 0.07 |
| R060560 | Sundown Terrace | C | 1979 | 112 | 759 | 1005 | 1350720 | -67536 | 55776 | 1338960 | 541968 | 33600 | 127608 | 635784 | 0.07 |

… (more columns in the original file)

**Sheet: Sales**

| Property | Acct | Vintage | Sale date | Price | Units | Price / unit | NOI after RE taxes | Cap rate |
|---|---|---|---|---|---|---|---|---|
| Vantage Brazos | R039843 | A | 2025-04-30 | 35800000 | 303 | 118152 | 2157000 | 0.0602 |
| Lakeshore Station | R035559 | A | 2025-10-17 | 27775000 | 220 | 126250 | 1534000 | 0.0552 |
| Heritage Square | R056228 | B | 2025-12-19 | 14375000 | 177 | 81215 | 909000 | 0.0633 |
| The Arbors | R065471 | B | 2025-07-11 | 11925000 | 136 | 87684 | 725000 | 0.0608 |
| Royal Palms | R031450 | C | 2026-02-13 | 9225000 | 137 | 67336 | 658000 | 0.0713 |

## apartment\_rent\_survey\_4Q24\_1Q26.xlsx

[Open the file](inputs/apartment_rent_survey_4Q24_1Q26.xlsx) · Excel workbook, 10 KB

**Sheet: Survey**

| Quarter | Property | Vintage | Units | Asking rent | Weeks free (12-mo lease) | Occupancy % |
|---|---|---|---|---|---|---|
| 4Q24 | Avalon Prairie | A | 231 | 1520 | 2 | 93.4 |
| 4Q24 | Cypress Landing | A | 235 | 1460 | 3 | 93.9 |
| 4Q24 | Lakeshore Station | A | 220 | 1525 | 2 | 93.1 |
| 4Q24 | Parkline 59 | A | 232 | 1550 | 2 | 94.6 |
| 4Q24 | The Harlow at Lakes | A | 278 | 1465 | 3 | 94.6 |
| 4Q24 | The Mercer | A | 205 | 1495 | 2 | 93.6 |
| 4Q24 | Vantage Brazos | A | 303 | 1475 | 2 | 94.7 |
| 4Q24 | Bernard Oaks | B | 237 | 1180 | 2 | 93.1 |
| 4Q24 | Crossing at Mill Creek | B | 179 | 1150 | 1 | 93 |
| 4Q24 | Heritage Square | B | 177 | 1170 | 1 | 93.3 |
| 4Q24 | Meadow Ridge | B | 188 | 1145 | 1 | 94.6 |
| 4Q24 | Pecan Grove Commons | B | 216 | 1200 | 2 | 93.1 |
| 4Q24 | Stonebridge Trace | B | 166 | 1235 | 1 | 93.8 |
| 4Q24 | The Arbors | B | 136 | 1160 | 2 | 93.8 |
| 4Q24 | Willow Run | B | 173 | 1200 | 2 | 93.2 |
| 4Q24 | Casa Linda | C | 103 | 955 | 1 | 93.4 |
| 4Q24 | Colonial House | C | 163 | 920 | 1 | 93 |
| 4Q24 | Courtyard Village | C | 118 | 985 | 1 | 94.2 |
| 4Q24 | Eastgate Manor | C | 92 | 1020 | 1 | 94.8 |
| 4Q24 | Magnolia Gardens | C | 84 | 1040 | 0 | 94 |
| 4Q24 | Royal Palms | C | 137 | 1030 | 0 | 94.5 |
| 4Q24 | Sundown Terrace | C | 112 | 975 | 0 | 93.5 |
| 1Q25 | Avalon Prairie | A | 231 | 1530 | 3 | 92.5 |
| 1Q25 | Cypress Landing | A | 235 | 1470 | 4 | 93.1 |
| 1Q25 | Lakeshore Station | A | 220 | 1535 | 3 | 92.2 |
| 1Q25 | Parkline 59 | A | 232 | 1565 | 3 | 93.5 |
| 1Q25 | The Harlow at Lakes | A | 278 | 1475 | 4 | 93.7 |
| 1Q25 | The Mercer | A | 205 | 1510 | 3 | 92.9 |
| 1Q25 | Vantage Brazos | A | 303 | 1485 | 3 | 92.5 |
| 1Q25 | Bernard Oaks | B | 237 | 1185 | 2 | 91.9 |
| 1Q25 | Crossing at Mill Creek | B | 179 | 1155 | 2 | 92.5 |
| 1Q25 | Heritage Square | B | 177 | 1175 | 2 | 92.3 |
| 1Q25 | Meadow Ridge | B | 188 | 1155 | 2 | 94.3 |
| 1Q25 | Pecan Grove Commons | B | 216 | 1210 | 3 | 92.3 |
| 1Q25 | Stonebridge Trace | B | 166 | 1245 | 2 | 93.4 |
| 1Q25 | The Arbors | B | 136 | 1175 | 2 | 92.3 |
| 1Q25 | Willow Run | B | 173 | 1210 | 2 | 92.5 |
| 1Q25 | Casa Linda | C | 103 | 960 | 2 | 92.3 |
| 1Q25 | Colonial House | C | 163 | 930 | 2 | 92.6 |
| 1Q25 | Courtyard Village | C | 118 | 990 | 2 | 93.5 |
| 1Q25 | Eastgate Manor | C | 92 | 1025 | 2 | 93.3 |
| 1Q25 | Magnolia Gardens | C | 84 | 1050 | 1 | 93 |
| 1Q25 | Royal Palms | C | 137 | 1035 | 1 | 93.9 |
| 1Q25 | Sundown Terrace | C | 112 | 980 | 1 | 92.8 |
| 2Q25 | Avalon Prairie | A | 231 | 1545 | 4 | 92.1 |
| 2Q25 | Cypress Landing | A | 235 | 1480 | 4 | 92.8 |
| 2Q25 | Lakeshore Station | A | 220 | 1545 | 4 | 91.7 |
| 2Q25 | Parkline 59 | A | 232 | 1580 | 4 | 92.8 |
| 2Q25 | The Harlow at Lakes | A | 278 | 1485 | 4 | 92.3 |
| 2Q25 | The Mercer | A | 205 | 1520 | 4 | 91.3 |
| 2Q25 | Vantage Brazos | A | 303 | 1500 | 4 | 91.5 |
| 2Q25 | Bernard Oaks | B | 237 | 1195 | 3 | 90.8 |
| 2Q25 | Crossing at Mill Creek | B | 179 | 1165 | 2 | 92.4 |
| 2Q25 | Heritage Square | B | 177 | 1185 | 2 | 91.7 |
| 2Q25 | Meadow Ridge | B | 188 | 1165 | 2 | 93.1 |
| 2Q25 | Pecan Grove Commons | B | 216 | 1220 | 4 | 91.5 |
| 2Q25 | Stonebridge Trace | B | 166 | 1250 | 2 | 92.3 |
| 2Q25 | The Arbors | B | 136 | 1185 | 3 | 90.8 |
| 2Q25 | Willow Run | B | 173 | 1220 | 3 | 92.3 |

… (73 more rows in the original file)

## arb\_calendar\_july\_2026.pdf

[Open the file](inputs/arb_calendar_july_2026.pdf) · PDF, 2 KB

```
San Bernard County Appraisal Review Board
Calendar for the close of the 2026 season   Revised July 1, 2026
Date
Item
Fri, May 15
Records submitted to the ARB; protest deadline
Mon, June 8
Hearings began
Mon, July 6 to Wed, July 8
Hearings, panels 1 and 2 (Area 160 docket)
Thu, July 9 and Fri, July 10
Hearings, panels 1 and 2 (Areas 110 to 150, 170)
Mon, July 13
Hearings, commercial docket
Tue, July 14, noon
Last items to the ARB secretary for the July 16 agenda
Wed, July 15
Make-up hearings
Thu, July 16, 2:00 p.m.
ARB meets to approve the 2026 appraisal records
Fri, July 24
Chief appraiser certifies the roll to the taxing units
Panels sit in the second floor hearing room. Evidence packets go to the owner 14 days ahead as usual.
Michelle Valdez, Chair
```

## county\_floodplain\_letter\_2025-09-08.pdf

[Open the file](inputs/county_floodplain_letter_2025-09-08.pdf) · PDF, 2 KB

```
San Bernard County Engineering
Floodplain Administration
September 8, 2025
San Bernard County Appraisal District
Attn: Kevin Dunn
Re: Preliminary Flood Insurance Rate Maps, panels 0215J, 0220J and 0240J
Kevin,
FEMA released the preliminary maps for these three panels today and we posted them on the county map
viewer this morning. Letters went to every owner on the attached list last Friday, and the open house at the
Live Oak Bayou clubhouse is set for September 18.
The attached file lists each parcel with a structure in preliminary Zone AE. The eff_zone column is the zone
on the map now in effect. The prelim_zone column is the zone on the new map. The base flood elevation is
the preliminary figure in NAVD 88 feet.
The appeal period runs 90 days from the second newspaper notice. We expect final maps no sooner than
early 2027. Until then the effective maps control permits and the mandatory insurance requirement.
Call if the account numbers do not match yours. We used your April file.
Kayla Tesfaye, CFM
Floodplain Administrator
```

## gulf\_coast\_building\_cost\_bulletin\_1Q2026.pdf

[Open the file](inputs/gulf_coast_building_cost_bulletin_1Q2026.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Gulf Coast Building Cost Bulletin
First quarter 2026   Vol. 31 No. 1   Issued February 6, 2026
Index values track the installed cost of labor, material, and contractor overhead and profit for five
construction classes. January 1974 = 100. Quarter values are for the first month of the quarter. To move a
cost between two dates, divide the index at the later date by the index at the date of the cost.
Houston area
Quarter
A  Steel frame
B  Concrete frame C  Masonry / tilt-wall
D  Wood frame
S  Metal building
1Q2023
1,921.5
1,748.1
1,694.8
1,588.7
1,812.4
2Q2023
1,935.5
1,761.2
1,713.1
1,595.3
1,824.6
3Q2023
1,952.2
1,781.9
1,735.3
1,604.8
1,840.4
4Q2023
1,968.8
1,793.4
1,749.7
1,610.4
1,855.1
1Q2024
1,984.2
1,810.4
1,771.3
1,619.3
1,871.6
2Q2024
2,002.6
1,826.2
1,788.8
1,633.9
1,887.6
3Q2024
2,014.4
1,839.0
1,803.9
1,647.3
1,910.9
4Q2024
2,028.6
1,852.8
1,819.1
1,658.5
1,924.1
1Q2025
2,046.9
1,866.2
1,833.6
1,671.5
1,944.7
2Q2025
2,069.8
1,879.3
1,850.9
1,683.7
1,973.8
3Q2025
2,091.4
1,900.1
1,863.6
1,694.4
2,005.9
4Q2025
2,116.5
1,912.6
1,878.5
1,703.1
2,026.6
1Q2026
2,139.6
1,928.8
1,892.7
1,714.0
2,059.1
National average
Quarter
A  Steel frame
B  Concrete frame C  Masonry / tilt-wall
D  Wood frame
S  Metal building
1Q2023
2,038.7
1,854.7
1,798.2
1,685.6
1,923.0
2Q2023
2,057.5
1,876.8
1,818.3
1,695.8
1,943.0
3Q2023
2,077.5
1,895.0
1,845.5
1,708.3
1,964.5
4Q2023
2,097.1
1,914.2
1,867.1
1,720.9
1,979.2
1Q2024
2,119.2
1,934.8
1,893.3
1,732.1
1,999.8
2Q2024
2,138.4
1,954.6
1,912.2
1,749.7
2,025.8
3Q2024
2,156.8
1,968.8
1,931.6
1,768.2
2,046.4
4Q2024
2,177.9
1,988.7
1,951.3
1,783.9
2,064.9
1Q2025
2,199.8
2,008.0
1,973.4
1,801.5
2,091.3
2Q2025
2,229.8
2,030.8
1,995.5
1,817.3
2,130.8
3Q2025
2,251.2
2,046.8
2,014.7
1,832.2
2,157.9
4Q2025
2,288.4
2,069.2
2,033.0
1,844.8
2,189.1
1Q2026
2,312.1
2,088.5
2,050.2
1,860.6
2,226.7

--- page 2 of 2 ---
Quarter notes
Metal buildings again moved more than any other class. Fabricators on the Texas coast report higher steel
coil and panel prices through the second half of 2025, with lead times for frames back to 14 to 18 weeks.
Erection labor was up about 3% over the year.
Tilt-wall and masonry costs rose more slowly. Ready-mix was close to flat from mid-2025 and subcontractor
bids tightened as fewer large distribution buildings started.
Wood frame costs were up less than 3%. Framing lumber fell in the third quarter and recovered by January.
Insurance and permit costs are not in the index.
Local multipliers, 1Q 2026 (national = 1.00)
City
A
B
C
D
S
Houston
0.94
0.93
0.94
0.93
0.95
Beaumont
0.93
0.92
0.93
0.91
0.94
Corpus Christi
0.90
0.90
0.91
0.88
0.92
San Antonio
0.91
0.91
0.91
0.89
0.92
Lake Charles
0.94
0.93
0.94
0.91
0.95
Do not apply a local multiplier on top of the Houston area index. Subscribers may copy tables for internal use.
```

## prelim\_floodplain\_parcels.csv

[Open the file](inputs/prelim_floodplain_parcels.csv) · CSV table, 18 KB

| parcel\_acct | situs | eff\_zone | prelim\_zone | bfe\_prelim\_ft | panel |
|---|---|---|---|---|---|
| R020344 | 8117 Levee Way | X | AE | 68.6 | 48999C0240J |
| R020385 | 972 Huisache St | X | AE | 59.3 | 48999C0215J |
| R020405 | 5571 Yaupon Way | AE | AE | 54.6 | 48999C0215J |
| R020560 | 2804 Fannin Way | AE | AE | 80.5 | 48999C0215J |
| R020571 | 1895 Cottonwood St | AE | AE | 82.6 | 48999C0220J |
| R020665 | 9612 Sorghum Ct | AE | AE | 54.8 | 48999C0215J |
| R020671 | 9016 Plantation Way | X | AE | 72.4 | 48999C0220J |
| R020789 | 3348 Levee Rd | AE | AE | 77.8 | 48999C0220J |
| R021035 | 7253 Bandera St | AE | AE | 75.3 | 48999C0240J |
| R021043 | 3658 Fannin Dr | AE | AE | 82.5 | 48999C0215J |
| R021395 | 1972 Bowie Way | AE | AE | 53.8 | 48999C0240J |
| R021616 | 3618 Depot Ln | AE | AE | 58.2 | 48999C0220J |
| R021843 | 424 Anacua Ln | AE | AE | 50.8 | 48999C0220J |
| R022028 | 476 Burnet St | X | AE | 67.5 | 48999C0215J |
| R022562 | 1174 Laurel St | X | AE | 81.8 | 48999C0240J |
| R022681 | 9581 Bandera Way | X | AE | 67.7 | 48999C0220J |
| R022793 | 841 Bandera Dr | AE | AE | 62.5 | 48999C0220J |
| R023365 | 8708 Pelican Rd | X | AE | 52.8 | 48999C0220J |
| R023901 | 4559 Sorghum Rd | X | AE | 51.9 | 48999C0220J |
| R023918 | 6660 Avenue A Rd | X | AE | 76.8 | 48999C0240J |
| R023978 | 2213 Depot Rd | X | AE | 56.3 | 48999C0215J |
| R024004 | 9591 Gin Cir | AE | AE | 50.6 | 48999C0215J |
| R024027 | 1711 Sandbar Ln | X | AE | 52.4 | 48999C0240J |
| R024092 | 110 Plantation Ct | X | AE | 70.4 | 48999C0215J |
| R024257 | 541 Harvest St | AE | AE | 50.3 | 48999C0220J |
| R024295 | 4508 Milam Cir | X | AE | 51.9 | 48999C0240J |
| R024617 | 7961 Mustang Ct | X | AE | 49.0 | 48999C0215J |
| R024791 | 3085 Rusk Ct | X | AE | 68.9 | 48999C0215J |
| R024894 | 7233 Gin Ct | AE | AE | 54.1 | 48999C0240J |
| R025020 | 8203 Heron St | X | AE | 51.9 | 48999C0240J |
| R025062 | 4376 Crockett St | AE | AE | 62.8 | 48999C0215J |
| R025169 | 3173 Yaupon St | AE | AE | 57.2 | 48999C0215J |
| R025191 | 9326 Sorghum St | X | AE | 70.7 | 48999C0215J |
| R025271 | 2379 Yaupon Cir | AE | AE | 54.3 | 48999C0215J |
| R025458 | 7179 Mesquite Ln | AE | AE | 59.2 | 48999C0215J |
| R025484 | 4222 Palmetto Dr | X | AE | 61.8 | 48999C0240J |
| R025883 | 5324 Palmetto Cir | X | AE | 61.4 | 48999C0240J |
| R026177 | 2845 Bowie Rd | AE | AE | 64.9 | 48999C0215J |
| R026340 | 8233 Yaupon Ct | X | AE | 80.4 | 48999C0240J |
| R026495 | 513 Lamar Ct | X | AE | 73.7 | 48999C0215J |
| R026571 | 4721 Avenue A St | X | AE | 82.4 | 48999C0215J |
| R026835 | 3419 Sycamore St | X | AE | 54.5 | 48999C0215J |
| R026916 | 6387 Old Mill Dr | AE | AE | 57.2 | 48999C0240J |
| R026929 | 3820 Old Mill Ct | X | AE | 69.4 | 48999C0240J |
| R026930 | 935 Palmetto Ct | X | AE | 69.8 | 48999C0215J |
| R027064 | 5698 Sycamore Rd | AE | AE | 53.9 | 48999C0215J |
| R027197 | 6467 Fannin Rd | X | AE | 49.1 | 48999C0220J |
| R027219 | 2346 Lakeshore Cir | AE | AE | 68.1 | 48999C0215J |
| R027346 | 5635 Pecan St | X | AE | 64.9 | 48999C0220J |
| R027398 | 1601 Magnolia Ct | X | AE | 60.9 | 48999C0215J |
| R027557 | 9032 Bluebonnet Dr | AE | AE | 78.3 | 48999C0240J |
| R027921 | 8388 Milam Way | AE | AE | 73.6 | 48999C0240J |
| R027980 | 7498 Bluebonnet St | AE | AE | 68.4 | 48999C0215J |
| R028254 | 3464 Avenue A St | AE | AE | 58.4 | 48999C0215J |
| R028356 | 1450 Houston St | X | AE | 79.6 | 48999C0215J |
| R028361 | 231 Heron Cir | AE | AE | 76.9 | 48999C0240J |
| R028491 | 1956 Crockett Ct | X | AE | 64.0 | 48999C0240J |
| R028746 | 4073 Burnet Rd | X | AE | 51.8 | 48999C0240J |
| R028770 | 7153 Rice Dryer Dr | X | AE | 49.8 | 48999C0215J |

… (345 more rows in the original file)

## roll\_extract\_2026-07-02.csv

[Open the file](inputs/roll_extract_2026-07-02.csv) · CSV table, 715 KB

| acct | situs | area | state\_cd | bldg\_sf | yr\_built | land\_2025 | imp\_2025 | mv\_2025 | appr\_2025 | land\_2026 | imp\_2026 | new\_imp\_2026 | mv\_2026\_notice | val\_source | hs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R020111 | 2926 Magnolia Way | 110 | A1 | 2142 | 1958 | 58660 | 214070 | 272730 | 272730 | 60420 | 220490 | 0 | 280910 | MF | Y |
| R020114 | 7052 Lakeshore Way | 110 | A1 | 1626 | 1939 | 36960 | 154160 | 191120 | 191120 | 38070 | 158780 | 0 | 196850 | MF | Y |
| R020129 | 4039 Palmetto Ct | 170 | A1 | 1463 | 1988 | 40580 | 147930 | 188510 | 188510 | 41390 | 150890 | 0 | 192280 | MF | N |
| R020132 | 5746 Egret Ln | 110 | A1 | 2112 | 1979 | 55940 | 198850 | 254790 | 226950 | 57620 | 204810 | 0 | 262430 | MF | Y |
| R020140 | 278 Bandera Rd | 130 | A1 | 3135 | 2016 | 101710 | 364160 | 465870 | 465870 | 102730 | 432860 | 0 | 535590 | SR | N |
| R020145 | 7751 Travis Ct | 110 | A1 | 1233 | 1963 | 23860 | 106960 | 130820 | 130820 | 24580 | 110160 | 0 | 134740 | MF | N |
| R020146 | 1749 Caney Rd | 120 | A1 | 2366 | 2019 | 58620 | 278730 | 337350 | 337350 | 61260 | 291270 | 0 | 352530 | MF | Y |
| R020164 | 7182 Bandera Way | 140 | A1 | 2138 | 1979 | 54670 | 196680 | 251350 | 251350 | 55760 | 200620 | 0 | 256380 | MF | Y |
| R020176 | 333 Avenue A Dr | 140 | A1 | 2343 | 1989 | 57600 | 254440 | 312040 | 312040 | 58750 | 259530 | 0 | 318280 | MF | N |
| R020184 | 2949 Heron Ln | 160 | A1 | 3697 | 2008 | 106900 | 380800 | 487700 | 419100 | 118660 | 422690 | 0 | 541350 | MF | Y |
| R020202 | 979 Mustang Ct | 170 | A1 | 1857 | 1957 | 33750 | 138940 | 172690 | 172690 | 34420 | 141720 | 0 | 176140 | MF | N |
| R020216 | 1844 Lamar St | 120 | A1 | 2444 | 2018 | 66120 | 290130 | 356250 | 290780 | 69100 | 303180 | 0 | 372280 | MF | Y |
| R020228 | 8509 Fannin Way | 120 | A1 | 1769 | 2021 | 53130 | 211150 | 264280 | 264280 | 55520 | 202950 | 0 | 258470 | SR | Y |
| R020236 | 4888 Bluebonnet Ln | 120 | A1 | 1463 | 2020 | 37410 | 154690 | 192100 | 192100 | 39090 | 161650 | 0 | 200740 | MF | N |
| R020239 | 3101 Houston Ct | 140 | A1 | 1777 | 2001 | 38260 | 178300 | 216560 | 216560 | 39030 | 181860 | 0 | 220890 | MF | Y |
| R020250 | 6338 Laurel Way | 170 | A1 | 1663 | 1995 | 37850 | 149320 | 187170 | 144740 | 38610 | 152300 | 0 | 190910 | MF | Y |
| R020257 | 1090 Anacua Way | 170 | A1 | 1243 | 1998 | 21640 | 95410 | 117050 | 117050 | 22070 | 97320 | 0 | 119390 | MF | N |
| R020294 | 8679 Railroad Ln | 120 | A1 | 1983 | 2015 | 44260 | 178900 | 223160 | 223160 | 46250 | 186950 | 0 | 233200 | MF | N |
| R020303 | 715 Laurel Cir | 120 | A1 | 1845 | 2014 | 62430 | 244880 | 307310 | 277360 | 65240 | 255900 | 0 | 321140 | MF | Y |
| R020324 | 4172 Fannin Ct | 150 | A1 | 4270 | 1982 | 313090 | 436170 | 749260 | 749260 | 313090 | 436170 | 0 | 749260 | MF | Y |
| R020344 | 8117 Levee Way | 140 | A1 | 1792 | 2000 | 45010 | 179780 | 224790 | 224790 | 45910 | 183380 | 0 | 229290 | MF | Y |
| R020348 | 6204 Huisache St | 130 | A1 | 3075 | 2019 | 84630 | 332200 | 416830 | 416830 | 85480 | 335520 | 0 | 421000 | MF | Y |
| R020383 | 6755 Gin Cir | 110 | A1 | 2073 | 1969 | 54260 | 213130 | 267390 | 252670 | 55890 | 219520 | 0 | 275410 | MF | Y |
| R020385 | 972 Huisache St | 140 | A1 | 1381 | 1981 | 31700 | 134050 | 165750 | 165750 | 32330 | 136730 | 0 | 169060 | MF | Y |
| R020391 | 833 Bowie Dr | 130 | A1 | 2657 | 2002 | 67440 | 303230 | 370670 | 345360 | 68110 | 306270 | 0 | 374380 | MF | Y |
| R020394 | 6945 Dewberry St | 160 | A1 | 3114 | 2010 | 103370 | 392590 | 495960 | 495960 | 114740 | 435780 | 0 | 550520 | MF | Y |
| R020405 | 5571 Yaupon Way | 150 | A1 | 1948 | 1976 | 88060 | 145020 | 233080 | 233080 | 88060 | 145020 | 0 | 233080 | MF | N |
| R020416 | 9731 Burnet Ln | 120 | A1 | 1706 | 2011 | 46020 | 191980 | 238000 | 205970 | 48090 | 200620 | 0 | 248710 | MF | Y |
| R020431 | 1747 Lakeshore Rd | 170 | A1 | 1715 | 1964 | 42120 | 156820 | 198940 | 174290 | 42960 | 159960 | 0 | 202920 | MF | Y |
| R020435 | 656 Railroad St | 170 | A1 | 1878 | 1969 | 41520 | 148820 | 190340 | 172750 | 42350 | 151800 | 0 | 194150 | MF | Y |
| R020439 | 7523 Yaupon St | 110 | A1 | 771 | 1973 | 13800 | 57900 | 71700 | 71700 | 14210 | 59640 | 0 | 73850 | MF | N |
| R020445 | 279 Dewberry Dr | 140 | A1 | 1768 | 2006 | 52640 | 201770 | 254410 | 194790 | 53690 | 205810 | 0 | 259500 | MF | Y |
| R020447 | 8930 Sorghum Cir | 160 | A1 | 2461 | 2004 | 61690 | 290910 | 352600 | 352600 | 68480 | 322910 | 0 | 391390 | MF | Y |
| R020451 | 7679 Huisache Dr | 120 | A1 | 1902 | 2008 | 57610 | 225330 | 282940 | 258220 | 60200 | 235470 | 0 | 295670 | MF | Y |
| R020458 | 516 Harvest Ln | 160 | A1 | 3128 | 2014 | 70160 | 289920 | 360080 | 360080 | 77880 | 321810 | 0 | 399690 | MF | N |
| R020469 | 3942 Harvest Dr | 120 | A1 | 2095 | 1999 | 51810 | 206730 | 258540 | 258540 | 54140 | 216030 | 0 | 270170 | MF | Y |
| R020483 | 439 Sorghum Way | 160 | A1 | 2691 | 2019 | 79320 | 331670 | 410990 | 410990 | 88050 | 368150 | 0 | 456200 | MF | N |
| R020495 | 9203 Rice Dryer Cir | 130 | A1 | 2096 | 2013 | 61870 | 242110 | 303980 | 303980 | 62490 | 244530 | 0 | 307020 | MF | Y |
| R020514 | 8220 Rice Dryer Cir | 170 | A1 | 2884 | 1978 | 71810 | 311400 | 383210 | 367180 | 73250 | 317620 | 0 | 390870 | MF | Y |
| R020523 | 5173 Burnet Cir | 160 | A1 | 2896 | 2007 | 99670 | 353470 | 453140 | 453140 | 110630 | 392360 | 0 | 502990 | MF | Y |
| R020535 | 9682 Sycamore Cir | 170 | A1 | 2850 | 1981 | 87670 | 349100 | 436770 | 436770 | 89420 | 356090 | 0 | 445510 | MF | N |
| R020546 | 4858 Sandbar Cir | 170 | A1 | 2065 | 2001 | 51360 | 183040 | 234400 | 187890 | 52390 | 186700 | 0 | 239090 | MF | Y |
| R020548 | 557 Sandbar Dr | 160 | A1 | 3224 | 2018 | 98610 | 369640 | 468250 | 468250 | 109460 | 410300 | 0 | 519760 | MF | N |
| R020549 | 3815 Rice Dryer Rd | 170 | A1 | 2279 | 1963 | 56590 | 219940 | 276530 | 276530 | 57720 | 224340 | 0 | 282060 | MF | N |
| R020551 | 8292 Sycamore Cir | 120 | A1 | 1858 | 2000 | 51500 | 195610 | 247110 | 208410 | 53820 | 204410 | 0 | 258230 | MF | Y |
| R020559 | 6147 Depot Cir | 120 | A1 | 2076 | 2018 | 48920 | 203580 | 252500 | 252500 | 51120 | 212740 | 0 | 263860 | MF | Y |
| R020560 | 2804 Fannin Way | 140 | A1 | 2341 | 2006 | 58840 | 248640 | 307480 | 263580 | 60020 | 253610 | 0 | 313630 | MF | Y |
| R020561 | 8912 Mesquite Way | 110 | A1 | 1910 | 1974 | 38650 | 186260 | 224910 | 224910 | 39810 | 191850 | 0 | 231660 | MF | N |
| R020571 | 1895 Cottonwood St | 170 | A1 | 1767 | 1961 | 33890 | 156570 | 190460 | 173660 | 34570 | 159700 | 0 | 194270 | MF | Y |
| R020582 | 5825 Gin Ln | 160 | A1 | 2610 | 2017 | 77230 | 355850 | 433080 | 433080 | 85730 | 394990 | 0 | 480720 | MF | Y |
| R020589 | 2343 Old Mill Way | 110 | A1 | 1746 | 1943 | 41670 | 191060 | 232730 | 232730 | 42920 | 196790 | 0 | 239710 | MF | Y |
| R020593 | 9183 Bowie Cir | 110 | A1 | 1913 | 1957 | 45960 | 218010 | 263970 | 203060 | 47340 | 224550 | 0 | 271890 | MF | Y |
| R020607 | 8130 Caney Rd | 160 | A1 | 3379 | 2009 | 118450 | 429900 | 548350 | 548350 | 131480 | 477190 | 0 | 608670 | MF | Y |
| R020623 | 2889 Longhorn St | 130 | A1 | 2243 | 2019 | 49740 | 238720 | 288460 | 288460 | 50240 | 241100 | 0 | 291340 | MF | N |
| R020625 | 3345 Sycamore Ct | 160 | A1 | 2879 | 2012 | 101270 | 393380 | 494650 | 494650 | 112410 | 436650 | 0 | 549060 | MF | Y |
| R020627 | 970 Laurel Ct | 160 | A1 | 2209 | 2015 | 64430 | 249790 | 314220 | 294800 | 71520 | 277260 | 0 | 348780 | MF | Y |
| R020629 | 1609 Heron Ln | 170 | A1 | 2154 | 1995 | 49140 | 206340 | 255480 | 217130 | 50120 | 210470 | 0 | 260590 | MF | Y |
| R020646 | 4243 Cottonwood Cir | 170 | A1 | 1740 | 1968 | 35900 | 159760 | 195660 | 195660 | 36620 | 162950 | 0 | 199570 | MF | N |
| R020652 | 9084 Palmetto Dr | 130 | A1 | 2867 | 2002 | 81950 | 343970 | 425920 | 352310 | 82770 | 347410 | 0 | 430180 | MF | Y |

… (6,081 more rows and more columns in the original file)

## roll\_layout.txt

[Open the file](inputs/roll_layout.txt) · text, 2 KB

```
SAN BERNARD COUNTY APPRAISAL DISTRICT
CAMA EXTRACT LAYOUT   roll_extract_2026-07-02.csv   run 07/02/2026 16:52
Areas 110-170 single-family, W01 warehouse/light industrial, M01 apartments
------------------------------------------------------------------------------
acct               account number
situs              property address
area               appraisal area
state_cd           Comptroller category  A1 single-family  B1 multifamily  F1 commercial/ind.
bldg_sf            building or living area, sq ft
yr_built           year built
land_2025          2025 land, market
imp_2025           2025 improvements, market
mv_2025            2025 certified market value
appr_2025          2025 certified appraised value
land_2026          2026 land, market, as noticed
imp_2026           2026 improvements, market, as noticed
new_imp_2026       part of imp_2026 that is new since 1/1/2025
mv_2026_notice     2026 market value as noticed April 15, 2026
val_source         MF  2025 value x area factor
                   SR  set by an appraiser on individual review
                   NC  new construction or addition
                   CS  cost schedule
                   IN  income model
hs                 homestead exemption on file for 2026 (Y/N)
limit_cd           HS10  homestead limitation applies for 2026
                   NH20  non-homestead limitation applies for 2026
                   blank no limitation for 2026
protest_status     NONE     no protest
                   OPEN     filed, not heard or settled
                   SETTLED  signed settlement with owner or agent
                   ORDER    ARB order issued
mv_2026_current    2026 market value on the roll today
appr_2026_current  2026 appraised value on the roll today, before exemptions

Values rounded to $10.
```

## sales\_jan2025\_jun2026.xlsx

[Open the file](inputs/sales_jan2025_jun2026.xlsx) · Excel workbook, 39 KB

**Sheet: Sales**

| Sale ID | Acct | Situs | Area | Sale date | Sale price | Seller-paid | Sale type | Valid | Source | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| 25-1000 | R076545 | 4017 Plantation Cir | 170 | 2025-01-06 | 178000 | 2700 | Resale | V | MLS |   |
| 25-1003 | R028058 | 2891 Pelican Rd | 140 | 2025-01-09 | 271000 | 0 | Resale | V | MLS |   |
| 25-1006 | R031147 | 2678 Yaupon Cir | 130 | 2025-01-13 | 292500 | 0 | Resale | V | MLS |   |
| 25-1009 | R032454 | 9202 Avenue A St | 140 | 2025-01-13 | 252500 | 0 | Resale | V | MLS |   |
| 25-1012 | R038887 | 5783 Dewberry Dr | 160 | 2025-01-14 | 450000 | 3800 | Resale | V | Fee appraiser |   |
| 25-1015 | R067487 | 4483 Houston Ln | 160 | 2025-01-15 | 469500 | 0 | Resale | V | MLS |   |
| 25-1018 | R020705 | 7053 Gin Rd | 160 | 2025-01-16 | 547500 | 5100 | Resale | V | MLS |   |
| 25-1021 | R029374 | 3298 Railroad St | 130 | 2025-01-16 | 317000 | 6350 | Resale | V | Buyer letter |   |
| 25-1024 | R049084 | 2714 Palmetto Cir | 140 | 2025-01-16 | 182500 | 3950 | Resale | V | Buyer letter |   |
| 25-1027 | R027126 | 5713 Levee Rd | 160 | 2025-01-17 | 348500 | 0 | Resale | R | MLS | Foreclosure / REO |
| 25-1030 | R074406 | 8336 Huisache Rd | 170 | 2025-01-17 | 206500 | 0 | Resale | V | MLS |   |
| 25-1033 | R070804 | 1481 Egret Ct | 130 | 2025-01-20 | 226500 | 0 | Resale | V | MLS |   |
| 25-1036 | R055498 | 1681 Old Mill Dr | 170 | 2025-01-21 | 414000 | 7100 | Resale | V | Closing stmt |   |
| 25-1039 | R046783 | 3239 Harvest Rd | 130 | 2025-01-29 | 378500 | 0 | Resale | V | MLS |   |
| 25-1042 | R077881 | 2708 Harvest St | 130 | 2025-01-29 | 129500 | 0 | Resale | R | Deed + letter | Foreclosure / REO |
| 25-1045 | R032963 | 6896 Bowie Ln | 140 | 2025-01-29 | 149000 | 0 | Resale | P | Buyer letter | Partial interest |
| 25-1048 | R066762 | 156 Pecan Ln | 140 | 2025-01-31 | 258500 | 0 | Resale | V | Buyer letter |   |
| 25-1051 | R034778 | 7958 Mesquite Dr | 110 | 2025-01-31 | 237000 | 4650 | Resale | V | MLS |   |
| 25-1054 | R045057 | 4718 Mesquite St | 170 | 2025-01-31 | 165000 | 0 | Resale | V | MLS |   |
| 25-1057 | R062265 | 586 Longhorn Cir | 110 | 2025-02-03 | 183500 | 0 | Resale | V | MLS |   |
| 25-1060 | R055916 | 8604 Huisache Way | 110 | 2025-02-05 | 186000 | 0 | Resale | V | Closing stmt |   |
| 25-1063 | R040819 | 4324 Caney Rd | 170 | 2025-02-06 | 301000 | 0 | Resale | V | Buyer letter |   |
| 25-1066 | R038369 | 9460 Sandbar Rd | 120 | 2025-02-10 | 104000 | 0 | Resale | R | Buyer letter | Foreclosure / REO |
| 25-1069 | R048414 | 4616 Crockett Cir | 130 | 2025-02-10 | 484500 | 12200 | Resale | V | MLS |   |
| 25-1072 | R052854 | 4593 Heron Rd | 160 | 2025-02-10 | 349500 | 10300 | Resale | V | MLS |   |
| 25-1075 | R021264 | 9172 Yaupon Ln | 130 | 2025-02-11 | 341000 | 0 | Resale | V | Closing stmt |   |
| 25-1078 | R065004 | 3482 Yaupon Ln | 130 | 2025-02-12 | 373000 | 0 | Resale | V | MLS |   |
| 25-1081 | R045230 | 8551 Dewberry Rd | 160 | 2025-02-12 | 393500 | 0 | Resale | V | MLS |   |
| 25-1084 | R072440 | 493 Yaupon Ln | 130 | 2025-02-14 | 325500 | 0 | Resale | V | MLS |   |
| 25-1087 | R062058 | 9566 Harvest Cir | 120 | 2025-02-17 | 302000 | 0 | Resale | V | Buyer letter |   |
| 25-1090 | R070891 | 921 Harvest Ln | 110 | 2025-02-17 | 131500 | 0 | Resale | V | MLS |   |
| 25-1093 | R030255 | 3693 Fannin Ln | 110 | 2025-02-17 | 118000 | 0 | Resale | P | MLS | Partial interest |
| 25-1096 | R042590 | 9527 Bluebonnet Ct | 120 | 2025-02-18 | 233000 | 0 | Resale | V | Closing stmt |   |
| 25-1099 | R077901 | 6723 Depot Dr | 160 | 2025-02-19 | 443000 | 0 | Resale | V | MLS |   |
| 25-1102 | R060890 | 1622 Pecan Cir | 150 | 2025-02-21 | 286500 | 0 | Resale | V | Fee appraiser |   |
| 25-1105 | R060357 | 8099 Houston St | 160 | 2025-02-24 | 579500 | 0 | Resale | V | Closing stmt |   |
| 25-1108 | R032426 | 1084 Dewberry Way | 140 | 2025-02-24 | 247000 | 0 | Resale | V | Buyer letter |   |
| 25-1111 | R024392 | 8053 Dewberry Dr | 130 | 2025-02-25 | 184500 | 0 | Resale | V | Buyer letter |   |
| 25-1114 | R077691 | 3764 Longhorn Ct | 170 | 2025-03-03 | 104000 | 0 | Resale | V | MLS |   |
| 25-1117 | R021265 | 1227 Egret Rd | 160 | 2025-03-03 | 423000 | 0 | Resale | V | MLS |   |
| 25-1120 | R063270 | 5035 Depot Dr | 110 | 2025-03-03 | 87500 | 0 | Resale | V | MLS |   |
| 25-1123 | R066112 | 3311 Bandera Dr | 130 | 2025-03-04 | 562000 | 12500 | Resale | V | MLS |   |
| 25-1126 | R044167 | 1089 Burnet Dr | 130 | 2025-03-05 | 194000 | 0 | Resale | M | MLS | Multi-parcel, not allocated |
| 25-1129 | R020607 | 8130 Caney Rd | 160 | 2025-03-05 | 531000 | 0 | Resale | V | MLS |   |
| 25-1132 | R053564 | 5545 Sycamore St | 120 | 2025-03-06 | 179000 | 0 | Resale | V | MLS |   |
| 25-1135 | R070009 | 9577 Bowie Rd | 160 | 2025-03-10 | 372000 | 0 | Resale | V | MLS |   |
| 25-1138 | R024285 | 7812 Bluebonnet Cir | 170 | 2025-03-10 | 191000 | 0 | Resale | V | MLS |   |
| 25-1141 | R067315 | 5350 Yaupon Rd | 170 | 2025-03-10 | 244500 | 0 | Resale | F | MLS | Family transfer |
| 25-1144 | R024302 | 9495 Bluebonnet Ct | 170 | 2025-03-10 | 149500 | 0 | Resale | V | MLS |   |
| 25-1147 | R020559 | 6147 Depot Cir | 120 | 2025-03-10 | 118000 | 0 | Resale | R | Buyer letter | Foreclosure / REO |
| 25-1150 | R024442 | 8371 Longhorn Ln | 140 | 2025-03-12 | 241500 | 0 | Resale | V | MLS |   |
| 25-1153 | R075842 | 5338 Sandbar Ln | 110 | 2025-03-17 | 286500 | 0 | Resale | V | MLS |   |
| 25-1156 | R067148 | 4645 Milam Rd | 110 | 2025-03-17 | 183000 | 0 | Resale | V | MLS |   |
| 25-1159 | R050994 | 9839 Longhorn Way | 120 | 2025-03-17 | 201500 | 0 | Resale | V | Buyer letter |   |
| 25-1162 | R050580 | 3681 Huisache Ct | 120 | 2025-03-17 | 377500 | 7000 | Resale | V | MLS |   |
| 25-1165 | R057266 | 2760 Houston Ct | 140 | 2025-03-17 | 208000 | 0 | Resale | P | Deed + letter | Partial interest |
| 25-1168 | R021940 | 1887 Plantation Ln | 110 | 2025-03-18 | 160000 | 0 | Resale | V | MLS |   |
| 25-1171 | R028132 | 5410 Caney Dr | 170 | 2025-03-20 | 331500 | 3350 | Resale | V | MLS |   |
| 25-1174 | R073750 | 9668 Sandbar Way | 110 | 2025-03-20 | 207000 | 0 | Resale | V | MLS |   |

… (474 more rows in the original file)

**Sheet: Codes**

| Code | Meaning |
|---|---|
| V | Verified, arm's length, usable |
| F | Family or related-party transfer |
| R | Foreclosure or lender resale |
| M | Multiple parcels, price not allocated |
| P | Partial interest |
| E | Estate sale, not exposed to market |
| Seller-paid | Dollars paid by seller toward buyer closing costs, rate buydowns or other incentives, included in Sale price |

## warehouse\_cost\_tables\_and\_cards.xlsx

[Open the file](inputs/warehouse_cost_tables_and_cards.xlsx) · Excel workbook, 16 KB

**Sheet: Tables**

| WAREHOUSE / LIGHT INDUSTRIAL COST TABLES |   |   |   |
|---|---|---|---|
| Rev. 2   Unit costs at January 2025 cost level, San Bernard County |   |   |   |
| Class | Description | Grade | Base \$/sf |
| S | Pre-engineered metal | Low | 46.5 |
| S | Pre-engineered metal | Average | 56.25 |
| S | Pre-engineered metal | Good | 68 |
| C | Tilt-wall / masonry | Low | 61 |
| C | Tilt-wall / masonry | Average | 73.5 |
| C | Tilt-wall / masonry | Good | 88.75 |
| Size multiplier |   |   |   |
| 0 - 9,999 sf |   |   | 1.14 |
| 10,000 - 19,999 sf |   |   | 1.06 |
| 20,000 - 39,999 sf |   |   | 1 |
| 40,000 - 79,999 sf |   |   | 0.94 |
| 80,000 sf and up |   |   | 0.89 |
| Eave height multiplier |   |   |   |
| 1.000 at 20 ft, plus or minus 0.015 per foot |   |   |   |
| Office finish |   |   |   |
| Add \$38.00 per sf of office area, no size or height multiplier |   |   |   |
| RCN = floor area x base x size x height + office finish. Improvement value = RCN x cost factor x (1 - depreciation), rounded to \$10. |   |   |   |

**Sheet: Depreciation**

| Effective age | Pct depreciation |
|---|---|
| 0 | 0 |
| 1 | 0.01 |
| 2 | 0.02 |
| 3 | 0.03 |
| 4 | 0.04 |
| 5 | 0.05 |
| 6 | 0.07 |
| 7 | 0.09 |
| 8 | 0.11 |
| 9 | 0.13 |
| 10 | 0.15 |
| 11 | 0.17 |
| 12 | 0.19 |
| 13 | 0.21 |
| 14 | 0.23 |
| 15 | 0.25 |
| 16 | 0.27 |
| 17 | 0.29 |
| 18 | 0.31 |
| 19 | 0.33 |
| 20 | 0.35 |
| 21 | 0.37 |
| 22 | 0.39 |
| 23 | 0.41 |
| 24 | 0.43 |
| 25 | 0.45 |
| 26 | 0.47 |
| 27 | 0.49 |
| 28 | 0.51 |
| 29 | 0.53 |
| 30 | 0.55 |
| 31 | 0.57 |
| 32 | 0.59 |
| 33 | 0.61 |
| 34 | 0.63 |
| 35 | 0.65 |
| 36 | 0.67 |
| 37 | 0.68 |
| 38 | 0.69 |
| 39 | 0.7 |

**Sheet: Cost cards**

| Acct | Class | Grade | Floor sf | Eave ft | Office sf | Year built | Effective year | Site sf | RCN from tables | Depr 2025 | Cost factor 2025 | Impr 2025 | Depr 2026 | Cost factor 2026 | Impr 2026 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R021160 | C | G | 53400 | 20 | 7130 | 2002 | 2002 | 173800 | 4725835 | 0.41 | 1 | 2788240 | 0.43 | 1.117 | 3008890 |
| R021568 | C | G | 35850 | 18 | 2050 | 2020 | 2021 | 158400 | 3164137 | 0.04 | 1 | 3037570 | 0.05 | 1.117 | 3357620 |
| R021944 | S | A | 37100 | 24 | 2520 | 1984 | 1995 | 174100 | 2307848 | 0.55 | 1 | 1038530 | 0.57 | 1.136 | 1127340 |
| R022280 | S | A | 13700 | 20 | 970 | 2018 | 2018 | 48700 | 853722 | 0.09 | 1 | 776890 | 0.11 | 1.136 | 863150 |
| R022886 | S | A | 10950 | 14 | 480 | 2013 | 2013 | 35700 | 612373 | 0.19 | 1 | 496020 | 0.21 | 1.136 | 549570 |
| R024035 | S | A | 18950 | 24 | 1160 | 1984 | 1990 | 91000 | 1241767 | 0.65 | 1 | 434620 | 0.67 | 1.136 | 465510 |
| R024498 | S | G | 33750 | 18 | 3730 | 1999 | 2020 | 152200 | 2367890 | 0.05 | 1 | 2249500 | 0.07 | 1.136 | 2501630 |
| R027162 | C | L | 43250 | 30 | 5180 | 1988 | 1994 | 174900 | 3048788 | 0.57 | 1 | 1310980 | 0.59 | 1.117 | 1396250 |
| R029072 | S | L | 17800 | 14 | 2510 | 1986 | 1990 | 85300 | 893779 | 0.65 | 1 | 312820 | 0.67 | 1.136 | 335060 |
| R029199 | S | A | 19100 | 14 | 1850 | 1979 | 2016 | 98000 | 1106642 | 0.13 | 1 | 962780 | 0.15 | 1.136 | 1068570 |
| R029704 | S | A | 37300 | 24 | 1900 | 1985 | 2003 | 189000 | 2296212 | 0.39 | 1 | 1400690 | 0.41 | 1.136 | 1539010 |
| R029882 | C | A | 14600 | 30 | 1770 | 2017 | 2017 | 52600 | 1375369 | 0.11 | 1 | 1224080 | 0.13 | 1.117 | 1336570 |
| R030841 | S | G | 10150 | 28 | 880 | 2006 | 2006 | 44600 | 852845 | 0.33 | 1 | 571410 | 0.35 | 1.136 | 629740 |
| R031438 | S | A | 14250 | 16 | 1160 | 2008 | 2008 | 58500 | 842757 | 0.29 | 1 | 598360 | 0.31 | 1.136 | 660590 |
| R031486 | C | A | 9750 | 24 | 1470 | 1978 | 2007 | 47100 | 921830 | 0.31 | 1 | 636060 | 0.33 | 1.117 | 689890 |
| R032281 | S | L | 31750 | 16 | 1720 | 2014 | 2014 | 163700 | 1453152 | 0.17 | 1 | 1206120 | 0.19 | 1.136 | 1337130 |
| R032340 | C | A | 41050 | 28 | 6250 | 1989 | 1995 | 155400 | 3413982 | 0.55 | 1 | 1536290 | 0.57 | 1.117 | 1639770 |
| R032569 | C | A | 20600 | 24 | 1840 | 2005 | 2005 | 86600 | 1674866 | 0.35 | 1 | 1088660 | 0.37 | 1.117 | 1178620 |
| R032571 | S | A | 56450 | 20 | 5440 | 2013 | 2019 | 280500 | 3191514 | 0.07 | 1 | 2968110 | 0.09 | 1.136 | 3299260 |
| R034632 | C | G | 24500 | 28 | 3010 | 1993 | 1993 | 97200 | 2549680 | 0.59 | 1 | 1045370 | 0.61 | 1.117 | 1110720 |
| R035245 | C | A | 19500 | 28 | 1030 | 1995 | 2017 | 95800 | 1740694 | 0.11 | 1 | 1549220 | 0.13 | 1.117 | 1691590 |
| R035253 | C | A | 6600 | 24 | 620 | 1993 | 1993 | 30300 | 609755 | 0.59 | 1 | 250000 | 0.61 | 1.117 | 265630 |
| R035295 | C | A | 13250 | 18 | 1450 | 1991 | 2022 | 47300 | 1056438 | 0.03 | 1 | 1024740 | 0.04 | 1.117 | 1132840 |
| R035888 | C | A | 92250 | 24 | 12640 | 2016 | 2016 | 397300 | 6876926 | 0.13 | 1 | 5982930 | 0.15 | 1.117 | 6529300 |
| R036022 | C | A | 62500 | 20 | 5260 | 1977 | 2021 | 268200 | 4518005 | 0.04 | 1 | 4337280 | 0.05 | 1.117 | 4794280 |
| R038066 | S | L | 48650 | 18 | 6500 | 2003 | 2003 | 237100 | 2309697 | 0.39 | 1 | 1408920 | 0.41 | 1.136 | 1548050 |
| R039225 | C | G | 29300 | 18 | 2670 | 2022 | 2022 | 138600 | 2623824 | 0.03 | 1 | 2545110 | 0.04 | 1.117 | 2813580 |
| R039735 | C | A | 22250 | 18 | 2830 | 1996 | 1998 | 111400 | 1693854 | 0.49 | 1 | 863870 | 0.51 | 1.117 | 927100 |
| R040596 | S | A | 16950 | 18 | 920 | 1996 | 2007 | 66200 | 1015284 | 0.31 | 1 | 700550 | 0.33 | 1.136 | 772750 |
| R041058 | C | A | 47100 | 18 | 2790 | 2000 | 2000 | 205000 | 3262535 | 0.45 | 1 | 1794390 | 0.47 | 1.117 | 1931450 |
| R041344 | S | G | 56750 | 16 | 8370 | 1984 | 2007 | 252900 | 3727872 | 0.31 | 1 | 2572230 | 0.33 | 1.136 | 2837360 |
| R042928 | S | A | 30300 | 16 | 2490 | 2005 | 2016 | 114000 | 1696732 | 0.13 | 1 | 1476160 | 0.15 | 1.136 | 1638360 |
| R043126 | C | A | 47150 | 24 | 6860 | 1979 | 1990 | 178800 | 3713729 | 0.65 | 1 | 1299810 | 0.67 | 1.117 | 1368920 |
| R043136 | S | A | 20250 | 16 | 1360 | 2004 | 2004 | 105200 | 1122399 | 0.37 | 1 | 707110 | 0.39 | 1.136 | 777780 |
| R043165 | C | A | 25250 | 24 | 3490 | 2001 | 2001 | 110700 | 2099848 | 0.43 | 1 | 1196910 | 0.45 | 1.117 | 1290040 |
| R043351 | S | L | 24050 | 28 | 2320 | 1980 | 2000 | 95900 | 1340684 | 0.45 | 1 | 737380 | 0.47 | 1.136 | 807200 |
| R047639 | C | L | 6550 | 24 | 860 | 2009 | 2009 | 23300 | 515496 | 0.27 | 1 | 376310 | 0.29 | 1.117 | 408820 |
| R048040 | S | G | 32500 | 14 | 1660 | 2020 | 2020 | 120200 | 2074180 | 0.05 | 1 | 1970470 | 0.07 | 1.136 | 2191330 |
| R048152 | C | A | 11450 | 18 | 620 | 2013 | 2013 | 58900 | 888867 | 0.19 | 1 | 719980 | 0.21 | 1.117 | 784360 |
| R050987 | C | A | 32950 | 28 | 3950 | 1998 | 2013 | 107600 | 2862544 | 0.19 | 1 | 2318660 | 0.21 | 1.117 | 2525990 |
| R051030 | S | G | 17450 | 14 | 2650 | 1989 | 2001 | 89100 | 1245294 | 0.43 | 1 | 709820 | 0.45 | 1.136 | 778060 |
| R051633 | S | A | 42150 | 20 | 5640 | 2016 | 2016 | 173100 | 2443001 | 0.13 | 1 | 2125410 | 0.15 | 1.136 | 2358960 |
| R051689 | S | A | 12750 | 20 | 1580 | 2008 | 2021 | 42700 | 820259 | 0.04 | 1 | 787450 | 0.05 | 1.136 | 885220 |
| R052144 | C | G | 20000 | 18 | 2100 | 1977 | 2012 | 79200 | 1801550 | 0.21 | 1 | 1423220 | 0.23 | 1.117 | 1549500 |
| R053344 | S | A | 26250 | 20 | 1070 | 1983 | 1990 | 91600 | 1517222 | 0.65 | 1 | 531030 | 0.67 | 1.136 | 568780 |
| R053387 | C | G | 76200 | 18 | 10050 | 2021 | 2021 | 368200 | 6548175 | 0.04 | 1 | 6286250 | 0.05 | 1.117 | 6948600 |
| R053392 | C | L | 41100 | 24 | 4160 | 1981 | 2003 | 200700 | 2656154 | 0.39 | 1 | 1620250 | 0.41 | 1.117 | 1750490 |
| R055494 | S | A | 32900 | 24 | 3930 | 1997 | 2012 | 146700 | 2111002 | 0.21 | 1 | 1667690 | 0.23 | 1.136 | 1846540 |
| R056245 | S | A | 32750 | 20 | 2650 | 2010 | 2010 | 141900 | 1942888 | 0.25 | 1 | 1457170 | 0.27 | 1.136 | 1611200 |
| R056361 | S | A | 66250 | 28 | 5410 | 2017 | 2017 | 294600 | 4128905 | 0.11 | 1 | 3674730 | 0.13 | 1.136 | 4080680 |
| R056774 | S | G | 25850 | 20 | 2920 | 2005 | 2005 | 88700 | 1868760 | 0.35 | 1 | 1214690 | 0.37 | 1.136 | 1337430 |
| R057967 | C | L | 51050 | 28 | 3020 | 2022 | 2022 | 249100 | 3393232 | 0.03 | 1 | 3291440 | 0.04 | 1.117 | 3638630 |
| R058244 | C | A | 5200 | 20 | 290 | 2006 | 2018 | 17000 | 446728 | 0.09 | 1 | 406520 | 0.11 | 1.117 | 444110 |
| R058501 | S | L | 76900 | 24 | 7490 | 2012 | 2018 | 354500 | 3847597 | 0.09 | 1 | 3501310 | 0.11 | 1.136 | 3890070 |
| R059668 | C | A | 32400 | 24 | 1970 | 2014 | 2014 | 146500 | 2599144 | 0.17 | 1 | 2157290 | 0.19 | 1.117 | 2351630 |
| R059953 | S | A | 18000 | 16 | 1140 | 1986 | 1999 | 87600 | 1052175 | 0.47 | 1 | 557650 | 0.49 | 1.136 | 609590 |
| R060718 | S | A | 70150 | 24 | 3760 | 2008 | 2016 | 283900 | 4074612 | 0.13 | 1 | 3544910 | 0.15 | 1.136 | 3934450 |
| R061231 | C | G | 31450 | 18 | 4920 | 2018 | 2018 | 105000 | 2894412 | 0.09 | 1 | 2633910 | 0.11 | 1.117 | 2877420 |
| R061446 | S | A | 37250 | 28 | 3410 | 1980 | 1990 | 153800 | 2476330 | 0.65 | 1 | 866720 | 0.67 | 1.136 | 928330 |

… (15 more rows and more columns in the original file)

**Sheet: Revision log**

| Rev | Loaded | By | Note |
|---|---|---|---|
| 0 | 09/2018 | KL | Initial tables from vendor |
| 1 | 11/2022 | KL | Unit costs restated to January 2023, size brackets redone |
| 1a | 08/2023 | KL | Office finish changed from \$34 to \$38 |
| 2 | 10/2024 | KL | Vendor refresh for the 2025 cycle. Unit costs restated to January 2025. Height and size unchanged |
