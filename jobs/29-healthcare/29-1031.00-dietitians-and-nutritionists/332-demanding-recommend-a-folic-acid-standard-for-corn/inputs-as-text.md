# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PNCNS\_documentation.docx

[Open the file](inputs/PNCNS_documentation.docx) · Word document, 38 KB

Data user documentation, release 1.2, February 2026. Coordinating center: Hueco Valley Health System, Epidemiology and Community Data.

#### 1. Purpose and coverage

PNCNS describes what residents of El Paso County eat and drink. The target population is all residents aged 1 year and over living in households, estimated at 864,500. People in institutions and infants under 12 months are not covered. Fieldwork ran from September 2024 to June 2025.

#### 2. Sample

Households were drawn from 88 census block groups. Women aged 19 to 49 and children under 9 were oversampled, and within the women, block groups with many Spanish-speaking households were oversampled again. 2,190 people completed the interview and at least one recall (response rate 47 percent).

Because of the oversampling, the unweighted file does not look like the county. WT adjusts for selection and non-response and is scaled so that each age and sex group adds to its county population. WT is a person weight and is the same for both recall days.

#### 3. Dietary recalls

Intake was collected as 24-hour recalls by bilingual interviewers using the multiple-pass method. Day 1 was in person. Day 2 was by telephone 4 to 11 days later and was obtained for about 83 percent of participants. NREC in the participant file gives the number of recalls. Parents or caregivers reported for children under 9, with the child helping from age 6.

The recall file is as reported. No usual-intake modeling has been applied to anything in this release. As in other surveys of this type, energy intake is probably underreported by adults.

#### 4. Supplements

Participants were asked to bring out the containers of all vitamins and minerals taken in the past 30 days. Interviewers copied the folate line of the Supplement Facts panel for the amount usually taken in a day and recorded the number of days taken in the past 30. SUPP_FOL is in the units printed on the panel, which for every product recorded was mcg DFE. All the products contained folic acid; none listed methylfolate. Food recalls do not include supplements.

#### 5. Food composition table

PNCNS_food_table.xlsx gives values per 100 g of food as eaten for each FOODCODE. Folic acid is the added form only. Food folate is the folate naturally present.

Corn masa foods carry two extra columns. If the food was made from corn masa flour, the first column is the grams of flour in 100 g of the food. If it was made from fresh masa, the second is the grams of fresh masa. A given tortilla is one or the other, never both. The recall does not tell you which, but MASA_SRC tells you where the food came from.

The table assigns no folic acid to any corn masa food. A few brands do add it. Brand was not recorded, so this could not be reflected.

#### 6. File layouts

PNCNS_participants.csv, one row per person (2,190 rows)

| Column    | Meaning                                    | Codes                                                    |
|-----------|--------------------------------------------|----------------------------------------------------------|
| PID       | Participant number                         |                                                          |
| INT_MONTH | Month of interview                         | YYYY-MM                                                  |
| AGE       | Age in years at interview                  |                                                          |
| SEX       | Sex                                        | 1 male, 2 female                                         |
| HISP      | Hispanic origin                            | 1 yes, 2 no                                              |
| LANG      | Language usually spoken at home            | 1 mostly Spanish, 2 both equally, 3 mostly English       |
| REPRO     | Reproductive status                        | 0 neither or not applicable, 1 pregnant, 2 breastfeeding |
| NREC      | Number of recalls                          | 1 or 2                                                   |
| SUPP_USE  | Any supplement with folate in past 30 days | 1 yes, 2 no                                              |
| SUPP_FOL  | Folate amount per day of use, from panel   | See section 4                                            |
| SUPP_DAYS | Days taken in past 30                      | 1 to 30                                                  |
| WT        | Person weight                              | See section 2                                            |

PNCNS_recalls.csv, one row per food reported (42,567 rows)

| Column   | Meaning                                                 | Codes                                     |
|----------|---------------------------------------------------------|-------------------------------------------|
| PID, DAY | Participant and recall day                              | DAY 1 or 2                                |
| MEAL     | Eating occasion                                         | 1 breakfast, 3 midday, 5 evening, 7 snack |
| LINE     | Line number within the day                              |                                           |
| FOODCODE | Food code                                               | Joins to food table                       |
| GRAMS    | Grams eaten                                             |                                           |
| MASA_SRC | Where a corn masa food came from; blank for other foods | See below                                 |

| MASA_SRC | Meaning                                                 |
|----------|---------------------------------------------------------|
| 1        | Packaged, from a store shelf                            |
| 2        | Tortillería or tamalería, bought over the counter       |
| 3        | Supermarket in-store tortillería                        |
| 4        | Made at home from bagged corn masa flour                |
| 5        | Made at home from fresh masa bought as dough            |
| 6        | Restaurant, food truck, cafeteria or other food service |
| 7        | Bought in Mexico and brought home                       |
| 9        | Does not know                                           |

#### 7. Cautions

Estimates for a group with fewer than 100 participants should be marked as unstable.

Language at home is the best marker in the file for recent immigration. In the 2021 HVHS maternity record review, women who spoke mostly Spanish at home made up 38 percent of births and 52 percent of pregnancies affected by a neural tube defect.

Cite as: PNCNS 2024-25, release 1.2. The survey may be cited publicly; individual records may not be released.

## PNCNS\_food\_table.xlsx

[Open the file](inputs/PNCNS_food_table.xlsx) · Excel workbook, 15 KB

**Sheet: Food table**

