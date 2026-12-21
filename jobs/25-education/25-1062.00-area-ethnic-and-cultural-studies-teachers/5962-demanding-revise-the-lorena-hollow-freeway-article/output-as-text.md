# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ESW-2025-0187\_data\_file.xlsx

[Open the file](output/ESW-2025-0187_data_file.xlsx) · Excel workbook, 221 KB

**Sheet: Read me**

| ESW-2025-0187 (revised): data file |   |
|---|---|
| Checks every table, the figure, and every calculated number in the text. |   |
| HOW TO USE IT |   |
| Figure 1; Tables 1–3 | Each printed table, rebuilt by live formulas from the data sheets. |
| Text figures | Each calculated number in the text, in order of appearance: the number as printed, the same number recalculated, and how it was reached. The last column says whether they agree. |
| Regressions | Full output for the seven regressions behind the text, estimated live by ordinary least squares (LINEST), with conventional standard errors. Heteroskedasticity-robust standard errors, calculated separately, are beside them for comparison; no conclusion depends on the choice. |
| Covariates | Characteristics of the properties by owner group. |
| Parcels; Households; Census; Route report | The data. Reg 1–3 are the same parcel data arranged for the regressions. |
| WHERE THE DATA COME FROM |   |
| Parcels | One row per State parcel card, 412 rows, keyed twice from the right-of-way files of District VII, Division of Highways (Eastside Community Archive). The 1957 assessed value is from the County Assessor’s roll. 366 parcels were taken whole and 46 in part. |
| Households | One row per household on a parcel taken whole, 550 rows, from the agents’ occupancy sheets. |
| Census | Printed tract reports, Los Angeles–Long Beach area, 1960 and 1970. Tract labels are ours. N3 was split in 1970; its two parts are added together. Outside boundaries did not change. |
| Route report | Comparison of lines in the Division’s report of September 1957, pp. 21–23. |
| WHAT HAS BEEN TAKEN OUT, AND WHY |   |
| Names, parcel numbers, dates | This file will be posted. Some of the people interviewed were promised that they could not be recognized. Owners’ names and the State’s parcel numbers are therefore removed, rows are in random order under new numbers, calendar dates are replaced by counts of days and yes/no flags, households are … |
| What cannot be checked here | The day counts and date flags themselves. They were calculated from the dates on the cards, which are in the archive. |
| FIELDS: PARCELS |   |
| UNIT; TRACT60 | Construction unit (A west, B east); 1960 tract by our label. |
| OWNER\_SS | Y if the owner’s surname is on the Census Bureau’s list of Spanish surnames, otherwise N. Companies are N. No other group was coded. |
| COMPANY | Y if the owner of record is a business or title company. |
| OWNER\_OCC | Y if the owner lived on the parcel. |
| USE | SFR single house; 2-4 and 5+ units; COM business; VAC vacant lot. |
| TAKE | FULL, or PART where the State bought a strip and left the building. For PART, PRICE and RW\_APPR are for the strip but AV\_1957 and BLDG\_SF are for the whole property, so partial takes are left out of every price comparison. |
| DU; HOUSEHOLDS | Dwelling units on the parcel; households displaced from it (0 for a partial take). |
| BLDG\_SF; LOT\_SF; YR\_BLT | From the card. |
| AV\_1957 | Assessed value, 1957, the last roll closed before the route was adopted. A fraction of market value, not a price. |
| RW\_APPR | Value set by the Division’s own appraiser. |
| METHOD; PRICE | NEG negotiated or COND condemnation suit; amount of agreement or judgment. |
| RW14 | Y if a signed right of entry (Form RW-14) is in the parcel file. N does not show whether the form was offered. |
| DAYS\_TO\_CHECK | Days from the State’s possession to its check (for COND, to deposit with the court). Minus = paid first. |
| DAYS\_TO\_PRICE | Days from possession to agreement or judgment on price. Plus = possession came first. |
| OFFER\_FROM\_12FEB62 | Y if the first written offer was made on or after 12 February 1962, when agents began to use the form. |
| UNPAID\_16JUL62 | Y if, on 16 July 1962, the State held possession under RW-14 and had issued no check. |
| FIELDS: HOUSEHOLDS |   |
| TENURE; SS; PERSONS | O owner or R renter; Y if the household head’s surname is on the Spanish-surname list; people in the household. |
| FIRST\_ADDRESS | First address after the move: in the four tracts the freeway crossed, in the five adjoining tracts, elsewhere in Los Angeles County, out of the county, or unknown (left blank by the agent). |
| FIELDS: CENSUS |   |
| SPANISH | 1960: “White persons with Spanish surname.” 1970: “Persons of Spanish language or Spanish surname,” a wider category. |
| HU | Housing units. |

**Sheet: Figure 1**

| Figure 1. Spanish-surname share of population, 1960 and 1970 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Live formulas on the Census sheet. |   |   |   |   |   |   |   |   |   |
| Tract | Pop. 1960 | Spanish 1960 | Percent 1960 | Pop. 1970 | Spanish 1970 | Percent 1970 | Change, points | Housing units 1960 | Housing units 1970 |
| C1 | 5117 | 2812 | 54.9541 | 3978 | 3143 | 79.0096 | 24.0555 | 1612 | 1336 |
| C2 | 5463 | 2758 | 50.4851 | 4321 | 3237 | 74.9132 | 24.4281 | 1694 | 1413 |
| C3 | 4388 | 1703 | 38.8104 | 3932 | 2612 | 66.4293 | 27.6189 | 1421 | 1327 |
| C4 | 4442 | 1677 | 37.7533 | 4069 | 2598 | 63.8486 | 26.0953 | 1448 | 1369 |
| N1 | 5231 | 2347 | 44.8671 | 5309 | 3588 | 67.5833 | 22.7162 | 1598 | 1611 |
| N2 | 4868 | 2013 | 41.3517 | 5021 | 3332 | 66.3613 | 25.0096 | 1502 | 1527 |
| N3 | 5612 | 1789 | 31.8781 | 5821 | 3401 | 58.4264 | 26.5483 | 1811 | 1935 |
| N4 | 4179 | 1562 | 37.3774 | 4118 | 2619 | 63.5988 | 26.2215 | 1337 | 1329 |
| N5 | 3910 | 1379 | 35.2685 | 4041 | 2390 | 59.1438 | 23.8752 | 1269 | 1303 |
| Crossed by the freeway (C1–C4) | 19410 | 8950 | 46.1103 | 16300 | 11590 | 71.1043 | 24.994 | 6175 | 5445 |
| Adjoining, not crossed (N1–N5) | 23800 | 9090 | 38.1933 | 24310 | 15330 | 63.0605 | 24.8672 | 7517 | 7705 |

**Sheet: Table 1**

| Table 1. Possession before payment: properties taken whole, by owner’s surname |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Live formulas on the Parcels sheet. |   |   |   |   |   |   |   |   |   |
|   | Spanish-surname: signed | of | percent | Other: signed | of | percent | All: signed | of | percent |
| Unit A (west) | 58 | 94 | 61.7021 | 27 | 91 | 29.6703 | 85 | 185 | 45.9459 |
| Unit B (east) | 22 | 56 | 39.2857 | 13 | 125 | 10.4 | 35 | 181 | 19.337 |
| Both units | 80 | 150 | 53.3333 | 40 | 216 | 18.5185 | 120 | 366 | 32.7869 |
| Days from possession to check | Spanish-surname: median | shortest | longest | Other: median | shortest | longest | All: median | shortest | longest |
| RW-14 signed | 85.5 | 52 | 181 | 101.5 | 53 | 189 | 91 | 52 | 189 |
| RW-14 not signed | -1 | -8 | 9 | 0 | -10 | 9 | 0 | -10 | 9 |

**Sheet: Table 2**

| Table 2. Price, appraisal, and assessment: medians, properties taken whole |   |   |   |
|---|---|---|---|
| Live formulas on the Parcels sheet. |   |   |   |
|   | Spanish-surname owners | Other owners | Ratio |
| Properties | 150 | 216 |   |
| 1. Price paid | 10075 | 12525 | 0.8044 |
| 2. State’s appraisal | 9900 | 12325 | 0.8032 |
| 3. County assessment, 1957 | 2240 | 2575 | 0.8699 |
| 4. Price ÷ appraisal (median of ratios) | 1.011 | 1.0143 | 0.9968 |
| 5. Appraisal ÷ assessment (median of ratios) | 4.3861 | 4.7251 | 0.9283 |

**Sheet: Table 3**

| Table 3. Households displaced and their first address after the move |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Live formulas on the Households sheet. |   |   |   |   |   |   |
|   | Spanish surname | percent | Other | percent | All | percent |
| Households | 319 |   | 231 |   | 550 |   |
| People | 1326 |   | 718 |   | 2044 |   |
| Owned | 94 | 29.4671 | 104 | 45.0216 | 198 | 36 |
| Rented | 225 | 70.5329 | 127 | 54.9784 | 352 | 64 |
| Tracts the freeway crossed | 51 | 15.9875 | 16 | 6.9264 | 67 | 12.1818 |
| Adjoining tracts | 140 | 43.8871 | 33 | 14.2857 | 173 | 31.4545 |
| Elsewhere in Los Angeles County | 53 | 16.6144 | 115 | 49.7835 | 168 | 30.5455 |
| Outside the county | 13 | 4.0752 | 30 | 12.987 | 43 | 7.8182 |
| Not recorded | 62 | 19.4357 | 37 | 16.0173 | 99 | 18 |

**Sheet: Text figures**

