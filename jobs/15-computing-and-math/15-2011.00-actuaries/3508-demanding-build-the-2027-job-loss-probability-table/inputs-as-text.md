# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Diaz\_planning\_scenarios.eml

[Open the file](inputs/Diaz_planning_scenarios.eml) · email, 1 KB

```
From: Keith Diaz <kdiaz@tamarindlakescu.example>
To: Laura Wheeler <lwheeler@tamarindlakescu.example>
Cc: Yolanda Barnes <ybarnes@tamarindlakescu.example>
Date: Thu, 02 Jul 2026 14:22:08 -0400
Subject: RE: scenarios for the PaymentGuard table

Laura,

Here are the two scenarios the Asset/Liability Committee signed off on in June. Please use these so the PaymentGuard numbers line up with the budget and the loan-loss work.

Normal: metro Orlando unemployment averages 3.4% in 2027. That is also what it averaged from January 2022 to June 2026, so no adjustment needed on our side.

Downturn: metro Orlando unemployment rises to 7.0% and stays around there for at least a year and a half. A long one, not a 2020-style spike.

On the loan-loss side we take the ratio, 7.0 over 3.4, call it 2.06, and put it through both pieces: claims come in at 2.06 times the normal rate and people stay on claim 2.06 times as long. I have pencilled in the same for PaymentGuard until I hear from you.

The 2027 sales plan is in PG27_plan_2027.xlsx. It is PG-27 contracts only. The old PG-A and PG-B contracts run off under their own table.

Keith

Keith Diaz
Treasury
Tamarind Lakes Credit Union, Orlando, FL
```

## Extract\_notes\_20260707.docx

[Open the file](inputs/Extract_notes_20260707.docx) · Word document, 38 KB

#### Notes on the PaymentGuard extracts

Stephanie Cole, Claims Operations. 7 July 2026. Data as it stood at close of business 30 June 2026.

##### contracts_20220101_20260630.csv

One row per contract. It has every contract that was in force on any day from 1 January 2022 to 30 June 2026.

| **Field**            | **Meaning**                                                                                                         |
|----------------------|---------------------------------------------------------------------------------------------------------------------|
| contract_no          | PaymentGuard contract                                                                                               |
| plan                 | PG-A or PG-B                                                                                                        |
| eff_date             | First day of cover. Can be before 2022                                                                              |
| end_date, end_reason | Last day of cover and why. Blank means still in force at 30 June 2026. MATURED, PAIDOFF, REFI, CANCELLED, CHARGEOFF |
| loan_type            | AUTO-D direct, AUTO-I through a dealer, PERS, RV/BOAT, HELOC                                                        |
| b1_ind, b2_ind       | Industry of borrower 1 and borrower 2 at enrollment. b2_ind is blank if there is one borrower                       |

Industry codes: LH leisure and hospitality. CO construction. RT retail. PB professional, staffing and building services. TW transportation and warehousing. FI finance, real estate and information. HC health care. EG education and government. AG agriculture and nurseries. NC not in qualifying employment (retired, self-employed, benefits only). NC borrowers have the death and disability cover but cannot claim for job loss.

##### claims_extract_20260706.xlsx

One row per job-loss claim. This started life as the query for the payments audit, so the cut is on payment dates: it has every approved claim with a payment due on or after 1 January 2022, plus every claim we denied or had pending with a notice date from 1 January 2022. Claims numbered U21 are in there for that reason.

| **Field**           | **Meaning**                                                                                                                                        |
|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| borrower            | 1 or 2, matching b1 and b2 in the contracts file                                                                                                   |
| employer            | Typed in by the examiner from the claim form                                                                                                       |
| last_day_worked     | Day 0 for the waiting period and the payment dates                                                                                                 |
| notice_date         | Day the claim form reached us                                                                                                                      |
| decision            | APPROVED, DENIED or PENDING at 30 June 2026                                                                                                        |
| denial_code         | V quit or retired. C dismissed for cause. X inside the first 60 days. N not qualifying employment. W back at work before day 30. L notice too late |
| payments_credited   | Number of payments cancelled so far. If notice comes late, we credit all the earlier ones at once                                                  |
| last_payment_due    | Due date of the latest payment cancelled                                                                                                           |
| status, closed_date | See below. Status is blank for denied and pending claims                                                                                           |
| monthly_pmt         | Monthly loan payment                                                                                                                               |

| **Status** | **Meaning**                                                                                                            |
|------------|------------------------------------------------------------------------------------------------------------------------|
| OPEN       | Approved and still running at 30 June 2026                                                                             |
| RTW        | Member told us they were back at work. Closed date is the first day back                                               |
| NCP        | No continuing proof. The monthly proof did not arrive, so we closed the claim a few days after the due date it was for |
| MB         | Most payments made (12 on PG-A, 6 on PG-B)                                                                             |
| LPO        | Loan paid off, refinanced or matured, or cover cancelled, while on claim                                               |
| DIS        | Moved to a disability claim                                                                                            |

What counts as proof: while the member is drawing state unemployment benefits, a copy of the latest state payment statement. After that, a signed job-search form with a letter from the last employer.

We reviewed a sample of the NCP closings in April. The results are in NCP_file_review_Apr2026.xlsx. The claims system cannot tell us any more than that about why proof stopped.

## NCP\_file\_review\_Apr2026.xlsx

[Open the file](inputs/NCP_file_review_Apr2026.xlsx) · Excel workbook, 10 KB

**Sheet: file review**

