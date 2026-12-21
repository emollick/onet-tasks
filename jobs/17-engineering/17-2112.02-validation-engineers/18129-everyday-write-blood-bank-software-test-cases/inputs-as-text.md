# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CFG-BB-022\_ModifyLabel\_Config\_v3.xlsx

[Open the file](inputs/CFG-BB-022_ModifyLabel_Config_v3.xlsx) · Excel workbook, 18 KB

**Sheet: Revisions**

| CrossBench TS 6.2 - Modify &amp; Label configuration, Tenley Circle Medical Center Transfusion Service |   |   |   |   |
|---|---|---|---|---|
| Document CFG-BB-022. Current version: v3. |   |   |   |   |
| Version | Date | Changed by | Change | Approved |
| v1 | 2026-10-14 | D. Lewis | First issue from bench SOPs | C. Lindqvist MD |
| v2 | 2026-11-09 | D. Lewis | Cryo pool size fixed at 5 (was 5 to 10). Platelet wash and volume reduction set Inactive, sent out to Constitution. | C. Lindqvist MD |
| v3 | 2026-12-04 | D. Lewis | Split THW and CNV rules for FFP and PF24. IRR-02 retired. VAL unit list replaced with VAL-LOAD-03. | C. Lindqvist MD |

**Sheet: Modification Rules**

| Modification Rules |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Day rules end 23:59, event date is day 0. Hour rules are to the minute. Cap = new expiration can never be later than this. |   |   |   |   |   |   |   |   |   |   |
| Rule code | Source component | Modification | Resulting component | Event Time is | Expiration rule | Cap | Volume | Prints label | Setting | Remarks |
| IRR-RBC | RBC-LR | Irradiate | RBC-LR-IRR | Start of irradiation | + 28 days | Source unit expiration | Unchanged | Yes | Active |   |
| IRR-PLT | PLT-AP | Irradiate | PLT-AP-IRR | Start of irradiation | No change | n/a (keeps source expiration) | Unchanged | Yes | Active |   |
| WSH-RBC | RBC-LR | Wash | RBC-WSH | Bag entered | + 24 hours | Source unit expiration | Operator enters | Yes | Active | Open system |
| WSH-IRR | RBC-LR-IRR | Wash | RBC-WSH-IRR | Bag entered | + 24 hours | Source unit expiration | Operator enters | Yes | Active | Open system |
| THW-FFP | FFP | Thaw | FFP-THW | Thaw complete | + 24 hours | Frozen unit expiration | Unchanged | Yes | Active |   |
| THW-P24 | PF24 | Thaw | PF24-THW | Thaw complete | + 24 hours | Frozen unit expiration | Unchanged | Yes | Active |   |
| CNV-FFP | FFP-THW | Convert to Thawed Plasma | TP | Thaw complete (carried from THW-FFP, not re-entered) | + 5 days | Frozen unit expiration | Unchanged | Yes | Active | Cap is the frozen unit's date, not the 24 h date. Convert before the 24 h runs out. |
| CNV-P24 | PF24-THW | Convert to Thawed Plasma | TP | Thaw complete (carried from THW-P24, not re-entered) | + 5 days | Frozen unit expiration | Unchanged | Yes | Active | As CNV-FFP |
| THW-CRY | CRYO | Thaw | CRYO-THW | Thaw complete | + 6 hours | Frozen unit expiration | Unchanged | No - goes to In Process | Active | Thawed for pooling only. We do not issue singles. |
| POL-CRY | CRYO-THW x 5 | Pool | CRYO-POOL | First bag entered | + 4 hours | Earliest expiration among the 5 members | Sum of members | Yes | Active | Open system |
| DIV-RBC | RBC-LR | Divide | RBC-LR (parts) | Sterile dock | No change | n/a | Split | Yes | Inactive | NICU, phase 2 |
| WSH-PLT | PLT-AP | Wash | PLT-WSH | Bag entered | + 4 hours | Source unit expiration | Operator enters | Yes | Inactive | Sent out to Constitution |
| VOL-PLT | PLT-AP | Volume reduce | PLT-VR | Bag entered | + 4 hours | Source unit expiration | Operator enters | Yes | Inactive | Sent out to Constitution |

**Sheet: Components**

| Component codes and label text |   |   |   |
|---|---|---|---|
| Product name prints exactly as shown. |   |   |   |
| Component code | Product name on label | Attribute line on label | Storage line on label |
| RBC-LR | RED BLOOD CELLS AS-1 LEUKOCYTES REDUCED |   | Store at 1-6 C |
| RBC-LR-IRR | RED BLOOD CELLS AS-1 LEUKOCYTES REDUCED | IRRADIATED | Store at 1-6 C |
| RBC-WSH | WASHED RED BLOOD CELLS LEUKOCYTES REDUCED |   | Store at 1-6 C |
| RBC-WSH-IRR | WASHED RED BLOOD CELLS LEUKOCYTES REDUCED | IRRADIATED | Store at 1-6 C |
| PLT-AP | APHERESIS PLATELETS LEUKOCYTES REDUCED |   | Store at 20-24 C with gentle agitation |
| PLT-AP-IRR | APHERESIS PLATELETS LEUKOCYTES REDUCED | IRRADIATED | Store at 20-24 C with gentle agitation |
| FFP | FRESH FROZEN PLASMA |   | Store at -18 C or colder |
| FFP-THW | FRESH FROZEN PLASMA THAWED |   | Store at 1-6 C |
| PF24 | PLASMA FROZEN WITHIN 24 HOURS AFTER PHLEBOTOMY |   | Store at -18 C or colder |
| PF24-THW | PLASMA FROZEN WITHIN 24 HOURS AFTER PHLEBOTOMY THAWED |   | Store at 1-6 C |
| TP | THAWED PLASMA |   | Store at 1-6 C |
| CRYO | CRYOPRECIPITATED AHF |   | Store at -18 C or colder |
| CRYO-THW | (no label) |   | Hold at 20-24 C |
| CRYO-POOL | POOLED CRYOPRECIPITATED AHF |   | Store at 20-24 C |

