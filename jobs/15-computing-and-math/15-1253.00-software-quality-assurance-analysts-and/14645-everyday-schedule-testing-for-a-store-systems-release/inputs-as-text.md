# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## QA\_team\_and\_labs\_Aug-Oct\_2026.xlsx

[Open the file](inputs/QA_team_and_labs_Aug-Oct_2026.xlsx) · Excel workbook, 9 KB

**Sheet: Roster**

| QA Store Systems: team and labs, Aug 24 to Oct 2, 2026 |   |   |   |   |
|---|---|---|---|---|
| Kept by S. Moore. Last updated 8/11/2026. One block = half a day. |   |   |   |   |
| Tester | Title | Blocks per day for 26.4 | Areas qualified to test | Notes |
| Jessica Payne | Senior QA Analyst, test lead | 1 (AM) | POS, Back Office | PM is lead work: triage, status, test data, sign-off packet. Covers UAT floor support. |
| Christopher Anderson | QA Analyst II | 2 | Payments, POS | Only tester on the processor's approved certification list. |
| Janice Burns | QA Analyst II | 2 | POS, Back Office, Loyalty/Mobile | Owns the overnight automated regression suite and its triage. |
| Omar McCoy | QA Analyst II | 2 | Fuel, POS | Only tester signed off on the fuel bench. |
| Crystal Papadakis | QA Analyst I | 2 (AM only through 8/28) | Loyalty/Mobile, Back Office | PM on the pricebook migration through 8/28. |

**Sheet: Calendar**

| x = available for 26.4    PTO = out    other = on other work |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Date | Day | Jessica AM | Jessica PM | Christopher AM | Christopher PM | Janice AM | Janice PM | Omar AM | Omar PM | Crystal AM | Crystal PM |
| 2026-08-24 | Mon | x | other | x | x | x | x | x | x | x | other |
| 2026-08-25 | Tue | x | other | x | x | x | x | x | x | x | other |
| 2026-08-26 | Wed | x | other | x | x | x | x | x | x | x | other |
| 2026-08-27 | Thu | x | other | x | x | x | x | x | x | x | other |
| 2026-08-28 | Fri | x | other | x | x | x | x | x | x | x | other |
| 2026-08-31 | Mon | x | other | x | x | PTO | PTO | x | x | x | x |
| 2026-09-01 | Tue | x | other | x | x | PTO | PTO | x | x | x | x |
| 2026-09-02 | Wed | x | other | x | x | PTO | PTO | x | x | x | x |
| 2026-09-03 | Thu | x | other | x | x | PTO | PTO | x | x | x | x |
| 2026-09-04 | Fri | x | other | x | x | PTO | PTO | x | x | x | x |
| 2026-09-07 | Mon | Holiday | Holiday | Holiday | Holiday | Holiday | Holiday | Holiday | Holiday | Holiday | Holiday |
| 2026-09-08 | Tue | x | other | x | x | x | x | x | x | x | x |
| 2026-09-09 | Wed | x | other | x | x | x | x | x | x | x | x |
| 2026-09-10 | Thu | x | other | x | x | x | x | x | x | x | PTO |
| 2026-09-11 | Fri | x | other | x | x | x | x | x | x | x | x |
| 2026-09-14 | Mon | x | other | x | x | x | x | PTO | PTO | x | x |
| 2026-09-15 | Tue | x | other | x | x | x | x | PTO | PTO | x | x |
| 2026-09-16 | Wed | x | other | x | x | x | x | x | x | x | x |
| 2026-09-17 | Thu | x | other | x | x | x | x | x | x | x | x |
| 2026-09-18 | Fri | x | other | x | x | x | x | x | x | x | x |
| 2026-09-21 | Mon | x | other | x | x | x | x | x | x | x | x |
| 2026-09-22 | Tue | x | other | x | x | x | x | x | x | x | x |
| 2026-09-23 | Wed | x | other | x | x | x | x | x | x | x | x |
| 2026-09-24 | Thu | x | other | x | x | x | x | x | x | x | x |
| 2026-09-25 | Fri | x | other | x | x | x | x | x | x | x | x |
| 2026-09-28 | Mon | x | other | PTO | PTO | x | x | x | x | x | x |
| 2026-09-29 | Tue | x | other | x | x | x | x | x | x | x | x |
| 2026-09-30 | Wed | x | other | x | x | x | x | x | x | x | x |
| 2026-10-01 | Thu | x | other | x | x | x | x | x | x | x | x |
| 2026-10-02 | Fri | x | other | x | x | x | x | x | x | x | x |

**Sheet: Labs**

| Resource | What it is | Used for | Testers at one time |
|---|---|---|---|
| STORE-LAB | Register lanes 1-6, store lab, 2nd floor | POS | No limit for our team |
| PINPAD | Lanes 7-8 with live PIN pads | Payments | 1 |
| FUEL-BENCH | Pump controller and two-dispenser simulator | Fuel | 1 |
| QA2 | Hosted back office and mobile test environment | Loyalty/Mobile, Back Office | No limit for our team |
| Outages and other groups' bookings are in the lab reservation export. |   |   |   |

