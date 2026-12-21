# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Bluestem\_Plan\_Health\_Report\_2025.pdf

[Open the file](inputs/Bluestem_Plan_Health_Report_2025.pdf) · PDF, 123 KB

```
--- page 1 of 4 ---
Bluestem Benefit Administrators  |  BBA-4471-25
Page 1
Cook County Airport Service Workers Health
Trust
Plan Health Report, plan year 2025
Prepared by Bluestem Benefit Administrators for the Board of Trustees. Report BBA-4471-25, issued May
12, 2026. Account manager: Soo-ah Powell.
At a glance
Measure
2025
Adults covered at any time in the year
8,746
Average adults covered per month
7,305
Medical claims, allowed
$16,007,926
Diabetes and blood pressure drugs, allowed
$2,117,388
Cost per adult per month
$206.77
Figures cover employees and covered spouses. Spouses are counted under the employee's job group.
Cost differs by job group: the highest is office and supervisors at $267.26 per adult per month and the
lowest is cabin cleaning at $162.83.

--- page 2 of 4 ---
Bluestem Benefit Administrators  |  BBA-4471-25
Page 2
Cost by type of care
Type of care
Allowed
Share of medical
Digestive
$3,640,889
22.7%
Respiratory
$1,659,531
10.4%
Musculoskeletal
$1,475,905
9.2%
Maternity
$1,359,597
8.5%
Preventive
$974,224
6.1%
Heart and circulation
$926,254
5.8%
Cancer
$921,263
5.8%
Diabetes
$701,342
4.4%
Mental health
$181,601
1.1%
All other
$4,167,320
26.0%
Digestive, respiratory and back, joint and muscle care are the three largest named types. Back, joint and
muscle claims stand out by job group. Ramp and baggage ran at $36.35 per adult per month, against
$9.19 for all other groups together.

--- page 3 of 4 ---
Bluestem Benefit Administrators  |  BBA-4471-25
Page 3
How common long-term conditions are
Job group
Average adults
Diabetes
High blood pressure
Cost per adult per month
Office and supervisors
644
14.9%
20.6%
$267.26
Catering kitchen
1,633
12.3%
19.6%
$222.42
Equipment maintenance
344
7.7%
18.9%
$209.36
Catering drivers
555
7.0%
20.6%
$181.38
Ramp and baggage
2,056
6.0%
11.1%
$214.36
Passenger assistance
796
5.1%
10.4%
$193.15
Cabin cleaning
1,276
4.9%
7.1%
$162.83
Office and supervisory staff have the highest share of adults with diabetes. Cabin cleaning has the lowest
share for both conditions and the lowest cost, and we see no need for a program there at present.
Staying on medication
We measure the share of days on which members had their diabetes or blood pressure medicine on hand.
2025
Jan to Mar
Apr to Jun
Jul to Sep
Oct to Dec
All groups
92.0%
86.6%
87.5%
89.0%
Job group
Days with medicine on hand, 2025
Catering kitchen
86.8%
Passenger assistance
87.4%
Cabin cleaning
87.6%
Ramp and baggage
88.8%
Equipment maintenance
90.7%
Catering drivers
90.7%
Office and supervisors
91.4%
Use slipped after the first quarter. Catering kitchen members did least well. In our experience members
lose the habit as the year goes on, and reminder and coaching calls bring it back.

--- page 4 of 4 ---
Bluestem Benefit Administrators  |  BBA-4471-25
Page 4
HRA accounts
2025
Amount
Balances carried in, January 1
$3,438,885
New credits
$4,595,401
Paid for medical care
$2,939,737
Paid for diabetes and blood pressure drugs
$420,346
Forfeited after coverage ended
$892,062
Balances at December 31
$3,782,141
Accounts as a whole are well funded. The year-end balance was larger than the balance carried in.
What we recommend for 2027
1. Back care on the ramp. An on-site back care program for ramp and baggage crews, the group with the
highest back, joint and muscle cost.
2. Diabetes coaching app for office and supervisory staff, the group with the highest share of adults
with diabetes.
3. Medication reminder and coaching calls, starting with the catering kitchen.
Prices for all three are in the Trust rate sheet for 2027.
Notes on method
Costs are allowed amounts for services from January 1 to December 31, 2025, paid through April 30, 2026. A member is
counted as having a condition when its diagnosis code (diabetes E11, high blood pressure I10) appears on any claim line in the
year. Percentages use all adults covered at any time in the year. Medicine on hand is worked out from fill dates and days
supplied for members with two or more fills. Drug costs other than diabetes and blood pressure are reported separately and are
not included here. Forfeited amounts include accounts of people whose coverage ended late in 2024.
```

## Data\_Notes\_and\_Terms\_of\_Use.docx

[Open the file](inputs/Data_Notes_and_Terms_of_Use.docx) · Word document, 38 KB

#### Data notes and terms of use

Extract BBA-X-0926. Prepared by Bluestem Benefit Administrators for the wellness office of Prairie Gate Aviation Services, at the request of the Trust. Data pulled August 31, 2026.

##### What is in the extract

| **File**                                  | **What each row is**                                          | **Period**                                                                        |
|-------------------------------------------|---------------------------------------------------------------|-----------------------------------------------------------------------------------|
| eligibility_20260831.csv                  | One covered adult                                             | Anyone covered at any time from January 1, 2025 to August 31, 2026                |
| medical_claims_2025-01_2026-06.xlsx       | One medical claim                                             | Service dates January 1, 2025 to June 30, 2026, paid through August 31, 2026      |
| rx_fills_diabetes_bp_2025-01_2026-06.xlsx | One prescription fill, diabetes and blood pressure drugs only | Fill dates January 1, 2025 to June 30, 2026                                       |
| hra_account_ledger_2025-2026.xlsx         | One posting to an employee's HRA                              | January 1, 2025 to August 31, 2026. Claims after June 30, 2026 are not posted yet |
| screening_2026.csv                        | One person at one screening visit, employees only             | April 13 to May 22, 2026                                                          |

##### Fields

| **Field**                   | **Meaning**                                                                                                                                                                    |
|-----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| member_id                   | Number made for this extract. It is the same in every file. It is not the number on the member's card                                                                          |
| subscriber_id, account      | The member_id of the employee whose coverage and HRA the person is under                                                                                                       |
| rel                         | EE employee, SP spouse. Children are left out of every file                                                                                                                    |
| job_group                   | RMP ramp and baggage, CAB cabin cleaning, KIT catering kitchen, DRV catering drivers, PAX passenger assistance, GSE equipment maintenance, ADM office and supervisors          |
| shift                       | D day, E evening, N night                                                                                                                                                      |
| pay_band                    | 1 under \$20 an hour, 2 \$20 to \$28, 3 over \$28                                                                                                                              |
| pref_lang                   | Language the employee asked for at hire: EN English, ES Spanish, PL Polish, TL Tagalog, AR Arabic, AM Amharic, OT other                                                        |
| cov_end                     | Last day of coverage. Blank means covered on August 31, 2026                                                                                                                   |
| setting                     | OV office visit, TH telehealth, PREV preventive, LAB laboratory, IMG imaging, PT physical therapy, BH counseling, ER emergency room, OP outpatient hospital, IP inpatient stay |
| dx1                         | First diagnosis code on the claim (ICD-10-CM)                                                                                                                                  |
| allowed                     | Price under the plan's contracts                                                                                                                                               |
| hra_paid, member_paid       | Part of the allowed amount paid from the HRA and part owed by the member. The plan paid the rest                                                                               |
| Ledger type                 | OPEN balance carried in, CREDIT yearly credit, MED and RX claims paid (one total per month, posted at month end), FORFEIT balance returned to the Trust                        |
| a1c, sbp, dbp, bmi          | Screening results from a fingerstick, a single seated blood pressure reading, and measured height and weight                                                                   |
| told_diabetes, told_high_bp | The employee's answer to "Has a doctor ever told you that you have this?"                                                                                                      |
| race_eth                    | The employee's own answer, optional                                                                                                                                            |