**Sheet: Label Content**

| Label content - resulting components |   |   |
|---|---|---|
| 4 x 4 in label, printer LBL-BB2. |   |   |
| No. | Element | What must print |
| 1 | Unit number | Donation identification number (DIN) with check character, eye-readable and bar code. Pools: pool number, format TCP27-nnnn. |
| 2 | Product name | Per Components sheet |
| 3 | Attribute line | Per Components sheet. Blank if none. |
| 4 | ABO/Rh | Same as source unit. Pools: ABO/Rh of the members. |
| 5 | Expiration | dd MMM yyyy HH:mm, 24-hour clock, matches the record |
| 6 | Volume | mL, per Volume column of the rule |
| 7 | Storage line | Per Components sheet |
| 8 | Facility | Tenley Circle Medical Center Transfusion Service, Washington, DC |
| 9 | Pool count | Pools only: 5 UNITS |

**Sheet: Roles**

| Roles and functions |   |   |   |   |
|---|---|---|---|---|
| Y = permitted, N = not permitted. Roles are set by Constitution hosting support. |   |   |   |   |
| VAL accounts: VALTECH1 and VALTECH2 (MLS), VALLEAD (Lead), VALCLERK (Clerk). Passwords from Michelle Munoz on the day. |   |   |   |   |
| Function | Menu | MLS | Lead | Clerk |
| Modify | Inventory &gt; Modify | Y | Y | N |
| Pool | Inventory &gt; Pool | Y | Y | N |
| Verify Label | Inventory &gt; Verify Label | Y | Y | N |
| Reprint Label | Inventory &gt; Reprint Label | Y | Y | N |
| Undo Modification | Inventory &gt; Undo | N | Y | N |
| Issue | Patient &gt; Issue | Y | Y | N |
| Issue override (MD-APPR) | Patient &gt; Issue, Override button | N | Y | N |
| Unit History (view) | Unit &gt; History | Y | Y | Y |
| Modification Log | Reports &gt; Modification Log | Y | Y | Y |

**Sheet: Reason Codes**

| Reason codes |   |   |
|---|---|---|
| Function | Code | Text |
| Undo | UN-UNIT | Wrong unit selected |
| Undo | UN-MOD | Wrong modification selected |
| Undo | UN-DATA | Wrong time, lot or volume entered |
| Reprint Label | RP-JAM | Printer jam or misfeed |
| Reprint Label | RP-QUAL | Label smeared or unreadable |
| Reprint Label | RP-LOST | Label lost before application |
| Issue override | MD-APPR | Approved by transfusion service physician |

**Sheet: Equipment &amp; Lots**

| Equipment and saline lots in VAL |   |   |   |   |
|---|---|---|---|---|
| Type | ID | Description | Status | Expiration |
| Irradiator | IRR-01 | X-ray irradiator, Room 2-114 | In Service |   |
| Irradiator | IRR-02 | Cs-137 irradiator, Room B-031 | Retired |   |
| Cell washer | CW-01 | Automated cell washer | In Service |   |
| Cell washer | CW-02 | Automated cell washer | Out of Service |   |
| Plasma thawer | PT-01 | Dry plasma thawer, 4 position | In Service |   |
| Plasma thawer | PT-02 | Dry plasma thawer, 4 position | In Service |   |
| Saline lot | SAL-26J114 | 0.9% sodium chloride, 1000 mL | Released | 2027-09-30 |
| Saline lot | SAL-26A067 | 0.9% sodium chloride, 1000 mL | Released | 2026-12-31 |

**Sheet: VAL Units**