## RE\_26.4\_build\_contents.eml

[Open the file](inputs/RE_26.4_build_contents.eml) · email, 2 KB

```
From: Julie Arnold <julie.arnold@medinacrossing.com>
To: Tiffany Ford <tiffany.ford@medinacrossing.com>, Sandra Moore <sandra.moore@medinacrossing.com>
Cc: Yolanda Nelson <yolanda.nelson@medinacrossing.com>, Jessica Payne <jessica.payne@medinacrossing.com>
Date: Tue, 11 Aug 2026 17:06:00 -0500
Subject: RE: 26.4 build contents

Thanks Tiffany. Scope export is updated to match and I sent it to Sandra and Jessica just now.

On the three if-room stories, my order is:

1. STR-4490, unused prepay refund at the pump
2. STR-4502, suspend and resume across registers
3. STR-4495, notification preferences

If the first one can't make it, go on to the next. I don't need them as a set. The committed stories come first in every case.

Julie Arnold
Product Manager, Store Systems
Medina Crossing Stores, Inc.

-----Original Message-----
From: Tiffany Ford <tiffany.ford@medinacrossing.com>
Sent: Tuesday, August 11, 2026 2:31 PM
To: Sandra Moore; Julie Arnold
Cc: Yolanda Nelson; Jessica Payne
Subject: 26.4 build contents

All,

Build contents for 26.4 are settled:

Build A, Mon 8/24: 4398, 4412, 4420, 4429, 4433, 4437, 4478
Build B, Mon 8/31: 4455, 4460, 4466, 4471, 4474, 4481
Build C, Tue 9/8: 4499 and, if QA can take them, 4490, 4495, 4502

All three if-room stories will be in Build C whether or not you test them. Each has its own switch, so we can turn off what isn't tested.

Fix turnaround: please give us two full working days after first pass finishes on a story. If you finish on a Tuesday, the fixes are in QA Friday morning. We'll drop fixes daily, so you don't have to wait for the next lettered build. We can't do better than two days with the people we have.

RC is Mon 9/21 and RC2 is Mon 9/28, both by 8 AM.

Tiffany Ford
Development Manager, Store Systems
```

## STR\_26.3\_test\_closeout.docx

[Open the file](inputs/STR_26.3_test_closeout.docx) · Word document, 38 KB

#### Store Systems Release 26.3: Test Closeout

Medina Crossing Stores, Inc. Quality Assurance, Store Systems  
Prepared by Jessica Payne for Sandra Moore June 24, 2026

##### 1. Outcome

Release 26.3 went to the 10 pilot stores on Tuesday, June 16, one week later than planned. Testing caused most of the delay. Feature testing was due to finish Friday, May 22 and finished Thursday, May 28. The release candidate moved from May 26 to June 1 and everything after it moved with it. No Severity 1 defects reached the pilot stores.

| **Milestone**            | **Planned** | **Actual** |
|--------------------------|-------------|------------|
| Build C in QA            | Tue 5/12    | Tue 5/12   |
| Feature testing complete | Fri 5/22    | Thu 5/28   |
| RC build in QA           | Tue 5/26    | Mon 6/1    |
| Regression complete      | Fri 5/29    | Fri 6/5    |
| QA sign-off              | Wed 6/3     | Wed 6/10   |
| Pilot stores             | Tue 6/9     | Tue 6/16   |

##### 2. Feature testing: planned and actual effort

| **Area**       | **Cases run** | **Planned hours, first pass and retest** | **Actual first-pass hours** | **Actual retest hours** | **Actual cases per hour** | **Retest as % of first pass** |
|----------------|---------------|------------------------------------------|-----------------------------|-------------------------|---------------------------|-------------------------------|
| POS            | 476           | 109.5                                    | 113.5                       | 27.25                   | 4.2                       | 24%                           |
| Payments       | 156           | 44.9                                     | 62.5                        | 19.25                   | 2.5                       | 31%                           |
| Fuel           | 126           | 48.3                                     | 60                          | 21                      | 2.1                       | 35%                           |
| Loyalty/Mobile | 204           | 39.1                                     | 38.5                        | 7.25                    | 5.3                       | 19%                           |
| Back Office    | 174           | 40.0                                     | 39.5                        | 8.25                    | 4.4                       | 21%                           |
| Total          | 1136          | 281.8                                    | 314                         | 83                      |                           |                               |

We planned 282 hours and used 397. The old rates of 3 to 6 cases an hour dated from before the lab move, and the flat 15% for retest was low in every area. Fuel and Payments were furthest off because each case needs a physical card or dispenser step.

##### 3. Regression: actual effort

