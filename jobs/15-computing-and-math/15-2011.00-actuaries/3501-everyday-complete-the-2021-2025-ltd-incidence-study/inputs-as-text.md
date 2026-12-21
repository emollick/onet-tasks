# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BDS-2026-118\_extract\_note.txt

[Open the file](inputs/BDS-2026-118_extract_note.txt) · text, 3 KB

```
CUMBERLAND COOPERATIVE BENEFITS ASSOCIATION
Benefits Data Services
Extract note BDS-2026-118: LTD coverage and claims, 2021-2025 incidence study
Prepared by Daniel Ruiz, 11/09/2026

1. FILES

ltd_coverage_20261031.csv
  One row per coverage segment. Includes every LTD segment in force on any
  day from 01/01/2021 through 10/31/2026. Dates are MM/DD/YYYY.

ltd_claim_register_20261031.xlsx
  One row per claim received 01/01/2021 through 10/31/2026.
  Code lists are on the second sheet.

2. COVERAGE FILE LAYOUT

  MBR_ID     Member number. Stays with the person through rehire and transfer.
  COOP_NO    Participating cooperative.
  SEX        M / F
  DOB        Date of birth.
  OCC_CD     Occupation code. Class mapping is in the rate table workbook.
  EP_DAYS    LTD elimination period in force for the segment (90 or 180).
  COV_START  First day of the segment.
  COV_END    Last day of the segment. Blank = still in force at 10/31/2026.
  END_RSN    TRM  left employment
             RET  retired
             DTH  died in service
             DIS  LTD claim approved. The segment is closed back to the date
                  of disability. A new segment opens if the member returns.
             OCC  occupation code changed, next segment follows
             PLN  co-op changed its elimination period, next segment follows
             MRG  co-op merged, next segment follows

3. CONTROL TOTALS

  Coverage rows                  18,433
  Distinct members               16,690
  Lives in force 01/01/2021      10,220
  Lives in force 12/31/2021      10,200
  Lives in force 12/31/2022      10,338
  Lives in force 12/31/2023      10,457
  Lives in force 12/31/2024      10,575
  Lives in force 12/31/2025      10,692
  Lives in force 10/31/2026      10,747

  Rows by END_RSN: TRM 4,863, RET 973, DTH 103, DIS 214,
                   OCC 627, PLN 829, MRG 89, blank 10,735

  Claims on register                331
  Claims by STATUS: AO 77, AC 150, DN 41, DA 3, WD 51, PN 9

4. NOTES

  a. 12 members (13 rows) came over from the 2009 system conversion with DOB
     01/01/1900. The true dates are not on file. None has a claim.

  b. Claims on the register with a 2020 disability date were received in
     2021. The approved ones have no coverage row because the segment closed
     before the extract window.

  c. Co-op 417 merged into 422 on 07/01/2023. Members moved from a 180-day to
     a 90-day elimination period that day.

  d. Elimination period elections that changed during the window:
     Co-op 481: 90 to 180 days on 01/01/2022
     Co-op 495: 90 to 180 days on 01/01/2023
     Co-op 434: 90 to 180 days on 01/01/2024
     Co-op 443: 180 to 90 days on 01/01/2024
     Co-op 490: 90 to 180 days on 01/01/2025

  e. Segments were checked for overlaps within member. There are none.
```

## ES-04\_LTD\_incidence\_study\_standard.docx

[Open the file](inputs/ES-04_LTD_incidence_study_standard.docx) · Word document, 39 KB

**Experience Study Standard ES-04: LTD Incidence**

| Owner      | Carolyn Thibodeaux, Director, Experience Studies                 |
|------------|------------------------------------------------------------------|
| Approved   | Douglas Hughes, Chief Actuary, 03/18/2021                        |
| Revision   | 3 (replaces Rev. 2, 2016)                                        |
| Applies to | Incidence rates for the group LTD plan, all participating co-ops |

#### 1. Study period

Five complete calendar years. Claims are taken as they stand at least ten months after the last year closes. At that point unreported claims are negligible, so no IBNR load is applied.

#### 2. Exposure

2.1 Exposure is central, by lives, in life-years. Life-years = days covered in the calendar year, counting both the first and last day, divided by 365.25.

2.2 Coverage ends on the date of disability once a claim is approved and starts again if the member returns to covered work. No other adjustment is made for members on claim or with a claim pending.

2.3 Age is age last birthday on July 1 of the calendar year of exposure. Bands are under 30, five-year bands from 30-34 to 60-64, and 65+.

2.4 Occupation class and elimination period are those of the coverage segment.

2.5 Members with no valid date of birth or sex are left out of exposure and claims. The study states how many there are and the life-years involved.