| PNCNS 2024-25 Food Composition Table, release 1.2 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All values per 100 g of food as eaten. See survey documentation, section 5. |   |   |   |   |   |   |   |   |
| FOODCODE | Description | Group | Energy, kcal | Folic acid, mcg | Food folate, mcg | Folate, mcg DFE | Corn masa flour, g (if made from flour) | Fresh masa, g (if made from fresh masa) |
| 11111000 | Milk, whole | DAIRY | 61 | 0 | 5 | 5 |   |   |
| 11112110 | Milk, 2% fat | DAIRY | 50 | 0 | 5 | 5 |   |   |
| 11411100 | Yogurt, fruit | DAIRY | 99 | 0 | 9 | 9 |   |   |
| 13110100 | Ice cream | DAIRY | 207 | 0 | 5 | 5 |   |   |
| 14104100 | Cheese, cheddar or Monterey type | DAIRY | 402 | 0 | 27 | 27 |   |   |
| 14131000 | Queso fresco | DAIRY | 299 | 0 | 9 | 9 |   |   |
| 21101110 | Beef, steak or carne asada | MEAT | 217 | 0 | 8 | 8 |   |   |
| 21500100 | Ground beef, cooked | MEAT | 254 | 0 | 9 | 9 |   |   |
| 22101120 | Pork, carnitas or chop | MEAT | 242 | 0 | 4 | 4 |   |   |
| 24120110 | Chicken, grilled or roasted | MEAT | 165 | 0 | 4 | 4 |   |   |
| 24167200 | Chicken, breaded, fried | MEAT | 277 | 12 | 9 | 29 |   |   |
| 25110120 | Liver, beef, cooked | MEAT | 191 | 0 | 253 | 253 |   |   |
| 25210210 | Hot dog, sausage | MEAT | 290 | 0 | 4 | 4 |   |   |
| 25230210 | Ham or luncheon meat | MEAT | 145 | 0 | 4 | 4 |   |   |
| 26155110 | Tuna, canned | MEAT | 116 | 0 | 4 | 4 |   |   |
| 26319120 | Shrimp or fish, cooked | MEAT | 110 | 0 | 9 | 9 |   |   |
| 27116100 | Chile colorado or guisado | MEAT | 142 | 0 | 10 | 10 |   |   |
| 27211100 | Caldo de res | MEAT | 58 | 0 | 11 | 11 |   |   |
| 27243000 | Menudo | MEAT | 64 | 0 | 9 | 9 |   |   |
| 27510240 | Hamburger, single, on bun | GRAIN | 264 | 37 | 20 | 83 |   |   |
| 27520300 | Sandwich, ham and cheese | GRAIN | 252 | 43 | 23 | 96 |   |   |
| 31103000 | Egg, boiled | EGG | 155 | 0 | 44 | 44 |   |   |
| 31105010 | Egg, scrambled | EGG | 149 | 0 | 36 | 36 |   |   |
| 32105180 | Egg with chorizo | EGG | 232 | 0 | 30 | 30 |   |   |
| 41102000 | Beans, black, cooked | LEG | 132 | 0 | 136 | 136 |   |   |
| 41104000 | Beans, pinto, whole, cooked | LEG | 143 | 0 | 158 | 158 |   |   |
| 41205010 | Beans, refried | LEG | 118 | 0 | 86 | 86 |   |   |
| 41301000 | Chickpeas or lentils, cooked | LEG | 150 | 0 | 172 | 172 |   |   |
| 42101000 | Nuts, mixed, or peanuts | NUT | 607 | 0 | 78 | 78 |   |   |
| 42202000 | Peanut butter | NUT | 588 | 0 | 87 | 87 |   |   |
| 51101000 | Bread, white, enriched | GRAIN | 266 | 98 | 22 | 189 |   |   |
| 51150000 | Roll, bolillo, enriched | GRAIN | 281 | 92 | 20 | 176 |   |   |
| 51154100 | Roll, hamburger or hot dog bun | GRAIN | 279 | 84 | 21 | 164 |   |   |
| 51161020 | Pan dulce, concha | GRAIN | 369 | 66 | 18 | 130 |   |   |
| 51161280 | Pan dulce, empanada, fruit | GRAIN | 331 | 52 | 14 | 102 |   |   |
| 51166000 | Croissant | GRAIN | 406 | 61 | 25 | 129 |   |   |
| 51201010 | Bread, whole wheat | GRAIN | 252 | 24 | 36 | 77 |   |   |
| 52215000 | Tortilla, corn, plain | MASA | 218 | 0 | 8 | 8 | 60.5 | 115 |
| 52215010 | Tortilla, corn, fried, for tostada | MASA | 468 | 0 | 7 | 7 | 74 | 141 |
| 52215100 | Tortilla, flour (wheat), enriched | GRAIN | 304 | 88 | 12 | 162 |   |   |
| 52215120 | Tortilla, whole wheat | GRAIN | 290 | 31 | 18 | 71 |   |   |
| 52215200 | Taco shell, corn, hard | MASA | 476 | 0 | 6 | 6 | 79 | 150 |
| 52301000 | Muffin, blueberry | GRAIN | 375 | 43 | 13 | 86 |   |   |
| 53105000 | Cake, frosted | GRAIN | 389 | 27 | 9 | 55 |   |   |
| 53209000 | Cookies, assorted | GRAIN | 480 | 49 | 10 | 93 |   |   |
| 53521100 | Doughnut, yeast, glazed | GRAIN | 421 | 58 | 16 | 115 |   |   |
| 53714220 | Breakfast bar, fortified | CEREAL | 391 | 142 | 18 | 259 |   |   |
| 54301010 | Crackers, saltine type | GRAIN | 418 | 118 | 14 | 215 |   |   |
| 54304000 | Crackers, cheese | GRAIN | 489 | 92 | 12 | 168 |   |   |
| 54401010 | Tortilla chips, corn | MASA | 489 | 0 | 6 | 6 | 83 | 158 |
| 54402080 | Corn chips, extruded masa | MASA | 538 | 0 | 6 | 6 | 67 | 127 |
| 54408010 | Pretzels, hard | GRAIN | 384 | 124 | 16 | 227 |   |   |
| 55101000 | Pancakes, from mix | GRAIN | 227 | 48 | 14 | 96 |   |   |
| 55201000 | Waffle, frozen, toasted | GRAIN | 309 | 70 | 12 | 131 |   |   |
| 56130000 | Pasta, enriched, cooked | GRAIN | 158 | 61 | 8 | 112 |   |   |
| 56201000 | Cereal, wheat, hot, enriched (crema de trigo) | CEREAL | 52 | 40 | 6 | 74 |   |   |
| 56203000 | Oatmeal, cooked from rolled oats | CEREAL | 71 | 0 | 6 | 6 |   |   |

… (67 more rows in the original file)

## PNCNS\_participants.csv

[Open the file](inputs/PNCNS_participants.csv) · CSV table, 81 KB