| **Suite**                                  | **Hours on RC** | **Hours on RC2, fix verification and smoke** |
|--------------------------------------------|-----------------|----------------------------------------------|
| POS manual suite                           | 35              | 5.5                                          |
| Payments manual suite                      | 11              | 5                                            |
| Fuel manual suite                          | 17              | 5.5                                          |
| Loyalty/Mobile manual suite                | 11              | 2.5                                          |
| Back Office manual suite                   | 10.5            | 2                                            |
| Overnight automated suite, triage next day | 5.5             | n/a                                          |

The automated suite starts the evening the RC lands and is triaged the next working day. RC2 covers fixes found on the first RC.

##### 4. Defects

| **Area**       | **Sev 1** | **Sev 2** | **Sev 3 and 4** | **Deferred** |
|----------------|-----------|-----------|-----------------|--------------|
| POS            | 1         | 9         | 17              | 3            |
| Payments       | 2         | 6         | 5               | 0            |
| Fuel           | 1         | 7         | 6               | 1            |
| Loyalty/Mobile | 0         | 5         | 12              | 4            |
| Back Office    | 0         | 4         | 9               | 2            |
| Total          | 4         | 31        | 49              | 10           |

##### 5. Planning rules for 26.4

Agreed with Sandra Moore and Tiffany Ford on June 23.

1.  Use the actual cases per hour and retest percentages printed in section 2, by area. First-pass hours are cases divided by the rate. Retest hours are first-pass hours times the percentage.

2.  Use the actual hours in section 3 for regression and RC2.

3.  Plan in half-day blocks of 3 productive hours. Round first pass and retest up to whole blocks separately. Round each regression and RC2 line up the same way.

4.  One tester owns a story for both first pass and retest. Regression suites can be split between testers who are qualified in the area.

5.  Plan the retest after the developers' full fix turnaround. In 26.3 we allowed less time than they needed.

6.  Put no feature work on the last working day before the RC. That day is for overflow. We had none in 26.3.

7.  Finish regression on the first RC before RC2 lands.

## STR\_26.3\_test\_schedule.xlsx

[Open the file](inputs/STR_26.3_test_schedule.xlsx) · Excel workbook, 19 KB

**Sheet: Overview**

| Store Systems Release 26.3: test schedule |   |   |
|---|---|---|
| Prepared by Jessica Payne, QA. Issued 4/24/2026 for release planning. Baseline, not updated after issue. |   |   |
| Milestone | Date | Note |
| Build A in QA | 2026-05-04 |   |
| Build B in QA | 2026-05-08 |   |
| Build C in QA | 2026-05-12 |   |
| Feature testing complete | 2026-05-22 | First pass and retest closed on every story |
| RC build in QA | 2026-05-26 | Monday 5/25 is a holiday |
| Regression complete | 2026-05-29 |   |
| RC2 in QA | 2026-06-01 |   |
| QA sign-off | 2026-06-03 | Packet to change board by 5 PM |
| Change board | 2026-06-04 |   |
| Pilot stores | 2026-06-09 |   |
| If-room items |   |   |
| Item | In or out | Reason |
| STR-4303 Register quick keys by store format | In | Fits from Build C. 15 hours, Store lab has room. |
| STR-4481 Spanish-language customer receipt | Out, moved to 26.4 | Translation not approved in time for case writing. |
| Planning basis |   |   |
| Half-day blocks, 3 productive hours each, rounded up. |   |   |
| Cases per hour: POS 5, Payments 4, Fuel 3, Loyalty/Mobile 6, Back Office 5. Retest at 15% of first pass. |   |   |
| Retest starts after developer fixes are in QA. |   |   |
| Regression hours from the 26.2 plan. |   |   |

**Sheet: Schedule**