| Calculated figures in the text |   |   |   |   |   |
|---|---|---|---|---|---|
| Shaded cells are live formulas. Where the article uses words or rounds, the words are quoted. |   |   |   |   |   |
| Section | What the article says | As printed | Recalculated | Agrees | How it was reached |
| Introduction | Properties taken whole | 366 | 366 | yes | Count, TAKE = FULL |
| Introduction | … on which the form was used | 120 | 120 | yes | Table 1 |
| Introduction | Shortest wait on the form, days | 52 | 52 | yes | Table 1 |
| Introduction | Longest wait on the form, days | 189 | 189 | yes | Table 1 |
| Introduction | Properties taken whole without the form | 246 | 246 | yes | Count |
| Introduction | … largest gap between keys and check, days (either way) | 10 | 10 | yes | Larger of earliest and latest payment, Table 1 |
| Abstract; Introduction | Spanish-surname owners who signed, percent | 53 | 53.3333 | yes | 80 ÷ 150 |
| Abstract; Introduction | Other owners who signed, percent | 19 | 18.5185 | yes | 40 ÷ 216 |
| Abstract | Median wait, all who signed, days | 91 | 91 | yes | Table 1 |
| Introduction | Spanish-surname property appraised lower, percent (“about 7”) | -7 | -6.6658 | yes | R4; R3, without house characteristics, gives −7.6; the ratio of medians in Table 2 is 0.93 |
| Introduction | Rise in crossed tracts, points (“25”) | 25 | 24.994 | yes | Figure 1 |
| Sources and Terms | Parcels | 412 | 412 | yes | Count |
| Sources and Terms | Partial takes | 46 | 46 | yes | Count |
| Sources and Terms | Taken whole, no household | 41 | 41 | yes | Count |
| Sources and Terms | … of which empty houses | 5 | 5 | yes | Count |
| Sources and Terms | Taken whole, with households | 325 | 325 | yes | Count |
| Sources and Terms | Households displaced | 550 | 550 | yes | Count of Households |
| Sources and Terms | … same, from the parcel cards | 550 | 550 | yes | Sum of HOUSEHOLDS on Parcels, as a cross-check |
| Sources and Terms | People displaced | 2044 | 2044 | yes | Sum of PERSONS |
| The Petitioners | Single houses on the cards | 268 | 268 | yes | Count, full and partial |
| The Petitioners | … owner living there, percent (“two-thirds”) | 66 | 66.0448 | yes | 177 ÷ 268 |
| The Petitioners | Spanish surname 1960, four tracts, percent | 46.1 | 46.1103 | yes | Figure 1 |
| The Petitioners | … westernmost tract | 55 | 54.9541 | yes | C1 |
| The Petitioners | … easternmost tract | 37.8 | 37.7533 | yes | C4 |
| The First Request | Line B’s cost advantage over A that is right of way, percent (“more than four-fifths”) | 83 | 83.1776 | yes | \$4.45 million ÷ \$5.35 million |
| The First Request | Dwellings on C as a share of B, percent (“a sixth”) | 17 | 16.5217 | yes | 95 ÷ 575 |
| The First Request | Line C dearer than B, \$ million | 8 | 8 | yes | 26.6 − 18.6 |
| The Second and Fourth Requests | Unit A parcels, all | 206 | 206 | yes | Full and partial, because the memorandum speaks of all owners in Unit A |
| The Second and Fourth Requests | … with Spanish-surname owners | 107 | 107 | yes | Count |
| The Second and Fourth Requests | Unit A, Spanish-surname signed, percent | 62 | 61.7021 | yes | Table 1 |
| The Second and Fourth Requests | Unit A, other signed, percent | 30 | 29.6703 | yes | Table 1 |
| The Second and Fourth Requests | Unit A, offers from 12 Feb, Spanish-surname signed, percent | 72 | 71.6049 | yes | 58 ÷ 81 |
| The Second and Fourth Requests | Unit A, offers from 12 Feb, other signed, percent | 47 | 47.3684 | yes | 27 ÷ 57 |
| The Second and Fourth Requests | Parcels held unpaid on 16 July 1962 | 63 | 63 | yes | Count of flag; equals the number in the memorandum of 23 July 1962 |
| The Second and Fourth Requests | Unit B, Spanish-surname signed, percent | 39 | 39.2857 | yes | Table 1 |
| The Second and Fourth Requests | Unit B, other signed, percent | 10 | 10.4 | yes | Table 1 |
| The Second and Fourth Requests | Spanish-surname owners living on the property: signed | 49 | 49 | yes | Count |
| The Second and Fourth Requests | … of | 94 | 94 | yes | Count |
| The Second and Fourth Requests | Other owners living on the property: signed | 20 | 20 | yes | Count |
| The Second and Fourth Requests | … of | 104 | 104 | yes | Count |
| The Second and Fourth Requests | Adjusted difference in signing, points | 27 | 27.0495 | yes | R6 |
| The Second and Fourth Requests | … low | 17 | 17.1289 | yes | R6 |
| The Second and Fourth Requests | … high | 37 | 36.97 | yes | R6 |
| The Second and Fourth Requests | Other owners who signed | 40 | 40 | yes | Table 1 |
| The Second and Fourth Requests | Form parcels where possession came before price | 116 | 116 | yes | Count, DAYS\_TO\_PRICE &gt; 0; on the other 4 they came the same day |
| The Second and Fourth Requests | … median days, all 120 | 16 | 16 | yes | Median |
| The Second and Fourth Requests | Effect of the form on price given appraisal, percent (“no sign”) | -0.5 | -0.4817 | yes | R7; the 95 percent interval includes zero |
| The Second and Fourth Requests | Prices on the 120 parcels, \$ million | 1.49 | 1.4941 | yes | Sum |
| The Second and Fourth Requests | Average wait, days | 96 | 96.475 | yes | Mean |
| What the Petition … : Price | Median price, Spanish-surname | 10075 | 10075 | yes | Table 2 |
| What the Petition … : Price | Median price, other | 12525 | 12525 | yes | Table 2 |
| What the Petition … : Price | Ratio (“eighty cents”) | 0.8 | 0.8044 | yes | Table 2 |
| What the Petition … : Price | Median single house, Spanish-surname, sq ft | 835 | 835 | yes | Median |
| What the Petition … : Price | Median single house, other, sq ft | 965 | 965 | yes | Median |
| What the Petition … : Price | Median price as percent of appraisal, Spanish-surname | 101 | 101.102 | yes | Table 2 |
| What the Petition … : Price | Median price as percent of appraisal, other | 101 | 101.427 | yes | Table 2 |
| What the Petition … : Price | Price given appraisal, Spanish-surname, percent | -0.6 | -0.6368 | yes | R2 |

… (36 more rows in the original file)

**Sheet: Regressions**

| Regressions |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Ordinary least squares, live (LINEST). “Percent” = 100 × (exp(coefficient) − 1), for models in logs. Intervals are 95 percent, conventional. |   |   |   |   |   |   |   |   |
| R1. ln price on surname; all properties taken whole |   |   |   |   |   |   |   |   |
| Observations | 366 | R-squared | 0.0819 | Residual d.f. | 364 |   |   |   |
| Term | Coefficient | Std. error | Low | High | Percent | Percent, low | Percent, high | Robust s.e. (HC1, fixed) |
| Spanish surname | -0.2539 | 0.0445 | -0.3414 | -0.1663 | -22.4195 | -28.9257 | -15.3177 | 0.0421 |
| Constant | 9.5185 | 0.0285 | 9.4625 | 9.5746 |   |   |   | 0.0317 |
| R2. ln price on surname and appraisal; all properties taken whole |   |   |   |   |   |   |   |   |
| Observations | 366 | R-squared | 0.9929 | Residual d.f. | 363 |   |   |   |
| Term | Coefficient | Std. error | Low | High | Percent | Percent, low | Percent, high | Robust s.e. (HC1, fixed) |
| Spanish surname | -0.0064 | 0.0041 | -0.0144 | 0.0016 | -0.6368 | -1.4297 | 0.1624 | 0.004 |
| ln appraisal | 0.9939 | 0.0046 | 0.9848 | 1.0029 |   |   |   | 0.0042 |
| Constant | 0.0779 | 0.0437 | -0.008 | 0.1638 |   |   |   | 0.0403 |
| R3. ln appraisal on surname and 1957 assessment; all properties taken whole |   |   |   |   |   |   |   |   |
| Observations | 366 | R-squared | 0.9797 | Residual d.f. | 363 |   |   |   |
| Term | Coefficient | Std. error | Low | High | Percent | Percent, low | Percent, high | Robust s.e. (HC1, fixed) |
| Spanish surname | -0.079 | 0.0068 | -0.0923 | -0.0657 | -7.5942 | -8.8158 | -6.3564 | 0.0069 |
| ln assessment | 0.9783 | 0.0077 | 0.9632 | 0.9935 |   |   |   | 0.0078 |
| Constant | 1.7272 | 0.0613 | 1.6065 | 1.8478 |   |   |   | 0.0617 |
| R4. ln appraisal on surname, 1957 assessment, and characteristics; single houses taken whole |   |   |   |   |   |   |   |   |
| Observations | 246 | R-squared | 0.9005 | Residual d.f. | 236 |   |   |   |
| Term | Coefficient | Std. error | Low | High | Percent | Percent, low | Percent, high | Robust s.e. (HC1, fixed) |
| Spanish surname | -0.069 | 0.0079 | -0.0846 | -0.0534 | -6.6658 | -8.108 | -5.201 | 0.0077 |
| ln assessment | 0.3667 | 0.0469 | 0.2744 | 0.459 |   |   |   | 0.0476 |
| ln floor area | 0.3898 | 0.0374 | 0.3162 | 0.4634 |   |   |   | 0.0358 |
| ln lot | 0.1465 | 0.0303 | 0.0869 | 0.2061 |   |   |   | 0.028 |
| Year built − 1920 | 0.0008 | 0.0005 | -0.0003 | 0.0019 |   |   |   | 0.0005 |
| Owner lived there | -0.003 | 0.0069 | -0.0166 | 0.0105 |   |   |   | 0.0065 |
| Tract C2 | -0.0092 | 0.0092 | -0.0274 | 0.009 |   |   |   | 0.0089 |
| Tract C3 | 0.022 | 0.0101 | 0.0021 | 0.0418 |   |   |   | 0.0101 |
| Tract C4 | 0.0397 | 0.0099 | 0.0202 | 0.0593 |   |   |   | 0.0096 |
| Constant | 2.5446 | 0.2875 | 1.9781 | 3.1111 |   |   |   | 0.2824 |
| R5. ln 1957 assessment on surname and characteristics; single houses taken whole |   |   |   |   |   |   |   |   |
| Observations | 246 | R-squared | 0.7777 | Residual d.f. | 237 |   |   |   |
| Term | Coefficient | Std. error | Low | High | Percent | Percent, low | Percent, high | Robust s.e. (HC1, fixed) |
| Spanish surname | 0.0152 | 0.0109 | -0.0062 | 0.0367 | 1.5364 | -0.6228 | 3.7425 | 0.011 |
| ln floor area | 0.6745 | 0.0276 | 0.6201 | 0.729 |   |   |   | 0.0287 |
| ln lot | 0.2265 | 0.0393 | 0.1491 | 0.3039 |   |   |   | 0.0368 |
| Year built − 1920 | 0.0028 | 0.0007 | 0.0013 | 0.0042 |   |   |   | 0.0008 |
| Owner lived there | -0.0127 | 0.0095 | -0.0314 | 0.006 |   |   |   | 0.0095 |
| Tract C2 | 0.0084 | 0.0128 | -0.0168 | 0.0336 |   |   |   | 0.0123 |
| Tract C3 | 0.0427 | 0.0137 | 0.0157 | 0.0696 |   |   |   | 0.0132 |
| Tract C4 | 0.0519 | 0.0133 | 0.0256 | 0.0781 |   |   |   | 0.014 |
| Constant | 1.1906 | 0.391 | 0.4204 | 1.9609 |   |   |   | 0.359 |
| R6. RW-14 signed (1/0) on surname, unit, owner occupancy, and assessment; offers from 12 February 1962 |   |   |   |   |   |   |   |   |
| Observations | 319 | R-squared | 0.2576 | Residual d.f. | 314 |   |   |   |
| Term | Coefficient | Std. error | Low | High | Percent | Percent, low | Percent, high | Robust s.e. (HC1, fixed) |
| Spanish surname | 0.2705 | 0.0504 | 0.1713 | 0.3697 |   |   |   | 0.0552 |
| Unit B | -0.3524 | 0.0497 | -0.4503 | -0.2546 |   |   |   | 0.0546 |
| Owner lived there | 0.0319 | 0.0485 | -0.0636 | 0.1274 |   |   |   | 0.0494 |
| ln assessment | 0.0444 | 0.0587 | -0.0711 | 0.16 |   |   |   | 0.0576 |
| Constant | 0.0928 | 0.4716 | -0.8352 | 1.0207 |   |   |   | 0.4672 |
| R7. ln price on RW-14 and appraisal; negotiated sales taken whole |   |   |   |   |   |   |   |   |
| Observations | 334 | R-squared | 0.9964 | Residual d.f. | 331 |   |   |   |
| Term | Coefficient | Std. error | Low | High | Percent | Percent, low | Percent, high | Robust s.e. (HC1, fixed) |
| RW-14 signed | -0.0048 | 0.0031 | -0.0109 | 0.0013 | -0.4817 | -1.085 | 0.1253 | 0.003 |
| ln appraisal | 0.9948 | 0.0033 | 0.9883 | 1.0013 |   |   |   | 0.0035 |
| Constant | 0.0602 | 0.0313 | -0.0014 | 0.1218 |   |   |   | 0.0333 |

