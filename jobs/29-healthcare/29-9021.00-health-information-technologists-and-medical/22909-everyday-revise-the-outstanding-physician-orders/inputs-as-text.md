# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-2026-0148\_OUTORD-07.pdf

[Open the file](inputs/CR-2026-0148_OUTORD-07.pdf) · PDF, 55 KB

```
--- page 1 of 2 ---
Alapaha Home Health and Hospice
Query Change Request CR-2026-0148
Query
OUTORD-07 Outstanding Physician Orders, currently version 3.2
Requested by
Diane Hill, Director, Health Information Management
Also requested by
Frances Sanchez, Director, Patient Billing (item 7)
Date raised
June 15, 2026
Priority
High
Approved for work
Bruce Valdez, Query Librarian, Clinical Information Systems, June 15, 2026
First scheduled run wanted
Monday, June 29, 2026
Reason
The Monday list is how 94 branches chase physician signatures, and Billing releases final claims against it. 
When HomePath Clinical went to release 12.2 on April 18, the plan of care codes and the supplemental order 
code were replaced. Version 3.2 looks for the old codes by name, so every plan of care written since then has 
been missing from the list. The branches have also reported repeated lines, ages that go back to zero when an 
order is resent, and orders that never show at all. Luz Ramos in Tifton has sent examples from this morning's 
run (attached e-mail).
Changes required
1. Order types. List every order type that requires a physician signature, under both the old codes and the new 
ones. Take this from the order type table so that the next code change does not break the list. Show the 
description from that table.
2. One line per order. Each order appears once, however many times it was sent. Show the first date sent, the 
latest date sent and the number of times sent.
3. What counts as outstanding. An order is outstanding from the time the clinician approves it until it is back 
with both a signature and a signature date. Show one of these as the list status:
List status
Meaning
NOT SENT
Approved by the clinician and not yet sent to the physician
AWAITING SIGNATURE
Sent, or sent again, and not back
RETURNED
Sent back unsigned and not yet resent. Show the reason given with the latest return
DATE MISSING
Received back signed, with no signature date recorded
Drafts, voided orders and completed orders are left off. So are orders received back with a signature date that 
are only waiting for the quality check.
4. Age and follow-up step. Age runs from the order date, as policy HIM-410 says, and does not start again 
when an order is resent. Replace the three aging groups with the HIM-410 follow-up step number, 0 to 4.
5. Patients. Include discharged patients as well as active ones; their orders must be signed before the final 
claim. Leave out non-admits and all training patients. Hospice stays out, as HSPORD-02 covers it.
6. Homerville. Homerville closed on April 30 and its orders are now Valdosta's work. List orders of a closed 
branch under the branch it merged into.
CR-2026-0148  OUTORD-07 Outstanding Physician Orders   |   Page 1

--- page 2 of 2 ---
7. Bill status. For payers where billing holds the claim for signed orders, compare each order with the 30-day 
billing periods it affects. An order in the plan of care category affects every period in its certification period. 
Any other order affects the period that contains its order date. Ignore periods with claim status NA.
Bill status
Meaning
BILLED
An affected period has already been billed or paid. Billing will review these claims
HOLD
An affected period has ended (last day on or before the as-of date) and has not been 
billed
OPEN
No affected period has ended yet
N/A
The payer does not hold claims for signed orders
If the periods of a plan of care differ, BILLED comes before HOLD and HOLD before OPEN. Show the first day of 
the period that gives the status; if both do, show the earlier. Leave it blank for N/A.
8. Physician office. Show the practice name, phone and fax of the physician's primary office in effect on the as-
of date.
9. Layout. Columns in this order:
branch_id, branch_name, mrn, patient_name, payer_class, physician_name, practice_name, 
office_phone, office_fax, order_no, order_type, order_date, list_status, return_reason, first_sent_date, 
last_sent_date, times_sent, age_days, followup_step, bill_status, bill_period_from
Sort by branch, then physician name, then oldest order first, then order number, so that a coordinator can deal 
with all of one office's orders in one call. Patient and physician names keep their present form.
Acceptance

The seven orders in Luz Ramos's e-mail are checked by number and each comes out right.

The line count under 3.2 is reconciled to the line count under the new version, as LIB-01 requires.

Reviewed by Diane Hill; released to the scheduler by Bruce Valdez.
Distribution from the first run
Branch records coordinators (own branch) and area clinical managers, as now. Add Patient Billing, attention 
Frances Sanchez (all branches).
CR-2026-0148  OUTORD-07 Outstanding Physician Orders   |   Page 2
```

## HHREPT\_Data\_Dictionary\_12.2.xlsx

[Open the file](inputs/HHREPT_Data_Dictionary_12.2.xlsx) · Excel workbook, 13 KB

**Sheet: Notes**

| No. | Note |
|---|---|
| 1 | HHREPT is the nightly reporting copy of HomePath Clinical. It is a SQLite file. This dictionary is for application release 12.2, installed April 18, 2026. |
| 2 | The test copy HHREPT\_test\_20260612.db holds Region 3 only, orders entered on or after January 1, 2026, with data through 6:00 p.m. on Friday, June 12, 2026. Names, MRNs and contact details have been replaced. |
| 3 | All dates are text, YYYY-MM-DD. Event times are text, YYYY-MM-DD HH:MM:SS, Eastern time. |
| 4 | Order status, claim status and admission status are as they stood when the extract was taken. The extract does not keep earlier values. |
| 5 | Blank dates in order\_hdr: an order entered before release 12.2 has an empty string where there is no date. An order entered since has NULL. |
| 6 | Order type codes changed with release 12.2. Orders entered before April 18 keep the code they were entered with. See the Order types sheet. |
| 7 | is\_test was added to patient in release 12.2 and is set for every training patient. Training patients created before then also have an MRN beginning ZZ. |
| 8 | When a branch closes, its admissions keep the old branch\_id. branch.merged\_into gives the branch that took over the work. |

