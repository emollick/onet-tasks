# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## extract\_notes\_DS-26-0418.docx

[Open the file](inputs/extract_notes_DS-26-0418.docx) · Word document, 37 KB

**Cobbs Creek Benefit Administrators**

**Extract notes: risk score files for the Riggers & Millwrights Fund**

Prepared by Sanjay Lawson, Data Services  
5 October 2026. Request no. DS-26-0418

##### Files

| File                        | Rows   | Contents                                                                                                                                                             |
|-----------------------------|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| member_year_matrix.csv      | 10,462 | One row per adult per feature year: 3,506 for 2022, 3,457 for 2023, 3,499 for 2024. 4,509 different people. 73 candidate fields and the outcome.                     |
| scoring_file_2025-01-06.csv | 3,566  | The file loaded to the scoring table on 6 January 2025 for feature year 2024, as it was loaded, with the pilot score it produced. Same 73 fields. No outcome column. |

##### How the matrix was made

- Built from the warehouse on 14 September 2026 in one pass for all three years.

- A person is in a year if aged 18 to 64 on 31 December, eligible on that date, and covered through the following calendar year. Medicare-primary retirees are out.

- Medical and pharmacy fields count by date of service or fill, inside the windows in the dictionary.

- Outcomes run through 31 December 2025.

- 67 people in the January 2025 file are not in the 2024 rows of the matrix. Employers report hours late, and these people were later found to have lost eligibility.

##### The scoring table

- Holds up to ten fields, each with one weight, and a constant. Score = constant + sum of weight × field.

- Reads the field as it stands in the file. It cannot combine fields, take ratios, cap values or look up codes. Text and dates are not accepted.

- A blank is read as zero.

- Runs once a year, in the first full week of January, on whatever is in our systems that morning. Next run: 5 January 2027, for feature year 2026.

##### January 2025 pilot run

The pilot score was loaded and a list was printed, but nobody was called from it. The nurse position was vacant from November 2024 until Ann Cunningham started in March 2026. No list was run in January 2026.

## feed\_rates\_2027.xlsx

[Open the file](inputs/feed_rates_2027.xlsx) · Excel workbook, 7 KB

**Sheet: 2027 rates**

| Delaware River Riggers &amp; Millwrights Health and Welfare Fund |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Data feeds: supplier rates for calendar 2027 |   |   |   |   |   |   |   |
| Compiled by the Fund office, 2 October 2026, from supplier quotes and renewals |   |   |   |   |   |   |   |
| Source code | Feed | Supplier | Basis of charge | Rate | Other yearly charges | One-off set-up | Remarks |
| FO | Eligibility | Fund office | No charge | 0 | 0 | 0 |   |
| MM | Member master | Cobbs Creek Benefit Administrators | In the administration fee | 0 | 0 | 0 |   |
| MC | Medical claims | Cobbs Creek Benefit Administrators | In the administration fee | 0 | 0 | 0 |   |
| RX | Pharmacy weekly file | Tilden Rx | Flat, per month | 850 | 0 | 0 | Free under the old contract. Charged from 1 January 2027. All pharmacy fields come in the one file |
| AD | Hospital admission/discharge messages, daily | Two Rivers Health Information Exchange | Per covered life per month, all covered lives including children | 0.18 | 900 | 3500 | A state grant pays for this through 31 December 2026. Other yearly charge is connection maintenance. Set-up covers the new interface |
| HR | Health questionnaire | Fairmount Wellness | Per returned form | 6.1 | 6600 | 0 | Rate covers keying at \$1.10 and the \$5.00 gift card. Other yearly charge is printing, mailing and the web form |
| CE | Consumer data append | Larkfield Data | Per adult record per year | 1.45 | 0 | 250 |   |
| GR | Risk grouper license | Corvane Analytics | Per covered life per month, all covered lives including children | 0.085 | 0 | 0 | One run a year, in June |
| NL | Nurse advice line call log | Fairmount Wellness |   |   |   |   | Contract ended 30 June 2024. Not renewed |

**Sheet: Counts for billing**

| Count | Number | As of |
|---|---|---|
| Covered lives, all ages | 6243 | Billing basis for 2027, average of the 12 months to 30 September 2026 |
| Adults aged 18 to 64 | 3948 | 30 September 2026 |
| Questionnaires returned, 2023 | 1141 | Year end |
| Questionnaires returned, 2024 | 1196 | Year end |
| Questionnaires returned, 2025 | 1190 | Year end. Use for the 2027 estimate |

## field\_dictionary.xlsx

[Open the file](inputs/field_dictionary.xlsx) · Excel workbook, 11 KB

**Sheet: Fields**