**Sheet: Covariates**

| Covariates by owner group |   |   |   |   |
|---|---|---|---|---|
| Properties taken whole. Live formulas on the Parcels sheet. |   |   |   |   |
|   | All: Spanish-surname | All: other | Single houses: Spanish-surname | Single houses: other |
| Properties | 150 | 216 | 116 | 130 |
| Percent in Unit A | 62.6667 | 42.1296 | 62.931 | 39.2308 |
| Percent with owner living there | 62.6667 | 48.1481 | 72.4138 | 61.5385 |
| Percent owned by a company | 0 | 9.2593 | 0 | 0 |
| Percent settled in court | 6.6667 | 10.1852 | 6.8966 | 9.2308 |
| Percent with RW-14 signed | 53.3333 | 18.5185 | 51.7241 | 20 |
| Percent with first offer from 12 Feb 1962 | 91.3333 | 84.2593 | 89.6552 | 87.6923 |
| Percent SFR | 77.3333 | 60.1852 | 100 | 100 |
| Percent 2-4 | 16.6667 | 20.8333 | 0 | 0 |
| Percent 5+ | 1.3333 | 5.5556 | 0 | 0 |
| Percent COM | 2 | 7.8704 | 0 | 0 |
| Percent VAC | 2.6667 | 5.5556 | 0 | 0 |
| Median floor area, sq ft (0 if no building) | 895 | 1040 | 835 | 965 |
| Median lot, sq ft | 4900 | 5450 | 4800 | 5350 |
| Median assessed value, 1957 | 2240 | 2575 | 2180 | 2435 |
| Median State appraisal | 9900 | 12325 | 9600 | 11675 |
| Median price | 10075 | 12525 | 9712.5 | 11950 |
| Median price ÷ appraisal | 1.011 | 1.0143 | 1.0096 | 1.0166 |
| Median appraisal ÷ assessment | 4.3861 | 4.7251 | 4.3981 | 4.7522 |
| Median year built | 1924 | 1923 | 1923 | 1923 |
| Median appraisal ÷ assessment, by tract and use |   |   |   |   |
|   | Spanish-surname | Other | Ratio |   |
| C1 | 4.3537 | 4.7829 | 0.9103 |   |
| C2 | 4.3457 | 4.6992 | 0.9248 |   |
| C3 | 4.3548 | 4.6838 | 0.9298 |   |
| C4 | 4.49 | 4.7305 | 0.9492 |   |
| SFR | 4.3981 | 4.7522 | 0.9255 |   |
| 2-4 | 4.2432 | 4.7143 | 0.9001 |   |
| 5+ | 4.5234 | 4.6239 | 0.9783 |   |
| COM | 4.7576 | 4.8871 | 0.9735 |   |
| VAC | 4.3708 | 4.7206 | 0.9259 |   |

**Sheet: Parcels**

| PARCEL | UNIT | TRACT60 | OWNER\_SS | COMPANY | OWNER\_OCC | USE | TAKE | DU | HOUSEHOLDS | BLDG\_SF | LOT\_SF | YR\_BLT | AV\_1957 | RW\_APPR | METHOD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P001 | A | C2 | N | Y | N | COM | FULL | 0 | 0 | 2730 | 7100 | 1922 | 5900 | 29250 | NEG |
| P002 | A | C1 | Y | N | N | 2-4 | FULL | 2 | 2 | 1570 | 3600 | 1929 | 3470 | 14300 | NEG |
| P003 | A | C2 | Y | N | Y | SFR | PART | 1 | 0 | 620 | 5350 | 1928 | 1880 | 1900 | NEG |
| P004 | B | C4 | Y | N | N | 2-4 | FULL | 2 | 2 | 1160 | 4400 | 1934 | 3020 | 12650 | NEG |
| P005 | A | C2 | Y | N | N | VAC | FULL | 0 | 0 | 0 | 4400 |   | 820 | 3450 | NEG |
| P006 | B | C4 | N | N | N | 2-4 | FULL | 2 | 2 | 1390 | 5750 | 1922 | 3190 | 16900 | NEG |
| P007 | A | C2 | Y | N | Y | SFR | FULL | 1 | 1 | 780 | 5000 | 1919 | 2140 | 9800 | NEG |
| P008 | A | C1 | N | Y | N | COM | FULL | 0 | 0 | 2770 | 8200 | 1924 | 6730 | 31800 | NEG |
| P009 | A | C2 | Y | N | Y | SFR | FULL | 1 | 1 | 480 | 3900 | 1922 | 1330 | 6400 | COND |
| P010 | B | C3 | Y | N | N | VAC | PART | 0 | 0 | 0 | 4250 |   | 880 | 1350 | NEG |
| P011 | B | C4 | Y | N | N | 2-4 | FULL | 2 | 2 | 1370 | 4800 | 1914 | 2750 | 13200 | NEG |
| P012 | A | C2 | Y | N | N | VAC | FULL | 0 | 0 | 0 | 5800 |   | 870 | 3700 | NEG |
| P013 | B | C3 | N | N | Y | SFR | FULL | 1 | 1 | 800 | 5700 | 1927 | 2380 | 10100 | NEG |
| P014 | A | C1 | N | N | Y | SFR | FULL | 1 | 1 | 850 | 5050 | 1930 | 1990 | 10650 | NEG |
| P015 | B | C3 | N | N | Y | SFR | FULL | 1 | 1 | 760 | 6100 | 1925 | 2270 | 10800 | NEG |
| P016 | B | C3 | N | N | Y | 2-4 | FULL | 2 | 2 | 1270 | 4500 | 1928 | 2780 | 12900 | COND |
| P017 | B | C3 | Y | N | Y | SFR | FULL | 1 | 1 | 850 | 3950 | 1923 | 2180 | 9550 | NEG |
| P018 | A | C2 | Y | N | Y | SFR | FULL | 1 | 1 | 830 | 4800 | 1927 | 2110 | 8600 | NEG |
| P019 | B | C3 | Y | N | N | SFR | PART | 1 | 0 | 710 | 4550 | 1922 | 1960 | 1150 | NEG |
| P020 | A | C1 | N | N | N | 2-4 | FULL | 2 | 2 | 1320 | 5400 | 1920 | 2910 | 13750 | NEG |
| P021 | A | C2 | N | Y | N | 5+ | FULL | 8 | 8 | 4820 | 8550 | 1922 | 7490 | 38550 | NEG |
| P022 | A | C2 | Y | N | Y | SFR | FULL | 1 | 1 | 670 | 5500 | 1908 | 1830 | 7950 | NEG |
| P023 | A | C1 | N | N | N | SFR | FULL | 1 | 1 | 940 | 5050 | 1919 | 2510 | 11100 | NEG |
| P024 | A | C2 | Y | N | Y | SFR | FULL | 1 | 1 | 1160 | 3950 | 1912 | 2920 | 12100 | NEG |
| P025 | B | C4 | N | Y | N | COM | FULL | 0 | 0 | 1910 | 8650 | 1925 | 5490 | 25800 | NEG |
| P026 | A | C1 | Y | N | N | SFR | FULL | 1 | 1 | 1100 | 4050 | 1923 | 2400 | 10050 | NEG |
| P027 | B | C4 | Y | N | N | SFR | FULL | 1 | 1 | 900 | 4300 | 1914 | 2070 | 9600 | NEG |
| P028 | A | C1 | Y | N | N | 2-4 | PART | 3 | 0 | 2160 | 4250 | 1917 | 3830 | 2300 | NEG |
| P029 | A | C2 | N | N | Y | SFR | FULL | 1 | 1 | 770 | 5300 | 1922 | 1890 | 10050 | NEG |
| P030 | A | C2 | Y | N | Y | SFR | FULL | 1 | 1 | 780 | 5000 | 1923 | 1980 | 10100 | NEG |
| P031 | A | C2 | Y | N | N | SFR | FULL | 1 | 1 | 1170 | 4450 | 1917 | 2480 | 10750 | NEG |
| P032 | A | C2 | N | N | N | 5+ | FULL | 12 | 12 | 6580 | 7400 | 1938 | 9910 | 42300 | NEG |
| P033 | A | C2 | N | N | N | SFR | FULL | 1 | 1 | 1090 | 5500 | 1934 | 2710 | 11900 | NEG |
| P034 | A | C2 | Y | N | Y | SFR | FULL | 1 | 1 | 780 | 4650 | 1923 | 2120 | 8800 | NEG |
| P035 | A | C1 | N | Y | N | COM | PART | 0 | 0 | 1060 | 9150 | 1929 | 3880 | 5350 | NEG |
| P036 | B | C4 | Y | N | Y | SFR | FULL | 1 | 1 | 560 | 5250 | 1925 | 1700 | 8600 | NEG |
| P037 | A | C1 | Y | N | Y | 2-4 | FULL | 2 | 2 | 1080 | 4550 | 1925 | 2370 | 11500 | NEG |
| P038 | A | C2 | Y | N | Y | SFR | FULL | 1 | 1 | 710 | 5250 | 1924 | 1990 | 8850 | NEG |
| P039 | B | C4 | Y | N | Y | SFR | FULL | 1 | 1 | 830 | 5650 | 1929 | 2500 | 10150 | NEG |
| P040 | B | C3 | Y | N | Y | SFR | FULL | 1 | 1 | 750 | 4450 | 1928 | 1920 | 8800 | NEG |
| P041 | B | C3 | N | N | N | SFR | FULL | 1 | 1 | 1070 | 4800 | 1931 | 2690 | 13200 | NEG |
| P042 | B | C4 | N | N | Y | SFR | FULL | 1 | 1 | 1110 | 6050 | 1911 | 2580 | 11700 | COND |
| P043 | B | C3 | N | N | N | SFR | FULL | 1 | 1 | 980 | 4800 | 1928 | 2750 | 11850 | NEG |
| P044 | A | C2 | Y | N | Y | SFR | FULL | 1 | 1 | 930 | 5050 | 1916 | 2170 | 9100 | NEG |
| P045 | B | C3 | Y | N | Y | 2-4 | FULL | 3 | 3 | 1930 | 5300 | 1915 | 3990 | 17650 | NEG |
| P046 | A | C2 | N | N | Y | SFR | FULL | 1 | 1 | 840 | 6000 | 1916 | 2080 | 9350 | COND |
| P047 | A | C2 | N | Y | N | COM | PART | 0 | 0 | 2910 | 6450 | 1925 | 6700 | 2950 | NEG |
| P048 | A | C2 | Y | N | N | COM | PART | 0 | 0 | 1510 | 6800 | 1916 | 3960 | 4200 | NEG |
| P049 | B | C4 | N | N | N | SFR | FULL | 1 | 1 | 1150 | 5900 | 1928 | 3110 | 13550 | NEG |
| P050 | A | C1 | Y | N | Y | 2-4 | FULL | 3 | 3 | 1920 | 4700 | 1935 | 3700 | 15700 | NEG |
| P051 | A | C1 | N | N | Y | 2-4 | FULL | 4 | 4 | 2240 | 5050 | 1917 | 3950 | 18500 | NEG |
| P052 | B | C3 | N | N | N | SFR | FULL | 1 | 1 | 950 | 5500 | 1924 | 2740 | 11850 | NEG |
| P053 | A | C1 | Y | N | Y | SFR | FULL | 1 | 1 | 1060 | 6300 | 1924 | 2630 | 11600 | NEG |
| P054 | B | C4 | N | N | N | SFR | FULL | 1 | 1 | 740 | 6350 | 1930 | 2140 | 10350 | NEG |
| P055 | A | C1 | N | N | Y | SFR | FULL | 1 | 1 | 850 | 4600 | 1912 | 2010 | 9550 | NEG |
| P056 | A | C1 | Y | N | N | COM | FULL | 0 | 0 | 2120 | 6650 | 1927 | 5660 | 22100 | NEG |
| P057 | A | C2 | N | N | Y | SFR | FULL | 1 | 1 | 1240 | 6950 | 1924 | 3050 | 14850 | NEG |
| P058 | A | C2 | Y | N | Y | SFR | FULL | 1 | 1 | 870 | 5450 | 1917 | 2290 | 9200 | NEG |
| P059 | A | C2 | Y | N | Y | SFR | FULL | 1 | 1 | 940 | 5200 | 1927 | 2370 | 10700 | NEG |