**Sheet: Tables**

| Table | Content | Key | Rows in test copy |
|---|---|---|---|
| extract\_info | One row describing the extract | none | 1 |
| branch | Branches | branch\_id | 6 |
| payer | Payers and their billing settings | payer\_id | 8 |
| patient | Patients | patient\_id | 577 |
| admission | One row per admission to service | admission\_id | 577 |
| cert\_period | 60-day certification periods | cert\_id | 770 |
| billing\_period | 30-day billing periods, two to a certification period | period\_id | 1050 |
| physician | Ordering physicians and allowed practitioners | physician\_id | 60 |
| physician\_office | Physician office addresses, past and present | office\_id | 77 |
| order\_type | Order type codes | type\_code | 13 |
| reason | Reason codes for returned and voided orders | reason\_code | 8 |
| order\_hdr | One row per order | order\_no | 2012 |
| order\_event | Every action taken on an order | event\_id | 9757 |

**Sheet: Columns**

| Table | Column | Type | Description |
|---|---|---|---|
| extract\_info | extract\_name | TEXT | Extract |
| extract\_info | app\_release | TEXT | Application release |
| extract\_info | data\_through | TEXT | Date and time of the last data |
| extract\_info | scope | TEXT | What is included |
| extract\_info | masked | TEXT | What has been replaced |
| branch | branch\_id | TEXT | Branch code |
| branch | branch\_name | TEXT | Branch name |
| branch | state | TEXT | State |
| branch | region\_no | INTEGER | Region |
| branch | active | INTEGER | 1 open, 0 closed |
| branch | closed\_date | TEXT | Date closed |
| branch | merged\_into | TEXT | Branch that took over the work of a closed branch; NULL if open |
| payer | payer\_id | INTEGER | Payer |
| payer | payer\_name | TEXT | Payer name |
| payer | payer\_class | TEXT | MCR Medicare, MA Medicare Advantage, MCD Medicaid, COM commercial, VA Veterans Affairs |
| payer | hold\_for\_orders | TEXT | Y if billing holds the claim until orders are signed |
| patient | patient\_id | INTEGER | Patient |
| patient | mrn | TEXT | Medical record number, seven characters; may begin with zero |
| patient | last\_name | TEXT | Last name |
| patient | first\_name | TEXT | First name |
| patient | dob | TEXT | Date of birth |
| patient | sex | TEXT | F or M |
| patient | is\_test | INTEGER | 1 training patient, 0 real patient |
| admission | admission\_id | INTEGER | Admission |
| admission | patient\_id | INTEGER | Patient |
| admission | branch\_id | TEXT | Branch code |
| admission | service\_line | TEXT | HH home health, HSP hospice |
| admission | payer\_id | INTEGER | Payer |
| admission | soc\_date | TEXT | Start of care |
| admission | discharge\_date | TEXT | NULL if not discharged |
| admission | status | TEXT | A active, D discharged, N non-admit (seen but not taken under care) |
| cert\_period | cert\_id | INTEGER | Certification period |
| cert\_period | admission\_id | INTEGER | Admission |
| cert\_period | cert\_no | INTEGER | 1 for the first certification, then 2, 3 and so on |
| cert\_period | cert\_from | TEXT | First day of the period |
| cert\_period | cert\_to | TEXT | Day 60 of the period |
| billing\_period | period\_id | INTEGER | Billing period |
| billing\_period | cert\_id | INTEGER | Certification period |
| billing\_period | period\_no | INTEGER | 1 or 2 within the certification period |
| billing\_period | period\_from | TEXT | First day of the period |
| billing\_period | period\_to | TEXT | Last day of the period. Shortened to the discharge date if the patient is discharged during the period |
| billing\_period | claim\_status | TEXT | See Codes. Periods exist only for home health admissions whose payer has hold\_for\_orders = Y |
| billing\_period | billed\_date | TEXT | Date the final claim was released; NULL if not billed |
| physician | physician\_id | INTEGER | Physician |
| physician | last\_name | TEXT | Last name |
| physician | first\_name | TEXT | First name |
| physician | credential | TEXT | MD, DO, NP or PA-C |
| physician | npi\_last4 | TEXT | Last four digits only in the test copy |
| physician | active | INTEGER | 1 active |
| physician\_office | office\_id | INTEGER | Office |
| physician\_office | physician\_id | INTEGER | Physician |
| physician\_office | practice\_name | TEXT | Practice name |
| physician\_office | city | TEXT | City |
| physician\_office | state | TEXT | State |
| physician\_office | phone | TEXT | Telephone |
| physician\_office | fax | TEXT | Fax |
| physician\_office | is\_primary | INTEGER | 1 primary office, 0 other location. Each physician has exactly one primary office in effect on any date |
| physician\_office | eff\_from | TEXT | First day the office is in effect |
| physician\_office | eff\_to | TEXT | Last day in effect; 9999-12-31 if still current |

… (28 more rows in the original file)

**Sheet: Codes**

| Field | Code | Meaning |
|---|---|---|
| order\_hdr.status\_code | DR | Draft; the clinician has not approved it |
| order\_hdr.status\_code | RS | Approved and ready to send |
| order\_hdr.status\_code | SN | Sent to the physician |
| order\_hdr.status\_code | RT | Returned unsigned by the physician |
| order\_hdr.status\_code | RC | Received back signed, waiting for the quality check |
| order\_hdr.status\_code | CM | Complete |
| order\_hdr.status\_code | VD | Void |
| order\_event.event\_code | CRT | Created |
| order\_event.event\_code | APV | Approved by the clinician |
| order\_event.event\_code | SNT | Sent to the physician for the first time |
| order\_event.event\_code | RSN | Sent to the physician again |
| order\_event.event\_code | RMD | Automatic reminder from the physician portal. The order itself is not sent again |
| order\_event.event\_code | RTN | Returned unsigned |
| order\_event.event\_code | RCV | Received back signed |
| order\_event.event\_code | QAC | Quality check complete |
| order\_event.event\_code | VOI | Voided |
| billing\_period.claim\_status | NB | Not billed |
| billing\_period.claim\_status | HD | Not billed; held by hand by a biller |
| billing\_period.claim\_status | BL | Billed |
| billing\_period.claim\_status | PD | Paid |
| billing\_period.claim\_status | NA | No claim: the patient was discharged before the period began |