| No. | Field | Source | Values | Description |
|---|---|---|---|---|
| 1 | age | FO | whole years | Age at 31 December of the feature year |
| 2 | sex\_m | FO | 0/1 | 1 = male on enrollment card |
| 3 | relation | FO | text | M member, S spouse, D adult dependent child |
| 4 | coverage\_tier | FO | 1-4 | 1 member only, 2 member + spouse, 3 member + child(ren), 4 family |
| 5 | plan\_option | FO | text | A = Plan A, B = Plan B, R = retiree plan |
| 6 | hire\_date | FO | date | Date member first reported by a contributing employer. Family members carry the member's date |
| 7 | employer\_no | FO | code | Contributing employer number, last reported |
| 8 | zip5 | FO | code | Home ZIP |
| 9 | lodge\_no | FO | code | Local lodge of the member |
| 10 | hours\_worked\_12m | FO | hours | Hours reported for the member in the feature year. Blank for spouses and dependents |
| 11 | hours\_bank | FO | hours | Banked hours at 31 December. Blank for spouses and dependents |
| 12 | months\_elig\_12m | FO | months | Months eligible in the feature year |
| 13 | retiree | FO | 0/1 | 1 = pre-Medicare retiree |
| 14 | chronic\_cond\_count | MM | count | Number of chronic conditions on the member's record |
| 15 | pcp\_on\_file | MM | 0/1 | 1 = a primary care physician is named on the member's record |
| 16 | lang\_pref | MM | text | Preferred language. Blank = not asked |
| 17 | marital\_status | MM | text | M, S, D, W, U (unknown) |
| 18 | ed\_visits\_12m | MC | count | Emergency department visits, 1 January to 31 December, not followed by admission |
| 19 | ed\_visits\_90d | MC | count | As above, 3 October to 31 December |
| 20 | ip\_admits\_12m | MC | count | Inpatient admissions in the year, planned and unplanned |
| 21 | ip\_days\_90d | MC | days | Inpatient days for stays beginning 3 October to 31 December |
| 22 | obs\_stays\_12m | MC | count | Observation stays in the year |
| 23 | pcp\_visits\_12m | MC | count | Primary care office visits |
| 24 | spec\_visits\_12m | MC | count | Specialist office visits |
| 25 | urgent\_care\_12m | MC | count | Urgent care visits |
| 26 | telehealth\_12m | MC | count | Telehealth visits, any specialty |
| 27 | imaging\_12m | MC | count | Outpatient imaging procedures |
| 28 | pt\_visits\_12m | MC | count | Physical and occupational therapy visits |
| 29 | allowed\_12m | MC | dollars | Medical allowed amount, service dates in the year |
| 30 | allowed\_90d | MC | dollars | Medical allowed amount, service dates 3 October to 31 December |
| 31 | member\_cost\_share\_12m | MC | dollars | Deductible, copay and coinsurance, service dates in the year. Capped at the \$3,250 out-of-pocket limit |
| 32 | dx\_chf | MC | 0/1 | Heart failure coded on any claim in the 24 months to 31 December |
| 33 | dx\_cad | MC | 0/1 | Coronary artery disease, same rule |
| 34 | dx\_copd | MC | 0/1 | COPD, same rule |
| 35 | dx\_asthma | MC | 0/1 | Asthma, same rule |
| 36 | dx\_dm | MC | 0/1 | Diabetes, same rule |
| 37 | dx\_ckd | MC | 0/1 | Chronic kidney disease, same rule |
| 38 | dx\_htn | MC | 0/1 | Hypertension, same rule |
| 39 | dx\_bh | MC | 0/1 | Depression, anxiety or bipolar disorder, same rule |
| 40 | dx\_msk | MC | 0/1 | Back, neck or joint disorder, same rule |
| 41 | dx\_cancer | MC | 0/1 | Active cancer, same rule |
| 42 | rx\_class\_count | RX | count | Distinct therapeutic classes filled in the year |
| 43 | rx\_fills\_12m | RX | count | Prescription fills in the year |
| 44 | rx\_allowed\_12m | RX | dollars | Pharmacy allowed amount in the year |
| 45 | rx\_generic\_pct | RX | 0-1 | Share of fills dispensed as generic. Blank = no fills |
| 46 | saba\_fills\_12m | RX | count | Fills of short-acting beta-agonist inhalers (albuterol, levalbuterol) |
| 47 | controller\_fills\_12m | RX | count | Fills of inhaled corticosteroid inhalers, alone or combined with a long-acting bronchodilator |
| 48 | steroid\_bursts\_12m | RX | count | Short courses of oral corticosteroid |
| 49 | insulin | RX | 0/1 | 1 = any insulin fill in the year |
| 50 | opioid\_days\_12m | RX | days | Days' supply of opioids |
| 51 | pdc\_statin | RX | 0-1 | Proportion of days covered, statins. Blank = fewer than two fills |
| 52 | pdc\_rasa | RX | 0-1 | Proportion of days covered, ACE inhibitors / ARBs. Blank = fewer than two fills |
| 53 | pdc\_diabetes | RX | 0-1 | Proportion of days covered, non-insulin diabetes drugs. Blank = fewer than two fills |
| 54 | adt\_ed\_180d | AD | count | Emergency registrations at participating hospitals, 5 July to 31 December, not followed by admission |
| 55 | adt\_disch\_90d | AD | count | Inpatient discharges at participating hospitals, stays beginning 3 October to 31 December |
| 56 | adt\_los\_90d | AD | days | Total days for the stays in adt\_disch\_90d |
| 57 | hra\_done | HR | 0/1 | 1 = health questionnaire returned for the feature year |
| 58 | hra\_q1 | HR | 1-5 | Questionnaire item 1. Blank = questionnaire not returned |
| 59 | hra\_q2 | HR | 0-7 | Questionnaire item 2. Blank = questionnaire not returned |