| Key | Item | Area | Phase | Build | Cases | Est. hours | Blocks | Tester | Environment | Start | End | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| STR-4187 | Lottery ticket sale and payout limits | POS | First pass | A | 88 | 17.6 | 6 | Janice Burns | STORE-LAB | 2026-05-04 | 2026-05-06 |   |
| STR-4203 | PIN pad idle screen offers | Payments | First pass | A | 46 | 11.5 | 4 | Christopher Anderson | PINPAD | 2026-05-04 | 2026-05-05 |   |
| STR-4211 | Price sign sync from pricebook | Fuel | First pass | A | 50 | 16.7 | 6 | Omar McCoy | FUEL-BENCH | 2026-05-04 | 2026-05-07 |   |
| STR-4219 | Account merge for duplicate members | Loyalty/Mobile | First pass | A | 74 | 12.3 | 5 | Crystal Papadakis | QA2 | 2026-05-04 | 2026-05-06 |   |
| STR-4240 | Tobacco multi-pack discounts | POS | First pass | A | 104 | 20.8 | 7 | Jessica Payne | STORE-LAB | 2026-05-04 | 2026-05-12 |   |
| STR-4203 | PIN pad idle screen offers | Payments | Retest | A |   | 1.7 | 1 | Christopher Anderson | PINPAD | 2026-05-07 | 2026-05-07 |   |
| STR-4226 | Safe drop reconciliation screen | Back Office | First pass | A | 62 | 12.4 | 5 | Janice Burns | QA2 | 2026-05-07 | 2026-05-11 |   |
| STR-4187 | Lottery ticket sale and payout limits | POS | Retest | A |   | 2.6 | 1 | Janice Burns | STORE-LAB | 2026-05-08 | 2026-05-08 |   |
| STR-4252 | Pump stop and restart from register | Fuel | First pass | B | 42 | 14 | 5 | Omar McCoy | FUEL-BENCH | 2026-05-08 | 2026-05-12 |   |
| STR-4258 | Surcharge display, credit vs debit | Payments | First pass | B | 58 | 14.5 | 5 | Christopher Anderson | PINPAD | 2026-05-08 | 2026-05-12 |   |
| STR-4211 | Price sign sync from pricebook | Fuel | Retest | A |   | 2.5 | 1 | Omar McCoy | FUEL-BENCH | 2026-05-11 | 2026-05-11 |   |
| STR-4219 | Account merge for duplicate members | Loyalty/Mobile | Retest | A |   | 1.9 | 1 | Crystal Papadakis | QA2 | 2026-05-11 | 2026-05-11 |   |
| STR-4281 | Waste and spoilage entry | Back Office | First pass | B | 68 | 13.6 | 5 | Crystal Papadakis | QA2 | 2026-05-11 | 2026-05-13 |   |
| STR-4264 | Tax table update, city districts | POS | First pass | B | 96 | 19.2 | 7 | Janice Burns | STORE-LAB | 2026-05-12 | 2026-05-15 |   |
| STR-4288 | Employee discount rules | POS | First pass | B | 56 | 11.2 | 4 | Christopher Anderson | STORE-LAB | 2026-05-12 | 2026-05-14 |   |
| STR-4226 | Safe drop reconciliation screen | Back Office | Retest | A |   | 1.9 | 1 | Janice Burns | QA2 | 2026-05-13 | 2026-05-13 |   |
| STR-4269 | Drive-off report with camera time stamp | Fuel | First pass | C | 34 | 11.3 | 4 | Omar McCoy | FUEL-BENCH | 2026-05-13 | 2026-05-15 |   |
| STR-4303 | Register quick keys by store format | POS | First pass | C | 60 | 12 | 4 | Jessica Payne | STORE-LAB | 2026-05-13 | 2026-05-20 |   |
| STR-4240 | Tobacco multi-pack discounts | POS | Retest | A |   | 3.1 | 2 | Jessica Payne | STORE-LAB | 2026-05-14 | 2026-05-15 |   |
| STR-4252 | Pump stop and restart from register | Fuel | Retest | B |   | 2.1 | 1 | Omar McCoy | FUEL-BENCH | 2026-05-14 | 2026-05-14 |   |
| STR-4258 | Surcharge display, credit vs debit | Payments | Retest | B |   | 2.2 | 1 | Christopher Anderson | PINPAD | 2026-05-14 | 2026-05-14 |   |
| STR-4277 | Digital receipt in app | Loyalty/Mobile | First pass | B | 92 | 15.3 | 6 | Crystal Papadakis | QA2 | 2026-05-14 | 2026-05-19 |   |
| STR-4281 | Waste and spoilage entry | Back Office | Retest | B |   | 2 | 1 | Crystal Papadakis | QA2 | 2026-05-15 | 2026-05-15 |   |
| STR-4318 | Store credit vouchers | POS | First pass | C | 72 | 14.4 | 5 | Omar McCoy | STORE-LAB | 2026-05-15 | 2026-05-20 |   |
| STR-4288 | Employee discount rules | POS | Retest | B |   | 1.7 | 1 | Christopher Anderson | STORE-LAB | 2026-05-18 | 2026-05-18 |   |
| STR-4296 | Birthday reward | Loyalty/Mobile | First pass | C | 38 | 6.3 | 3 | Janice Burns | QA2 | 2026-05-18 | 2026-05-19 |   |
| STR-4312 | Contactless limit change | Payments | First pass | C | 52 | 13 | 5 | Christopher Anderson | PINPAD | 2026-05-18 | 2026-05-20 |   |
| STR-4264 | Tax table update, city districts | POS | Retest | B |   | 2.9 | 1 | Janice Burns | STORE-LAB | 2026-05-19 | 2026-05-19 |   |
| STR-4269 | Drive-off report with camera time stamp | Fuel | Retest | C |   | 1.7 | 1 | Omar McCoy | FUEL-BENCH | 2026-05-19 | 2026-05-19 |   |
| STR-4309 | Cash drawer count by denomination | Back Office | First pass | C | 44 | 8.8 | 3 | Crystal Papadakis | QA2 | 2026-05-19 | 2026-05-20 |   |
| STR-4277 | Digital receipt in app | Loyalty/Mobile | Retest | B |   | 2.3 | 1 | Crystal Papadakis | QA2 | 2026-05-21 | 2026-05-21 |   |
| STR-4296 | Birthday reward | Loyalty/Mobile | Retest | C |   | 0.9 | 1 | Janice Burns | QA2 | 2026-05-21 | 2026-05-21 |   |
| STR-4303 | Register quick keys by store format | POS | Retest | C |   | 1.8 | 1 | Jessica Payne | STORE-LAB | 2026-05-22 | 2026-05-22 |   |
| STR-4309 | Cash drawer count by denomination | Back Office | Retest | C |   | 1.3 | 1 | Crystal Papadakis | QA2 | 2026-05-22 | 2026-05-22 |   |
| STR-4312 | Contactless limit change | Payments | Retest | C |   | 1.9 | 1 | Christopher Anderson | PINPAD | 2026-05-22 | 2026-05-22 |   |
| STR-4318 | Store credit vouchers | POS | Retest | C |   | 2.2 | 1 | Omar McCoy | STORE-LAB | 2026-05-22 | 2026-05-22 |   |
| RG-POS | Regression, POS manual suite | POS | Regression | RC |   | 15 | 5 | Janice Burns | STORE-LAB | 2026-05-27 | 2026-05-29 |   |
| RG-POS | Regression, POS manual suite | POS | Regression | RC |   | 9 | 3 | Omar McCoy | STORE-LAB | 2026-05-28 | 2026-05-29 |   |
| RG-POS | Regression, POS manual suite | POS | Regression | RC |   | 6 | 2 | Jessica Payne | STORE-LAB | 2026-05-26 | 2026-05-27 |   |
| RG-PAY | Regression, Payments manual suite | Payments | Regression | RC |   | 9 | 3 | Christopher Anderson | PINPAD | 2026-05-26 | 2026-05-27 |   |
| RG-FUEL | Regression, Fuel manual suite | Fuel | Regression | RC |   | 15 | 5 | Omar McCoy | FUEL-BENCH | 2026-05-26 | 2026-05-28 |   |
| RG-LOY | Regression, Loyalty/Mobile manual suite | Loyalty/Mobile | Regression | RC |   | 9 | 3 | Crystal Papadakis | QA2 | 2026-05-26 | 2026-05-27 |   |
| RG-BO | Regression, Back Office manual suite | Back Office | Regression | RC |   | 9 | 3 | Crystal Papadakis | QA2 | 2026-05-27 | 2026-05-28 |   |
| RG-AUTO | Overnight automated suite, triage | All | Regression | RC |   | 3 | 1 | Janice Burns | All | 2026-05-27 | 2026-05-27 |   |
| UAT | UAT floor support for Store Operations | POS | UAT | RC |   | 9 | 3 | Jessica Payne | STORE-LAB | 2026-05-28 | 2026-06-01 |   |
| RC2-POS | RC2 fix verification and smoke, POS | POS | RC2 | RC2 |   | 3 | 1 | Janice Burns | STORE-LAB | 2026-06-01 | 2026-06-01 |   |
| RC2-PAY | RC2 fix verification and smoke, Payments | Payments | RC2 | RC2 |   | 3 | 1 | Christopher Anderson | PINPAD | 2026-06-01 | 2026-06-01 |   |
| RC2-FUEL | RC2 fix verification and smoke, Fuel | Fuel | RC2 | RC2 |   | 3 | 1 | Omar McCoy | FUEL-BENCH | 2026-06-01 | 2026-06-01 |   |
| RC2-LOY | RC2 fix verification and smoke, Loyalty/Mobile | Loyalty/Mobile | RC2 | RC2 |   | 3 | 1 | Crystal Papadakis | QA2 | 2026-06-01 | 2026-06-01 |   |
| RC2-BO | RC2 fix verification and smoke, Back Office | Back Office | RC2 | RC2 |   | 3 | 1 | Crystal Papadakis | QA2 | 2026-06-01 | 2026-06-01 |   |
| SIGNOFF | Test summary and sign-off packet | All | Sign-off | RC2 |   | 6 | 2 | Jessica Payne |   | 2026-06-02 | 2026-06-03 | Due 5 PM 6/3 |