**Sheet: Order types**

| Code | Description | Category | Signature required | In use from | In use to | Replaced by |
|---|---|---|---|---|---|---|
| 485 | Plan of care (485) - certification or recertification | POC | Y | 2012-01-01 | 2026-04-17 | POCC / POCR |
| 485A | Plan of care (485) - addendum | POC | Y | 2012-01-01 | 2026-04-17 | POCA |
| SUP | Supplemental order | INT | Y | 2012-01-01 | 2026-04-17 | ROC / DCO / WND |
| PN | Physician notification | NOT | N | 2012-01-01 | 2026-04-17 | PNT |
| VO | Verbal or telephone order | INT | Y | 2012-01-01 | 9999-12-31 |   |
| MR | Medication profile - copy to physician | NOT | N | 2015-07-01 | 9999-12-31 |   |
| POCC | Plan of care - certification | POC | Y | 2026-04-18 | 9999-12-31 |   |
| POCR | Plan of care - recertification | POC | Y | 2026-04-18 | 9999-12-31 |   |
| POCA | Plan of care - addendum | POC | Y | 2026-04-18 | 9999-12-31 |   |
| ROC | Resumption of care order | INT | Y | 2026-04-18 | 9999-12-31 |   |
| DCO | Discharge order | INT | Y | 2026-04-18 | 9999-12-31 |   |
| WND | Wound care order | INT | Y | 2026-04-18 | 9999-12-31 |   |
| PNT | Physician notification | NOT | N | 2026-04-18 | 9999-12-31 |   |

## HHREPT\_test\_20260612.db

[Open the file](inputs/HHREPT_test_20260612.db) · SQLite database, 976 KB

**Table: extract\_info** (1 rows)

| extract\_name | app\_release | data\_through | scope | masked |
|---|---|---|---|---|
| HHREPT | HomePath Clinical 12.2 | 2026-06-12 18:00:00 | Region 3 branches; orders entered on or after 2026-01-01 | Patient and physician names, contact details and MRNs replaced |

**Table: branch** (6 rows)

| branch\_id | branch\_name | state | region\_no | active | closed\_date | merged\_into |
|---|---|---|---|---|---|---|
| VAL | Valdosta | GA | 3 | 1 |   |   |
| TIF | Tifton | GA | 3 | 1 |   |   |
| THO | Thomasville | GA | 3 | 1 |   |   |
| WAY | Waycross | GA | 3 | 1 |   |   |
| LKC | Lake City | FL | 3 | 1 |   |   |
| HOM | Homerville | GA | 3 | 0 | 2026-04-30 | VAL |

**Table: payer** (8 rows)

| payer\_id | payer\_name | payer\_class | hold\_for\_orders |
|---|---|---|---|
| 101 | Medicare Part A/B | MCR | Y |
| 204 | Blue Heron Medicare Advantage HMO | MA | Y |
| 207 | SunCoast Senior Advantage PPO | MA | Y |
| 310 | Georgia Medicaid | MCD | N |
| 312 | Florida Medicaid | MCD | N |
| 405 | Commercial - Pinnacle Employers Plan | COM | N |
| 406 | Commercial - Southern Trades Health Fund | COM | N |
| 501 | VA Community Care | VA | Y |

**Table: patient** (577 rows)

| patient\_id | mrn | last\_name | first\_name | dob | sex | is\_test |
|---|---|---|---|---|---|---|
| 50001 | 0370285 | Pecan | Rocky | 1935-09-06 | F | 0 |
| 50002 | 0220973 | Ivy | Robin | 1959-05-03 | F | 0 |
| 50003 | 0361326 | Walnut | Haven | 1954-08-03 | F | 0 |
| 50004 | 0156963 | Sage | Cliff | 1940-01-26 | M | 0 |
| 50005 | 0319816 | Tansy | Brook | 1961-05-10 | F | 0 |
| 50006 | 0290166 | Poplar | Slate | 1952-07-16 | M | 0 |
| 50007 | 0201707 | Hazel | Slate | 1935-10-08 | M | 0 |
| 50008 | 0237041 | Heather | Beryl | 1934-04-04 | M | 0 |
| 50009 | 0372801 | Hazel | Robin | 1944-11-05 | M | 0 |
| 50010 | 0186523 | Clover | Stone | 1952-08-14 | F | 0 |
| 50011 | 0333585 | Olive | Brook | 1945-04-20 | M | 0 |
| 50012 | 0369457 | Sorrel | Stone | 1943-07-19 | M | 0 |
| 50013 | 0024010 | Maple | Stone | 1948-02-07 | F | 0 |
| 50014 | 0227223 | Myrtle | Beryl | 1934-09-23 | F | 0 |
| 50015 | 0336275 | Myrtle | Sandy | 1934-10-24 | M | 0 |

… (562 more rows in the original file)

**Table: admission** (577 rows)