… (353 more rows and more columns in the original file)

**Sheet: Households**

| HOUSEHOLD | TENURE | SS | PERSONS | FIRST\_ADDRESS |
|---|---|---|---|---|
| H001 | R | Y | 1 | ADJOINING TRACTS |
| H002 | O | Y | 5 | ADJOINING TRACTS |
| H003 | R | Y | 5 | ADJOINING TRACTS |
| H004 | R | N | 2 | OTHER LA COUNTY |
| H005 | R | N | 1 | OTHER LA COUNTY |
| H006 | O | Y | 5 | OTHER LA COUNTY |
| H007 | R | Y | 8 | UNKNOWN |
| H008 | R | Y | 5 | ADJOINING TRACTS |
| H009 | R | Y | 3 | ADJOINING TRACTS |
| H010 | R | N | 2 | CROSSED TRACTS |
| H011 | O | N | 3 | UNKNOWN |
| H012 | O | Y | 1 | UNKNOWN |
| H013 | R | Y | 5 | UNKNOWN |
| H014 | R | Y | 5 | CROSSED TRACTS |
| H015 | R | Y | 5 | ADJOINING TRACTS |
| H016 | O | N | 3 | OTHER LA COUNTY |
| H017 | O | N | 4 | OUT OF COUNTY |
| H018 | O | Y | 4 | ADJOINING TRACTS |
| H019 | O | Y | 4 | ADJOINING TRACTS |
| H020 | R | Y | 7 | UNKNOWN |
| H021 | R | Y | 6 | ADJOINING TRACTS |
| H022 | R | N | 2 | ADJOINING TRACTS |
| H023 | O | N | 4 | ADJOINING TRACTS |
| H024 | R | Y | 5 | OTHER LA COUNTY |
| H025 | R | Y | 3 | ADJOINING TRACTS |
| H026 | R | Y | 4 | ADJOINING TRACTS |
| H027 | R | Y | 3 | UNKNOWN |
| H028 | R | Y | 4 | OTHER LA COUNTY |
| H029 | R | N | 5 | OTHER LA COUNTY |
| H030 | O | N | 3 | ADJOINING TRACTS |
| H031 | O | N | 1 | UNKNOWN |
| H032 | R | N | 1 | OTHER LA COUNTY |
| H033 | R | Y | 5 | ADJOINING TRACTS |
| H034 | O | Y | 4 | ADJOINING TRACTS |
| H035 | R | Y | 5 | OTHER LA COUNTY |
| H036 | R | Y | 3 | ADJOINING TRACTS |
| H037 | R | N | 6 | OTHER LA COUNTY |
| H038 | O | Y | 5 | CROSSED TRACTS |
| H039 | O | N | 7 | OTHER LA COUNTY |
| H040 | R | N | 6 | OTHER LA COUNTY |
| H041 | R | Y | 4 | OTHER LA COUNTY |
| H042 | R | Y | 5 | OUT OF COUNTY |
| H043 | R | Y | 4 | ADJOINING TRACTS |
| H044 | R | Y | 6 | OTHER LA COUNTY |
| H045 | R | N | 4 | OTHER LA COUNTY |
| H046 | O | N | 4 | ADJOINING TRACTS |
| H047 | R | Y | 7 | ADJOINING TRACTS |
| H048 | R | Y | 2 | UNKNOWN |
| H049 | R | Y | 6 | CROSSED TRACTS |
| H050 | R | N | 4 | OTHER LA COUNTY |
| H051 | R | N | 4 | OTHER LA COUNTY |
| H052 | R | N | 4 | OTHER LA COUNTY |
| H053 | R | Y | 3 | UNKNOWN |
| H054 | R | N | 5 | CROSSED TRACTS |
| H055 | R | N | 6 | OTHER LA COUNTY |
| H056 | O | N | 1 | OTHER LA COUNTY |
| H057 | R | Y | 7 | ADJOINING TRACTS |
| H058 | R | Y | 5 | CROSSED TRACTS |
| H059 | R | N | 1 | ADJOINING TRACTS |

… (491 more rows in the original file)

**Sheet: Census**

| YEAR | TRACT | TRACT60 | POP | SPANISH | HU |
|---|---|---|---|---|---|
| 1960 | C1 | C1 | 5117 | 2812 | 1612 |
| 1960 | C2 | C2 | 5463 | 2758 | 1694 |
| 1960 | C3 | C3 | 4388 | 1703 | 1421 |
| 1960 | C4 | C4 | 4442 | 1677 | 1448 |
| 1960 | N1 | N1 | 5231 | 2347 | 1598 |
| 1960 | N2 | N2 | 4868 | 2013 | 1502 |
| 1960 | N3 | N3 | 5612 | 1789 | 1811 |
| 1960 | N4 | N4 | 4179 | 1562 | 1337 |
| 1960 | N5 | N5 | 3910 | 1379 | 1269 |
| 1970 | C1 | C1 | 3978 | 3143 | 1336 |
| 1970 | C2 | C2 | 4321 | 3237 | 1413 |
| 1970 | C3 | C3 | 3932 | 2612 | 1327 |
| 1970 | C4 | C4 | 4069 | 2598 | 1369 |
| 1970 | N1 | N1 | 5309 | 3588 | 1611 |
| 1970 | N2 | N2 | 5021 | 3332 | 1527 |
| 1970 | N3.01 | N3 | 2987 | 1864 | 1014 |
| 1970 | N3.02 | N3 | 2834 | 1537 | 921 |
| 1970 | N4 | N4 | 4118 | 2619 | 1329 |
| 1970 | N5 | N5 | 4041 | 2390 | 1303 |

**Sheet: Route report**

| 1957 estimates | LINE A | LINE B | LINE C |
|---|---|---|---|
| Dwelling units to be taken | 410 | 575 | 95 |
| Est. cost per single dwelling | 17900 | 10800 | 10200 |
| Right of way, total | 9850000 | 5400000 | 8700000 |
| Construction | 14100000 | 13200000 | 17900000 |
| TOTAL (as printed) | 23950000 | 18600000 | 26600000 |

… (3 more sheets in the original file: Reg 1, Reg 2, Reg 3)

## ESW-2025-0187\_response\_to\_readers.docx

[Open the file](output/ESW-2025-0187_response_to_readers.docx) · Word document, 42 KB

27 March 2026

Ngozi Jacobs, Editor  
*Ethnic Studies West*

**ESW-2025-0187, revised and resubmitted.** New title: “‘Until It Has Been Paid’: Race, Possession, and the Pomona Freeway in Lorena Hollow, Los Angeles, 1957–1964.” Submitted as “The Freeway Made the Barrio: Displacement, Price, and Race in Lorena Hollow, Los Angeles, 1957–1970.”