| PID | INT\_MONTH | AGE | SEX | HISP | LANG | REPRO | NREC | SUPP\_USE | SUPP\_FOL | SUPP\_DAYS | WT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 20001 | 2025-04 | 3 | 1 | 1 | 2 | 0 | 2 | 2 |   |   | 226.3 |
| 20003 | 2025-06 | 3 | 2 | 1 | 1 | 0 | 2 | 2 |   |   | 224.5 |
| 20004 | 2025-05 | 2 | 2 | 1 | 3 | 0 | 2 | 1 | 340 | 15 | 154.9 |
| 20006 | 2025-02 | 1 | 1 | 2 | 3 | 0 | 2 | 2 |   |   | 127.2 |
| 20007 | 2025-06 | 3 | 2 | 1 | 1 | 0 | 2 | 2 |   |   | 128.9 |
| 20010 | 2025-06 | 1 | 1 | 1 | 2 | 0 | 2 | 2 |   |   | 116.8 |
| 20013 | 2025-06 | 1 | 1 | 1 | 1 | 0 | 2 | 2 |   |   | 219.4 |
| 20016 | 2024-09 | 2 | 2 | 1 | 2 | 0 | 2 | 2 |   |   | 99.4 |
| 20017 | 2025-01 | 3 | 2 | 1 | 2 | 0 | 2 | 1 | 400 | 30 | 118.3 |
| 20019 | 2025-03 | 1 | 1 | 1 | 1 | 0 | 2 | 2 |   |   | 116.4 |
| 20021 | 2024-11 | 3 | 1 | 1 | 3 | 0 | 2 | 1 | 200 | 15 | 149.9 |
| 20022 | 2024-12 | 2 | 1 | 2 | 3 | 0 | 1 | 2 |   |   | 119.2 |
| 20025 | 2025-03 | 2 | 1 | 1 | 2 | 0 | 2 | 2 |   |   | 178.1 |
| 20026 | 2025-05 | 1 | 1 | 1 | 1 | 0 | 2 | 2 |   |   | 110.3 |
| 20029 | 2025-02 | 1 | 2 | 1 | 3 | 0 | 1 | 2 |   |   | 123.2 |
| 20030 | 2024-10 | 2 | 2 | 1 | 1 | 0 | 2 | 1 | 200 | 30 | 164.8 |
| 20032 | 2025-03 | 1 | 2 | 1 | 2 | 0 | 2 | 1 | 340 | 30 | 153.1 |
| 20035 | 2025-05 | 1 | 2 | 1 | 2 | 0 | 2 | 1 | 340 | 30 | 59.1 |
| 20038 | 2024-11 | 2 | 1 | 1 | 2 | 0 | 2 | 1 | 340 | 20 | 151.3 |
| 20040 | 2025-02 | 3 | 1 | 2 | 3 | 0 | 1 | 2 |   |   | 225.5 |
| 20043 | 2024-12 | 1 | 1 | 1 | 2 | 0 | 2 | 2 |   |   | 92.9 |
| 20045 | 2025-06 | 1 | 2 | 1 | 1 | 0 | 2 | 1 | 340 | 30 | 182.8 |
| 20048 | 2024-09 | 2 | 1 | 1 | 3 | 0 | 1 | 2 |   |   | 124.7 |
| 20051 | 2025-01 | 3 | 1 | 1 | 2 | 0 | 2 | 2 |   |   | 170.1 |
| 20053 | 2025-05 | 2 | 2 | 1 | 2 | 0 | 2 | 2 |   |   | 120.8 |
| 20056 | 2025-01 | 2 | 1 | 1 | 2 | 0 | 1 | 2 |   |   | 168.3 |
| 20059 | 2024-10 | 2 | 1 | 1 | 3 | 0 | 2 | 2 |   |   | 161.6 |
| 20060 | 2025-04 | 3 | 2 | 1 | 3 | 0 | 2 | 1 | 340 | 12 | 248.9 |
| 20063 | 2025-06 | 1 | 2 | 1 | 2 | 0 | 2 | 2 |   |   | 87.8 |
| 20064 | 2025-06 | 3 | 2 | 1 | 1 | 0 | 2 | 2 |   |   | 159.3 |
| 20065 | 2025-06 | 2 | 1 | 2 | 3 | 0 | 2 | 2 |   |   | 126.3 |
| 20067 | 2024-12 | 2 | 2 | 1 | 1 | 0 | 2 | 2 |   |   | 253.0 |
| 20069 | 2025-04 | 2 | 2 | 1 | 3 | 0 | 2 | 2 |   |   | 84.6 |
| 20072 | 2025-06 | 3 | 1 | 1 | 1 | 0 | 2 | 2 |   |   | 149.1 |
| 20074 | 2025-02 | 1 | 1 | 1 | 3 | 0 | 2 | 2 |   |   | 81.4 |
| 20075 | 2025-06 | 1 | 1 | 1 | 1 | 0 | 2 | 2 |   |   | 110.9 |
| 20076 | 2025-02 | 1 | 1 | 1 | 1 | 0 | 2 | 1 | 400 | 30 | 169.9 |
| 20078 | 2024-10 | 3 | 1 | 1 | 1 | 0 | 2 | 2 |   |   | 165.1 |
| 20081 | 2025-01 | 1 | 1 | 1 | 1 | 0 | 2 | 2 |   |   | 156.2 |
| 20082 | 2025-03 | 2 | 1 | 1 | 1 | 0 | 2 | 2 |   |   | 97.5 |
| 20083 | 2024-12 | 3 | 1 | 1 | 2 | 0 | 2 | 2 |   |   | 131.9 |
| 20086 | 2025-04 | 3 | 1 | 1 | 3 | 0 | 2 | 1 | 340 | 12 | 65.6 |
| 20087 | 2025-01 | 2 | 1 | 2 | 3 | 0 | 2 | 2 |   |   | 116.3 |
| 20090 | 2025-06 | 2 | 1 | 2 | 3 | 0 | 2 | 2 |   |   | 122.3 |
| 20092 | 2024-11 | 3 | 1 | 1 | 1 | 0 | 2 | 2 |   |   | 302.6 |
| 20093 | 2025-03 | 2 | 2 | 1 | 2 | 0 | 2 | 2 |   |   | 248.2 |
| 20095 | 2024-09 | 1 | 2 | 1 | 3 | 0 | 2 | 2 |   |   | 180.6 |
| 20097 | 2024-10 | 1 | 2 | 1 | 2 | 0 | 1 | 1 | 680 | 30 | 212.9 |
| 20100 | 2025-02 | 2 | 1 | 1 | 3 | 0 | 1 | 2 |   |   | 299.2 |
| 20103 | 2025-01 | 1 | 1 | 1 | 1 | 0 | 2 | 1 | 340 | 20 | 83.3 |
| 20105 | 2025-01 | 3 | 1 | 2 | 3 | 0 | 2 | 1 | 340 | 20 | 204.2 |
| 20108 | 2025-01 | 1 | 1 | 1 | 2 | 0 | 2 | 2 |   |   | 180.9 |
| 20109 | 2025-05 | 2 | 2 | 1 | 1 | 0 | 2 | 2 |   |   | 95.9 |
| 20111 | 2025-02 | 2 | 1 | 1 | 1 | 0 | 2 | 2 |   |   | 99.6 |
| 20114 | 2024-12 | 1 | 1 | 1 | 3 | 0 | 1 | 2 |   |   | 122.4 |
| 20116 | 2025-06 | 2 | 1 | 2 | 3 | 0 | 2 | 1 | 400 | 30 | 101.3 |
| 20119 | 2025-05 | 3 | 2 | 1 | 1 | 0 | 2 | 2 |   |   | 120.1 |
| 20122 | 2024-12 | 3 | 2 | 1 | 1 | 0 | 2 | 2 |   |   | 191.9 |
| 20125 | 2024-11 | 3 | 1 | 1 | 2 | 0 | 2 | 2 |   |   | 110.0 |