| admission\_id | patient\_id | branch\_id | service\_line | payer\_id | soc\_date | discharge\_date | status |
|---|---|---|---|---|---|---|---|
| 80001 | 50001 | VAL | HH | 405 | 2026-02-02 | 2026-03-13 | D |
| 80002 | 50002 | VAL | HH | 101 | 2025-12-23 |   | A |
| 80003 | 50003 | VAL | HH | 101 | 2026-04-01 |   | A |
| 80004 | 50004 | VAL | HH | 101 | 2026-01-12 | 2026-04-16 | D |
| 80005 | 50005 | VAL | HH | 101 | 2025-12-22 | 2026-01-23 | D |
| 80006 | 50006 | VAL | HH | 204 | 2025-10-22 | 2025-11-06 | D |
| 80007 | 50007 | VAL | HH | 101 | 2026-02-19 |   | A |
| 80008 | 50008 | VAL | HH | 101 | 2026-04-06 | 2026-04-26 | D |
| 80009 | 50009 | VAL | HH | 207 | 2026-06-05 |   | A |
| 80010 | 50010 | VAL | HH | 406 | 2026-01-14 | 2026-04-26 | D |
| 80011 | 50011 | VAL | HH | 101 | 2026-05-25 | 2026-06-10 | D |
| 80012 | 50012 | VAL | HH | 207 | 2026-05-19 |   | A |
| 80013 | 50013 | VAL | HH | 207 | 2026-05-04 |   | A |
| 80014 | 50014 | VAL | HH | 101 | 2025-12-15 | 2026-02-13 | D |
| 80015 | 50015 | VAL | HH | 101 | 2025-11-21 | 2026-01-06 | D |

… (562 more rows in the original file)

**Table: cert\_period** (770 rows)

| cert\_id | admission\_id | cert\_no | cert\_from | cert\_to |
|---|---|---|---|---|
| 90001 | 80001 | 1 | 2026-02-02 | 2026-04-02 |
| 90002 | 80002 | 1 | 2025-12-23 | 2026-02-20 |
| 90003 | 80002 | 2 | 2026-02-21 | 2026-04-21 |
| 90004 | 80002 | 3 | 2026-04-22 | 2026-06-20 |
| 90005 | 80003 | 1 | 2026-04-01 | 2026-05-30 |
| 90006 | 80003 | 2 | 2026-05-31 | 2026-07-29 |
| 90007 | 80004 | 1 | 2026-01-12 | 2026-03-12 |
| 90008 | 80004 | 2 | 2026-03-13 | 2026-05-11 |
| 90009 | 80005 | 1 | 2025-12-22 | 2026-02-19 |
| 90010 | 80006 | 1 | 2025-10-22 | 2025-12-20 |
| 90011 | 80007 | 1 | 2026-02-19 | 2026-04-19 |
| 90012 | 80007 | 2 | 2026-04-20 | 2026-06-18 |
| 90013 | 80008 | 1 | 2026-04-06 | 2026-06-04 |
| 90014 | 80009 | 1 | 2026-06-05 | 2026-08-03 |
| 90015 | 80010 | 1 | 2026-01-14 | 2026-03-14 |

… (755 more rows in the original file)

**Table: billing\_period** (1,050 rows)

| period\_id | cert\_id | period\_no | period\_from | period\_to | claim\_status | billed\_date |
|---|---|---|---|---|---|---|
| 200001 | 90002 | 1 | 2025-12-23 | 2026-01-21 | BL | 2026-01-28 |
| 200002 | 90002 | 2 | 2026-01-22 | 2026-02-20 | PD | 2026-03-02 |
| 200003 | 90003 | 1 | 2026-02-21 | 2026-03-22 | PD | 2026-03-30 |
| 200004 | 90003 | 2 | 2026-03-23 | 2026-04-21 | PD | 2026-05-04 |
| 200005 | 90004 | 1 | 2026-04-22 | 2026-05-21 | NB |   |
| 200006 | 90004 | 2 | 2026-05-22 | 2026-06-20 | NB |   |
| 200007 | 90005 | 1 | 2026-04-01 | 2026-04-30 | PD | 2026-05-07 |
| 200008 | 90005 | 2 | 2026-05-01 | 2026-05-30 | BL | 2026-06-05 |
| 200009 | 90006 | 1 | 2026-05-31 | 2026-06-29 | NB |   |
| 200010 | 90006 | 2 | 2026-06-30 | 2026-07-29 | NB |   |
| 200011 | 90007 | 1 | 2026-01-12 | 2026-02-10 | PD | 2026-02-16 |
| 200012 | 90007 | 2 | 2026-02-11 | 2026-03-12 | PD | 2026-03-23 |
| 200013 | 90008 | 1 | 2026-03-13 | 2026-04-11 | PD | 2026-05-08 |
| 200014 | 90008 | 2 | 2026-04-12 | 2026-04-16 | PD | 2026-05-06 |
| 200015 | 90009 | 1 | 2025-12-22 | 2026-01-20 | PD | 2026-01-28 |

… (1,035 more rows in the original file)

**Table: physician** (60 rows)

| physician\_id | last\_name | first\_name | credential | npi\_last4 | active |
|---|---|---|---|---|---|
| 3001 | Merlin | Jet | MD | 0654 | 1 |
| 3002 | Towhee | Vale | MD | 0225 | 1 |
| 3003 | Curlew | Vale | NP | 4504 | 1 |
| 3004 | Willet | Jasper | MD | 7076 | 1 |
| 3005 | Ibis | May | MD | 1446 | 1 |
| 3006 | Martin | Eddy | MD | 9714 | 1 |
| 3007 | Wren | Coral | MD | 9965 | 1 |
| 3008 | Skimmer | Penny | DO | 3492 | 1 |
| 3009 | Egret | River | MD | 2990 | 1 |
| 3010 | Linnet | Glen | MD | 2532 | 1 |
| 3011 | Phoebe | Topaz | MD | 6315 | 1 |
| 3012 | Thrush | Amber | MD | 3003 | 1 |
| 3013 | Whimbrel | Heath | NP | 2600 | 1 |
| 3014 | Rail | Sandy | DO | 7850 | 1 |
| 3015 | Killdeer | Star | PA-C | 0260 | 1 |

… (45 more rows in the original file)