| Units in the VAL environment - load VAL-LOAD-03 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 57 units, made-up data, dated for a VAL clock of 05 Jan 2027. Loaded once, 04 Jan 2027 after 17:00. There is no reload during the execution week. |   |   |   |   |   |   |   |   |   |
| A modified, pooled or issued unit can't be put back. An undone modification restores the unit. |   |   |   |   |   |   |   |   |   |
| Bar code sheets of the original labels for every unit are in the validation binder at the bench. |   |   |   |   |   |   |   |   |   |
| DIN | Check char. | Component | ABO/Rh | Volume mL | Collected | Irradiated | Expiration | Status | Note |
| W2068 26 467280 | W | RBC-LR | O Pos | 318 | 2026-11-23 |   | 2027-01-04 23:59 | Available |   |
| W2068 26 468540 | 8 | RBC-LR | A Pos | 325 | 2026-11-24 |   | 2027-01-05 23:59 | Available |   |
| W2068 26 468677 | B | RBC-LR | O Pos | 309 | 2026-11-24 |   | 2027-01-05 23:59 | Available |   |
| W2068 26 468814 | P | RBC-LR | O Neg | 331 | 2026-11-24 |   | 2027-01-05 23:59 | Available |   |
| W2068 26 473443 | L | RBC-LR | B Pos | 322 | 2026-11-28 |   | 2027-01-09 23:59 | Issued | Issued to ZZTEST, DELTA |
| W2068 26 479195 | \* | RBC-LR | A Pos | 316 | 2026-12-03 |   | 2027-01-14 23:59 | Available |   |
| W2068 26 481578 | S | RBC-LR | O Pos | 328 | 2026-12-05 |   | 2027-01-16 23:59 | Available |   |
| W2068 26 484084 | O | RBC-LR | O Pos | 311 | 2026-12-08 |   | 2027-01-19 23:59 | Quarantine | Visual inspection hold |
| W2068 26 486467 | \* | RBC-LR | A Neg | 334 | 2026-12-10 |   | 2027-01-21 23:59 | Available |   |
| W2068 26 489973 | Q | RBC-LR | O Pos | 320 | 2026-12-13 |   | 2027-01-24 23:59 | Available |   |
| W2068 26 492356 | 8 | RBC-LR | B Pos | 307 | 2026-12-15 |   | 2027-01-26 23:59 | Available |   |
| W2068 26 494739 | K | RBC-LR | O Pos | 326 | 2026-12-17 |   | 2027-01-28 23:59 | Available |   |
| W2068 26 497122 | 1 | RBC-LR | A Pos | 313 | 2026-12-19 |   | 2027-01-30 23:59 | Available |   |
| W2068 26 499505 | D | RBC-LR | O Pos | 329 | 2026-12-21 |   | 2027-02-01 23:59 | Available |   |
| W2068 26 500765 | 8 | RBC-LR | A Pos | 321 | 2026-12-22 |   | 2027-02-02 23:59 | Available |   |
| W2068 26 501025 | R | RBC-LR | O Pos | 317 | 2026-12-23 |   | 2027-02-03 23:59 | Available |   |
| W2068 26 502285 | 8 | RBC-LR | O Neg | 333 | 2026-12-24 |   | 2027-02-04 23:59 | Available |   |
| W2068 26 503545 | L | RBC-LR | A Pos | 308 | 2026-12-25 |   | 2027-02-05 23:59 | Available |   |
| W2068 26 504805 | Y | RBC-LR | O Pos | 324 | 2026-12-26 |   | 2027-02-06 23:59 | Available |   |
| W2068 26 504942 | G | RBC-LR | O Pos | 315 | 2026-12-26 |   | 2027-02-06 23:59 | Available |   |
| W2068 26 507325 | I | RBC-LR | B Neg | 330 | 2026-12-28 |   | 2027-02-08 23:59 | Available |   |
| W2068 26 507722 | T | RBC-LR | O Pos | 312 | 2026-12-29 |   | 2027-02-09 23:59 | Available |   |
| W2068 26 508585 | \* | RBC-LR | A Pos | 319 | 2026-12-29 |   | 2027-02-09 23:59 | Available |   |
| W2068 26 508982 | A | RBC-LR | O Pos | 327 | 2026-12-30 |   | 2027-02-10 23:59 | Available |   |
| W2068 26 509119 | Z | RBC-LR | AB Pos | 323 | 2026-12-30 |   | 2027-02-10 23:59 | Available |   |
| W2068 26 475566 | 4 | RBC-LR-IRR | O Pos | 314 | 2026-11-30 | 2026-12-08 | 2027-01-05 23:59 | Available | Irradiated by supplier |
| W2068 26 486933 | G | RBC-LR-IRR | A Pos | 322 | 2026-12-10 | 2026-12-18 | 2027-01-15 23:59 | Available | Irradiated by supplier |
| W2068 26 498300 | I | RBC-LR-IRR | O Pos | 310 | 2026-12-20 | 2026-12-29 | 2027-01-26 23:59 | Available | Irradiated by supplier |
| W2068 26 510790 | B | PLT-AP | A Pos | 246 | 2026-12-31 |   | 2027-01-05 23:59 | Available |   |
| W2068 27 102278 | N | PLT-AP | O Pos | 262 | 2027-01-02 |   | 2027-01-07 23:59 | Available |   |
| W2068 27 103538 | \* | PLT-AP | A Neg | 239 | 2027-01-03 |   | 2027-01-08 23:59 | Available |   |
| W2068 27 103675 | I | PLT-AP | B Pos | 255 | 2027-01-03 |   | 2027-01-08 23:59 | Available |   |
| W2068 26 106058 | 0 | FFP | O Pos | 281 | 2026-01-05 |   | 2027-01-05 23:59 | Available |   |
| W2068 26 109564 | R | FFP | A Pos | 294 | 2026-01-08 |   | 2027-01-08 23:59 | Available |   |
| W2068 26 111947 | J | FFP | O Pos | 276 | 2026-01-10 |   | 2027-01-10 23:59 | Available |   |
| W2068 26 289518 | F | FFP | AB Pos | 302 | 2026-06-17 |   | 2027-06-17 23:59 | Available |   |
| W2068 26 398586 | M | FFP | A Pos | 288 | 2026-09-22 |   | 2027-09-22 23:59 | Available |   |
| W2068 26 105743 | B | PF24 | A Pos | 297 | 2026-01-05 |   | 2027-01-05 23:59 | Available |   |
| W2068 26 110372 | 7 | PF24 | O Pos | 285 | 2026-01-09 |   | 2027-01-09 23:59 | Available |   |
| W2068 26 318264 | I | PF24 | B Pos | 279 | 2026-07-13 |   | 2027-07-13 23:59 | Available |   |
| W2068 26 411610 | P | PF24 | O Pos | 291 | 2026-10-04 |   | 2027-10-04 23:59 | Available |   |
| W2068 26 106291 | J | CRYO | A Pos | 15 | 2026-01-05 |   | 2027-01-05 23:59 | Available |   |
| W2068 26 247926 | W | CRYO | A Pos | 14 | 2026-05-11 |   | 2027-05-11 23:59 | Available |   |
| W2068 26 248063 | 4 | CRYO | A Pos | 16 | 2026-05-11 |   | 2027-05-11 23:59 | Available |   |
| W2068 26 262922 | J | CRYO | A Pos | 15 | 2026-05-25 |   | 2027-05-25 23:59 | Available |   |
| W2068 26 278781 | X | CRYO | A Pos | 17 | 2026-06-08 |   | 2027-06-08 23:59 | Available |   |
| W2068 26 278918 | V | CRYO | A Pos | 15 | 2026-06-08 |   | 2027-06-08 23:59 | Available |   |
| W2068 26 294777 | P | CRYO | A Pos | 13 | 2026-06-22 |   | 2027-06-22 23:59 | Available |   |
| W2068 26 310636 | B | CRYO | A Pos | 16 | 2026-07-06 |   | 2027-07-06 23:59 | Available |   |
| W2068 26 310773 | U | CRYO | O Pos | 15 | 2026-07-06 |   | 2027-07-06 23:59 | Available |   |
| W2068 26 325769 | L | CRYO | A Pos | 18 | 2026-07-20 |   | 2027-07-20 23:59 | Available |   |
| W2068 26 326632 | 2 | CRYO | A Pos | 14 | 2026-07-20 |   | 2027-07-20 23:59 | Available |   |
| W2068 26 341628 | A | CRYO | A Pos | 15 | 2026-08-03 |   | 2027-08-03 23:59 | Available |   |
| W2068 26 341765 | T | CRYO | O Pos | 16 | 2026-08-03 |   | 2027-08-03 23:59 | Available |   |
| W2068 26 357624 | 1 | CRYO | A Pos | 16 | 2026-08-17 |   | 2027-08-17 23:59 | Available |   |