… (2,131 more rows in the original file)

## PNCNS\_recalls.csv

[Open the file](inputs/PNCNS_recalls.csv) · CSV table, 1.0 MB

| PID | DAY | MEAL | LINE | FOODCODE | GRAMS | MASA\_SRC |
|---|---|---|---|---|---|---|
| 20001 | 1 | 1 | 1 | 57123000 | 27 |   |
| 20001 | 1 | 1 | 2 | 11111000 | 107 |   |
| 20001 | 1 | 5 | 3 | 27116100 | 63 |   |
| 20001 | 1 | 5 | 4 | 52215010 | 9 | 4 |
| 20001 | 1 | 5 | 5 | 92511010 | 155 |   |
| 20001 | 1 | 7 | 6 | 53209000 | 13 |   |
| 20001 | 2 | 1 | 1 | 56208500 | 143 | 5 |
| 20001 | 2 | 1 | 2 | 64104010 | 111 |   |
| 20001 | 2 | 3 | 3 | 58101320 | 102 |   |
| 20001 | 2 | 3 | 4 | 74402100 | 25 |   |
| 20001 | 2 | 3 | 5 | 94000100 | 201 |   |
| 20001 | 2 | 5 | 6 | 58101510 | 93 |   |
| 20001 | 2 | 5 | 7 | 74101000 | 22 |   |
| 20001 | 2 | 5 | 8 | 92511010 | 314 |   |
| 20003 | 1 | 1 | 1 | 53521100 | 52 |   |
| 20003 | 1 | 3 | 2 | 27510240 | 96 |   |
| 20003 | 1 | 3 | 3 | 94000100 | 250 |   |
| 20003 | 1 | 5 | 4 | 58101830 | 90 | 6 |
| 20003 | 1 | 5 | 5 | 41104000 | 32 |   |
| 20003 | 1 | 5 | 6 | 75216000 | 29 |   |
| 20003 | 1 | 5 | 7 | 14104100 | 11 |   |
| 20003 | 1 | 5 | 8 | 94000100 | 359 |   |
| 20003 | 2 | 1 | 1 | 32105180 | 67 |   |
| 20003 | 2 | 1 | 2 | 52215000 | 27 | 6 |
| 20003 | 2 | 1 | 3 | 61210220 | 91 |   |
| 20003 | 2 | 3 | 4 | 58104510 | 73 | 6 |
| 20003 | 2 | 3 | 5 | 74402100 | 15 |   |
| 20003 | 2 | 3 | 6 | 11112110 | 90 |   |
| 20003 | 2 | 5 | 7 | 58101930 | 57 | 2 |
| 20003 | 2 | 5 | 8 | 56205000 | 38 |   |
| 20003 | 2 | 5 | 9 | 92511010 | 137 |   |
| 20003 | 2 | 7 | 10 | 63101000 | 112 |   |
| 20003 | 2 | 7 | 11 | 63107010 | 52 |   |
| 20004 | 1 | 1 | 1 | 57148000 | 50 |   |
| 20004 | 1 | 1 | 2 | 11112110 | 117 |   |
| 20004 | 1 | 3 | 3 | 22101120 | 53 |   |
| 20004 | 1 | 3 | 4 | 52215000 | 24 | 1 |
| 20004 | 1 | 3 | 5 | 41104000 | 91 |   |
| 20004 | 1 | 3 | 6 | 94000100 | 194 |   |
| 20004 | 1 | 5 | 7 | 58104260 | 71 | 1 |
| 20004 | 1 | 5 | 8 | 94000100 | 296 |   |
| 20004 | 1 | 7 | 9 | 54304000 | 8 |   |
| 20004 | 1 | 7 | 10 | 63101000 | 95 |   |
| 20004 | 2 | 1 | 1 | 31105010 | 58 |   |
| 20004 | 2 | 1 | 2 | 51101000 | 20 |   |
| 20004 | 2 | 1 | 3 | 61210220 | 112 |   |
| 20004 | 2 | 3 | 4 | 58101320 | 152 |   |
| 20004 | 2 | 3 | 5 | 75117000 | 15 |   |
| 20004 | 2 | 3 | 6 | 63105010 | 41 |   |
| 20004 | 2 | 3 | 7 | 14131000 | 24 |   |
| 20004 | 2 | 3 | 8 | 64104010 | 105 |   |
| 20004 | 2 | 5 | 9 | 58101320 | 124 |   |
| 20004 | 2 | 5 | 10 | 14131000 | 23 |   |
| 20004 | 2 | 5 | 11 | 92410310 | 228 |   |
| 20004 | 2 | 7 | 12 | 11411100 | 109 |   |
| 20004 | 2 | 7 | 13 | 53209000 | 35 |   |
| 20006 | 1 | 1 | 1 | 53714220 | 19 |   |
| 20006 | 1 | 1 | 2 | 61210220 | 102 |   |
| 20006 | 1 | 3 | 3 | 58101320 | 89 |   |

… (42,508 more rows in the original file)

## discussion\_draft\_3\_folic\_acid\_corn\_masa.pdf

[Open the file](inputs/discussion_draft_3_folic_acid_corn_masa.pdf) · PDF, 68 KB