**Table: physician\_office** (77 rows)

| office\_id | physician\_id | practice\_name | city | state | phone | fax | is\_primary | eff\_from | eff\_to |
|---|---|---|---|---|---|---|---|---|---|
| 7001 | 3001 | Live Oak Street Cardiology | Valdosta | GA | 229-555-0101 | 229-555-0102 | 1 | 2016-01-01 | 9999-12-31 |
| 7002 | 3002 | Longleaf Orthopedics | Quitman | GA | 229-555-0103 | 229-555-0104 | 1 | 2022-01-01 | 2026-02-14 |
| 7003 | 3002 | Alapaha Road Medical Associates | Valdosta | GA | 229-555-0105 | 229-555-0106 | 1 | 2026-02-15 | 9999-12-31 |
| 7004 | 3003 | Sandhill Orthopedics | Hahira | GA | 229-555-0107 | 229-555-0108 | 1 | 2019-01-01 | 9999-12-31 |
| 7005 | 3004 | Live Oak Street Cardiology | Quitman | GA | 229-555-0109 | 229-555-0110 | 1 | 2018-01-01 | 9999-12-31 |
| 7006 | 3005 | Wiregrass Wound and Vascular | Valdosta | GA | 229-555-0111 | 229-555-0112 | 1 | 2024-01-01 | 9999-12-31 |
| 7007 | 3005 | Magnolia Park Primary Care | Quitman | GA | 229-555-0113 | 229-555-0114 | 0 | 2024-07-01 | 9999-12-31 |
| 7008 | 3006 | Magnolia Park Family Medicine | Valdosta | GA | 229-555-0115 | 229-555-0116 | 1 | 2017-01-01 | 9999-12-31 |
| 7009 | 3007 | Longleaf Internal Medicine | Hahira | GA | 229-555-0117 | 229-555-0118 | 1 | 2018-01-01 | 9999-12-31 |
| 7010 | 3008 | Plantation Trail Family Medicine | Quitman | GA | 229-555-0119 | 229-555-0120 | 1 | 2022-01-01 | 9999-12-31 |
| 7011 | 3009 | Blackwater Cardiology | Valdosta | GA | 229-555-0121 | 229-555-0122 | 1 | 2021-01-01 | 9999-12-31 |
| 7012 | 3010 | Okefenokee Medical Associates | Quitman | GA | 229-555-0123 | 229-555-0124 | 1 | 2017-01-01 | 9999-12-31 |
| 7013 | 3011 | Suwannee Primary Care | Valdosta | GA | 229-555-0125 | 229-555-0126 | 1 | 2020-01-01 | 9999-12-31 |
| 7014 | 3012 | Longleaf Family Medicine | Quitman | GA | 229-555-0127 | 229-555-0128 | 1 | 2017-01-01 | 9999-12-31 |
| 7015 | 3013 | Plantation Trail Orthopedics | Quitman | GA | 229-555-0129 | 229-555-0130 | 1 | 2019-01-01 | 9999-12-31 |

… (62 more rows in the original file)

**Table: order\_type** (13 rows)

| type\_code | description | category | sig\_required | eff\_from | eff\_to | replaced\_by |
|---|---|---|---|---|---|---|
| 485 | Plan of care (485) - certification or recertification | POC | Y | 2012-01-01 | 2026-04-17 | POCC / POCR |
| 485A | Plan of care (485) - addendum | POC | Y | 2012-01-01 | 2026-04-17 | POCA |
| SUP | Supplemental order | INT | Y | 2012-01-01 | 2026-04-17 | ROC / DCO / WND |
| PN | Physician notification | NOT | N | 2012-01-01 | 2026-04-17 | PNT |
| VO | Verbal or telephone order | INT | Y | 2012-01-01 | 9999-12-31 |   |
| MR | Medication profile - copy to physician | NOT | N | 2015-07-01 | 9999-12-31 |   |
| POCC | Plan of care - certification | POC | Y | 2026-04-18 | 9999-12-31 |   |
| POCR | Plan of care - recertification | POC | Y | 2026-04-18 | 9999-12-31 |   |
| POCA | Plan of care - addendum | POC | Y | 2026-04-18 | 9999-12-31 |   |
| ROC | Resumption of care order | INT | Y | 2026-04-18 | 9999-12-31 |   |
| DCO | Discharge order | INT | Y | 2026-04-18 | 9999-12-31 |   |
| WND | Wound care order | INT | Y | 2026-04-18 | 9999-12-31 |   |
| PNT | Physician notification | NOT | N | 2026-04-18 | 9999-12-31 |   |

**Table: reason** (8 rows)

| reason\_code | reason\_group | description |
|---|---|---|
| R01 | RETURN | Wrong physician |
| R02 | RETURN | Not under this physician's care |
| R03 | RETURN | Changes requested by physician |
| R04 | RETURN | Incomplete - missing frequency or duration |
| R05 | RETURN | Illegible or incomplete transmission |
| V01 | VOID | Entered in error |
| V02 | VOID | Duplicate order |
| V03 | VOID | Replaced by corrected order |

**Table: order\_hdr** (2,012 rows)