… (2 more rows in the original file)

**Sheet: VAL Patients**

| Patients in the VAL environment |   |   |   |
|---|---|---|---|
| All have a current sample and a negative antibody screen, so electronic crossmatch passes for any ABO/Rh compatible unit. |   |   |   |
| MRN | Name | ABO/Rh | Special requirement |
| 99000101 | ZZTEST, ALPHA | AB Pos | None |
| 99000102 | ZZTEST, BRAVO | AB Pos | Irradiated |
| 99000103 | ZZTEST, CHARLIE | O Pos | None |
| 99000104 | ZZTEST, DELTA | AB Pos | None |

## F-QA-118\_Rev4\_TestCaseForm.docx

[Open the file](inputs/F-QA-118_Rev4_TestCaseForm.docx) · Word document, 38 KB

**Validation Test Case**

| **Test case no.**                         |     | **Title**                    |     |
|-------------------------------------------|-----|------------------------------|-----|
| **System / module**                       |     | **Configuration**            |     |
| **Requirements covered**                  |     | **Risk class**               |     |
| **Test type (Normal / Negative / Limit)** |     | **Estimated run time (min)** |     |

| **Objective**                                                 |     |
|---------------------------------------------------------------|-----|
| **Prerequisites (accounts, clock, earlier cases, materials)** |     |

**Test data**

| **Unit / item** | **Component or type** | **ABO/Rh** | **Expiration** | **Status at start** | **Used in steps** |
|-----------------|-----------------------|------------|----------------|---------------------|-------------------|
|                 |                       |            |                |                     |                   |
|                 |                       |            |                |                     |                   |
|                 |                       |            |                |                     |                   |

**Steps**

| **Step** | **Action** | **Expected result** | **Req.** | **Actual result** | **Pass / Fail** | **Initials / date** |
|----------|------------|---------------------|----------|-------------------|-----------------|---------------------|
| 1        |            |                     |          |                   |                 |                     |
| 2        |            |                     |          |                   |                 |                     |
| 3        |            |                     |          |                   |                 |                     |
| 4        |            |                     |          |                   |                 |                     |
| 5        |            |                     |          |                   |                 |                     |
| 6        |            |                     |          |                   |                 |                     |
| 7        |            |                     |          |                   |                 |                     |

**Evidence attached**

| **Item** | **Attached at step** | **No. of pages** |
|----------|----------------------|------------------|
|          |                      |                  |
|          |                      |                  |
|          |                      |                  |

**Result**

| **Overall result (Pass / Fail)** |     | **Deviation no. (F-QA-121)** |     |
|----------------------------------|-----|------------------------------|-----|
| **Executed by (print, sign)**    |     | **Date**                     |     |
| **Reviewed by (print, sign)**    |     | **Date**                     |     |

## HS-G-114\_ModifyLabel\_ScreenGuide.pdf

[Open the file](inputs/HS-G-114_ModifyLabel_ScreenGuide.pdf) · PDF, 11 KB