**Sheet: Grid**

| Story number = first pass    R = retest    RG = regression suite    other = not on this release    blank = open |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Week | Date | Milestone | Jessica AM | Jessica PM | Christopher AM | Christopher PM | Janice AM | Janice PM | Omar AM | Omar PM | Crystal AM | Crystal PM |
| 2026-05-04 | 2026-05-04 | Build A in QA | 4240 | other | 4203 | 4203 | 4187 | 4187 | 4211 | 4211 | 4219 | 4219 |
| 2026-05-04 | 2026-05-05 |   | 4240 | other | 4203 | 4203 | 4187 | 4187 | 4211 | 4211 | 4219 | 4219 |
| 2026-05-04 | 2026-05-06 |   | 4240 | other |   |   | 4187 | 4187 |   |   | 4219 |   |
| 2026-05-04 | 2026-05-07 |   | 4240 | other | 4203 R |   | 4226 | 4226 | 4211 | 4211 | PTO | PTO |
| 2026-05-04 | 2026-05-08 | Build B in QA | 4240 | other | 4258 | 4258 | 4187 R | 4226 | 4252 | 4252 | PTO | PTO |
| 2026-05-11 | 2026-05-11 |   | 4240 | other | 4258 | 4258 | 4226 | 4226 | 4211 R | 4252 | 4219 R | 4281 |
| 2026-05-11 | 2026-05-12 | Build C in QA | 4240 | other | 4258 | 4288 | 4264 | 4264 | 4252 | 4252 | 4281 | 4281 |
| 2026-05-11 | 2026-05-13 |   | 4303 | other | 4288 | 4288 | 4226 R | 4264 | 4269 | 4269 | 4281 | 4281 |
| 2026-05-11 | 2026-05-14 |   | 4240 R | other | 4258 R | 4288 | 4264 | 4264 | 4252 R | 4269 | 4277 | 4277 |
| 2026-05-11 | 2026-05-15 |   | 4240 R | other | PTO | PTO | 4264 | 4264 | 4269 | 4318 | 4281 R | 4277 |
| 2026-05-18 | 2026-05-18 |   | 4303 | other | 4288 R | 4312 | 4296 | 4296 | 4318 | 4318 | 4277 | 4277 |
| 2026-05-18 | 2026-05-19 |   | 4303 | other | 4312 | 4312 | 4264 R | 4296 | 4269 R | 4318 | 4277 | 4309 |
| 2026-05-18 | 2026-05-20 |   | 4303 | other | 4312 | 4312 |   |   | 4318 |   | 4309 | 4309 |
| 2026-05-18 | 2026-05-21 |   |   | other |   |   | 4296 R |   |   |   | 4277 R |   |
| 2026-05-18 | 2026-05-22 | Feature testing complete | 4303 R | other | 4312 R |   |   |   | 4318 R |   | 4309 R |   |
| 2026-05-25 | 2026-05-25 |   | Holiday | Holiday | Holiday | Holiday | Holiday | Holiday | Holiday | Holiday | Holiday | Holiday |
| 2026-05-25 | 2026-05-26 | RC build in QA | RG-POS | other | RG-PAY | RG-PAY |   |   | RG-FUEL | RG-FUEL | RG-LOY | RG-LOY |
| 2026-05-25 | 2026-05-27 |   | RG-POS | other | RG-PAY |   | RG-AUTO | RG-POS | RG-FUEL | RG-FUEL | RG-LOY | RG-BO |
| 2026-05-25 | 2026-05-28 |   | UAT | other |   |   | RG-POS | RG-POS | RG-FUEL | RG-POS | RG-BO | RG-BO |
| 2026-05-25 | 2026-05-29 | Regression complete | UAT | other |   |   | RG-POS | RG-POS | RG-POS | RG-POS |   |   |
| 2026-06-01 | 2026-06-01 | RC2 in QA | UAT | other | RC2-PAY |   | RC2-POS |   | RC2-FUEL |   | RC2-LOY | RC2-BO |
| 2026-06-01 | 2026-06-02 |   | SIGNOFF | other |   |   |   |   |   |   |   |   |
| 2026-06-01 | 2026-06-03 | QA sign-off | SIGNOFF | other |   |   |   |   |   |   |   |   |