| order\_no | admission\_id | cert\_id | physician\_id | type\_code | order\_date | status\_code | received\_date | signature\_date | void\_date | entered\_by |
|---|---|---|---|---|---|---|---|---|---|---|
| 4416022 | 80017 | 90025 | 3010 | 485 | 2026-01-01 | CM | 2026-03-16 | 2026-03-14 |   | val02 |
| 4416023 | 80045 | 90064 | 3014 | VO | 2026-01-01 | CM | 2026-01-12 | 2026-01-11 |   | val07 |
| 4416024 | 80059 | 90085 | 3011 | 485 | 2026-01-01 | CM | 2026-01-07 | 2026-01-05 |   | val02 |
| 4416025 | 80077 | 90112 | 3001 | 485 | 2026-01-01 | CM | 2026-05-01 | 2026-04-30 |   | val07 |
| 4416026 | 80165 | 90233 | 3016 | 485 | 2026-01-01 | CM | 2026-01-22 | 2026-01-21 |   | tif05 |
| 4416027 | 80186 | 90258 | 3026 | VO | 2026-01-01 | CM | 2026-01-06 | 2026-01-04 |   | tif02 |
| 4416030 | 80222 | 90308 | 3019 | PN | 2026-01-01 | CM |   |   |   | tif07 |
| 4416032 | 80274 | 90374 | 3037 | 485A | 2026-01-01 | CM | 2026-01-19 | 2026-01-19 |   | tho05 |
| 4416033 | 80274 | 90374 | 3037 | VO | 2026-01-01 | CM | 2026-01-06 | 2026-01-06 |   | tho11 |
| 4416035 | 80274 | 90374 | 3037 | VO | 2026-01-01 | CM | 2026-01-05 | 2026-01-04 |   | tho05 |
| 4416038 | 80322 | 90436 | 3030 | VO | 2026-01-01 | CM | 2026-01-19 | 2026-01-19 |   | tho11 |
| 4416040 | 80403 | 90538 | 3039 | VO | 2026-01-01 | CM | 2026-01-12 | 2026-01-12 |   | way07 |
| 4416043 | 80099 | 90143 | 3010 | 485 | 2026-01-02 | CM | 2026-01-07 | 2026-01-05 |   | val05 |
| 4416044 | 80108 | 90154 | 3010 | SUP | 2026-01-02 | CM | 2026-03-12 | 2026-03-11 |   | val07 |
| 4416046 | 80118 | 90169 | 3007 | 485 | 2026-01-02 | CM | 2026-01-09 | 2026-01-09 |   | val05 |

… (1,997 more rows in the original file)

**Table: order\_event** (9,757 rows)

| event\_id | order\_no | event\_code | event\_ts | channel | reason\_code | user\_id |
|---|---|---|---|---|---|---|
| 1100001 | 4416026 | CRT | 2026-01-01 10:54:34 |   |   | tif05 |
| 1100002 | 4416027 | CRT | 2026-01-01 11:26:37 |   |   | tif02 |
| 1100003 | 4416023 | CRT | 2026-01-01 11:28:16 |   |   | val07 |
| 1100004 | 4416024 | CRT | 2026-01-01 12:11:28 |   |   | val02 |
| 1100005 | 4416035 | CRT | 2026-01-01 13:02:26 |   |   | tho05 |
| 1100006 | 4416022 | CRT | 2026-01-01 13:06:24 |   |   | val02 |
| 1100007 | 4416040 | CRT | 2026-01-01 13:11:28 |   |   | way07 |
| 1100008 | 4416038 | CRT | 2026-01-01 13:23:01 |   |   | tho11 |
| 1100009 | 4416033 | CRT | 2026-01-01 14:09:58 |   |   | tho11 |
| 1100010 | 4416032 | CRT | 2026-01-01 14:14:29 |   |   | tho05 |
| 1100011 | 4416030 | CRT | 2026-01-01 14:45:24 |   |   | tif07 |
| 1100012 | 4416025 | CRT | 2026-01-01 15:33:18 |   |   | val07 |
| 1100013 | 4416035 | APV | 2026-01-01 16:41:17 |   |   | tho11 |
| 1100014 | 4416024 | APV | 2026-01-01 16:46:27 |   |   | val02 |
| 1100015 | 4416033 | APV | 2026-01-01 17:03:34 |   |   | tho05 |

… (9,742 more rows in the original file)

## HIM-410\_Physician\_Order\_Tracking.pdf

[Open the file](inputs/HIM-410_Physician_Order_Tracking.pdf) · PDF, 45 KB

```
--- page 1 of 2 ---
Alapaha Home Health and Hospice
HIM-410  Physician Order Tracking
Policy owner
Director, Health Information Management
Applies to
All home health branches
Effective
October 1, 2025 (replaces the issue of January 1, 2023)
Next review
October 2026
1. Purpose
To see that every physician order is signed, dated and filed promptly, and that no final claim goes to a payer 
that requires signed orders until they are on file.
2. Definitions
Order date. The calendar date of the order as recorded in HomePath.
Age. Calendar days from the order date, which is day 0, to the date of the list. Sending an order again, or 
having it returned, does not change its order date or restart its age.
Completed order. A signed order that shows the date of the physician's signature. An order signed without a 
date is not complete.
3. Follow-up schedule
The step is set by age alone and applies to every outstanding order, whatever its status.
Step
Age in days
Action
Responsible
0
0 to 6
Send the order by the next business day after approval. 
No further action
Branch records coordinator
1
7 to 13
Call the physician's office; confirm the order was 
received
Branch records coordinator
2
14 to 20
Call again and resend
Branch records coordinator
3
21 to 29
Contact the physician or office manager directly
Branch clinical manager
4
30 and over
Refer to the medical director; weekly report until signed
Area clinical manager
4. Orders returned by the physician
The branch corrects and resends a returned order within three business days. Where the order went to the 
wrong physician, the coordinator changes the physician on the order before it is sent again.
5. Orders signed without a date
Staff do not supply the missing date. The order goes back to the physician's office to be dated, and stays on the 
outstanding list until it is.
6. Discharged patients
Discharge does not end follow-up. Orders for discharged patients are followed on the same schedule.
HIM-410  Physician Order Tracking   Effective October 1, 2025   |   Page 1

--- page 2 of 2 ---
7. The outstanding orders list
The list is produced each Monday from query OUTORD-07, using data through the previous Friday. 
Coordinators work the list for their branch by the end of Wednesday. Hospice orders are followed under HIM-
415.
HIM-410  Physician Order Tracking   Effective October 1, 2025   |   Page 2
```

