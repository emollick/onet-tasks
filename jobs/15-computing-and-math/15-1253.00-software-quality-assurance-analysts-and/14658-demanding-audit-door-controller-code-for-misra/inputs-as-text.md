# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LRC-SQP-207\_RevC\_supplier\_software\_quality.pdf

[Open the file](inputs/LRC-SQP-207_RevC_supplier_software_quality.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
LRC-SQP-207 Rev C    Laurel Ridge Car Company
Page 1
Laurel Ridge Car Company
Supplier Software Quality Requirements
Document
LRC-SQP-207
Revision
C, 2 September 2025
Applies to
Programmable door, brake and HVAC controllers
Owner
Supplier Quality, C. Tesfaye
Purchase order
4500-118263, Passyunk Motion Controls, DCU-40
1. Scope
1.1   This document sets the quality requirements for software delivered to Laurel Ridge Car Company
inside purchased equipment. It forms part of the purchase order.
1.2   It covers every software release delivered for installation on a car, including updates to cars already in
service.
2. Documents
2.1   MISRA C:2012, Guidelines for the use of the C language in critical systems, Third Edition, First
Revision, February 2019.
2.2   MISRA Compliance:2020, Achieving compliance with MISRA Coding Guidelines.
2.3   LRC-ICD-031, Vehicle bus telegrams, door system.
2.4   If the supplier's own procedures differ from this document or from 2.1 and 2.2, this document comes
first, then 2.2, then 2.1.
3. Terms
3.1   Purchaser means Laurel Ridge Car Company. Supplier means the company named on the purchase
order.
3.2   Release source means the exact source files from which the delivered program is built.
3.3   Safety function means a function listed in Annex A. Status telegrams, processor load figures and the
event log are not safety functions.
4. Development records
4.1   The supplier keeps the release source, build scripts, compiler version and test records for each release
for ten years after the last car is delivered.
4.2   Each release has a version number that can be read from the installed unit.
4.3   Requirements for each safety function are traced to the code and to at least one test.
5. Coding standard
5.1   All C source in the release source complies with 2.1. Compliance is judged under 2.2.
5.2   Assembly source supplied by the compiler maker is outside 5.1.

--- page 2 of 3 ---
LRC-SQP-207 Rev C    Laurel Ridge Car Company
Page 2
5.3   Compiler warnings are enabled and reviewed for each release.
6. Compliance submission
6.1   Before delivery the supplier sends a guideline compliance summary. It has one line for every guideline
in 2.1 and shows the MISRA category, the category applied by the supplier, the level of compliance
and how it was checked.
6.2   The supplier also sends a list of all analyzer messages with the outcome of each, and of any violation
found by other means. Messages judged to be false carry a reason.
6.3   The summary and the list describe the release source, not an earlier build.
6.4   A source comment that silences the analyzer is accepted only where a deviation in force covers that
place.
6.5   The submission ends with a plain statement: the release complies, or it does not.
7. Deviations
7.1   A deviation record names the guideline, the places in the source, the releases, the reason, and the
evidence that the code is safe as written. The supplier's software manager and the purchaser both
sign it.
7.2   A deviation holds only for the places and releases it names.
7.3   Time-limited deviation. Where a correction cannot be verified before a delivery date, the purchaser
may accept a violation of a Required guideline for one release. The record shows that the violation
cannot affect a safety function, how it will be corrected, and in which release. It is not renewed.
7.4   A draft of a time-limited deviation reaches the purchaser at least ten working days before delivery.
7.5   A violation that can affect a safety function is corrected before delivery.
7.6   Violations of Advisory guidelines are listed under 6.2. They need no deviation record.
7.7   In all other matters 2.2 applies.
8. Changes after analysis or test
8.1   Source that changes after static analysis is analyzed again. Source that changes after test is verified
again as set out in the supplier's verification plan.
8.2   If an update will clear the event log or leave it unreadable, the supplier says so before the update is
installed, so that the log can be downloaded from each car first.
9. Delivery
9.1   The program, the submission in section 6, signed deviations and the verification report are delivered
together.
9.2   The purchaser may refuse a release if any of these is missing or if the statement in 6.5 is not supported
by the records.

--- page 3 of 3 ---
LRC-SQP-207 Rev C    Laurel Ridge Car Company
Page 3
Annex A. Safety functions of the door system
No.
Function
Requirement
SF-1
Obstruction detection
While a leaf is closing, the motor stops and the leaf returns to fully open if
an edge strip is pressed or the leaf force reaches 150 N. A strip pressed at
any time from the start of the chime counts. A strip signal that is missing,
out of range or cannot be decided is treated as pressed.
SF-2
Closed and locked
A door is reported closed and locked only while its lock switch is made. If
the lock is not confirmed, a lock fault is raised within 1.0 s of the leaf
reaching the closed position.
SF-3
Opening interlock
A door starts to open only when the vehicle is at zero speed.
```

## PMC-DEV-040\_deviation\_register\_rev8.docx

[Open the file](inputs/PMC-DEV-040_deviation_register_rev8.docx) · Word document, 38 KB

#### DCU-40 Firmware Deviation Register

PMC-DEV-040 Rev 8, 12 March 2026. Kept by Piotr Robertson, Firmware. Requests of any kind are numbered here when they are opened. A record is in force once the last two lines are filled in.

##### DR-01 Rule 11.4

| **Type**           | Permanent                                                                                                                  |
|--------------------|----------------------------------------------------------------------------------------------------------------------------|
| **Where**          | All units. Every use of HW_REG16 in dcu_hw.h, and the two port buffer pointers s_mvb_rx and s_mvb_tx in mvb_link.c.        |
| **Releases**       | 3.0 onward                                                                                                                 |
| **Reason**         | Special function registers and the MVB card sit at fixed addresses. C offers no other way to reach them.                   |
| **Why it is safe** | Addresses are constants taken from the data sheet and the board drawing. All are even. Checked by QA against PCB 40-118 F. |
| **Approved**       | S. Patel, 14 Nov 2025                                                                                                      |
| **Purchaser**      | C. Tesfaye, 9 Dec 2025                                                                                                     |

##### DR-02 Dir 4.9

| **Type**           | Permanent                                                                           |
|--------------------|-------------------------------------------------------------------------------------|
| **Where**          | HW_REG16 in dcu_hw.h. DCU_MS_TO_TICKS in dcu_api.h.                                 |
| **Releases**       | 3.0 onward                                                                          |
| **Reason**         | HW_REG16 has to yield an lvalue. DCU_MS_TO_TICKS is wanted in constant expressions. |
| **Why it is safe** | Two macros, both one line long.                                                     |
| **Approved**       | S. Patel, 14 Nov 2025                                                               |
| **Purchaser**      | C. Tesfaye, 9 Dec 2025                                                              |

##### DR-03 Rule 10.8

| **Type**           | Permanent                                                                                                                                                                                           |
|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Where**          | door_ctrl.c, door_force(), the cast of counts \* FORCE_GAIN. One place.                                                                                                                             |
| **Releases**       | 3.1 onward                                                                                                                                                                                          |
| **Reason**         | The expression is short and has been in service since DCU-32. Moving the cast gains nothing.                                                                                                        |
| **Why it is safe** | The multiplication is done in int, which is 32 bits. The largest product is 4095 x 23 = 94,185, so nothing is lost before the cast. Obstruction test OT-07 passed at 160 N and 190 N on the DCU-40. |
| **Approved**       | S. Patel, 14 Nov 2025                                                                                                                                                                               |
| **Purchaser**      | C. Tesfaye, 9 Dec 2025                                                                                                                                                                              |

##### DR-04 Rule 9.1

| **Type**           | Permanent                                                                                            |
|--------------------|------------------------------------------------------------------------------------------------------|
| **Where**          | edge_sense.c, edge_classify(), variable state. One place.                                            |
| **Releases**       | 3.0 onward                                                                                           |
| **Reason**         | The analyzer cannot tell that the last branch is never taken.                                        |
| **Why it is safe** | Counts from 2401 to 3400 do not occur. A strip of 8k2 plus or minus 5 % reads between 1995 and 2097. |
| **Approved**       | S. Patel, 14 Nov 2025                                                                                |
| **Purchaser**      | C. Tesfaye, 9 Dec 2025                                                                               |

##### DR-05 Rule 15.7

| **Type**           | Time-limited                                                                            |
|--------------------|-----------------------------------------------------------------------------------------|
| **Where**          | door_ctrl.c, door_step_open(). One place.                                               |
| **Releases**       | 3.3.x only. To be corrected in 3.4.0.                                                   |
| **Reason**         | Found after the 3.3 rig run had finished.                                               |
| **Why it is safe** | If neither condition holds the dwell timer is still running and there is nothing to do. |
| **Approved**       | S. Patel, 14 Nov 2025                                                                   |
| **Purchaser**      | C. Tesfaye, 9 Dec 2025                                                                  |

##### DR-06 Rule 11.3

| **Type**           | Permanent                                                                                                                 |
|--------------------|---------------------------------------------------------------------------------------------------------------------------|
| **Where**          | mvb_link.c, mvb_poll(), read of the life sign word. One place.                                                            |
| **Releases**       | 3.2 onward                                                                                                                |
| **Reason**         | The card latches the life sign only when it is read as one 16-bit word.                                                   |
| **Why it is safe** | The word is at offset 0 of a buffer that starts on an even address, 0x4100. Byte order on the card matches the processor. |
| **Approved**       | S. Patel, 14 Nov 2025                                                                                                     |
| **Purchaser**      | C. Tesfaye, 9 Dec 2025                                                                                                    |

##### DR-07 Rule 10.3

| **Type**           | Permanent                                                                                               |
|--------------------|---------------------------------------------------------------------------------------------------------|
| **Where**          | dcu_main.c, main_wait_tick(), assignment to s_load_pct. One place.                                      |
| **Releases**       | 3.4.0 onward                                                                                            |
| **Reason**         | Result is a percentage and always fits in 8 bits.                                                       |
| **Why it is safe** | used is limited to 625 on the lines above, so used \* 100 is at most 62,500 and the result at most 100. |
| **Approved**       |                                                                                                         |
| **Purchaser**      |                                                                                                         |

##### Register history

| **Rev** | **Date**    | **Change**                                    |
|---------|-------------|-----------------------------------------------|
| 8       | 12 Mar 2026 | DR-07 opened.                                 |
| 7       | 9 Dec 2025  | DR-01 to DR-06 accepted by purchaser.         |
| 6       | 14 Nov 2025 | Register taken over from DCU-32. DR-05 added. |

## PMC-SDP-014\_enforcement\_plan\_rev5.xlsx

[Open the file](inputs/PMC-SDP-014_enforcement_plan_rev5.xlsx) · Excel workbook, 13 KB

**Sheet: Cover**

| Passyunk Motion Controls, Inc. |   |   |   |
|---|---|---|---|
| Guideline Enforcement and Re-categorization Plan, DCU-40 firmware |   |   |   |
| Document | PMC-SDP-014 |   |   |
| Revision | 5 |   |   |
| Date | 2025-11-14 |   |   |
| Prepared by | Piotr Robertson, Firmware |   |   |
| Approved by | Steven Patel, Software Development Manager |   |   |
| Written to | MISRA C:2012, Third Edition, March 2013 |   |   |
| Language | C99 |   |   |
| Compiler | MPLAB XC16 |   |   |
| Analyzer | Corvex CSA 7.2, single-unit mode |   |   |
| How to read the Plan sheet |   |   |   |
| Category is the category used on this project. The analyzer is configured from this column. |   |   |   |
| Enforced by says how the guideline is checked. Guidelines marked None are switched off in the analyzer. |   |   |   |
| Manual review is done by QA when the compliance summary is made, unless a closed record is named in Remarks. |   |   |   |
| Revision history |   |   |   |
| Rev | Date | By | Change |
| 5 | 2025-11-14 | P. Robertson | Taken over from DCU-32 plan. Remarks updated for DCU-40. |
| 4 | 2024-06-03 | P. Robertson | 9.1, 13.3, 14.4, 17.7 reviewed with S. Patel. |
| 3 | 2022-09-20 | V. Huang | Analyzer changed to Corvex CSA. |

**Sheet: Plan**

| Guideline | Subject | Category | Enforced by | Remarks |
|---|---|---|---|---|
| Dir 1.1 | Implementation-defined behavior documented and understood | Required | Manual review | Closed by review record QR-118, D. Castro, 12 Mar 2026. |
| Dir 2.1 | All files compile without errors | Required | Manual review | Closed by build log 3.4.0-rc2, 24 Mar 2026. Build server repeats it for each candidate. |
| Dir 3.1 | Code traceable to requirements | Required | Manual review | Trace matrix TM-40 Rev 9. Unit level, no change in rc3. |
| Dir 4.1 | Run-time failures minimized | Required | Manual review | QA, when the compliance summary is made. |
| Dir 4.2 | Assembly language documented | Advisory | Tool |   |
| Dir 4.3 | Assembly language encapsulated | Required | Tool |   |
| Dir 4.4 | No commented-out code | Advisory | Tool |   |
| Dir 4.5 | Visually ambiguous identifiers in one name space | Disapplied | None | Covered by code review. |
| Dir 4.6 | Sized typedefs instead of basic numeric types | Advisory | Tool |   |
| Dir 4.7 | Returned error information is tested | Required | Manual review | QA, when the compliance summary is made. |
| Dir 4.8 | Hide structures not dereferenced in a unit | Advisory | Tool |   |
| Dir 4.9 | Function preferred to function-like macro | Advisory | Tool | See DR-02. |
| Dir 4.10 | Header included once only | Required | Tool |   |
| Dir 4.11 | Values passed to library functions checked | Required | Tool and manual review | QA, when the compliance summary is made. |
| Dir 4.12 | No dynamic memory allocation | Required | Tool | No heap configured in the linker file. |
| Dir 4.13 | Resource functions called in proper sequence | Advisory | Manual review | QA, when the compliance summary is made. |
| Rule 1.1 | Standard C syntax and limits | Required | Tool |   |
| Rule 1.2 | Language extensions | Advisory | Tool |   |
| Rule 1.3 | No undefined or critical unspecified behavior | Required | Tool and manual review | QA, when the compliance summary is made. |
| Rule 2.1 | Unreachable code | Required | Tool and manual review | QA, when the compliance summary is made. |
| Rule 2.2 | Dead code | Required | Tool and manual review | QA, when the compliance summary is made. |
| Rule 2.3 | Unused type declarations | Advisory | Tool |   |
| Rule 2.4 | Unused tag declarations | Advisory | Tool |   |
| Rule 2.5 | Unused macro declarations | Advisory | Tool |   |
| Rule 2.6 | Unused labels | Advisory | Tool |   |
| Rule 2.7 | Unused parameters | Disapplied | None | Callback signatures. |
| Rule 3.1 | Comment markers inside comments | Required | Tool |   |
| Rule 3.2 | Line splicing in // comments | Required | Tool |   |
| Rule 4.1 | Octal and hex escapes terminated | Required | Tool |   |
| Rule 4.2 | Trigraphs | Advisory | Tool |   |
| Rule 5.1 | External identifiers distinct | Required | Tool |   |
| Rule 5.2 | Same-scope identifiers distinct | Required | Tool |   |
| Rule 5.3 | Inner identifier hides outer | Required | Tool |   |
| Rule 5.4 | Macro identifiers distinct | Required | Tool |   |
| Rule 5.5 | Identifiers distinct from macro names | Required | Tool |   |
| Rule 5.6 | Typedef name unique | Required | Tool |   |
| Rule 5.7 | Tag name unique | Required | Tool |   |
| Rule 5.8 | External identifiers unique | Required | Tool |   |
| Rule 5.9 | Internal-linkage identifiers unique | Advisory | Tool |   |
| Rule 6.1 | Bit-field types | Required | Tool |   |
| Rule 6.2 | Single-bit fields not signed | Required | Tool |   |
| Rule 7.1 | Octal constants | Required | Tool |   |
| Rule 7.2 | U suffix on unsigned constants | Required | Tool |   |
| Rule 7.3 | Lower-case l suffix | Required | Tool |   |
| Rule 7.4 | String literal to non-const pointer | Required | Tool |   |
| Rule 8.1 | Types stated explicitly | Required | Tool |   |
| Rule 8.2 | Prototype form, named parameters | Required | Tool |   |
| Rule 8.3 | Same names and qualifiers in all declarations | Required | Tool |   |
| Rule 8.4 | Compatible declaration visible at definition | Required | Tool |   |
| Rule 8.5 | External declared once, in one file | Required | Tool |   |
| Rule 8.6 | One external definition | Required | Tool |   |
| Rule 8.7 | External linkage used in one unit only | Advisory | Tool |   |
| Rule 8.8 | static on all internal-linkage declarations | Required | Tool |   |
| Rule 8.9 | Block scope if used in one function | Advisory | Tool |   |
| Rule 8.10 | inline functions static | Required | Tool |   |
| Rule 8.11 | Size stated for external arrays | Advisory | Tool |   |
| Rule 8.12 | Implicit enumerator values unique | Required | Tool |   |
| Rule 8.13 | Pointer to const where possible | Advisory | Tool |   |
| Rule 8.14 | restrict not used | Required | Tool |   |

… (100 more rows in the original file)

## PMC-VVP-140\_release\_plan\_3.4.0.xlsx

[Open the file](inputs/PMC-VVP-140_release_plan_3.4.0.xlsx) · Excel workbook, 8 KB

**Sheet: Re-verification**

| DCU-40 release 3.4.0, verification plan PMC-VVP-140 Rev 3 |   |   |
|---|---|---|
| Latoya Jones, Verification and Validation, 10 April 2026 |   |   |
| Unit changed | What is run again on the door rig | Rig days |
| door\_ctrl.c | Full door sequence, obstruction, lock, interlock | 4 |
| edge\_sense.c | Edge strips, all fault cases, hot and cold | 3 |
| nvlog.c | Event log, power-fail | 2 |
| mvb\_link.c | Vehicle bus conformance with bus tester | 4 |
| dcu\_main.c | Start-up, tick timing, watchdog | 1 |
| Whole build | System regression. Always last, after any change. | 2 |
| A changed header counts as a change to every unit that includes it. |   |   |
| One unit on the rig at a time. Rig days are whole days and do not depend on how much of the unit changed. |   |   |
| Nothing from the rc3 candidate has been on the rig yet. mvb\_link.c, dcu\_main.c, door\_ctrl.c and edge\_sense.c were verified as they stand on rc1. |   |   |
| Static analysis runs overnight on the build server and takes no rig time. |   |   |
| Corrected source in by the evening of 14 April can go on the rig on 15 April. |   |   |
| Delivery goes out on the working day after the regression ends. |   |   |
| S. Patel, 10 April: only nvlog.c has changed since rc1. If we leave the rest alone and deviate what is open, that is 4 rig days and we finish on 20 April. |   |   |

**Sheet: Rig calendar**

| Date | Door rig |
|---|---|
| 2026-04-13 | DCU-32 service release |
| 2026-04-14 | DCU-32 service release |
| 2026-04-15 | Free for DCU-40 |
| 2026-04-16 | Free for DCU-40 |
| 2026-04-17 | Free for DCU-40 |
| 2026-04-20 | Free for DCU-40 |
| 2026-04-21 | Free for DCU-40 |
| 2026-04-22 | Closed. Load cell calibration. |
| 2026-04-23 | Free for DCU-40 |
| 2026-04-24 | Free for DCU-40 |
| 2026-04-27 | Free for DCU-40 |
| 2026-04-28 | Free for DCU-40 |
| 2026-04-29 | Free for DCU-40 |
| 2026-04-30 | Free for DCU-40 |
| 2026-05-01 | Free for DCU-40 |
| 2026-05-04 | DCU-32 service release |
| 2026-05-05 | DCU-32 service release |
| 2026-05-06 | Free for DCU-40 |
| 2026-05-07 | Free for DCU-40 |
| 2026-05-08 | Free for DCU-40 |
| 2026-05-11 | Free for DCU-40 |
| 2026-05-12 | Free for DCU-40 |
| 2026-05-13 | Free for DCU-40 |
| 2026-05-14 | Free for DCU-40 |
| 2026-05-15 | Free for DCU-40 |

**Sheet: Release notes**

| Candidate | Date | Units changed | Change |
|---|---|---|---|
| 3.4.0-rc1 | 2026-03-12 | door\_ctrl.c Rev 33, edge\_sense.c Rev 19, mvb\_link.c Rev 22, dcu\_main.c Rev 25 | Lock retry (PR-1174). Life sign watch. Status sent at once on change. |
| 3.4.0-rc2 | 2026-03-24 | None | Build script only. Program file identical to rc1. |
| 3.4.0-rc3 | 2026-03-31 | nvlog.c Rev 44 | Event log drops the oldest event when full instead of stopping (PR-1187). Door phases removed from the record. |
| Release 3.4.0 goes to 22 cars in service on 3.3.2 and to new cars 23 to 30. |   |   |   |
| The FRAM map and the format mark have not changed since release 3.2. |   |   |   |
| Next planned release: 3.4.1, 17 July 2026. |   |   |   |

## corvex\_messages\_3.4.0-rc2.csv

[Open the file](inputs/corvex_messages_3.4.0-rc2.csv) · CSV table, 7 KB

| Corvex CSA 7.2.3 | message export |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Project | DCU-40 |   |   |   |   |   |
| Build | 3.4.0-rc2 |   |   |   |   |   |
| Run | 2026-03-24 18:42 | D. Castro |   |   |   |   |
| Rule pack | MISRA C:2012 (2013) | 159 loaded | 149 checked |   |   |   |
| Configuration | PMC-SDP-014 Rev 5 |   |   |   |   |   |
| Target model | char 8, short 16, int 16, long 32, pointer 16 |   |   |   |   |   |
| Analysis mode | single unit | cross-unit off |   |   |   |   |
| Inline suppressions honored | 3 |   |   |   |   |   |
| Messages | 66 |   |   |   |   |   |
| Unit | Rev | Lines |   |   |   |   |
| dcu\_api.h | 27 | 97 |   |   |   |   |
| dcu\_hw.h | 12 | 83 |   |   |   |   |
| dcu\_main.c | 25 | 115 |   |   |   |   |
| door\_ctrl.c | 33 | 492 |   |   |   |   |
| edge\_sense.c | 19 | 180 |   |   |   |   |
| mvb\_link.c | 22 | 181 |   |   |   |   |
| nvlog.c | 41 | 296 |   |   |   |   |
| Msg | File | Line | Guideline | Category | Message | Deviation |
| 1 | dcu\_api.h | 22 | Dir 4.9 | Advisory | Function-like macro 'DCU\_MS\_TO\_TICKS' defined | DR-02 |
| 2 | dcu\_hw.h | 16 | Dir 4.9 | Advisory | Function-like macro 'HW\_REG16' defined | DR-02 |
| 3 | dcu\_main.c | 30 | Rule 17.7 | Advisory | Return value of 'nvlog\_append' is discarded |   |
| 4 | dcu\_main.c | 44 | Rule 11.4 | Advisory | Conversion between integer '0x0802' and pointer to object | DR-01 |
| 5 | dcu\_main.c | 54 | Rule 11.4 | Advisory | Conversion between integer '0x0800' and pointer to object | DR-01 |
| 6 | dcu\_main.c | 59 | Rule 11.4 | Advisory | Conversion between integer '0x0800' and pointer to object | DR-01 |
| 7 | dcu\_main.c | 104 | Rule 17.7 | Advisory | Return value of 'nvlog\_append' is discarded |   |
| 8 | dcu\_main.c | 106 | Rule 14.3 | Required | Controlling expression is invariant (always true) |   |
| 9 | dcu\_main.c | 109 | Rule 11.4 | Advisory | Conversion between integer '0x0804' and pointer to object | DR-01 |
| 10 | door\_ctrl.c | 53 | Rule 8.4 | Required | No visible declaration for external object 'door\_force\_peak' |   |
| 11 | door\_ctrl.c | 62 | Rule 10.8 | Required | Composite expression of essential type 'unsigned int' cast to wider type 'unsigned long' | DR-03 |
| 12 | door\_ctrl.c | 70 | Rule 11.4 | Advisory | Conversion between integer '0x0E00' and pointer to object | DR-01 |
| 13 | door\_ctrl.c | 78 | Rule 11.4 | Advisory | Conversion between integer '0x0C04' and pointer to object | DR-01 |
| 14 | door\_ctrl.c | 95 | Rule 11.4 | Advisory | Conversion between integer '0x0C04' and pointer to object | DR-01 |
| 15 | door\_ctrl.c | 99 | Rule 11.4 | Advisory | Conversion between integer '0x0C00' and pointer to object | DR-01 |
| 16 | door\_ctrl.c | 103 | Rule 11.4 | Advisory | Conversion between integer '0x0C02' and pointer to object | DR-01 |
| 17 | door\_ctrl.c | 112 | Rule 11.4 | Advisory | Conversion between integer '0x0E02' and pointer to object | DR-01 |
| 18 | door\_ctrl.c | 129 | Rule 11.4 | Advisory | Conversion between integer '0x0E02' and pointer to object | DR-01 |
| 19 | door\_ctrl.c | 137 | Rule 11.4 | Advisory | Conversion between integer '0x0E02' and pointer to object | DR-01 |
| 20 | door\_ctrl.c | 159 | Rule 11.4 | Advisory | Conversion between integer '0x0E02' and pointer to object | DR-01 |
| 21 | door\_ctrl.c | 169 | Rule 11.4 | Advisory | Conversion between integer '0x0340' and pointer to object | DR-01 |
| 22 | door\_ctrl.c | 171 | Rule 11.4 | Advisory | Conversion between integer '0x0360' and pointer to object | DR-01 |
| 23 | door\_ctrl.c | 175 | Rule 11.4 | Advisory | Conversion between integer '0x0342' and pointer to object | DR-01 |
| 24 | door\_ctrl.c | 177 | Rule 11.4 | Advisory | Conversion between integer '0x0362' and pointer to object | DR-01 |
| 25 | door\_ctrl.c | 180 | Rule 11.4 | Advisory | Conversion between integer '0x0E00' and pointer to object | DR-01 |
| 26 | door\_ctrl.c | 196 | Rule 12.1 | Advisory | Precedence of operators '+' and '&lt;' not made explicit |   |
| 27 | door\_ctrl.c | 254 | Rule 12.1 | Advisory | Precedence of operators '+' and '&gt;' not made explicit |   |
| 28 | door\_ctrl.c | 269 | Rule 15.7 | Required | 'if ... else if' construct not terminated with 'else' | DR-05 |
| 29 | door\_ctrl.c | 329 | Rule 20.7 | Required | Expansion of macro parameter 'ms' not enclosed in parentheses |   |
| 30 | door\_ctrl.c | 410 | Rule 16.3 | Required | Switch clause 'DOOR\_OPENING' not terminated by 'break' |   |
| 31 | door\_ctrl.c | 431 | Rule 16.3 | Required | Switch clause 'DOOR\_CLOSED\_LOCKED' not terminated by 'break' |   |
| 32 | edge\_sense.c | 31 | Rule 8.9 | Advisory | Object 's\_edge\_chan' could be defined at block scope |   |
| 33 | edge\_sense.c | 47 | Rule 11.4 | Advisory | Conversion between integer '0x0324' and pointer to object | DR-01 |
| 34 | edge\_sense.c | 47 | Rule 2.2 | Required | Result of expression is not used; statement may be dead code |   |
| 35 | edge\_sense.c | 48 | Rule 11.4 | Advisory | Conversion between integer '0x0320' and pointer to object | DR-01 |
| 36 | edge\_sense.c | 52 | Rule 11.4 | Advisory | Conversion between integer '0x0322' and pointer to object | DR-01 |
| 37 | edge\_sense.c | 54 | Rule 11.4 | Advisory | Conversion between integer '0x0324' and pointer to object | DR-01 |
| 38 | edge\_sense.c | 99 | Rule 9.1 | Required | Variable 'state' may be read before it is set | DR-04 |
| 39 | edge\_sense.c | 132 | Rule 18.1 | Required | Array index may be out of range for 's\_edge\_chan' |   |
| 40 | edge\_sense.c | 154 | Rule 8.3 | Required | Parameter name 'leaf' differs from 'strip' in declaration at dcu\_api.h |   |
| 41 | mvb\_link.c | 38 | Rule 11.4 | Advisory | Conversion between integer '0x4100' and pointer to object | DR-01 |

… (27 more rows in the original file)

## dcu\_api.h

[Open the file](inputs/dcu_api.h) · H file, 2 KB

```
/*---------------------------------------------------------------------------
 * Passyunk Motion Controls, Inc.                     Philadelphia, PA
 * DCU-40 Door Control Unit firmware
 *
 * File:     dcu_api.h       Rev 27      2026-03-05   P. Robertson
 * Purpose:  Shared types, fault codes and module interfaces.
 *           Included by every unit in the build.
 *---------------------------------------------------------------------------*/
#ifndef DCU_API_H
#define DCU_API_H

#include <stdint.h>
#include <stdbool.h>

/* Doors and edge strips */
#define DCU_DOOR_COUNT     (2U)
#define DCU_DOOR_FRONT     (0U)
#define DCU_STRIP_COUNT    (2U)

/* System tick */
#define DCU_TICK_MS        (5U)
#define DCU_MS_TO_TICKS(ms)  (ms / DCU_TICK_MS)

/* Fault codes. The code is also the bit number in g_fault_bits. */
#define DCU_FLT_RESTART    (0U)
#define DCU_FLT_EDGE       (1U)
#define DCU_FLT_OBSTRUCT   (2U)
#define DCU_FLT_LOCK       (3U)
#define DCU_FLT_NVM        (4U)
#define DCU_FLT_TIMEOUT    (5U)
#define DCU_FLT_LIFESIGN   (6U)
#define DCU_FLT_COUNT      (7U)

typedef enum
{
    DOOR_CLOSED_LOCKED = 0,
    DOOR_OPENING       = 1,
    DOOR_OPEN          = 2,
    DOOR_WARN          = 3,
    DOOR_CLOSING       = 4,
    DOOR_LOCKING       = 5,
    DOOR_REVERSING     = 6,
    DOOR_FAULTED       = 7
} door_phase_t;

typedef enum
{
    DOOR_CMD_NONE  = 0,
    DOOR_CMD_OPEN  = 1,
    DOOR_CMD_CLOSE = 2
} door_cmd_t;

typedef enum
{
    EDGE_CLEAR   = 0,
    EDGE_PRESSED = 1,
    EDGE_FAULT   = 2
} edge_state_t;

typedef struct
{
    door_phase_t phase;
    bool         locked;
    uint16_t     pos_mm;
    uint16_t     force_dn;      /* leaf force, 0.1 N */
    bool         obstructed;
    uint16_t     reversals;
} door_status_t;

/* dcu_main.c */
extern uint16_t g_fault_bits;
void     dcu_fault_raise(uint8_t code);
uint32_t dcu_time_ms(void);

/* door_ctrl.c */
void     door_init(void);
void     door_tick(void);
bool     door_command(uint8_t door, door_cmd_t cmd);
void     door_get_status(uint8_t door, door_status_t *status);

/* edge_sense.c */
void         edge_init(void);
void         edge_tick(void);
edge_state_t edge_read(uint8_t door, uint8_t strip);
bool         edge_take_trip(uint8_t door);

/* nvlog.c */
void     nvlog_init(void);
bool     nvlog_append(uint8_t code, uint16_t param);
uint16_t nvlog_count(void);

/* mvb_link.c */
void     mvb_init(void);
void     mvb_poll(void);
void     mvb_send_status(const door_status_t st[DCU_DOOR_COUNT], uint8_t load_pct);

#endif /* DCU_API_H */
```

## dcu\_hw.h

[Open the file](inputs/dcu_hw.h) · H file, 3 KB

```
/*---------------------------------------------------------------------------
 * Passyunk Motion Controls, Inc.                     Philadelphia, PA
 * DCU-40 Door Control Unit firmware
 *
 * File:     dcu_hw.h        Rev 12      2026-02-11   P. Robertson
 * Purpose:  Register map and board I/O for the DCU-40 main board (PCB 40-118 F)
 * Part:     dsPIC33EP512MU810, 60 MIPS
 * Compiler: MPLAB XC16 v2.10, -std=c99 -O1
 *---------------------------------------------------------------------------*/
#ifndef DCU_HW_H
#define DCU_HW_H

#include <stdint.h>

/* Access to a 16-bit special function register at a fixed address */
#define HW_REG16(addr)     (*(volatile uint16_t *)(addr))

/* Timer 1: 5 ms system tick, 625 counts per tick */
#define HW_T1_FLAG         HW_REG16(0x0800U)
#define HW_T1_COUNT        HW_REG16(0x0802U)
#define HW_T1_EXPIRED      (0x0001U)

/* Watchdog service register */
#define HW_WDT_KEY         HW_REG16(0x0804U)
#define HW_WDT_SERVICE     (0x5743U)

/* 12-bit ADC. Reading HW_ADC_BUF clears HW_ADC_DONE. */
#define HW_ADC_CTRL        HW_REG16(0x0320U)
#define HW_ADC_STAT        HW_REG16(0x0322U)
#define HW_ADC_BUF         HW_REG16(0x0324U)
#define HW_ADC_START       (0x0100U)
#define HW_ADC_DONE        (0x0001U)
#define HW_ADC_MASK        (0x0FFFU)

/* Motor current channels, converted continuously by ADC2 in hardware */
#define HW_IMOT_FRONT      HW_REG16(0x0340U)
#define HW_IMOT_REAR       HW_REG16(0x0342U)

/* Leaf position from the quadrature encoders, in mm. 0 = closed. */
#define HW_POS_FRONT       HW_REG16(0x0360U)
#define HW_POS_REAR        HW_REG16(0x0362U)

/* Motor bridge: duty in 0.1 %, direction in HW_DIR */
#define HW_PWM_FRONT       HW_REG16(0x0C00U)
#define HW_PWM_REAR        HW_REG16(0x0C02U)
#define HW_DIR             HW_REG16(0x0C04U)
#define HW_DIR_FRONT_CLOSE (0x0001U)
#define HW_DIR_REAR_CLOSE  (0x0002U)

/* Discrete inputs */
#define HW_DI              HW_REG16(0x0E00U)
#define HW_DI_ZERO_SPEED   (0x0001U)
#define HW_DI_LOCK_FRONT   (0x0010U)
#define HW_DI_LOCK_REAR    (0x0020U)

/* Discrete outputs */
#define HW_DO              HW_REG16(0x0E02U)
#define HW_DO_LOCK_FRONT   (0x0001U)
#define HW_DO_LOCK_REAR    (0x0002U)
#define HW_DO_CHIME        (0x0010U)

/* Serial FRAM controller (event log) */
#define HW_FRAM_ADDR       HW_REG16(0x0A00U)
#define HW_FRAM_DATA       HW_REG16(0x0A02U)
#define HW_FRAM_CMD        HW_REG16(0x0A04U)
#define HW_FRAM_STAT       HW_REG16(0x0A06U)
#define HW_FRAM_READ       (0x0001U)
#define HW_FRAM_WRITE      (0x0002U)
#define HW_FRAM_BUSY       (0x0001U)
#define HW_FRAM_ERROR      (0x0002U)

/* Vehicle bus (MVB) interface card. Both port buffers are 16 bytes long and
 * start on an even address. The card checks the frame check sequence. */
#define HW_MVB_STAT        HW_REG16(0x4000U)
#define HW_MVB_CTRL        HW_REG16(0x4002U)
#define HW_MVB_RXRDY       (0x0001U)
#define HW_MVB_TXBSY       (0x0002U)
#define HW_MVB_RXACK       (0x0001U)
#define HW_MVB_TXGO        (0x0002U)
#define HW_MVB_RX_BASE     (0x4100U)
#define HW_MVB_TX_BASE     (0x4110U)

#endif /* DCU_HW_H */
```

## dcu\_main.c

[Open the file](inputs/dcu_main.c) · C file, 3 KB

```
/*---------------------------------------------------------------------------
 * Passyunk Motion Controls, Inc.                     Philadelphia, PA
 * DCU-40 Door Control Unit firmware
 *
 * File:     dcu_main.c      Rev 25      2026-03-05   V. Huang
 * Purpose:  Start-up, 5 ms system tick, fault bits and status reporting.
 *---------------------------------------------------------------------------*/
#include <string.h>
#include "dcu_hw.h"
#include "dcu_api.h"

#define TICK_COUNTS        (625U)
#define STATUS_PERIOD_MS   (100U)

uint16_t g_fault_bits = 0U;

static uint32_t      s_time_ms  = 0U;
static uint16_t      s_send_age = 0U;
static uint8_t       s_load_pct = 0U;
static door_status_t s_last[DCU_DOOR_COUNT];

/*---------------------------------------------------------------------------
 * Set a fault bit and log the event. Bits stay set until power-down.
 *---------------------------------------------------------------------------*/
void dcu_fault_raise(uint8_t code)
{
    if (code < DCU_FLT_COUNT)
    {
        g_fault_bits |= (uint16_t)((uint16_t)1U << code);
        nvlog_append(code, g_fault_bits);
    }
}

uint32_t dcu_time_ms(void)
{
    return s_time_ms;
}

/*---------------------------------------------------------------------------
 * Wait for the 5 ms timer and note how much of the last tick was used
 *---------------------------------------------------------------------------*/
static void main_wait_tick(void)
{
    uint16_t used = HW_T1_COUNT;

    if (used > TICK_COUNTS)
    {
        used = TICK_COUNTS;
    }

    /* corvex-suppress-next 10.3 */
    s_load_pct = (used * 100U) / TICK_COUNTS;

    while ((HW_T1_FLAG & HW_T1_EXPIRED) == 0U)
    {
        /* idle */
    }

    HW_T1_FLAG = 0U;
    s_time_ms += DCU_TICK_MS;
}

/*---------------------------------------------------------------------------
 * Send status to the vehicle at once when something changes, otherwise every
 * 100 ms
 *---------------------------------------------------------------------------*/
static void main_report(void)
{
    door_status_t st[DCU_DOOR_COUNT];
    uint8_t       door;
    bool          send = false;

    s_send_age++;

    if (s_send_age >= (STATUS_PERIOD_MS / DCU_TICK_MS))
    {
        send = true;
    }

    for (door = 0U; door < DCU_DOOR_COUNT; door++)
    {
        door_get_status(door, &st[door]);

        if (memcmp(&st[door], &s_last[door], sizeof(door_status_t)) != 0)
        {
            s_last[door] = st[door];
            send = true;
        }
    }

    if (send)
    {
        s_send_age = 0U;
        mvb_send_status(st, s_load_pct);
    }
}

int main(void)
{
    nvlog_init();
    edge_init();
    door_init();
    mvb_init();
    nvlog_append(DCU_FLT_RESTART, 0U);

    while (true)
    {
        main_wait_tick();
        HW_WDT_KEY = HW_WDT_SERVICE;
        mvb_poll();
        edge_tick();
        door_tick();
        main_report();
    }
}
```

## door\_ctrl.c

[Open the file](inputs/door_ctrl.c) · C file, 12 KB

```
/*---------------------------------------------------------------------------
 * Passyunk Motion Controls, Inc.                     Philadelphia, PA
 * DCU-40 Door Control Unit firmware
 *
 * File:     door_ctrl.c     Rev 33      2026-03-10   P. Robertson
 * Purpose:  Door sequence, obstruction response and locking for both doors.
 *
 * 2026-03-10  PR  Rev 33  lock retry added (PR-1174)
 * 2026-01-22  PR  Rev 32  dwell hold while open is requested
 * 2025-11-03  PR  Rev 31  ported from DCU-32
 *---------------------------------------------------------------------------*/
#include "dcu_hw.h"
#include "dcu_api.h"

/* Positions, mm */
#define POS_CLOSED_MM      (2U)
#define POS_OPEN_MM        (640U)
#define POS_SLOW_MM        (90U)

/* Motor duty, 0.1 % */
#define SPEED_OPEN         (850U)
#define SPEED_CLOSE        (620U)
#define SPEED_CREEP        (180U)
#define SPEED_STEP         (25U)

/* Timing, ms */
#define DWELL_MS           (3000U)
#define CHIME_MS           (1500U)
#define TRAVEL_MAX_MS      (8000U)
#define LOCK_CONFIRM_MS    (200U)
#define LOCK_RETRY_MS      (50U)
#define LOCK_RETRY_MAX     (2U)

/* Leaf force. 0.1 N = counts x 23 / 32. Limit 150.0 N. */
#define FORCE_GAIN         (23U)
#define FORCE_DIV          (32U)
#define FORCE_LIMIT_DN     (1500U)

typedef struct
{
    door_phase_t phase;
    uint16_t     timer;
    uint16_t     pos_mm;
    uint16_t     force_dn;
    uint16_t     speed;
    uint16_t     retry;
    uint16_t     reversals;
    bool         lock_made;
    bool         open_req;
} door_ctx_t;

static door_ctx_t s_door[DCU_DOOR_COUNT];
uint16_t door_force_peak[DCU_DOOR_COUNT];

/*---------------------------------------------------------------------------
 * Motor current (12-bit counts) to leaf force in 0.1 N
 *---------------------------------------------------------------------------*/
static uint16_t door_force(uint16_t counts)
{
    uint32_t scaled;

    scaled = (uint32_t)(counts * FORCE_GAIN);
    scaled = scaled / FORCE_DIV;

    return (uint16_t)scaled;
}

static bool door_zero_speed(void)
{
    return ((HW_DI & HW_DI_ZERO_SPEED) != 0U);
}

/*---------------------------------------------------------------------------
 * Set the motor duty and direction for one door
 *---------------------------------------------------------------------------*/
static void door_motor(uint8_t door, uint16_t duty, bool closing)
{
    uint16_t dir = HW_DIR;
    uint16_t bit = HW_DIR_REAR_CLOSE;

    if (door == DCU_DOOR_FRONT)
    {
        bit = HW_DIR_FRONT_CLOSE;
    }

    if (closing)
    {
        dir |= bit;
    }
    else
    {
        dir &= (uint16_t)(~bit);
    }

    HW_DIR = dir;

    if (door == DCU_DOOR_FRONT)
    {
        HW_PWM_FRONT = duty;
    }
    else
    {
        HW_PWM_REAR = duty;
    }
}

/*---------------------------------------------------------------------------
 * Drive or release the lock for one door
 *---------------------------------------------------------------------------*/
static void door_lock(uint8_t door, bool engage)
{
    uint16_t out = HW_DO;
    uint16_t bit = HW_DO_LOCK_REAR;

    if (door == DCU_DOOR_FRONT)
    {
        bit = HW_DO_LOCK_FRONT;
    }

    if (engage)
    {
        out |= bit;
    }
    else
    {
        out &= (uint16_t)(~bit);
    }

    HW_DO = out;
}

/*---------------------------------------------------------------------------
 * The chime sounds while either door is in the warning phase
 *---------------------------------------------------------------------------*/
static void door_chime(void)
{
    uint16_t out = HW_DO;
    uint16_t bit = HW_DO_CHIME;
    uint8_t  door;
    bool     sound = false;

    for (door = 0U; door < DCU_DOOR_COUNT; door++)
    {
        if (s_door[door].phase == DOOR_WARN)
        {
            sound = true;
        }
    }

    if (sound)
    {
        out |= bit;
    }
    else
    {
        out &= (uint16_t)(~bit);
    }

    HW_DO = out;
}

static void door_read_inputs(uint8_t door)
{
    uint16_t counts;
    uint16_t lock_bit;

    if (door == DCU_DOOR_FRONT)
    {
        counts = HW_IMOT_FRONT;
        lock_bit = HW_DI_LOCK_FRONT;
        s_door[door].pos_mm = HW_POS_FRONT;
    }
    else
    {
        counts = HW_IMOT_REAR;
        lock_bit = HW_DI_LOCK_REAR;
        s_door[door].pos_mm = HW_POS_REAR;
    }

    s_door[door].lock_made = ((HW_DI & lock_bit) != 0U);
    s_door[door].force_dn  = door_force(counts & HW_ADC_MASK);

    if (s_door[door].force_dn > door_force_peak[door])
    {
        door_force_peak[door] = s_door[door].force_dn;
    }
}

/*---------------------------------------------------------------------------
 * Next motor duty on the way up to the target. Slowing down is immediate.
 *---------------------------------------------------------------------------*/
static uint16_t door_ramp(uint16_t speed, uint16_t target)
{
    uint16_t next = target;

    if (speed + SPEED_STEP < target)
    {
        next = speed + SPEED_STEP;
    }

    return next;
}

static void door_enter(uint8_t door, door_phase_t phase)
{
    s_door[door].phase = phase;
    s_door[door].timer = 0U;
}

/*---------------------------------------------------------------------------
 * Obstruction: stop, then drive the leaf back to fully open
 *---------------------------------------------------------------------------*/
static void door_reverse(uint8_t door)
{
    door_motor(door, 0U, false);
    s_door[door].speed = 0U;

    if (s_door[door].reversals < UINT16_MAX)
    {
        s_door[door].reversals++;
    }

    dcu_fault_raise(DCU_FLT_OBSTRUCT);
    door_enter(door, DOOR_REVERSING);
}

static void door_fail(uint8_t door, uint8_t code)
{
    door_motor(door, 0U, false);
    s_door[door].speed = 0U;
    dcu_fault_raise(code);
    door_enter(door, DOOR_FAULTED);
}

/*---------------------------------------------------------------------------
 * Phase steps
 *---------------------------------------------------------------------------*/
static void door_step_opening(uint8_t door)
{
    uint16_t target = SPEED_OPEN;

    if (s_door[door].pos_mm >= POS_OPEN_MM)
    {
        door_motor(door, 0U, false);
        s_door[door].speed = 0U;
        door_enter(door, DOOR_OPEN);
    }
    else if (s_door[door].timer >= (TRAVEL_MAX_MS / DCU_TICK_MS))
    {
        door_fail(door, DCU_FLT_TIMEOUT);
    }
    else
    {
        if (s_door[door].pos_mm + POS_SLOW_MM > POS_OPEN_MM)
        {
            target = SPEED_CREEP;
        }
        s_door[door].speed = door_ramp(s_door[door].speed, target);
        door_motor(door, s_door[door].speed, false);
    }
}

static void door_step_open(uint8_t door)
{
    if (s_door[door].open_req)
    {
        s_door[door].timer = 0U;
    }
    else if (s_door[door].timer >= (DWELL_MS / DCU_TICK_MS))
    {
        (void)edge_take_trip(door);     /* start the chime with an empty latch */
        door_enter(door, DOOR_WARN);
    }
}

static void door_step_warn(uint8_t door)
{
    if (s_door[door].open_req)
    {
        door_enter(door, DOOR_OPEN);
    }
    else if (s_door[door].timer >= (CHIME_MS / DCU_TICK_MS))
    {
        s_door[door].speed = 0U;
        door_enter(door, DOOR_CLOSING);
    }
    else
    {
        /* keep sounding the chime */
    }
}

static void door_step_closing(uint8_t door)
{
    uint16_t target = SPEED_CLOSE;

    if (s_door[door].open_req || (s_door[door].force_dn >= FORCE_LIMIT_DN))
    {
        door_reverse(door);
    }
    else if (s_door[door].pos_mm <= POS_CLOSED_MM)
    {
        door_motor(door, 0U, true);
        s_door[door].speed = 0U;
        s_door[door].retry = 0U;
        door_lock(door, true);
        door_enter(door, DOOR_LOCKING);
    }
    else if (s_door[door].timer >= (TRAVEL_MAX_MS / DCU_TICK_MS))
    {
        door_fail(door, DCU_FLT_TIMEOUT);
    }
    else
    {
        if (s_door[door].pos_mm < POS_SLOW_MM)
        {
            target = SPEED_CREEP;
        }
        s_door[door].speed = door_ramp(s_door[door].speed, target);
        door_motor(door, s_door[door].speed, true);
    }
}

static void door_step_locking(uint8_t door)
{
    uint16_t limit;

    /* allow each retry a little longer than the last */
    limit = DCU_MS_TO_TICKS(LOCK_CONFIRM_MS + (s_door[door].retry * LOCK_RETRY_MS));

    if (s_door[door].lock_made)
    {
        door_enter(door, DOOR_CLOSED_LOCKED);
    }
    else if (s_door[door].timer >= limit)
    {
        if (s_door[door].retry < LOCK_RETRY_MAX)
        {
            s_door[door].retry++;
            s_door[door].timer = 0U;
            door_lock(door, true);
        }
        else
        {
            door_lock(door, false);
            door_fail(door, DCU_FLT_LOCK);
        }
    }
    else
    {
        /* wait for the lock switch */
    }
}

static void door_step_idle(uint8_t door)
{
    bool stopped = door_zero_speed();

    if (s_door[door].open_req && stopped)
    {
        door_lock(door, false);
        s_door[door].speed = 0U;
        door_enter(door, DOOR_OPENING);
    }
}

/*---------------------------------------------------------------------------
 * Public interface
 *---------------------------------------------------------------------------*/
void door_init(void)
{
    uint8_t door;

    for (door = 0U; door < DCU_DOOR_COUNT; door++)
    {
        s_door[door].phase     = DOOR_CLOSED_LOCKED;
        s_door[door].timer     = 0U;
        s_door[door].pos_mm    = 0U;
        s_door[door].force_dn  = 0U;
        s_door[door].speed     = 0U;
        s_door[door].retry     = 0U;
        s_door[door].reversals = 0U;
        s_door[door].lock_made = false;
        s_door[door].open_req  = false;
        door_force_peak[door]  = 0U;
        door_motor(door, 0U, true);
        door_lock(door, true);
    }
}

/*---------------------------------------------------------------------------
 * Called every system tick, after edge_tick()
 *---------------------------------------------------------------------------*/
void door_tick(void)
{
    uint8_t door;

    for (door = 0U; door < DCU_DOOR_COUNT; door++)
    {
        door_read_inputs(door);

        if (s_door[door].timer < UINT16_MAX)
        {
            s_door[door].timer++;
        }

        switch (s_door[door].phase)
        {
            case DOOR_OPENING:
            case DOOR_REVERSING:
                door_step_opening(door);
                break;

            case DOOR_OPEN:
                door_step_open(door);
                break;

            case DOOR_WARN:
                door_step_warn(door);
                break;

            case DOOR_CLOSING:
                door_step_closing(door);
                break;

            case DOOR_LOCKING:
                door_step_locking(door);
                break;

            case DOOR_CLOSED_LOCKED:
            case DOOR_FAULTED:
                door_step_idle(door);
                break;

            default:
                door_fail(door, DCU_FLT_TIMEOUT);
                break;
        }

        /* corvex-suppress-next 13.5 */
        if ((s_door[door].phase == DOOR_CLOSING) && edge_take_trip(door))
        {
            door_reverse(door);
        }
    }

    door_chime();
}

/*---------------------------------------------------------------------------
 * Door command from the vehicle bus. Returns false if the door number or the
 * command is not valid; the door then carries on with its last command.
 *---------------------------------------------------------------------------*/
bool door_command(uint8_t door, door_cmd_t cmd)
{
    bool valid = false;

    if (door < DCU_DOOR_COUNT)
    {
        switch (cmd)
        {
            case DOOR_CMD_OPEN:
                s_door[door].open_req = true;
                valid = true;
                break;

            case DOOR_CMD_CLOSE:
                s_door[door].open_req = false;
                valid = true;
                break;

            default:
                /* no change */
                break;
        }
    }

    return valid;
}

void door_get_status(uint8_t door, door_status_t *status)
{
    if (door < DCU_DOOR_COUNT)
    {
        status->phase      = s_door[door].phase;
        status->locked     = s_door[door].lock_made;
        status->pos_mm     = s_door[door].pos_mm;
        status->force_dn   = s_door[door].force_dn;
        status->obstructed = (s_door[door].phase == DOOR_REVERSING);
        status->reversals  = s_door[door].reversals;
    }
}
```

## edge\_sense.c

[Open the file](inputs/edge_sense.c) · C file, 5 KB

```
/*---------------------------------------------------------------------------
 * Passyunk Motion Controls, Inc.                     Philadelphia, PA
 * DCU-40 Door Control Unit firmware
 *
 * File:     edge_sense.c    Rev 19      2026-03-02   P. Robertson
 * Purpose:  Sensitive edge strips, two per door. Each strip ends in an 8k2
 *           resistor and is read through an 8k2 pull-up, so a healthy strip
 *           that nobody is touching reads close to mid scale.
 *
 * A trip is latched here the moment a strip stops reading clear. It stays
 * latched until the door controller takes it with edge_take_trip(). The door
 * controller empties the latch when the chime starts, so a strip pressed
 * during the chime still stops the door when it begins to close.
 *---------------------------------------------------------------------------*/
#include "dcu_hw.h"
#include "dcu_api.h"

/* Strip voltage limits, ADC counts (12 bit) */
#define EDGE_PRESSED_MAX   (1699U)
#define EDGE_CLEAR_MAX     (2400U)
#define EDGE_BROKEN_MIN    (3401U)
#define EDGE_MID_SCALE     (2048U)

#define EDGE_ADC_POLL_MAX  (200U)

static uint16_t     s_edge_filt[DCU_DOOR_COUNT][DCU_STRIP_COUNT];
static edge_state_t s_edge_state[DCU_DOOR_COUNT][DCU_STRIP_COUNT];
static bool         s_edge_trip[DCU_DOOR_COUNT];

/* ADC channel for each strip. Front door on connector J6, rear door on J7. */
static const uint16_t s_edge_chan[DCU_DOOR_COUNT][DCU_STRIP_COUNT] =
{
    { 8U, 9U },
    { 10U, 11U }
};

/*---------------------------------------------------------------------------
 * Convert one channel. Returns full scale (read as a broken strip) if the
 * converter does not answer.
 *---------------------------------------------------------------------------*/
static uint16_t edge_convert(uint16_t chan)
{
    uint16_t polls = 0U;
    uint16_t raw   = HW_ADC_MASK;
    bool     done  = false;

    (void)HW_ADC_BUF;                   /* drop any old result */
    HW_ADC_CTRL = HW_ADC_START | chan;

    while ((polls < EDGE_ADC_POLL_MAX) && (!done))
    {
        if (HW_ADC_STAT & HW_ADC_DONE)
        {
            raw  = HW_ADC_BUF & HW_ADC_MASK;
            done = true;
        }
        polls++;
    }

    return raw;
}

/*---------------------------------------------------------------------------
 * Three quarters old, one quarter new. Settles in about 50 ms.
 *---------------------------------------------------------------------------*/
static uint16_t edge_filter(uint16_t old_value, uint16_t raw)
{
    uint32_t acc = (uint32_t)old_value * 3U;

    acc += raw;

    return (uint16_t)(acc / 4U);
}

/*---------------------------------------------------------------------------
 * Filtered counts to strip state
 *---------------------------------------------------------------------------*/
static edge_state_t edge_classify(uint16_t counts)
{
    edge_state_t state;

    if (counts <= EDGE_PRESSED_MAX)
    {
        state = EDGE_PRESSED;
    }
    else if (counts <= EDGE_CLEAR_MAX)
    {
        state = EDGE_CLEAR;
    }
    else if (counts >= EDGE_BROKEN_MIN)
    {
        state = EDGE_FAULT;
    }
    else
    {
        /* 2401 to 3400 is not used by the 8k2 strip */
    }

    return state;
}

void edge_init(void)
{
    uint8_t door;
    uint8_t strip;

    for (door = 0U; door < DCU_DOOR_COUNT; door++)
    {
        for (strip = 0U; strip < DCU_STRIP_COUNT; strip++)
        {
            s_edge_filt[door][strip]  = EDGE_MID_SCALE;
            s_edge_state[door][strip] = EDGE_CLEAR;
        }
        s_edge_trip[door] = false;
    }
}

/*---------------------------------------------------------------------------
 * Called every system tick, before door_tick()
 *---------------------------------------------------------------------------*/
void edge_tick(void)
{
    uint8_t      door;
    uint8_t      strip;
    uint16_t     raw;
    edge_state_t now;

    for (door = 0U; door < DCU_DOOR_COUNT; door++)
    {
        for (strip = 0U; strip < DCU_STRIP_COUNT; strip++)
        {
            raw = edge_convert(s_edge_chan[door][strip]);
            s_edge_filt[door][strip] = edge_filter(s_edge_filt[door][strip], raw);
            now = edge_classify(s_edge_filt[door][strip]);

            if (now != EDGE_CLEAR)
            {
                s_edge_trip[door] = true;
            }

            if ((now == EDGE_FAULT) && (s_edge_state[door][strip] != EDGE_FAULT))
            {
                dcu_fault_raise(DCU_FLT_EDGE);
            }

            s_edge_state[door][strip] = now;
        }
    }
}

/*---------------------------------------------------------------------------
 * Last state of one strip. An unknown door or strip reads as a fault.
 *---------------------------------------------------------------------------*/
edge_state_t edge_read(uint8_t door, uint8_t leaf)
{
    edge_state_t state = EDGE_FAULT;

    if ((door < DCU_DOOR_COUNT) && (leaf < DCU_STRIP_COUNT))
    {
        state = s_edge_state[door][leaf];
    }

    return state;
}

/*---------------------------------------------------------------------------
 * Return the trip latch for one door and clear it
 *---------------------------------------------------------------------------*/
bool edge_take_trip(uint8_t door)
{
    bool trip = true;

    if (door < DCU_DOOR_COUNT)
    {
        trip = s_edge_trip[door];
        s_edge_trip[door] = false;
    }

    return trip;
}
```

## mvb\_link.c

[Open the file](inputs/mvb_link.c) · C file, 5 KB

```
/*---------------------------------------------------------------------------
 * Passyunk Motion Controls, Inc.                     Philadelphia, PA
 * DCU-40 Door Control Unit firmware
 *
 * File:     mvb_link.c      Rev 22      2026-02-24   V. Huang
 * Purpose:  Process data exchange with the vehicle control unit over MVB.
 *
 * From vehicle, every 32 ms:            To vehicle, on request from dcu_main:
 *    0-1   life sign, low byte first       0-1   life sign, low byte first
 *    2     door number                     2-3   fault bits, low byte first
 *    3     command 1 open, 2 close         4-7   front door
 *    4-15  not used                        8-11  rear door
 *                                         12-13  events in log, low byte first
 *                                         14     processor load, %
 *                                         15     spare, 0
 *---------------------------------------------------------------------------*/
#include "dcu_hw.h"
#include "dcu_api.h"

#define MVB_CMD_OPEN       (1U)
#define MVB_CMD_CLOSE      (2U)

#define MVB_LIFE_MAX_MS    (500U)

/* Offsets in the telegram to the vehicle */
#define TX_DOOR_FIRST      (4U)
#define TX_DOOR_LEN        (4U)
#define TX_LOG_LO          (12U)
#define TX_LOG_HI          (13U)
#define TX_LOAD            (14U)
#define TX_SPARE           (15U)

/* Flag bits in byte 1 of each door group */
#define TX_F_LOCKED        (0x01U)
#define TX_F_OBSTRUCTED    (0x02U)
#define TX_F_EDGE          (0x04U)

static volatile uint8_t * const s_mvb_rx = (volatile uint8_t *)HW_MVB_RX_BASE;
static volatile uint8_t * const s_mvb_tx = (volatile uint8_t *)HW_MVB_TX_BASE;

static uint16_t s_life_rx;
static uint16_t s_life_tx;
static uint16_t s_life_age;
static bool     s_life_lost;

static door_cmd_t mvb_decode(uint8_t raw)
{
    door_cmd_t cmd;

    switch (raw)
    {
        case MVB_CMD_OPEN:
            cmd = DOOR_CMD_OPEN;
            break;

        case MVB_CMD_CLOSE:
            cmd = DOOR_CMD_CLOSE;
            break;

        default:
            cmd = DOOR_CMD_NONE;
            break;
    }

    return cmd;
}

void mvb_init(void)
{
    s_life_rx   = 0U;
    s_life_tx   = 0U;
    s_life_age  = 0U;
    s_life_lost = false;
    HW_MVB_CTRL = HW_MVB_RXACK;
}

/*---------------------------------------------------------------------------
 * Take a telegram if one has arrived. Called every system tick. A telegram
 * with an unchanged life sign is ignored.
 *---------------------------------------------------------------------------*/
void mvb_poll(void)
{
    uint16_t life;
    uint8_t  door;
    uint8_t  raw;

    if (s_life_age < UINT16_MAX)
    {
        s_life_age++;
    }

    if (HW_MVB_STAT & HW_MVB_RXRDY)
    {
        /* corvex-suppress-next 11.3 (DR-06) */
        life = *(volatile uint16_t *)&s_mvb_rx[0];
        door = s_mvb_rx[2];
        raw  = s_mvb_rx[3];
        HW_MVB_CTRL = HW_MVB_RXACK;

        if (life != s_life_rx)
        {
            s_life_rx   = life;
            s_life_age  = 0U;
            s_life_lost = false;
            door_command(door, mvb_decode(raw));
        }
    }

    if ((s_life_age > (MVB_LIFE_MAX_MS / DCU_TICK_MS)) && (!s_life_lost))
    {
        s_life_lost = true;
        dcu_fault_raise(DCU_FLT_LIFESIGN);
    }
}

/*---------------------------------------------------------------------------
 * Flag byte for one door
 *---------------------------------------------------------------------------*/
static uint8_t mvb_flags(uint8_t door, const door_status_t *st)
{
    uint8_t flags = 0U;
    uint8_t strip;

    if (st->locked)
    {
        flags |= TX_F_LOCKED;
    }

    if (st->obstructed)
    {
        flags |= TX_F_OBSTRUCTED;
    }

    for (strip = 0U; strip < DCU_STRIP_COUNT; strip++)
    {
        if (edge_read(door, strip) != EDGE_CLEAR)
        {
            flags |= TX_F_EDGE;
        }
    }

    return flags;
}

/*---------------------------------------------------------------------------
 * Send door status. Skipped if the card is still busy with the last one; the
 * next call sends fresh data.
 *---------------------------------------------------------------------------*/
void mvb_send_status(const door_status_t st[DCU_DOOR_COUNT], uint8_t load_pct)
{
    uint8_t  door;
    uint8_t  base;
    uint16_t events;

    if (HW_MVB_STAT & HW_MVB_TXBSY)
    {
        /* still sending */
    }
    else
    {
        s_life_tx++;
        *(volatile uint16_t *)&s_mvb_tx[0] = s_life_tx;
        *(volatile uint16_t *)&s_mvb_tx[2] = g_fault_bits;

        for (door = 0U; door < DCU_DOOR_COUNT; door++)
        {
            base = TX_DOOR_FIRST + (door * TX_DOOR_LEN);
            s_mvb_tx[base]      = (uint8_t)st[door].phase;
            s_mvb_tx[base + 1U] = mvb_flags(door, &st[door]);
            s_mvb_tx[base + 2U] = (uint8_t)(st[door].pos_mm / 4U);
            s_mvb_tx[base + 3U] = (uint8_t)(st[door].force_dn / 16U);
        }

        events = nvlog_count();
        s_mvb_tx[TX_LOG_LO] = (uint8_t)(events & 0xFFU);
        s_mvb_tx[TX_LOG_HI] = (uint8_t)(events >> 8U);
        s_mvb_tx[TX_LOAD]   = load_pct;
        s_mvb_tx[TX_SPARE]  = 0U;
        HW_MVB_CTRL = HW_MVB_TXGO;
    }
}
```

## nvlog.c

[Open the file](inputs/nvlog.c) · C file, 9 KB

```
/*---------------------------------------------------------------------------
 * Passyunk Motion Controls, Inc.                     Philadelphia, PA
 * DCU-40 Door Control Unit firmware
 *
 * File:     nvlog.c         Rev 44      2026-03-31   P. Robertson
 * Purpose:  Event log in serial FRAM, with a working copy in RAM.
 *
 * 2026-03-31  PR  Rev 44  oldest event dropped when full, was stop-on-full
 *                         (PR-1187)
 * 2026-03-27  PR  Rev 43  memcpy result, loop bounds tidied
 * 2026-03-26  PR  Rev 42  door phases no longer logged, bytes 12-13 spare
 * 2026-02-19  PR  Rev 41  time stamp widened to 32 bits
 *
 * Record layout, 16 bytes:
 *    0      fault code
 *    1      sequence number, low byte
 *    2-3    parameter, high byte first
 *    4-7    time since power-up in ms, high byte first
 *    8-9    log count when written, high byte first
 *   10-11   fault bits, high byte first
 *   12-13   spare, FF
 *   14-15   CRC-16 over bytes 0 to 13, high byte first
 *
 * FRAM map:  0-1 format mark, 2-3 record count, 16 onward records
 *---------------------------------------------------------------------------*/
#include <string.h>
#include "dcu_hw.h"
#include "dcu_api.h"

#define NVLOG_MARK         (0x5A03U)
#define NVLOG_ADDR_MARK    (0U)
#define NVLOG_ADDR_COUNT   (2U)
#define NVLOG_ADDR_RECS    (16U)

#define NVLOG_REC_LEN      (16U)
#define NVLOG_DEPTH        (64U)
#define NVLOG_SPARE        (0xFFU)

#define CRC_START          (0xFFFFU)
#define CRC_POLY           (0x1021U)
#define CRC_TOP_BIT        (0x8000U)

#define FRAM_POLL_MAX      (400U)

static uint8_t  s_log[NVLOG_DEPTH][NVLOG_REC_LEN];
static uint16_t s_log_count;
static uint16_t s_log_seq;

/*---------------------------------------------------------------------------
 * FRAM access, one byte at a time
 *---------------------------------------------------------------------------*/
static bool fram_wait(void)
{
    uint16_t polls = 0U;
    uint16_t stat  = HW_FRAM_STAT;

    while (((stat & HW_FRAM_BUSY) != 0U) && (polls < FRAM_POLL_MAX))
    {
        stat = HW_FRAM_STAT;
        polls++;
    }

    return ((stat & (HW_FRAM_BUSY | HW_FRAM_ERROR)) == 0U);
}

static bool fram_write(uint16_t addr, uint8_t value)
{
    HW_FRAM_ADDR = addr;
    HW_FRAM_DATA = value;
    HW_FRAM_CMD  = HW_FRAM_WRITE;

    return fram_wait();
}

static bool fram_read(uint16_t addr, uint8_t *value)
{
    bool ok;

    HW_FRAM_ADDR = addr;
    HW_FRAM_CMD  = HW_FRAM_READ;
    ok = fram_wait();
    *value = (uint8_t)(HW_FRAM_DATA & 0xFFU);

    return ok;
}

static bool fram_write16(uint16_t addr, uint16_t value)
{
    bool ok_hi = fram_write(addr, (uint8_t)(value >> 8U));
    bool ok_lo = fram_write(addr + 1U, (uint8_t)(value & 0xFFU));

    return (ok_hi && ok_lo);
}

static bool fram_read16(uint16_t addr, uint16_t *value)
{
    uint8_t hi = 0U;
    uint8_t lo = 0U;
    bool ok_hi = fram_read(addr, &hi);
    bool ok_lo = fram_read(addr + 1U, &lo);

    *value = (uint16_t)((uint16_t)hi << 8U) | lo;

    return (ok_hi && ok_lo);
}

/*---------------------------------------------------------------------------
 * CRC-16 for one record, used when a record is written and when it is read
 * back at power-up
 *---------------------------------------------------------------------------*/
static uint16_t nvlog_crc(const uint8_t rec[NVLOG_REC_LEN])
{
    uint16_t crc = CRC_START;
    uint16_t i;
    uint16_t shift;

    for (i = 0U; i < sizeof(rec); i++)
    {
        crc ^= (uint16_t)((uint16_t)rec[i] << 8U);

        for (shift = 0U; shift < 8U; shift++)
        {
            if ((crc & CRC_TOP_BIT) != 0U)
            {
                crc = (uint16_t)(crc << 1U) ^ CRC_POLY;
            }
            else
            {
                crc = (uint16_t)(crc << 1U);
            }
        }
    }

    return crc;
}

/*---------------------------------------------------------------------------
 * Build one record, CRC included
 *---------------------------------------------------------------------------*/
static void nvlog_pack(uint8_t rec[NVLOG_REC_LEN], uint8_t code, uint16_t param)
{
    uint32_t now = dcu_time_ms();
    uint16_t crc;

    rec[0]  = code;
    rec[1]  = (uint8_t)(s_log_seq & 0xFFU);
    rec[2]  = param >> 8U;
    rec[3]  = param & 0xFFU;
    rec[4]  = (uint8_t)(now >> 24U);
    rec[5]  = (uint8_t)((now >> 16U) & 0xFFU);
    rec[6]  = (uint8_t)((now >> 8U) & 0xFFU);
    rec[7]  = (uint8_t)(now & 0xFFU);
    rec[8]  = (uint8_t)(s_log_count >> 8U);
    rec[9]  = (uint8_t)(s_log_count & 0xFFU);
    rec[10] = (uint8_t)(g_fault_bits >> 8U);
    rec[11] = (uint8_t)(g_fault_bits & 0xFFU);
    rec[12] = NVLOG_SPARE;
    rec[13] = NVLOG_SPARE;

    crc = nvlog_crc(rec);
    rec[14] = (uint8_t)(crc >> 8U);
    rec[15] = (uint8_t)(crc & 0xFFU);
}

static uint16_t nvlog_slot_addr(uint16_t slot)
{
    return (NVLOG_ADDR_RECS + (slot * NVLOG_REC_LEN));
}

/*---------------------------------------------------------------------------
 * Put one record in a slot, in RAM and in FRAM
 *---------------------------------------------------------------------------*/
static bool nvlog_store(uint16_t slot, uint8_t rec[NVLOG_REC_LEN])
{
    uint16_t addr = nvlog_slot_addr(slot);
    uint16_t i;
    bool     ok   = true;
    bool     done;

    (void)memcpy(&s_log[slot][0], &rec[0], NVLOG_REC_LEN);

    for (i = 0U; i < NVLOG_REC_LEN; i++)
    {
        done = fram_write(addr + i, rec[i]);
        ok   = ok && done;
    }

    return ok;
}

/*---------------------------------------------------------------------------
 * Log full: move every record down one slot so the oldest is lost, and bring
 * FRAM into line with RAM
 *---------------------------------------------------------------------------*/
static bool nvlog_drop_oldest(void)
{
    uint16_t slot;
    uint16_t i;
    bool     ok = true;
    bool     done;

    (void)memcpy(&s_log[0], &s_log[1], sizeof(s_log) - sizeof(s_log[0]));
    s_log_count = NVLOG_DEPTH - 1U;

    for (slot = 0U; slot < s_log_count; slot++)
    {
        for (i = 0U; i < NVLOG_REC_LEN; i++)
        {
            done = fram_write(nvlog_slot_addr(slot) + i, s_log[slot][i]);
            ok   = ok && done;
        }
    }

    return ok;
}

/*---------------------------------------------------------------------------
 * Read one record from FRAM into RAM. Returns false if the CRC is wrong.
 *---------------------------------------------------------------------------*/
static bool nvlog_load(uint16_t slot)
{
    uint16_t addr = nvlog_slot_addr(slot);
    uint16_t i;
    uint16_t stored;
    uint16_t actual;
    bool     ok   = true;
    bool     done;

    for (i = 0U; i < NVLOG_REC_LEN; i++)
    {
        done = fram_read(addr++, &s_log[slot][i]);
        ok   = ok && done;
    }

    stored = (uint16_t)((uint16_t)s_log[slot][14] << 8U) | s_log[slot][15];
    actual = nvlog_crc(&s_log[slot][0]);

    return (ok && (stored == actual));
}

/*---------------------------------------------------------------------------
 * Power-up. A log with a different format mark is started afresh.
 *---------------------------------------------------------------------------*/
void nvlog_init(void)
{
    uint16_t mark   = 0U;
    uint16_t stored = 0U;
    uint16_t slot   = 0U;
    bool     ok     = fram_read16(NVLOG_ADDR_MARK, &mark);
    bool     good   = true;

    s_log_count = 0U;
    s_log_seq   = 0U;

    if (ok && (mark == NVLOG_MARK))
    {
        ok = fram_read16(NVLOG_ADDR_COUNT, &stored);

        if (stored > NVLOG_DEPTH)
        {
            stored = NVLOG_DEPTH;
        }

        while ((slot < stored) && good)
        {
            good = nvlog_load(slot);

            if (good)
            {
                s_log_seq = (uint16_t)s_log[slot][1] + 1U;
                slot++;
            }
        }

        s_log_count = slot;         /* keep what reads back correctly */
    }
    else
    {
        ok = fram_write16(NVLOG_ADDR_MARK, NVLOG_MARK);
    }

    if ((!ok) || (!good))
    {
        dcu_fault_raise(DCU_FLT_NVM);
    }
}

/*---------------------------------------------------------------------------
 * Add one event. Returns false if it could not be stored.
 *---------------------------------------------------------------------------*/
bool nvlog_append(uint8_t code, uint16_t param)
{
    uint8_t rec[NVLOG_REC_LEN];
    bool    ok_drop  = true;
    bool    ok_rec;
    bool    ok_count;

    if (s_log_count >= NVLOG_DEPTH)
    {
        ok_drop = nvlog_drop_oldest();
    }

    nvlog_pack(rec, code, param);
    ok_rec = nvlog_store(s_log_count, rec);
    s_log_seq++;
    s_log_count++;
    ok_count = fram_write16(NVLOG_ADDR_COUNT, s_log_count);

    if ((!ok_drop) || (!ok_rec) || (!ok_count))
    {
        dcu_fault_raise(DCU_FLT_NVM);
    }

    return (ok_drop && ok_rec && ok_count);
}

uint16_t nvlog_count(void)
{
    return s_log_count;
}
```