Dear Ngozi Jacobs,

Thank you for the decision and for both reports. You asked which article we decided to write, and why.

We have written neither reader’s article. When we went back to the files with the reports in hand, the argument we had submitted did not hold. The share of residents with Spanish surnames rose as much in neighboring tracts as along the freeway, so the title claim is gone. The price gap closes when price is set against the State’s own appraisal. And the memorandum we had used to explain the choice of route was written four years after the route was adopted, about something else.

What it was about is now the article. In 1959, 212 residents petitioned the State that no family be asked to leave home until it had been paid. In 1962 agents were told to get possession before payment, on a form in English, from owners described as “predominantly of Mexican extraction.” The ledger shows that 53 percent of Spanish-surname owners whose property was taken whole signed it, against 19 percent of other owners, and that those who signed waited a median of 91 days. The statistics and the testimony both lead there, so neither is decoration for the other.

The article is about 5,860 words with everything counted, including the lettering in the figure. It has one figure and three tables. The data file rebuilds each table and recalculates the figures in the text. References below are to section and paragraph, not counting block quotations.

#### Reader 1

**1.1 Earlier work on Eastside freeways is missing.**

> Accepted. The sentence saying that no study existed was wrong and is gone. We now discuss Acuña, Villa, Estrada, Avila, Mohl, and Sánchez. We take Estrada’s 2005 article to be the one the reader has in mind, and we say it is the closest to ours. We take as established that freeways fell heavily on the Eastside and that residents objected. What we add is the taking parcel by parcel: which step was unequal, and by how much.
>
> *Where:* Freeways and the Eastside, 1–3; notes 3–9.

**1.2 Put the memorandum first; say the State chose the Hollow because it was Mexican; drop “were not false.”**

> Followed on prominence, not on the claim. The memorandum is in the abstract and on the first page. But it is dated 9 February 1962, the route was adopted on 19 February 1958, and its subject is a right-of-entry form. It cannot show why the route was chosen, and the submitted version was wrong to say it did. What it shows is as serious and can be proved: ethnicity in a written instruction about who could be moved before being paid. The phrase “were not false” is gone. The State’s cost figures now appear with what they rested on, which was cheap housing.
>
> *Where:* Abstract; Introduction, 2–4; The First Request, 2 and 4; The Second and Fourth Requests, 1–3.

**1.3 Make testimony the spine; use all narrators, at length and by name; map their homes; keep one table at most.**

> Followed in part. Testimony now runs through every section on the Hollow except the one on the route, and six narrators are quoted where the submitted version had three. The petition, the residents’ own document, gives the article its order.
>
> We cannot do the rest. Two narrators agreed to be named, and they are. The others were promised that they would not be, and a map of homes would break that promise. A seventh interview is not used because its narrator has not cleared it for quotation or paraphrase. We kept three tables because the main finding cannot be shown without them.
>
> *Where:* The Petitioners, 2–6; The Second and Fourth Requests, 5–9; The Third Request, 1–4; Did the Freeway Make a Barrio?, 1, 3, and 5; on consent, Sources and Terms, 4.

**1.4 Open with “The whole street was Mexican.” It settles whose neighborhood this was.**

> Kept and given more room, but not as the opening. Asked a follow-up question, the same narrator names Russian and Japanese neighbors and then explains the sentence: “La calle era de nosotros.” Another narrator remembers her block as about half and half. To open with the line alone would cut the narrator off and write other families out. We open with the petition, which people from all of these communities signed.
>
> *Where:* The Petitioners, 2–5.

**1.5 Give the Spanish.**

> Done. All testimony given in Spanish is printed in Spanish with our English after it. Going back to the Spanish also exposed a serious mistranslation of ours, described below.
>
> *Where:* The Petitioners, 3; The Second and Fourth Requests, 5–7; The Third Request, 1–2.

**1.6 Is “the neighborhood went quietly” really all the record shows?**

> No, and we thank the reader for the question. The sentence was false. The petition was in the files: 212 signatures, two languages, four requests, and a pencilled “No reply nec. File.” It is now the center of the article. We also show people acting one at a time: the treasurer who would not hand over his keys without a check, the family glad to sell, the households that took others in.
>
> *Where:* Introduction, 1; The Petitioners, 5–6; The Second and Fourth Requests, 9; The Third Request, 3–4.

#### Reader 2

**2.1 Compare with tracts that had no freeway. If the rise is the same, say the freeway had no effect and drop the claim.**

> The comparison is made and the claim is dropped, title included. The share rose 25.0 points in the four tracts crossed and 24.9 in the five adjoining.
>
> We do not say that the freeway had no effect, because this comparison cannot show that. The adjoining tracts were affected too: they took in at least 140 displaced Spanish-surname households. The census also widened its category between 1960 and 1970. We report that those arrivals are too few to explain the change next door, and that the corridor lost 730 housing units and 3,110 people.
>
> *Where:* Did the Freeway Make a Barrio?, 1–4; figure 1; Introduction, 4.

**2.2 Compare price with appraisal. If the gap disappears, cut the section and say owners were paid what their property was worth.**

> The test is done and the reader predicted it correctly. At the median both groups were paid 101 percent of the appraisal. Our claim that race entered “across the table” is withdrawn.
>
> We have not drawn the second conclusion, because the appraisal was made by the agency that was paying. Set against the county’s 1957 assessment, which predates adoption of the route, the State’s appraisals ran about 7 percent lower for Spanish-surname owners. Among single houses the gap is 6.7 percent (95 percent interval, 5.2 to 8.1) after allowing for assessment, size, lot, age, tract, and owner occupancy. Controlling for the appraisal alone would hide this. We say what the ledger cannot rule out, including the condition of the houses, and that we have no document explaining the gap.
>
> *Where:* What the Petition Did Not Raise: Price, 1–3; table 2.

**2.3 The motive argument rests on one quotation. Remove it, and keep to the route report.**

> Agreed for the route, and the claim that ethnicity decided it is withdrawn. That section now rests on the report, the hearing summary, the Commission’s resolution, and the petition. We add that a report’s silence is not proof either way.
>
> The quotation stays, in the section on the form, which is its subject. There it does not stand alone, since the ledger shows how the form was used. We also say that the ledger cannot tell whether agents chose whom to ask or owners differed in whether they signed.
>
> *Where:* The First Request, 1–4; The Second and Fourth Requests, 2–4.

**2.4 The oral histories are decoration, and the first is contradicted by the data. Remove them or use them for color.**

> Not followed. The narrator was not estimating a percentage. Asked about other families, the narrator names some and then explains that the street was “ours.” The statement is about belonging, and we now print that exchange. The figure of 46 percent is also an average of four tracts that ran from 38 to 55.
>
> The testimony is evidence for things the ledger does not record: what agents said about the form, what families did while they waited, and what renters were given. It also corrected us. One narrator insists that the money “did come in full,” and another that departures began before the freeway. Both tell against our submitted argument.
>
> *Where:* The Petitioners, 2–4; The Second and Fourth Requests, 5–9; Did the Freeway Make a Barrio?, 1.

**2.5 How do 412 parcels become “412 families”?**

> They do not, and the phrase was an error. Of 412 parcels, 46 were partial takes from which nobody moved, and 41 of the other 366 had no household. The remaining 325 held 550 households and 2,044 people, 64 percent of the households renting. The correction reverses a finding. We had said that Anglo families bore more of the burden. Spanish-surname households were 58 percent of those displaced and 65 percent of the people.
>
> *Where:* Sources and Terms, 1; The Third Request, 1; table 3.

**2.6 Print full regressions, covariates, a tract comparison, a household table, and the original three.**

> The limit is four tables and figures together. The tract comparison is in figure 1 and the households are table 3. Full output for seven regressions and the covariates by group are in the data file, with the parcel data behind them. Of the original three tables, the price table is corrected, the census table is replaced by figure 1, and the table of parcels by use is dropped.
>
> *Where:* Figure 1; tables 1–3; data file, sheets “Regressions” and “Covariates.”

#### Changes nobody asked for

Several correct errors that the readers could not have seen.

- **A mistranslation that reversed a narrator’s meaning.** We had printed “the State paid us through September” and praised the State’s “small mercies.” The Spanish, “el Estado nos pagó hasta septiembre,” means that the State did not pay until September. The paragraph is gone and the passage is now evidence of the wait. The Second and Fourth Requests, 7; note 22.

- **Consent.** The submitted version printed details about one narrator that went beyond the terms of the interview. They have been removed, along with a quotation that fell outside those terms. **We ask that the October version not be circulated further, and that the readers be asked to discard their copies.**

- **“Every narrator described the freeway as a loss” was untrue.** Sharon Mendoza did not, and asked not to be put down as a victim. She is now quoted. The Third Request, 3–4.

- **Partial takes are out of the price comparison.** The submitted table mixed the price of strips with the price of whole properties.

- **“Anglo” is gone as the name of a group.** It had covered Japanese, Armenian, Russian, and Jewish owners, and companies. We count by surname and say so. Sources and Terms, 2.

- **“Caltrans” is now the Division of Highways.** Caltrans did not exist until the 1970s.

- **The route was adopted in February 1958,** not 1957. The First Request, 3.

- **Archival notes now give author, recipient, date, and folder.** The old note to the memorandum had no date, which hid our mistake.

- **The comparison of who went to court is now reported without a conclusion.** The numbers are too small (10 of 150 and 22 of 216).

- **Passages we could not support are cut,** among them house prices in Montebello and Pico Rivera, the conduct of appraisers’ visits, and the description of the overcrossing today. Caro, Davis, Massey and Denton, and the UCLA study are dropped for space. “Brodsky” is corrected to Brodsly.

- **Data file.** Owners’ names, State parcel numbers, and calendar dates are left out, because the file will be posted and could otherwise identify people who were promised they would not be. Day counts and flags stand in for dates, so every printed figure can still be checked.

#### To be checked before proofs

We worked without access to a library. The works below are cited from memory. We believe the details are right but have not confirmed them, nor our one-sentence summaries of the arguments against the texts.