**Sheet: Load**

| Blocks booked against blocks available, by week |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Week of | Measure | Jessica Payne | Christopher Anderson | Janice Burns | Omar McCoy | Crystal Papadakis | Team |
| 2026-05-04 | Available | 5 | 10 | 10 | 10 | 6 | 41 |
| 2026-05-04 | Booked | 5 | 7 | 10 | 8 | 5 | 35 |
| 2026-05-04 | Load | 1 | 0.7 | 1 | 0.8 | 0.8333 | 0.8537 |
| 2026-05-11 | Available | 5 | 8 | 10 | 10 | 10 | 43 |
| 2026-05-11 | Booked | 5 | 8 | 10 | 10 | 10 | 43 |
| 2026-05-11 | Load | 1 | 1 | 1 | 1 | 1 | 1 |
| 2026-05-18 | Available | 5 | 10 | 10 | 10 | 10 | 45 |
| 2026-05-18 | Booked | 4 | 7 | 5 | 6 | 8 | 30 |
| 2026-05-18 | Load | 0.8 | 0.7 | 0.5 | 0.6 | 0.8 | 0.6667 |
| 2026-05-25 | Available | 4 | 8 | 8 | 8 | 8 | 36 |
| 2026-05-25 | Booked | 4 | 3 | 6 | 8 | 6 | 27 |
| 2026-05-25 | Load | 1 | 0.375 | 0.75 | 1 | 0.75 | 0.75 |
| 2026-06-01 | Available | 3 | 6 | 6 | 6 | 6 | 27 |
| 2026-06-01 | Booked | 3 | 1 | 1 | 1 | 2 | 8 |
| 2026-06-01 | Load | 1 | 0.1667 | 0.1667 | 0.1667 | 0.3333 | 0.2963 |