## LIB-01\_Query\_Library\_Standard.pdf

[Open the file](inputs/LIB-01_Query_Library_Standard.pdf) · PDF, 49 KB

```
--- page 1 of 2 ---
Alapaha Home Health and Hospice
LIB-01  Query Library Standard
This standard applies to every query kept in the Clinical Information Systems query library and run by the 
report scheduler against the HHREPT extract.
1. What makes up a release
Item
File name
Query script
<query ID>_v<version>.sql
Test output, all branches
<query ID>_v<version>_test_<as-of date as YYYYMMDD>.xlsx
Library record
<query ID>_v<version>_record.docx
2. Version numbers
A change to the output columns or to which records are listed takes the next whole number (3.2 to 4.0). Any 
other change takes the next decimal.
3. Header block
Every script opens with the header block used across the library: query ID, title, version, status, owner, author, 
effective date, source, parameters, output and the full revision history. New entries in the history give the 
change request number. Status is "Pending approval" until the librarian releases the query. The effective date 
is the first scheduled run.
4. Writing the query

One SELECT statement. Common table expressions are allowed. No temporary tables, views, or statements 
that change data.

SQLite syntax. The scheduler runs version 3.40.

Explicit JOIN syntax, with the join condition beside the table it belongs to.

No clock functions such as date('now'). The as-of date is always a parameter, so that a past list can be run 
again.

Where a lookup table carries a rule (for example, whether an order type needs a signature), use the table. 
Do not list the codes in the script.

A short comment on each rule, giving the change request item it comes from.

Column names in lower case, exactly as the change request gives them. Dates as YYYY-MM-DD.
5. Parameters
Name
Type
Use
:as_of_date
Text, YYYY-MM-DD
Required. The date the extract runs through
:branch_id
Text
One branch, after any branch merger has been applied. NULL 
gives all branches
LIB-01  Query Library Standard   Issue 5, February 2, 2026   |   Page 1

--- page 2 of 2 ---
6. Testing
Run the present version and the new version on the same test extract for the same as-of date. Where an older 
version reads the clock, put the as-of date in its place for the test; the library copy is not changed. Record:

The number of lines from each version.

A reconciliation from one to the other: lines removed and lines added, with a count for each change 
request item that accounts for them. Where more than one item applies to a line, count it once, under the 
lowest item number. A repeated line is counted under the item that removes repeats; what is left is then 
counted order by order.

A check that the key (for example, the order number) does not repeat.

The result for each case named in the change request.

Totals that the user department can check against its own work, such as lines by branch and by status.
7. Library record
Each query has one library record. For a new version, bring the whole record up to date; do not add a 
supplement. Keep the section headings and the complete revision history. The test evidence is that of the new 
version only. Leave the approval lines for the people who sign them.
8. Archive
On release, the librarian moves the previous script and record to the archive unchanged and marks them 
Retired. Retired versions are kept for ten years so that any past list can be explained.
LIB-01  Query Library Standard   Issue 5, February 2, 2026   |   Page 2
```

## OUTORD-07\_v3.2.sql

[Open the file](inputs/OUTORD-07_v3.2.sql) · SQL code, 3 KB

```
/* =====================================================================
   QUERY ID     : OUTORD-07
   TITLE        : Outstanding Physician Orders
   VERSION      : 3.2
   STATUS       : Active
   OWNER        : Health Information Management
   AUTHOR       : A. Jenkins
   EFFECTIVE    : 2023-03-06
   SOURCE       : HHREPT reporting extract
   PARAMETERS   : none
   OUTPUT       : one line per outstanding order, by branch
   ---------------------------------------------------------------------
   REVISION HISTORY
   1.0  2018-08-20  L. Stevens   First release
   2.0  2020-01-06  L. Stevens   Physician fax added; 485 addendum included
   3.0  2021-11-15  A. Jenkins   Moved to HHREPT extract; aging groups added
   3.1  2022-06-13  A. Jenkins   ZZ training records removed
   3.2  2023-03-06  A. Jenkins   Hospice orders moved to HSPORD-02
   ===================================================================== */
SELECT b.branch_id,
       b.branch_name,
       p.mrn,
       p.last_name || ', ' || p.first_name                     AS patient_name,
       d.last_name || ', ' || d.first_name || ', ' || d.credential AS physician_name,
       f.practice_name,
       f.phone                                                 AS office_phone,
       f.fax                                                   AS office_fax,
       o.order_no,
       CASE o.type_code
            WHEN '485'  THEN 'Plan of care'
            WHEN '485A' THEN 'Plan of care addendum'
            WHEN 'VO'   THEN 'Verbal order'
            WHEN 'SUP'  THEN 'Supplemental order'
       END                                                     AS order_type,
       o.order_date,
       date(e.event_ts)                                        AS sent_date,
       CAST(julianday(date('now','localtime'))
            - julianday(date(e.event_ts)) AS INTEGER)          AS days_out,
       CASE WHEN julianday(date('now','localtime')) - julianday(date(e.event_ts)) <= 30 THEN '0-30'
            WHEN julianday(date('now','localtime')) - julianday(date(e.event_ts)) <= 60 THEN '31-60'
            ELSE 'Over 60'
       END                                                     AS aging_group
FROM   order_hdr o,
       admission a,
       patient p,
       branch b,
       physician d,
       physician_office f,
       order_event e
WHERE  a.admission_id = o.admission_id
AND    p.patient_id   = a.patient_id
AND    b.branch_id    = a.branch_id
AND    d.physician_id = o.physician_id
AND    f.physician_id = d.physician_id
AND    e.order_no     = o.order_no
AND    b.active       = 1
AND    a.service_line = 'HH'
AND    a.status       = 'A'
AND    p.mrn NOT LIKE 'ZZ%'
AND    o.type_code IN ('485','485A','VO','SUP')
AND    o.status_code  = 'SN'
AND    e.event_code IN ('SNT','RSN')
ORDER BY b.branch_id, days_out DESC;
```