| PaymentGuard claims closed NCP - file review |   |   |   |   |
|---|---|---|---|---|
| Sample: 140 files picked at random from NCP closings June 2022 to mid-December 2025. State wage records pulled April 2026. |   |   |   |   |
| Result: wages found for 85 of 140 (61%). No wages found for 55. |   |   |   |   |
| Reviewed by S. Cole |   |   |   |   |
| seq | claim\_no | closed\_date | wage\_record\_result | reviewer\_note |
| 1 | U22-00183 | 2022-07-18 | Wages within 30 days of closing | two W-2 employers |
| 2 | U22-00230 | 2022-07-24 | Wages within 30 days of closing | back with same employer |
| 3 | U22-00339 | 2022-08-21 | No wages in 90 days after closing |   |
| 4 | U22-00297 | 2022-08-22 | Wages within 30 days of closing |   |
| 5 | U22-00302 | 2022-09-25 | Wages within 30 days of closing | started week after last payment |
| 6 | U22-00143 | 2022-09-27 | Wages within 30 days of closing | two W-2 employers |
| 7 | U22-00316 | 2022-10-01 | Wages within 30 days of closing | part time at first |
| 8 | U22-00344 | 2022-10-14 | No wages in 90 days after closing |   |
| 9 | U22-00403 | 2022-10-14 | Wages within 30 days of closing | back with same employer |
| 10 | U22-00285 | 2022-10-14 | No wages in 90 days after closing | member says form never arrived |
| 11 | U22-00375 | 2022-10-22 | Wages within 30 days of closing | back with same employer |
| 12 | U22-00314 | 2022-11-16 | Wages within 30 days of closing | back with same employer |
| 13 | U22-00419 | 2022-11-16 | No wages in 90 days after closing |   |
| 14 | U22-00444 | 2022-12-11 | No wages in 90 days after closing |   |
| 15 | U22-00475 | 2022-12-30 | Wages within 30 days of closing |   |
| 16 | U22-00474 | 2023-01-07 | Wages within 30 days of closing |   |
| 17 | U22-00284 | 2023-01-27 | Wages within 30 days of closing |   |
| 18 | U22-00448 | 2023-02-04 | Wages within 30 days of closing |   |
| 19 | U22-00493 | 2023-02-05 | No wages in 90 days after closing | no reply to letter |
| 20 | U22-00467 | 2023-02-07 | No wages in 90 days after closing | thought cover had ended |
| 21 | U22-00461 | 2023-02-15 | No wages in 90 days after closing | still looking when phoned |
| 22 | U23-00076 | 2023-02-28 | No wages in 90 days after closing | still looking when phoned |
| 23 | U22-00431 | 2023-03-02 | No wages in 90 days after closing | phone disconnected |
| 24 | U22-00335 | 2023-03-08 | Wages within 30 days of closing | two W-2 employers |
| 25 | U23-00052 | 2023-03-09 | Wages within 30 days of closing | started week after last payment |
| 26 | U22-00503 | 2023-03-10 | No wages in 90 days after closing |   |
| 27 | U22-00505 | 2023-03-12 | Wages within 30 days of closing |   |
| 28 | U23-00082 | 2023-03-22 | Wages within 30 days of closing | new employer, same trade |
| 29 | U23-00088 | 2023-04-06 | Wages within 30 days of closing | two W-2 employers |
| 30 | U23-00084 | 2023-04-16 | Wages within 30 days of closing | started week after last payment |
| 31 | U23-00101 | 2023-04-16 | Wages within 30 days of closing | started week after last payment |
| 32 | U23-00070 | 2023-05-01 | Wages within 30 days of closing |   |
| 33 | U23-00098 | 2023-05-09 | Wages within 30 days of closing |   |
| 34 | U22-00523 | 2023-05-20 | No wages in 90 days after closing | member says form never arrived |
| 35 | U23-00135 | 2023-06-08 | No wages in 90 days after closing |   |
| 36 | U23-00083 | 2023-08-01 | Wages within 30 days of closing | back with same employer |
| 37 | U23-00056 | 2023-08-10 | Wages within 30 days of closing | back with same employer |
| 38 | U23-00055 | 2023-08-14 | Wages within 30 days of closing | two W-2 employers |
| 39 | U23-00170 | 2023-08-18 | Wages within 30 days of closing | part time at first |
| 40 | U23-00201 | 2023-08-23 | Wages within 30 days of closing | started week after last payment |
| 41 | U23-00172 | 2023-10-22 | Wages within 30 days of closing | two W-2 employers |
| 42 | U23-00189 | 2023-11-23 | Wages within 30 days of closing | back with same employer |
| 43 | U23-00277 | 2023-12-18 | Wages within 30 days of closing | new employer, same trade |
| 44 | U23-00286 | 2023-12-24 | No wages in 90 days after closing | still looking when phoned |
| 45 | U24-00059 | 2024-02-02 | Wages within 30 days of closing |   |
| 46 | U24-00048 | 2024-02-08 | No wages in 90 days after closing | said state payments had stopped, had nothing to send |
| 47 | U24-00069 | 2024-02-12 | No wages in 90 days after closing |   |
| 48 | U23-00342 | 2024-02-17 | Wages within 30 days of closing | new employer, same trade |
| 49 | U23-00363 | 2024-04-05 | No wages in 90 days after closing |   |
| 50 | U24-00078 | 2024-04-07 | No wages in 90 days after closing |   |
| 51 | U23-00361 | 2024-04-10 | Wages within 30 days of closing |   |
| 52 | U24-00090 | 2024-04-16 | Wages within 30 days of closing | part time at first |
| 53 | U24-00076 | 2024-04-26 | No wages in 90 days after closing | no reply to letter |
| 54 | U24-00103 | 2024-05-14 | No wages in 90 days after closing | still looking when phoned |
| 55 | U24-00087 | 2024-05-17 | No wages in 90 days after closing |   |