```
--- page 1 of 3 ---
Discussion Draft No. 3, October 2, 2026. Not filed.
Page 1
DISCUSSION DRAFT NO. 3
Not filed. Circulated for comment only.
Office of Representative Judith Alvarado, Texas House of Representatives
October 2, 2026
A BILL TO BE ENTITLED
AN ACT
relating to the addition of folic acid to corn masa products; providing a civil penalty.
Background note from staff
Wheat flour, pasta, white rice and other enriched cereal grains have carried added folic acid nationally
since 1998. Corn masa has no such requirement, and Texas law is silent. Families who eat corn tortillas
in place of bread therefore get less. About 80 percent of the corn masa products sold in Texas are made
from corn masa flour (2024 shipments, statewide); the rest are made from corn that the producer cooks
and grinds. Staff have not been able to find county figures and would welcome them.
This draft will be discussed by the Border Nutrition Working Group on November 4. Representative
Alvarado intends to have a bill ready for the first day of prefiling, Monday, November 9, 2026.
SECTION 1. DEFINITIONS.
(1) "Corn masa flour" means the dry flour made by cooking corn in an alkaline solution, grinding
it and drying it.
(2) "Fresh masa" means dough made by grinding corn that has been cooked and steeped in an
alkaline solution and that has not been dried to flour. The term does not include dough mixed
from corn masa flour.
(3) "Corn masa product" means a tortilla, tostada, chip, tamale or other food whose principal grain
ingredient is corn masa flour or fresh masa, and includes fresh masa sold as dough.
(4) "Department" means the Department of State Health Services, and "commissioner" means its
commissioner.
SECTION 2. FOLIC ACID REQUIRED.
The working group has not settled on a standard. Four alternatives are offered. Commenters should
support one, with or without changes.
Alternative 1 (flour only). Corn masa flour sold or offered for sale in this state, whether at retail
or to a producer, shall contain not less than 0.7 milligrams of folic acid per pound.
Alternative 2 (flour and fresh masa). Corn masa flour sold or offered for sale in this state,
whether at retail or to a producer, and fresh masa used to make a corn masa product for sale in this
state, shall each contain not less than 0.7 milligrams of folic acid per pound.
Alternative 3 (flour only, higher level). As Alternative 1, but not less than 1.4 milligrams of
folic acid per pound.

--- page 2 of 3 ---
Discussion Draft No. 3, October 2, 2026. Not filed.
Page 2
Alternative 4 (voluntary). No level is required. The department shall publish a list of producers
that add folic acid and may issue a seal for use on their packages.
Under any of Alternatives 1 to 3, the level is the amount found by assay in the flour or fresh masa
as sold or used, without correction for moisture.
SECTION 3. EXEMPTIONS.
(a) Section 2 does not apply to fresh masa made by a producer whose total annual sales of corn
masa products, at all locations and in all markets, are less than 500,000 pounds.
(b) Section 2 does not apply to fresh masa used in a corn masa product that is pressed, cooked or
packed, and sold to the consumer, on the same premises, or to fresh masa sold to the consumer as
dough.
(c) This section does not exempt corn masa flour.
SECTION 4. LABELING.
(a) The principal display panel of a packaged corn masa product subject to Section 2 shall bear, in
type not smaller than 10 point, the statement: "FORTIFIED WITH FOLIC ACID. PREVENTS
BIRTH DEFECTS."
(b) The principal display panel shall also state the milligrams of folic acid in one tortilla or, for
other products, in one serving.
(c) A packaged product that does not bear the statements in (a) and (b) is misbranded and may not
be sold in this state.
SECTION 5. EFFECTIVE DATE AND ENFORCEMENT.
(a) This Act takes effect September 1, 2027, for all producers and products.
(b) Corn masa flour or fresh masa found on a single department assay to contain less than the level
required by Section 2 is adulterated. The department may assess a civil penalty of not more than
$2,500 for each lot.
SECTION 6. EVALUATION, SUSPENSION AND EXPIRATION.
(a) The department shall report on the results of this Act not later than December 1, 2031.
(b) If data available to the department from a representative dietary survey of any county or region
of this state show that more than 5 percent of children one through eight years of age have a total
folic acid intake above the Tolerable Upper Intake Level set by the National Academies, the
commissioner shall suspend Section 2 in that county or region until the percentage is 5 percent or
less.
(c) This Act expires September 1, 2032, unless the report under Subsection (a) finds a statistically
significant reduction (p < 0.05, two-sided) in the prevalence of neural tube defects among
residents of El Paso County, comparing calendar years 2028 through 2030 with calendar years
2024 through 2026.
QUESTIONS FOR COMMENTERS

--- page 3 of 3 ---
Discussion Draft No. 3, October 2, 2026. Not filed.
Page 3
1. Which alternative in Section 2 do you support, at what level and for which products? Can
producers meet it as written?
2. Are the exemptions in Section 3 drawn in the right place? How much of what families actually
eat would each alternative reach, including the women most at risk?
3. Is the label in Section 4 right?
4. Is there a safety concern for young children or older adults, and how should the Act deal with
it?
5. Are the measures of success in Section 6 the right ones? What benefit can honestly be
promised?
HOW TO COMMENT
One letter per organization, not more than four pages including tables, letter-size paper, type not
smaller than 11 point (9 point in tables). Say which alternative you support in the first paragraph.
Where you want different words, give the words. Send to Jeanette Dubois, Legislative Director, by 5:00
p.m. Mountain Time on Friday, October 30, 2026. Every letter is posted in full on the working group's
public page on the day it arrives.
```

## email\_crawford\_2026-10-09.eml

[Open the file](inputs/email_crawford_2026-10-09.eml) · email, 2 KB

```
From: James Crawford MD <james.crawford@huecovalleyhealth.org>
To: Lori Willis <lori.willis@huecovalleyhealth.org>
Cc: Lorraine Alexander <lorraine.alexander@huecovalleyhealth.org>, <>
Date: Fri, 09 Oct 2026 07:18:55 -0600
Subject: RE: folic acid bill - geriatrics concerns

Lori,

You asked for clinical input. I think we should oppose, or stay out of it.

About a third of my panel is on metformin, a good many on PPIs too, and B12 deficiency is common and missed. Folic acid corrects the anemia and lets the nerve damage carry on. We would be putting it in a staple that my patients eat at every meal, so that women in their twenties can benefit. Every older adult in the county is exposed. If you must support something, have the survey people show me how many over-50s would go above the 1,000 mcg limit. I suspect it is a lot.

Second point. A large share of our Hispanic patients carry the MTHFR 677T variant and cannot use folic acid properly. If the state is going to require something it should be L-methylfolate, the active form. I would want the letter to ask for that at a minimum.

I am happy to be told I'm wrong, but with numbers, please.

Jim

James Crawford, MD
Geriatric Medicine, Hueco Valley Health System

-----Original Message-----
From: Lori Willis
Sent: Thursday, October 8, 2026 5:20 PM
To: James Crawford MD
Subject: folic acid bill

Jim, Rep. Alvarado's office wants our comment on the corn masa bill. Anything from the geriatrics side we should know before we take a position? Short is fine.
```

## email\_silva\_coalition\_2026-10-08.eml

[Open the file](inputs/email_silva_coalition_2026-10-08.eml) · email, 2 KB

```
From: Bonnie Silva <bsilva@folatefirstborder.org>
To: Jeanette Dubois <jeanette.dubois@alvarado-office.org>
Cc: Lori Willis <lori.willis@huecovalleyhealth.org>
Date: Thu, 08 Oct 2026 16:42:10 -0600
Subject: Folate First Border Coalition: comment on Discussion Draft No. 3

Dear Jeanette,

Please accept this as the Coalition's comment. We are 41 parents, nurses, promotoras and clinics, and many of us have a child with spina bifida.

We support ALTERNATIVE 3. Here is why.

1. The problem is getting worse. Hueco Valley's own surveillance shows neural tube defects in El Paso County rose 53 percent, from 6.1 per 10,000 births in 2015-2018 to 9.4 per 10,000 in 2020-2023. This is an emergency.

2. Women need 400 micrograms of folic acid a day. At 0.7 mg a pound nobody will get there. At 1.4 mg a pound the average woman in this county will reach 400 from food alone and will not have to depend on a pill she may not be able to afford.

3. It is simple. Double the amount in the flour and you can leave the family tortillerías alone. They have enough to deal with.

4. We expect neural tube defects in the county to fall by half within three years. We are so sure of this that we are comfortable with the expiration clause in Section 6(c). Let the results speak.

5. We love the label. Please keep "PREVENTS BIRTH DEFECTS" in big letters. Mothers need to hear it plainly.

6. On the children's limit in 6(b): fine with us, since fortified foods are safe.

I have copied Lori Willis because we are asking Hueco Valley to sign on to this position with us. Lori, could you let me know by the 23rd?

With gratitude,
Bonnie Silva
Executive Director, Folate First Border Coalition
```