```
--- page 1 of 4 ---
Constitution Blood Services - Hosted Systems
HS-G-114
Page 1
CrossBench TS 6.2
Modify & Label: screen guide for Tenley Circle Medical Center
Constitution Blood Services, Hosted Systems. Guide HS-G-114, issued 01 Dec 2026 by Wayne Rice. Screens
show sample data.
1. Common to all screens
• Dates and times show as dd MMM yyyy HH:mm. Grey fields are read-only.
• Scanning a unit means scanning the DIN bar code, then the product bar code. The screen then shows
component, ABO/Rh, volume, expiration and status.
• Unit status is one of: Available, In Process, Label Pending, Quarantine, Pooled, Issued.
• Opening a function the role does not have shows message M401 and returns to the main menu.
• Messages appear in red at the foot of the screen with their number.
2. Test clock (VAL only)
Tools > Test Clock. Type the date and time and press Set. The clock then stays fixed at that minute until it is set
again. It can go forward or back. The setting belongs to the login session, so two workstations can run on different
times. At each new login it returns to 05 Jan 2027 08:00. Every stamp, default time and expiration check in that
session uses the test clock. The inactivity timer is the exception: it runs on real time. All VAL accounts can set the
clock.
3. Modify
Inventory > Modify
1. Scan the unit. The system checks status first, then expiration.
2. Choose from the Modification list.
3. Accept or change Event Time. On a conversion to Thawed Plasma it is filled from the thaw and is read-only.
4. Fill in the fields for that modification (below).
5. Press Calculate. New expiration fills in. It is read-only.
6. Press Complete. The label prints and the unit goes to Label Pending.
Modification
Extra fields
Irradiate
Irradiator; Indicator (Acceptable / Not Acceptable)
Wash
Cell washer; Saline lot; Final volume mL
Thaw
Plasma thawer
Convert to Thawed Plasma
None
Event Time is checked when Calculate is pressed. Complete is greyed out until every field for the modification is
filled and an expiration has been calculated. Equipment lists show only items In Service. The saline lot is checked
when it is scanned or typed. With Indicator at Not Acceptable, pressing Complete shows M115 and prints nothing.
Thawed cryo goes to In Process and prints nothing.

--- page 2 of 4 ---
Constitution Blood Services - Hosted Systems
HS-G-114
Page 2
CrossBench TS 6.2   |   Inventory > Modify
VAL
Unit
W2068 26 999901 2
Status
Available
Component
RBC-LR
ABO/Rh
O Pos
Expiration
20 MAR 2025 23:59
Volume mL
320
Modification
Irradiate        v
Event Time
03 MAR 2025 10:15
Irradiator
IRR-01           v
Indicator
Acceptable     v
New expiration
Calculate
Complete
Cancel
Figure 1. Modify screen before Calculate is pressed.
4. Pool
Inventory > Pool. Choose rule POL-CRY, then scan each thawed unit. Each is checked as it is scanned. The first
unit sets the ABO group of the pool. The Units counter shows how many have been accepted. Enter Event Time,
press Calculate, then Complete. The count is checked at Calculate. The pool number is assigned at Complete, in
sequence, and the label prints. Cancel releases the scanned units back to In Process. A completed pool cannot
be undone.
CrossBench TS 6.2   |   Inventory > Pool
VAL
Rule
POL-CRY          v
Units
3 of 5
Scan unit
Pool ABO/Rh
B Pos
Event Time
03 MAR 2025 10:15
Volume mL
New expiration
Pool number
Calculate
Complete
Cancel
Figure 2. Pool screen with three units accepted.
5. Verify Label
Inventory > Verify Label. Select the unit or pool from the Label Pending list, then scan the DIN (or pool number),
product and expiration bar codes from the new label. They are compared in that order, and the first one that differs
is named in the message. A match shows M201 and the unit becomes Available.
6. Reprint Label and Undo
Inventory > Reprint Label. Scan or type the unit or pool number, choose a reason code, press Print. Print is
greyed out until a reason is chosen. The unit goes to Label Pending.
Inventory > Undo. Scan or type the unit number, choose a reason code, press Undo. Undo is greyed out until a
reason is chosen. After an undo the paper label is destroyed by hand.

--- page 3 of 4 ---
Constitution Blood Services - Hosted Systems
HS-G-114
Page 3
7. Issue
Patient > Issue. Enter the MRN, then scan the unit. Checks run in this order: status, expiration, ABO
compatibility, special requirements. If all pass, press Issue and M300 shows. If a special requirement is not met,
M303 shows and the Override button appears. Override asks for a reason code and physician name. On an
account that may not override, pressing it shows M401.
CrossBench TS 6.2   |   Patient > Issue
VAL
MRN
99000199
Patient
ZZTEST, SAMPLE
Requirement
Irradiated
ABO/Rh
O Pos
Unit
W2068 26 999901 2
Component
RBC-LR
Issue
Override
Cancel
M303 Patient requires IRRADIATED. Unit does not meet requirement.
Figure 3. Issue screen with a special requirement not met.
8. Unit History and Modification Log
Unit > History lists entries in the order they were made: entry number, system date and time, user, action, old
value, new value, reason code. A modification entry also holds Event Time, rule code, equipment ID, lot and
indicator result. An override entry also holds the physician name. The screen has View and Print only. There is no
edit or delete command on the screen, the right-click menu or the keyboard for any role.
Reports > Modification Log. Enter From and To dates and press Run. One line per completed modification or
pool. Undone modifications are shown with the word UNDONE.

--- page 4 of 4 ---
Constitution Blood Services - Hosted Systems
HS-G-114
Page 4
9. Messages
No.
Text
M101
Unit expired {date time}. Modification not permitted.
M102
Unit status is {status}. Modification not permitted.
M104
No modification is set up for this component.
M105
Event Time must be within the last 60 minutes and not in the future.
M110
Lot {lot} expired {date}. Select another lot.
M115
Indicator not acceptable. Unit moved to Quarantine.
M120
Pool requires 5 units. {n} scanned.
M121
ABO group does not match pool ({ABO}). Unit not added.
M122
Pool is full. Unit not added.
M201
Label verified. Unit is Available.
M202
Label does not match. Field: {DIN / Product / Expiration}. Unit remains Label Pending.
M210
Undo complete. Unit restored to {component}, expires {date time}.
M211
Undo not possible. Label has been verified.
M300
Unit issued to {patient name}.
M301
Unit expired {date time}. Issue blocked.
M302
Unit status is {status}. Issue blocked.
M303
Patient requires IRRADIATED. Unit does not meet requirement.
M401
Your role does not permit this function.
M402
Session ended after 10 minutes without activity.
```