… (85 more rows in the original file)

## PG-27\_contract\_terms\_v4.pdf

[Open the file](inputs/PG-27_contract_terms_v4.pdf) · PDF, 43 KB

```
--- page 1 of 2 ---
PaymentGuard 2027 (PG-27): job-loss benefit terms
Product file PF-27-011, version 4, 18 June 2026. Approved by the Product Committee. Owner: Yolanda Barnes. 
For contracts with an effective date of 1 January 2027 or later. PG-A and PG-B contracts already in force keep 
their own terms until they end.
1. Side by side
Term
PG-A (sold to 31 Dec 2023)
PG-B (sold from 1 Jan 2024)
PG-27 (sold from 1 Jan 2027)
Who is covered
Each borrower named on the 
contract, up to two
Same
Same
Qualifying employment
W-2 job, 30 hours a week or 
more, on the last day worked
Same
Same
New-contract exclusion
Job losses in the first 60 days of 
the contract are not covered
Same
Same
Waiting period
30 days
30 days
60 days
First payment cancelled
The one falling due on day 30 
after the last day worked
Same
The one falling due on day 60
Further payments
Every 30 days while still out of 
work
Same
Same
Most payments for one 
job loss
12
6
12
Proof of continuing job 
loss
Member sends proof every 
month
Same
Automatic. See section 3
Time to give notice
12 months from last day worked
Same
Same
2. Job loss
2.1 A job loss is the involuntary end of qualifying employment: layoff, job elimination, employer closing, or 
lockout. Resignation, retirement, dismissal for cause and the scheduled end of seasonal or fixed-term work are 
not job losses.
2.2 The contract must be in force on the last day worked, and the last day worked must be after the first 60 
days of the contract.
2.3 The member must be out of work for the whole waiting period. There is no back payment for the waiting 
period. Under PG-27 a member who is out of work on day 60 has the payment due that day cancelled, then 
one more on day 90, day 120 and so on, for as long as the member is out of work on the due date, up to 12.
2.4 A second job loss by the same borrower starts a new claim and a new waiting period. If both borrowers 
lose jobs, each has a claim of their own.
3. Proof of continuing job loss (PG-27)
3.1 At claim approval the member signs one consent form. After that, the claims system checks state and 
employer payroll wage records before each due date. If no wages are found the payment is cancelled. The 
member sends nothing.
3.2 A claim is not closed for missing paperwork after approval. It ends when wages are found, when the 
member tells us they are back at work, when the 12th payment has been made, or when the loan or the 
coverage ends.

--- page 2 of 2 ---
4. Rating cells
4.1 Fees are still flat per $1,000 of balance. The claims system holds expected rates by industry of the borrower 
and by contract month, in the same bands as the 2021 table: months 3-6, 7-12, 13-24, and 25 and later. 
Months run from the effective date. Months 1-2 carry no job-loss cover.
4.2 Industry is the borrower's own, as given at enrollment. The codes do not change.
```

## PG27\_plan\_2027.xlsx

[Open the file](inputs/PG27_plan_2027.xlsx) · Excel workbook, 6 KB

**Sheet: PG-27 plan**

| PG-27 sales plan and covered borrowers, calendar 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Treasury planning file TP-27-03, K. Diaz, 2 July 2026. PG-27 contracts only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| New contracts by month |   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Total |
| Contracts |   | 700 | 720 | 820 | 840 | 860 | 850 | 840 | 850 | 800 | 780 | 740 | 700 | 9500 |
| Covered borrower-months in 2027, borrowers in qualifying employment, after expected payoffs and cancellations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| industry | description | months 1-2 (no job-loss cover) | months 3-6 | months 7-12 | total with cover |   |   |   |   |   |   |   |   |   |
| LH | Leisure and hospitality | 5565 | 7648 | 3707 | 11355 |   |   |   |   |   |   |   |   |   |
| CO | Construction | 1964 | 2699 | 1309 | 4008 |   |   |   |   |   |   |   |   |   |
| RT | Retail | 3274 | 4499 | 2181 | 6680 |   |   |   |   |   |   |   |   |   |
| PB | Professional, staffing, building services | 2619 | 3599 | 1745 | 5344 |   |   |   |   |   |   |   |   |   |
| TW | Transportation and warehousing | 1855 | 2549 | 1236 | 3785 |   |   |   |   |   |   |   |   |   |
| FI | Finance, real estate, information | 1309 | 1800 | 872 | 2672 |   |   |   |   |   |   |   |   |   |
| HC | Health care | 2292 | 3149 | 1527 | 4676 |   |   |   |   |   |   |   |   |   |
| EG | Education and government | 1419 | 1949 | 945 | 2894 |   |   |   |   |   |   |   |   |   |
| AG | Agriculture and nurseries | 262 | 360 | 174 | 534 |   |   |   |   |   |   |   |   |   |
| Total |   | 20559 | 28252 | 13696 | 41948 |   |   |   |   |   |   |   |   |   |

## PG\_table\_2021.xlsx

[Open the file](inputs/PG_table_2021.xlsx) · Excel workbook, 7 KB

**Sheet: LOAD\_INC**