## lab\_report\_CFG-26-0718.pdf

[Open the file](inputs/lab_report_CFG-26-0718.pdf) · PDF, 66 KB

```
--- page 1 of 2 ---
CFG-26-0718
Page 1
Chamizal Food & Grain Laboratory
4410 Doniphan Park Circle, El Paso, TX. Report CFG-26-0718, July 22, 2026
Folic acid, moisture and retention in corn masa flour, fresh masa and tortillas
Client: Hueco Valley Health System, Epidemiology and Community Data (K. Sanders). Samples were bought
at retail or collected by the client with the producers' consent. Folic acid by LC-MS/MS after enzymatic
extraction; added folic acid only, native folate excluded. Expanded measurement uncertainty is 8 percent of
the result (k = 2).
Table 1. Corn masa flour now sold with added folic acid
Three brands whose labels list folic acid. Six lots of each, bought in different weeks. The millers state that all
three are dosed to a target of 0.7 mg per pound.
Lot
Product
Received
Moisture, %
Folic acid,
mcg/100 g as received
A7375
Brand A, 4 lb retail
2026-06-27
10.6
137
A7691
Brand A, 4 lb retail
2026-04-14
10.3
148
A6112
Brand A, 4 lb retail
2026-05-17
10.5
153
A7522
Brand A, 4 lb retail
2026-05-25
10.9
128
A5865
Brand A, 4 lb retail
2026-04-18
10.9
156
A6505
Brand A, 4 lb retail
2026-05-14
9.5
147
B6599
Brand B, 50 lb bakery
2026-05-14
10.6
156
B6248
Brand B, 50 lb bakery
2026-04-23
9.7
148
B6470
Brand B, 50 lb bakery
2026-05-21
9.8
162
B7096
Brand B, 50 lb bakery
2026-06-15
10.6
128
B5014
Brand B, 50 lb bakery
2026-06-15
11.6
172
B7045
Brand B, 50 lb bakery
2026-05-19
11.4
163
C5896
Brand C, 4 lb retail
2026-05-25
10.3
134
C5951
Brand C, 4 lb retail
2026-04-21
10.3
154
C6575
Brand C, 4 lb retail
2026-05-11
10.2
151
C6871
Brand C, 4 lb retail
2026-06-21
11.0
115
C6748
Brand C, 4 lb retail
2026-05-26
11.6
153
C6169
Brand C, 4 lb retail
2026-05-17
10.9
134
Six lots of three brands with no folic acid on the label were also run. All were below the reporting limit of 3
mcg/100 g.

--- page 2 of 2 ---
CFG-26-0718
Page 2
Table 2. Moisture at tortillerías that cook their own corn
One composite of fresh masa at the press and one of finished tortillas per site, May 2026. Finished tortillas
from three flour-based producers averaged 45.6 percent moisture.
Site
Fresh masa,
moisture, %
Tortilla as sold,
moisture, %
Tortillería site 1
54.3
47.3
Tortillería site 2
53.8
47.1
Tortillería site 3
55.3
44.6
Tortillería site 4
51.0
46.2
Tortillería site 5
50.8
44.7
Tortillería site 6
53.2
45.9
Tortillería site 7
54.2
43.9
Tortillería site 8
52.9
45.8
Tortillería site 9
54.0
44.5
Tortillería site 10
52.0
45.8
Tortillería site 11
51.9
44.7
Tortillería site 12
52.6
44.4
Table 3. Retention of added folic acid through pressing, baking and seven days'
storage
Base
Batches
Assay, dough or flour,
dry basis = 100
Assay, tortilla after
7 days, dry basis
Retained, %
SD
Corn masa flour
10
100
86
86
4
Fresh masa
10
100
81
81
6
The loss in fresh masa is put down to its higher pH and the longer hold before baking.
Table 4. Dosing trials in fresh masa
Run at four tortillerías in June 2026 with the client's dietitian present. The dose was chosen to be easy to
assay. It is not a recommendation. Tasters could not tell dosed from undosed tortillas in a triangle test (n =
36, 13 correct).
Mixer
Batches
Dose added,
mcg/100 g as is
Mean
found
Between-
batch CV, %
Within-
batch CV, %
Paddle mixer, 300 lb, premix in dry carrier
8
110
104
9
5
Horizontal mixer, 80 lb, pre-weighed sachet
8
110
101
12
8
Stone mill discharge, hand-mixed, sachet
6
110
96
24
19
Results apply to the samples tested.
Signed copy on file. Laboratory Manager, Chamizal Food & Grain Laboratory
```

## letter\_producers\_association\_2026-10-07.pdf

[Open the file](inputs/letter_producers_association_2026-10-07.pdf) · PDF, 44 KB

```
Border Tortilla and Masa Producers Association
Page 1
Border Tortilla and Masa Producers Association
1120 Texas Avenue, Suite 300, El Paso, Texas. zboudreaux@bordermasaproducers.org
October 7, 2026
Jeanette Dubois, Legislative Director
Office of Representative Judith Alvarado
Discussion Draft No. 3, folic acid in corn masa products
Dear Ms. Dubois:
The Association speaks for 34 producers between Las Cruces and Fort Hancock. Our members want
healthy babies as much as anyone. We also have to make the product, and we ask the working group
to take the following into account.
Flour is enough. By your own staff's figures, flour accounts for 80 percent of corn masa products.
A flour rule reaches four families in five on the first day. Extending the Act to shops that cook their
own corn would add the hardest fifth of the problem for little return. We can support Alternative 1.
The small-producer line is too low. It should be 1,000,000 pounds, and the exemption for product
made and sold on the premises should stay exactly as drafted. A dosing unit costs about $14,000 a
line and lasts five years. Testing runs $1,150 a year. The folic acid itself is next to nothing. For a
shop selling 60,000 pounds that comes to 6.6 cents a pound, on a product that sells for $1.35.
Children are already over the limit. The regional nutrition survey shows this. We added each
child's first-day recall to the supplement amount recorded for that child. Of children aged one to
eight, 18.5 percent are above the safe upper limit for folic acid today, before a single tortilla is
fortified. That is nearly one child in five. With Alternative 2 extended to every shop it would be 21.7
percent. We do not see how a legislature can mandate more of it.
Labels. We have no objection to the front-of-package statement, provided every competitor carries
it, including those shipping from out of state.
Timing. September 1, 2027 is workable for flour mills. It is not workable for anyone else.
We would be glad to host the working group at a member plant. Two of our members supply the
kitchens at Hueco Valley Health System, and we are copying their government relations office.
Sincerely,
Zachary Boudreaux
Executive Director
cc: Lori Willis, Hueco Valley Health System
```