## TC-RC-07\_Receiving\_example.docx

[Open the file](inputs/TC-RC-07_Receiving_example.docx) · Word document, 39 KB

**Validation Test Case**

| **Test case no.**                         | TC-RC-07                      | **Title**                    | Receiving: unit past expiration is refused |
|-------------------------------------------|-------------------------------|------------------------------|--------------------------------------------|
| **System / module**                       | CrossBench TS 6.2 / Receiving | **Configuration**            | CFG-BB-019 v2, load VAL-LOAD-01            |
| **Requirements covered**                  | REC-09, REC-11                | **Risk class**               | H                                          |
| **Test type (Normal / Negative / Limit)** | Negative, Limit               | **Estimated run time (min)** | 20                                         |

| **Objective**                                                 | Show that a unit can be received up to and including its expiration minute, is refused from the next minute, and that the refusal is kept in Unit History.    |
|---------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Prerequisites (accounts, clock, earlier cases, materials)** | Account VALTECH1 (MLS). Shipment SHP-VAL-0007 open in Receiving. Bar code sheet 4 from the validation binder. No earlier case needed. Clock is set at step 2. |

**Test data**

| **Unit / item**    | **Component or type** | **ABO/Rh** | **Expiration**    | **Status at start** | **Used in steps** |
|--------------------|-----------------------|------------|-------------------|---------------------|-------------------|
| W2068 26 388214 \* | RBC-LR                | A Pos      | 13 OCT 2026 23:59 | In Transit          | 4 to 10           |

**Steps**

| **Step** | **Action**                                                    | **Expected result**                                                                                                                                              | **Req.** | **Actual result** | **Pass / Fail** | **Initials / date** |
|----------|---------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|-------------------|-----------------|---------------------|
| 1        | Log in as VALTECH1.                                           | Main menu shows. User VALTECH1 and role MLS at top right.                                                                                                        |          |                   |                 |                     |
| 2        | Open Tools \> Test Clock. Enter 14 OCT 2026 00:00. Press Set. | Clock at top right reads 14 OCT 2026 00:00.                                                                                                                      |          |                   |                 |                     |
| 3        | Open Inventory \> Receive. Select shipment SHP-VAL-0007.      | Shipment opens. Units expected: 6.                                                                                                                               |          |                   |                 |                     |
| 4        | Scan unit W2068 26 388214 \*.                                 | Component RBC-LR, A Pos, expiration 13 OCT 2026 23:59. Message M012 "Unit expired 13 OCT 2026 23:59. Receipt not permitted." Accept is greyed out. Screen print. | REC-09   |                   |                 |                     |
| 5        | Press Cancel. Open Unit \> History for the unit.              | Latest entry: 14 OCT 2026 00:00, VALTECH1, Receipt refused, reason Expired. Status still In Transit. Print.                                                      | REC-11   |                   |                 |                     |
| 6        | Open Tools \> Test Clock. Enter 13 OCT 2026 23:59. Press Set. | Clock reads 13 OCT 2026 23:59.                                                                                                                                   |          |                   |                 |                     |
| 7        | Open Inventory \> Receive. Select SHP-VAL-0007.               | Shipment opens. Units expected: 6.                                                                                                                               |          |                   |                 |                     |
| 8        | Scan unit W2068 26 388214 \*.                                 | No message. Accept is active.                                                                                                                                    | REC-09   |                   |                 |                     |
| 9        | Press Accept.                                                 | Message M010 "Unit received." Units expected: 5.                                                                                                                 | REC-09   |                   |                 |                     |
| 10       | Open Unit \> History for the unit.                            | Latest entry: 13 OCT 2026 23:59, VALTECH1, Received. Old status In Transit, new status Available. Print.                                                         | REC-11   |                   |                 |                     |

**Evidence attached**

| **Item**                           | **Attached at step** | **No. of pages** |
|------------------------------------|----------------------|------------------|
| Screen print, refusal message M012 | 4                    |                  |
| Unit History print after refusal   | 5                    |                  |
| Unit History print after receipt   | 10                   |                  |

**Result**

| **Overall result (Pass / Fail)** |     | **Deviation no. (F-QA-121)** |     |
|----------------------------------|-----|------------------------------|-----|
| **Executed by (print, sign)**    |     | **Date**                     |     |
| **Reviewed by (print, sign)**    |     | **Date**                     |     |

## URS-BB-022\_Rev2\_ModifyLabel.pdf