| **Note** | **Work**                                                                   | **Please confirm**                                                                                                          |
|----------|----------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| 3        | Acuña, *A Community Under Siege* (1984)                                    | Publisher’s name as printed; that coverage of freeways runs through the period                                              |
| 4        | Villa, *Barrio-Logos* (2000)                                               | Title, place, year; our summary                                                                                             |
| 5        | Estrada, “If You Build It, They Will Move” (2005)                          | Volume 87, no. 3; pages 287–315; our summary, since we call it the closest to ours                                          |
| 6        | Avila, *The Folklore of the Freeway* (2014)                                | Title, year; our summary                                                                                                    |
| 7        | Mohl, “Stop the Road” (2004)                                               | Volume 30, no. 5; pages 674–706                                                                                             |
| 7        | Brodsly, *L.A. Freeway* (1981)                                             | Spelling of the name, corrected from the submitted version                                                                  |
| 9        | Sánchez, “What’s Good for Boyle Heights” (2004) and *Boyle Heights* (2021) | Article: volume 56, no. 3, pages 633–61. Book: subtitle, place                                                              |
| 14       | Portelli, *The Death of Luigi Trastulli* (1991)                            | Title, year; our summary                                                                                                    |
| 26       | González, *In Search of the Mexican Beverly Hills*                         | Year (2017 or 2018); that it covers Montebello                                                                              |
| 29       | Uniform Relocation Act, § 301(4)                                           | Section number and wording; 84 Stat. 1894; date of signing, January 1971                                                    |
| 7, 8, 17 | Banham; Camarillo, Griswold del Castillo, Romo; Jackson                    | Carried over from the submitted version; not rechecked                                                                      |
| 10       | Census tract reports, 1960 and 1970                                        | Full titles and report numbers, to be added from the printed volumes                                                        |
| 11       | Street, building, and storm drain files, boxes 2–5                         | Folder numbers. The local history in The Petitioners, 1, including the storm drain dates, is carried over and not rechecked |

With thanks to you and to both readers,

The authors, ESW-2025-0187

## ESW-2025-0187\_revised\_article.docx

[Open the file](output/ESW-2025-0187_revised_article.docx) · Word document, 218 KB

#### Abstract

In January 1959, 212 residents of Lorena Hollow, on the Los Angeles Eastside, petitioned the California Highway Commission about the Pomona Freeway. They asked, among other things, that no family have to leave home until it had been paid. The petition was filed without reply. This article follows that request through a ledger of 412 parcels, the State’s correspondence, and interviews with former residents. In 1962 right-of-way agents were told to seek possession before payment, on a form printed only in English, from owners described as “predominantly of Mexican extraction.” Fifty-three percent of Spanish-surname owners whose property was taken whole signed, against 19 percent of other owners; those who signed waited a median of 91 days. The State also appraised Spanish-surname property lower. We find no evidence that the freeway made the Hollow a barrio. What the State’s procedure decided was who would give up a home unpaid.

**Keywords:** Los Angeles Eastside; Mexican American history; freeways; eminent domain; displacement; oral history

#### Introduction

On 12 January 1959 a typed petition with 212 signatures was stamped as received in Sacramento. “We are home owners and renters of the neighborhood called Lorena Hollow,” it began. “We learned of the freeway when it had been decided already.” It made four requests. The first was that the State study again “the line by the railroad, which takes few homes.” The second was that, “if the freeway must come here,” then “no family be asked to leave its home until it has been paid.” The third was help for renters, “for they will get nothing for their homes.” The fourth was that letters to the neighborhood be sent in Spanish as well as in English. Someone wrote in pencil on the first page: “No reply nec. File.”[^1]

This article is mainly about the second request. On 9 February 1962 the District Right of Way Agent told the agents clearing the western half of the Hollow to ask owners, at the first call, to sign over possession before they were paid. The form was printed only in English. “Owners in Unit A,” he explained, “are predominantly of Mexican extraction and are not expected to offer organized opposition. Agents should have little trouble with the form.”[^2] The State took 366 properties in the Hollow whole. On 120 of them it used the form, and the owners waited between 52 and 189 days after giving up possession for the State’s check. On the other 246, keys and check changed hands within ten days of each other.

We argue that this is where the record shows race entering the taking of the Hollow: in the order of events, more than in the choice of route or the bargain over price. Fifty-three percent of owners with Spanish surnames gave up possession on the form, against 19 percent of other owners. The State also appraised Spanish-surname property about 7 percent lower than other property, measured against the county’s 1957 assessments. Once an appraisal had been made, however, both groups were paid the same share of it. What most divided them was who gave up possession before being paid.

Two stronger claims would make a simpler story, and we do not make them. One is that the State chose the Hollow because it was Mexican. The records of the route do not show this. The other is that the freeway turned a mixed district into a barrio. The Spanish-surname share of the tracts it crossed rose by 25 points in the 1960s, and it rose by as much in the tracts next door. The sections below take up the petition’s requests, then the question of price, which it did not raise, and finally what the freeway did and did not change about who lived on the Eastside.

#### Freeways and the Eastside

The displacement of the Mexican American Eastside by freeways is not a new subject. Rodolfo Acuña’s chronicle of the communities east of the river follows their fights over freeways and renewal year by year from 1945.[^3] Raúl Homero Villa placed freeway building within a longer history of confinement and removal, and showed how Chicano writers and artists answered it.[^4] Gilbert Estrada’s article of 2005 is the closest to ours. It traces the freeways that crossed East Los Angeles between 1944 and 1972 and argues that they displaced Mexican communities that had the least power to stop them.[^5] Eric Avila asked why the “freeway revolt” is remembered as a white, middle-class affair when communities of color also opposed freeways, and kept answering them in murals, poems, and festivals after they were built.[^6] Raymond Mohl’s comparison of revolts elsewhere shows how much depended on allies, timing, and access to officials.[^7]

These works establish that freeways fell heavily on the Eastside and that its people objected. We take both as known. What parcel files add is a view of the taking one property at a time: the value that was set, the form that was signed, the day the house had to be empty, and the day the check was drawn. Displacement was a series of dated steps, and inequality could enter at one step and not at another. Our contribution is to find the step.

The Hollow also belongs to the history of the barrio. Albert Camarillo, Richard Griswold del Castillo, and Ricardo Romo explained the growth of Mexican Los Angeles through conquest, labor, cheap land, and exclusion.[^8] George Sánchez has since recovered an Eastside that was multiracial, and at times deliberately so.[^9] The petition of 1959 is a document of that Eastside.

#### Sources and Terms

The files of District VII of the Division of Highways contain a card for each parcel in the Hollow. From the cards, and the county’s 1957 assessment roll, we built a ledger of 412 parcels. It records the assessment, the State’s appraisal, the price, and the dates of offer, settlement, possession, and payment. A parcel is not a family. Forty-six were partial takes, in which the State bought a strip of land and left the building, and nobody had to move. Of the 366 taken whole, 41 had no household on them: they were businesses, vacant lots, and five empty houses. On the other 325, agents listed 550 households and 2,044 people. Our figures for owners concern the 366 properties taken whole unless we say otherwise, and count an owner once for each property.

We sort owners and heads of household by one test, whether the surname is on the Census Bureau’s list of Spanish surnames. It misses some Mexican Americans and takes in some people who were not. We therefore write “Spanish-surname” when we count. Nor do we call everyone else Anglo. The “other” owners had Japanese, Russian, Armenian, Jewish, Italian, and English names, among others, and some were companies. The test does come close to what an agent had in front of him, which was a name on a card.

The census tables count “White persons with Spanish surname” in 1960 and “Persons of Spanish language or Spanish surname” in 1970. The second category is wider, so some of any rise between them is a matter of definition (fig. 1).[^10]

(picture: Schematic map of nine census tracts. The four tracts crossed by the freeway rose from 46.1 to 71.1 percent Spanish surname between 1960 and 1970; the five adjoining tracts rose from 38.2 to 63.1 percent.)

**Figure 1.** Spanish-surname share of population, 1960 → 1970 (percent), in tracts crossed by the Pomona Freeway and adjoining tracts. Schematic. The census counted Spanish surname in 1960 and Spanish language or surname in 1970. Units A and B were construction units. *Source:* U.S. census tract reports.

We also draw on interviews recorded between 2018 and 2023 with people who grew up in or beside the Hollow. Six are quoted. Janice Myers and Sharon Mendoza agreed to be named; the others are cited by number, and we have left out details that might identify them. One further interview is not used because it has not been cleared for print. Spanish is given as spoken, followed by our translation. Six people are not a sample, and they were looking back about sixty years. They know things the files leave out. They also disagree, and we have let them.

#### The Petitioners

The Hollow lay in the dip between Boyle Heights and East Los Angeles proper, across the line between city and county. It was built up mostly between 1906 and 1930, with small frame houses on narrow lots. Men worked in the brickyards, packing houses, and rail yards, and women in canneries and garment shops or at home. A storm drain promised in 1938 was finished in 1954.[^11] Of the 268 single houses on the State’s cards, owners lived in two-thirds.

In 1960, 46.1 percent of the people in the four tracts the freeway would cross had Spanish surnames: 55.0 percent in the westernmost and 37.8 percent in the easternmost. Janice Myers, born Samarin, remembered her block this way:

> We were Molokan on my father’s side, Russian. Next to us were the Okubos, he had the nursery, and then Mrs. Ruiz with the boys, and then Mr. Katz, who was a widower. I want to say it was about half and half, Mexican and everybody else. You learned to eat at other people’s houses.[^12]

A narrator from a family of renters remembered a different street: “Toda la calle era mexicana, todita. Salía uno y era como una sola familia.” (The whole street was Mexican, every bit of it. You went out and it was like one family.) Asked whether there had not been other families, the narrator said:

> Pues sí, había un señor ruso, muy buena gente, y los japoneses de las plantas. Pero la calle era mexicana. Usted me entiende. La calle era de nosotros.
>
> Well, yes, there was a Russian man, very good people, and the Japanese with the plants. But the street was Mexican. You understand me. The street was ours.[^13]

This is not a mistaken count. The narrator names the Russian and Japanese neighbors as soon as they are asked about, then says the sentence again and explains it. The claim is about whose street it was. Alessandro Portelli taught historians to listen for this kind of truth, in which what a narrator means by a statement matters as much as whether it tallies.[^14] Nor does it cancel what Myers remembered. The two streets were in the same neighborhood, and it took both to make the petition.

The petition’s chairman was K. Okubo, its treasurer P. Samarin, and its secretary Mrs. D. Ruiz. Spanish, Russian, Japanese, Armenian, and Jewish surnames fill its eight signature sheets, often on the same sheet. Myers was fourteen:

> They had the petition on the kitchen table. My father was treasurer. Mr. Okubo read it out in English and Mrs. Ruiz’s oldest read it in Spanish, and people lined up out to the porch to sign. They sent it to Sacramento. I don’t think anybody ever wrote back.[^15]

We have found no answer in the files. It would be wrong to say that the Hollow went quietly. It spoke, and the State put what it said in a folder.