… (14 more rows in the original file)

**Sheet: Sources**

| Code | Source | How it reaches us |
|---|---|---|
| FO | Fund office eligibility system | Nightly file from the Fund office |
| MM | Member master | Our own system. One record per person, joined on member\_id |
| MC | Medical claims | Our own claims system. Selected by date of service |
| RX | Pharmacy claims | Weekly file from the pharmacy benefit manager, adjudicated at the counter |
| AD | Hospital admission, discharge and transfer messages | Daily file, Two Rivers Health Information Exchange |
| HR | Health questionnaire | Returned forms keyed by Fairmount Wellness. Items as numbered on the form |
| CE | Consumer data append | Yearly match on name and address, Larkfield Data |
| GR | Risk grouper | Run by us under license from Corvane Analytics |
| NL | Nurse advice line | Monthly call log, Fairmount Wellness |

**Sheet: Keys and outcome**

| Column | File | Description |
|---|---|---|
| member\_id | both | Person number. The same person keeps the same number in every year |
| feature\_year | both | Calendar year the fields describe |
| risk\_run\_date | both | Date of the grouper run carried in risk\_score. Reference only |
| acute\_next\_year | matrix | 1 = in the calendar year after feature\_year the person had at least one unplanned inpatient admission, or two or more emergency department visits not followed by admission. Otherwise 0 |
| pilot\_score | scoring file | Score from the pilot model, loaded 6 January 2025 |

## health\_questionnaire\_2024.pdf

[Open the file](inputs/health_questionnaire_2024.pdf) · PDF, 3 KB

```
Member Health Questionnaire 2024
Delaware River Riggers & Millwrights Health and Welfare Fund
For every covered adult. Please answer all eight items, sign at the bottom and return by 15 November 2024. We will
send you a $5 gift card when we receive your form. Your answers may be used to invite you into the Fund nurse's
care program.
1
In general, would you say your health is:
1 Excellent
2 Very good
3 Good
4 Fair
5 Poor
2
On how many days in a usual week are you active for 30 minutes or more?
0
1
2
3
4
5
6
7
3
Do you smoke cigarettes or use other tobacco now?
1 Yes
0 No
4
In the past four weeks, how much did pain interfere with your normal work?
1 Not at all
2 A little
3 Moderately
4 Quite a bit
5 Extremely
5
In the past year, did you skip or stretch a medicine because of what it cost?
1 Yes
0 No
6
Do you live alone?
1 Yes
0 No
7
Has a parent, brother or sister ever had heart disease, a stroke or diabetes before age 60?
1 Yes
0 No
8
Have you seen a dentist in the past 12 months?
1 Yes
0 No
Name
Member ID
Signature
Date
Return to Fairmount Wellness, member forms desk. Form HQ-24, rev. 08/2024
```

## member\_year\_matrix.csv

[Open the file](inputs/member_year_matrix.csv) · CSV table, 2.1 MB