#### 3. Claims

3.1 A claim belongs to the calendar year of its date of disability and to the cell (age, sex, class, elimination period) the member was exposed in on that date.

3.2 Weights:

- Approved, open or closed: 1.

- Denied, including denials under appeal: 0.

- Withdrawn before the end of the elimination period: 0.

- Pending: the study approval ratio, which is approved ÷ (approved + denied) over all claims with a disability date in the study period. Withdrawn claims and recurrences are not in the ratio.

3.3 A recurrence is a continuation of the earlier claim. It is not counted.

#### 4. Expected claims and A/E

4.1 Expected claims (E) = life-years × table rate × class factor × elimination period factor, on the table in force.

4.2 A/E is reported in total and by calendar year, age band, sex, class and elimination period. Give the 90% interval, A/E × (1 ± 1.645 ÷ √A), wherever A is 10 or more.

#### 5. Credibility

Limited fluctuation, full credibility at 1,082 claims. Z = √(A ÷ 1,082), not more than 1. The credibility-weighted claim total for the study is

> T = Z × A + (1 − Z) × E, with A, E and Z for the whole study.

#### 6. Class and elimination period factors

6.1 Each factor is reviewed on its own, on the table in force. Let Q = A/E of the factored level (Outside, or 180 days) ÷ A/E of the base level (Inside, or 90 days).

6.2 The factor is changed only if \|ln Q\| ÷ √(1/A₁ + 1/A₂) is more than 1.645, where A₁ and A₂ are the claims at the two levels.

6.3 If it is changed, the indicated factor is the current factor × \[1 + Z × (Q − 1)\], with Z based on the smaller of A₁ and A₂. Round to the nearest 0.05.

#### 7. Age and sex rates

7.1 If a factor has changed, recalculate expected claims on the current age and sex rates with the new factors (E′). Otherwise E′ = E.

7.2 The level adjustment is L = T ÷ ΣE′.

7.3 For each age and sex cell c, the indicated rate is

> current rate × \[Zc × Ac ÷ E′c + (1 − Zc) × L\], with Zc from the cell claims Ac.

#### 8. Selected rates

8.1 The analyst selects the rates. They should follow the indicated rates and progress smoothly by age. The indicated rates will not add back to T exactly, and the selection brings them into balance. State them per 1,000 to the nearest 0.05.

8.2 Selected rates must meet all of these:

- For each sex, rates do not decrease from under 30 through 60-64. The 65+ rate may be lower.

- No rate moves more than 25% from the table in force.

- Expected claims over the study exposure, on selected rates and selected factors, are within 1.0% of T.

8.3 Give a reason for any selected rate more than 3% from its indicated rate.

#### 9. Study workbook

- Summary: one printed page with the results, the recommendation and anything the Committee should know about the data or the experience.

- Exhibit 1: calendar year. Exhibit 2: age band and sex. Exhibit 3: class and elimination period, with the factor review. Exhibit 4: counted claims by cause. Exhibit 5: indicated and selected rates, with the 8.2 checks.

- Recommended table, in the layout of the table in force.

- Cell data: life-years and claims by year, age band, sex, class and elimination period.

- Claim list: every claim with a disability date in the study period, with its cell and weight, and the reason where the weight is 0.

- Reconciliation of records used to the data extract control totals.

## LTD-I-2022\_incidence\_table.xlsx

[Open the file](inputs/LTD-I-2022_incidence_table.xlsx) · Excel workbook, 7 KB

**Sheet: Incidence Rates**

| Table LTD-I-2022: Long-Term Disability Incidence Rates |   |   |
|---|---|---|
| Annual approved claims per 1,000 covered lives (central rate) |   |   |
| Base: Inside class, 90-day elimination period. Multiply by the factors on the next sheet for other lives. |   |   |
| Adopted by the Assumptions Committee 12/02/2021. Effective 01/01/2022. Source: 2016-2020 LTD incidence study. |   |   |
| Age band | Male | Female |
| Under 30 | 0.7 | 1.05 |
| 30-34 | 0.95 | 1.5 |
| 35-39 | 1.35 | 2.05 |
| 40-44 | 1.95 | 2.75 |
| 45-49 | 2.9 | 3.7 |
| 50-54 | 4.4 | 5 |
| 55-59 | 6.6 | 6.6 |
| 60-64 | 8.1 | 7.4 |
| 65+ | 6.2 | 5.8 |
| Age is age last birthday on July 1 of the calendar year. |   |   |

**Sheet: Factors**