| industry | description | m03\_06 | m07\_12 | m13\_24 | m25\_up |
|---|---|---|---|---|---|
| LH | Leisure and hospitality | 3.62 | 3.62 | 3.62 | 3.62 |
| CO | Construction | 4.15 | 4.15 | 4.15 | 4.15 |
| RT | Retail | 2.74 | 2.74 | 2.74 | 2.74 |
| PB | Professional, staffing, building services | 2.71 | 2.71 | 2.71 | 2.71 |
| TW | Transportation and warehousing | 2.2 | 2.2 | 2.2 | 2.2 |
| FI | Finance, real estate, information | 1.95 | 1.95 | 1.95 | 1.95 |
| HC | Health care | 1.21 | 1.21 | 1.21 | 1.21 |
| EG | Education and government | 0.82 | 0.82 | 0.82 | 0.82 |
| AG | Agriculture and nurseries | 3.05 | 3.05 | 3.05 | 3.05 |

**Sheet: LOAD\_CONT**

| payment\_no | prob\_payable |
|---|---|
| 1 | 1 |
| 2 | 0.742 |
| 3 | 0.515 |
| 4 | 0.398 |
| 5 | 0.301 |
| 6 | 0.236 |
| 7 | 0.187 |
| 8 | 0.15 |
| 9 | 0.121 |
| 10 | 0.098 |
| 11 | 0.081 |
| 12 | 0.067 |

**Sheet: Notes**

- Table PG-2021, loaded 4 October 2021
- LOAD\_INC: expected approved claims per 1,000 contracts per month, by industry of borrower 1. Same rate in every contract-month band.
- LOAD\_CONT: chance that payment n is made, given that payment 1 was made. From claims that had closed by 30 June 2021.
- Waiting period 30 days, 12 payments.
- Experience January 2018 to June 2021, leaving out job losses from March to August 2020.
- The loader reads the first two sheets by position. Keep the sheet names, row order, headings and three decimals. A second scenario goes in a pair of sheets with \_DN on the end of the name. - P. Schultz
- For PG-27 the loader expects LOAD\_INC per 1,000 covered borrowers per month (borrowers in qualifying employment), counting only job losses that reach the first payment.  - P. Schultz, June 2026

## PaymentGuard\_history\_2011-2025.pdf

[Open the file](inputs/PaymentGuard_history_2011-2025.pdf) · PDF, 67 KB

```
PaymentGuard program history, 2011 to 2025
Tamarind Lakes Credit Union, Member Protection. Prepared for the Supervisory Committee, 11 February 2026. 
Ref MP-2026-04.
Job-loss benefit only. The disability and death benefits are reported separately.
Year
Avg. covered 
borrowers in 
qualifying 
employment
Approved 
job-loss 
claims
Claims per 
1,000
Metro 
unemployment 
rate, yearly avg. 
(nearest half point)
Avg. 
payments per 
closed claim
Remarks
2011
7,900
344
43.5
10.0%
6.4
2012
8,300
374
45.1
8.5%
6.0
Includes 57 from the Calloway 
Grand hotel closing (August)
2013
8,900
304
34.2
7.0%
5.6
2014
9,600
321
33.4
6.0%
5.4
2015
10,500
319
30.4
5.0%
5.0
2016
11,400
314
27.5
4.5%
4.7
2017
12,300
342
27.8
4.0%
4.6
2018
13,050
323
24.8
3.5%
4.3
2019
13,700
324
23.6
3.0%
4.1
2020
14,100
871
61.8
10.5%
3.1
Spring shutdown. 690 of the 
claims came from job losses in 
March to May; most were called 
back
2021
14,050
426
30.3
5.0%
5.0
2022
13,780
362
26.3
3.5%
4.4
2023
12,180
276
22.7
3.0%
4.2
2024
14,000
353
25.2
3.5%
4.3
PG-B replaces PG-A for new 
contracts, 1 January
2025
20,140
688
34.2
3.5%
3.6
Includes the Halvorsen Bay 
closing (March)
How the figures are counted

Covered borrowers are counted as people. A contract with two borrowers counts twice if both were in 
qualifying employment when they enrolled.

Claims are counted in the year we received notice, and only if later approved. Years before 2022 come 
from the old annual reports. The claim files for those years are archived off site.

Average payments are for claims that closed in the year, whatever year the job was lost. Contracts sold to 
the end of 2023 pay at most 12 payments for a job loss. Contracts sold from 2024 pay at most 6.

The waiting period was 30 days throughout.

We keep a note of any single employer that produces more than 40 approved claims. There have been two 
since the program began in January 2011, both shown in the remarks. The 2020 shutdown is not counted 
as one because it ran across hundreds of employers.
```

## claims\_extract\_20260706.xlsx

[Open the file](inputs/claims_extract_20260706.xlsx) · Excel workbook, 226 KB

**Sheet: claims**