| member\_id | feature\_year | age | sex\_m | relation | coverage\_tier | plan\_option | hire\_date | employer\_no | zip5 | lodge\_no | hours\_worked\_12m | hours\_bank | months\_elig\_12m | retiree | chronic\_cond\_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M100024 | 2022 | 29 | 1 | S | 1 | A | 2015-04-24 | 1293 | 19135 | 1906 |   |   | 12 | 0 | 2 |
| M100047 | 2022 | 45 | 1 | M | 4 | A | 2015-06-17 | 1122 | 19137 | 690 | 1627 | 192 | 12 | 0 | 1 |
| M100056 | 2022 | 45 | 0 | M | 4 | A | 2022-10-23 | 1506 | 19136 | 690 | 1588 | 74 | 3 | 0 | 3 |
| M100071 | 2022 | 33 | 1 | M | 4 | A | 2011-07-21 | 1497 | 19023 | 1906 | 1508 | 111 | 12 | 0 | 2 |
| M100081 | 2022 | 49 | 0 | M | 4 | A | 2007-02-25 | 1344 | 18102 | 542 | 1185 | 0 | 12 | 0 | 1 |
| M100097 | 2022 | 50 | 0 | M | 2 | A | 2022-10-21 | 1128 | 18102 | 542 | 1311 | 271 | 3 | 0 | 5 |
| M100116 | 2022 | 48 | 1 | M | 4 | A | 2015-12-09 | 1401 | 19154 | 542 | 1844 | 213 | 12 | 0 | 1 |
| M100123 | 2022 | 39 | 1 | M | 3 | A | 2003-12-14 | 1188 | 19021 | 113 | 1083 | 527 | 12 | 0 | 2 |
| M100129 | 2022 | 34 | 1 | S | 3 | B | 2014-06-14 | 1113 | 19020 | 542 |   |   | 12 | 0 | 1 |
| M100137 | 2022 | 25 | 0 | S | 3 | A | 2017-06-22 | 1443 | 19148 | 542 |   |   | 12 | 0 | 1 |
| M100148 | 2022 | 49 | 1 | M | 2 | B | 2014-09-23 | 1122 | 19032 | 690 | 1062 | 326 | 12 | 0 | 10 |
| M100162 | 2022 | 40 | 1 | M | 4 | A | 2021-03-11 | 1146 | 19135 | 542 | 997 | 428 | 12 | 0 | 2 |
| M100173 | 2022 | 44 | 0 | S | 2 | A | 2022-12-20 | 1245 | 19136 | 113 |   |   | 1 | 0 | 1 |
| M100181 | 2022 | 43 | 1 | S | 4 | A | 2002-09-06 | 1182 | 19142 | 542 |   |   | 12 | 0 | 1 |
| M100200 | 2022 | 32 | 0 | M | 4 | B | 2019-09-28 | 1488 | 19136 | 1906 | 1504 | 446 | 12 | 0 | 1 |
| M100217 | 2022 | 38 | 1 | M | 1 | A | 2007-01-09 | 1464 | 19114 | 542 | 1103 | 647 | 12 | 0 | 1 |
| M100243 | 2022 | 50 | 1 | M | 1 | A | 1996-09-03 | 1425 | 19023 | 113 | 1466 | 564 | 9 | 0 | 2 |
| M100259 | 2022 | 47 | 0 | M | 4 | A | 2007-06-09 | 1497 | 19136 | 690 | 913 | 193 | 12 | 0 | 3 |
| M100286 | 2022 | 33 | 0 | S | 4 | B | 2011-08-27 | 1359 | 18015 | 113 |   |   | 12 | 0 | 1 |
| M100293 | 2022 | 64 | 0 | M | 2 | A | 2007-07-15 | 1482 | 19023 | 690 | 0 | 0 | 12 | 1 | 3 |
| M100296 | 2022 | 30 | 1 | S | 4 | A | 2015-09-02 | 1440 | 19007 | 690 |   |   | 12 | 0 | 1 |
| M100312 | 2022 | 54 | 0 | M | 1 | A | 2005-05-10 | 1494 | 19114 | 1906 | 1616 | 129 | 12 | 0 | 0 |
| M100326 | 2022 | 42 | 1 | M | 4 | A | 2014-07-22 | 1413 | 18015 | 690 | 1608 | 528 | 12 | 0 | 0 |
| M100336 | 2022 | 38 | 0 | M | 3 | B | 2022-03-05 | 1182 | 19114 | 542 | 1412 | 122 | 10 | 0 | 0 |
| M100348 | 2022 | 32 | 1 | S | 4 | A | 2017-06-13 | 1404 | 18102 | 542 |   |   | 12 | 0 | 1 |
| M100353 | 2022 | 44 | 0 | S | 2 | B | 2000-12-07 | 1380 | 19094 | 690 |   |   | 12 | 0 | 4 |
| M100359 | 2022 | 60 | 1 | M | 4 | B | 1989-11-27 | 1281 | 19446 | 690 | 1385 | 608 | 12 | 0 | 1 |
| M100366 | 2022 | 55 | 0 | M | 1 | B | 1998-08-18 | 1245 | 19057 | 1906 | 789 | 562 | 12 | 0 | 9 |
| M100373 | 2022 | 32 | 1 | S | 2 | R | 2011-08-21 | 1437 | 19136 | 690 |   |   | 12 | 0 | 0 |
| M100386 | 2022 | 33 | 1 | M | 4 | A | 2009-04-06 | 1359 | 19136 | 113 | 977 | 540 | 12 | 0 | 0 |
| M100399 | 2022 | 42 | 0 | M | 2 | B | 2022-12-27 | 1398 | 19021 | 542 | 1151 | 480 | 1 | 0 | 3 |
| M100410 | 2022 | 55 | 0 | M | 4 | A | 2009-04-11 | 1440 | 19137 | 690 | 1424 | 330 | 12 | 0 | 2 |
| M100413 | 2022 | 36 | 1 | M | 4 | B | 2012-07-11 | 1113 | 19137 | 690 | 1864 | 229 | 12 | 0 | 5 |
| M100423 | 2022 | 49 | 0 | S | 4 | B | 2016-05-24 | 1263 | 19137 | 690 |   |   | 12 | 0 | 3 |
| M100435 | 2022 | 26 | 1 | S | 1 | B | 2021-09-17 | 1437 | 08081 | 1906 |   |   | 12 | 0 | 2 |
| M100447 | 2022 | 32 | 1 | M | 2 | A | 2019-07-20 | 1296 | 19137 | 542 | 2119 | 112 | 12 | 0 | 8 |
| M100468 | 2022 | 48 | 1 | M | 4 | R | 2007-07-22 | 1518 | 19023 | 113 | 1701 | 47 | 12 | 0 | 1 |
| M100474 | 2022 | 64 | 1 | S | 4 | A | 2004-02-28 | 1350 | 19023 | 113 |   |   | 12 | 1 | 11 |
| M100484 | 2022 | 36 | 1 | M | 1 | A | 2017-06-05 | 1131 | 19147 | 542 | 1222 | 453 | 12 | 0 | 2 |
| M100490 | 2022 | 64 | 0 | S | 4 | A | 2018-04-20 | 1353 | 19142 | 690 |   |   | 12 | 1 | 3 |
| M100499 | 2022 | 46 | 1 | M | 2 | A | 2016-04-27 | 1296 | 19147 | 542 | 1401 | 458 | 12 | 0 | 1 |
| M100510 | 2022 | 32 | 0 | M | 4 | A | 2012-01-06 | 1227 | 18102 | 542 | 1139 | 524 | 7 | 0 | 1 |
| M100521 | 2022 | 49 | 0 | M | 1 | B | 2016-03-26 | 1449 | 08030 | 542 | 1270 | 282 | 12 | 0 | 4 |
| M100528 | 2022 | 50 | 0 | M | 4 | B | 1998-10-14 | 1410 | 19134 | 690 | 1655 | 412 | 12 | 0 | 0 |
| M100532 | 2022 | 45 | 1 | M | 3 | A | 2018-02-25 | 1239 | 19136 | 542 | 1130 | 410 | 12 | 0 | 3 |
| M100543 | 2022 | 64 | 1 | S | 2 | A | 2005-01-16 | 1380 | 19057 | 690 |   |   | 12 | 0 | 2 |
| M100552 | 2022 | 51 | 0 | S | 2 | A | 2001-09-27 | 1170 | 19136 | 1906 |   |   | 12 | 0 | 2 |
| M100559 | 2022 | 47 | 0 | S | 1 | A | 1995-07-20 | 1131 | 19145 | 542 |   |   | 12 | 0 | 3 |
| M100561 | 2022 | 63 | 0 | M | 3 | A | 1995-01-01 | 1350 | 19134 | 542 | 1871 | 246 | 12 | 0 | 5 |
| M100572 | 2022 | 37 | 1 | M | 3 | A | 2007-03-18 | 1350 | 19142 | 542 | 1479 | 646 | 12 | 0 | 1 |
| M100585 | 2022 | 42 | 1 | M | 4 | A | 2016-05-16 | 1410 | 19147 | 1906 | 1571 | 504 | 12 | 0 | 2 |
| M100594 | 2022 | 39 | 0 | S | 4 | B | 2012-09-05 | 1521 | 19446 | 542 |   |   | 12 | 0 | 2 |
| M100596 | 2022 | 33 | 0 | M | 4 | A | 2010-02-02 | 1467 | 19135 | 1906 | 1210 | 750 | 12 | 0 | 2 |
| M100621 | 2022 | 56 | 1 | M | 3 | B | 1995-05-17 | 1350 | 19135 | 542 | 1709 | 289 | 12 | 0 | 2 |
| M100625 | 2022 | 64 | 0 | M | 3 | A | 1990-02-21 | 1380 | 19134 | 542 | 0 | 0 | 12 | 1 | 6 |
| M100636 | 2022 | 46 | 1 | M | 3 | B | 2013-07-19 | 1443 | 19136 | 542 | 2079 | 205 | 12 | 0 | 0 |
| M100638 | 2022 | 38 | 0 | M | 1 | B | 2017-02-05 | 1401 | 19147 | 1906 | 1492 | 302 | 12 | 0 | 3 |
| M100650 | 2022 | 45 | 1 | M | 1 | A | 2003-06-05 | 1350 | 19136 | 690 | 1506 | 538 | 12 | 0 | 2 |
| M100654 | 2022 | 26 | 0 | M | 1 | B | 2016-11-23 | 1380 | 08110 | 690 | 1655 | 188 | 12 | 0 | 3 |