| Table LTD-I-2022: Factors |   |   |
|---|---|---|
| Factor | Level | Multiplier |
| Occupation class | Inside | 1 |
| Occupation class | Outside | 1.35 |
| Elimination period | 90 days | 1 |
| Elimination period | 180 days | 0.75 |
| Factors multiply. Outside, 180 days = 1.35 x 0.75. |   |   |
| OCC\_CD | Occupation group | Class |
| 10 | Management and supervision | Inside |
| 12 | Office, clerical and member services | Inside |
| 14 | Engineering, technical and IT | Inside |
| 20 | Line construction and maintenance | Outside |
| 22 | Substation and metering | Outside |
| 24 | Warehouse and fleet | Outside |
| 26 | Right-of-way and vegetation | Outside |

## LTD\_incidence\_study\_2016-2020.pdf

[Open the file](inputs/LTD_incidence_study_2016-2020.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
LTD Incidence Study 2016-2020
Page 1
LTD Incidence Study, 2016-2020
Cumberland Cooperative Benefits Association, Actuarial Department. Study under ES-04 Rev. 3. Claims as of
10/31/2021.
Prepared by Stephen Hunter, 11/12/2021. Reviewed by Carolyn Thibodeaux, 11/19/2021. Adopted by the
Assumptions Committee, 12/02/2021.
Summary
Life-years
Claims
Per 1,000
Expected
A/E
90% interval
All lives
47,554.4
127
2.67
149.5
0.85
0.73 to 0.97
Experience. There were 127 counted claims against 149.5 expected on the 2017 table, an A/E of 0.85. Credibility
is 0.34, which gives a credibility-weighted total of 141.8 claims and a level adjustment of 0.948.
Factors. Outside A/E was 0.92 and Inside was 0.77. The test statistic is 1.02, under 1.645, so the 1.35 class factor
is kept. It should be looked at again in the next study. The 180-day factor of 0.75 is also kept (test statistic 0.33).
Recommendation. Adopt the selected rates in Exhibit 5 as Table LTD-I-2022, effective 01/01/2022, with factors
unchanged. Over the study exposure they produce 142.2 expected claims, +0.3% from the credibility-weighted
total.
Data. No claims were pending at the cut-off. Members with a conversion date of birth of 01/01/1900 were left out
(19 members, 88.3 life-years, no claims). 2020 claims with a COVID-19 cause were kept.
Exhibit 1. Calendar year
Year
Life-years
Claims
Per 1,000
Expected
A/E
90% interval
2016
9,127.3
24
2.63
28.8
0.83
0.55 to 1.11
2017
9,306.8
22
2.36
29.2
0.75
0.49 to 1.02
2018
9,544.1
22
2.31
30.0
0.73
0.48 to 0.99
2019
9,700.6
25
2.58
30.5
0.82
0.55 to 1.09
2020
9,875.5
34
3.44
31.0
1.10
0.79 to 1.41
Total
47,554.4
127
2.67
149.5
0.85
0.73 to 0.97

--- page 2 of 3 ---
LTD Incidence Study 2016-2020
Page 2
Exhibit 2. Age band and sex
Age band
Life-years
Claims
Per 1,000
Expected
A/E
90% interval
Male under 30
4,427.5
3
0.68
3.6
0.83
-
Male 30-34
4,923.7
1
0.20
5.3
0.19
-
Male 35-39
4,984.1
8
1.61
7.5
1.06
-
Male 40-44
4,639.5
12
2.59
10.3
1.17
0.61 to 1.72
Male 45-49
4,622.4
18
3.89
15.3
1.18
0.72 to 1.64
Male 50-54
4,480.9
18
4.02
23.0
0.78
0.48 to 1.09
Male 55-59
3,081.0
23
7.47
22.8
1.01
0.66 to 1.35
Male 60-64
1,365.8
9
6.59
12.4
0.73
-
Male 65+
474.1
3
6.33
3.3
0.92
-
All male
32,999.0
95
2.88
103.5
0.92
0.76 to 1.07
Female under 30
1,989.1
1
0.50
2.1
0.48
-
Female 30-34
2,093.5
4
1.91
3.0
1.34
-
Female 35-39
2,132.4
2
0.94
4.2
0.47
-
Female 40-44
1,965.3
1
0.51
5.2
0.19
-
Female 45-49
2,111.2
5
2.37
7.4
0.67
-
Female 50-54
1,954.6
9
4.60
9.2
0.98
-
Female 55-59
1,426.8
7
4.91
8.9
0.78
-
Female 60-64
682.1
2
2.93
4.8
0.41
-
Female 65+
200.2
1
4.99
1.1
0.89
-
All female
14,555.3
32
2.20
46.1
0.69
0.49 to 0.90
Total
47,554.4
127
2.67
149.5
0.85
0.73 to 0.97
Exhibit 3. Occupation class and elimination period
Level
Life-years
Claims
Per 1,000
Expected
A/E
90% interval
Inside
25,073.2
55
2.19
71.5
0.77
0.60 to 0.94
Outside
22,481.2
72
3.20
78.0
0.92
0.74 to 1.10
90 days
25,608.2
75
2.93
90.4
0.83
0.67 to 0.99
180 days
21,946.2
52
2.37
59.1
0.88
0.68 to 1.08
Factor
Current
Ratio Q
Test statistic
Change?
Selected
Outside class
1.35
1.201
1.02
No
1.35
180 days
0.75
1.061
0.33
No
0.75

--- page 3 of 3 ---
LTD Incidence Study 2016-2020
Page 3
Exhibit 4. Counted claims by cause
Cause
Claims
Share
Musculoskeletal
32
25%
Injury
19
15%
Cancer
20
16%
Circulatory
21
17%
Mental and nervous
6
5%
Nervous system
6
5%
Respiratory and infectious
8
6%
Complications of pregnancy
4
3%
All other
11
9%
Total
127
100%
Exhibit 5. Indicated and selected rates per 1,000 (Inside, 90 days)
Cell
2017 table
Claims
Expected
Cell Z
Indicated
Selected
Change
Male under 30
0.75
3
3.6
0.053
0.71
0.70
-6.7%
Male 30-34
1.00
1
5.3
0.030
0.93
0.95
-5.0%
Male 35-39
1.40
8
7.5
0.086
1.34
1.35
-3.6%
Male 40-44
2.05
12
10.3
0.105
1.99
1.95
-4.9%
Male 45-49
3.05
18
15.3
0.129
2.98
2.90
-4.9%
Male 50-54
4.75
18
23.0
0.129
4.40
4.40
-7.4%
Male 55-59
6.90
23
22.8
0.146
6.60
6.60
-4.3%
Male 60-64
8.50
9
12.4
0.091
7.89
8.10
-4.7%
Male 65+
6.50
3
3.3
0.053
6.15
6.20
-4.6%
Female under 30
1.15
1
2.1
0.030
1.07
1.05
-8.7%
Female 30-34
1.55
4
3.0
0.061
1.51
1.50
-3.2%
Female 35-39
2.15
2
4.2
0.043
2.00
2.05
-4.7%
Female 40-44
2.90
1
5.2
0.030
2.68
2.75
-5.2%
Female 45-49
3.85
5
7.4
0.068
3.58
3.70
-3.9%
Female 50-54
5.10
9
9.2
0.091
4.85
5.00
-2.0%
Female 55-59
6.90
7
8.9
0.080
6.45
6.60
-4.3%
Female 60-64
7.75
2
4.8
0.043
7.17
7.40
-4.5%
Female 65+
6.05
1
1.1
0.030
5.73
5.80
-4.1%
Checks: rates do not decrease by age through 60-64; largest move 8.7%; selected total 142.2 against 141.8.
Selected rates more than 3% from indicated: Female 45-49, Female 50-54, Female 60-64. These were set to give
a smoother progression against the neighboring bands.
```

## ltd\_claim\_register\_20261031.xlsx

[Open the file](inputs/ltd_claim_register_20261031.xlsx) · Excel workbook, 29 KB

**Sheet: Register**

| Cumberland Cooperative Benefits Association |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LTD claim register: claims received 01/01/2021 through 10/31/2026. Status as of 10/31/2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Run 11/05/2026, LTD Claims (N. Perry). 331 claims. |   |   |   |   |   |   |   |   |   |   |   |   |
| CLAIM\_NO | MBR\_ID | COOP\_NO | DATE\_DISAB | DATE\_RECD | EP\_DAYS | BEN\_START | STATUS | STATUS\_DT | CAUSE\_CD | RECUR\_OF | CLOSE\_DT | CLOSE\_RSN |
| LTD-21-001 | 102412 | 433 | 2020-10-25 | 2021-01-11 | 90 | 2021-01-23 | AO | 2021-03-09 | CIR |   |   |   |
| LTD-21-002 | 112455 | 482 | 2020-12-10 | 2021-01-24 | 180 | 2021-06-08 | AC | 2021-07-20 | MSK |   | 2024-01-06 | REC |
| LTD-21-003 | 106296 | 449 | 2020-11-02 | 2021-01-25 | 90 |   | WD | 2021-01-31 | CAN |   |   |   |
| LTD-21-004 | 128372 | 413 | 2020-11-29 | 2021-01-29 | 180 | 2021-05-28 | AC | 2021-06-14 | CAN |   | 2021-10-12 | REC |
| LTD-21-005 | 101227 | 452 | 2020-09-10 | 2021-02-01 | 180 | 2021-03-09 | AC | 2021-03-20 | RSP |   | 2024-12-24 | REC |
| LTD-21-006 | 106647 | 483 | 2020-10-31 | 2021-02-02 | 180 | 2021-04-29 | AO | 2021-06-27 | MSK |   |   |   |
| LTD-21-007 | 134091 | 454 | 2020-12-04 | 2021-02-06 | 180 |   | WD | 2021-02-12 | MSK |   |   |   |
| LTD-21-008 | 137023 | 463 | 2020-11-07 | 2021-02-15 | 90 | 2021-02-05 | AO | 2021-03-14 | MSK |   |   |   |
| LTD-21-009 | 125971 | 464 | 2020-12-19 | 2021-02-16 | 180 | 2021-06-17 | AC | 2021-08-12 | CIR |   | 2023-10-01 | DTH |
| LTD-21-010 | 111560 | 446 | 2020-11-24 | 2021-02-17 | 90 | 2021-02-22 | AC | 2021-04-18 | CIR |   | 2021-08-08 | REC |
| LTD-21-011 | 106664 | 484 | 2020-12-29 | 2021-03-07 | 180 | 2021-06-27 | AC | 2021-07-08 | CIR |   | 2024-07-27 | REC |
| LTD-21-012 | 124869 | 455 | 2021-01-27 | 2021-03-09 | 180 | 2021-07-26 | AC | 2021-09-04 | MSK |   | 2024-09-28 | RTW |
| LTD-21-013 | 128667 | 482 | 2021-01-28 | 2021-03-09 | 180 | 2021-07-27 | AC | 2021-08-11 | MSK |   | 2022-04-26 | DTH |
| LTD-21-014 | 131527 | 406 | 2021-01-22 | 2021-03-12 | 180 | 2021-07-21 | AC | 2021-08-06 | OTH |   | 2022-01-04 | REC |
| LTD-21-015 | 100934 | 451 | 2020-12-28 | 2021-03-15 | 90 | 2021-03-28 | AC | 2021-05-20 | CIR |   | 2023-01-01 | DTH |
| LTD-21-016 | 134361 | 471 | 2021-01-09 | 2021-03-16 | 90 | 2021-04-09 | AC | 2021-05-09 | INJ |   | 2021-07-26 | REC |
| LTD-21-017 | 131181 | 455 | 2020-12-02 | 2021-03-18 | 180 | 2021-05-31 | AC | 2021-07-16 | MEN |   | 2024-07-12 | REC |
| LTD-21-018 | 107731 | 455 | 2021-01-13 | 2021-03-20 | 180 | 2021-07-12 | AC | 2021-08-01 | CIR |   | 2022-12-09 | RTW |
| LTD-21-019 | 103206 | 463 | 2021-02-16 | 2021-03-23 | 90 |   | DN | 2021-05-27 | MSK |   |   |   |
| LTD-21-020 | 136235 | 406 | 2020-12-29 | 2021-04-01 | 180 | 2021-06-27 | AC | 2021-08-22 | MSK |   | 2022-12-28 | REC |
| LTD-21-021 | 103162 | 449 | 2020-12-29 | 2021-04-02 | 90 |   | WD | 2021-04-08 | NRV |   |   |   |
| LTD-21-022 | 125605 | 488 | 2020-12-29 | 2021-04-02 | 90 |   | WD | 2021-04-08 | CIR |   |   |   |
| LTD-21-023 | 137217 | 418 | 2021-03-02 | 2021-04-02 | 180 |   | DN | 2021-09-12 | MSK |   |   |   |
| LTD-21-024 | 135983 | 491 | 2020-12-29 | 2021-04-16 | 90 |   | WD | 2021-04-22 | RSP |   |   |   |
| LTD-21-025 | 104095 | 480 | 2021-01-03 | 2021-04-17 | 90 | 2021-04-03 | AC | 2021-05-11 | RSP |   | 2022-08-30 | RTW |
| LTD-21-026 | 121014 | 484 | 2020-12-29 | 2021-04-18 | 180 | 2021-06-27 | AC | 2021-07-14 | MSK |   | 2023-03-02 | REC |
| LTD-21-027 | 108018 | 490 | 2020-12-29 | 2021-04-23 | 90 |   | DN | 2021-05-09 | MSK |   |   |   |
| LTD-21-028 | 107386 | 482 | 2021-02-05 | 2021-05-09 | 180 | 2021-08-04 | AC | 2021-09-15 | INJ |   | 2022-04-24 | RTW |
| LTD-21-029 | 126091 | 434 | 2021-03-04 | 2021-05-22 | 90 | 2021-06-02 | AC | 2021-07-04 | MSK |   | 2023-02-22 | DTH |
| LTD-21-030 | 106621 | 407 | 2021-04-17 | 2021-06-09 | 180 | 2021-10-14 | AC | 2021-11-03 | INJ |   | 2022-08-27 | RTW |
| LTD-21-031 | 131891 | 486 | 2021-04-23 | 2021-06-09 | 90 |   | DN | 2021-09-09 | RSP |   |   |   |
| LTD-21-032 | 134677 | 449 | 2021-02-10 | 2021-06-09 | 90 |   | DN | 2021-06-25 | MSK |   |   |   |
| LTD-21-033 | 112575 | 475 | 2021-05-08 | 2021-06-15 | 90 |   | DN | 2021-09-20 | CAN |   |   |   |
| LTD-21-034 | 119438 | 406 | 2021-05-09 | 2021-06-20 | 180 | 2021-11-05 | AC | 2021-12-24 | MSK |   | 2022-07-12 | RTW |
| LTD-21-035 | 134941 | 409 | 2021-04-17 | 2021-06-20 | 180 | 2021-10-14 | AC | 2021-11-18 | CAN |   | 2022-07-05 | REC |
| LTD-21-036 | 102016 | 484 | 2021-04-18 | 2021-06-21 | 180 | 2021-10-15 | AC | 2021-12-13 | INJ |   | 2022-03-04 | RTW |
| LTD-21-037 | 138651 | 429 | 2021-04-23 | 2021-06-21 | 180 | 2021-10-20 | AC | 2021-11-25 | CIR |   | 2022-06-29 | RTW |
| LTD-21-038 | 120861 | 420 | 2021-04-26 | 2021-07-10 | 180 | 2021-10-23 | AC | 2021-11-23 | RSP |   | 2024-01-24 | RTW |
| LTD-21-039 | 110002 | 443 | 2021-06-11 | 2021-08-01 | 180 | 2021-12-08 | AC | 2022-01-11 | INJ |   | 2022-06-01 | RTW |
| LTD-21-040 | 126513 | 433 | 2021-06-08 | 2021-08-01 | 90 | 2021-09-06 | AC | 2021-10-11 | CIR |   | 2023-04-23 | REC |
| LTD-21-041 | 131169 | 491 | 2021-07-22 | 2021-08-19 | 90 |   | DN | 2021-12-11 | OTH |   |   |   |
| LTD-21-042 | 103655 | 475 | 2021-01-24 | 2021-08-24 | 90 | 2021-04-24 | AC | 2021-09-17 | INJ |   | 2022-03-15 | DTH |
| LTD-21-043 | 125760 | 403 | 2021-07-09 | 2021-09-13 | 90 | 2021-10-07 | AC | 2021-11-18 | INJ |   | 2021-12-14 | REC |
| LTD-21-044 | 116499 | 417 | 2021-05-29 | 2021-10-04 | 180 | 2021-11-25 | AC | 2021-12-03 | CIR |   | 2023-02-02 | REC |
| LTD-21-045 | 130327 | 417 | 2021-08-25 | 2021-10-09 | 180 | 2022-02-21 | AC | 2022-04-11 | CAN |   | 2024-11-03 | RTW |
| LTD-21-046 | 117764 | 428 | 2021-04-28 | 2021-10-22 | 180 |   | DN | 2021-11-25 | INJ |   |   |   |
| LTD-21-047 | 132746 | 455 | 2021-08-26 | 2021-10-24 | 180 | 2022-02-22 | AC | 2022-04-15 | OTH |   | 2024-07-07 | RTW |
| LTD-21-048 | 102434 | 403 | 2021-09-22 | 2021-10-26 | 90 |   | WD | 2021-11-22 | MEN |   |   |   |
| LTD-21-049 | 112330 | 449 | 2021-08-22 | 2021-10-28 | 90 | 2021-11-20 | AC | 2021-12-15 | MSK |   | 2022-01-25 | RTW |
| LTD-21-050 | 124549 | 434 | 2021-06-18 | 2021-10-29 | 90 | 2021-09-16 | AC | 2021-11-29 | CAN |   | 2022-04-10 | REC |
| LTD-21-051 | 105765 | 484 | 2021-09-22 | 2021-11-07 | 180 | 2022-03-21 | AC | 2022-05-01 | OTH |   | 2023-06-03 | MAX |
| LTD-21-052 | 103915 | 434 | 2021-10-13 | 2021-11-10 | 90 |   | WD | 2021-12-18 | RSP |   |   |   |
| LTD-21-053 | 139022 | 449 | 2021-07-29 | 2021-11-13 | 90 | 2021-10-27 | AC | 2022-01-07 | MEN |   | 2023-07-11 | RTW |
| LTD-21-054 | 103654 | 434 | 2021-09-14 | 2021-11-17 | 90 | 2021-12-13 | AC | 2021-12-24 | NRV |   | 2022-04-11 | REC |
| LTD-21-055 | 123584 | 411 | 2021-10-13 | 2021-11-22 | 90 |   | DN | 2022-03-12 | MSK |   |   |   |
| LTD-21-056 | 106366 | 485 | 2021-09-01 | 2021-11-26 | 180 | 2022-02-28 | AO | 2022-04-21 | INJ |   |   |   |

… (275 more rows in the original file)

**Sheet: Codes**

| STATUS | Meaning |
|---|---|
| AO | Approved, open. Elimination period satisfied, benefits being paid. |
| AC | Approved, closed. Benefits were paid and have ended. |
| DN | Denied, final. |
| DA | Denied, member appeal open. |
| WD | Withdrawn. Member returned to work, died or withdrew the claim before the elimination period ended. |
| PN | Pending. No decision yet. |
| CAUSE\_CD | Meaning |
| MSK | Musculoskeletal and connective tissue |
| INJ | Injury |
| CAN | Cancer |
| CIR | Circulatory |
| MEN | Mental and nervous |
| NRV | Nervous system |
| RSP | Respiratory and infectious, incl. COVID-19 |
| MAT | Complications of pregnancy |
| OTH | All other |
| CLOSE\_RSN | Meaning |
| RTW | Returned to covered work |
| REC | Recovered, did not return to covered work |
| DTH | Died |
| MAX | Maximum benefit period reached |
| Other | Meaning |
| RECUR\_OF | Claim number of the earlier claim when this one is a recurrence (same or related cause within 6 months of return to work). No new elimination period applies and benefits resume. |
| STATUS\_DT | Date of the latest approve, deny or withdraw decision. For PN, date received. |

## ltd\_coverage\_20261031.csv

[Open the file](inputs/ltd_coverage_20261031.csv) · CSV table, 898 KB

| MBR\_ID | COOP\_NO | SEX | DOB | OCC\_CD | EP\_DAYS | COV\_START | COV\_END | END\_RSN |
|---|---|---|---|---|---|---|---|---|
| 100252 | 403 | F | 06/08/1996 | 12 | 90 | 06/01/2020 | 12/16/2023 | TRM |
| 100744 | 403 | M | 03/10/1982 | 20 | 90 | 08/01/2016 | 01/03/2022 | TRM |
| 100836 | 403 | M | 09/28/1991 | 20 | 90 | 05/01/2010 |   |   |
| 100945 | 403 | F | 06/29/1978 | 24 | 90 | 02/01/2011 |   |   |
| 101050 | 403 | M | 06/17/1975 | 10 | 90 | 11/01/2013 |   |   |
| 101515 | 403 | M | 10/17/1997 | 26 | 90 | 06/01/2025 |   |   |
| 101613 | 403 | F | 04/14/1981 | 14 | 90 | 04/15/2019 |   |   |
| 101624 | 403 | F | 07/19/2002 | 12 | 90 | 01/01/2026 |   |   |
| 101953 | 403 | F | 08/02/1974 | 12 | 90 | 06/01/2016 |   |   |
| 102122 | 403 | M | 09/29/1964 | 20 | 90 | 03/01/2019 | 05/31/2021 | RET |
| 102260 | 403 | M | 08/23/1980 | 12 | 90 | 01/01/2001 |   |   |
| 102324 | 403 | F | 09/14/1962 | 12 | 90 | 12/01/2010 |   |   |
| 102434 | 403 | M | 06/13/1981 | 14 | 90 | 11/01/2000 |   |   |
| 102517 | 403 | M | 05/24/1987 | 10 | 90 | 12/01/2005 | 04/11/2023 | TRM |
| 102724 | 403 | M | 05/17/1990 | 24 | 90 | 11/01/2013 | 04/30/2024 | OCC |
| 102724 | 403 | M | 05/17/1990 | 14 | 90 | 05/01/2024 |   |   |
| 102824 | 403 | M | 07/28/1974 | 22 | 90 | 01/01/1999 | 06/12/2023 | TRM |
| 102997 | 403 | F | 11/27/1999 | 10 | 90 | 01/01/2025 |   |   |
| 103124 | 403 | F | 08/12/1999 | 14 | 90 | 08/01/2024 |   |   |
| 103291 | 403 | F | 11/16/1990 | 10 | 90 | 06/01/2009 | 06/22/2025 | TRM |
| 103314 | 403 | M | 05/31/1993 | 20 | 90 | 10/28/2022 |   |   |
| 103341 | 403 | M | 12/14/1982 | 10 | 90 | 07/01/2007 |   |   |
| 103353 | 403 | F | 01/01/1972 | 12 | 90 | 03/01/2014 |   |   |
| 103415 | 403 | M | 01/30/1991 | 14 | 90 | 03/03/2015 | 05/27/2024 | TRM |
| 103516 | 403 | M | 08/25/1988 | 20 | 90 | 12/01/2023 |   |   |
| 103604 | 403 | M | 02/24/1978 | 14 | 90 | 01/01/2015 |   |   |
| 103660 | 403 | M | 01/29/1975 | 20 | 90 | 12/01/2012 |   |   |
| 103756 | 403 | M | 03/22/1990 | 20 | 90 | 02/01/2014 | 10/14/2021 | TRM |
| 103830 | 403 | F | 10/14/2000 | 24 | 90 | 05/01/2019 | 01/25/2026 | TRM |
| 103873 | 403 | M | 06/05/1993 | 20 | 90 | 02/01/2024 |   |   |
| 103901 | 403 | M | 01/11/1970 | 20 | 90 | 09/01/2003 |   |   |
| 104197 | 403 | M | 09/02/1994 | 26 | 90 | 07/01/2021 | 06/25/2022 | TRM |
| 104769 | 403 | M | 08/10/1988 | 14 | 90 | 03/01/2022 | 07/17/2022 | TRM |
| 104863 | 403 | F | 12/01/2003 | 12 | 90 | 08/01/2026 |   |   |
| 104950 | 403 | F | 03/29/1962 | 12 | 90 | 08/01/2017 | 02/07/2022 | TRM |
| 105257 | 403 | M | 02/16/1957 | 14 | 90 | 08/01/2020 | 02/28/2021 | RET |
| 105483 | 403 | F | 04/23/1980 | 12 | 90 | 10/01/1999 | 07/17/2023 | TRM |
| 105501 | 403 | F | 03/20/1993 | 12 | 90 | 01/01/2021 |   |   |
| 105602 | 403 | M | 10/28/1985 | 26 | 90 | 01/01/2024 |   |   |
| 105708 | 403 | M | 07/01/1987 | 24 | 90 | 02/01/2006 |   |   |
| 105718 | 403 | M | 04/29/1980 | 24 | 90 | 07/01/2014 | 08/31/2023 | TRM |
| 105745 | 403 | F | 09/05/1968 | 12 | 90 | 01/26/2025 |   |   |
| 105802 | 403 | M | 12/12/1989 | 24 | 90 | 10/01/2019 | 09/19/2023 | TRM |
| 105834 | 403 | M | 03/20/1967 | 10 | 90 | 11/22/1998 |   |   |
| 105988 | 403 | M | 03/17/1968 | 14 | 90 | 01/01/2012 | 07/31/2021 | OCC |
| 105988 | 403 | M | 03/17/1968 | 10 | 90 | 08/01/2021 | 01/31/2024 | OCC |
| 105988 | 403 | M | 03/17/1968 | 24 | 90 | 02/01/2024 |   |   |
| 106074 | 403 | M | 02/05/1966 | 24 | 90 | 04/05/2012 |   |   |
| 106171 | 403 | M | 01/14/1959 | 14 | 90 | 05/01/2011 | 02/28/2022 | RET |
| 106238 | 403 | M | 06/08/1991 | 12 | 90 | 01/01/2010 | 01/08/2025 | TRM |
| 106261 | 403 | M | 01/13/1960 | 14 | 90 | 08/01/2013 | 05/31/2023 | RET |
| 106633 | 403 | M | 12/16/1993 | 10 | 90 | 08/01/2024 |   |   |
| 106765 | 403 | M | 03/16/1978 | 12 | 90 | 10/01/2002 |   |   |
| 106819 | 403 | F | 11/25/1995 | 12 | 90 | 07/01/2014 | 10/11/2021 | TRM |
| 106828 | 403 | M | 05/19/1982 | 20 | 90 | 12/01/2013 |   |   |
| 107214 | 403 | M | 01/28/1970 | 24 | 90 | 03/01/2007 | 10/16/2023 | TRM |
| 107263 | 403 | M | 08/17/1986 | 10 | 90 | 10/01/2016 | 03/28/2022 | TRM |
| 107267 | 403 | M | 08/16/1970 | 26 | 90 | 10/01/2017 |   |   |
| 107559 | 403 | F | 05/27/1963 | 10 | 90 | 11/01/2010 | 03/07/2024 | TRM |

… (18,374 more rows in the original file)