| claim\_no | contract\_no | plan | borrower | industry | employer | last\_day\_worked | notice\_date | decision | decision\_date | denial\_code | payments\_credited | last\_payment\_due | status | closed\_date | monthly\_pmt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| U21-01181 | PG426869 | PG-A | 2 | PB | premier staffing | 2021-02-02 | 2021-03-06 | APPROVED | 2021-03-24 |   | 12 | 2022-01-28 | MB | 2022-01-28 | 239 |
| U21-01182 | PG412935 | PG-A | 1 | PB | Conway Marketing | 2021-01-16 | 2021-03-10 | APPROVED | 2021-03-20 |   | 12 | 2022-01-11 | MB | 2022-01-11 | 243.9 |
| U21-01183 | PG422576 | PG-A | 1 | PB | Metro Consulting | 2021-01-15 | 2021-03-17 | APPROVED | 2021-04-05 |   | 12 | 2022-01-10 | MB | 2022-01-10 | 176.18 |
| U21-01184 | PG402766 | PG-A | 1 | RT | lantana home goods | 2021-02-11 | 2021-03-22 | APPROVED | 2021-03-29 |   | 12 | 2022-02-06 | MB | 2022-02-06 | 479.87 |
| U21-01185 | PG407623 | PG-A | 1 | LH | Halvorsen Bay Resort | 2021-02-17 | 2021-03-28 | APPROVED | 2021-04-17 |   | 12 | 2022-02-12 | MB | 2022-02-12 | 362.34 |
| U21-01186 | PG413797 | PG-A | 1 | RT | Corner Pharmacy 221 | 2021-03-05 | 2021-04-07 | APPROVED | 2021-04-23 |   | 12 | 2022-02-28 | MB | 2022-02-28 | 277.94 |
| U21-01187 | PG401106 | PG-A | 1 | PB | Suncoast Consulting | 2021-02-24 | 2021-04-10 | APPROVED | 2021-04-21 |   | 12 | 2022-02-19 | MB | 2022-02-19 | 467.16 |
| U21-01188 | PG418869 | PG-A | 1 | CO | pelican paving | 2021-03-20 | 2021-04-12 | APPROVED | 2021-04-27 |   | 12 | 2022-03-15 | MB | 2022-03-15 | 457.63 |
| U21-01189 | PG428421 | PG-A | 1 | TW | ST CLOUD TRUCKING | 2021-02-14 | 2021-04-20 | APPROVED | 2021-05-12 |   | 12 | 2022-02-09 | MB | 2022-02-09 | 374.36 |
| U21-01190 | PG410904 | PG-A | 2 | PB | Securicore Guard Svc | 2021-02-18 | 2021-04-24 | APPROVED | 2021-05-10 |   | 11 | 2022-01-14 | RTW | 2022-02-10 | 216.1 |
| U21-01191 | PG427686 | PG-A | 1 | LH | Palmera Suites | 2021-01-21 | 2021-04-26 | APPROVED | 2021-05-03 |   | 12 | 2022-01-16 | MB | 2022-01-16 | 890.32 |
| U21-01192 | PG412452 | PG-A | 1 | LH | Grove Street Tap Room | 2021-03-19 | 2021-04-30 | APPROVED | 2021-05-17 |   | 12 | 2022-03-14 | MB | 2022-03-14 | 304.44 |
| U21-01193 | PG402346 | PG-A | 2 | LH | Grove Street Tap Room | 2021-04-04 | 2021-05-10 | APPROVED | 2021-05-15 |   | 12 | 2022-03-30 | MB | 2022-03-30 | 167.46 |
| U21-01194 | PG432337 | PG-A | 2 | CO | OSCEOLA DRYWALL &amp; STUCCO | 2021-03-23 | 2021-05-26 | APPROVED | 2021-06-07 |   | 12 | 2022-03-18 | MB | 2022-03-18 | 626.62 |
| U21-01195 | PG434161 | PG-A | 1 | EG | Valence Technical College | 2021-03-17 | 2021-06-10 | APPROVED | 2021-06-25 |   | 11 | 2022-02-10 | NCP | 2022-03-26 | 222.55 |
| U21-01196 | PG430685 | PG-A | 1 | LH | Seminole Grill | 2021-04-29 | 2021-06-13 | APPROVED | 2021-07-01 |   | 12 | 2022-04-24 | MB | 2022-04-24 | 416.59 |
| U21-01197 | PG405659 | PG-A | 2 | PB | Apopka Services | 2021-06-06 | 2021-07-03 | APPROVED | 2021-07-27 |   | 9 | 2022-03-03 | RTW | 2022-03-15 | 304.87 |
| U21-01198 | PG400506 | PG-A | 2 | CO | Delmar Roofing | 2021-06-05 | 2021-07-10 | APPROVED | 2021-07-30 |   | 12 | 2022-05-31 | MB | 2022-05-31 | 465.9 |
| U21-01199 | PG402548 | PG-A | 1 | RT | BRIGHT AISLE MARKET | 2021-06-09 | 2021-07-10 | APPROVED | 2021-07-20 |   | 12 | 2022-06-04 | MB | 2022-06-04 | 151.34 |
| U21-01200 | PG436176 | PG-A | 1 | PB | APEX JANITORIAL | 2021-05-28 | 2021-07-10 | APPROVED | 2021-07-22 |   | 12 | 2022-05-23 | MB | 2022-05-23 | 626.04 |
| U21-01201 | PG427729 | PG-A | 1 | HC | Palm Dental Partners | 2021-03-28 | 2021-07-11 | APPROVED | 2021-07-22 |   | 11 | 2022-02-21 | RTW | 2022-02-25 | 200.23 |
| U21-01202 | PG428509 | PG-A | 1 | LH | PALMERA SUITES | 2021-01-16 | 2021-07-15 | APPROVED | 2021-07-25 |   | 12 | 2022-01-11 | MB | 2022-01-11 | 554.11 |
| U21-01203 | PG430498 | PG-A | 2 | LH | Pelican Cafe | 2021-06-10 | 2021-07-23 | APPROVED | 2021-08-13 |   | 12 | 2022-06-05 | MB | 2022-06-05 | 893.56 |
| U21-01204 | PG433343 | PG-A | 1 | PB | Securicore Guard Svc | 2021-05-08 | 2021-07-27 | APPROVED | 2021-08-08 |   | 9 | 2022-02-02 | LPO | 2022-02-25 | 347.77 |
| U21-01205 | PG400188 | PG-A | 1 | CO | Coastal HVAC | 2021-06-03 | 2021-08-05 | APPROVED | 2021-08-10 |   | 9 | 2022-02-28 | RTW | 2022-03-28 | 225.25 |
| U21-01206 | PG431247 | PG-A | 1 | LH | Halvorsen Bay Resort | 2021-03-26 | 2021-08-05 | APPROVED | 2021-08-09 |   | 12 | 2022-03-21 | MB | 2022-03-21 | 473.18 |
| U21-01207 | PG404706 | PG-A | 1 | RT | Tack &amp; Feed Supply | 2021-06-28 | 2021-08-06 | APPROVED | 2021-08-12 |   | 12 | 2022-06-23 | MB | 2022-06-23 | 295.61 |
| U21-01208 | PG417967 | PG-A | 1 | RT | Tack &amp; Feed Supply | 2021-05-02 | 2021-08-06 | APPROVED | 2021-08-13 |   | 12 | 2022-04-27 | MB | 2022-04-27 | 298.37 |
| U21-01209 | PG429083 | PG-A | 2 | EG | Delta Tutoring | 2021-05-11 | 2021-08-19 | APPROVED | 2021-09-10 |   | 12 | 2022-05-06 | MB | 2022-05-06 | 221.34 |
| U21-01210 | PG400036 | PG-A | 1 | TW | CFL COLD STORAGE | 2021-07-07 | 2021-09-02 | APPROVED | 2021-09-08 |   | 12 | 2022-07-02 | MB | 2022-07-02 | 483.87 |
| U21-01211 | PG440947 | PG-A | 1 | CO | Magnolia Plumbing | 2021-08-20 | 2021-09-02 | APPROVED | 2021-10-04 |   | 12 | 2022-08-15 | MB | 2022-08-15 | 197.04 |
| U21-01212 | PG410451 | PG-A | 1 | FI | Summit Claims Processing | 2021-08-10 | 2021-09-09 | APPROVED | 2021-09-22 |   | 12 | 2022-08-05 | MB | 2022-08-05 | 768.91 |
| U21-01213 | PG418116 | PG-A | 2 | FI | Lakeland Media Group | 2021-04-01 | 2021-09-09 | APPROVED | 2021-09-21 |   | 12 | 2022-03-27 | MB | 2022-03-27 | 412.37 |
| U21-01214 | PG419241 | PG-A | 1 | HC | PALM DENTAL PARTNERS | 2021-07-23 | 2021-09-15 | APPROVED | 2021-10-07 |   | 7 | 2022-02-18 | RTW | 2022-02-20 | 249.16 |
| U21-01215 | PG414911 | PG-A | 2 | RT | Corner Pharmacy 221 | 2021-07-22 | 2021-09-19 | APPROVED | 2021-10-02 |   | 7 | 2022-02-17 | RTW | 2022-03-11 | 222.07 |
| U21-01216 | PG406174 | PG-A | 1 | LH | Grove Street Tap Room | 2021-04-24 | 2021-09-26 | APPROVED | 2021-10-11 |   | 12 | 2022-04-19 | MB | 2022-04-19 | 177.56 |
| U21-01217 | PG439855 | PG-A | 1 | FI | Lake Nona Software | 2021-06-21 | 2021-10-02 | APPROVED | 2021-10-18 |   | 12 | 2022-06-16 | MB | 2022-06-16 | 486.27 |
| U21-01218 | PG438051 | PG-A | 1 | LH | Royal Resorts | 2021-08-21 | 2021-10-03 | APPROVED | 2021-10-07 |   | 12 | 2022-08-16 | MB | 2022-08-16 | 255.43 |
| U21-01219 | PG413165 | PG-A | 1 | LH | Grove Street Tap Room | 2021-08-28 | 2021-10-11 | APPROVED | 2021-10-27 |   | 8 | 2022-04-25 | RTW | 2022-05-04 | 568.97 |
| U21-01220 | PG424866 | PG-A | 1 | TW | Apopka Couriers | 2021-09-12 | 2021-10-11 | APPROVED | 2021-10-24 |   | 10 | 2022-07-09 | RTW | 2022-08-02 | 548.44 |
| U21-01221 | PG415658 | PG-A | 2 | HC | Conway Home Care | 2021-09-17 | 2021-10-12 | APPROVED | 2021-10-26 |   | 4 | 2022-01-15 | RTW | 2022-01-25 | 372.48 |
| U21-01222 | PG414215 | PG-A | 1 | RT | St Cloud Stores | 2021-08-20 | 2021-10-14 | APPROVED | 2021-10-20 |   | 12 | 2022-08-15 | MB | 2022-08-15 | 751.38 |
| U21-01223 | PG436852 | PG-A | 2 | HC | Southern Home Care | 2021-08-21 | 2021-10-15 | APPROVED | 2021-11-03 |   | 6 | 2022-02-17 | RTW | 2022-03-17 | 384.66 |
| U21-01224 | PG431288 | PG-A | 1 | TW | Southern Couriers | 2021-08-18 | 2021-10-19 | APPROVED | 2021-10-27 |   | 12 | 2022-08-13 | MB | 2022-08-13 | 434.75 |
| U21-01225 | PG434990 | PG-A | 1 | PB | Southern Consulting | 2021-09-11 | 2021-10-19 | APPROVED | 2021-10-26 |   | 7 | 2022-04-09 | RTW | 2022-04-19 | 193.47 |
| U21-01226 | PG421810 | PG-A | 1 | CO | Tri-Oak Framing | 2021-10-08 | 2021-11-01 | APPROVED | 2021-11-14 |   | 3 | 2022-01-06 | RTW | 2022-01-26 | 723.6 |
| U21-01227 | PG438507 | PG-A | 1 | EG | LITTLE HERONS ACADEMY | 2021-09-29 | 2021-11-01 | APPROVED | 2021-11-14 |   | 4 | 2022-01-27 | RTW | 2022-02-02 | 384.55 |
| U21-01228 | PG403710 | PG-A | 1 | LH | Palmera Suites | 2021-10-09 | 2021-11-02 | APPROVED | 2021-11-25 |   | 12 | 2022-10-04 | MB | 2022-10-04 | 235.86 |
| U21-01229 | PG429357 | PG-A | 1 | LH | Coquina Resort | 2021-07-22 | 2021-11-02 | APPROVED | 2021-11-21 |   | 10 | 2022-05-18 | LPO | 2022-06-09 | 379.64 |
| U21-01230 | PG430307 | PG-A | 1 | LH | Banyan Breakfast House | 2021-07-31 | 2021-11-03 | APPROVED | 2021-11-07 |   | 8 | 2022-03-28 | RTW | 2022-04-23 | 1096.07 |
| U21-01231 | PG438826 | PG-A | 2 | LH | Palmera Suites | 2021-09-15 | 2021-11-04 | APPROVED | 2021-11-26 |   | 6 | 2022-03-14 | RTW | 2022-04-03 | 228.55 |
| U21-01232 | PG433783 | PG-A | 1 | LH | Coquina Resort | 2021-10-08 | 2021-11-05 | APPROVED | 2021-11-18 |   | 3 | 2022-01-06 | NCP | 2022-02-19 | 325.16 |
| U21-01233 | PG403367 | PG-A | 1 | RT | Magnolia Mattress | 2021-09-23 | 2021-11-06 | APPROVED | 2021-11-16 |   | 7 | 2022-04-21 | LPO | 2022-04-29 | 282.45 |
| U21-01234 | PG429994 | PG-A | 1 | AG | Hickory Bend Nursery | 2021-09-12 | 2021-11-08 | APPROVED | 2021-11-28 |   | 11 | 2022-08-08 | RTW | 2022-08-25 | 575.9 |
| U21-01235 | PG403197 | PG-A | 1 | HC | Palm Dental Partners | 2021-09-29 | 2021-11-09 | APPROVED | 2021-11-22 |   | 12 | 2022-09-24 | MB | 2022-09-24 | 154.02 |
| U21-01236 | PG407664 | PG-A | 1 | LH | Orchid Banquet Hall | 2021-09-30 | 2021-11-22 | APPROVED | 2021-12-12 |   | 5 | 2022-02-27 | RTW | 2022-02-28 | 719.47 |
| U21-01237 | PG421892 | PG-A | 1 | FI | Pioneer Lending | 2021-11-08 | 2021-11-23 | APPROVED | 2021-12-16 |   | 7 | 2022-06-06 | RTW | 2022-06-30 | 340.72 |
| U21-01238 | PG434150 | PG-A | 1 | LH | Magnolia Resorts | 2021-10-14 | 2021-11-23 | APPROVED | 2021-12-04 |   | 6 | 2022-04-12 | NCP | 2022-05-21 | 542.15 |
| U21-01239 | PG427855 | PG-A | 1 | FI | SUMMIT CLAIMS PROCESSING | 2021-10-29 | 2021-11-26 | APPROVED | 2021-12-21 |   | 8 | 2022-06-26 | RTW | 2022-07-08 | 254.66 |