… (10,403 more rows and more columns in the original file)

## pilot\_model\_summary\_OYR-2417.pdf

[Open the file](inputs/pilot_model_summary_OYR-2417.pdf) · PDF, 4 KB

```
Old York Road Health Analytics  |  Ref. OYR-2417
Page 1
Pilot risk score: summary of the model
Prepared for the Delaware River Riggers & Millwrights Health and Welfare Fund by Arthur Bryant, Old York Road Health
Analytics. 16 December 2024. Ref. OYR-2417
Result
The pilot score uses four fields. Its c-statistic is 0.93. In development, 129 of the 200 highest-scoring people
had an unplanned admission, or two or more emergency visits, in the following year.
Field
Meaning
Weight
p-value
chronic_cond_count
Chronic conditions on record
0.5006
<0.001
pcp_on_file
Primary care physician on file
0.7601
<0.001
risk_score
Grouper relative risk score
0.9206
<0.001
nurseline_calls_12m
Nurse line calls
0.2491
0.017
constant
-6.404
Records
Feature year 2022, outcome year 2023: 3,506 adults, 259 with the outcome. The extract was taken from the
warehouse on 2 December 2024.
Choosing the fields
Every numeric field was tested on its own against the outcome in a logistic regression, using all 3,506
records. 38 fields had p below 0.05 and went forward. The hospital message fields were then set aside (see
below). The rest went into one model. Fields whose weight had the opposite sign from the one expected
were taken out one at a time, then fields with p above 0.05. Four were left.
Measuring performance
Performance was measured by 10-fold cross-validation of the four-field model, with records assigned to
folds at random.
Fields considered and not used
Hospital messages (adt_ fields). These repeat what is already in claims. adt_los_90d and ip_days_90d have
a correlation of 0.998. Paying for a second copy of the same information is not justified.
Controller inhaler fills. No association with the outcome (p = 0.50). Rejected at the first step.
Health questionnaire. Fewer than a third of adults returned it, so most records are blank.
Consumer data. No field was both statistically significant and stable in the combined model.
Use
The score is to be run each January and the 200 highest-scoring adults passed to the Fund nurse. We suggest
the weights be refitted every two years.
```