## OUTORD-07\_v3.2\_record.docx

[Open the file](inputs/OUTORD-07_v3.2_record.docx) · Word document, 39 KB

**Alapaha Home Health and Hospice**

**Library Record OUTORD-07 Version 3.2**

#### 1. Identification

| **Query ID**       | OUTORD-07                                    |
|--------------------|----------------------------------------------|
| **Title**          | Outstanding Physician Orders                 |
| **Version**        | 3.2                                          |
| **Status**         | Active                                       |
| **Owner**          | Health Information Management                |
| **Author**         | Arthur Jenkins, Clinical Information Systems |
| **Effective**      | March 6, 2023                                |
| **Change request** | CR-2023-0031                                 |
| **Script file**    | OUTORD-07_v3.2.sql                           |

#### 2. Purpose and users

Lists home health orders that have been sent to a physician and not returned signed, so that branch records coordinators can follow them up. Billing refers to the list before releasing final claims.

#### 3. Parameters

None. The query uses the current date.

#### 4. Source tables

| **Table**        | **Used for**                           |
|------------------|----------------------------------------|
| order_hdr        | Order number, type, date, status       |
| order_event      | Sent and resent dates                  |
| admission        | Branch, service line, admission status |
| patient          | MRN and name                           |
| branch           | Branch name                            |
| physician        | Physician name and credential          |
| physician_office | Practice name, phone, fax              |

#### 5. Selection rules

- Home health service line only. Hospice orders are in HSPORD-02.

- Active patients at active branches.

- Order types 485, 485A, VO and SUP.

- Order status SN (sent).

- Training patients, with an MRN beginning ZZ, are left out.

#### 6. Output columns

| **Column**                              | **Content**                                                           |
|-----------------------------------------|-----------------------------------------------------------------------|
| branch_id, branch_name                  | Branch of the admission                                               |
| mrn, patient_name                       | Patient; name as Last, First                                          |
| physician_name                          | Last, First, credential                                               |
| practice_name, office_phone, office_fax | Physician's office                                                    |
| order_no                                | HomePath order number                                                 |
| order_type                              | Plan of care, plan of care addendum, verbal order, supplemental order |
| order_date                              | Date of the order                                                     |
| sent_date                               | Date sent                                                             |
| days_out                                | Days from the sent date to today                                      |
| aging_group                             | 0-30, 31-60, Over 60                                                  |

Sorted by branch, then days out, longest first.

#### 7. Schedule and distribution

| **Run**                                 | **Recipients**                                                              |
|-----------------------------------------|-----------------------------------------------------------------------------|
| Mondays, 5:30 a.m., data through Friday | Branch records coordinators (own branch); area clinical managers (own area) |

#### 8. Test evidence

Run on February 27, 2023 on the Region 3 test extract.

| **Check**                              | **Result** |
|----------------------------------------|------------|
| Lines from version 3.1                 | 207        |
| Less hospice orders moved to HSPORD-02 | 31         |
| Lines from version 3.2                 | 176        |
| Hospice admissions in output           | None       |

#### 9. Revision history

| **Version** | **Date**          | **Author** | **Change**                                  |
|-------------|-------------------|------------|---------------------------------------------|
| 1.0         | August 20, 2018   | L. Stevens | First release                               |
| 2.0         | January 6, 2020   | L. Stevens | Physician fax added; 485 addendum included  |
| 3.0         | November 15, 2021 | A. Jenkins | Moved to HHREPT extract; aging groups added |
| 3.1         | June 13, 2022     | A. Jenkins | ZZ training records removed                 |
| 3.2         | March 6, 2023     | A. Jenkins | Hospice orders moved to HSPORD-02           |

#### 10. Approval

| **Role**                             | **Name**     | **Date**      |
|--------------------------------------|--------------|---------------|
| Owner, Health Information Management | Diane Hill   | March 2, 2023 |
| Query Librarian                      | Bruce Valdez | March 3, 2023 |

## Ramos\_2026-06-15\_Tifton\_examples.eml

[Open the file](inputs/Ramos_2026-06-15_Tifton_examples.eml) · email, 2 KB

```
From: Luz Ramos <lramos@alapahahomehealth.com>
To: Arthur Jenkins <ajenkins@alapahahomehealth.com>
Cc: Diane Hill <dhill@alapahahomehealth.com>
Date: Mon, 15 Jun 2026 09:52:18 -0400
Subject: Outstanding orders list for Tifton, June 15: examples

Arthur,

Diane asked me to send you order numbers rather than just complain, so here are seven from this morning's Tifton list. I checked each one in HomePath.

1. 4419060, Dr. Kite. On the list four times: two lines say 12 days and two say 5 days, and the fax number is different from line to line. The office moved to Tifton in March and 229-555-0172 is the right fax.

2. 4418136, Dr. Shrike. Plan of care for a patient we admitted April 27. Faxed April 29, never signed. Not on the list.

3. 4418901, Dr. Pipit. On twice, 17 days and 7 days. The order was written May 27. I count from May 27.

4. 4419335. This is the trainee record the education team uses. It should not be here.

5. 4417294, Dr. Bittern. The office sent this back to us on Friday because the fax could not be read. Once an order comes back it is not on the list at all, so nobody here knows to fix it unless they saw the fax.

6. 4418625, Dr. Sandpiper. Discharge order. The patient was discharged May 14 and the order is still not signed. Not on the list.

7. 4417890, Dr. Thrasher. The 485 came back May 1 signed with no date. Not on the list, and I had thought it was finished.

We keep a paper tally now to make up for it, and I would be very glad to stop.

Thank you,

Luz Ramos
Branch Records Coordinator, Tifton
Alapaha Home Health and Hospice
229-555-0312
```