… (2,616 more rows in the original file)

## contracts\_20220101\_20260630.csv

[Open the file](inputs/contracts_20220101_20260630.csv) · CSV table, 2.0 MB

| contract\_no | plan | eff\_date | end\_date | end\_reason | loan\_type | b1\_ind | b2\_ind |
|---|---|---|---|---|---|---|---|
| PG400004 | PG-A | 2015-01-01 | 2022-01-17 | CANCELLED | AUTO-I | EG |   |
| PG400006 | PG-A | 2015-01-01 | 2022-06-18 | MATURED | PERS | PB |   |
| PG400011 | PG-A | 2015-01-01 | 2022-04-16 | MATURED | AUTO-I | RT |   |
| PG400017 | PG-A | 2015-01-02 | 2022-04-08 | CANCELLED | AUTO-I | RT |   |
| PG400023 | PG-A | 2015-01-02 | 2022-09-27 | MATURED | AUTO-D | TW |   |
| PG400024 | PG-A | 2015-01-02 | 2023-02-02 | MATURED | RV/BOAT | FI |   |
| PG400026 | PG-A | 2015-01-03 | 2022-11-09 | MATURED | RV/BOAT | TW |   |
| PG400030 | PG-A | 2015-01-03 | 2023-05-17 | MATURED | AUTO-I | LH | LH |
| PG400036 | PG-A | 2015-01-03 | 2022-07-21 | REFI | AUTO-D | TW | EG |
| PG400041 | PG-A | 2015-01-04 | 2023-01-20 | MATURED | PERS | TW | TW |
| PG400046 | PG-A | 2015-01-04 | 2022-06-13 | PAIDOFF | AUTO-I | LH |   |
| PG400047 | PG-A | 2015-01-04 | 2022-01-03 | MATURED | AUTO-D | HC | RT |
| PG400050 | PG-A | 2015-01-05 | 2023-10-21 | MATURED | AUTO-D | TW | LH |
| PG400053 | PG-A | 2015-01-05 | 2022-01-04 | MATURED | RV/BOAT | FI |   |
| PG400060 | PG-A | 2015-01-06 | 2022-11-28 | MATURED | AUTO-I | PB |   |
| PG400062 | PG-A | 2015-01-06 | 2022-04-15 | MATURED | PERS | LH | LH |
| PG400064 | PG-A | 2015-01-07 | 2022-02-01 | PAIDOFF | PERS | RT |   |
| PG400071 | PG-A | 2015-01-07 | 2023-07-25 | MATURED | AUTO-I | NC | NC |
| PG400075 | PG-A | 2015-01-07 | 2022-05-09 | MATURED | HELOC | RT |   |
| PG400078 | PG-A | 2015-01-07 | 2023-01-24 | MATURED | AUTO-D | TW |   |
| PG400079 | PG-A | 2015-01-08 | 2023-09-25 | MATURED | AUTO-D | CO | TW |
| PG400082 | PG-A | 2015-01-08 | 2022-08-26 | MATURED | RV/BOAT | PB |   |
| PG400083 | PG-A | 2015-01-09 | 2023-09-08 | MATURED | AUTO-I | NC |   |
| PG400090 | PG-A | 2015-01-09 | 2022-09-28 | MATURED | RV/BOAT | FI | FI |
| PG400093 | PG-A | 2015-01-09 | 2022-05-20 | MATURED | AUTO-D | TW |   |
| PG400098 | PG-A | 2015-01-09 | 2022-05-16 | PAIDOFF | RV/BOAT | LH | CO |
| PG400105 | PG-A | 2015-01-10 | 2023-03-14 | PAIDOFF | AUTO-I | RT | RT |
| PG400110 | PG-A | 2015-01-10 | 2022-09-14 | MATURED | AUTO-I | EG |   |
| PG400113 | PG-A | 2015-01-10 | 2022-06-29 | MATURED | PERS | FI |   |
| PG400115 | PG-A | 2015-01-10 | 2022-08-24 | PAIDOFF | AUTO-D | FI | FI |
| PG400117 | PG-A | 2015-01-11 | 2022-01-10 | MATURED | PERS | LH | LH |
| PG400121 | PG-A | 2015-01-11 | 2022-07-23 | MATURED | AUTO-I | LH |   |
| PG400128 | PG-A | 2015-01-11 | 2022-10-01 | MATURED | AUTO-D | HC |   |
| PG400134 | PG-A | 2015-01-13 | 2023-10-10 | MATURED | PERS | NC | NC |
| PG400141 | PG-A | 2015-01-13 | 2023-04-11 | PAIDOFF | AUTO-I | CO |   |
| PG400146 | PG-A | 2015-01-13 | 2022-12-13 | MATURED | AUTO-I | CO |   |
| PG400148 | PG-A | 2015-01-14 | 2022-02-04 | MATURED | AUTO-I | TW | CO |
| PG400149 | PG-A | 2015-01-14 | 2023-08-23 | CHARGEOFF | AUTO-D | LH |   |
| PG400154 | PG-A | 2015-01-14 | 2022-10-25 | MATURED | AUTO-I | CO |   |
| PG400159 | PG-A | 2015-01-14 | 2022-03-30 | REFI | AUTO-I | FI |   |
| PG400160 | PG-A | 2015-01-15 | 2023-09-13 | MATURED | PERS | CO |   |
| PG400162 | PG-A | 2015-01-15 | 2022-01-14 | MATURED | AUTO-D | HC | FI |
| PG400164 | PG-A | 2015-01-15 | 2022-06-21 | MATURED | AUTO-I | HC | RT |
| PG400166 | PG-A | 2015-01-16 | 2023-05-05 | MATURED | AUTO-I | PB |   |
| PG400173 | PG-A | 2015-01-16 | 2022-04-23 | MATURED | AUTO-I | LH |   |
| PG400175 | PG-A | 2015-01-16 | 2023-05-17 | MATURED | PERS | CO |   |
| PG400182 | PG-A | 2015-01-16 | 2022-01-15 | MATURED | AUTO-D | LH | LH |
| PG400188 | PG-A | 2015-01-16 | 2023-04-18 | MATURED | AUTO-I | CO | CO |
| PG400190 | PG-A | 2015-01-17 | 2022-04-06 | MATURED | PERS | CO |   |
| PG400192 | PG-A | 2015-01-17 | 2022-11-23 | MATURED | RV/BOAT | LH |   |
| PG400199 | PG-A | 2015-01-17 | 2022-02-09 | PAIDOFF | AUTO-D | RT |   |
| PG400202 | PG-A | 2015-01-17 | 2022-04-06 | MATURED | PERS | NC | TW |
| PG400207 | PG-A | 2015-01-17 | 2022-09-14 | MATURED | PERS | PB |   |
| PG400213 | PG-A | 2015-01-18 | 2023-03-18 | MATURED | PERS | EG |   |
| PG400217 | PG-A | 2015-01-18 | 2023-01-02 | MATURED | PERS | FI |   |
| PG400222 | PG-A | 2015-01-18 | 2022-09-09 | MATURED | AUTO-I | PB | HC |
| PG400225 | PG-A | 2015-01-18 | 2022-03-17 | MATURED | AUTO-I | RT |   |
| PG400226 | PG-A | 2015-01-18 | 2023-07-30 | MATURED | AUTO-D | EG |   |
| PG400233 | PG-A | 2015-01-19 | 2022-07-21 | MATURED | AUTO-D | LH |   |

… (44,636 more rows in the original file)