## scoring\_file\_2025-01-06.csv

[Open the file](inputs/scoring_file_2025-01-06.csv) · CSV table, 739 KB

| member\_id | feature\_year | age | sex\_m | relation | coverage\_tier | plan\_option | hire\_date | employer\_no | zip5 | lodge\_no | hours\_worked\_12m | hours\_bank | months\_elig\_12m | retiree | chronic\_cond\_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M100000 | 2024 | 47 | 1 | M | 4 | A | 2023-08-17 | 1491 | 08110 | 542 | 1712 | 122 | 12 | 0 | 1 |
| M100007 | 2024 | 55 | 0 | M | 4 | A | 2024-02-13 | 1176 | 19147 | 542 | 1465 | 180 | 11 | 0 | 2 |
| M100014 | 2024 | 48 | 1 | M | 4 | A | 2023-04-01 | 1455 | 19114 | 1906 | 1156 | 261 | 12 | 0 | 2 |
| M100024 | 2024 | 31 | 1 | S | 1 | A | 2015-04-24 | 1293 | 19135 | 1906 |   |   | 12 | 0 | 2 |
| M100047 | 2024 | 47 | 1 | M | 4 | A | 2015-06-17 | 1122 | 19137 | 690 | 980 | 240 | 12 | 0 | 1 |
| M100052 | 2024 | 45 | 1 | M | 4 | B | 2023-03-17 | 1254 | 08081 | 1906 | 1520 | 471 | 12 | 0 | 3 |
| M100056 | 2024 | 47 | 0 | M | 4 | A | 2022-10-23 | 1506 | 19136 | 690 | 1818 | 443 | 12 | 0 | 2 |
| M100071 | 2024 | 35 | 1 | M | 4 | A | 2011-07-21 | 1497 | 19023 | 1906 | 1340 | 100 | 12 | 0 | 2 |
| M100081 | 2024 | 51 | 0 | M | 4 | A | 2007-02-25 | 1344 | 18102 | 542 | 1545 | 293 | 8 | 0 | 1 |
| M100097 | 2024 | 52 | 0 | M | 2 | A | 2022-10-21 | 1128 | 18102 | 542 | 1635 | 227 | 12 | 0 | 5 |
| M100116 | 2024 | 50 | 1 | M | 4 | A | 2015-12-09 | 1401 | 19154 | 542 | 1295 | 170 | 12 | 0 | 1 |
| M100123 | 2024 | 41 | 1 | M | 3 | A | 2003-12-14 | 1188 | 19021 | 113 | 1797 | 166 | 12 | 0 | 2 |
| M100129 | 2024 | 36 | 1 | S | 3 | B | 2014-06-14 | 1113 | 19020 | 542 |   |   | 12 | 0 | 0 |
| M100137 | 2024 | 27 | 0 | S | 3 | A | 2017-06-22 | 1443 | 19148 | 542 |   |   | 12 | 0 | 0 |
| M100162 | 2024 | 42 | 1 | M | 4 | A | 2021-03-11 | 1146 | 19135 | 542 | 1588 | 218 | 12 | 0 | 2 |
| M100173 | 2024 | 46 | 0 | S | 2 | A | 2022-12-20 | 1245 | 19136 | 113 |   |   | 8 | 0 | 1 |
| M100181 | 2024 | 45 | 1 | S | 4 | A | 2002-09-06 | 1182 | 19142 | 542 |   |   | 12 | 0 | 1 |
| M100182 | 2024 | 39 | 0 | M | 4 | B | 2024-03-28 | 1455 | 19137 | 542 | 1194 | 232 | 10 | 0 | 1 |
| M100200 | 2024 | 34 | 0 | M | 4 | B | 2019-09-28 | 1488 | 19136 | 1906 | 1065 | 448 | 12 | 0 | 1 |
| M100217 | 2024 | 40 | 1 | M | 1 | A | 2007-01-09 | 1464 | 19114 | 542 | 997 | 292 | 12 | 0 | 1 |
| M100225 | 2024 | 57 | 0 | M | 4 | A | 2024-03-05 | 1119 | 19137 | 542 | 1518 | 154 | 10 | 0 | 1 |
| M100243 | 2024 | 52 | 1 | M | 1 | A | 1996-09-03 | 1425 | 19023 | 113 | 996 | 295 | 12 | 0 | 2 |
| M100259 | 2024 | 49 | 0 | M | 4 | A | 2007-06-09 | 1497 | 19136 | 690 | 1757 | 464 | 12 | 0 | 3 |
| M100286 | 2024 | 35 | 0 | S | 4 | B | 2011-08-27 | 1359 | 18015 | 113 |   |   | 12 | 0 | 1 |
| M100296 | 2024 | 32 | 1 | S | 4 | A | 2015-09-02 | 1440 | 19007 | 690 |   |   | 12 | 0 | 1 |
| M100312 | 2024 | 56 | 0 | M | 1 | A | 2005-05-10 | 1494 | 19114 | 1906 | 1274 | 313 | 12 | 0 | 0 |
| M100317 | 2024 | 35 | 1 | M | 1 | A | 2023-08-19 | 1296 | 19137 | 542 | 1431 | 162 | 12 | 0 | 4 |
| M100326 | 2024 | 44 | 1 | M | 4 | A | 2014-07-22 | 1413 | 18015 | 690 | 1542 | 474 | 12 | 0 | 0 |
| M100329 | 2024 | 47 | 1 | M | 1 | A | 2023-08-18 | 1389 | 19446 | 542 | 1846 | 59 | 12 | 0 | 2 |
| M100336 | 2024 | 40 | 0 | M | 3 | B | 2022-03-05 | 1182 | 19114 | 542 | 1309 | 444 | 12 | 0 | 0 |
| M100353 | 2024 | 46 | 0 | S | 2 | B | 2000-12-07 | 1380 | 19094 | 690 |   |   | 12 | 0 | 3 |
| M100366 | 2024 | 57 | 0 | M | 1 | B | 1998-08-18 | 1245 | 19057 | 1906 | 1703 | 362 | 8 | 0 | 5 |
| M100373 | 2024 | 34 | 1 | S | 2 | R | 2011-08-21 | 1437 | 19136 | 690 |   |   | 12 | 0 | 0 |
| M100383 | 2024 | 48 | 1 | S | 1 | A | 2023-02-26 | 1455 | 19137 | 542 |   |   | 12 | 0 | 6 |
| M100392 | 2024 | 44 | 1 | M | 1 | A | 2024-08-20 | 1329 | 18015 | 113 | 1302 | 341 | 5 | 0 | 1 |
| M100399 | 2024 | 44 | 0 | M | 2 | B | 2022-12-27 | 1398 | 19021 | 542 | 1849 | 260 | 12 | 0 | 2 |
| M100410 | 2024 | 57 | 0 | M | 4 | A | 2009-04-11 | 1440 | 19137 | 690 | 1233 | 434 | 12 | 0 | 1 |
| M100413 | 2024 | 38 | 1 | M | 4 | B | 2012-07-11 | 1113 | 19137 | 690 | 1396 | 598 | 12 | 0 | 1 |
| M100423 | 2024 | 51 | 0 | S | 4 | B | 2016-05-24 | 1263 | 19137 | 690 |   |   | 12 | 0 | 3 |
| M100433 | 2024 | 54 | 0 | S | 2 | A | 2024-05-12 | 1440 | 19136 | 113 |   |   | 8 | 0 | 0 |
| M100435 | 2024 | 28 | 1 | S | 1 | B | 2021-09-17 | 1437 | 08081 | 1906 |   |   | 12 | 0 | 1 |
| M100447 | 2024 | 34 | 1 | M | 2 | A | 2019-07-20 | 1296 | 19137 | 542 | 1499 | 313 | 12 | 0 | 8 |
| M100452 | 2024 | 55 | 1 | M | 4 | A | 2024-07-15 | 1185 | 19114 | 542 | 870 | 0 | 6 | 0 | 2 |
| M100456 | 2024 | 62 | 1 | M | 2 | B | 2024-05-21 | 1413 | 19153 | 542 | 1111 | 299 | 8 | 0 | 0 |
| M100468 | 2024 | 50 | 1 | M | 4 | R | 2007-07-22 | 1518 | 19023 | 113 | 1473 | 428 | 10 | 0 | 1 |
| M100484 | 2024 | 38 | 1 | M | 1 | A | 2017-06-05 | 1131 | 19147 | 542 | 1424 | 31 | 12 | 0 | 2 |
| M100499 | 2024 | 48 | 1 | M | 2 | A | 2016-04-27 | 1296 | 19147 | 542 | 1864 | 428 | 12 | 0 | 1 |
| M100510 | 2024 | 34 | 0 | M | 4 | A | 2012-01-06 | 1227 | 18102 | 542 | 1475 | 424 | 12 | 0 | 1 |
| M100516 | 2024 | 39 | 1 | M | 1 | B | 2023-05-05 | 1467 | 18102 | 542 | 1396 | 115 | 12 | 0 | 2 |
| M100521 | 2024 | 51 | 0 | M | 1 | B | 2016-03-26 | 1449 | 08030 | 542 | 1192 | 374 | 7 | 0 | 4 |
| M100528 | 2024 | 52 | 0 | M | 4 | B | 1998-10-14 | 1410 | 19134 | 690 | 1783 | 661 | 12 | 0 | 0 |
| M100532 | 2024 | 47 | 1 | M | 3 | A | 2018-02-25 | 1239 | 19136 | 542 | 1994 | 408 | 12 | 0 | 2 |
| M100552 | 2024 | 53 | 0 | S | 2 | A | 2001-09-27 | 1170 | 19136 | 1906 |   |   | 12 | 0 | 2 |
| M100559 | 2024 | 49 | 0 | S | 1 | A | 1995-07-20 | 1131 | 19145 | 542 |   |   | 12 | 0 | 3 |
| M100572 | 2024 | 39 | 1 | M | 3 | A | 2007-03-18 | 1350 | 19142 | 542 | 1496 | 281 | 12 | 0 | 1 |
| M100580 | 2024 | 38 | 0 | M | 4 | A | 2023-12-06 | 1449 | 19021 | 690 | 2052 | 264 | 12 | 0 | 1 |
| M100585 | 2024 | 44 | 1 | M | 4 | A | 2016-05-16 | 1410 | 19147 | 1906 | 1980 | 139 | 7 | 0 | 2 |
| M100594 | 2024 | 41 | 0 | S | 4 | B | 2012-09-05 | 1521 | 19446 | 542 |   |   | 12 | 0 | 2 |
| M100596 | 2024 | 35 | 0 | M | 4 | A | 2010-02-02 | 1467 | 19135 | 1906 | 991 | 412 | 12 | 0 | 2 |

… (3,507 more rows and more columns in the original file)