## masa\_producer\_census\_2025.xlsx

[Open the file](inputs/masa_producer_census_2025.xlsx) · Excel workbook, 13 KB

**Sheet: Producers**

| Masa and tortilla producer census, El Paso County market, 2025 volumes |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pounds of finished product per year, except retail flour (pounds of flour). Compiled March to July 2026. Rev. 2, August 14, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Producer | Location | Process | Total sales, all markets, lb | El Paso County: packaged, store shelf, lb | El Paso County: finished and sold on the premises, lb | El Paso County: restaurants and food service, lb | El Paso County: fresh masa sold as dough, lb | El Paso County: retail corn masa flour, lb | Production lines or sites | Adds folic acid now | Remarks |
| M-103 | Molinos Tres Ríos Foods, Inc. | San Antonio, TX | Flour | 61400000 | 4310000 |   | 610000 |   |   | 9 | No | Uses own-mill flour |
| M-106 | Pan Am Tortilla &amp; Snack Co. | Dallas, TX | Flour | 48900000 | 2940000 |   | 340000 |   |   | 7 | No | Tortillas and chips |
| M-109 | Harinera Monclova USA | Laredo, TX | Flour | 33200000 |   |   |   |   | 505000 | 3 | No | Retail bags of corn masa flour, home use; lb of flour |
| M-113 | Maizal Brand Foods | Houston, TX | Flour | 12750000 |   |   |   |   | 235000 | 2 | Yes | Retail bags, labeled enriched since 2019; lb of flour |
| M-115 | Desert Sun Snacks LLC | El Paso, TX | Flour | 9850000 | 1420000 |   | 95000 |   |   | 4 | No | Chips, taco shells |
| M-118 | La Norteña Dorada Tortilla Co. | El Paso, TX | Cooked corn | 8640000 | 1615000 |   | 405000 |   |   | 4 | No | Cooks own corn, packaged line |
| M-121 | MercaFresco Supermarkets (19 in-store tortillerías) | El Paso, TX | Cooked corn | 7950000 |   | 3180000 |   | 118000 |   | 19 | No | Made and sold in store; central masa plant, delivered daily |
| M-125 | Tortillas Doña Elvira | Las Cruces, NM | Flour | 7300000 | 880000 |   | 210000 |   |   | 3 | Yes | Enriched flour in packaged line since March 2024 |
| M-127 | Lone Star Grocers (11 in-store tortillerías) | El Paso, TX | Flour | 5120000 |   | 1040000 |   |   |   | 11 | No | Store bakeries, flour from distributor |
| M-130 | El Molino de Ysleta | El Paso, TX | Cooked corn | 2310000 | 610000 |   | 390000 | 52000 |   | 2 | No | Cooks own corn |
| M-133 | Restaurants pressing their own (132 licensees, estimate) | County | Flour | 1340000 |   |   | 1340000 |   |   |   | No | From 2025 food-establishment permit survey; none cooks corn. Treat as users of purchased flour |
| M-137 | Bodega del Pueblo (4 stores) | El Paso, TX | Flour | 690000 |   | 610000 |   |   |   | 4 | No |   |
| M-139 | Tortillería San Elizario | San Elizario, TX | Cooked corn | 482000 |   | 372000 | 88000 | 9000 |   | 2 | No |   |
| M-142 | Tortillería La Espiga Azul | El Paso, TX | Cooked corn | 471000 |   | 338000 | 112000 | 7000 |   | 2 | No |   |
| M-145 | Tortillería Hermanos Quiroz | Socorro, TX | Cooked corn | 438000 |   | 351000 | 61000 | 14000 |   | 2 | No |   |
| M-149 | Molino Segundo Barrio | El Paso, TX | Cooked corn | 416000 |   | 322000 | 64000 | 22000 |   | 2 | No |   |
| M-151 | Tortillería Alameda | El Paso, TX | Cooked corn | 389000 |   | 301000 | 75000 | 6000 |   | 2 | No |   |
| M-154 | Tortillería Montana Avenue | El Paso, TX | Flour | 356000 |   | 281000 | 66000 |   |   | 1 | No | Switched from cooked corn 2021 |
| M-157 | Tortillería y Tamales Doña Chuy | El Paso, TX | Cooked corn | 342000 |   | 238000 | 52000 | 41000 |   | 2 | No |   |
| M-161 | Nixtamal Lomaland | El Paso, TX | Cooked corn | 297000 |   | 243000 | 43000 | 8000 |   | 2 | No |   |
| M-163 | Tortillería Horizonte | Horizon City, TX | Cooked corn | 281000 |   | 236000 | 31000 | 5000 |   | 2 | No |   |
| M-166 | Tortillería El Puente | El Paso, TX | Cooked corn | 264000 |   | 203000 | 52000 | 4000 |   | 2 | No |   |
| M-169 | Tortillería Los Girasoles | Clint, TX | Cooked corn | 233000 |   | 194000 | 22000 | 9000 |   | 1 | No |   |
| M-173 | Tortillería Zaragoza Road | El Paso, TX | Cooked corn | 218000 |   | 178000 | 33000 | 3000 |   | 1 | No |   |
| M-175 | La Canasta Tortillería | Anthony, TX | Cooked corn | 197000 |   | 121000 | 38000 | 4000 |   | 1 | No |   |
| M-178 | Tortillería Fabens | Fabens, TX | Cooked corn | 176000 |   | 148000 | 17000 | 8000 |   | 1 | No |   |
| M-181 | Tortillería Buena Vista | El Paso, TX | Flour | 172000 |   | 139000 | 25000 |   |   | 1 | No |   |
| M-185 | Tortillería Dyer | El Paso, TX | Cooked corn | 158000 |   | 131000 | 22000 | 2000 |   | 1 | No |   |
| M-187 | Tortillería Monte Vista | El Paso, TX | Cooked corn | 141000 |   | 120000 | 14000 | 5000 |   | 1 | No |   |
| M-190 | Tortillería Eastlake | Horizon City, TX | Flour | 124000 |   | 103000 | 16000 |   |   | 1 | No |   |
| M-193 | Tortillería Rancho Nuevo | Socorro, TX | Cooked corn | 118000 |   | 98000 | 12000 | 6000 |   | 1 | No |   |
| M-197 | Tortillería Delta | El Paso, TX | Cooked corn | 88000 |   | 74000 | 9000 | 3000 |   | 1 | No |   |
| M-199 | Tortillería La Milpita | El Paso, TX | Cooked corn | 76000 |   | 66000 | 6000 | 2000 |   | 1 | No |   |
| M-202 | Antojitos y Masa Carmela | El Paso, TX | Cooked corn | 71000 |   | 49000 | 7000 | 13000 |   | 1 | No |   |
| M-205 | Tortillería Canutillo | Canutillo, TX | Cooked corn | 64000 |   | 57000 | 4000 | 2000 |   | 1 | No |   |
| M-209 | Tortillería El Trompo | El Paso, TX | Flour | 58000 |   | 44000 | 11000 |   |   | 1 | No |   |
| M-211 | Tortillería Tornillo | Tornillo, TX | Cooked corn | 52000 |   | 47000 | 2000 | 3000 |   | 1 | No |   |
| M-214 | Tortillería Pebble Hills | El Paso, TX | Cooked corn | 47000 |   | 42000 | 4000 |   |   | 1 | No |   |
| M-217 | Masa Fresca Trowbridge | El Paso, TX | Cooked corn | 41000 |   | 21000 | 3000 | 16000 |   | 1 | No |   |
| M-221 | Tortillería Mission Trail | Socorro, TX | Flour | 39000 |   | 36000 | 1000 |   |   | 1 | No |   |
| M-223 | Tortillería San Judas | Socorro, TX | Cooked corn | 36000 |   | 33000 | 1000 | 2000 |   | 1 | No |   |
| M-226 | Tortillería Vinton | Vinton, TX | Cooked corn | 31000 |   | 26000 | 2000 | 1000 |   | 1 | No |   |
| M-229 | Tortillería Carolina Drive | El Paso, TX | Cooked corn | 27000 |   | 25000 | 1000 | 1000 |   | 1 | No |   |
| M-233 | Tamales Abuela Cuca | El Paso, TX | Cooked corn | 22000 |   | 9000 | 1000 | 11000 |   | 1 | No |   |
| M-235 | Tortillería Sparks | Sparks, TX | Cooked corn | 16000 |   | 15000 |   | 1000 |   | 1 | No |   |
| M-238 | Molinito Northeast | El Paso, TX | Cooked corn | 12000 |   | 11000 |   | 1000 |   | 1 | No |   |
|   | Total |   |   |   | 11775000 | 9502000 | 4285000 | 379000 | 740000 |   |   |   |