## STR\_26.4\_release\_calendar\_rev3.pdf

[Open the file](inputs/STR_26.4_release_calendar_rev3.pdf) · PDF, 4 KB

```
Store Systems Release 26.4: Release Calendar
Medina Crossing Stores, Inc.   IT Release Management, San Antonio
Owner: Yolanda Nelson, Release Manager   Revision 3, August 10, 2026   Change ticket CHG-118204
Date
Milestone
Owner
Notes
Mon 8/24
Build A in QA
Development
By 8 AM
Mon 8/31
Build B in QA
Development
By 8 AM
Mon 9/7
Labor Day
All
Corporate offices and labs closed
Tue 9/8
Build C in QA
Development
By 8 AM. Last feature build
Fri 9/18
Feature testing complete
QA
First pass and retest closed on every story
in the release
Mon 9/21
RC build in QA
Development
By 8 AM
Tue 9/22 to Thu
9/24
Processor certification, EMV kernel
(STR-4398)
QA and Payments
Host test slot with Concho Payment
Network. All day, all three days, on the
RC. Cannot be rebooked before
November
Wed 9/23 to Fri
9/25
User acceptance test
Store Operations
8 store managers, mornings. QA provides
one person on the floor each morning
Fri 9/25
Regression complete on RC
QA
Mon 9/28
RC2 in QA
Development
By 8 AM. Fixes from RC only
Tue 9/29
RC2 testing complete
QA
Wed 9/30
QA sign-off
QA
Test summary and sign-off packet to
change board by 5 PM. Certification letter
due from processor the same day
Thu 10/1
Change board
Release
Management
2 PM
Tue 10/6
Pilot, 10 San Antonio stores
Store Operations
Tue 10/20
Chain rollout begins, 1,140 stores
Store Operations
About 120 stores a night
Mon 11/16
Holiday change freeze begins
All
Through 1/4/2027
Release rules
• Only stories that are fully tested and retested by the feature testing date go into the RC. Anything else is turned off and
moves to 26.5.
• Committed stories may be dropped only by Release Management. If-room stories may be dropped by QA in the test
schedule.
• Release 26.5 scope closes October 16. Its pilot is planned for January 2027.
```

## STR\_26.4\_scope\_export.xlsx

[Open the file](inputs/STR_26.4_scope_export.xlsx) · Excel workbook, 7 KB

**Sheet: 26.4 scope**

| Filter: project = STR AND fixVersion = "26.4" ORDER BY key |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported 08/11/2026 4:52 PM by J. Arnold    17 issues |   |   |   |   |   |   |   |   |   |   |   |
| Key | Type | Summary | Area | Dev team | Commitment | If-room rank | Target build | Approved test cases | Status | Updated | Comment |
| STR-4398 | Story | EMV kernel upgrade on inside PIN pads | Payments | Payments | Committed |   | Build A | 70 | Code complete | 2026-08-07 | Processor certification needed on RC before pilot. See release calendar. |
| STR-4412 | Story | Scan driver license barcode for age-restricted sales | POS | Register Apps | Committed |   | Build A | 80 | Code complete | 2026-08-10 | TABC and tobacco prompts both in scope. |
| STR-4420 | Story | Pump controller firmware 7.2 interface | Fuel | Forecourt Systems | Committed |   | Build A | 40 | Code complete | 2026-08-10 | Firmware 7.2 goes on the bench 8/12 and 8/13. |
| STR-4429 | Story | Offers wallet in mobile app | Loyalty/Mobile | Digital | Committed |   | Build A | 88 | Code complete | 2026-08-06 |   |
| STR-4433 | Story | Daily cash over/short report by shift | Back Office | Store Accounting Systems | Committed |   | Build A | 48 | Code complete | 2026-08-07 |   |
| STR-4437 | Story | Split tender: gift card plus cash or card | POS | Register Apps | Committed |   | Build A | 58 | Code complete | 2026-08-11 |   |
| STR-4455 | Story | Fleet card prompts (odometer, driver ID) at inside lanes | Payments | Payments | Committed |   | Build B | 42 | In development | 2026-08-05 | Two fleet networks in this release. Third one went to 26.5. |
| STR-4460 | Story | Mix-and-match pricing, roller grill and fountain combos | POS | Register Apps | Committed |   | Build B | 70 | In development | 2026-08-10 | Includes 2 for \$4 and drink add-on. |
| STR-4466 | Story | Loyalty cents-off rollback at the pump | Fuel | Forecourt Systems | Committed |   | Build B | 34 | In development | 2026-08-11 | Outdoor side of the offers work. |
| STR-4471 | Story | Car wash subscription purchase and redemption in app | Loyalty/Mobile | Digital | Committed |   | Build B | 102 | In development | 2026-08-04 |   |
| STR-4474 | Story | DSD vendor invoice matching (EDI 810 to receiving) | Back Office | Store Accounting Systems | Committed |   | Build B | 60 | In development | 2026-08-10 | Three pilot vendors. |
| STR-4478 | Task | Remove retired handheld inventory import job | Back Office | Store Accounting Systems | Committed |   | Build A | 0 | Code complete | 2026-08-11 | Verified by Infrastructure in their own environment. No QA work. |
| STR-4481 | Story | Spanish-language customer receipt | POS | Register Apps | Committed |   | Build B | 34 | In development | 2026-08-07 | Customer copy only. Deferred from 26.3. |
| STR-4490 | Story | Refund unused prepay to original card at the pump | Fuel | Forecourt Systems | If room | 1 | Build C | 20 | In development | 2026-08-06 | Operations has asked for this twice. Outdoor only. |
| STR-4495 | Story | Push notification preferences screen | Loyalty/Mobile | Digital | If room | 3 | Build C | 40 | In development | 2026-08-10 | Design approved 7/30. |
| STR-4499 | Story | Approved-hours export to payroll, new file layout | Back Office | Store Accounting Systems | Committed |   | Build C | 36 | In development | 2026-08-11 | Payroll vendor file spec v3. |
| STR-4502 | Story | Suspend a sale on one register, resume on another | POS | Register Apps | If room | 2 | Build C | 44 | In development | 2026-08-05 |   |

