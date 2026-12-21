# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Benchline\_PAI\_File\_Spec\_4.2.pdf

[Open the file](inputs/Benchline_PAI_File_Spec_4.2.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Benchline Software  PAI file specification 4.2  MIA1
Page 1
Benchline MRO
Personnel and Authorization Import (PAI), file specification 4.2
Benchline Software. Site configuration: Palmetto Accessory Overhaul, Inc., Miami. Site code MIA1. Issued January
2026.
1. The file
One text file per run, a full snapshot every time. UTF-8 without a byte-order mark, pipe-delimited, CRLF after every
record including the last. No quoting, no pipes inside values, no spaces before or after a value. Optional fields with no
value are left empty, but the delimiter stays. Dates are YYYYMMDD.
File name: PAI_MIA1_YYYYMMDD.txt, where the date is the as-of date, which is the date of the exports the file was
built from.
Record order: one H record, all P records in ascending EXT_EMP_NO, all A records in ascending USER_ID then
AUTH_CODE, one T record. The file is accepted or rejected whole. One bad record rejects everything.
2. Header (H)
#
Field
Value
1
REC_TYPE
H
2
INTERFACE
PAI
3
VERSION
4.2
4
SITE
MIA1
5
AS_OF_DATE
YYYYMMDD
3. Person (P)
#
Field
Req
Max
Content
1
REC_TYPE
Y
1
P
2
ACTION
Y
1
A = user ID is not in Benchline yet. C = user ID exists.
3
USER_ID
Y
10
Existing Benchline user ID, or a new one built by section 6. Unique in the file.
4
EXT_EMP_NO
Y
6
HR employee number, digits. Unique in the file. Benchline stores it and returns it in
the user export.
5
LAST_NAME
Y
30
As held in HR, accents kept. A suffix follows the last name after one space (Ortiz
Jr).
6
FIRST_NAME
Y
20
As held in HR.
7
SHOP
Y
3
Section 7.
8
ROLE
Y
4
Section 8.
9
SUPERVISOR_ID
N
10
User ID of the supervisor. Must be on a P record in the same file with status A or L.
Leave empty if the supervisor has no such record.
10
STATUS
Y
1
A active, L on leave (login suspended), T left (login closed).
11
HIRE_DATE
Y
8
For a rehire, the latest hire date.
12
EMAIL
Y
60
Lower case.
13
FAA_CERT_TYPE
N
2
AP = A&P, AF = Airframe, PP = Powerplant, RP = Repairman.
14
FAA_CERT_NO
N
12
Required if type is sent.

--- page 2 of 3 ---
Benchline Software  PAI file specification 4.2  MIA1
Page 2
4. Authorization (A)
#
Field
Req
Max
Content
1
REC_TYPE
Y
1
A
2
USER_ID
Y
10
Must be on a P record in the same file with status A or L. Closing a user removes
the authorizations, so send none for status T.
3
AUTH_CODE
Y
6
Site authorization code from your quality matrix. One record per user and code.
4
STATUS
Y
1
C = current on the as-of date. X = lapsed before the as-of date.
5
EFF_DATE
Y
8
Date the authorization took effect.
6
EXP_DATE
N
8
Last day it is good. Empty if it does not expire.
5. Trailer (T)
#
Field
Value
1
REC_TYPE
T
2
P_COUNT
Number of P records
3
A_COUNT
Number of A records
4
HASH_TOTAL
Sum of EXT_EMP_NO over all P records
6. New user IDs
First letter of the first name plus the last name, in capitals, letters A to Z only (accents, spaces, hyphens, apostrophes
and suffixes dropped), cut to 10 characters. If that ID is already in the user table or already used in the file, put 2 on the
end, then 3 and so on, cutting the name so the whole ID still fits in 10. Where several new users are in one file, build
IDs in EXT_EMP_NO order.
7. Shop codes at MIA1
Code
Shop
HYD
Hydraulics
PNE
Pneumatics
ELE
Electrical and avionics accessories
WHB
Wheels and brakes
MCH
Machine shop
SPR
Special processes
TDC
Teardown and cleaning
QAI
Quality and inspection
STR
Stores, shipping and receiving
ENG
Engineering
PPC
Production planning and control
OFC
Office, anyone outside the shops

--- page 3 of 3 ---
Benchline Software  PAI file specification 4.2  MIA1
Page 3
8. Role codes
Code
Who it is for
TRNE
Trainees, helpers and apprentices
TECH
Anyone who does and records work at a bench, machine or process line, all grades: component technicians,
machinists, process and NDT technicians, painters
LEAD
Lead technicians
SUPV
Production shop supervisors and shop managers
INSP
Inspection and quality staff, all grades up to director, including auditors and training
STOR
Stores, shipping and receiving staff, all grades including leads and manager
ENGR
Engineering and technical publications, all grades
PLAN
Production planners and expediters, all grades
VIEW
Read only. Everyone in shop OFC
9. Example
Layout only. These are not your people.
H|PAI|4.2|XXX9|20251103
P|C|HSTROM|200114|Strom|Helga|HYD|SUPV||A|20090511|helga.strom@example.com|AP|2990017
P|A|PADEYEMI|200871|Adeyemi Jr|Paul|HYD|TECH|HSTROM|A|20251020|paul.adeyemi@example.com||
A|HSTROM|HYD|C|20250114|20260131
A|HSTROM|KIT|C|20190322|
T|2|2|400985
```

## Kickoff\_Notes\_2026-02-05.docx

[Open the file](inputs/Kickoff_Notes_2026-02-05.docx) · Word document, 38 KB

#### Sign-Off Control interface: kickoff notes

Thursday, February 5, 2026, 10:00, Quality conference room  
Present: Donna Chavez (Quality), Arthur Le (IT), Sharon Khoury (HR), Abigail Johnson (Training), Thuy Castillo (IT), Roger Patterson (Benchline Software, by phone)  
Notes: Arthur Le

##### Why we are doing this

From March 2, Benchline will refuse a stamp on a work order if the person does not hold a current authorization for that step. Today HR, training and shop records sit in three systems that do not know about each other, and Benchline users are keyed by hand. The nightly interface takes people from Harbor HR and training from CourseLedger and loads both into Benchline.

##### Decisions

1.  **Who owns what.** Harbor HR owns the person: names, status, hire date, cost center, job, supervisor, email, FAA certificate. CourseLedger owns training. Benchline owns user IDs and stamp numbers. If Benchline has a different shop or name from HR, HR wins. An existing user ID never changes, even if the name does.

2.  **Who goes in the file.** Every active or on-leave employee in cost centers 4300 to 4799, with or without a login today, plus anyone else in HR who already has a Benchline login. Former employees go in only if their login is still open, so that Benchline closes it.

3.  **Matching Benchline to HR.** Use EXT_EMP_NO when it is filled. It is blank on every user today and fills after the first load. Otherwise use the badge; HR stores five digits, Benchline drops the leading zeros. If the badge is blank or is not in HR (lost badges get replaced and nobody tells Benchline), use the name. Benchline names are typed in capitals without accents.

4.  **Matching CourseLedger to HR.** The CourseLedger login is the work email. Its Employee ID field is not reliable: blank on accounts opened before 2022. Someone whose last name has changed has two logins, the old one being firstname.formerlastname, and both histories count.

5.  **Rehires.** A rehire gets a new employee number and a new badge, and the old HR record stays as Terminated with the same email. Treat the two as one person under the active number. Training from before carries over.

6.  **Agency technicians.** Not in HR and will not be. Benchline tags them (AGY). They stay hand-maintained and out of the file. Same for the shared terminal logins, the auditor login and Benchline support. List them so Roger knows what is left over.

7.  **Shops.** Cost centers map onto the Benchline shop codes in the spec. Avionics goes under ELE, and so does Instruments (4325), which closed in 2024. Plating & NDT and Paint & Strip both go under SPR. Quality Assurance goes under QAI. Any cost center outside 4300 to 4799 is OFC.

8.  **Running it.** Nightly at 02:00 on PAO-INT01 (Windows Server, Python 3.11 with pandas and openpyxl). The three exports land in one folder at 01:00 under the same names as the samples, with the date changed. The authorization matrix is read from the same folder so Quality can revise it without a code change.

9.  **Export formats.** Harbor HR writes Windows-1252. CourseLedger and Benchline write UTF-8.

##### Dates

| What                                                 | Who    | When             |
|------------------------------------------------------|--------|------------------|
| Matrix Rev F to IT                                   | Donna  | Done             |
| Exports from all three systems, taken the same night | Arthur | Fri Feb 13       |
| First load file, mapping and script to Benchline     | Thuy   | Thu Feb 19, noon |
| Test load                                            | Roger  | Fri Feb 20       |
| Go-live                                              | All    | Mon Mar 2        |

## QF-145-12\_RevF\_Authorization\_Matrix.xlsx

[Open the file](inputs/QF-145-12_RevF_Authorization_Matrix.xlsx) · Excel workbook, 10 KB

**Sheet: Authorizations**

| Palmetto Accessory Overhaul, Inc. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Personnel Authorization Matrix |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Form QF-145-12  Rev F  effective 01/12/2026  Approved: D. Chavez, Director of Quality |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Authorization | HF-100 | RSM-110 | VIS-050 | ESD-130 | KIT-140 | HMT-150 | SUP-160 | FLK-170 | HYD-210 | PNE-211 | ELE-212 | WHB-213 | TST-220 | NDT-230 |
| HYD | Hydraulic component overhaul | X | X |   |   |   |   |   |   | X |   |   |   |   |   |
| PNE | Pneumatic component overhaul | X | X |   |   |   |   |   |   |   | X |   |   |   |   |
| ELE | Electrical / avionics accessory overhaul | X | X |   | X |   |   |   |   |   |   | X |   |   |   |
| WHB | Wheel and brake overhaul | X | X |   |   |   |   |   |   |   |   |   | X |   |   |
| TST | Functional test bench | X | X |   |   |   |   |   |   |   |   |   |   | X |   |
| PT2 | Liquid penetrant inspection, Level II | X | X | X |   |   |   |   |   |   |   |   |   |   | X |
| MT2 | Magnetic particle inspection, Level II | X | X | X |   |   |   |   |   |   |   |   |   |   |   |
| IRC | Receiving inspection | X | X | X |   |   |   | X |   |   |   |   |   |   |   |
| IFN | In-process and final inspection | X | X | X |   |   |   |   |   |   |   |   |   |   |   |
| RTS | Approval for return to service (8130-3) | X | X | X |   |   |   |   |   |   |   |   |   |   |   |
| DGS | Dangerous goods shipment release |   |   |   |   |   | X |   |   |   |   |   |   |   |   |
| FLK | Forklift operation |   |   |   |   |   |   |   | X |   |   |   |   |   |   |
| KIT | Kitting and parts issue |   |   |   |   | X |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Courses**

| Palmetto Accessory Overhaul, Inc. |   |   |   |
|---|---|---|---|
| Qualifying Courses |   |   |   |
| Form QF-145-12  Rev F  effective 01/12/2026  Approved: D. Chavez, Director of Quality |   |   |   |
| Course | Title | Interval (months) | Also accepted |
| HF-100 | Human Factors in Maintenance | 24 | HF-100R; TR-003 |
| RSM-110 | Repair Station &amp; Quality Manual | 24 | RSM-110R; TR-001 |
| VIS-050 | Annual Near Vision Exam | 12 |   |
| ESD-130 | ESD Control | 24 | TR-019 |
| KIT-140 | Kitting &amp; Parts Issue | Initial only |   |
| HMT-150 | Dangerous Goods - Shipper | 24 | HMT-150R |
| SUP-160 | Suspected Unapproved Parts | 24 | TR-022 |
| FLK-170 | Forklift Operator | 36 |   |
| HYD-210 | Hydraulic Component Overhaul | Initial only | TR-041 |
| PNE-211 | Pneumatic Component Overhaul | Initial only | TR-042 |
| ELE-212 | Electrical Accessory Overhaul | Initial only | TR-043 |
| WHB-213 | Wheel &amp; Brake Overhaul | Initial only | TR-044 |
| TST-220 | Test Bench Operation | Initial only |   |
| NDT-230 | Liquid Penetrant Level II | 60 |   |
| NDT-231 | Magnetic Particle Level II | 60 |   |
| INS-310 | Receiving Inspection | 24 | INS-310R |
| INS-320 | In-Process &amp; Final Inspection | 24 | INS-320R; TR-060 |
| RTS-340 | Approval for Return to Service / 8130-3 | 24 | RTS-340R |

**Sheet: Rules**

| Palmetto Accessory Overhaul, Inc. |   |
|---|---|
| Rules for Reading the Matrix |   |
| Form QF-145-12  Rev F  effective 01/12/2026  Approved: D. Chavez, Director of Quality |   |
| 1 | A person holds an authorization once every course marked X has been completed. If any one has never been completed, there is no authorization. |
| 2 | CourseLedger statuses Passed, Completed and Credit count as completed (Credit is outside training accepted by Quality). Failed and Enrolled do not count, and do not cancel an earlier completion. |
| 3 | "Also accepted" codes count the same as the course itself. TR- numbers are the codes used before June 2022; an R suffix is the recurrent version. |
| 4 | Use the most recent completion of each course. A course is good through the last day of the month, the stated number of months after the month it was completed. Example: 24-month course completed 03/08/2024 is good through 03/31/2026. "Initial only" courses do not expire. |
| 5 | The authorization expires on the earliest expiry among its courses. If none of its courses expire, neither does the authorization. |
| 6 | The authorization is effective from the day the person had completed every one of its courses for the first time. Renewals do not change the effective date. |
| 7 | An authorization is lapsed from the day after its expiry date. Lapsed authorizations stay on the record as lapsed until the training is renewed. |
| 8 | Trainees, helpers and apprentices work under supervision and hold no authorizations, whatever courses they have taken. |
| 9 | RTS also requires an FAA certificate on file with HR (A&amp;P, Airframe, Powerplant or Repairman). With the training but no certificate on file, RTS is not issued and the name goes to Quality. |
|   | Revision history |
|   | Rev F  01/12/2026  SUP-160 added to receiving inspection. |
|   | Rev E  03/04/2025  Magnetic particle (MT2) added. |
|   | Rev D  06/01/2022  Course codes changed from TR- numbers. |

## benchline\_users\_20260213.csv

[Open the file](inputs/benchline_users_20260213.csv) · CSV table, 11 KB

| USER\_ID | USER\_NAME | BADGE | EXT\_EMP\_NO | SHOP | STAMP\_NO | LAST\_LOGIN |
|---|---|---|---|---|---|---|
| ABATISTA | BATISTA, ANTHONY | 444 |   | ELE | 104 | 2025-12-02 |
| ABOFILL | BOFILL, ALAIN (AGY) | 90020 |   | ELE | 704 | 2026-01-26 |
| ACAMPBELL | CAMPBELL, ANDRE | 3663 |   | ELE | 394 | 2026-01-02 |
| AECHEVARR2 | ECHEVARRIA, ANDRES | 3572 |   | STR |   | 2026-01-29 |
| AECHEVARRI | ECHEVARRIA, ALEXIS |   |   | STR |   | 2026-01-02 |
| AGALVEZ | GALVEZ, ARIEL | 3754 |   | TDC | 271 | 2026-01-23 |
| AGARCIA | GARCIA, ANTHONY | 712 |   | OFC |   | 2026-01-01 |
| AGONZALEZ | GONZALEZ, ADRIANA | 2570 |   | MCH |   | 2026-01-01 |
| AJARAMILLO | JARAMILLO, ANDRE | 3170 |   | ENG |   | 2025-12-03 |
| AJOHNSON | JOHNSON, ABIGAIL | 905 |   | QAI |   | 2025-12-02 |
| ALE | LE, ARTHUR | 3615 |   | OFC |   | 2026-02-09 |
| ALEYVA | LEYVA, ANTHONY | 608 |   | WHB | 236 | 2026-01-16 |
| ALOPEZ | LOPEZ, ALEXIS |   |   | HYD | 326 | 2025-12-22 |
| AOCONNELL | O'CONNELL, ARIEL | 4121 |   | ELE | 153 | 2026-01-23 |
| APADRON | PADRON, ANDRE | 436 |   | STR |   | 2026-01-30 |
| ASARDINAS2 | SARDINAS, ANGELA | 1680 |   | ELE |   | 2025-12-26 |
| AUDIT | AUDITOR, READ ONLY |   |   | QAI |   | 2026-02-06 |
| BGRANT | GRANT, BRIAN | 3611 |   | ENG |   | 2026-02-06 |
| BLSUPPORT | BENCHLINE SUPPORT |   |   | OFC |   | 2026-02-03 |
| BSANTANA | SANTANA, BRIAN | 4529 |   | MCH | 348 | 2026-01-20 |
| CBETANCOUR | BETANCOURT, CARLOS |   |   | QAI | 285 | 2025-12-01 |
| CDELVALLE | DEL VALLE, CLAUDINE | 3145 |   | ELE | 133 | 2025-12-04 |
| CETIENNE | ETIENNE, CAMILO | 3682 |   | HYD |   | 2025-12-05 |
| CFIGUEROA | FIGUEROA, CARLOS | 1124 |   | MCH | 170 | 2026-01-08 |
| CFONTAINE | FONTAINE, CEDRIC (AGY) | 90023 |   | SPR | 705 | 2026-02-13 |
| CNODARSE | NODARSE, CARLOS | 4103 |   | WHB | 132 | 2025-12-03 |
| CSANCHEZ | SANCHEZ, CAMILO | 939 |   | OFC |   | 2026-02-04 |
| CTOLEDO | TOLEDO, CARLOS | 4791 |   | QAI | 269 | 2025-07-09 |
| CVALDES | VALDES, CARLOS | 3243 |   | QAI | 245 | 2026-01-09 |
| DBENNETT | BENNETT, DENISE | 1866 |   | STR |   | 2025-12-12 |
| DCHAVEZ | CHAVEZ, DONNA | 3780 |   | QAI | 352 | 2025-12-05 |
| DDELGADO | DELGADO, DAYRON | 407 |   | WHB | 267 | 2026-01-15 |
| DGRANT | GRANT, DEVON | 2026 |   | OFC |   | 2026-01-02 |
| DHARRIS | HARRIS, DIANA | 593 |   | SPR | 373 | 2026-01-23 |
| DMUNOZ | MUNOZ, DEVON | 2020 |   | PNE | 385 | 2026-01-02 |
| DNODARSE | NODARSE, DIANA | 2518 |   | ENG |   | 2025-12-11 |
| DOSBORNE | OSBORNE, DIANA | 1671 |   | PNE |   | 2026-01-09 |
| DPEREZSOTO | PEREZ-SOTO, DAVID | 1343 |   | ELE | 171 | 2026-01-23 |
| DPETROV | PETROV, DARNELL | 1355 |   | OFC |   | 2026-01-19 |
| DPRYCE | PRYCE, DEXTER (AGY) | 90017 |   | WHB | 703 | 2026-01-23 |
| DRUIZVEGA | RUIZ-VEGA, DAVID | 4005 |   | WHB | 313 | 2026-01-20 |
| DSALAZAR | SALAZAR, DAYRON | 749 |   | QAI | 325 | 2025-12-25 |
| DTRAN | TRAN, DARNELL | 3390 |   | WHB |   | 2025-12-12 |
| DVELEZ | VELEZ, DIANA | 3052 |   | TDC | 141 | 2025-12-22 |
| DWALKER | WALKER, DAYRON | 2158 |   | MCH | 216 | 2025-12-17 |
| DWRIGHT | WRIGHT, DANIEL | 1521 |   | HYD | 130 | 2026-01-16 |
| EBENNETT | BENNETT, EDUARDO | 1276 |   | STR |   | 2025-12-12 |
| ECOSTA | COSTA, ERNESTO | 3079 |   | STR |   | 2025-12-11 |
| EDAWKINS | DAWKINS, EDWIN | 3092 |   | PNE | 282 | 2026-01-02 |
| EFERREIRA | FERREIRA, EMMANUEL | 1949 |   | HYD | 156 | 2026-01-16 |
| EHODGE | HODGE, EMMANUEL | 1988 |   | QAI | 343 | 2025-11-18 |
| EMACHADO | MACHADO, EDWIN | 3687 |   | PPC |   | 2025-12-26 |
| ERIVERO | RIVERO, ESTEBAN | 1083 |   | QAI | 159 | 2025-12-04 |
| FALMEIDA | ALMEIDA, FELIX | 3644 |   | QAI | 223 | 2026-01-30 |
| FALVAREZ | ALVAREZ, FELICIA | 2176 |   | WHB | 356 | 2026-01-12 |
| FARANGO | ARANGO, FRANCISCO | 4302 |   | WHB | 248 | 2025-12-26 |
| FDELGADO | DELGADO, FELICIA | 4202 |   | QAI | 286 | 2026-01-30 |
| FFRANCOIS | FRANCOIS, FELIX | 2079 |   | HYD | 230 | 2025-12-10 |
| FGIBBS | GIBBS, FELICIA | 2600 |   | HYD | 319 | 2025-12-12 |

… (120 more rows in the original file)

## courseledger\_completions\_20260213.csv

[Open the file](inputs/courseledger_completions_20260213.csv) · CSV table, 312 KB

| Login | Last Name | First Name | Employee ID | Course Code | Course Title | Status | Completion Date | Score | Delivery |
|---|---|---|---|---|---|---|---|---|---|
| abigail.johnson@palmettoaccessory.com | Johnson | Abigail |   | TR-001 | Repair Station &amp; Quality Manual | Passed | 03/08/2019 | 85 | Online |
| abigail.johnson@palmettoaccessory.com | Johnson | Abigail |   | TR-003 | Human Factors in Maintenance | Passed | 03/13/2019 | 100 | Online |
| abigail.johnson@palmettoaccessory.com | Johnson | Abigail |   | TR-003 | Human Factors in Maintenance | Passed | 02/05/2021 | 85 | Online |
| abigail.johnson@palmettoaccessory.com | Johnson | Abigail |   | TR-001 | Repair Station &amp; Quality Manual | Failed | 03/03/2021 | 70 | Online |
| abigail.johnson@palmettoaccessory.com | Johnson | Abigail |   | TR-001 | Repair Station &amp; Quality Manual | Passed | 03/05/2021 | 98 | Online |
| abigail.johnson@palmettoaccessory.com | Johnson | Abigail |   | HF-100R | Human Factors in Maintenance - Recurrent | Passed | 12/21/2022 | 81 | Online |
| abigail.johnson@palmettoaccessory.com | Johnson | Abigail |   | RSM-110R | Repair Station &amp; Quality Manual - Recurrent | Passed | 02/23/2023 | 96 | Online |
| abigail.johnson@palmettoaccessory.com | Johnson | Abigail |   | SAF-010 | Hazard Communication | Completed | 09/13/2024 |   | Online |
| abigail.johnson@palmettoaccessory.com | Johnson | Abigail |   | SAF-020 | Lockout / Tagout | Completed | 09/20/2024 |   | Online |
| abigail.johnson@palmettoaccessory.com | Johnson | Abigail |   | HF-100R | Human Factors in Maintenance - Recurrent | Passed | 11/01/2024 | 100 | Online |
| abigail.johnson@palmettoaccessory.com | Johnson | Abigail |   | RSM-110R | Repair Station &amp; Quality Manual - Recurrent | Passed | 01/24/2025 | 85 | Online |
| abigail.johnson@palmettoaccessory.com | Johnson | Abigail |   | HR-001 | Harassment Prevention | Completed | 05/15/2025 |   | Online |
| abigail.johnson@palmettoaccessory.com | Johnson | Abigail |   | IT-005 | Security Awareness | Completed | 10/03/2025 |   | Online |
| adriana.gonzalez@palmettoaccessory.com | González | Adriana |   | TR-003 | Human Factors in Maintenance | Passed | 08/13/2021 | 81 | Online |
| adriana.gonzalez@palmettoaccessory.com | González | Adriana |   | TR-001 | Repair Station &amp; Quality Manual | Passed | 09/22/2021 | 97 | Online |
| adriana.gonzalez@palmettoaccessory.com | González | Adriana |   | HF-100R | Human Factors in Maintenance - Recurrent | Passed | 06/21/2023 | 100 | Online |
| adriana.gonzalez@palmettoaccessory.com | González | Adriana |   | RSM-110R | Repair Station &amp; Quality Manual - Recurrent | Passed | 08/21/2023 | 99 | Online |
| adriana.gonzalez@palmettoaccessory.com | González | Adriana |   | SAF-010 | Hazard Communication | Completed | 03/19/2024 |   | Online |
| adriana.gonzalez@palmettoaccessory.com | González | Adriana |   | SAF-020 | Lockout / Tagout | Completed | 08/29/2024 |   | Online |
| adriana.gonzalez@palmettoaccessory.com | González | Adriana |   | IT-005 | Security Awareness | Completed | 04/15/2025 |   | Online |
| adriana.gonzalez@palmettoaccessory.com | González | Adriana |   | HF-100R | Human Factors in Maintenance - Recurrent | Passed | 05/27/2025 | 87 | Online |
| adriana.gonzalez@palmettoaccessory.com | González | Adriana |   | RSM-110R | Repair Station &amp; Quality Manual - Recurrent | Passed | 08/18/2025 | 82 | Online |
| adriana.gonzalez@palmettoaccessory.com | González | Adriana |   | HR-001 | Harassment Prevention | Completed | 11/14/2025 |   | Online |
| adriana.zamora@palmettoaccessory.com | Zamora | Adriana |   | TR-003 | Human Factors in Maintenance | Passed | 01/10/2019 | 81 | Online |
| adriana.zamora@palmettoaccessory.com | Zamora | Adriana |   | TR-001 | Repair Station &amp; Quality Manual | Passed | 05/24/2019 | 100 | Online |
| adriana.zamora@palmettoaccessory.com | Zamora | Adriana |   | TR-003 | Human Factors in Maintenance | Passed | 12/11/2020 | 97 | Online |
| adriana.zamora@palmettoaccessory.com | Zamora | Adriana |   | TR-001 | Repair Station &amp; Quality Manual | Failed | 04/28/2021 | 53 | Online |
| adriana.zamora@palmettoaccessory.com | Zamora | Adriana |   | TR-001 | Repair Station &amp; Quality Manual | Passed | 04/30/2021 | 87 | Online |
| adriana.zamora@palmettoaccessory.com | Zamora | Adriana |   | HF-100R | Human Factors in Maintenance - Recurrent | Passed | 12/23/2022 | 98 | Online |
| adriana.zamora@palmettoaccessory.com | Zamora | Adriana |   | RSM-110R | Repair Station &amp; Quality Manual - Recurrent | Passed | 03/21/2023 | 87 | Online |
| adriana.zamora@palmettoaccessory.com | Zamora | Adriana |   | IT-005 | Security Awareness | Completed | 01/22/2024 |   | Online |
| alain.bofill@palmettoaccessory.com | Bofill | Alain |   | ESD-130 | ESD Control | Passed | 08/29/2025 | 100 | Online |
| alain.bofill@palmettoaccessory.com | Bofill | Alain |   | HF-100 | Human Factors in Maintenance | Passed | 09/03/2025 | 95 | Online |
| alain.bofill@palmettoaccessory.com | Bofill | Alain |   | RSM-110 | Repair Station &amp; Quality Manual | Passed | 09/09/2025 | 81 | Online |
| alain.bofill@palmettoaccessory.com | Bofill | Alain |   | ELE-212 | Electrical Accessory Overhaul | Passed | 09/15/2025 | 97 | Classroom |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | TR-022 | Suspected Unapproved Parts | Passed | 07/19/2018 | 83 | Online |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | TR-001 | Repair Station &amp; Quality Manual | Passed | 02/18/2019 | 93 | Online |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | TR-003 | Human Factors in Maintenance | Passed | 02/28/2019 | 91 | Online |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | KIT-140 | Kitting &amp; Parts Issue | Passed | 04/12/2019 | 93 | Online |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | TR-022 | Suspected Unapproved Parts | Passed | 06/19/2020 | 91 | Online |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | FLK-170 | Forklift Operator | Passed | 07/10/2020 | 97 | Classroom |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | TR-001 | Repair Station &amp; Quality Manual | Passed | 01/06/2021 | 88 | Online |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | TR-003 | Human Factors in Maintenance | Passed | 01/15/2021 | 95 | Online |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | TR-022 | Suspected Unapproved Parts | Passed | 04/20/2022 | 91 | Online |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | HF-100R | Human Factors in Maintenance - Recurrent | Passed | 12/13/2022 | 91 | Online |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | RSM-110R | Repair Station &amp; Quality Manual - Recurrent | Passed | 12/13/2022 | 90 | Online |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | FLK-170 | Forklift Operator | Passed | 05/18/2023 | 89 | Classroom |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | SUP-160 | Suspected Unapproved Parts | Passed | 04/09/2024 | 85 | Online |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | HR-001 | Harassment Prevention | Completed | 07/05/2024 |   | Online |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | SAF-020 | Lockout / Tagout | Completed | 08/02/2024 |   | Online |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | RSM-110R | Repair Station &amp; Quality Manual - Recurrent | Passed | 11/15/2024 | 81 | Online |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | HF-100R | Human Factors in Maintenance - Recurrent | Passed | 11/25/2024 | 96 | Online |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | SAF-010 | Hazard Communication | Completed | 11/27/2024 |   | Online |
| alexis.echevarria@palmettoaccessory.com | Echevarría | Alexis |   | IT-005 | Security Awareness | Completed | 10/31/2025 |   | Online |
| alexis.lopez@palmettoaccessory.com | López | Alexis |   | TR-003 | Human Factors in Maintenance | Passed | 02/05/2019 | 99 | Online |
| alexis.lopez@palmettoaccessory.com | López | Alexis |   | TR-041 | Hydraulic Component Overhaul | Credit | 02/22/2019 |   | Quality |
| alexis.lopez@palmettoaccessory.com | López | Alexis |   | TST-220 | Test Bench Operation | Passed | 04/03/2019 | 94 | Classroom |
| alexis.lopez@palmettoaccessory.com | López | Alexis |   | TR-001 | Repair Station &amp; Quality Manual | Passed | 09/13/2019 | 99 | Online |
| alexis.lopez@palmettoaccessory.com | López | Alexis |   | TR-003 | Human Factors in Maintenance | Passed | 01/14/2021 | 80 | Online |

… (2,612 more rows in the original file)

## harborhr\_employees\_20260213.csv

[Open the file](inputs/harborhr_employees_20260213.csv) · CSV table, 31 KB

| Employee No | Badge | Last Name | First Name | MI | Suffix | Former Last Name | Status | Hire Date | Term Date | Cost Center | Cost Center Name | Job Code | Job Title | Supervisor No | Work Email |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 100107 | 03859 | Forbes | Mirlande | A |   |   | Active | 5/28/2004 |   | 2200-10 | Customer Service | A180 | Customer Service Rep | 100794 | Mirlande.Forbes@palmettoaccessory.com |
| 100119 | 02848 | P�rez | Hugo |   |   |   | Active | 9/13/2004 |   | 4700-20 | Production Planning | P120 | Expediter | 101130 | Hugo.Perez@palmettoaccessory.com |
| 100123 | 01584 | Sardi�as | Andre | E |   |   | Active | 11/5/2004 |   | 4340-10 | Machine Shop | T140 | Machinist | 100141 | andre.sardinas@palmettoaccessory.com |
| 100133 | 03853 | Ospina | Anil | L |   |   | Active | 12/10/2004 |   | 1200-10 | Accounting | A120 | Accountant | 100400 | anil.ospina@palmettoaccessory.com |
| 100141 | 01230 | Hidalgo | Maritza | E |   |   | Active | 3/1/2005 |   | 4340-10 | Machine Shop | T220 | Shop Supervisor | 101116 | maritza.hidalgo@palmettoaccessory.com |
| 100146 | 02635 | Toussaint | Gustavo | A |   |   | Active | 3/14/2005 |   | 4320-10 | Electrical Accessories | T120 | Component Technician II | 100469 | gustavo.toussaint@palmettoaccessory.com |
| 100153 | 00939 | S�nchez | Camilo | M |   |   | Active | 3/15/2005 |   | 2100-10 | Sales | A175 | Sales Manager | 101745 | camilo.sanchez@palmettoaccessory.com |
| 100159 | 03340 | Harris | Marco | L |   |   | Active | 3/22/2005 |   | 4500-20 | In-Process &amp; Final Insp | Q120 | Inspector | 101029 | marco.harris@palmettoaccessory.com |
| 100170 | 00444 | Batista | Anthony | J |   |   | Active | 4/15/2005 |   | 4320-20 | Avionics | T130 | Component Technician III | 100469 | anthony.batista@palmettoaccessory.com |
| 100182 | 04103 | Nodarse | Carlos | M |   |   | Active | 6/9/2005 |   | 4330-10 | Wheels &amp; Brakes | T210 | Lead Technician | 100820 | carlos.nodarse@palmettoaccessory.com |
| 100196 | 02740 | Lugo | H�ctor | M |   |   | Active | 7/1/2005 |   | 4320-20 | Avionics | T120 | Component Technician II | 100469 | hector.lugo@palmettoaccessory.com |
| 100210 | 01144 | Louis | Desmond | A |   |   | Active | 7/8/2005 |   | 1200-10 | Accounting | A120 | Accountant | 100400 | desmond.louis@palmettoaccessory.com |
| 100218 | 04529 | Santana | Brian |   |   |   | Active | 8/19/2005 |   | 4340-10 | Machine Shop | T140 | Machinist | 100141 | brian.santana@palmettoaccessory.com |
| 100229 | 02079 | Fran�ois | F�lix |   |   |   | Terminated | 9/29/2005 | 4/19/2024 | 4310-10 | Hydraulics | T120 | Component Technician II | 100616 | felix.francois@palmettoaccessory.com |
| 100238 | 00422 | Nguyen | Paola | E |   |   | Active | 10/20/2005 |   | 1300-10 | Human Resources | A140 | HR Generalist | 100649 | paola.nguyen@palmettoaccessory.com |
| 100244 | 02739 | Grant | Vanessa | J |   |   | Active | 12/23/2005 |   | 4340-30 | Paint &amp; Strip | T210 | Lead Technician | 100519 | vanessa.grant@palmettoaccessory.com |
| 100248 | 00728 | Jaramillo | Reginald | A |   |   | Active | 2/3/2006 |   | 4500-10 | Receiving Inspection | Q200 | Quality Supervisor | 100738 | reginald.jaramillo@palmettoaccessory.com |
| 100251 | 02518 | Nodarse | Diana | A |   |   | Active | 7/4/2006 |   | 4700-10 | Engineering | E120 | Technical Writer | 101326 | diana.nodarse@palmettoaccessory.com |
| 100260 | 01032 | Harris | Juan | J |   |   | Active | 8/4/2006 |   | 4500-20 | In-Process &amp; Final Insp | Q130 | Senior Inspector | 101029 | juan.harris@palmettoaccessory.com |
| 100264 | 01655 | Patel | Juan | E |   |   | Active | 9/22/2006 |   | 4310-10 | Hydraulics | T130 | Component Technician III | 100616 | juan.patel@palmettoaccessory.com |
| 100278 | 01893 | Bennett | Paola | R |   |   | Active | 11/3/2006 |   | 4700-20 | Production Planning | P110 | Production Planner | 101130 | paola.bennett@palmettoaccessory.com |
| 100284 | 03617 | Jim�nez | Wesley | M |   |   | Active | 11/17/2006 |   | 4320-10 | Electrical Accessories | T120 | Component Technician II | 100469 | wesley.jimenez@palmettoaccessory.com |
| 100292 | 03556 | King | Marcus | A |   |   | Active | 11/17/2006 |   | 4500-20 | In-Process &amp; Final Insp | Q130 | Senior Inspector | 101029 | marcus.king@palmettoaccessory.com |
| 100305 | 04696 | De Le�n | Leonel | A |   |   | Active | 11/24/2006 |   | 4330-10 | Wheels &amp; Brakes | T120 | Component Technician II | 100820 | leonel.deleon@palmettoaccessory.com |
| 100310 | 03633 | Petrov | Yolanda |   |   |   | Active | 12/8/2006 |   | 4700-10 | Engineering | E110 | Repair Engineer | 101326 | yolanda.petrov@palmettoaccessory.com |
| 100320 | 00943 | Louis | Lisandra | M |   | Carrasco | Active | 12/26/2006 |   | 4310-10 | Hydraulics | T130 | Component Technician III | 100616 | lisandra.louis@palmettoaccessory.com |
| 100327 | 03131 | P�rez | Wilfredo | M |   |   | Active | 1/9/2007 |   | 4320-20 | Avionics | T120 | Component Technician II | 100469 | wilfredo.perez@palmettoaccessory.com |
| 100337 | 04131 | Barbosa | Wilfredo | J |   |   | Active | 3/2/2007 |   | 2100-10 | Sales | A170 | Account Executive | 100153 | wilfredo.barbosa@palmettoaccessory.com |
| 100350 | 04494 | Uribe | Simon |   |   |   | Active | 5/8/2007 |   | 4330-10 | Wheels &amp; Brakes | T120 | Component Technician II | 100820 | Simon.Uribe@palmettoaccessory.com |
| 100360 | 02620 | Restrepo | Yesenia | J |   |   | Active | 5/9/2007 |   | 4500-20 | In-Process &amp; Final Insp | Q130 | Senior Inspector | 101029 | yesenia.restrepo@palmettoaccessory.com |
| 100368 | 01494 | Baptiste | Richard | J |   |   | Active | 7/27/2007 |   | 1200-10 | Accounting | A125 | AR Specialist | 100400 | richard.baptiste@palmettoaccessory.com |
| 100376 | 03040 | Rodr�guez | Jos� | J |   |   | Active | 9/21/2007 |   | 4310-10 | Hydraulics | T130 | Component Technician III | 100616 | jose.rodriguez@palmettoaccessory.com |
| 100382 | 03293 | Foster | Leonel | M |   |   | Active | 10/18/2007 |   | 4700-20 | Production Planning | P110 | Production Planner | 101130 | leonel.foster@palmettoaccessory.com |
| 100394 | 04678 | Infante | Wesley | L |   |   | Active | 11/9/2007 |   | 4310-20 | Pneumatics | T130 | Component Technician III | 100427 | wesley.infante@palmettoaccessory.com |
| 100400 | 04619 | Thompson | Ileana | A |   |   | Active | 3/27/2008 |   | 1200-10 | Accounting | A130 | Controller | 101745 | ileana.thompson@palmettoaccessory.com |
| 100411 | 04164 | Restrepo | Patrick | M |   |   | Active | 4/14/2008 |   | 2100-10 | Sales | A170 | Account Executive | 100153 | patrick.restrepo@palmettoaccessory.com |
| 100423 | 04778 | Betancourt | Carlos | R |   |   | Active | 4/28/2008 |   | 4500-20 | In-Process &amp; Final Insp | Q120 | Inspector | 101029 | carlos.betancourt@palmettoaccessory.com |
| 100427 | 02020 | Mu�oz | Devon |   |   |   | Active | 5/2/2008 |   | 4310-20 | Pneumatics | T220 | Shop Supervisor | 101116 | devon.munoz@palmettoaccessory.com |
| 100435 | 03032 | Pe�a | Tom�s | R |   |   | Active | 10/6/2008 |   | 2200-10 | Customer Service | A180 | Customer Service Rep | 100794 | tomas.pena@palmettoaccessory.com |
| 100445 | 01794 | Lawson | Winston |   |   |   | Active | 10/22/2008 |   | 4320-20 | Avionics | T130 | Component Technician III | 100469 | winston.lawson@palmettoaccessory.com |
| 100452 | 00959 | V�lez | Natalie |   |   |   | Terminated | 12/30/2008 | 2/19/2024 | 4500-10 | Receiving Inspection | Q110 | Receiving Inspector | 100248 | natalie.velez@palmettoaccessory.com |
| 100462 | 01988 | Hodge | Emmanuel | J |   |   | Leave | 1/9/2009 |   | 4500-20 | In-Process &amp; Final Insp | Q120 | Inspector | 101029 | emmanuel.hodge@palmettoaccessory.com |
| 100469 | 00286 | Ospina | Marisol | E |   | Ibarra | Active | 2/27/2009 |   | 4320-10 | Electrical Accessories | T220 | Shop Supervisor | 101116 | marisol.ospina@palmettoaccessory.com |
| 100475 | 02026 | Grant | Devon |   |   |   | Active | 3/27/2009 |   | 1200-10 | Accounting | A125 | AR Specialist | 100400 | devon.grant@palmettoaccessory.com |
| 100487 | 04693 | L�pez | Alexis | L |   |   | Active | 4/24/2009 |   | 4310-10 | Hydraulics | T130 | Component Technician III | 100616 | alexis.lopez@palmettoaccessory.com |
| 100497 | 03517 | Santana | Rafael | E |   |   | Active | 5/1/2009 |   | 1200-10 | Accounting | A125 | AR Specialist | 100400 | rafael.santana@palmettoaccessory.com |
| 100511 | 03505 | Walker | Pierre | M |   |   | Terminated | 5/8/2009 | 1/17/2025 | 4700-10 | Engineering | E120 | Technical Writer | 101326 | pierre.walker@palmettoaccessory.com |
| 100519 | 03795 | Edwards | Iv�n |   |   |   | Active | 8/27/2009 |   | 4340-20 | Plating &amp; NDT | T220 | Shop Supervisor | 101116 | ivan.edwards@palmettoaccessory.com |
| 100530 | 00436 | Padr�n | Andre |   |   |   | Active | 12/4/2009 |   | 4600-20 | Shipping &amp; Receiving | S130 | Stores Lead | 101412 | andre.padron@palmettoaccessory.com |
| 100541 | 01168 | Cifuentes | Denise | M |   |   | Terminated | 1/18/2010 | 4/1/2024 | 4350-10 | Teardown &amp; Cleaning | T105 | Shop Helper | 100820 | denise.cifuentes@palmettoaccessory.com |
| 100547 | 02030 | Grant | Diana | J |   |   | Active | 1/22/2010 |   | 2100-10 | Sales | A170 | Account Executive | 100153 | diana.grant@palmettoaccessory.com |
| 100553 | 01491 | Salazar | Ileana | R |   | Whitfield | Active | 4/26/2010 |   | 4310-20 | Pneumatics | T130 | Component Technician III | 100427 | Ileana.Salazar@palmettoaccessory.com |
| 100559 | 01043 | Echevarr�a | Alexis |   |   |   | Active | 7/29/2010 |   | 4600-10 | Stores | S110 | Stores Clerk | 101412 | alexis.echevarria@palmettoaccessory.com |
| 100569 | 03615 | Le | Arthur |   |   |   | Active | 8/26/2010 |   | 1400-10 | Information Technology | A150 | IT Manager | 101745 | arthur.le@palmettoaccessory.com |
| 100579 | 03362 | Jaramillo | Sean | L |   |   | Active | 10/15/2010 |   | 4310-10 | Hydraulics | T210 | Lead Technician | 100616 | sean.jaramillo@palmettoaccessory.com |
| 100586 | 01178 | Gonz�lez | Jorge | A |   |   | Active | 10/21/2010 |   | 4340-30 | Paint &amp; Strip | T170 | Painter | 100519 | jorge.gonzalez@palmettoaccessory.com |
| 100598 | 04752 | King | Pierre |   |   |   | Active | 11/30/2010 |   | 4310-20 | Pneumatics | T210 | Lead Technician | 100427 | pierre.king@palmettoaccessory.com |
| 100602 | 03657 | Almeida | Mirlande | E |   |   | Active | 12/1/2010 |   | 4500-10 | Receiving Inspection | Q110 | Receiving Inspector | 100248 | mirlande.almeida@palmettoaccessory.com |
| 100616 | 02105 | Ivanova | Otis | A |   |   | Active | 12/16/2010 |   | 4310-10 | Hydraulics | T230 | Shop Manager | 101116 | otis.ivanova@palmettoaccessory.com |

… (157 more rows and more columns in the original file)