**Sheet: Notes**

- Notes to the producer census
- 1. Covers every producer holding a manufactured-food or retail-food permit that sells corn tortillas, other corn masa foods, fresh masa or corn masa flour into El Paso County. Texas and New Mexico producers are both included.
- 2. Process. "Flour" means the producer starts from purchased or own-mill corn masa flour (or sells it). "Cooked corn" means the producer cooks, steeps and grinds whole corn to fresh masa and never handles flour. No producer in the census uses both.
- 3. "Finished and sold on the premises" is product pressed, cooked or packed and sold to the public at the same address. For the survey's MASA\_SRC codes, the three supermarket companies are code 3 and all other producers with volume in this column are code 2.
- 4. Product bought in Ciudad Juárez and carried across by households is not in the census.
- 5. Volumes were self-reported; nine were checked against sales-tax filings and agreed within 6 percent. Tortillería Rancho Nuevo did not respond and was estimated from permit-inspection throughput.
- 6. Tortillería Quinto Barrio and Tortas y Tortillas Lupita closed in January 2026 and were removed in Rev. 2.
- 7. Producers gave volumes in confidence. Figures for a single producer, or a group of fewer than three, are not to appear in anything released outside Hueco Valley Health System.
- K. Sanders, Epidemiology and Community Data

## ntd\_surveillance\_2014-2024.xlsx

[Open the file](inputs/ntd_surveillance_2014-2024.xlsx) · Excel workbook, 10 KB

**Sheet: Cases**

| Neural tube defects, El Paso County residents, by year of delivery or expected delivery |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Source: HVHS Perinatal Surveillance extract, run September 22, 2026 (ref PS-0926-04) |   |   |   |   |   |   |   |   |
| Year | Live births, all | Live births, Hispanic mothers | Anencephaly | Spina bifida | Encephalocele | Total cases | Total cases, Hispanic mothers | Rate per 10,000 live births |
| 2014 | 13120 | 11100 | 3 | 4 | 1 | 8 | 7 | 6.0976 |
| 2015 | 12960 | 10990 | 2 | 4 | 1 | 7 | 6 | 5.4012 |
| 2016 | 12710 | 10820 | 3 | 5 | 1 | 9 | 7 | 7.081 |
| 2017 | 12480 | 10630 | 2 | 5 | 0 | 7 | 7 | 5.609 |
| 2018 | 12290 | 10510 | 3 | 4 | 1 | 8 | 7 | 6.5094 |
| 2019 | 11940 | 10240 | 3 | 6 | 1 | 10 | 9 | 8.3752 |
| 2020 | 11520 | 9910 | 4 | 6 | 1 | 11 | 9 | 9.5486 |
| 2021 | 11410 | 9820 | 3 | 6 | 1 | 10 | 10 | 8.7642 |
| 2022 | 11460 | 9890 | 4 | 5 | 2 | 11 | 10 | 9.5986 |
| 2023 | 11230 | 9730 | 4 | 7 | 0 | 11 | 10 | 9.7952 |
| 2024 | 11050 | 9590 | 3 | 6 | 1 | 10 | 9 | 9.0498 |

**Sheet: By ascertainment source**

| Same cases by how they were ascertained |   |   |   |
|---|---|---|---|
| Year | Delivery record (live birth or fetal death) | Prenatal diagnosis only, no delivery record | Total |
| 2014 | 8 | n/c | 8 |
| 2015 | 7 | n/c | 7 |
| 2016 | 9 | n/c | 9 |
| 2017 | 7 | n/c | 7 |
| 2018 | 8 | n/c | 8 |
| 2019 | 7 | 3 | 10 |
| 2020 | 8 | 3 | 11 |
| 2021 | 6 | 4 | 10 |
| 2022 | 8 | 3 | 11 |
| 2023 | 7 | 4 | 11 |
| 2024 | 6 | 4 | 10 |

**Sheet: Notes**

- Notes
- Denominators are resident live births from birth certificates. Multiple defects are counted once, under the most severe.
- n/c = not collected. The maternal-fetal medicine clinics began sending prenatal diagnoses on January 1, 2019. Before then cases came from delivery records only.
- Encephalocele is included in the total to match the state convention.
- Counts of 1 to 4 in any cell, and anything that lets one be worked out, are for internal use only and are not to be released. Multi-year totals are the usual way round this.
- Questions: Keoni Sanders, Epidemiology and Community Data