## lab\_reservations\_export.csv

[Open the file](inputs/lab_reservations_export.csv) · CSV table, 2 KB

| reservation\_id | resource | start\_date | end\_date | block | reserved\_by | purpose | status |
|---|---|---|---|---|---|---|---|
| LR-20729 | FUEL-BENCH | 08/12/2026 | 08/13/2026 | ALL | Forecourt Engineering | Firmware 7.2 load and burn-in | Confirmed |
| LR-20734 | STORE-LAB | 08/14/2026 | 08/14/2026 | PM | Store Training | New manager class, lanes 1-3 | Confirmed |
| LR-20739 | PINPAD | 08/18/2026 | 08/18/2026 | AM | Payments | Key injection | Confirmed |
| LR-20740 | FUEL-BENCH | 08/20/2026 | 08/20/2026 | ALL | Forecourt Engineering | Tank gauge calibration | Confirmed |
| LR-20745 | FUEL-BENCH | 08/26/2026 | 08/26/2026 | PM | Forecourt Engineering | Dispenser card reader swap test | Confirmed |
| LR-20747 | QA2 | 08/28/2026 | 08/28/2026 | PM | Infrastructure | OS patching, environment down | Confirmed |
| LR-20754 | KIOSK | 08/31/2026 | 09/04/2026 | ALL | Food Service Systems | Order kiosk vendor demo | Confirmed |
| LR-20756 | STORE-LAB | 09/02/2026 | 09/02/2026 | ALL | Facilities | UPS battery replacement, lab closed | Confirmed |
| LR-20758 | PINPAD | 09/10/2026 | 09/10/2026 | ALL | Information Security | Quarterly PCI scan of lanes 7-8 | Confirmed |
| LR-20773 | FUEL-BENCH | 09/11/2026 | 09/11/2026 | ALL | Forecourt Engineering | New dispenser vendor acceptance, round 1 | Confirmed |
| LR-20787 | QA2 | 09/11/2026 | 09/11/2026 | AM | Data Services | Masked production data refresh | Confirmed |
| LR-20819 | FUEL-BENCH | 09/14/2026 | 09/17/2026 | ALL | Forecourt Engineering | New dispenser vendor acceptance, round 2 | Confirmed |
| LR-20833 | FUEL-BENCH | 09/18/2026 | 09/18/2026 | ALL | Forecourt Engineering | Technician training class | Confirmed |
| LR-20875 | FUEL-BENCH | 09/21/2026 | 09/21/2026 | ALL | Forecourt Engineering | Technician training class | Confirmed |
| LR-20897 | KIOSK | 09/21/2026 | 09/22/2026 | ALL | Food Service Systems | Order kiosk menu load | Confirmed |
| LR-20912 | PINPAD | 09/22/2026 | 09/24/2026 | ALL | QA | Processor certification, host test slot (confirmed) | Confirmed |
| LR-20924 | STORE-LAB | 09/23/2026 | 09/25/2026 | AM | Store Operations | UAT for 26.4, lanes 5-6 only. Lanes 1-4 stay open to QA | Confirmed |
| LR-20927 | FUEL-BENCH | 09/24/2026 | 09/24/2026 | PM | Forecourt Engineering | Dispenser card reader swap test | Confirmed |
| LR-20932 | FUEL-BENCH | 09/29/2026 | 09/29/2026 | PM | Forecourt Engineering | Tank gauge calibration | Confirmed |
| LR-20969 | FUEL-BENCH | 10/05/2026 | 10/09/2026 | ALL | Forecourt Engineering | Dispenser relocation | Confirmed |
| LR-20984 | PINPAD | 10/06/2026 | 10/06/2026 | ALL | QA | Hold for 26.4 pilot support | Confirmed |