##### Things to know

- A reversed claim appears as extra lines with the same claim number, one positive and one negative.

- A few people were screened twice. Both visits are in the file.

- Claims for injuries at work are paid by the Company's workers' compensation carrier. They are not in this extract.

- When an employee is rehired after coverage has ended, a new member_id is made.

##### Terms of use

1.  The extract is a limited data set under 45 CFR 164.514(e). It may be used only to plan and run the Trust's wellness programs.

2.  The user will not try to find out who any person is, and will not contact anyone using the data.

3.  Nothing given to the Trustees, the Company or any other reader may show a count of 1 to 10 people, or figures that let a reader work one out. This applies to tables, charts, text and workbooks.

4.  Rows about single people stay in the wellness office. Member numbers may be sent only to the Trust's Privacy Officer, Sharon Hollis, by the Trust's secure folder. Bluestem holds the key that links member numbers to names.

5.  Nothing in the extract may be used in a decision about anyone's job.

## Plan\_and\_HRA\_Rules.pdf

[Open the file](inputs/Plan_and_HRA_Rules.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Cook County Airport Service Workers Health Trust  |  PD-2025-03
Page 1
Cook County Airport Service Workers Health Trust
How the plan and the HRA work, plan years 2025, 2026 and 2027
Extract from the Plan Document, restated January 1, 2025, for use by vendors and Trust partners.
Document PD-2025-03. The amounts below apply to all three plan years.
1. Who is covered
Employees of Prairie Gate Aviation Services join the plan on the first of the month after 60 days of work.
Coverage ends on the last day of the month in which work ends. Employees may cover a spouse and
children.
2. The Health Reimbursement Account (HRA)
The Trust puts a credit into each employee's HRA on January 1. The HRA pays the member's share of
medical and prescription costs automatically, starting with the first claim, until the balance is gone. A claim
paid from the HRA counts toward the deductible.
Employee only
Employee with spouse
HRA credit, January 1
$750
$1,250
Highest balance after the January credit
$1,500
$2,500
Deductible (one amount for the household)
$2,000
$3,500
Out-of-pocket limit
$4,500
$9,000
•  Unused money carries into the next year, up to the highest balance shown.
•  An employee who joins during the year gets a credit for the months left in that year.
•  When coverage ends, claims can be sent in for 90 days. After that the balance goes back to the Trust.
•  The HRA has no cash value. The plan does not offer a health savings account.
3. What members pay
•  Preventive care is paid in full by the plan with no charge to the HRA. This covers the yearly physical
and routine cancer screening.
•  All other care goes to the deductible first. This includes office visits, lab tests, imaging, therapy and
prescription drugs. The HRA pays while it has money. After that the member pays the full allowed
amount until the deductible is met.
•  After the deductible the plan pays 80% and the member's share is 20%, up to the out-of-pocket limit.
•  Prescription drugs have no separate copay. Up to 90 days of a generic drug can be ordered by mail.
•  Drugs for weight loss are not covered. Semaglutide is covered only for type 2 diabetes.

--- page 2 of 2 ---
Cook County Airport Service Workers Health Trust  |  PD-2025-03
Page 2
4. Extra HRA credits
The Trust may add credits to an HRA from the Wellness Fund. A credit may be posted on any date. The
Trustees may limit a credit to prescription drugs. A limited credit is used before other HRA money for the
drugs it covers.
5. Total cost of coverage, 2027
Coverage
Per month (employer and employee shares together)
Employee only
$611.40
Employee with spouse
$1,271.70
6. Changes to the plan
Only the Trustees can change benefits. A change adopted by October 31 can take effect the next January
1. The cost of a benefit change falls on the plan's claims account, not on the Wellness Fund.
```

## Screening\_Closeout\_Memo\_2026.docx

[Open the file](inputs/Screening_Closeout_Memo_2026.docx) · Word document, 37 KB

#### 2026 health screening: close-out memo

To: Marisol Vasquez, Fund Administrator, Cook County Airport Service Workers Health Trust  
From: Aaron Graham, Program Manager, Northbranch Onsite Health  
Date: June 19, 2026  
Job: NOH-26-0418

We have finished the 2026 screening of Prairie Gate employees. We saw 2,034 people over 2,043 visits between April 13 and May 22. Each visit took about 20 minutes and covered blood pressure, a fingerstick A1c and cholesterol, height and weight, and a short set of questions.

##### Where and when

| **Site**                  | **Visits** | **Hours**               |
|---------------------------|------------|-------------------------|
| Kitchen Bldg 4 cafeteria  | 665        | 05:30 to 17:00, 12 days |
| ORD T2 lower breakroom    | 596        | 07:00 to 15:00, 14 days |
| ORD T5 crew room          | 476        | 07:00 to 15:00, 9 days  |
| MDW Concourse B breakroom | 229        | 07:00 to 15:00, 6 days  |
| Touhy Ave office          | 77         | 08:00 to 14:00, 3 days  |

Employees came on their own time or on a break. Some night staff came in before or after work.

##### How results were given

Each person got a printed card with their blood pressure on the day. Full results went to the member portal within 10 business days. An email told people when results were ready. The card, the email and the portal page were in English. The 2026 work order did not include phone calls or follow-up after the visit, and we made none.

Portal accounts in use among people screened, as of June 12:

| **Job group**          | **Portal account in use** |
|------------------------|---------------------------|
| Office and supervisors | 86%                       |
| Equipment maintenance  | 52%                       |
| Catering drivers       | 44%                       |
| Passenger assistance   | 41%                       |
| Ramp and baggage       | 38%                       |
| Catering kitchen       | 29%                       |
| Cabin cleaning         | 11%                       |

##### Supplies and equipment

One A1c analyzer at Terminal 5 failed its morning check on April 28 and was swapped before anyone was tested. All analyzers passed their checks on every other day. No results were withdrawn.

The result file went to Bluestem on June 17. Thank you for the rooms and the coffee. Our 2027 prices are in the Trust's rate sheet.

Aaron Graham

## Side\_Letter\_14\_Release\_Time\_2027.pdf

[Open the file](inputs/Side_Letter_14_Release_Time_2027.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Side Letter 14  |  Prairie Gate Aviation Services and Local 614
Page 1
Side Letter 14: Paid release time for wellness activities
Between Prairie Gate Aviation Services ("the Company") and Airport Service Employees Local 614 ("the
Union"). Signed June 23, 2026. In force January 1 to December 31, 2027.
1. Release time
An employee who takes part in a wellness activity approved by the Trust may be released from work with
pay for up to 60 minutes in any week. Release is taken during the employee's own shift and at the
employee's own work site.
2. Yearly limit
The Company will pay for up to 1,500 hours of release in calendar year 2027, across all job groups and all
wellness activities. Hours are counted per employee. Hours beyond the limit are unpaid.
3. Peak periods
No release is given during these periods:
Peak period
First day
Last day
Winter holidays 2026-27
Monday, November 23, 2026
Sunday, January 3, 2027
Summer 2027
Monday, June 14, 2027
Sunday, August 22, 2027
Winter holidays 2027-28
Monday, November 22, 2027
Sunday, January 2, 2028
An employee may still take part in a wellness activity on their own time in a peak period.
4. Shifts and limits by job group
Job group
Day (D)
Evening (E)
Night (N)
Most released at once
Ramp and baggage
05:00-13:30
13:30-22:00
22:00-06:30
12
Cabin cleaning
06:00-14:30
14:30-23:00
22:00-06:30
15
Catering kitchen
05:00-13:30
13:30-22:00
none
18
Catering drivers
04:00-12:30
12:30-21:00
21:00-05:30
6
Passenger assistance
05:00-13:30
13:30-22:00
22:00-06:30
10
Equipment maintenance
06:00-14:30
14:30-23:00
22:00-06:30
4
Office and supervisors
08:00-16:30
12:00-20:30
22:00-06:30
15
Night cabin crews can be released only between 01:30 and 03:30, after the last bank of arrivals is cleaned.
5. Health information
No supervisor may ask why an employee was released or see any result. Attendance is reported to the
Company as hours by job group only.

--- page 2 of 2 ---
Side Letter 14  |  Prairie Gate Aviation Services and Local 614
Page 2
6. Contacts
Catering kitchen rooms and rosters: Jamal Owens, General Manager, Catering,
jowens@prairiegateaviation.com. All other scheduling: Kai Alvarado, Labor Relations,
kalvarado@prairiegateaviation.com.
For the Company: Kai Alvarado, Director of Labor Relations, June 23, 2026
For the Union: Pedro Lockhart, President, Local 614, June 23, 2026
```

## Wellness\_Fund\_Rules\_and\_Rates\_2027.xlsx

[Open the file](inputs/Wellness_Fund_Rules_and_Rates_2027.xlsx) · Excel workbook, 8 KB

**Sheet: Fund rules**

| Wellness Fund rules, 2027 |   |
|---|---|
| Adopted by the Trustees August 4, 2026. Resolution 26-17. |   |
| No. | Rule |
| 1 | The Fund has \$215,000 for calendar year 2027. This covers vendors, supplies, HRA credits and any other reward. |
| 2 | The Trustees will approve no more than three programs for 2027. |
| 3 | Programs are for employees covered by the plan. Spouses may join if it adds no cost to the Fund. |
| 4 | Credits from the Fund to one employee's HRA may not add up to more than \$600 in a calendar year. This counts every program and reward. |
| 5 | Rewards may be HRA credits or gift cards. Gift cards are handled through the Company's payroll office. |
| 6 | The Fund may not pay for a change in plan benefits. |
| 7 | Money not spent by December 31, 2027 goes back to the plan's claims account. |
| 8 | A program approved October 6, 2026 may start any time from January 1, 2027. Contracts need 45 days from approval. |

**Sheet: Vendor rates**

| Vendor rates, 2027 |   |   |   |   |
|---|---|---|---|---|
| Prices quoted to the Trust and held through December 31, 2027. |   |   |   |   |
| Vendor | Service | Unit | Price | Terms |
| Northbranch Onsite Health | Screening at a work site: blood pressure, A1c, cholesterol, height and weight | Person screened | 54 | Add 25% for visits between 20:00 and 06:00. At least 40 people per session. One crew can see up to 60 people in a session. |
| Northbranch Onsite Health | Set-up for a screening session | Session | 780 | Includes one interpreter. Results cards in English, Spanish, Polish or Tagalog. |
| Northbranch Onsite Health | Nurse navigator: calls people about results, books visits, checks that they went | Hour | 74 | English, Spanish and Polish. Phone interpreter for other languages included. Average 2.2 hours per person across past clients. |
| Lincoln Square Pharmacy Group | Pharmacist review of medicines and costs, with contact to the prescriber | Session, 30 minutes | 62 | By phone or on site. Interpreter included. |
| Stride Lake Prevention | Diabetes prevention lifestyle change program, 12 months, recognized by the CDC | Person enrolled | 495 | Groups of 10 to 18. One-hour sessions on site, with online or make-up sessions at no extra charge. Coaches speak English, Spanish and Tagalog. People must meet the CDC's rules for joining. |
| ErgoMotion Chicago | On-site back care program for ramp and baggage crews | Year | 88000 | Two trainers, three days a week, both airports. |
| Bluestem Benefit Administrators | Diabetes coaching app | Person per month | 41 | Minimum 12 months. |
| Bluestem Benefit Administrators | Medication reminder and coaching calls | Person per month | 38 | One call a month plus texts. |
| Bluestem Benefit Administrators | Posting an HRA credit | Credit | 4 | Can be set to post by date or when Bluestem's system shows a set condition, such as an account reaching zero. |
| Harlem Avenue Language Services | Written translation | Word | 0.22 | Minimum \$90 per document per language. |

**Sheet: Wellness office**

| Wellness office time, 2027 |   |   |   |
|---|---|---|---|
| Prairie Gate Aviation Services. Hours free for new programs after standing work. Not charged to the Fund. |   |   |   |
| Role | Languages | Hours free in 2027 | Notes |
| Wellness coordinator | English | 260 | Runs programs and reports to the Trust |
| Wellness specialist, O'Hare | English, Spanish | 380 | Has a badge for secure areas at both airports |
| Wellness specialist, Midway and kitchen | English, Tagalog | 310 | Not trained as a lifestyle coach |

## eligibility\_20260831.csv

[Open the file](inputs/eligibility_20260831.csv) · CSV table, 587 KB

| member\_id | subscriber\_id | rel | birth\_year | sex | job\_group | shift | base | pay\_band | pref\_lang | hire\_date | cov\_start | cov\_end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 200064 | 200064 | EE | 1996 | M | RMP | D | MDW | 2 | EN | 2025-12-04 | 2026-03-01 |   |
| 200548 | 200548 | EE | 1986 | F | CAB | N | ORD | 1 | ES | 2026-03-28 | 2026-06-01 |   |
| 920207 | 200548 | SP | 1991 | M | CAB |   |   |   |   |   | 2026-06-01 |   |
| 200647 | 200647 | EE | 1995 | M | RMP | N | ORD | 1 | EN | 2023-11-26 | 2024-02-01 |   |
| 200834 | 200834 | EE | 1996 | F | CAB | N | ORD | 1 | EN | 2018-05-07 | 2019-01-01 |   |
| 200837 | 200837 | EE | 1995 | F | CAB | E | MDW | 1 | PL | 2024-02-25 | 2024-05-01 |   |
| 200920 | 200920 | EE | 1986 | M | RMP | N | ORD | 2 | ES | 2021-02-16 | 2021-05-01 | 2025-08-31 |
| 200946 | 200946 | EE | 1975 | M | RMP | D | ORD | 2 | ES | 2022-08-30 | 2022-11-01 |   |
| 201097 | 201097 | EE | 1984 | F | PAX | D | ORD | 1 | AM | 2014-04-09 | 2019-01-01 | 2025-09-30 |
| 201330 | 201330 | EE | 1971 | M | KIT | E | ORD | 2 | TL | 2015-06-22 | 2019-01-01 |   |
| 201363 | 201363 | EE | 1991 | F | CAB | N | ORD | 1 | AR | 2024-02-01 | 2024-04-01 | 2025-08-31 |
| 201505 | 201505 | EE | 1994 | M | RMP | E | ORD | 2 | EN | 2022-02-15 | 2022-05-01 |   |
| 467190 | 201505 | SP | 1992 | F | RMP |   |   |   |   |   | 2022-05-01 |   |
| 201701 | 201701 | EE | 1986 | F | RMP | D | ORD | 2 | EN | 2023-04-03 | 2023-07-01 |   |
| 201711 | 201711 | EE | 1983 | M | RMP | E | ORD | 2 | EN | 2024-09-22 | 2024-12-01 |   |
| 201859 | 201859 | EE | 1997 | M | RMP | D | ORD | 1 | EN | 2023-09-14 | 2023-12-01 | 2026-01-31 |
| 201981 | 201981 | EE | 1992 | F | CAB | N | MDW | 1 | AR | 2021-10-10 | 2022-01-01 |   |
| 202312 | 202312 | EE | 1981 | F | KIT | D | ORD | 1 | TL | 2021-12-09 | 2022-03-01 | 2026-05-31 |
| 202357 | 202357 | EE | 1988 | M | CAB | D | ORD | 1 | ES | 2025-05-16 | 2025-08-01 |   |
| 202403 | 202403 | EE | 1969 | M | KIT | D | ORD | 1 | ES | 2020-01-29 | 2020-04-01 |   |
| 202426 | 202426 | EE | 1986 | F | ADM | D | MDW | 2 | EN | 2026-05-31 | 2026-08-01 |   |
| 202515 | 202515 | EE | 1966 | F | CAB | N | ORD | 1 | ES | 2022-08-25 | 2022-11-01 |   |
| 202596 | 202596 | EE | 1970 | F | ADM | N | ORD | 3 | EN | 2017-04-24 | 2019-01-01 |   |
| 202608 | 202608 | EE | 1978 | F | KIT | D | ORD | 1 | EN | 2023-04-14 | 2023-07-01 |   |
| 305762 | 202608 | SP | 1979 | M | KIT |   |   |   |   |   | 2023-07-01 |   |
| 202644 | 202644 | EE | 1994 | F | PAX | N | ORD | 2 | EN | 2023-01-19 | 2023-04-01 |   |
| 202675 | 202675 | EE | 1986 | M | RMP | N | ORD | 1 | EN | 2025-10-21 | 2026-01-01 | 2026-04-30 |
| 202690 | 202690 | EE | 1987 | M | KIT | E | ORD | 1 | TL | 2016-06-19 | 2019-01-01 |   |
| 202741 | 202741 | EE | 1984 | M | ADM | D | ORD | 3 | EN | 2024-09-18 | 2024-12-01 | 2025-03-31 |
| 202769 | 202769 | EE | 1972 | M | RMP | D | ORD | 2 | ES | 2023-12-23 | 2024-03-01 | 2025-10-31 |
| 540098 | 202769 | SP | 1977 | F | RMP |   |   |   |   |   | 2024-03-01 | 2025-10-31 |
| 202824 | 202824 | EE | 1990 | M | RMP | N | ORD | 2 | EN | 2025-05-31 | 2025-08-01 |   |
| 203037 | 203037 | EE | 1982 | F | KIT | E | ORD | 1 | ES | 2023-09-22 | 2023-12-01 |   |
| 203106 | 203106 | EE | 1992 | F | PAX | D | ORD | 2 | EN | 2026-01-16 | 2026-04-01 | 2026-05-31 |
| 203123 | 203123 | EE | 1978 | F | KIT | E | ORD | 1 | EN | 2021-11-04 | 2022-02-01 | 2025-02-28 |
| 267211 | 203123 | SP | 1972 | M | KIT |   |   |   |   |   | 2022-02-01 | 2025-02-28 |
| 203159 | 203159 | EE | 1994 | M | PAX | E | ORD | 1 | EN | 2024-03-29 | 2024-06-01 |   |
| 203175 | 203175 | EE | 1991 | M | PAX | D | MDW | 1 | AM | 2023-06-14 | 2023-09-01 | 2025-12-31 |
| 203208 | 203208 | EE | 1983 | M | DRV | D | ORD | 2 | EN | 2018-08-26 | 2019-01-01 |   |
| 203259 | 203259 | EE | 2000 | F | CAB | N | ORD | 3 | PL | 2024-02-23 | 2024-05-01 | 2025-03-31 |
| 203333 | 203333 | EE | 1988 | M | RMP | E | MDW | 1 | EN | 2021-09-10 | 2021-12-01 |   |
| 203354 | 203354 | EE | 1985 | F | CAB | N | MDW | 1 | ES | 2024-04-27 | 2024-07-01 | 2025-05-31 |
| 203405 | 203405 | EE | 1967 | F | CAB | N | ORD | 2 | EN | 2025-04-15 | 2025-07-01 | 2025-07-31 |
| 203530 | 203530 | EE | 1989 | F | CAB | N | MDW | 1 | EN | 2025-06-04 | 2025-09-01 |   |
| 203546 | 203546 | EE | 1986 | F | PAX | N | MDW | 1 | EN | 2015-07-26 | 2019-01-01 | 2025-10-31 |
| 203652 | 203652 | EE | 1989 | M | RMP | E | ORD | 2 | ES | 2020-12-17 | 2021-03-01 |   |
| 203763 | 203763 | EE | 1991 | M | RMP | E | ORD | 2 | EN | 2025-11-27 | 2026-02-01 |   |
| 203825 | 203825 | EE | 1983 | M | RMP | E | ORD | 2 | EN | 2021-01-05 | 2021-04-01 |   |
| 203916 | 203916 | EE | 1985 | F | RMP | E | ORD | 1 | EN | 2025-05-01 | 2025-07-01 | 2026-06-30 |
| 345679 | 203916 | SP | 1988 | M | RMP |   |   |   |   |   | 2025-07-01 | 2026-06-30 |
| 204045 | 204045 | EE | 1968 | F | PAX | D | MDW | 1 | AR | 2020-01-29 | 2020-04-01 |   |
| 204318 | 204318 | EE | 1974 | M | RMP | D | MDW | 2 | EN | 2024-06-08 | 2024-09-01 |   |
| 204414 | 204414 | EE | 1975 | M | KIT | E | ORD | 1 | TL | 2023-05-30 | 2023-08-01 | 2025-03-31 |
| 204457 | 204457 | EE | 1980 | F | KIT | D | ORD | 2 | OT | 2014-11-27 | 2019-01-01 |   |
| 526798 | 204457 | SP | 1984 | M | KIT |   |   |   |   |   | 2019-01-01 |   |
| 204458 | 204458 | EE | 1982 | M | RMP | N | ORD | 1 | ES | 2018-10-14 | 2019-01-01 | 2026-08-31 |
| 204589 | 204589 | EE | 1976 | M | ADM | D | ORD | 2 | EN | 2013-06-15 | 2019-01-01 |   |
| 679215 | 204589 | SP | 1982 | F | ADM |   |   |   |   |   | 2019-01-01 |   |
| 204961 | 204961 | EE | 1983 | M | KIT | E | ORD | 1 | PL | 2020-05-30 | 2020-08-01 |   |

… (9,749 more rows in the original file)

## hra\_account\_ledger\_2025-2026.xlsx

[Open the file](inputs/hra_account_ledger_2025-2026.xlsx) · Excel workbook, 1,005 KB

**Sheet: ledger**

| account | post\_date | type | amount |
|---|---|---|---|
| 200064 | 2026-03-01 | CREDIT | 625 |
| 200064 | 2026-03-31 | RX | -64.11 |
| 200064 | 2026-03-31 | MED | -227.12 |
| 200064 | 2026-04-30 | MED | -158.73 |
| 200064 | 2026-06-30 | RX | -50.9 |
| 200064 | 2026-06-30 | MED | -124.14 |
| 200548 | 2026-06-01 | CREDIT | 729.17 |
| 200647 | 2025-01-01 | OPEN | 687.5 |
| 200647 | 2025-01-01 | CREDIT | 750 |
| 200647 | 2026-01-01 | CREDIT | 62.5 |
| 200834 | 2025-01-01 | OPEN | 1353.08 |
| 200834 | 2025-01-01 | CREDIT | 146.92 |
| 200837 | 2025-01-01 | OPEN | 500 |
| 200837 | 2025-01-01 | CREDIT | 750 |
| 200837 | 2026-01-01 | CREDIT | 250 |
| 200920 | 2025-01-01 | OPEN | 1500 |
| 200920 | 2025-01-31 | MED | -1384.91 |
| 200920 | 2025-11-29 | FORFEIT | -115.09 |
| 200946 | 2025-01-01 | OPEN | 0 |
| 200946 | 2025-01-01 | CREDIT | 750 |
| 200946 | 2025-06-30 | MED | -750 |
| 200946 | 2026-01-01 | CREDIT | 750 |
| 200946 | 2026-01-31 | MED | -146.05 |
| 200946 | 2026-03-31 | MED | -163.83 |
| 201097 | 2025-01-01 | OPEN | 750 |
| 201097 | 2025-01-01 | CREDIT | 750 |
| 201097 | 2025-12-29 | FORFEIT | -1500 |
| 201330 | 2025-01-01 | OPEN | 1011.77 |
| 201330 | 2025-01-01 | CREDIT | 488.23 |
| 201330 | 2025-03-31 | MED | -68.59 |
| 201330 | 2025-08-31 | MED | -366.59 |
| 201330 | 2026-01-01 | CREDIT | 435.18 |
| 201330 | 2026-01-31 | MED | -169.77 |
| 201363 | 2025-01-01 | OPEN | 411.94 |
| 201363 | 2025-01-01 | CREDIT | 750 |
| 201363 | 2025-02-28 | MED | -963.16 |
| 201363 | 2025-03-31 | MED | -111.29 |
| 201363 | 2025-11-29 | FORFEIT | -87.49 |
| 201505 | 2025-01-01 | OPEN | 0 |
| 201505 | 2025-01-01 | CREDIT | 1250 |
| 201505 | 2025-01-31 | MED | -377.23 |
| 201505 | 2025-02-28 | MED | -247.9 |
| 201505 | 2025-03-31 | MED | -219.59 |
| 201505 | 2025-04-30 | MED | -83.34 |
| 201505 | 2025-07-31 | MED | -321.94 |
| 201505 | 2026-01-01 | CREDIT | 1250 |
| 201505 | 2026-03-31 | MED | -143.19 |
| 201505 | 2026-04-30 | MED | -163.09 |
| 201505 | 2026-05-31 | MED | -943.72 |
| 201701 | 2025-01-01 | OPEN | 999.22 |
| 201701 | 2025-01-01 | CREDIT | 500.78 |
| 201711 | 2025-01-01 | OPEN | 62.5 |
| 201711 | 2025-01-01 | CREDIT | 750 |
| 201711 | 2026-01-01 | CREDIT | 687.5 |
| 201711 | 2026-01-31 | MED | -226.44 |
| 201711 | 2026-02-28 | MED | -281.21 |
| 201711 | 2026-03-31 | MED | -391.71 |
| 201711 | 2026-04-30 | MED | -136.25 |
| 201859 | 2025-01-01 | OPEN | 812.5 |

… (47,475 more rows in the original file)

## medical\_claims\_2025-01\_2026-06.xlsx

[Open the file](inputs/medical_claims_2025-01_2026-06.xlsx) · Excel workbook, 1.3 MB

**Sheet: medical**

| claim\_no | member\_id | svc\_date | setting | dx1 | allowed | hra\_paid | member\_paid |
|---|---|---|---|---|---|---|---|
| 26000000 | 206329 | 2025-01-01 | LAB | E11.9 | 81.47 | 81.47 | 0 |
| 26000008 | 220476 | 2025-01-01 | OV | I10 | 129.71 | 129.71 | 0 |
| 26000016 | 245840 | 2025-01-01 | OV | K52.9 | 150.33 | 150.33 | 0 |
| 26000024 | 246712 | 2025-01-01 | PT | M75.41 | 103.26 | 103.26 | 0 |
| 26000032 | 266856 | 2025-01-01 | OV | R10.9 | 133.22 | 133.22 | 0 |
| 26000035 | 276497 | 2025-01-01 | PT | M54.50 | 77.78 | 77.78 | 0 |
| 26000043 | 284692 | 2025-01-01 | PREV | Z00.00 | 239.57 | 0 | 0 |
| 26000051 | 332033 | 2025-01-01 | OV | H10.9 | 136.84 | 136.84 | 0 |
| 26000059 | 361475 | 2025-01-01 | OV | S93.401A | 109.09 | 109.09 | 0 |
| 26000067 | 371137 | 2025-01-01 | PT | M75.41 | 87 | 87 | 0 |
| 26000070 | 377272 | 2025-01-01 | LAB | E11.9 | 56.65 | 56.65 | 0 |
| 26000078 | 377272 | 2025-01-01 | IMG | M77.11 | 696.46 | 693.35 | 3.11 |
| 26000086 | 390571 | 2025-01-01 | OV | J30.9 | 157.37 | 157.37 | 0 |
| 26000094 | 390854 | 2025-01-01 | TH | R51.9 | 63.67 | 63.67 | 0 |
| 26000102 | 398870 | 2025-01-01 | BH | F43.23 | 121.29 | 121.29 | 0 |
| 26000105 | 400851 | 2025-01-01 | IP | A41.9 | 12038.4 | 1500 | 2507.67 |
| 26000113 | 409365 | 2025-01-01 | TH | K21.9 | 73.64 | 73.64 | 0 |
| 26000121 | 431175 | 2025-01-01 | BH | F32.1 | 136.74 | 136.74 | 0 |
| 26000129 | 438739 | 2025-01-01 | OV | I10 | 153.69 | 153.69 | 0 |
| 26000137 | 450165 | 2025-01-01 | OP | J34.2 | 3098.81 | 1500 | 719.76 |
| 26000140 | 452912 | 2025-01-01 | OV | I10 | 177.64 | 177.64 | 0 |
| 26000148 | 500699 | 2025-01-01 | PT | M25.511 | 113.16 | 113.16 | 0 |
| 26000156 | 504115 | 2025-01-01 | OV | M25.561 | 130.4 | 130.4 | 0 |
| 26000164 | 512226 | 2025-01-01 | TH | L30.9 | 73.75 | 73.75 | 0 |
| 26000172 | 528411 | 2025-01-01 | LAB | E11.9 | 40.79 | 40.79 | 0 |
| 26000175 | 542738 | 2025-01-01 | OV | J06.9 | 175.6 | 175.6 | 0 |
| 26000183 | 546876 | 2025-01-01 | PREV | Z00.00 | 212.37 | 0 | 0 |
| 26000191 | 553786 | 2025-01-01 | LAB | E11.9 | 45.67 | 45.67 | 0 |
| 26000199 | 558228 | 2025-01-01 | OV | R05.9 | 119.61 | 119.61 | 0 |
| 26000207 | 558541 | 2025-01-01 | OV | J06.9 | 126.25 | 126.25 | 0 |
| 26000210 | 574779 | 2025-01-01 | LAB | E11.9 | 61.44 | 61.44 | 0 |
| 26000218 | 588983 | 2025-01-01 | LAB | E11.9 | 95.42 | 95.42 | 0 |
| 26000226 | 617964 | 2025-01-01 | PT | M25.561 | 73.43 | 73.43 | 0 |
| 26000234 | 626777 | 2025-01-01 | OV | I10 | 158.41 | 158.41 | 0 |
| 26000242 | 638396 | 2025-01-01 | PT | M25.511 | 92.31 | 92.31 | 0 |
| 26000245 | 653399 | 2025-01-01 | PT | M54.50 | 97.6 | 97.6 | 0 |
| 26000253 | 661598 | 2025-01-01 | PREV | Z00.00 | 210.9 | 0 | 0 |
| 26000261 | 672381 | 2025-01-01 | LAB | E11.9 | 67.43 | 67.43 | 0 |
| 26000269 | 678898 | 2025-01-01 | OV | K21.9 | 118.25 | 118.25 | 0 |
| 26000277 | 694191 | 2025-01-01 | PREV | Z00.00 | 245.93 | 0 | 0 |
| 26000280 | 712290 | 2025-01-01 | PREV | Z00.00 | 244.98 | 0 | 0 |
| 26000288 | 724562 | 2025-01-01 | PREV | Z00.00 | 245.87 | 0 | 0 |
| 26000296 | 726419 | 2025-01-01 | TH | L30.9 | 63.42 | 63.42 | 0 |
| 26000304 | 732971 | 2025-01-01 | OV | I10 | 109.88 | 109.88 | 0 |
| 26000312 | 752581 | 2025-01-01 | BH | F41.1 | 129.96 | 129.96 | 0 |
| 26000315 | 753075 | 2025-01-01 | PREV | Z12.31 | 187.32 | 0 | 0 |
| 26000323 | 779887 | 2025-01-01 | LAB | E11.9 | 61.93 | 61.93 | 0 |
| 26000331 | 796419 | 2025-01-01 | OV | E11.42 | 134.83 | 134.83 | 0 |
| 26000339 | 815786 | 2025-01-01 | PT | M54.50 | 105.33 | 105.33 | 0 |
| 26000347 | 845451 | 2025-01-01 | BH | F32.1 | 133.4 | 133.4 | 0 |
| 26000350 | 862814 | 2025-01-01 | LAB | E11.9 | 56.11 | 56.11 | 0 |
| 26000358 | 879779 | 2025-01-01 | OV | M75.41 | 163.12 | 163.12 | 0 |
| 26000366 | 884612 | 2025-01-01 | PREV | Z12.31 | 191.31 | 0 | 0 |
| 26000374 | 885807 | 2025-01-01 | PT | M54.16 | 103.82 | 103.82 | 0 |
| 26000382 | 891031 | 2025-01-01 | OV | M77.11 | 154.17 | 154.17 | 0 |
| 26000385 | 957612 | 2025-01-01 | LAB | E11.9 | 48.49 | 48.49 | 0 |
| 26000393 | 958507 | 2025-01-01 | OV | K21.9 | 137.79 | 137.79 | 0 |
| 26000401 | 204421 | 2025-01-02 | OV | S93.401A | 178.87 | 178.87 | 0 |
| 26000409 | 204998 | 2025-01-02 | ER | R07.9 | 1829.17 | 1250 | 579.17 |

… (31,579 more rows in the original file)

## rx\_fills\_diabetes\_bp\_2025-01\_2026-06.xlsx

[Open the file](inputs/rx_fills_diabetes_bp_2025-01_2026-06.xlsx) · Excel workbook, 1.4 MB

**Sheet: rx\_fills**

| member\_id | fill\_date | drug | brand\_generic | days\_supply | allowed | hra\_paid | member\_paid |
|---|---|---|---|---|---|---|---|
| 221973 | 2025-01-01 | Losartan | Generic | 30 | 11.06 | 11.06 | 0 |
| 226054 | 2025-01-01 | Hydrochlorothiazide | Generic | 30 | 4.94 | 4.94 | 0 |
| 265679 | 2025-01-01 | Losartan | Generic | 30 | 11.01 | 11.01 | 0 |
| 294285 | 2025-01-01 | Semaglutide inj | Brand | 30 | 904.35 | 750 | 154.35 |
| 296826 | 2025-01-01 | Metformin ER | Generic | 30 | 8.88 | 8.88 | 0 |
| 298561 | 2025-01-01 | Hydrochlorothiazide | Generic | 30 | 4.97 | 4.97 | 0 |
| 298760 | 2025-01-01 | Losartan | Generic | 30 | 11.13 | 11.13 | 0 |
| 302707 | 2025-01-01 | Hydrochlorothiazide | Generic | 30 | 4.99 | 4.99 | 0 |
| 319539 | 2025-01-01 | Lisinopril | Generic | 30 | 5.98 | 5.98 | 0 |
| 319809 | 2025-01-01 | Metformin ER | Generic | 90 | 23.07 | 23.07 | 0 |
| 320897 | 2025-01-01 | Empagliflozin | Brand | 30 | 581.61 | 581.61 | 0 |
| 327060 | 2025-01-01 | Metformin ER | Generic | 30 | 8.9 | 8.9 | 0 |
| 332365 | 2025-01-01 | Lisinopril | Generic | 30 | 6.03 | 6.03 | 0 |
| 341759 | 2025-01-01 | Lisinopril | Generic | 30 | 6.01 | 6.01 | 0 |
| 344172 | 2025-01-01 | Lisinopril | Generic | 30 | 5.93 | 5.93 | 0 |
| 350127 | 2025-01-01 | Losartan | Generic | 30 | 11.14 | 11.14 | 0 |
| 355608 | 2025-01-01 | Losartan | Generic | 30 | 10.91 | 10.91 | 0 |
| 392249 | 2025-01-01 | Losartan | Generic | 30 | 10.95 | 10.95 | 0 |
| 392324 | 2025-01-01 | Glipizide | Generic | 30 | 7.1 | 7.1 | 0 |
| 400644 | 2025-01-01 | Metformin ER | Generic | 30 | 8.87 | 8.87 | 0 |
| 400700 | 2025-01-01 | Amlodipine | Generic | 30 | 5.96 | 5.96 | 0 |
| 404221 | 2025-01-01 | Amlodipine | Generic | 30 | 5.97 | 5.97 | 0 |
| 410690 | 2025-01-01 | Amlodipine | Generic | 30 | 5.99 | 5.99 | 0 |
| 412557 | 2025-01-01 | Semaglutide inj | Brand | 30 | 913.77 | 750 | 163.77 |
| 414411 | 2025-01-01 | Lisinopril | Generic | 30 | 6.08 | 6.08 | 0 |
| 419579 | 2025-01-01 | Sitagliptin | Brand | 30 | 519.88 | 519.88 | 0 |
| 443048 | 2025-01-01 | Losartan | Generic | 30 | 11.15 | 11.15 | 0 |
| 456166 | 2025-01-01 | Metformin ER | Generic | 90 | 23.1 | 23.1 | 0 |
| 462998 | 2025-01-01 | Lisinopril | Generic | 30 | 5.94 | 5.94 | 0 |
| 480774 | 2025-01-01 | Lisinopril | Generic | 30 | 5.95 | 5.95 | 0 |
| 494097 | 2025-01-01 | Semaglutide inj | Brand | 30 | 893.95 | 750 | 143.95 |
| 498699 | 2025-01-01 | Hydrochlorothiazide | Generic | 90 | 12.7 | 12.7 | 0 |
| 515706 | 2025-01-01 | Metformin ER | Generic | 30 | 9.02 | 9.02 | 0 |
| 526902 | 2025-01-01 | Insulin glargine | Brand | 30 | 165.71 | 165.71 | 0 |
| 546632 | 2025-01-01 | Losartan | Generic | 30 | 10.85 | 10.85 | 0 |
| 553257 | 2025-01-01 | Amlodipine | Generic | 30 | 6.09 | 6.09 | 0 |
| 553257 | 2025-01-01 | Hydrochlorothiazide | Generic | 30 | 5.03 | 5.03 | 0 |
| 557145 | 2025-01-01 | Sitagliptin | Brand | 30 | 511.63 | 511.63 | 0 |
| 563904 | 2025-01-01 | Losartan | Generic | 30 | 11.07 | 11.07 | 0 |
| 595705 | 2025-01-01 | Metformin ER | Generic | 90 | 23.27 | 23.27 | 0 |
| 616319 | 2025-01-01 | Hydrochlorothiazide | Generic | 30 | 4.95 | 4.95 | 0 |
| 629646 | 2025-01-01 | Glipizide | Generic | 90 | 18.08 | 18.08 | 0 |
| 629646 | 2025-01-01 | Lisinopril | Generic | 90 | 15.08 | 15.08 | 0 |
| 636373 | 2025-01-01 | Hydrochlorothiazide | Generic | 30 | 5.05 | 5.05 | 0 |
| 638897 | 2025-01-01 | Metformin ER | Generic | 30 | 9.01 | 9.01 | 0 |
| 639185 | 2025-01-01 | Amlodipine | Generic | 30 | 6.02 | 6.02 | 0 |
| 643564 | 2025-01-01 | Amlodipine | Generic | 30 | 6 | 6 | 0 |
| 657307 | 2025-01-01 | Metformin ER | Generic | 30 | 9.1 | 9.1 | 0 |
| 663805 | 2025-01-01 | Sitagliptin | Brand | 30 | 516.76 | 516.76 | 0 |
| 669864 | 2025-01-01 | Losartan | Generic | 30 | 11.15 | 11.15 | 0 |
| 674590 | 2025-01-01 | Amlodipine | Generic | 90 | 15.35 | 15.35 | 0 |
| 687925 | 2025-01-01 | Losartan | Generic | 30 | 11.01 | 11.01 | 0 |
| 688910 | 2025-01-01 | Empagliflozin | Brand | 30 | 577.76 | 577.76 | 0 |
| 691525 | 2025-01-01 | Hydrochlorothiazide | Generic | 30 | 5.05 | 5.05 | 0 |
| 693346 | 2025-01-01 | Lisinopril | Generic | 30 | 5.97 | 5.97 | 0 |
| 713355 | 2025-01-01 | Sitagliptin | Brand | 30 | 512.52 | 512.52 | 0 |
| 729409 | 2025-01-01 | Lisinopril | Generic | 90 | 15.32 | 15.32 | 0 |
| 730792 | 2025-01-01 | Lisinopril | Generic | 90 | 15.41 | 15.41 | 0 |
| 734246 | 2025-01-01 | Semaglutide inj | Brand | 30 | 898.91 | 898.91 | 0 |

… (40,669 more rows in the original file)

## screening\_2026.csv

[Open the file](inputs/screening_2026.csv) · CSV table, 151 KB

| member\_id | screen\_date | site | sbp | dbp | a1c | bmi | total\_chol | tobacco | told\_diabetes | told\_high\_bp | has\_regular\_doctor | race\_eth |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 210028 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 109 | 74 | 5.8 | 28.5 | 236 | N | N | N | N | Hispanic |
| 210260 | 2026-04-13 | ORD T5 crew room | 150 | 85 | 5.8 | 23.6 | 176 | N | N | N | N | Black |
| 210722 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 131 | 72 | 5.7 | 21.2 | 242 | N | N | N | Y | Asian |
| 221133 | 2026-04-13 | ORD T2 lower breakroom | 116 | 88 | 5.3 | 27.9 | 200 | N | N | Y | Y | Asian |
| 242828 | 2026-04-13 | ORD T2 lower breakroom | 127 | 71 | 5.7 | 24.5 | 215 | N | N | N | N | White |
| 247260 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 113 | 78 | 5.2 | 22.0 | 139 | N | N | N | Y | Black |
| 247474 | 2026-04-13 | ORD T5 crew room | 124 | 72 | 5.3 | 26.8 | 222 | N | N | N | N | Black |
| 251422 | 2026-04-13 | ORD T5 crew room | 106 | 78 | 5.1 | 26.1 | 138 | N | N | N | Y | Declined |
| 252006 | 2026-04-13 | ORD T5 crew room | 170 | 95 | 5.6 | 34.5 | 175 | N | N | N | N | Hispanic |
| 252012 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 128 | 78 | 5.5 | 30.7 | 151 | N | N | N | Y | White |
| 252524 | 2026-04-13 | ORD T2 lower breakroom | 126 | 80 | 5.6 | 31.5 | 201 | N | N | Y | Y | Hispanic |
| 257928 | 2026-04-13 | ORD T2 lower breakroom | 121 | 75 | 5.5 | 36.9 | 188 | N | N | N | Y | White |
| 277014 | 2026-04-13 | ORD T2 lower breakroom | 135 | 93 | 5.8 | 38.0 | 179 | N | N | Y | N | White |
| 280196 | 2026-04-13 | Touhy Ave office | 132 | 93 | 5.8 | 31.9 | 196 | N | N | Y | Y | White |
| 284971 | 2026-04-13 | ORD T2 lower breakroom | 117 | 74 | 5.2 | 34.5 | 177 | N | N | N | Y | Black |
| 338536 | 2026-04-13 | ORD T2 lower breakroom | 131 | 77 | 5.3 | 27.2 | 169 | Y | N | N | Y | Black |
| 346007 | 2026-04-13 | ORD T5 crew room | 115 | 76 | 5.1 | 29.8 | 193 | N | N | N | N | White |
| 377299 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 147 | 88 | 5.7 | 37.0 | 206 | Y | N | N | N | Hispanic |
| 391586 | 2026-04-13 | ORD T5 crew room | 128 | 76 | 6.2 | 35.4 | 179 | Y | N | N | N | White |
| 391688 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 117 | 71 | 6.0 | 33.9 | 144 | N | N | N | Y | Hispanic |
| 397503 | 2026-04-13 | ORD T5 crew room | 129 | 66 | 6.0 | 28.2 | 155 | N | N | N | N | Hispanic |
| 398492 | 2026-04-13 | ORD T2 lower breakroom | 130 | 87 | 5.9 | 23.5 | 150 | N | N | Y | Y | Asian |
| 404055 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 108 | 76 | 5.4 | 27.9 | 179 | N | N | N | Y | White |
| 406725 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 110 | 78 | 6.0 | 33.2 | 179 | N | N | N | Y | Hispanic |
| 427569 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 120 | 79 | 5.1 | 29.0 | 187 | N | N | N | Y | Other |
| 428394 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 117 | 73 | 6.1 | 30.4 | 196 | N | N | N | N | Black |
| 432031 | 2026-04-13 | ORD T5 crew room | 132 | 88 | 5.3 | 28.1 | 182 | N | N | N | N | White |
| 458982 | 2026-04-13 | MDW Concourse B breakroom | 122 | 79 | 5.2 | 17.9 | 172 | N | N | N | Y | White |
| 459769 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 119 | 76 | 8.5 | 42.2 | 125 | N | Y | N | Y | Hispanic |
| 460110 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 143 | 80 | 5.9 | 25.1 | 165 | N | N | Y | Y | Asian |
| 482880 | 2026-04-13 | ORD T2 lower breakroom | 125 | 64 | 5.2 |   | 237 | N | N | N | Y | White |
| 487546 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 127 | 81 | 5.2 | 26.9 | 148 | N | N | N | Y | White |
| 490603 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 114 | 82 | 5.2 | 20.6 | 144 | N | N | N | Y | Declined |
| 499795 | 2026-04-13 | ORD T2 lower breakroom | 133 | 80 | 5.1 | 32.9 | 178 | N | N | N | N | Hispanic |
| 514833 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 116 | 89 | 5.1 | 29.5 | 139 | N | N | Y | Y | Hispanic |
| 520026 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 120 | 72 | 5.3 | 28.1 | 175 | Y | N | N | Y | Asian |
| 532893 | 2026-04-13 | ORD T5 crew room | 124 | 76 | 5.2 | 27.4 | 216 | N | N | N | Y | Hispanic |
| 546160 | 2026-04-13 | ORD T2 lower breakroom | 130 | 74 | 5.2 | 30.9 | 194 | N | N | N | Y | White |
| 570017 | 2026-04-13 | ORD T5 crew room | 125 | 65 | 5.4 | 25.0 | 181 | N | N | N | Y | Black |
| 572314 | 2026-04-13 | ORD T2 lower breakroom | 118 | 87 | 4.6 | 30.4 | 208 | N | N | N | Y | Hispanic |
| 600582 | 2026-04-13 | ORD T5 crew room | 150 | 76 | 6.4 | 34.0 | 209 | N | N | Y | Y | Black |
| 600845 | 2026-04-13 | ORD T2 lower breakroom | 131 | 78 | 5.6 | 22.3 | 184 | N | N | N | Y | White |
| 603730 | 2026-04-13 | ORD T2 lower breakroom | 129 | 74 | 5.0 | 20.7 | 194 | N | N | N | Y | White |
| 630290 | 2026-04-13 | ORD T2 lower breakroom | 130 | 76 | 5.0 | 25.7 | 200 | N | N | N | Y | Hispanic |
| 644345 | 2026-04-13 | ORD T2 lower breakroom | 167 | 81 | 5.1 | 29.2 | 199 | N | N | Y | Y | Hispanic |
| 657673 | 2026-04-13 | MDW Concourse B breakroom | 108 | 80 | 8.0 | 35.1 | 192 | Y | Y | N | N | Declined |
| 658373 | 2026-04-13 | MDW Concourse B breakroom | 125 | 83 | 5.8 | 32.8 | 191 | N | N | N | Y | Black |
| 664684 | 2026-04-13 | ORD T5 crew room | 114 | 78 | 5.2 | 35.7 | 176 | N | N | N | N | Black |
| 665750 | 2026-04-13 | Touhy Ave office | 138 | 68 | 5.3 | 27.5 | 210 | N | N | N | Y | Hispanic |
| 678542 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 133 | 72 | 5.7 | 20.8 | 211 | Y | N | N | Y | Hispanic |
| 702485 | 2026-04-13 | ORD T2 lower breakroom | 115 | 74 | 5.1 | 25.6 | 185 | N | N | N | Y | White |
| 784737 | 2026-04-13 | ORD T2 lower breakroom | 130 | 74 | 5.3 | 34.0 | 229 | N | N | N | Y | White |
| 791073 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 138 | 97 | 5.3 | 28.0 | 176 | Y | N | N | Y | Hispanic |
| 796879 | 2026-04-13 | ORD T2 lower breakroom | 113 | 84 | 4.9 | 29.6 | 203 | Y | N | N | Y | Other |
| 824417 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 123 | 78 | 5.2 | 33.6 | 207 | N | N | N | N | Other |
| 831142 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 133 | 78 | 5.1 | 26.3 | 231 | N | N | N | Y | Black |
| 840172 | 2026-04-13 | MDW Concourse B breakroom | 138 | 73 | 5.3 | 22.1 | 180 | N | N | N | Y | Black |
| 849147 | 2026-04-13 | ORD T5 crew room | 133 | 77 | 7.3 | 32.5 | 199 | N | Y | Y | Y | White |
| 861244 | 2026-04-13 | Kitchen Bldg 4 cafeteria | 133 | 88 | 5.6 | 28.5 | 157 | Y | N | Y | Y | Declined |

… (1,984 more rows in the original file)