#### The First Request: Another Line

In September 1957 the Division compared three lines. Line A, to the north, ran along the edge of “improved residential property” and would take 410 dwellings. Line C, to the south, ran through industrial land beside the railroads and would take 95. Line B ran through the Hollow and would take 575. It was also the cheapest, at \$18.6 million against \$23.95 million for A and \$26.6 million for C, and it gave the best connection to the interchange planned at the river.[^16]

The pages of the report that compare the lines say nothing about the ethnicity of anyone living on them. They say a good deal about value. On Line A, “Property values are well maintained. Considerable comment has been received from property owners.” On Line B, “Values are low and the right of way can be had at moderate cost. A large number of families would be displaced, but the dwellings are near the end of their economic life.” A single dwelling was put at \$10,800 on Line B and \$17,900 on Line A. More than four-fifths of B’s cost advantage over A lay in cheaper right of way. When the taking of homes is measured by their price, a line through inexpensive houses looks like a saving. In a region where segregation had helped to set the price of houses, that was not a neutral measure.[^17]

Nor was everyone equally heard. Notice of the public hearing in November 1957 went to two newspapers and to thirty-seven civic organizations, none with an address in the Hollow. Forty-one people spoke. Twenty-nine opposed Line A, among them an attorney for 84 property owners. Two came from the area of Line B. They asked when property would be bought and were told that no date had been fixed.[^18] On 19 February 1958 the Commission adopted Line B as “the most direct and economical location.”[^19] The petition came eleven months later. Its railroad line would have taken a sixth as many homes and cost \$8 million more.

Was the Hollow chosen because its people were Mexican? The records we have do not say so. The memorandum about owners “of Mexican extraction” cannot answer the question, because it was written four years after the route was adopted, by a District officer to his agents, about a form. The silence of a printed report does not prove that ethnicity was never considered. What can be shown is narrower. The State chose the line with the cheapest right of way, recorded the objections of people it had notified, and heard from the Hollow as a neighborhood only after the decision.

#### The Second and Fourth Requests: Payment and Language

In the ordinary way, title was cleared through escrow and the State paid at about the time it took possession. Owners who went to court were covered too, since the money was deposited there by the day of possession. By February 1962, though, the western half of the Hollow, Unit A, was to be advertised for construction bids that summer, and clearance was behind. The memorandum of 9 February set out a quicker way. From the following Monday, agents would ask for “a signed right of entry, Form RW-14, at the first call wherever there is a prospect of getting it.” The form gave the State possession on a date written in. The check would follow “when title has cleared.”

The sentence about “Mexican extraction” came next, as the reason to expect little trouble. The form was “printed in English only and may be explained in the agent’s own words.” Owners who had an attorney, “or who say that they want payment at the time they give possession,” were to go through escrow and “should not be pressed.” An owner who asked when he would be paid “may be told ‘in due course.’” So the protection that the petition had asked for did exist, for an owner who knew to ask. Nothing in the memorandum tells agents to mention it. Its description of the owners was also loose: 107 of the 206 in Unit A, just over half, had Spanish surnames.

**Table 1.** Possession before payment: Lorena Hollow properties taken whole for the Pomona Freeway, by owner’s surname

|                                           | **Spanish-surname owners** | **Other owners**  | **All**          |
|-------------------------------------------|----------------------------|-------------------|------------------|
| Signed RW-14, Unit A (west)               | 58 of 94 (62%)             | 27 of 91 (30%)    | 85 of 185 (46%)  |
| Signed RW-14, Unit B (east)               | 22 of 56 (39%)             | 13 of 125 (10%)   | 35 of 181 (19%)  |
| Signed RW-14, both units                  | 80 of 150 (53%)            | 40 of 216 (19%)   | 120 of 366 (33%) |
| Days to check, signed: median (range)     | 85.5 (52 to 181)           | 101.5 (53 to 189) | 91 (52 to 189)   |
| Days to check, not signed: median (range) | −1 (−8 to 9)               | 0 (−10 to 9)      | 0 (−10 to 9)     |

*Note:* RW-14 = signed right of entry giving the State possession before payment. Days run from possession to the State’s check; minus = paid before possession. Other = any surname not on the Census list, and companies. *Source:* right-of-way ledger.

Table 1 shows what followed. In Unit A, 62 percent of Spanish-surname owners signed, against 30 percent of others. Part of that gap is timing, because more of the other owners had received offers before the form was introduced. Counting only offers made from 12 February on, the figures are 72 and 47 percent. In July headquarters noted that on the 16th the State had held 63 parcels under the form with no check issued, the same number the ledger gives. It instructed the District that no interest was payable “and none should be offered,” and said it would prefer the form not be used in Unit B “except where the schedule requires it.”[^20] In Unit B it was used less, but the gap remained: 39 percent against 10. It was much the same among owners who lived on the property, for whom giving up possession meant leaving home: 49 of 94 signed, against 20 of 104. Among all owners with offers from 12 February on, allowing for construction unit, assessed value, and whether the owner lived there, the difference is 27 percentage points (95 percent confidence interval, 17 to 37).

The table also shows the limits of the pattern. Forty other owners signed, and their checks took somewhat longer to come. The difference lay in who signed, and the ledger cannot say why. A card without the form does not show whether it was refused or never offered. Agents may have gone first to people they had been told would give little trouble. A form in English may have done its work among people who read Spanish. Other owners may more often have had advice. The memorandum makes each of these plausible and proves none.

It is clearer what signing could be like. One narrator’s mother, who spoke no English, dealt with the agent:

> El señor traía un papel en puro inglés. Le dijo, con señas y con las tres palabras que sabía, firme aquí nomás, para que entren a medir. Ella entendió que iban a medir. Y era para que nos saliéramos.
>
> The man had a paper all in English. He told her, with gestures and the three words he knew, just sign here, so they can come in and measure. She understood that they were going to measure. And it was to make us move out.

This is the fourth request turned around. The family learned what the paper was when a letter came with the date. They left in April, and the payment came four months later:

> Cuatro meses sin casa y sin dinero. El dinero sí llegó completo, eso sí, yo no digo que nos robaron. Pero cuatro meses. Para un rico cuatro meses no es nada.
>
> Four months with no house and no money. The money did come in full, I’ll say that, I’m not saying they robbed us. But four months. To a rich man four months is nothing.[^21]

Another narrator, whose family owned its house, described the same interval: “Nosotros nos salimos en junio, porque ya habíamos firmado el papel ese. Y el Estado nos pagó hasta septiembre.” (We left in June, because we had already signed that paper. And the State didn’t pay us until September.) In between, “mi papá andaba pidiendo prestado con los compadres para la renta de la otra casa” (my father was going around borrowing from his *compadres* for the rent on the other house).[^22]

On 116 of the 120 parcels, possession came before the price had even been agreed, by a median of 16 days. Owners were still settling the price of property they had already given up. We find no sign that it cost them in the price itself, which stood in the same relation to the appraisal whether or not the form was signed. The cost was the wait. The prices of the 120 parcels came to \$1.49 million. In effect their owners lent the State that sum for an average of 96 days, with no interest payable.

Myers’s father, the petition’s treasurer, sold in 1963. “He told the man, I’ll give you the keys when you give me the check. And that is what they did, same day, at the bank. He counted the zeros.” He got the second request for himself, by asking. His daughter understood that this had not been general: “Down at the west end there were people who were out of their houses and still waiting.”[^23]

#### What the Petition Did Not Raise: Price

The petition says nothing about price, and price is where an unequal bargain might be expected. The median Spanish-surname owner was paid \$10,075 and the median other owner \$12,525, or eighty cents to the dollar (table 2). But the properties differed. The median single house in the first group had 835 square feet and in the second 965. The State had its own appraiser value each property, and against that figure the gap disappears. Both groups were paid, at the median, 101 percent of the appraisal, and a regression of price on appraisal finds no reliable difference between them (0.6 percent lower for Spanish-surname owners, with a 95 percent confidence interval from 1.4 lower to 0.2 higher). The thirty-two owners who went to court did better, at a median of 111 percent, but they were few in both groups: 10 of 150 and 22 of 216.

**Table 2.** Price, appraisal, and assessment: medians for Lorena Hollow properties taken whole, by owner’s surname

|                             | **Spanish-surname owners (150)** | **Other owners (216)** | **Ratio** |
|-----------------------------|----------------------------------|------------------------|-----------|
| 1\. Price paid              | \$10,075                         | \$12,525               | 0.80      |
| 2\. State’s appraisal       | \$9,900                          | \$12,325               | 0.80      |
| 3\. County assessment, 1957 | \$2,240                          | \$2,575                | 0.87      |
| 4\. Price ÷ appraisal       | 1.01                             | 1.01                   | 1.00      |
| 5\. Appraisal ÷ assessment  | 4.39                             | 4.73                   | 0.93      |

*Note:* Rows 4 and 5 are medians of each property’s own ratio. Assessments were a fraction of market value. *Source:* right-of-way ledger.

It does not follow that owners were paid what their property was worth. The appraisal was the State’s own, made by the office that would pay. The county’s 1957 roll gives an earlier measure, made by another office before the route was adopted. The county assessed at a fraction of market value, so only the comparison between groups has meaning. The State appraised Spanish-surname property at a median of 4.39 times its assessed value and other property at 4.73. The gap runs the same way in all four tracts. Among single houses, holding constant assessed value, floor area, lot, age, tract, and whether the owner lived there, Spanish-surname property was appraised 6.7 percent lower (95 percent confidence interval, 5.2 to 8.1), or about \$690 on the median Spanish-surname house.

The roll itself does not seem to be the source, since single houses alike in those respects were assessed at about the same level in both groups. We cannot rule out differences that neither the roll nor the cards record, such as the condition of a house or changes on a block after 1957, and we have found no document that explains the gap. We can say where it arose. It was in the appraiser’s figure, before any agent sat down at a kitchen table, and the price then followed the appraisal. Myers remembered her father on his own price: “He said it was fair. He said fair and he said it like it was a bad word.”[^24]

#### The Third Request: Renters, and Where People Went

Counting owners hides most of the people who had to move. Of the 550 displaced households, 352 rented. Spanish-surname owners held 41 percent of the properties taken whole, but Spanish-surname households were 58 percent of the households displaced and 65 percent of the people, well above the 46 percent they formed of the corridor’s population in 1960. A narrator described what renters received:

> La casa no era de nosotros, éramos renteros. El dueño vivía en Alhambra. Él sí cobró. A nosotros nos dieron treinta días y una hoja con direcciones, y la mitad de las direcciones no querían niños, o no querían mexicanos. A los renteros no nos dieron ni un cinco.
>
> The house wasn’t ours, we were renters. The owner lived in Alhambra. He got paid. They gave us thirty days and a sheet of addresses, and half the addresses didn’t want children, or didn’t want Mexicans. Renters, they didn’t give us a nickel.

The family went six blocks: “Todos se fueron aquí cerquita. ¿A dónde más iba uno?” (Everybody went close by. Where else was a person going to go?)[^25] The agents’ sheets bear this out for many families (table 3). Sixty percent of Spanish-surname households had a first address in the nine tracts of figure 1, against 21 percent of others. The sheets do not give reasons. Discrimination was one, by this account. Kin, work, and rent may have been others.

**Table 3.** Lorena Hollow households displaced by the Pomona Freeway and their first address after the move

|                                 | **Spanish surname** | **Other** | **All**     |
|---------------------------------|---------------------|-----------|-------------|
| Households (people)             | 319 (1,326)         | 231 (718) | 550 (2,044) |
| Owned / rented                  | 94 / 225            | 104 / 127 | 198 / 352   |
| Tracts the freeway crossed      | 51 (16%)            | 16 (7%)   | 67 (12%)    |
| Adjoining tracts                | 140 (44%)           | 33 (14%)  | 173 (31%)   |
| Elsewhere in Los Angeles County | 53 (17%)            | 115 (50%) | 168 (31%)   |
| Outside the county              | 13 (4%)             | 30 (13%)  | 43 (8%)     |
| Not recorded                    | 62 (19%)            | 37 (16%)  | 99 (18%)    |

*Note:* By surname of household head. Crossed tracts are C1–C4 and adjoining tracts N1–N5 in figure 1. *Source:* agents’ occupancy sheets.

Not everyone had wanted to stay. “People don’t like it when I say this,” Sharon Mendoza said of her parents’ sale. “It was the best thing that ever happened to my mother. She had been after my father to get out of there since I was born.” By that summer “we had three bedrooms in Montebello and my mother had a yard with a lemon tree. She’d say, gracias al freeway. Half joking.” (Thanks to the freeway.) Her father had signed the petition, “because everybody did.” Her mother missed her *comadres* and for years took two buses back every Thursday.

> I also think if they’d asked us to stay and fixed the sewer we would have stayed. Nobody asked that question. But don’t put me down as a victim, because I’m not one.[^26]

We do not. Her family was paid before it moved. That is what the petition had asked for, and here it was done.

#### Did the Freeway Make a Barrio?

Between 1960 and 1970 the Spanish-surname share of the four tracts the freeway crossed rose from 46.1 to 71.1 percent. It is tempting to credit the freeway. But in the five adjoining tracts that it did not cross, the share rose from 38.2 to 63.1 percent, a gain of 24.9 points against 25.0 (fig. 1). Part of both gains is the wider category of 1970. Whatever drove the rest was at work on both sides of the line. A narrator who lived across the street from the taking said as much of the non-Mexican families:

> They’d been leaving already. The Jewish families were mostly gone by the time I was in junior high. Fairfax, the Valley. The Russians went to Whittier, Montebello. It wasn’t the freeway that started that. It was happening on blocks where there was never going to be a freeway.[^27]

The takings themselves worked in the other direction. Because displaced families were more often Mexican American than the district as a whole, subtracting them from the population of 1960 lowers the Spanish-surname share, from 46.1 to about 43.9 percent.

This does not show that the freeway had no effect. The adjoining tracts are not an untouched comparison. They lay beside the works, and they took people in: at least 140 displaced Spanish-surname households, with 593 people. “What I remember is the people coming in,” the same narrator said. “Every house on our side of the street took somebody.” These arrivals are too few to explain the change next door; without any of the recorded movers, the 1970 share there would still have been 62.4 percent. But nine tracts and two censuses cannot isolate smaller effects. They can tell us that the larger claim, that the freeway turned a mixed district into a barrio, has no support here.

What happened to the corridor itself is plainer. Between the censuses it lost 730 housing units and 3,110 people, 12 and 16 percent, while the adjoining tracts gained slightly in both. The freeway took homes out of a district that was already becoming more Mexican American, and most of the households it removed were Mexican American. Many of them then looked for another home a few streets away.

It also left a road beside the people who stayed. “You’d talk louder,” said the narrator from across the street. “I still talk loud. My wife says, who are you yelling at? I’m yelling at the sixty.”[^28]

#### Conclusion

In January 1959 the people of Lorena Hollow told the State how to take their homes, if it had to. We have found no sign that any of their four requests was granted. The route stood. Agents were sent out with a form in English alone. By one renter’s account, help was thirty days and a list of addresses. And a third of the owners whose property was taken whole, including more than half of those with Spanish surnames, gave it up before they were paid.

For historians, the case suggests reading the taking of land as a sequence. Had we looked only at the route report, we would have found no mention of ethnicity. Had we looked only at prices against appraisals, we would have found equal treatment. The inequality shows when the dates of possession and payment are set side by side, and when the State’s appraisal is checked against a figure the State did not make. The one document we have in which the State’s officers put ethnicity in writing tells agents whom they need not expect to resist. Those owners were “not expected to offer organized opposition,” wrote the District officer, three years after 212 people had organized, in two languages, and written to the Commission.

For the present, as Los Angeles and other cities discuss widening, capping, or removing freeways, the petition offers a practical test of any plan. Who was told, and in what language? What will renters get? Will anyone have to leave before being paid? In January 1971 the Uniform Relocation Act made it federal policy that no owner be required to surrender possession before the agreed price was paid or the money deposited in court.[^29] That was nearly nine years after agents took Form RW-14 to the Hollow, and twelve after the Hollow had asked for the same thing on a kitchen table.

[^1]: K. Okubo, P. Samarin, Mrs. D. Ruiz, and others to the California Highway Commission, petition, received 12 January 1959, Lorena Hollow right-of-way collection, Division of Highways, District VII, Eastside Community Archive (hereafter RW Collection), box 12, folder 9.

[^2]: District Right of Way Agent to Agents, Unit A, memorandum, “Right of Entry,” 9 February 1962, RW Collection, box 14, folder 6.

[^3]: Rodolfo F. Acuña, *A Community Under Siege: A Chronicle of Chicanos East of the Los Angeles River, 1945–1975* (Los Angeles: Chicano Studies Research Center Publications, University of California, 1984).

[^4]: Raúl Homero Villa, *Barrio-Logos: Space and Place in Urban Chicano Literature and Culture* (Austin: University of Texas Press, 2000).

[^5]: Gilbert Estrada, “If You Build It, They Will Move: The Los Angeles Freeway System and the Displacement of Mexican East Los Angeles, 1944–1972,” *Southern California Quarterly* 87, no. 3 (2005): 287–315.

[^6]: Eric Avila, *The Folklore of the Freeway: Race and Revolt in the Modernist City* (Minneapolis: University of Minnesota Press, 2014).

[^7]: Raymond A. Mohl, “Stop the Road: Freeway Revolts in American Cities,” *Journal of Urban History* 30, no. 5 (2004): 674–706. Earlier books on the Los Angeles freeways say less about who was moved: Reyner Banham, *Los Angeles: The Architecture of Four Ecologies* (London: Allen Lane, 1971); David Brodsly, *L.A. Freeway: An Appreciative Essay* (Berkeley: University of California Press, 1981).

[^8]: Albert Camarillo, *Chicanos in a Changing Society: From Mexican Pueblos to American Barrios in Santa Barbara and Southern California, 1848–1930* (Cambridge, MA: Harvard University Press, 1979); Richard Griswold del Castillo, *The Los Angeles Barrio, 1850–1890: A Social History* (Berkeley: University of California Press, 1979); Ricardo Romo, *East Los Angeles: History of a Barrio* (Austin: University of Texas Press, 1983).

[^9]: George J. Sánchez, “‘What’s Good for Boyle Heights Is Good for the Jews’: Creating Multiracialism on the Eastside during the 1950s,” *American Quarterly* 56, no. 3 (2004): 633–61; George J. Sánchez, *Boyle Heights: How a Los Angeles Neighborhood Became the Future of American Democracy* (Oakland: University of California Press, 2021).

[^10]: U.S. Bureau of the Census, census tract reports for the Los Angeles–Long Beach area, 1960 and 1970. Tract labels are ours.

[^11]: Street, building, and storm drain files, Lorena Hollow collection, Eastside Community Archive, boxes 2–5.

[^12]: Janice Myers, interview, 14 June 2018.

[^13]: OH-03, interview in Spanish, 22 February 2019.

[^14]: Alessandro Portelli, *The Death of Luigi Trastulli and Other Stories: Form and Meaning in Oral History* (Albany: State University of New York Press, 1991).

[^15]: Myers, interview.

[^16]: Division of Highways, District VII, *Pomona Freeway: Report on Route Studies, Los Angeles River to the Easterly Limits*, September 1957, 21–23, RW Collection, box 11, folder 2.

[^17]: On race and the valuation of housing, see Kenneth T. Jackson, *Crabgrass Frontier: The Suburbanization of the United States* (New York: Oxford University Press, 1985).

[^18]: Division of Highways, District VII, “Summary of Public Hearing Held 14 November 1957,” RW Collection, box 11, folder 3.

[^19]: California Highway Commission, resolution, 19 February 1958, certified copy, RW Collection, box 11, folder 3.

[^20]: Headquarters Right of Way, Sacramento, to District Right of Way Agent, District VII, memorandum, “Form RW-14, Unit A,” 23 July 1962, RW Collection, box 14, folder 6.

[^21]: OH-07, interview in Spanish, 30 August 2023.

[^22]: OH-04, interview in Spanish, 9 April 2021. In Mexican Spanish *hasta* with a verb of this kind marks when the action at last happened: no payment came before September.

[^23]: Myers, interview.

[^24]: Myers, interview.

[^25]: OH-03, interview.

[^26]: Sharon Mendoza, interview, 3 October 2019. On Mexican American moves to suburbs such as Montebello, see Jerry González, *In Search of the Mexican Beverly Hills: Latino Suburbanization in Postwar Los Angeles* (New Brunswick, NJ: Rutgers University Press, 2018).

[^27]: OH-05, interview, 17 November 2021.

[^28]: OH-05, interview. The Pomona Freeway is State Route 60.

[^29]: Uniform Relocation Assistance and Real Property Acquisition Policies Act of 1970, Pub. L. No. 91-646, § 301(4), 84 Stat. 1894 (1971). Agencies were to follow the policy to the greatest extent practicable.