[Open the file](inputs/URS-BB-022_Rev2_ModifyLabel.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
Tenley Circle Medical Center - Transfusion Service
URS-BB-022 Rev 2
Page 1
User Requirements Specification
CrossBench TS 6.2, Modify & Label module
Document
Revision
Effective
Prepared by
Approved by
URS-BB-022
2
09 Nov 2026
Diana Lewis, Lead MLS
Melissa Wagner; Carmen Lindqvist,
MD; Jean Lawson, QA
1. Purpose
This document states what the Transfusion Service needs from the Modify & Label module of CrossBench TS.
Constitution Blood Services hosts the system. The module covers irradiation, washing, thawing, conversion to
Thawed Plasma and cryo pooling, the new label for each of these, and the issue controls that depend on them.
2. Intended use
Medical laboratory scientists (MLS) use the module at the bench on all shifts. About 420 red cell and platelet
irradiations, 35 washes, 310 plasma thaws and 60 cryo pools are recorded each month. Until go-live this work is
recorded on paper log BB-F-031 and relabelled by hand.
Receiving and basic Issue functions are covered by URS-BB-019 and were validated in October and November
2026. ABO compatibility at issue is covered there.
3. Risk class
Each requirement has a risk class agreed at the assessment of 06 Nov 2026. H: failure could put an unsuitable
unit into a patient or lose the record of it. M: failure would be caught by a later control or would cause rework. L:
inconvenience only. Validation plan VP-BB-022 sets the testing for each class.
4. Requirements
Limits, rule values, roles and codes are held in configuration document CFG-BB-022 and are not repeated here.

--- page 2 of 3 ---
Tenley Circle Medical Center - Transfusion Service
URS-BB-022 Rev 2
Page 2
4.1 Modification and expiration
ID
Risk
Requirement
MOD-01
H
For a scanned unit, the Modify screen shall list only the modifications set Active in the Modification
Rules table for that component. Inactive modifications shall not be listed. A component with no
Active modification shall show message M104.
MOD-02
H
The system shall calculate the expiration of the resulting component from the Event Time, using the
rule in the Modification Rules table. The operator shall not be able to type over the calculated
expiration.
MOD-03
H
Where the rule carries a cap, the resulting expiration shall be the earlier of the calculated expiration
and the cap. A modification shall never extend the life of a unit past its cap.
MOD-04
H
Expirations counted in days shall fall at 23:59 on the last day, with the date of the Event Time as day
0. Expirations counted in hours shall be held to the minute.
MOD-05
H
The system shall not allow modification of a unit that is past its expiration at the current system time,
or whose status is anything other than Available. Exception: thawed cryo at status In Process may
be added to a pool if it is not past its expiration.
MOD-06
H
Event Time shall default to the current system time. The operator may enter a time up to and
including 60 minutes earlier. Times more than 60 minutes earlier, and any future time, shall be
refused.
MOD-07
H
Irradiation shall require an irradiator ID and an indicator result. If the result is Not Acceptable the unit
shall move to Quarantine, keep its source component and expiration, and print no label.
MOD-08
M
Washing shall require a cell washer ID and a saline lot. A saline lot past its expiration date shall be
refused. For every modification, only equipment marked In Service shall be listed.
MOD-09
M
A user with the Lead role shall be able to undo a single-unit modification, with a reason code, until
the new label is verified. Undo shall restore the source component, expiration, volume and status.
Undo shall not be possible after the label is verified.
4.2 Cryo pooling
ID
Risk
Requirement
POOL-01
H
A cryo pool shall contain exactly 5 thawed units. The system shall not complete a pool with fewer
and shall not accept a sixth.
POOL-02
H
All units in a pool shall be of the same ABO group. A unit of a different group shall be refused when it
is scanned.
POOL-03
M
On completion the system shall assign a pool number, set each member unit to Pooled, show the
pool number in each member's history, and set the pool volume to the sum of the member volumes.
4.3 Labelling
ID
Risk
Requirement
LAB-01
H
The label printed for a resulting component shall carry every element on the Label Content sheet,
with the correct values for that unit.
LAB-02
H
A modified unit or pool shall stay at Label Pending until its new label has been scanned and matched
to the record. A label that does not match shall be refused and the unit shall stay at Label Pending.
LAB-03
M
Reprinting a label shall require a reason code. A reprinted label shall be verified again before the
unit returns to Available, whatever the unit's status before the reprint.

--- page 3 of 3 ---
Tenley Circle Medical Center - Transfusion Service
URS-BB-022 Rev 2
Page 3
4.4 Issue controls on modified units
ID
Risk
Requirement
ISS-01
H
A unit may be issued up to and including its expiration minute. From the following minute, issue shall
be blocked. No role shall be able to override.
ISS-02
H
Issue shall be blocked for a unit at any status other than Available.
ISS-03
H
Where the patient record carries an Irradiated requirement, issue of a cellular component without the
irradiated attribute shall be blocked. A user with the Lead role may override with reason MD-APPR
and the name of the approving physician. No other role may override.
4.5 Security and records
ID
Risk
Requirement
SEC-01
H
Access to each function shall follow the Roles sheet.
SEC-02
M
The system shall end a session after 10 minutes without activity. Work not yet completed shall be
discarded.
AUD-01
H
Each modification, pool, label print, reprint, label verification (passed or failed), undo, issue and
override shall be written to Unit History with user, system date and time, old and new values, and
reason code where one is required.
AUD-02
H
No user role shall be able to change or delete an entry in Unit History.
RPT-01
L
The Modification Log shall list every completed modification in a chosen date range with Event Time,
unit or pool number, rule code, new expiration and user.
4.6 Interfaces
ID
Risk
Requirement
INT-01
M
On label verification the system shall send a charge message for the modification to the hospital
billing system.
INT-02
M
The nightly inventory feed to Constitution Blood Services shall show the resulting component and
expiration of modified units.
5. Terms
Term
Meaning
DIN
Donation identification number
Event Time
The time the modification happened at the bench, as defined for each rule in CFG-BB-022
Source unit
The unit before modification
Resulting component
The component code the unit carries after modification
Cap
Latest expiration the resulting component may carry
6. Revision history
Rev
Date
Change
1
16 Oct 2026
First issue
2
09 Nov 2026
Pool size fixed at 5 (POOL-01). Risk classes added. Interface requirements INT-01 and
INT-02 added.
```

## VP-BB-022\_Rev1\_ValidationPlan.pdf

[Open the file](inputs/VP-BB-022_Rev1_ValidationPlan.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Tenley Circle Medical Center - Transfusion Service
VP-BB-022 Rev 1
Page 1
Validation Plan
CrossBench TS 6.2, Modify & Label module
Document
Revision
Effective
Prepared by
VP-BB-022
1
07 Dec 2026
Kenneth Li, Validation Engineering, Constitution Blood Services
1. Scope
This plan covers user acceptance testing of the Modify & Label module as configured for Tenley Circle Medical
Center. It follows vendor testing of release 6.2 and Constitution's installation checks in the VAL environment
(IQ-TCMC-07).
Interface requirements INT-01 and INT-02 are tested under a separate interface test set, TC-IF-01 and TC-IF-02,
owned by Michelle Munoz. Hardware checks on label printer LBL-BB2 are in IQ-TCMC-07.
2. Responsibilities
Who
Role in this validation
Kenneth Li, Constitution
Writes the test cases and the traceability matrix. Supports execution by phone.
Does not execute.
Wayne Rice, Constitution
VAL environment, loads and accounts
Michelle Munoz, Tenley Circle LIS
Passwords, interface test set
Kimberly Crawford, MLS and Austin
Delgado, MLS
Execute the test cases
Diana Lewis, Lead MLS
Reviews executed test cases the same day. Present for steps done on the
Lead account.
Jean Lawson, QA
Approves test cases before execution, deviations, and the final record
Carmen Lindqvist, MD, Medical Director and
Melissa Wagner, Manager
Approve test cases before execution and release for use
3. Testing by risk class
Class
Minimum testing
H
Normal operation, at least one negative test where the requirement blocks or refuses something, and a test on
each side of every limit (time, count or expiration). The value at the limit itself is also tested.
M
Normal operation, and one negative test where the requirement blocks or refuses something
L
Normal operation, once
In addition:
• Every Active modification rule is run at least once, through to a verified label where the rule prints one.
• Every rule that has a cap is run at least once where the calculated expiration applies and once where the cap
applies.
• Inactive rules are tested only to show that they are not offered.
4. The test set
The test set is one document, numbered TS-BB-022, made up of:
1. A cover page with an approval block for the approvers in section 2.
2. A run list: every test case in the order it should be run, with tester, accounts, units used and estimated minutes.
3. The test cases, each on form F-QA-118 and numbered TC-ML-01 onward.

--- page 2 of 2 ---
Tenley Circle Medical Center - Transfusion Service
VP-BB-022 Rev 1
Page 2
4. A traceability matrix. It lists every requirement in URS-BB-022 with its risk class and the test cases and steps
that cover it. Requirements tested elsewhere are listed with the document that covers them.
Rules for writing test cases:
• Each test case has one objective and can be run on its own, unless the prerequisites name an earlier case.
• Units, accounts, lots and times are named in the test case. Testers do not choose their own data.
• One action per step. The expected result gives the actual value or message to be seen, never "as expected" or
"correct".
• Expected expirations are worked out by the writer from CFG-BB-022 and written in as a date and time.
• Each step that covers a requirement names it. Evidence to be attached (label, screen print, report) is stated at
the step.
• No unit is allotted to two test cases unless the first use leaves it unchanged.
5. Test environment
Testing is in the VAL environment with configuration CFG-BB-022 v3 and unit load VAL-LOAD-03. Wayne Rice
loads the units after 17:00 on Monday 04 Jan 2027. The load is not repeated during the week. VAL has a test
clock, described in the screen guide. It can be set to any date and time, so expiration limits can be tested without
waiting. Every test case starts by setting the clock.
6. Execution
Tuesday 05 Jan to Friday 08 Jan 2027, 08:00 to 12:00 each day. Crawford and Delgado are both off the bench for
these hours and work in parallel on separate workstations (32 tester-hours in all). The last morning is held for
repeats, so the first run of the set should fit in 24 tester-hours.
Testers record what they see, mark each step Pass or Fail, and initial and date it. A step that does not give the
expected result is a Fail, even if the tester believes the test case is wrong. The tester stops, calls Diana Lewis,
and opens a deviation on form F-QA-121.
7. Acceptance
All H and M requirements pass, or each failure has a deviation closed by QA. Any failure of an H requirement
stops go-live until it is corrected and retested.
8. Schedule
Milestone
Date
Test set to QA
18 Dec 2026
Test set approved
23 Dec 2026
VAL load
04 Jan 2027
Execution
05 to 08 Jan 2027
Validation record approved
20 Jan 2027
Go-live
26 Jan 2027, 07:00
9. Approval
Name
Title
Signed
Melissa Wagner
Manager, Transfusion Service
07 Dec 2026
Carmen Lindqvist, MD
Medical Director
07 Dec 2026
Jean Lawson
Quality Assurance
07 Dec 2026
```
