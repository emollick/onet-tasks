# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_RDMS\_UAT\_Plan\_RM-UAT-01\_Rev2.docx

[Open the file](inputs/01_RDMS_UAT_Plan_RM-UAT-01_Rev2.docx) · Word document, 44 KB

**Yellow Mill Hydraulics, Inc.**

**User Acceptance Test Plan  
Records and Document Management System (RDMS)**

[TABLE]

| **Rev** | **Date**   | **Change**                                                                                                                        |
|---------|------------|-----------------------------------------------------------------------------------------------------------------------------------|
| 1       | 07/10/2026 | First issue.                                                                                                                      |
| 2       | 08/14/2026 | Added OPS-03 and AUD-03 at the request of Operations and the Ansonia Rotorcraft quality representative. Hours added to Section 9. |

#### 1. Purpose

This plan governs acceptance testing of RDMS, the system that replaces PlantFile 6.4 for controlled documents and quality records at the Seaview Avenue plant in Bridgeport. RDMS is built on Microsoft SharePoint Online and Microsoft Purview by Larkfield Content Systems, LLC under SOW LCS-2026-017. Passing this plan is the condition for acceptance under Section 7 of that SOW.

#### 2. What is tested

The test site /sites/ymh-rdms-uat holds a full load of PlantFile: drawings, travelers, inspection and material records, purchase orders, export, calibration and training records. Larkfield keeps a separate development site, /sites/ymh-rdms-dev. The PlantFile export of August 21, 2026 is the reference for all comparison tests.

#### 3. Who does what

- Acceptance tests are carried out by YMH staff. Larkfield corrects defects and attends in support.

- Kelly Wang coordinates testing. Otis Hart administers accounts and groups. Duane Cunningham is the Document Control lead. Igor Banks is the export compliance reference.

- Henry Hawkins leads configuration for Larkfield. Gary Martin is Larkfield's project manager.

- Test accounts: uat.shop01 (shop floor), uat.qa01 (quality), uat.eng01 (engineering), uat.dc01 (document control).

#### 4. Libraries

| **Library**        | **Record classes**           | **Open to**                                 |
|--------------------|------------------------------|---------------------------------------------|
| ENG-GEN            | ENG-00 not ITAR-controlled   | All staff read; Engineering edits           |
| ENG-ITAR           | ENG-00 ITAR-controlled       | See SEC-03                                  |
| MFG-GEN / MFG-ITAR | MFG-10, MFG-40               | All staff read / see SEC-03                 |
| QA-GEN / QA-ITAR   | QA-10, QA-40, MTL-10, MTL-40 | All staff read; Quality edits / see SEC-03  |
| PUR                | PUR-07                       | All staff read; Purchasing and Finance edit |
| EXP-RESTR          | EXP-05                       | Export Compliance, Shipping                 |
| CAL                | CAL-03                       | All staff read; Quality edits               |
| HR-RESTR           | TRN-05                       | Human Resources, Records                    |

#### 5. Recording results

Each run is entered in the execution log with date, tester, objects used and what was seen. Runs on the test site can be traced in the RDMS audit log by account, time (UTC) and object. One of four results is given to each test:

| **Result**   | **Meaning**                                                                    |
|--------------|--------------------------------------------------------------------------------|
| Pass         | The evidence shows that the acceptance criterion is met.                       |
| Fail         | The evidence shows that the criterion is not met.                              |
| Inconclusive | The test was run, but the evidence does not show whether the criterion is met. |
| Not run      | The test has not been carried out, for whatever reason.                        |

#### 6. Defects

| **Severity** | **Meaning**                                                                                                 |
|--------------|-------------------------------------------------------------------------------------------------------------|
| 1            | Records lost, altered or destroyed, controlled information disclosed, or a legal or contract duty breached. |
| 2            | A required function is missing or wrong, with no acceptable workaround.                                     |
| 3            | A required function is impaired, with an acceptable workaround.                                             |
| 4            | Appearance or convenience only.                                                                             |

#### 7. Exit criteria

Acceptance testing is complete when all of the following hold:

- every Critical test has passed;

- at least 95% of all tests in Section 9 have passed;

- no Severity 1 or Severity 2 defect is open.

#### 8. Component codes

MIG load of PlantFile content. META site columns, record class and retention label mapping. PERM groups and permissions. WF workflows. RET retention, holds and disposition. SRCH search. CAP scanning and capture. AUD audit. OPS hosting, backup, clients.

#### 9. Test register

Rank: C Critical, M Major, D Desirable. Hours are tester hours for one run, including set-up and write-up.

| **Test** | **Rank** | **Component** | **Requirement**                                                                                                                                                                        | **Method**                                                                                                                                                       | **Acceptance criterion**                                                                | **Hours** |
|----------|----------|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|-----------|
| MIG-01   | C        | MIG           | Every record and revision held in PlantFile is carried into RDMS.                                                                                                                      | Compare PlantFile export with RDMS export.                                                                                                                       | Each PlantFile record number is present in RDMS once.                                   | 3         |
| MIG-02   | C        | MIG           | Migrated files are true copies of the PlantFile originals.                                                                                                                             | Compare SHA-256 values in the two exports.                                                                                                                       | Values match. Scanned PDFs to which an OCR text layer is added on loading are excepted. | 5         |
| MIG-03   | C        | MIG           | ITAR-controlled records are held only in the ITAR libraries.                                                                                                                           | Compare export classification with library for all records.                                                                                                      | Every ITAR-controlled record is in an -ITAR library (Section 4).                        | 3         |
| MIG-04   | M        | MIG           | Migrated files open in the RDMS viewer or native application.                                                                                                                          | Open 50 files covering all formats and libraries.                                                                                                                | All 50 open and display complete.                                                       | 3         |
| MIG-05   | M        | MIG, CAP      | Scanned records are legible.                                                                                                                                                           | Inspect a sample of scanned records on screen at 100%. ANSI/ASQ Z1.4, single sampling, normal inspection, General Level II, AQL 0.65; lot = all scanned records. | Lot accepted under the sampling plan.                                                   | 6         |
| MIG-06   | M        | MIG           | A delta load adds new and changed PlantFile records only.                                                                                                                              | Change 10 and add 10 records in PlantFile, then run the delta load.                                                                                              | 20 items updated or added; nothing else changes.                                        | 3         |
| META-01  | C        | META          | Every migrated record carries the retention label for its record class.                                                                                                                | Compare record class with label for all records.                                                                                                                 | Label agrees with the retention schedule for every record.                              | 2         |
| META-02  | M        | META          | The revision level of each document is carried over.                                                                                                                                   | Compare revision in the two exports.                                                                                                                             | Revision in RDMS equals revision in PlantFile for every record.                         | 2         |
| META-03  | C        | META          | Trigger and approval dates are carried over and used correctly by RDMS.                                                                                                                | Compare dates in the two exports; confirm the date RDMS acts on.                                                                                                 | Dates agree for every record.                                                           | 2         |
| META-04  | M        | META          | Part, job and heat lot numbers are carried over exactly.                                                                                                                               | Compare the three fields for all records.                                                                                                                        | No differences, including leading characters and dashes.                                | 2         |
| META-05  | M        | META          | Required fields cannot be left empty when a document is filed.                                                                                                                         | File five documents, each with one required field blank.                                                                                                         | RDMS refuses check-in and names the field, five of five.                                | 1         |
| SEC-01   | C        | PERM          | Each role sees and edits only the libraries in the role matrix.                                                                                                                        | Sign in as each of four roles; attempt view and edit in all ten libraries.                                                                                       | All 80 results agree with the role matrix.                                              | 4         |
| SEC-02   | C        | PERM          | Shop-floor users cannot reach HR-restricted records.                                                                                                                                   | Attempt to reach HR-RESTR and three training records by navigation, direct link and search.                                                                      | No access by any route.                                                                 | 2         |
| SEC-03   | C        | PERM          | The ITAR libraries are open to U.S. persons with a need to know, and to a foreign person only where Export Compliance holds a current authorization. Those entitled can do their work. | Compare who can open the ITAR libraries with the personnel list.                                                                                                 | Everyone entitled has access and nobody else does.                                      | 3         |
| SEC-04   | C        | PERM          | Records cannot be shared outside YMH.                                                                                                                                                  | Attempt to share a file and a folder with an outside address.                                                                                                    | Both refused.                                                                           | 1         |
| SEC-05   | M        | PERM          | A disabled account cannot open RDMS.                                                                                                                                                   | Disable a test account; attempt sign-in and a saved link.                                                                                                        | Both refused.                                                                           | 1         |
| SEC-06   | M        | PERM          | A change of group membership takes effect within 60 minutes.                                                                                                                           | Add then remove a test account; time both.                                                                                                                       | Both effective within 60 minutes.                                                       | 1         |
| WF-01    | C        | WF            | A new or revised document is released only after Document Control and Quality approval, in that order.                                                                                 | Route three documents from draft to release.                                                                                                                     | Three of three follow the route; release only after both approvals.                     | 3         |
| WF-02    | C        | WF            | An author cannot approve his or her own document.                                                                                                                                      | Submit as author; attempt approval with the same account.                                                                                                        | Approval refused.                                                                       | 2         |
| WF-03    | M        | WF            | A rejected document returns to its author with the reviewer's comments.                                                                                                                | Reject one document at each approval step.                                                                                                                       | Returned with comments, two of two.                                                     | 1         |
| WF-04    | C        | WF            | Release of a new revision withdraws the old one from shop-floor view.                                                                                                                  | Release Rev B over Rev A; view as shop-floor user.                                                                                                               | Only Rev B visible; Rev A kept as superseded.                                           | 2         |
| WF-05    | M        | WF            | Engineering changes are approved by Quality and Engineering in parallel.                                                                                                               | Route one engineering change.                                                                                                                                    | Released only when both have approved.                                                  | 2         |
| WF-06    | M        | WF            | An approval outstanding for three working days is escalated to the supervisor.                                                                                                         | Leave an approval unanswered until the timer expires.                                                                                                            | Supervisor notified.                                                                    | 1         |
| WF-07    | M        | WF            | A document released with a future effective date stays hidden until that date.                                                                                                         | Release with next-day effective date; view both days.                                                                                                            | Hidden on day one, visible on day two.                                                  | 2         |
| RET-01   | C        | RET           | New records are labeled automatically by record class.                                                                                                                                 | File one record in each of nine classes.                                                                                                                         | Correct label within 24 hours, nine of nine.                                            | 2         |
| RET-02   | C        | RET           | A declared record is locked against change and deletion.                                                                                                                               | Attempt to edit and delete a declared record.                                                                                                                    | Both refused.                                                                           | 2         |
| RET-03   | C        | RET           | Records under an active legal hold are never proposed for destruction.                                                                                                                 | Run the disposition simulation; compare with the hold register.                                                                                                  | No held record on the list.                                                             | 3         |
| RET-04   | C        | RET           | RDMS proposes for destruction exactly those records whose retention has run out.                                                                                                       | Run the disposition simulation as of October 1, 2026; compare with the retention schedule.                                                                       | List agrees with the schedule.                                                          | 5         |

… (the rest is in the original file)

## 02\_UAT\_Cycle1\_execution\_log.xlsx

[Open the file](inputs/02_UAT_Cycle1_execution_log.xlsx) · Excel workbook, 24 KB

**Sheet: Runs**

| RDMS User Acceptance Test, Cycle 1: execution log |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow Mill Hydraulics, Inc. / Larkfield Content Systems, LLC. Cycle 1: August 24 to September 4, 2026. Test detail in UAT Plan RM-UAT-01 Rev 2. |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Test | Requirement | Date | Start (ET) | End (ET) | Tester | RDMS ver. | Object(s) used | Actual result | Evidence | Result | Defect |
| R-001 | MIG-01 | Every record and revision held in PlantFile is carried into RDMS. | 2026-08-24 | 9:10 | 10:00 | O. Hart | 1.4 | Full export | PlantFile 4,377 records; RDMS 4,377 items. Totals agree. | Reconciliation report LCS-REC-01 | Pass |   |
| R-002 | MIG-02 | Migrated files are true copies of the PlantFile originals. | 2026-08-24 | 10:20 | 12:40 | O. Hart | 1.4 | Full export | 2,368 of 4,377 values differ. Larkfield explains that SharePoint writes library properties into files as they are loaded and that OCR changes scanned PDFs. Expected behavior; no loss of content. | Reconciliation report LCS-REC-02 | Pass with deviation | D-02 |
| R-003 | OPS-02 | Files up to 250 MB can be filed. | 2026-08-25 | 9:00 | 9:25 | O. Hart | 1.4 | UAT-OPS-02.stp | 250 MB STEP model uploaded in 6 min 10 s; opened in viewer. | Audit log | Pass |   |
| R-004 | OPS-04 | RDMS displays correctly on the shop kiosks. | 2026-08-25 | 10:00 | 10:40 | D. Cunningham | 1.4 | Home, ENG-GEN, MFG-GEN, QA-GEN, CAL, Search | All six page types usable on kiosk 3. | Audit log | Pass |   |
| R-005 | SEC-01 | Each role sees and edits only the libraries in the role matrix. | 2026-08-25 | 13:00 | 16:10 | K. Wang | 1.4 | Role matrix, 4 roles x 10 libraries | 80 of 80 results agree with the matrix. | Audit log | Pass |   |
| R-006 | META-05 | Required fields cannot be left empty when a document is filed. | 2026-08-26 | 9:30 | 10:05 | D. Cunningham | 1.4 | UAT-META-05-1 to -5 | Check-in refused five of five; field named each time. | Audit log | Pass |   |
| R-007 | MIG-04 | Migrated files open in the RDMS viewer or native application. | 2026-08-26 | 13:00 | 15:20 | A. Carr | 1.4 | 50 files listed on sheet MIG-04 | 50 of 50 opened and displayed complete. | Audit log; sheet MIG-04 | Pass |   |
| R-008 | SEC-03 | The ITAR libraries are open to U.S. persons with a need to know, and to a foreign person only where Export Compliance holds a current authorization. Those entitled can do their work. | 2026-08-27 | 9:00 | 10:30 | O. Hart | 1.4 | YMH-ITAR-Readers | 65 direct members. Seven are not U.S. citizens: e1039, e1146, e1150, e1153, e1159, e1270, e1293. | Group membership report | Fail | D-03 |
| R-009 | RET-01 | New records are labeled automatically by record class. | 2026-08-27 | 13:30 | 14:20 | D. Cunningham | 1.4 | UAT-RET-01-1 to -9 | Nine filed; labels checked next morning; nine of nine correct. | Audit log | Pass |   |
| R-010 | CAP-01 | Barcode cover sheets index shop travelers on scanning. | 2026-08-28 | 8:30 | 9:40 | D. Cunningham | 1.4 | UAT-CAP-01-01 to -20 | 16 of 20 indexed; four barcodes misread. | Audit log | Fail | D-07 |
| R-011 | OPS-01 | A lost record can be restored from backup with its metadata within eight business hours. | 2026-08-28 | 10:00 | 10:20 | O. Hart | 1.4 | UAT-OPS-01.docx | Deleted from QA-GEN at 10:06; restored from the site recycle bin at 10:10 with all metadata. Restore time four minutes. | Audit log | Pass |   |
| R-012 | SRCH-01 | A document is found by its number, part number or job number. | 2026-08-28 | 13:00 | 14:10 | K. Wang | 1.4 | 40 known-item searches | Part number searches return nothing (12 of 40). | Audit log | Fail | D-06 |
| R-013 | CAP-01 | Barcode cover sheets index shop travelers on scanning. | 2026-08-31 | 8:40 | 9:50 | D. Cunningham | 1.4 | UAT-CAP-01-21 to -40 | Profile corrected in 1.4.1. 20 of 20 indexed to the right job. | Audit log | Pass | D-07 |
| R-014 | CAP-02 | Blank pages are dropped on scanning. | 2026-08-31 | 10:00 | 10:20 | D. Cunningham | 1.4 | UAT-CAP-02.pdf | 30-page packet; six blanks dropped, 24 pages kept. | Audit log | Pass |   |
| R-015 | CAP-03 | The shop copiers scan directly to a library. | 2026-08-31 | 10:30 | 11:10 | D. Cunningham | 1.4 | UAT-CAP-03-1 to -3 | Copiers 1, 2 and 4: three of three arrived. | Audit log | Pass |   |
| R-016 | CAP-04 | E-mail can be filed from Outlook with its attachments. | 2026-08-31 | 13:00 | 13:30 | K. Wang | 1.4 | UAT-CAP-04-1 to -3 (.msg) | Three filed; messages and attachments open. | Audit log | Pass |   |
| R-017 | SRCH-05 | Search results appear within five seconds. | 2026-08-31 | 14:00 | 14:40 | K. Wang | 1.4 | 20 timed searches | 20 of 20 within five seconds; slowest 3.1 s. | Audit log | Pass |   |
| R-018 | SRCH-01 | A document is found by its number, part number or job number. | 2026-09-01 | 9:00 | 9:55 | K. Wang | 1.4 | 40 known-item searches | Repeat after 1.4.1. 40 of 40 on first page. | Audit log | Pass | D-06 |
| R-019 | SRCH-02 | The text of scanned records can be searched. | 2026-09-01 | 10:15 | 12:00 | K. Wang | 1.4 | 40 phrases listed on sheet SRCH-02 | 31 of 40 found. | Audit log; sheet SRCH-02 | Fail | D-01 |
| R-020 | MIG-03 | ITAR-controlled records are held only in the ITAR libraries. | 2026-09-01 | 13:00 | 13:50 | O. Hart | 1.4 | Full export | Every record classed ITAR is in an -ITAR library. | Reconciliation report LCS-REC-03 | Pass |   |
| R-021 | META-01 | Every migrated record carries the retention label for its record class. | 2026-09-01 | 14:00 | 14:40 | D. Cunningham | 1.4 | Labeled items | All labels present agree with the record class. | Reconciliation report LCS-REC-04 | Pass |   |
| R-022 | MIG-05 | Scanned records are legible. | 2026-09-02 | 9:00 | 11:30 | D. Cunningham | 1.4 | 80 scanned records listed on sheet MIG-05 | 77 of 80 legible (96.3%). | Sheet MIG-05 | Pass |   |
| R-023 | WF-01 | A new or revised document is released only after Document Control and Quality approval, in that order. | 2026-09-02 | 12:10 | 13:05 | D. Cunningham | 1.4 | UAT-WF-01-A, -B, -C | Three of three routed Document Control, then Quality; released after both. | Audit log | Pass |   |
| R-024 | SEC-06 | A change of group membership takes effect within 60 minutes. | 2026-09-02 | 15:10 | 16:20 | O. Hart | 1.4 | uat.qa01 / UAT-Engineering | Added 15:14, effective 15:31. Removed 15:40, effective 16:12. | Audit log | Pass |   |
| R-025 | SEC-02 | Shop-floor users cannot reach HR-restricted records. | 2026-09-02 | 16:30 | 17:10 | O. Hart | 1.4 | HR-RESTR; TRN-4003, TRN-4018, TRN-4066 | Neither the library nor the three records appear from the shop-floor page. | Audit log | Pass |   |
| R-026 | SRCH-04 | Search shows the current revision unless superseded revisions are asked for. | 2026-09-03 | 8:20 | 8:50 | K. Wang | 1.4 | Ten multi-revision documents | Current revision only, ten of ten. | Audit log | Pass |   |
| R-027 | SEC-03 | The ITAR libraries are open to U.S. persons with a need to know, and to a foreign person only where Export Compliance holds a current authorization. Those entitled can do their work. | 2026-09-03 | 8:30 | 9:10 | O. Hart | 1.4 | YMH-ITAR-Readers | Repeat after 1.4.2. 58 direct members, all U.S. citizens. | Group membership report | Pass | D-03 |
| R-028 | META-02 | The revision level of each document is carried over. | 2026-09-03 | 9:00 | 9:45 | D. Cunningham | 1.4 | Full export | Revision blank on 250 items where PlantFile shows "-". All other revisions agree. Display only. | Reconciliation report LCS-REC-05 | Pass with deviation | D-04 |
| R-029 | SEC-04 | Records cannot be shared outside YMH. | 2026-09-03 | 9:20 | 9:40 | O. Hart | 1.4 | UAT-SEC-04.docx; folder UAT-SEC-04 | Outside address refused for file and folder. | Audit log | Pass |   |
| R-030 | SEC-05 | A disabled account cannot open RDMS. | 2026-09-03 | 9:50 | 10:20 | O. Hart | 1.4 | uat.temp01 | Sign-in refused; saved link refused. | Audit log | Pass |   |
| R-031 | META-04 | Part, job and heat lot numbers are carried over exactly. | 2026-09-03 | 10:00 | 10:30 | D. Cunningham | 1.4 | Full export | No differences in part, job or heat lot. | Reconciliation report LCS-REC-06 | Pass |   |
| R-032 | SRCH-03 | Search never shows a user a record the user may not open. | 2026-09-03 | 10:30 | 11:00 | O. Hart | 1.4 | Ten titles, ENG-ITAR and HR-RESTR | Ten searches from the shop-floor page; none of the ten titles returned. | Audit log | Pass |   |
| R-033 | AUD-01 | Views, downloads, edits and deletions are logged with user and time. | 2026-09-03 | 11:00 | 11:50 | K. Wang | 1.4 | UAT-AUD-01.docx | View, download, edit and deletion all found, with account and time. | Audit log | Pass |   |
| R-034 | WF-02 | An author cannot approve his or her own document. | 2026-09-03 | 13:00 | 13:25 | A. Carr | 1.4 | UAT-WF-02.docx | Submitted as author. Approve button grayed out for the same account. | Audit log | Pass |   |
| R-035 | WF-03 | A rejected document returns to its author with the reviewer's comments. | 2026-09-03 | 13:30 | 14:05 | A. Carr | 1.4 | UAT-WF-03-A, -B | Rejected at each step; both returned with comments. | Audit log | Pass |   |
| R-036 | WF-04 | Release of a new revision withdraws the old one from shop-floor view. | 2026-09-03 | 14:10 | 14:50 | D. Cunningham | 1.4 | UAT-WF-04 Rev A, Rev B | After release only Rev B is listed for the shop-floor user; Rev A kept as superseded. | Audit log | Pass |   |
| R-037 | WF-05 | Engineering changes are approved by Quality and Engineering in parallel. | 2026-09-03 | 15:00 | 15:30 | A. Carr | 1.4 | UAT-WF-05 (copy of ECN-2291) | Quality and Engineering notified together; released when both had approved. | Audit log | Pass |   |
| R-038 | RET-02 | A declared record is locked against change and deletion. | 2026-09-03 | 15:40 | 16:00 | D. Cunningham | 1.4 | PF-101459 (FIR-18788) | Opened as uat.shop01. Edit and Delete are not offered. | Audit log | Pass |   |
| R-039 | RET-07 | A retention label cannot be removed or changed by a contributor. | 2026-09-03 | 16:05 | 16:25 | D. Cunningham | 1.4 | PF-100380 (COC-18197) | As uat.qa01: change of label and removal both refused with message. | Audit log | Pass |   |
| R-040 | ESG-01 | A digitally signed PDF keeps a valid signature after filing. | 2026-09-03 | 16:30 | 16:45 | K. Wang | 1.4 | UAT-ESG-01.pdf | Signed certificate uploaded to QA-GEN. Acrobat: signature valid, document not modified since signing. | Audit log; Acrobat | Pass |   |
| R-041 | ESG-02 | Printed controlled copies show approver, date and meaning of approval. | 2026-09-03 | 16:50 | 17:05 | K. Wang | 1.4 | UAT-WF-04 Rev B | Approver, date and "Approved for release" printed in footer. | Print-out | Pass |   |
| R-042 | META-03 | Trigger and approval dates are carried over and used correctly by RDMS. | 2026-09-04 | 8:30 | 9:20 | D. Cunningham | 1.4 | Full export | Trigger dates agree for every record. Approval times agree after conversion from UTC. | Reconciliation report LCS-REC-07 | Pass |   |
| R-043 | RET-03 | Records under an active legal hold are never proposed for destruction. | 2026-09-04 | 9:30 | 10:00 | O. Hart | 1.4 | PF-100818 (TRV-18447) | Expired record on hold does not appear on the simulation list. | Simulation; PF-100818 | Pass |   |
| R-044 | RET-04 | RDMS proposes for destruction exactly those records whose retention has run out. | 2026-09-04 | 10:00 | 11:20 | O. Hart | 1.4 | 25 items listed on sheet RET-04 | Simulation lists 1,306 items. 25 checked against the retention schedule; 25 correct. | Simulation; sheet RET-04 | Pass |   |
| R-045 | RET-05 | Nothing is destroyed without a named reviewer's approval. | 2026-09-04 | 11:30 | 12:10 | D. Cunningham | 1.4 | UAT-RET-05-1 to -5 | Three approved and destroyed, two refused and kept. Reviewer named on each. | Audit log | Pass |   |
| R-046 | WF-06 | An approval outstanding for three working days is escalated to the supervisor. | 2026-09-04 | 13:00 | 13:40 | A. Carr | 1.4 | UAT-WF-06.docx | Timer set to 5 minutes for the test. Supervisor notified at 13:09. Timer reset to three working days. | Audit log | Pass |   |
| R-047 | AUD-02 | The audit trail identifies the individual who approved each release. | 2026-09-04 | 13:50 | 14:20 | K. Wang | 1.4 | UAT-AUD-02.docx | Approved by Document Control and Quality. Audit entries present for both approvals. | Audit log | Pass |   |
| R-048 | AUD-03 | Audit entries can be retrieved for at least three years (customer clause Q-14). | 2026-09-04 | 14:30 | 14:45 | O. Hart | 1.4 | Compliance portal | Microsoft Purview Audit (Standard) is on. Entry of August 24 retrieved in four seconds. | Screen capture AUD-03-1 | Pass |   |
| R-049 | RPT-01 | The monthly filing report can be run by Document Control. | 2026-09-04 | 15:00 | 15:20 | D. Cunningham | 1.4 | August filing report | Report run; totals by library agree. | Audit log | Pass |   |
|   | MIG-06 | A delta load adds new and changed PlantFile records only. |   |   |   |   |   |   | PlantFile delta connector not available during Cycle 1. |   | Blocked |   |
|   | WF-07 | A document released with a future effective date stays hidden until that date. |   |   |   |   |   |   | Not reached. |   | Not run |   |
|   | RET-06 | A destruction record is kept for each destroyed item. |   |   |   |   |   |   | Needs a live disposition batch. |   | Blocked |   |
|   | SRCH-06 | A user can save a search and receive alerts. |   |   |   |   |   |   | Not reached. |   | Not run |   |
|   | OPS-03 | The shop floor can read current documents during an internet outage. |   |   |   |   |   |   | Offline library sync not configured on kiosk. |   | Blocked |   |

**Sheet: Defects**

| Defect | Raised | Test | Description | Severity | Status | Resolution / disposition |
|---|---|---|---|---|---|---|
| D-01 | 2026-09-01 | SRCH-02 | Nine of 40 phrases not found in scanned records. | 2 | Open | Larkfield to review OCR engine settings. Proposed for punch list. |
| D-02 | 2026-08-24 | MIG-02 | SHA-256 differs on 2,368 items. | 4 | Closed | Platform behavior. No action. |
| D-03 | 2026-08-27 | SEC-03 | Seven readers of the ITAR libraries are not U.S. citizens. | 1 | Closed | ITAR reader group limited to U.S. citizens in 1.4.2. Repeat run passed. |
| D-04 | 2026-09-03 | META-02 | Revision blank on 250 items where PlantFile shows "-". | 4 | Deferred | Cosmetic. Punch list. |
| D-05 | 2026-09-03 | WF-03 | Rejection e-mail carries the old YMH logo. | 4 | Deferred | Punch list. |
| D-06 | 2026-08-28 | SRCH-01 | Part number not searchable. | 2 | Closed | Search mapping added in 1.4.1. Repeat run passed. |
| D-07 | 2026-08-28 | CAP-01 | Four of 20 barcodes misread. | 2 | Closed | Scan profile corrected in 1.4.1. Repeat run passed. |

**Sheet: MIG-04**

| No. | RecordNo | FileName | Library | Opens |
|---|---|---|---|---|
| 1 | PF-101302 | TRV-18716\_YM-2904-16.pdf | MFG-GEN | Y |
| 2 | PF-101493 | YM-5328-04\_MDL\_0.375IN ELBOW FITTING 90 DEG\_rev0.stp | ENG-GEN | Y |
| 3 | PF-104096 | CAL-GA-194-202505.xlsx | CAL | Y |
| 4 | PF-103760 | MTR-K11142\_mill\_cert.tif | QA-GEN | Y |
| 5 | PF-103121 | FAI-19685\_YM-5344-02.xlsx | QA-ITAR | Y |
| 6 | PF-100599 | YM-7022-04\_DWG\_0.500IN SERVO PORT ADAPTER\_rev0.dwg | ENG-GEN | Y |
| 7 | PF-103388 | TRV-19814\_YM-3867-06.pdf | MFG-GEN | Y |
| 8 | PF-103873 | MTR-H30190\_mill\_cert.tif | QA-GEN | Y |
| 9 | PF-101878 | YM-1809-02\_MDL\_1.000IN SERVO PORT ADAPTER\_revB.stp | ENG-GEN | Y |
| 10 | PF-102716 | YM-2627-02\_DWG\_0.750IN MANIFOLD BLOCK\_revA.dwg | ENG-ITAR | Y |
| 11 | PF-101310 | YM-5587-12\_DWG\_1.000IN BANJO FITTING\_revA.dwg | ENG-GEN | Y |
| 12 | PF-100644 | YM-3867-02\_DWG\_0.500IN QUICK DISCONNECT HALF\_revA.dwg | ENG-GEN | Y |
| 13 | PF-102086 | YM-3466-16\_MDL\_0.750IN RESTRICTOR BODY\_revA.stp | ENG-GEN | Y |
| 14 | PF-101529 | MTR-H33017\_mill\_cert.tif | QA-GEN | Y |
| 15 | PF-100084 | TRN-4036\_ISO\_orientation.docx | HR-RESTR | Y |
| 16 | PF-103246 | YM-7460-12\_MDL\_0.250IN TUBE ASSY HYD RETURN\_revA.stp | ENG-GEN | Y |
| 17 | PF-100436 | PO-61749.docx | PUR | Y |
| 18 | PF-102482 | COC-19371.pdf | QA-GEN | Y |
| 19 | PF-101276 | YM-5112-10\_DWG\_0.500IN TEE FITTING\_revD.pdf | ENG-GEN | Y |
| 20 | PF-101227 | COC-18675.pdf | QA-GEN | Y |
| 21 | PF-101321 | CAL-GA-373-201701.xlsx | CAL | Y |
| 22 | PF-102044 | PO-64557.docx | PUR | Y |
| 23 | PF-100710 | CAL-GA-372-201505.xlsx | CAL | Y |
| 24 | PF-100486 | YM-3324-08\_DWG\_1.000IN BOSS PLUG\_revA.dwg | ENG-GEN | Y |
| 25 | PF-100028 | TRN-4010\_ISO\_orientation.pptx | HR-RESTR | Y |
| 26 | PF-100428 | TRN-4143\_ISO\_orientation.pptx | HR-RESTR | Y |
| 27 | PF-101899 | PO-64254.docx | PUR | Y |
| 28 | PF-102826 | FIR-19522\_YM-2210-04.xlsx | QA-GEN | Y |
| 29 | PF-102238 | YM-2069-10\_DWG\_1.000IN CLAMP BLOCK\_rev0.dwg | ENG-GEN | Y |
| 30 | PF-101163 | YM-5595-08\_MDL\_0.250IN TUBE ASSY FUEL DRAIN\_rev0.stp | ENG-ITAR | Y |
| 31 | PF-102253 | TRV-19240\_YM-3111-08.pdf | MFG-ITAR | Y |
| 32 | PF-100112 | FIR-18048\_YM-4471-08.pdf | QA-GEN | Y |
| 33 | PF-102120 | YM-3288-16\_MDL\_0.375IN BANJO FITTING\_revB.stp | ENG-GEN | Y |
| 34 | PF-103945 | FIR-20174\_YM-2210-04.xlsx | QA-GEN | Y |
| 35 | PF-101835 | PO-64110.pdf | PUR | Y |
| 36 | PF-100799 | TRN-4078\_ISO\_orientation.pptx | HR-RESTR | Y |
| 37 | PF-100977 | CAL-GA-425-201603.xlsx | CAL | Y |
| 38 | PF-104281 | PO-68409.pdf | PUR | Y |
| 39 | PF-101127 | PO-62964.docx | PUR | Y |
| 40 | PF-103105 | PO-66258.docx | PUR | Y |
| 41 | PF-103448 | MTL-B63035\_lab\_analysis.pdf | QA-GEN | Y |
| 42 | PF-102699 | YM-3288-10\_DWG\_0.750IN BANJO FITTING\_rev0.dwg | ENG-GEN | Y |
| 43 | PF-100658 | FIR-18369\_YM-4471-08.pdf | QA-GEN | Y |
| 44 | PF-100960 | MTR-H59070\_mill\_cert.tif | QA-GEN | Y |
| 45 | PF-102454 | TRV-19353\_YM-3867-06.pdf | MFG-GEN | Y |
| 46 | PF-102559 | FIR-19415\_YM-3288-10.xlsx | QA-GEN | Y |
| 47 | PF-102270 | FIR-19256\_YM-5587-16.pdf | QA-GEN | Y |
| 48 | PF-103588 | FAI-19912\_YM-6583-04.xlsx | QA-GEN | Y |
| 49 | PF-103193 | MTR-B16002\_mill\_cert.tif | QA-GEN | Y |
| 50 | PF-100265 | NCR-18130\_YM-4471-08.docx | QA-GEN | Y |

**Sheet: MIG-05**

| No. | RecordNo | FileName | Library | Legible | Note |
|---|---|---|---|---|---|
| 1 | PF-100437 | PO-61932.docx | PUR | Y |   |
| 2 | PF-101863 | TRV-19029\_YM-4471-16.pdf | MFG-ITAR | Y |   |
| 3 | PF-100007 | YM-1746-04\_SPC\_0.375IN MANIFOLD BLOCK\_rev0.pdf | ENG-ITAR | Y |   |
| 4 | PF-102477 | FIR-19369\_YM-2627-02.pdf | QA-ITAR | Y |   |
| 5 | PF-104010 | TRV-20231\_YM-3030-02.pdf | MFG-GEN | Y |   |
| 6 | PF-101289 | TRV-18706\_YM-7460-06.pdf | MFG-GEN | Y |   |
| 7 | PF-103930 | FIR-20162\_YM-5328-08.pdf | QA-GEN | Y |   |
| 8 | PF-101535 | COC-18844.pdf | QA-GEN | N | Skewed, right margin lost |
| 9 | PF-101201 | COC-18657.pdf | QA-ITAR | Y |   |
| 10 | PF-101616 | COC-18907.pdf | QA-GEN | Y |   |
| 11 | PF-101779 | COC-18980.pdf | QA-GEN | Y |   |
| 12 | PF-100806 | PO-62454.docx | PUR | Y |   |
| 13 | PF-104294 | TRV-20438\_YM-3111-08.pdf | MFG-ITAR | Y |   |
| 14 | PF-102046 | MTR-H25378\_mill\_cert.pdf | QA-GEN | Y |   |
| 15 | PF-101632 | TRV-18917\_YM-4370-10.pdf | MFG-GEN | Y |   |
| 16 | PF-100808 | PO-62352.pdf | PUR | Y |   |
| 17 | PF-104290 | TRV-20430\_YM-7460-12.pdf | MFG-GEN | Y |   |
| 18 | PF-101135 | PO-63060.pdf | PUR | Y |   |
| 19 | PF-100142 | PO-61377.pdf | PUR | Y |   |
| 20 | PF-101828 | TRN-4111\_Export\_awareness.pdf | HR-RESTR | Y |   |
| 21 | PF-101702 | MTR-A19680\_mill\_cert.pdf | QA-GEN | Y |   |
| 22 | PF-102344 | FIR-19292\_YM-4471-04.pdf | QA-GEN | Y |   |
| 23 | PF-101096 | TRV-18592\_YM-2393-04.pdf | MFG-GEN | Y |   |
| 24 | PF-101652 | TRV-18929\_YM-3291-06.pdf | MFG-ITAR | Y |   |
| 25 | PF-100823 | FIR-18448\_YM-6658-02.pdf | QA-GEN | Y |   |
| 26 | PF-101982 | TRV-19081\_YM-4471-12.pdf | MFG-ITAR | Y |   |
| 27 | PF-101758 | TRV-18974\_YM-1746-04.pdf | MFG-ITAR | Y |   |
| 28 | PF-100056 | PO-61149.docx | PUR | Y |   |
| 29 | PF-101151 | FIR-18633\_YM-3288-06.pdf | QA-GEN | Y |   |
| 30 | PF-100722 | PO-62208.pdf | PUR | Y |   |
| 31 | PF-100908 | FIR-18506\_YM-4471-04.pdf | QA-GEN | Y |   |
| 32 | PF-100847 | COC-18459.pdf | QA-ITAR | Y |   |
| 33 | PF-101338 | FIR-18729\_YM-3466-06.pdf | QA-GEN | Y |   |
| 34 | PF-100684 | PO-62181.docx | PUR | Y |   |
| 35 | PF-103262 | TRV-19765\_YM-4471-04.pdf | MFG-GEN | Y |   |
| 36 | PF-101134 | FIR-18632\_YM-3172-12.pdf | QA-GEN | Y |   |
| 37 | PF-103714 | MTL-C21504\_lab\_analysis.pdf | QA-GEN | Y |   |
| 38 | PF-104328 | TRV-20453\_YM-3867-02.pdf | MFG-GEN | Y |   |
| 39 | PF-100942 | MTR-B15909\_mill\_cert.pdf | QA-GEN | Y |   |
| 40 | PF-101730 | TRV-18951\_YM-5587-16.pdf | MFG-GEN | Y |   |
| 41 | PF-100934 | PO-62622.pdf | PUR | Y |   |
| 42 | PF-102137 | TRV-19178\_YM-3288-16.pdf | MFG-GEN | Y |   |
| 43 | PF-103400 | MTR-K11552\_mill\_cert.pdf | QA-GEN | Y |   |
| 44 | PF-100064 | TRN-4019\_Torque\_cert.pdf | HR-RESTR | Y |   |
| 45 | PF-102003 | TRN-4053\_Deburr\_cert.pdf | HR-RESTR | Y |   |
| 46 | PF-102101 | FIR-19152\_YM-1783-10.pdf | QA-GEN | Y |   |
| 47 | PF-102117 | FIR-19160\_YM-4471-12.pdf | QA-ITAR | Y |   |
| 48 | PF-104087 | TRV-20268\_YM-4471-04.pdf | MFG-GEN | N | Faint, heat no. unreadable |
| 49 | PF-103956 | TRV-20191\_YM-3466-16.pdf | MFG-GEN | Y |   |
| 50 | PF-100386 | TRN-4048\_Deburr\_cert.pdf | HR-RESTR | Y |   |
| 51 | PF-100417 | YM-6704-16\_DWG\_1.000IN SWIVEL FITTING\_revB.pdf | ENG-GEN | Y |   |
| 52 | PF-101108 | FIR-18611\_YM-3466-16.pdf | QA-GEN | Y |   |
| 53 | PF-100394 | YM-3288-16\_SPC\_0.375IN BANJO FITTING\_rev0.pdf | ENG-GEN | Y |   |
| 54 | PF-102299 | FIR-19271\_YM-6583-04.pdf | QA-GEN | Y |   |
| 55 | PF-101259 | FIR-18688\_YM-7460-12.pdf | QA-GEN | Y |   |
| 56 | PF-103882 | TRV-20119\_YM-2681-06.pdf | MFG-ITAR | Y |   |
| 57 | PF-103995 | FIR-20228\_YM-5639-08.pdf | QA-GEN | Y |   |
| 58 | PF-100545 | FIR-18298\_YM-2904-10.pdf | QA-GEN | Y |   |
| 59 | PF-100744 | MTR-K43447\_mill\_cert.tif | QA-GEN | Y |   |

… (21 more rows in the original file)

**Sheet: SRCH-02**

| No. | RecordNo | FileName | Library | Result |
|---|---|---|---|---|
| 1 | PF-102047 | MTR-B33486\_mill\_cert.pdf | QA-GEN | Found |
| 2 | PF-102218 | FIR-19226\_YM-2210-04.pdf | QA-GEN | Found |
| 3 | PF-103717 | MTR-H48298\_mill\_cert.pdf | QA-GEN | Not found |
| 4 | PF-103342 | MTR-K42794\_mill\_cert.pdf | QA-GEN | Not found |
| 5 | PF-101619 | COC-18895.pdf | QA-GEN | Found |
| 6 | PF-101892 | MTR-C61215\_mill\_cert.pdf | QA-GEN | Found |
| 7 | PF-100195 | PO-61437.pdf | PUR | Found |
| 8 | PF-104082 | FIR-20268\_YM-4471-04.pdf | QA-GEN | Not found |
| 9 | PF-103404 | MTR-A11559\_mill\_cert.pdf | QA-GEN | Not found |
| 10 | PF-104365 | FIR-20492\_YM-3867-02.pdf | QA-GEN | Not found |
| 11 | PF-101816 | FIR-19011\_YM-7460-06.pdf | QA-GEN | Found |
| 12 | PF-100281 | MTR-H86634\_mill\_cert.pdf | QA-GEN | Found |
| 13 | PF-103050 | TRV-19640\_YM-5587-12.pdf | MFG-GEN | Not found |
| 14 | PF-102272 | TRV-19248\_YM-7051-06.pdf | MFG-GEN | Found |
| 15 | PF-100545 | FIR-18298\_YM-2904-10.pdf | QA-GEN | Found |
| 16 | PF-103921 | MTR-A63186\_mill\_cert.pdf | QA-GEN | Not found |
| 17 | PF-100150 | TRV-18065\_YM-2393-08.pdf | MFG-GEN | Found |
| 18 | PF-100884 | FIR-18490\_YM-3288-16.pdf | QA-GEN | Found |
| 19 | PF-102286 | FIR-19260\_YM-6704-06.pdf | QA-GEN | Found |
| 20 | PF-101413 | COC-18770.pdf | QA-GEN | Found |
| 21 | PF-103007 | TRV-19615\_YM-4483-06.pdf | MFG-GEN | Found |
| 22 | PF-102189 | FIR-19206\_YM-4471-04.pdf | QA-GEN | Found |
| 23 | PF-101427 | MTR-C81085\_mill\_cert.pdf | QA-GEN | Found |
| 24 | PF-103359 | MTR-C16932\_mill\_cert.pdf | QA-GEN | Found |
| 25 | PF-101396 | TRV-18764\_YM-5732-06.pdf | MFG-GEN | Found |
| 26 | PF-101543 | FIR-18853\_YM-7976-16.pdf | QA-GEN | Found |
| 27 | PF-101526 | COC-18835.pdf | QA-GEN | Found |
| 28 | PF-104331 | TRV-20460\_YM-4483-06.pdf | MFG-GEN | Not found |
| 29 | PF-103108 | TRV-19677\_YM-4471-08.pdf | MFG-GEN | Not found |
| 30 | PF-100713 | TRV-18396\_YM-7460-12.pdf | MFG-GEN | Found |
| 31 | PF-102968 | MTR-H24336\_mill\_cert.pdf | QA-GEN | Found |
| 32 | PF-100067 | TRV-18022\_YM-4471-08.pdf | MFG-GEN | Found |
| 33 | PF-101120 | COC-18596.pdf | QA-GEN | Found |
| 34 | PF-102817 | MTL-B19064\_lab\_analysis.pdf | QA-GEN | Found |
| 35 | PF-101845 | TRV-19021\_YM-6704-16.pdf | MFG-GEN | Found |
| 36 | PF-102299 | FIR-19271\_YM-6583-04.pdf | QA-GEN | Found |
| 37 | PF-100123 | MTL-H91034\_lab\_analysis.pdf | QA-GEN | Found |
| 38 | PF-100823 | FIR-18448\_YM-6658-02.pdf | QA-GEN | Found |
| 39 | PF-101289 | TRV-18706\_YM-7460-06.pdf | MFG-GEN | Found |
| 40 | PF-100395 | PO-61740.pdf | PUR | Found |

**Sheet: RET-04**

| No. | RecordNo | FileName | Library | Eligible per schedule |
|---|---|---|---|---|
| 1 | PF-103112 | CAL-GA-257-202201.pdf | CAL | Y |
| 2 | PF-100851 | EXS-18465\_shipping\_record.pdf | EXP-RESTR | Y |
| 3 | PF-103169 | CAL-GA-194-202203.xlsx | CAL | Y |
| 4 | PF-100436 | PO-61749.docx | PUR | Y |
| 5 | PF-102595 | TRN-4139\_Blueprint\_reading.docx | HR-RESTR | Y |
| 6 | PF-102765 | CAL-GA-340-202101.pdf | CAL | Y |
| 7 | PF-100707 | TRV-18394\_YM-3288-16.pdf | MFG-GEN | Y |
| 8 | PF-100522 | COC-18280.pdf | QA-GEN | Y |
| 9 | PF-100954 | PO-62679.pdf | PUR | Y |
| 10 | PF-100183 | TRN-4060\_Blueprint\_reading.pdf | HR-RESTR | Y |
| 11 | PF-100095 | TRN-4094\_FPI\_LevelII.docx | HR-RESTR | Y |
| 12 | PF-100346 | COC-18175.pdf | QA-GEN | Y |
| 13 | PF-100601 | FIR-18350\_YM-7090-02.pdf | QA-GEN | Y |
| 14 | PF-102098 | CAL-GA-343-201903.xlsx | CAL | Y |
| 15 | PF-103492 | CAL-GA-176-202304.xlsx | CAL | Y |
| 16 | PF-101172 | TRN-4080\_Torque\_cert.docx | HR-RESTR | Y |
| 17 | PF-100166 | FAI-18078\_YM-3867-02.pdf | QA-GEN | Y |
| 18 | PF-103355 | CAL-CMM-01-202210.xlsx | CAL | Y |
| 19 | PF-100103 | TRN-4094\_Blueprint\_reading.docx | HR-RESTR | Y |
| 20 | PF-100773 | FIR-18426\_YM-2904-10.pdf | QA-GEN | Y |
| 21 | PF-101475 | CAL-GA-117-201706.xlsx | CAL | Y |
| 22 | PF-101399 | CAL-GA-280-201703.xlsx | CAL | Y |
| 23 | PF-102576 | CAL-GA-262-202005.pdf | CAL | Y |
| 24 | PF-100096 | PO-61254.pdf | PUR | Y |
| 25 | PF-101161 | PO-63108.pdf | PUR | Y |

## 03\_Larkfield\_Cycle1\_closeout\_and\_certificate.pdf

[Open the file](inputs/03_Larkfield_Cycle1_closeout_and_certificate.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Larkfield Content Systems, LLC, Shelton, CT    LCS-CP-04
Page 1
Larkfield Content Systems, LLC
RDMS User Acceptance Test: Cycle 1 Closeout
Client: Yellow Mill Hydraulics, Inc., Bridgeport, CT    SOW: LCS-2026-017    Package: LCS-CP-04
Prepared by: Gary Martin, Project Manager, and Henry Hawkins, Configuration Lead
Delivered: Wednesday, September 9, 2026, 11:20 a.m., by e-mail to J. Wood
1. Summary
Cycle 1 ran from August 24 to September 4, 2026. Of 46 tests executed, 45 passed: a pass rate of 97.8%
against the 95% target. No Severity 1 defect is open. One Severity 2 defect (D-01) and two cosmetic items
(D-04, D-05) are proposed for a punch list. Larkfield recommends acceptance and go-live on October 1 as
planned.
Area
Tests
Executed
Passed
Failed
Not executed
Migration
6
5
5
0
1
Metadata
5
5
5
0
0
Security
6
6
6
0
0
Workflow
7
6
6
0
1
Retention
7
6
6
0
1
Search
6
5
4
1
1
Capture
4
4
4
0
0
Signatures
2
2
2
0
0
Audit
3
3
3
0
0
Operations
4
3
3
0
1
Reporting
1
1
1
0
0
Total
51
46
45
1
5
Five tests were not executed, for the reasons given in the execution log. Larkfield proposes to complete them
after go-live under warranty.
2. Load of PlantFile content
All 4,377 records were loaded in three waves (1,295, 1,600 and 1,482 items). Wave 2 was interrupted by a
network fault on the evening of August 22 and was resumed. PlantFile and RDMS totals agree. The OCR step
adds a text layer to scanned PDFs and to other PDFs that have no text layer of their own.
File hashes differ on 2,368 items. This is expected. SharePoint writes library properties into files on upload, and
the OCR step rewrites the PDFs it processes. The differences were reviewed as a group and carry no content
change.
Scan quality: 80 of 1,415 scanned records were inspected and 77 were legible, or 96.3%.
3. Configuration as tested
Item
Setting
Time zone, site
(UTC-05:00) Eastern Time (US and Canada)

--- page 2 of 3 ---
Larkfield Content Systems, LLC, Shelton, CT    LCS-CP-04
Page 2
Item
Setting
Dates
PlantFile dates and times loaded to SharePoint date columns; approval times converted from
Eastern to UTC.
Retention labels
One label per record class, assigned on loading from the PlantFile class code.
Legal holds
Set from the PlantFile HoldFlag field: 255 items.
Library routing
By record class and the PlantFile ExportClass field.
Workflow
Power Automate flows under the service account svc-lcs-flow.
Audit
Microsoft Purview Audit (Standard), default settings.
Backup
Third-party SharePoint backup, nightly, run by YMH IT.
4. Release history (times in UTC)
Release
Deployed
Content
1.4.0
2026-08-21T22:00Z
Baseline for Cycle 1.
1.4.1
2026-08-28T21:40Z
[SRCH] Part number added to search mapping. [CAP] Barcode profile corrected. Full
crawl of the site started 22:10Z; completed 2026-09-02T10:15Z.
1.4.2
2026-09-02T17:30Z
[PERM] Reader and editor groups rebuilt; ITAR reader group limited to U.S. citizens.
[WF] Document release flow rebuilt with parallel branch. [RET] Label policy
republished with new auto-apply rules. [META] Required-field settings re-provisioned
on all content types. No change to search, capture or hosting.
5. Next steps
Date
Step
By September 18
YMH signs the Certificate of Acceptance (attached). Final milestone invoice issued.
Within 5 days of acceptance
PlantFile server and database wiped by Larkfield under SOW Section 9.
October 1
Go-live. First live disposition run at 2:00 a.m., using the rules tested in RET-04. Review of each
batch by Document Control.

--- page 3 of 3 ---
Larkfield Content Systems, LLC, Shelton, CT    LCS-CP-04
Page 3
Certificate of Acceptance
SOW LCS-2026-017, Section 7    Deliverable: Records and Document Management System (RDMS), release
1.4.2
Yellow Mill Hydraulics, Inc. accepts the Deliverable named above as of the date of signature. Items on the punch
list below will be corrected by Larkfield under Section 8 (Warranty) and do not affect Acceptance.
Punch list item
Description
D-01
Text of some scanned records not found by search
D-04
Revision field blank where PlantFile shows a dash
D-05
Old logo on rejection e-mail
MIG-06, WF-07, RET-06, SRCH-06, OPS-03
Tests to be completed after go-live
For Yellow Mill Hydraulics, Inc.
For Larkfield Content Systems, LLC
Signature: ______________________________
Name: Judith Wood
Title: Director, Quality Systems and Records
Date: ____________________
Signature: ______________________________
Name: Gary Martin
Title: Project Manager
Date: ____________________
```

## 04\_SOW\_LCS-2026-017\_Sections\_6-9.pdf

[Open the file](inputs/04_SOW_LCS-2026-017_Sections_6-9.pdf) · PDF, 3 KB

```
SOW LCS-2026-017    Executed February 27, 2026    Extract
Page 1
Statement of Work LCS-2026-017
between Yellow Mill Hydraulics, Inc. ("YMH") and Larkfield Content Systems, LLC ("Larkfield"), dated February
27, 2026. Extract: Sections 6 to 9.
6. Price and payment
6.1 The fixed price is $194,600. It is payable 30% on signature, 40% on completion of the test load, and 30%
($58,380) on Acceptance.
6.2 Invoices are due 30 days from receipt.
7. Acceptance
7.1 The Deliverable is tested under YMH's User Acceptance Test Plan. It meets the acceptance criteria when the
exit criteria in that plan are met.
7.2 At the end of each test cycle Larkfield delivers a closeout package. YMH responds in writing within seven (7)
Business Days after the day of receipt, either by signing the Certificate of Acceptance or by a notice of rejection.
7.3 A notice of rejection identifies, by test number, each acceptance test that has not been passed, and
describes the nonconformance found or the reason the test is not accepted as passed. A test not named in the
notice is taken as passed and is not repeated at Larkfield's cost.
7.4 If YMH gives neither response within the time in 7.2, the Deliverable is deemed accepted on the last day of
that time.
7.5 Signature of the Certificate is Acceptance of the whole Deliverable, with or without a punch list.
7.6 After a notice of rejection Larkfield corrects the nonconformances and YMH carries out one further test cycle.
Larkfield's support for that cycle is included in the price. Support for any later cycle is charged at $185 per hour.
7.7 Notices are signed by YMH's Contract Representative (Director, Quality Systems and Records) and sent by
e-mail to Larkfield's Project Manager. "Business Day" means Monday to Friday, except federal holidays.
8. Warranty
8.1 For ninety (90) days from Acceptance, Larkfield corrects reported defects in the configuration it supplied, in
an order and on a timetable it reasonably determines.
8.2 The warranty does not cover reloading of PlantFile content, which is quoted separately after Acceptance.
9. Retirement of PlantFile
9.1 Within five days after Acceptance Larkfield wipes the PlantFile server and database and issues a certificate
of destruction, unless YMH instructs otherwise in writing before Acceptance.
9.2 The license for PlantFile itself is a matter between YMH and Dunmore Software.
```

## 05\_PlantFile\_export\_2026-08-21.csv

[Open the file](inputs/05_PlantFile_export_2026-08-21.csv) · CSV table, 833 KB

| RecordNo | DocNo | Rev | RevStatus | RecordClass | PartNo | JobNo | HeatLot | FileName | Bytes | SHA256 | Capture | DigSig | ExportClass | TriggerDate | ApprovedLocal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PF-100001 | MDL-7976-08 | - | Superseded | ENG-00 | YM-7976-08 |   |   | YM-7976-08\_MDL\_0.375IN TUBE ASSY HYD PRESS\_rev0.stp | 4332974 | 13348c9d64c50248d0e2e4ff76162b247e21467d617bf7e50c3318a17949fdb2 | Native | N | 9A991.d |   | 2012-07-05 13:53 |
| PF-100002 | DWG-5344-02P | - | Superseded | ENG-00 | YM-5344-02 |   |   | YM-5344-02\_DWG\_1.000IN RESTRICTOR BODY\_rev0.pdf | 1221538 | db9722d71e66c5e48988b947f9595e8340ad96d583171fa32d52c234bd714e8e | Scan | N | ITAR |   | 2012-07-30 08:17 |
| PF-100003 | DWG-5344-02 | - | Superseded | ENG-00 | YM-5344-02 |   |   | YM-5344-02\_DWG\_1.000IN RESTRICTOR BODY\_rev0.dwg | 5390020 | 1cc7749ee308996c90fc64cb64659ef95ecd7c0ec14b7b6ecd1684bbf93ce878 | Native | N | ITAR |   | 2012-07-30 16:31 |
| PF-100004 | MDL-5176-04 | - | Superseded | ENG-00 | YM-5176-04 |   |   | YM-5176-04\_MDL\_1.000IN REDUCER\_rev0.stp | 4261770 | b3fbb2db2bb7c82e43fdac00ec88a1acf7fbf184b8aa5a5803b7361f7fbb5de9 | Native | N | ITAR |   | 2012-08-13 07:48 |
| PF-100005 | SPC-5639-08 | - | Superseded | ENG-00 | YM-5639-08 |   |   | YM-5639-08\_SPC\_0.250IN TUBE ASSY FUEL DRAIN\_rev0.pdf | 1902184 | c8a45c838b05afab44440a54320465d680452b7422a3a9044ea3f4a5822e1f7d | Scan | N | EAR99 |   | 2012-09-06 16:39 |
| PF-100006 | MDL-2069-16 | - | Current | ENG-00 | YM-2069-16 |   |   | YM-2069-16\_MDL\_0.750IN CLAMP BLOCK\_rev0.stp | 5096783 | 6aadf7f28e054f43d820eeea7cca250655daebaefb822bf99f5c6b20f389fc25 | Native | N | 9A991.d |   | 2012-10-24 16:17 |
| PF-100007 | SPC-1746-04 | - | Superseded | ENG-00 | YM-1746-04 |   |   | YM-1746-04\_SPC\_0.375IN MANIFOLD BLOCK\_rev0.pdf | 1384674 | b4b2f96d9a809ff8575fa0832cffeb866ac12ed22ab424a6d499c2ceeaea5391 | Scan | N | ITAR |   | 2012-11-08 14:56 |
| PF-100008 | DWG-5328-04 | - | Superseded | ENG-00 | YM-5328-04 |   |   | YM-5328-04\_DWG\_0.375IN ELBOW FITTING 90 DEG\_rev0.dwg | 2444084 | b46de09e334f0c80c3bc22383603ba8d679c8ae458ff210b6fbb73d0793d990d | Native | N | EAR99 |   | 2012-12-31 09:28 |
| PF-100009 | DWG-5328-04P | - | Superseded | ENG-00 | YM-5328-04 |   |   | YM-5328-04\_DWG\_0.375IN ELBOW FITTING 90 DEG\_rev0.pdf | 1969435 | c970f0645c436c1946cdae2923103ede139d8ca4f1087f758bf166d139ccf1e1 | Scan | N | EAR99 |   | 2012-12-31 14:25 |
| PF-100010 | SPC-7460-12 | - | Current | ENG-00 | YM-7460-12 |   |   | YM-7460-12\_SPC\_0.250IN TUBE ASSY HYD RETURN\_rev0.pdf | 1793693 | bf462e2aee671598510368c406e1bc0e0bcbb0c0dc18528863d57776d051c547 | Scan | N | EAR99 |   | 2013-02-04 17:48 |
| PF-100011 | DWG-6704-16 | - | Superseded | ENG-00 | YM-6704-16 |   |   | YM-6704-16\_DWG\_1.000IN SWIVEL FITTING\_rev0.dwg | 4643633 | 12fcfae329b4b3581e5edcc9bbd03305c19acae2692160587344feed5ff2221a | Native | N | EAR99 |   | 2013-02-15 13:30 |
| PF-100012 | DWG-6704-16P | - | Superseded | ENG-00 | YM-6704-16 |   |   | YM-6704-16\_DWG\_1.000IN SWIVEL FITTING\_rev0.pdf | 984257 | 2fb2490bc7d31aff0a2484eb317671f38e4c26cfaa2df1a48205203e1fb3aac5 | Scan | N | EAR99 |   | 2013-02-15 14:36 |
| PF-100013 | MDL-2764-06 | - | Superseded | ENG-00 | YM-2764-06 |   |   | YM-2764-06\_MDL\_0.500IN TUBE ASSY HYD PRESS\_rev0.stp | 1981200 | 0c030c2519ba08da1fde4bc8ba1687fb1a4b8bdba4c8b90f158b0393e1c202a4 | Native | N | EAR99 |   | 2013-02-18 10:42 |
| PF-100014 | TRN-4122-TOR | 01 | Record | TRN-05 |   |   |   | TRN-4122\_Torque\_cert.docx | 252156 | 54ddb38e7d4c624e6a7007bca86fe8f879c00b34e4fcbd4147cc840ece4692ae | Native | N | N/A |   | 2013-02-19 19:57 |
| PF-100015 | TRN-4070-TOR | 01 | Record | TRN-05 |   |   |   | TRN-4070\_Torque\_cert.docx | 610942 | b87bd1ce3ea8fa8565dda922d913ee2bb526a7445e7f3d03f8d9a282cd3173ae | Native | N | N/A |   | 2013-02-25 13:31 |
| PF-100016 | TRN-4024-BLU | 01 | Record | TRN-05 |   |   |   | TRN-4024\_Blueprint\_reading.docx | 97114 | fec618f69869c254097632537b9b080f4e9c079f56a2c277eeb358ea7f932eb3 | Native | N | N/A | 2023-11-17 | 2013-02-26 09:44 |
| PF-100017 | MDL-7090-04 | - | Superseded | ENG-00 | YM-7090-04 |   |   | YM-7090-04\_MDL\_0.375IN TEE FITTING\_rev0.stp | 6416306 | 67a4ac2a719ed7a2994d80283256bbb09ecbe7bc6d0e984c4d4796e3733ee91e | Native | N | EAR99 |   | 2013-03-15 12:24 |
| PF-100018 | MTR-C15949 | 01 | Record | MTL-10 |   |   | C15949 | MTR-C15949\_mill\_cert.pdf | 168726 | bdde15a40be6facd8ca2481c887bebb99ff9f1ddb4d19a75d4b83bd3ae190b10 | Scan | N | N/A | 2013-11-28 | 2013-03-15 13:36 |
| PF-100019 | DWG-3666-04 | - | Superseded | ENG-00 | YM-3666-04 |   |   | YM-3666-04\_DWG\_0.250IN TUBE ASSY HYD RETURN\_rev0.dwg | 6132250 | e39d66168e6dc5218e2990ec62e119f764be81c69b884f342ef8bdfd9090a0fa | Native | N | ITAR |   | 2013-03-18 15:14 |
| PF-100020 | DWG-3666-04P | - | Superseded | ENG-00 | YM-3666-04 |   |   | YM-3666-04\_DWG\_0.250IN TUBE ASSY HYD RETURN\_rev0.pdf | 1162664 | 20a88987eeb82063c92da0c8ac3e0ce0ab93ab93e056fc74ea5faff15877d1b4 | Scan | N | ITAR |   | 2013-03-18 19:15 |
| PF-100021 | TRN-4136-DEB | 01 | Record | TRN-05 |   |   |   | TRN-4136\_Deburr\_cert.docx | 292803 | 08290faca4ea98805d8ad40114cdbfd5e716b0ee8dc60d56022bdbd289cca1e0 | Native | N | N/A |   | 2013-03-19 07:33 |
| PF-100022 | TRN-4136-EXP | 01 | Record | TRN-05 |   |   |   | TRN-4136\_Export\_awareness.docx | 357577 | fe28996eba922232c8f6b7001732b8d3536b6da29a124df01108a61a5d6b03d3 | Native | N | N/A |   | 2013-03-20 07:46 |
| PF-100023 | MDL-5732-16 | - | Current | ENG-00 | YM-5732-16 |   |   | YM-5732-16\_MDL\_1.000IN BOSS PLUG\_rev0.stp | 4909645 | feb72d56d60b1b2a77c5f59e89c61bd125e4a5fa7806997e2581b679b8b2e0df | Native | N | 9A991.d |   | 2013-03-21 14:44 |
| PF-100024 | DWG-7976-16P | - | Superseded | ENG-00 | YM-7976-16 |   |   | YM-7976-16\_DWG\_0.250IN TUBE ASSY HYD PRESS\_rev0.pdf | 1258864 | fc39cd16bd0055497945933bf22d17d03ba6c2fc33b4357a142afa4b57bd02f2 | Scan | N | 9A991.d |   | 2013-03-25 09:57 |
| PF-100025 | TRN-4108-DEB | 01 | Record | TRN-05 |   |   |   | TRN-4108\_Deburr\_cert.pdf | 786464 | 16feba0655a73b6a26b6a6c64de6e17ecf11559f403b06e45c12da4a2576c66a | Scan | N | N/A |   | 2013-03-25 12:32 |
| PF-100026 | DWG-7976-16 | - | Superseded | ENG-00 | YM-7976-16 |   |   | YM-7976-16\_DWG\_0.250IN TUBE ASSY HYD PRESS\_rev0.dwg | 2066241 | 63208dab20be534cadc7c8020641103ea995d80b63098be662ef3cbfe2bd203b | Native | N | 9A991.d |   | 2013-03-25 13:10 |
| PF-100027 | SPC-5639-08 | A | Superseded | ENG-00 | YM-5639-08 |   |   | YM-5639-08\_SPC\_0.250IN TUBE ASSY FUEL DRAIN\_revA.pdf | 684029 | 21cf4bde9014d592bab3570cd6cb9958ef34dc46d34179dad92b818ec4ad63f8 | Scan | N | EAR99 |   | 2013-03-29 08:40 |
| PF-100028 | TRN-4010-ISO | 01 | Record | TRN-05 |   |   |   | TRN-4010\_ISO\_orientation.pptx | 4154991 | dee70c45cdeb09ce6e22cbe63e12312ce894a078bd1b9d12dd816b19e8d540aa | Native | N | N/A | 2014-03-21 | 2013-04-01 08:14 |
| PF-100029 | PO-61125 | 01 | Record | PUR-07 | YM-4471-12 | J18038 |   | PO-61125.docx | 408144 | dfc56d8b5a8a355e8dc6fccf1817b57aa27936b8b7138e87f677398ac5d584fe | Scan | N | N/A | 2013-04-15 | 2013-04-15 07:07 |
| PF-100030 | DWG-2904-16P | - | Superseded | ENG-00 | YM-2904-16 |   |   | YM-2904-16\_DWG\_0.750IN FLARELESS SLEEVE\_rev0.pdf | 920121 | 9ffe040b6be632256374f2b6568f2f1bcf04b66b85b631b3421c4999ab19e0bb | Scan | N | 9A991.d |   | 2013-04-15 08:04 |
| PF-100031 | DWG-2904-16 | - | Superseded | ENG-00 | YM-2904-16 |   |   | YM-2904-16\_DWG\_0.750IN FLARELESS SLEEVE\_rev0.dwg | 5282934 | 2fe27dbd367a9f80c2e520e04f590b1d673595a01e1e1e6984a157b0606c08f3 | Native | N | 9A991.d |   | 2013-04-15 09:05 |
| PF-100032 | MTR-A66213 | 01 | Record | MTL-10 |   |   | A66213 | MTR-A66213\_mill\_cert.pdf | 1480695 | 2e1ad107f4b94c6bb7b7ea12e40718f1e314ce6103b80714134f7aec6b519433 | Scan | N | N/A | 2013-07-23 | 2013-04-22 14:15 |
| PF-100033 | MTL-T30207 | 01 | Record | MTL-10 |   |   | T30207 | MTL-T30207\_lab\_analysis.pdf | 1254334 | c187c05671e5258fee65cb3ff3ca4355d85de93cbf4bbf6112b6811377851578 | Scan | N | N/A | 2013-07-15 | 2013-04-28 12:08 |
| PF-100034 | MTR-T30207 | 01 | Record | MTL-10 |   |   | T30207 | MTR-T30207\_mill\_cert.pdf | 2055905 | 28f468aa66d882a893fb447aecc424ce31d85d71bc1eb25d7b78f59e31dbc31e | Scan | N | N/A | 2013-07-15 | 2013-04-28 15:37 |
| PF-100035 | DWG-6896-02 | - | Superseded | ENG-00 | YM-6896-02 |   |   | YM-6896-02\_DWG\_0.500IN MANIFOLD BLOCK\_rev0.dwg | 6679275 | ab2b3367972cde046ea7e19b2282f06f0912f502549e23345a2bc648875d3bd7 | Native | N | 9A991.d |   | 2013-05-02 11:24 |
| PF-100036 | DWG-6896-02P | - | Superseded | ENG-00 | YM-6896-02 |   |   | YM-6896-02\_DWG\_0.500IN MANIFOLD BLOCK\_rev0.pdf | 436190 | cc3d49821b1845fe3f65a16f8bf212aab60500aa0384ed56b2ed28ec638c785a | Scan | N | 9A991.d |   | 2013-05-02 14:24 |
| PF-100037 | DWG-3325-12 | - | Superseded | ENG-00 | YM-3325-12 |   |   | YM-3325-12\_DWG\_0.500IN CHECK VALVE BODY\_rev0.dwg | 2377797 | 5d655d5d91764f3690c276374281813e344e50916711871e763863a59b716a57 | Native | N | ITAR |   | 2013-05-03 07:10 |
| PF-100038 | DWG-3325-12P | - | Superseded | ENG-00 | YM-3325-12 |   |   | YM-3325-12\_DWG\_0.500IN CHECK VALVE BODY\_rev0.pdf | 2208732 | 67835a11141c6f79ba02530f5704c5aeeb01bc137b98432802252a13f6e604ea | Scan | N | ITAR |   | 2013-05-03 16:20 |
| PF-100039 | TRN-4116-ISO | 01 | Record | TRN-05 |   |   |   | TRN-4116\_ISO\_orientation.pptx | 1480970 | f22da44deaf287844ba86c325b501da40479059c6c72ff3885451b30d4198b78 | Native | N | N/A | 2014-02-24 | 2013-05-06 15:48 |
| PF-100040 | PO-61050 | 01 | Record | PUR-07 | YM-2764-06 | J18013 |   | PO-61050.pdf | 1249665 | 21d498e2db23a5cac39777784c06956cf210205cbd0c36ccd557cce24b530463 | Scan | N | N/A | 2013-05-13 | 2013-05-13 12:29 |
| PF-100041 | SPC-5639-06 | - | Superseded | ENG-00 | YM-5639-06 |   |   | YM-5639-06\_SPC\_0.375IN TUBE ASSY FUEL DRAIN\_rev0.pdf | 1722965 | df7abe8e3ba6ad78d9e55fe73864e32595d5779e2ed6de1c6ff2ca334a8c5e80 | Scan | N | USML VIII(h) |   | 2013-05-13 14:40 |
| PF-100042 | PO-61077 | 01 | Record | PUR-07 | YM-4471-08 | J18022 |   | PO-61077.docx | 98566 | b2e3eed785a8de5c430b65146922078a8b2cbe75ed9800d46a6c0dca9c3c0845 | Scan | N | N/A | 2013-05-13 | 2013-05-13 17:03 |
| PF-100043 | MTR-B69063 | 01 | Record | MTL-10 |   |   | B69063 | MTR-B69063\_mill\_cert.tif | 3081244 | 119e364e6b43c70b8d2d4f8971f8812989c9dda867c46f95182da29a7a70c4d7 | Scan | N | N/A | 2013-10-01 | 2013-05-15 10:14 |
| PF-100044 | MTR-B72671 | 01 | Record | MTL-10 |   |   | B72671 | MTR-B72671\_mill\_cert.pdf | 1034918 | 1734d16565888dd8b580b0d87f2ad985bf9d4ebb4b6ef77b1910e17a4ac7ad1c | Scan | N | N/A | 2013-10-01 | 2013-05-15 13:56 |
| PF-100045 | MDL-6704-16 | - | Superseded | ENG-00 | YM-6704-16 |   |   | YM-6704-16\_MDL\_1.000IN SWIVEL FITTING\_rev0.stp | 8073784 | 56cb727c8ad0ccf9009742ea2be6aae663dd05937b3c7f0c843559bcb5662aa1 | Native | N | EAR99 |   | 2013-05-15 18:15 |
| PF-100046 | MTR-B78585 | 01 | Record | MTL-10 |   |   | B78585 | MTR-B78585\_mill\_cert.pdf | 903623 | 2afa1925e6fa5de18739a82e5b308182999c4c1689997d5b2f60a0c72b124d8e | Scan | N | N/A | 2013-10-14 | 2013-05-20 07:16 |
| PF-100047 | TRN-4127-TOR | 01 | Record | TRN-05 |   |   |   | TRN-4127\_Torque\_cert.docx | 213688 | 34e5f34d5951e4b5010d35114572301706f77ab5cc614ed9f5d35204736ee5ac | Native | N | N/A | 2018-03-21 | 2013-05-22 13:05 |
| PF-100048 | PO-61182 | 01 | Record | PUR-07 | YM-5112-12 | J18057 |   | PO-61182.pdf | 1215289 | 178777c866354fc8dd7d5849894124189e3f28da2c3541a4ca6e2761c83701e5 | Scan | N | N/A | 2013-05-28 | 2013-05-28 11:55 |
| PF-100049 | DWG-5639-08P | - | Current | ENG-00 | YM-5639-08 |   |   | YM-5639-08\_DWG\_0.250IN TUBE ASSY FUEL DRAIN\_rev0.pdf | 867291 | ab1b84e37e229bf0ef2b36f886016b7ebf14af1ed74459b320377fc7b1cf9acf | Scan | N | EAR99 |   | 2013-06-04 14:48 |
| PF-100050 | DWG-5639-08 | - | Current | ENG-00 | YM-5639-08 |   |   | YM-5639-08\_DWG\_0.250IN TUBE ASSY FUEL DRAIN\_rev0.dwg | 3622436 | f97c4025b37546a188d00214c0beb36a953ad10b5e2c2bb35aa55813ab27c307 | Native | N | EAR99 |   | 2013-06-04 16:54 |
| PF-100051 | PO-61155 | 01 | Record | PUR-07 | YM-4471-08 | J18048 |   | PO-61155.pdf | 1703393 | 5f7c3cfe921f4dae94b480650c7adda5a048e4d30a90c7b4f77439d704fa5c8a | Scan | N | N/A | 2013-06-11 | 2013-06-11 20:26 |
| PF-100052 | TRN-4052-BLU | 01 | Record | TRN-05 |   |   |   | TRN-4052\_Blueprint\_reading.docx | 281985 | 4426461e501a8b7d62d550c9cbbe578c9ca3c685acb52c2ad2709dbd2fa450c0 | Native | N | N/A |   | 2013-06-18 09:25 |
| PF-100053 | DWG-5344-02 | A | Superseded | ENG-00 | YM-5344-02 |   |   | YM-5344-02\_DWG\_1.000IN RESTRICTOR BODY\_revA.dwg | 30803129 | bccc69fd68fc080ea156abeb246fc95c58964a992cbd9166d8db8075cd2c4359 | Native | N | ITAR |   | 2013-06-19 09:27 |
| PF-100054 | DWG-5344-02P | A | Superseded | ENG-00 | YM-5344-02 |   |   | YM-5344-02\_DWG\_1.000IN RESTRICTOR BODY\_revA.pdf | 655909 | 9ceb6522a61bbee0236b8f7c4815fea48e637ab952d4f4bf4d82baac69247ca0 | Scan | N | ITAR |   | 2013-06-19 10:09 |
| PF-100055 | TRN-4131-ISO | 01 | Record | TRN-05 |   |   |   | TRN-4131\_ISO\_orientation.docx | 534839 | c016e1ab85a649ee480207d5cd1a2e729e85a5519e2a39eab7ecb775ccfb42a6 | Native | N | N/A | 2015-05-22 | 2013-06-26 11:36 |
| PF-100056 | PO-61149 | 01 | Record | PUR-07 | YM-1783-10 | J18046 |   | PO-61149.docx | 318203 | bde5bd2b5549e6308e886de6ca4c52f086a11afe08b318a14c13a605ba6406c6 | Scan | N | N/A | 2013-06-26 | 2013-06-26 11:55 |
| PF-100057 | TRN-4116-FPI | 01 | Record | TRN-05 |   |   |   | TRN-4116\_FPI\_LevelII.pdf | 1779692 | 866171670c719691e664c74d9d06595e534f80cb2ad34f7075347b47ea61eabe | Scan | N | N/A | 2014-02-24 | 2013-06-28 10:45 |
| PF-100058 | PO-61098 | 01 | Record | PUR-07 | YM-7460-06 | J18029 |   | PO-61098.pdf | 2107211 | b028c09635b85a7813fd45df984dbfe05de007d2009621429d1232d7e336ea8a | Scan | N | N/A | 2013-07-08 | 2013-07-08 13:04 |
| PF-100059 | EXS-18013 | 01 | Record | EXP-05 | YM-2764-06 | J18013 |   | EXS-18013\_shipping\_record.pdf | 237724 | d305717a84e9dc89b17e7b05f82922daa8c1364bf3c61190356b9f162f1ef1aa | Native | N | N/A | 2013-07-15 | 2013-07-09 12:55 |

… (4,318 more rows and more columns in the original file)

## 06\_RDMS\_UAT\_export\_2026-09-08.csv

[Open the file](inputs/06_RDMS_UAT_export_2026-09-08.csv) · CSV table, 927 KB

| ItemId | RecordNo | DocNo | RevLevel | RevStatus | Library | FileName | Bytes | SHA256 | RetentionLabel | TriggerDate | ApprovedUTC | PartNo | JobNo | HeatLot | ExportClass |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2001 | PF-100001 | MDL-7976-08 |   | Superseded | ENG-GEN | YM-7976-08\_MDL\_0.375IN TUBE ASSY HYD PRESS\_rev0.stp | 4332974 | 13348c9d64c50248d0e2e4ff76162b247e21467d617bf7e50c3318a17949fdb2 | ENG-00 |   | 2012-07-05T17:53:00Z | YM-7976-08 |   |   | 9A991.d |
| 2002 | PF-100002 | DWG-5344-02P |   | Superseded | ENG-ITAR | YM-5344-02\_DWG\_1.000IN RESTRICTOR BODY\_rev0.pdf | 1249818 | 071c8dbed92044c40d37f6aff503e60b42953e808e713abb1b18cdc16609f7b6 | ENG-00 |   | 2012-07-30T12:17:00Z | YM-5344-02 |   |   | ITAR |
| 2003 | PF-100003 | DWG-5344-02 |   | Superseded | ENG-ITAR | YM-5344-02\_DWG\_1.000IN RESTRICTOR BODY\_rev0.dwg | 5390020 | 1cc7749ee308996c90fc64cb64659ef95ecd7c0ec14b7b6ecd1684bbf93ce878 | ENG-00 |   | 2012-07-30T20:31:00Z | YM-5344-02 |   |   | ITAR |
| 2004 | PF-100004 | MDL-5176-04 |   | Superseded | ENG-ITAR | YM-5176-04\_MDL\_1.000IN REDUCER\_rev0.stp | 4261770 | b3fbb2db2bb7c82e43fdac00ec88a1acf7fbf184b8aa5a5803b7361f7fbb5de9 | ENG-00 |   | 2012-08-13T11:48:00Z | YM-5176-04 |   |   | ITAR |
| 2005 | PF-100005 | SPC-5639-08 |   | Superseded | ENG-GEN | YM-5639-08\_SPC\_0.250IN TUBE ASSY FUEL DRAIN\_rev0.pdf | 2010280 | e6360d542a132a85e3fa41a7a489c37690f6a52a3465e2204205b58e2c0f85d0 | ENG-00 |   | 2012-09-06T20:39:00Z | YM-5639-08 |   |   | EAR99 |
| 2007 | PF-100006 | MDL-2069-16 |   | Current | ENG-GEN | YM-2069-16\_MDL\_0.750IN CLAMP BLOCK\_rev0.stp | 5096783 | 6aadf7f28e054f43d820eeea7cca250655daebaefb822bf99f5c6b20f389fc25 | ENG-00 |   | 2012-10-24T20:17:00Z | YM-2069-16 |   |   | 9A991.d |
| 2008 | PF-100007 | SPC-1746-04 |   | Superseded | ENG-ITAR | YM-1746-04\_SPC\_0.375IN MANIFOLD BLOCK\_rev0.pdf | 1410149 | 70ac6f6b86118361fb46f3c8c1e75f18ee6153984ddb1a1f495cab192762d638 | ENG-00 |   | 2012-11-08T19:56:00Z | YM-1746-04 |   |   | ITAR |
| 2009 | PF-100008 | DWG-5328-04 |   | Superseded | ENG-GEN | YM-5328-04\_DWG\_0.375IN ELBOW FITTING 90 DEG\_rev0.dwg | 2444084 | b46de09e334f0c80c3bc22383603ba8d679c8ae458ff210b6fbb73d0793d990d | ENG-00 |   | 2012-12-31T14:28:00Z | YM-5328-04 |   |   | EAR99 |
| 2010 | PF-100009 | DWG-5328-04P |   | Superseded | ENG-GEN | YM-5328-04\_DWG\_0.375IN ELBOW FITTING 90 DEG\_rev0.pdf | 2046465 | d8ca746e8c83ad624d1fd2f645b13b7ed27d93d2fb0ee3c5d63247b5016a9f9f | ENG-00 |   | 2012-12-31T19:25:00Z | YM-5328-04 |   |   | EAR99 |
| 2011 | PF-100010 | SPC-7460-12 |   | Current | ENG-GEN | YM-7460-12\_SPC\_0.250IN TUBE ASSY HYD RETURN\_rev0.pdf | 1945011 | 658b23326caa65c2897dd232a57c02852a99be1628d922c557fd3388af8a8103 | ENG-00 |   | 2013-02-04T22:48:00Z | YM-7460-12 |   |   | EAR99 |
| 2013 | PF-100011 | DWG-6704-16 |   | Superseded | ENG-GEN | YM-6704-16\_DWG\_1.000IN SWIVEL FITTING\_rev0.dwg | 4643633 | 12fcfae329b4b3581e5edcc9bbd03305c19acae2692160587344feed5ff2221a | ENG-00 |   | 2013-02-15T18:30:00Z | YM-6704-16 |   |   | EAR99 |
| 2014 | PF-100012 | DWG-6704-16P |   | Superseded | ENG-GEN | YM-6704-16\_DWG\_1.000IN SWIVEL FITTING\_rev0.pdf | 1117650 | de8a75ca1bfda1bee674abdf881339f4da6602de5eff1a9f332830fdc691241f | ENG-00 |   | 2013-02-15T19:36:00Z | YM-6704-16 |   |   | EAR99 |
| 2016 | PF-100013 | MDL-2764-06 |   | Superseded | ENG-GEN | YM-2764-06\_MDL\_0.500IN TUBE ASSY HYD PRESS\_rev0.stp | 1981200 | 0c030c2519ba08da1fde4bc8ba1687fb1a4b8bdba4c8b90f158b0393e1c202a4 | ENG-00 |   | 2013-02-18T15:42:00Z | YM-2764-06 |   |   | EAR99 |
| 2017 | PF-100014 | TRN-4122-TOR | 01 | Record | HR-RESTR | TRN-4122\_Torque\_cert.docx | 266301 | 6acd95e64772b744cd16890ec26926ed96bc5bae4e860647f09259da328a46f3 | TRN-05 |   | 2013-02-20T00:57:00Z |   |   |   | N/A |
| 2019 | PF-100015 | TRN-4070-TOR | 01 | Record | HR-RESTR | TRN-4070\_Torque\_cert.docx | 620026 | 5a0002ba704aa6cc2482e91d4927244cf07e85f5f49c260e2f8df04619aa12ff | TRN-05 |   | 2013-02-25T18:31:00Z |   |   |   | N/A |
| 2020 | PF-100016 | TRN-4024-BLU | 01 | Record | HR-RESTR | TRN-4024\_Blueprint\_reading.docx | 105057 | b8bd88ff42466716454088e19265769e0ecd866b036774709c58daa3c8ec7aab | TRN-05 | 2023-11-17T00:00:00Z | 2013-02-26T14:44:00Z |   |   |   | N/A |
| 2021 | PF-100017 | MDL-7090-04 |   | Superseded | ENG-GEN | YM-7090-04\_MDL\_0.375IN TEE FITTING\_rev0.stp | 6416306 | 67a4ac2a719ed7a2994d80283256bbb09ecbe7bc6d0e984c4d4796e3733ee91e | ENG-00 |   | 2013-03-15T16:24:00Z | YM-7090-04 |   |   | EAR99 |
| 2022 | PF-100018 | MTR-C15949 | 01 | Record | QA-GEN | MTR-C15949\_mill\_cert.pdf | 345411 | 2589046dd8399f3672b41c0f50f0e1adb774f26f5807f620925318f483401a72 | MTL-10 | 2013-11-28T00:00:00Z | 2013-03-15T17:36:00Z |   |   | C15949 | N/A |
| 2023 | PF-100019 | DWG-3666-04 |   | Superseded | ENG-ITAR | YM-3666-04\_DWG\_0.250IN TUBE ASSY HYD RETURN\_rev0.dwg | 6132250 | e39d66168e6dc5218e2990ec62e119f764be81c69b884f342ef8bdfd9090a0fa | ENG-00 |   | 2013-03-18T19:14:00Z | YM-3666-04 |   |   | ITAR |
| 2024 | PF-100020 | DWG-3666-04P |   | Superseded | ENG-ITAR | YM-3666-04\_DWG\_0.250IN TUBE ASSY HYD RETURN\_rev0.pdf | 1308163 | d008bb4cba23578f45c550274ac38d19dd0b317bb65e9993c60af182d4aa6921 | ENG-00 |   | 2013-03-18T23:15:00Z | YM-3666-04 |   |   | ITAR |
| 2025 | PF-100021 | TRN-4136-DEB | 01 | Record | HR-RESTR | TRN-4136\_Deburr\_cert.docx | 302740 | ccbea00fbd21ce312a2c732530fbc91b0071353c3b2c9e7fd6e830f8063c4e33 | TRN-05 |   | 2013-03-19T11:33:00Z |   |   |   | N/A |
| 2026 | PF-100022 | TRN-4136-EXP | 01 | Record | HR-RESTR | TRN-4136\_Export\_awareness.docx | 363718 | 9cb2722003e7b1a3e01f1ae788956e2942b9d217100a61979561a96540e22514 | TRN-05 |   | 2013-03-20T11:46:00Z |   |   |   | N/A |
| 2028 | PF-100023 | MDL-5732-16 |   | Current | ENG-GEN | YM-5732-16\_MDL\_1.000IN BOSS PLUG\_rev0.stp | 4909645 | feb72d56d60b1b2a77c5f59e89c61bd125e4a5fa7806997e2581b679b8b2e0df | ENG-00 |   | 2013-03-21T18:44:00Z | YM-5732-16 |   |   | 9A991.d |
| 2029 | PF-100024 | DWG-7976-16P |   | Superseded | ENG-GEN | YM-7976-16\_DWG\_0.250IN TUBE ASSY HYD PRESS\_rev0.pdf | 1390277 | 012488abf0969ce0cd2efac0ed1e17a65075c8cf4c2b838bdfc6e02a5fd203c8 | ENG-00 |   | 2013-03-25T13:57:00Z | YM-7976-16 |   |   | 9A991.d |
| 2030 | PF-100025 | TRN-4108-DEB | 01 | Record | HR-RESTR | TRN-4108\_Deburr\_cert.pdf | 920169 | 2a95f536fb788f65dc1c3bdbb1fbae83331084789e48b178bbcab4a3a5434795 | TRN-05 |   | 2013-03-25T16:32:00Z |   |   |   | N/A |
| 2031 | PF-100026 | DWG-7976-16 |   | Superseded | ENG-GEN | YM-7976-16\_DWG\_0.250IN TUBE ASSY HYD PRESS\_rev0.dwg | 2066241 | 63208dab20be534cadc7c8020641103ea995d80b63098be662ef3cbfe2bd203b | ENG-00 |   | 2013-03-25T17:10:00Z | YM-7976-16 |   |   | 9A991.d |
| 2032 | PF-100027 | SPC-5639-08 | A | Superseded | ENG-GEN | YM-5639-08\_SPC\_0.250IN TUBE ASSY FUEL DRAIN\_revA.pdf | 815700 | cbfee52635cc899d39305858274f8444e58697233103e7414cca663fcd7276ca | ENG-00 |   | 2013-03-29T12:40:00Z | YM-5639-08 |   |   | EAR99 |
| 2033 | PF-100028 | TRN-4010-ISO | 01 | Record | HR-RESTR | TRN-4010\_ISO\_orientation.pptx | 4163260 | f2992a89a7417f65ff658b1d8f2f59d6fb7341904adec22f5bacb30e2da798c2 | TRN-05 | 2014-03-21T00:00:00Z | 2013-04-01T12:14:00Z |   |   |   | N/A |
| 2034 | PF-100029 | PO-61125 | 01 | Record | PUR | PO-61125.docx | 421524 | 008825f7faf4f0bfbb4c3fd5c6b4027558fc45427bc20909210fe469bd9f3c83 | PUR-07 | 2013-04-15T00:00:00Z | 2013-04-15T11:07:00Z | YM-4471-12 | J18038 |   | N/A |
| 2035 | PF-100030 | DWG-2904-16P |   | Superseded | ENG-GEN | YM-2904-16\_DWG\_0.750IN FLARELESS SLEEVE\_rev0.pdf | 1012096 | d67e289e452faf51150b8f41ca03084261ac7443e13c6d3323e16e535d614e22 | ENG-00 |   | 2013-04-15T12:04:00Z | YM-2904-16 |   |   | 9A991.d |
| 2036 | PF-100031 | DWG-2904-16 |   | Superseded | ENG-GEN | YM-2904-16\_DWG\_0.750IN FLARELESS SLEEVE\_rev0.dwg | 5282934 | 2fe27dbd367a9f80c2e520e04f590b1d673595a01e1e1e6984a157b0606c08f3 | ENG-00 |   | 2013-04-15T13:05:00Z | YM-2904-16 |   |   | 9A991.d |
| 2037 | PF-100032 | MTR-A66213 | 01 | Record | QA-GEN | MTR-A66213\_mill\_cert.pdf | 1507571 | 71fb1cb42553d602d396c7bea094dc71d192bf27afeed1fcf75c1aebb29e4cca | MTL-10 | 2013-07-23T00:00:00Z | 2013-04-22T18:15:00Z |   |   | A66213 | N/A |
| 2038 | PF-100033 | MTL-T30207 | 01 | Record | QA-GEN | MTL-T30207\_lab\_analysis.pdf | 1371151 | 15248679a27ae500f94d38fe224164608d8e5125eb8c0c7c09143ae7ab09adde | MTL-10 | 2013-07-15T00:00:00Z | 2013-04-28T16:08:00Z |   |   | T30207 | N/A |
| 2039 | PF-100034 | MTR-T30207 | 01 | Record | QA-GEN | MTR-T30207\_mill\_cert.pdf | 2073857 | 7afebddf8e0b8c99333a15c7b174f38c83471f5549276f612b8fd990899d64ab | MTL-10 | 2013-07-15T00:00:00Z | 2013-04-28T19:37:00Z |   |   | T30207 | N/A |
| 2040 | PF-100035 | DWG-6896-02 |   | Superseded | ENG-GEN | YM-6896-02\_DWG\_0.500IN MANIFOLD BLOCK\_rev0.dwg | 6679275 | ab2b3367972cde046ea7e19b2282f06f0912f502549e23345a2bc648875d3bd7 | ENG-00 |   | 2013-05-02T15:24:00Z | YM-6896-02 |   |   | 9A991.d |
| 2041 | PF-100036 | DWG-6896-02P |   | Superseded | ENG-GEN | YM-6896-02\_DWG\_0.500IN MANIFOLD BLOCK\_rev0.pdf | 593281 | e7919b5158baa343aa75a918515460abfceb382094b8d1279fcdab8b56a70049 | ENG-00 |   | 2013-05-02T18:24:00Z | YM-6896-02 |   |   | 9A991.d |
| 2043 | PF-100037 | DWG-3325-12 |   | Superseded | ENG-ITAR | YM-3325-12\_DWG\_0.500IN CHECK VALVE BODY\_rev0.dwg | 2377797 | 5d655d5d91764f3690c276374281813e344e50916711871e763863a59b716a57 | ENG-00 |   | 2013-05-03T11:10:00Z | YM-3325-12 |   |   | ITAR |
| 2045 | PF-100038 | DWG-3325-12P |   | Superseded | ENG-ITAR | YM-3325-12\_DWG\_0.500IN CHECK VALVE BODY\_rev0.pdf | 2395684 | d287e39c7088f20fcb88418324b03106d3d0b62fd4df835b61a0b8c234f782c9 | ENG-00 |   | 2013-05-03T20:20:00Z | YM-3325-12 |   |   | ITAR |
| 2046 | PF-100039 | TRN-4116-ISO | 01 | Record | HR-RESTR | TRN-4116\_ISO\_orientation.pptx | 1489591 | f1ab082b895a1a5f696fd08567455f76fb6a668ef5453f76fbe6992d1c025e3f | TRN-05 | 2014-02-24T00:00:00Z | 2013-05-06T19:48:00Z |   |   |   | N/A |
| 2048 | PF-100040 | PO-61050 | 01 | Record | PUR | PO-61050.pdf | 1294972 | e2539b7cd1ddec6d85550c86d2682862cd10fb99084fa5e5bbdd63136d4d934b | PUR-07 | 2013-05-13T00:00:00Z | 2013-05-13T16:29:00Z | YM-2764-06 | J18013 |   | N/A |
| 2050 | PF-100041 | SPC-5639-06 |   | Superseded | ENG-GEN | YM-5639-06\_SPC\_0.375IN TUBE ASSY FUEL DRAIN\_rev0.pdf | 1828249 | eb1357d52e55b37cbeb611f2709c2bd7ff6539c8beae9b9b7a1894175d4c4e1d | ENG-00 |   | 2013-05-13T18:40:00Z | YM-5639-06 |   |   | USML VIII(h) |
| 2051 | PF-100042 | PO-61077 | 01 | Record | PUR | PO-61077.docx | 110472 | ef3e2429fa26d8c9c27058a733ab3ceb6d9fa0f533161742c2f2665ead5abdff | PUR-07 | 2013-05-13T00:00:00Z | 2013-05-13T21:03:00Z | YM-4471-08 | J18022 |   | N/A |
| 2052 | PF-100043 | MTR-B69063 | 01 | Record | QA-GEN | MTR-B69063\_mill\_cert.tif | 3081244 | 119e364e6b43c70b8d2d4f8971f8812989c9dda867c46f95182da29a7a70c4d7 | MTL-10 | 2013-10-01T00:00:00Z | 2013-05-15T14:14:00Z |   |   | B69063 | N/A |
| 2053 | PF-100044 | MTR-B72671 | 01 | Record | QA-GEN | MTR-B72671\_mill\_cert.pdf | 1188062 | 3157043f07a1d7188c7bec245cbc34deea186bf2d4544f8adc35c55ddb018a1a | MTL-10 | 2013-10-01T00:00:00Z | 2013-05-15T17:56:00Z |   |   | B72671 | N/A |
| 2054 | PF-100045 | MDL-6704-16 |   | Superseded | ENG-GEN | YM-6704-16\_MDL\_1.000IN SWIVEL FITTING\_rev0.stp | 8073784 | 56cb727c8ad0ccf9009742ea2be6aae663dd05937b3c7f0c843559bcb5662aa1 | ENG-00 |   | 2013-05-15T22:15:00Z | YM-6704-16 |   |   | EAR99 |
| 2056 | PF-100046 | MTR-B78585 | 01 | Record | QA-GEN | MTR-B78585\_mill\_cert.pdf | 989961 | 3f3ad805e41d70fe30c28da4ce1a39b88b06e613b01ab80a68cd1999fbf86b0e | MTL-10 | 2013-10-14T00:00:00Z | 2013-05-20T11:16:00Z |   |   | B78585 | N/A |
| 2057 | PF-100047 | TRN-4127-TOR | 01 | Record | HR-RESTR | TRN-4127\_Torque\_cert.docx | 225576 | dae00b958d286accc1e86bc4ed7d8a46ad8ca8822eedf22db2c51b549a35fc87 | TRN-05 | 2018-03-21T00:00:00Z | 2013-05-22T17:05:00Z |   |   |   | N/A |
| 2059 | PF-100048 | PO-61182 | 01 | Record | PUR | PO-61182.pdf | 1299791 | 1c4b7eda7ad278d372574e6a5329c2c16f15b68ace77a9eb11fabe610bfb4767 | PUR-07 | 2013-05-28T00:00:00Z | 2013-05-28T15:55:00Z | YM-5112-12 | J18057 |   | N/A |
| 2060 | PF-100049 | DWG-5639-08P |   | Current | ENG-GEN | YM-5639-08\_DWG\_0.250IN TUBE ASSY FUEL DRAIN\_rev0.pdf | 1002043 | 4d82b82915321a47616e3b476e4664fe4423e309e2b7709c7224eb2c7571a32d | ENG-00 |   | 2013-06-04T18:48:00Z | YM-5639-08 |   |   | EAR99 |
| 2062 | PF-100050 | DWG-5639-08 |   | Current | ENG-GEN | YM-5639-08\_DWG\_0.250IN TUBE ASSY FUEL DRAIN\_rev0.dwg | 3622436 | f97c4025b37546a188d00214c0beb36a953ad10b5e2c2bb35aa55813ab27c307 | ENG-00 |   | 2013-06-04T20:54:00Z | YM-5639-08 |   |   | EAR99 |
| 2064 | PF-100051 | PO-61155 | 01 | Record | PUR | PO-61155.pdf | 1785595 | 7849457eaebc6029806de34730ecbefffa8b638b848028fad9f112430b7ef447 | PUR-07 | 2013-06-11T00:00:00Z | 2013-06-12T00:26:00Z | YM-4471-08 | J18048 |   | N/A |
| 2065 | PF-100052 | TRN-4052-BLU | 01 | Record | HR-RESTR | TRN-4052\_Blueprint\_reading.docx | 291467 | 0cc61470d324662d663dac1158d0b7f8719df941bdb48e43032b9a21ff930b63 | TRN-05 |   | 2013-06-18T13:25:00Z |   |   |   | N/A |
| 2066 | PF-100053 | DWG-5344-02 | A | Superseded | ENG-ITAR | YM-5344-02\_DWG\_1.000IN RESTRICTOR BODY\_revA.dwg | 30803129 | bccc69fd68fc080ea156abeb246fc95c58964a992cbd9166d8db8075cd2c4359 | ENG-00 |   | 2013-06-19T13:27:00Z | YM-5344-02 |   |   | ITAR |
| 2067 | PF-100054 | DWG-5344-02P | A | Superseded | ENG-ITAR | YM-5344-02\_DWG\_1.000IN RESTRICTOR BODY\_revA.pdf | 763216 | 94093eb4637919f34118c37ecee8ee110aa7f21c945db49c83b51999af4370f6 | ENG-00 |   | 2013-06-19T14:09:00Z | YM-5344-02 |   |   | ITAR |
| 2068 | PF-100055 | TRN-4131-ISO | 01 | Record | HR-RESTR | TRN-4131\_ISO\_orientation.docx | 543060 | e0ebf9c9020d14c8e77ddf25532d7afb337d50638f603196bbc2ee5e967bb3eb | TRN-05 | 2015-05-22T00:00:00Z | 2013-06-26T15:36:00Z |   |   |   | N/A |
| 2069 | PF-100056 | PO-61149 | 01 | Record | PUR | PO-61149.docx | 326948 | 5503af43e35f0a470730869e4a670ba574a321084460db0c5d1943972fd9bba3 | PUR-07 | 2013-06-26T00:00:00Z | 2013-06-26T15:55:00Z | YM-1783-10 | J18046 |   | N/A |
| 2070 | PF-100057 | TRN-4116-FPI | 01 | Record | HR-RESTR | TRN-4116\_FPI\_LevelII.pdf | 1908967 | 90ea0998f5534caa6f496284f45d47593b81d643180b07545dbda84cd9514f7a | TRN-05 | 2014-02-24T00:00:00Z | 2013-06-28T14:45:00Z |   |   |   | N/A |
| 2071 | PF-100058 | PO-61098 | 01 | Record | PUR | PO-61098.pdf | 2127459 | 205be464204305c45c705c0d67f77a28623b443546201f4fe59dc40bab58cee6 | PUR-07 | 2013-07-08T00:00:00Z | 2013-07-08T17:04:00Z | YM-7460-06 | J18029 |   | N/A |
| 2073 | PF-100059 | EXS-18013 | 01 | Record | EXP-RESTR | EXS-18013\_shipping\_record.pdf | 237724 | d305717a84e9dc89b17e7b05f82922daa8c1364bf3c61190356b9f162f1ef1aa | EXP-05 | 2013-07-15T00:00:00Z | 2013-07-09T16:55:00Z | YM-2764-06 | J18013 |   | N/A |

… (4,318 more rows and more columns in the original file)

## 07\_Disposition\_simulation\_asof\_2026-10-01.csv

[Open the file](inputs/07_Disposition_simulation_asof_2026-10-01.csv) · CSV table, 111 KB

| Seq | ItemId | RecordNo | FileName | Library | RetentionLabel | RetentionStart | RetentionYears | EligibleFrom | Action |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2022 | PF-100018 | MTR-C15949\_mill\_cert.pdf | QA-GEN | MTL-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 2 | 2033 | PF-100028 | TRN-4010\_ISO\_orientation.pptx | HR-RESTR | TRN-05 | 2014-06-30 | 5 | 2019-07-01 | Delete |
| 3 | 2034 | PF-100029 | PO-61125.docx | PUR | PUR-07 | 2013-06-30 | 7 | 2020-07-01 | Delete |
| 4 | 2037 | PF-100032 | MTR-A66213\_mill\_cert.pdf | QA-GEN | MTL-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 5 | 2038 | PF-100033 | MTL-T30207\_lab\_analysis.pdf | QA-GEN | MTL-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 6 | 2039 | PF-100034 | MTR-T30207\_mill\_cert.pdf | QA-GEN | MTL-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 7 | 2046 | PF-100039 | TRN-4116\_ISO\_orientation.pptx | HR-RESTR | TRN-05 | 2014-06-30 | 5 | 2019-07-01 | Delete |
| 8 | 2048 | PF-100040 | PO-61050.pdf | PUR | PUR-07 | 2013-06-30 | 7 | 2020-07-01 | Delete |
| 9 | 2052 | PF-100043 | MTR-B69063\_mill\_cert.tif | QA-GEN | MTL-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 10 | 2053 | PF-100044 | MTR-B72671\_mill\_cert.pdf | QA-GEN | MTL-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 11 | 2056 | PF-100046 | MTR-B78585\_mill\_cert.pdf | QA-GEN | MTL-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 12 | 2057 | PF-100047 | TRN-4127\_Torque\_cert.docx | HR-RESTR | TRN-05 | 2018-06-30 | 5 | 2023-07-01 | Delete |
| 13 | 2059 | PF-100048 | PO-61182.pdf | PUR | PUR-07 | 2013-06-30 | 7 | 2020-07-01 | Delete |
| 14 | 2068 | PF-100055 | TRN-4131\_ISO\_orientation.docx | HR-RESTR | TRN-05 | 2015-06-30 | 5 | 2020-07-01 | Delete |
| 15 | 2069 | PF-100056 | PO-61149.docx | PUR | PUR-07 | 2013-06-30 | 7 | 2020-07-01 | Delete |
| 16 | 2070 | PF-100057 | TRN-4116\_FPI\_LevelII.pdf | HR-RESTR | TRN-05 | 2014-06-30 | 5 | 2019-07-01 | Delete |
| 17 | 2071 | PF-100058 | PO-61098.pdf | PUR | PUR-07 | 2014-06-30 | 7 | 2021-07-01 | Delete |
| 18 | 2073 | PF-100059 | EXS-18013\_shipping\_record.pdf | EXP-RESTR | EXP-05 | 2014-06-30 | 5 | 2019-07-01 | Delete |
| 19 | 2074 | PF-100060 | TRN-4064\_Torque\_cert.pdf | HR-RESTR | TRN-05 | 2018-06-30 | 5 | 2023-07-01 | Delete |
| 20 | 2075 | PF-100061 | FAI-18013\_YM-2764-06.pdf | QA-GEN | QA-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 21 | 2077 | PF-100062 | COC-18013.pdf | QA-GEN | QA-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 22 | 2079 | PF-100063 | TRV-18013\_YM-2764-06.pdf | MFG-GEN | MFG-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 23 | 2081 | PF-100065 | FIR-18013\_YM-2764-06.pdf | QA-GEN | QA-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 24 | 2086 | PF-100069 | COC-18029.pdf | QA-GEN | QA-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 25 | 2090 | PF-100072 | TRV-18029\_YM-7460-06.pdf | MFG-GEN | MFG-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 26 | 2091 | PF-100073 | FIR-18029\_YM-7460-06.pdf | QA-GEN | QA-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 27 | 2093 | PF-100075 | EXS-18029\_shipping\_record.pdf | EXP-RESTR | EXP-05 | 2014-06-30 | 5 | 2019-07-01 | Delete |
| 28 | 2095 | PF-100076 | PO-61203.docx | PUR | PUR-07 | 2014-06-30 | 7 | 2021-07-01 | Delete |
| 29 | 2099 | PF-100079 | MTR-H45769\_mill\_cert.pdf | QA-GEN | MTL-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 30 | 2102 | PF-100081 | FIR-18038\_YM-4471-12.pdf | QA-ITAR | QA-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 31 | 2103 | PF-100082 | TRV-18038\_YM-4471-12.pdf | MFG-ITAR | MFG-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 32 | 2104 | PF-100083 | EXS-18038\_shipping\_record.pdf | EXP-RESTR | EXP-05 | 2014-06-30 | 5 | 2019-07-01 | Delete |
| 33 | 2106 | PF-100085 | COC-18038.pdf | QA-ITAR | QA-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 34 | 2107 | PF-100086 | COC-18046.pdf | QA-GEN | QA-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 35 | 2108 | PF-100087 | TRN-4010\_Deburr\_cert.docx | HR-RESTR | TRN-05 | 2014-06-30 | 5 | 2019-07-01 | Delete |
| 36 | 2112 | PF-100090 | EXS-18046\_shipping\_record.pdf | EXP-RESTR | EXP-05 | 2014-06-30 | 5 | 2019-07-01 | Delete |
| 37 | 2114 | PF-100092 | FAI-18046\_YM-1783-10.pdf | QA-GEN | QA-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 38 | 2115 | PF-100093 | FIR-18046\_YM-1783-10.pdf | QA-GEN | QA-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 39 | 2116 | PF-100094 | TRV-18046\_YM-1783-10.pdf | MFG-GEN | MFG-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 40 | 2117 | PF-100095 | TRN-4094\_FPI\_LevelII.docx | HR-RESTR | TRN-05 | 2014-06-30 | 5 | 2019-07-01 | Delete |
| 41 | 2118 | PF-100096 | PO-61254.pdf | PUR | PUR-07 | 2014-06-30 | 7 | 2021-07-01 | Delete |
| 42 | 2119 | PF-100097 | TRN-4107\_Blueprint\_reading.docx | HR-RESTR | TRN-05 | 2015-06-30 | 5 | 2020-07-01 | Delete |
| 43 | 2121 | PF-100098 | MTR-K82111\_mill\_cert.pdf | QA-GEN | MTL-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 44 | 2122 | PF-100099 | MTR-T39551\_mill\_cert.tif | QA-GEN | MTL-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 45 | 2123 | PF-100100 | MTL-K82111\_lab\_analysis.pdf | QA-GEN | MTL-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 46 | 2126 | PF-100102 | PO-61323.pdf | PUR | PUR-07 | 2014-06-30 | 7 | 2021-07-01 | Delete |
| 47 | 2127 | PF-100103 | TRN-4094\_Blueprint\_reading.docx | HR-RESTR | TRN-05 | 2014-06-30 | 5 | 2019-07-01 | Delete |
| 48 | 2128 | PF-100104 | MTR-B16765\_mill\_cert.pdf | QA-GEN | MTL-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 49 | 2129 | PF-100105 | TRN-4056\_Deburr\_cert.pdf | HR-RESTR | TRN-05 | 2015-06-30 | 5 | 2020-07-01 | Delete |
| 50 | 2130 | PF-100106 | TRN-4116\_Export\_awareness.docx | HR-RESTR | TRN-05 | 2014-06-30 | 5 | 2019-07-01 | Delete |
| 51 | 2131 | PF-100108 | TRN-4012\_FPI\_LevelII.docx | HR-RESTR | TRN-05 | 2015-06-30 | 5 | 2020-07-01 | Delete |
| 52 | 2137 | PF-100113 | PO-61299.pdf | PUR | PUR-07 | 2014-06-30 | 7 | 2021-07-01 | Delete |
| 53 | 2142 | PF-100117 | MTR-H12107\_mill\_cert.pdf | QA-GEN | MTL-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 54 | 2148 | PF-100120 | PO-61281.docx | PUR | PUR-07 | 2014-06-30 | 7 | 2021-07-01 | Delete |
| 55 | 2149 | PF-100121 | COC-18057.pdf | QA-GEN | QA-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 56 | 2151 | PF-100122 | FIR-18057\_YM-5112-12.xlsx | QA-GEN | QA-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 57 | 2152 | PF-100123 | MTL-H91034\_lab\_analysis.pdf | QA-GEN | MTL-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 58 | 2154 | PF-100124 | MTR-H91034\_mill\_cert.pdf | QA-GEN | MTL-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |
| 59 | 2158 | PF-100127 | FAI-18057\_YM-5112-12.xlsx | QA-GEN | QA-10 | 2014-06-30 | 10 | 2024-07-01 | Delete |

… (1,247 more rows in the original file)

## 08\_RDMS\_audit\_log\_2026-08-24\_to\_09-08.csv

[Open the file](inputs/08_RDMS_audit_log_2026-08-24_to_09-08.csv) · CSV table, 360 KB

| CreationTimeUTC | UserId | Operation | SiteUrl | ObjectId | ClientIP |
|---|---|---|---|---|---|
| 2026-08-24T10:01:01Z | e1273@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | CAL/CAL-GA-232-202602.pdf | 10.20.8.164 |
| 2026-08-24T10:29:08Z | e1018@yellowmillhyd.com | PageViewed | /sites/ymh-rdms-uat | QA-GEN | 10.20.5.227 |
| 2026-08-24T10:41:02Z | e1209@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | ENG-GEN/YM-3288-06\_MDL\_1.000IN BANJO FITTING\_revA.stp | 10.20.4.109 |
| 2026-08-24T10:41:06Z | e1153@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | MFG-GEN/TRV-20301\_YM-2210-04.pdf | 10.20.4.33 |
| 2026-08-24T10:46:48Z | e1090@yellowmillhyd.com | FileDownloaded | /sites/ymh-rdms-uat | ENG-GEN/YM-5112-10\_DWG\_0.500IN TEE FITTING\_revA.pdf | 10.20.4.23 |
| 2026-08-24T11:02:16Z | e1228@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | QA-GEN/FIR-19353\_YM-3867-06.xlsx | 10.20.5.225 |
| 2026-08-24T11:02:25Z | e1150@yellowmillhyd.com | FileDownloaded | /sites/ymh-rdms-uat | ENG-GEN/YM-5112-06\_DWG\_0.750IN TEE FITTING\_rev0.pdf | 10.20.6.210 |
| 2026-08-24T11:12:32Z | e1039@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | ENG-ITAR/YM-5595-08\_MDL\_0.250IN TUBE ASSY FUEL DRAIN\_revA.stp | 10.20.8.162 |
| 2026-08-24T11:18:05Z | e1194@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | ENG-GEN/YM-7460-12\_DWG\_0.250IN TUBE ASSY HYD RETURN\_revA.dwg | 10.20.5.88 |
| 2026-08-24T11:18:30Z | e1203@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | CAL/CAL-GA-353-201903.xlsx | 10.20.4.154 |
| 2026-08-24T11:31:03Z | e1345@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | PUR/PO-64032.pdf | 10.20.8.56 |
| 2026-08-24T11:31:29Z | e1363@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | CAL/CAL-GA-261-201606.xlsx | 10.20.4.24 |
| 2026-08-24T11:34:49Z | e1203@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | MFG-GEN/TRV-18490\_YM-3288-16.pdf | 10.20.6.124 |
| 2026-08-24T11:40:26Z | e1156@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | QA-GEN/FIR-19290\_YM-3288-16.pdf | 10.20.4.160 |
| 2026-08-24T11:44:42Z | e1023@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | MFG-ITAR/TRV-19035\_YM-4471-12.pdf | 10.20.4.144 |
| 2026-08-24T11:45:39Z | e1341@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | CAL/CAL-GA-227-201603.xlsx | 10.20.5.200 |
| 2026-08-24T11:50:04Z | e1042@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | QA-GEN/FIR-18171\_YM-3288-10.pdf | 10.20.8.63 |
| 2026-08-24T12:00:15Z | e1332@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | MFG-GEN/TRV-20443\_YM-4471-08.pdf | 10.20.8.132 |
| 2026-08-24T12:01:04Z | e1341@yellowmillhyd.com | SearchQueryPerformed | /sites/ymh-rdms-uat | query: YM-4471-08 | 10.20.8.202 |
| 2026-08-24T12:03:30Z | e1333@yellowmillhyd.com | SearchQueryPerformed | /sites/ymh-rdms-uat | query: YM-4471-12 | 10.20.5.144 |
| 2026-08-24T12:06:29Z | e1341@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | ENG-GEN/YM-7090-02\_SPC\_0.375IN TEE FITTING\_revC.pdf | 10.20.6.203 |
| 2026-08-24T12:12:33Z | e1302@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | ENG-GEN/YM-7090-04\_DWG\_0.375IN TEE FITTING\_rev0.dwg | 10.20.5.165 |
| 2026-08-24T12:13:30Z | e1150@yellowmillhyd.com | PageViewed | /sites/ymh-rdms-uat | ENG-GEN | 10.20.5.56 |
| 2026-08-24T12:14:18Z | e1259@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | MFG-GEN/TRV-20233\_YM-5328-04.pdf | 10.20.4.60 |
| 2026-08-24T12:20:35Z | e1018@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | HR-RESTR/TRN-4005\_Export\_awareness.docx | 10.20.6.23 |
| 2026-08-24T12:25:33Z | e1034@yellowmillhyd.com | FilePreviewed | /sites/ymh-rdms-uat | QA-GEN/FIR-19073\_YM-6471-04.pdf | 10.20.6.231 |
| 2026-08-24T12:28:14Z | e1316@yellowmillhyd.com | SearchQueryPerformed | /sites/ymh-rdms-uat | query: YM-4471-08 | 10.20.5.105 |
| 2026-08-24T12:30:40Z | e1318@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | ENG-ITAR/YM-3666-04\_MDL\_0.250IN TUBE ASSY HYD RETURN\_rev0.stp | 10.20.6.160 |
| 2026-08-24T12:33:38Z | e1334@yellowmillhyd.com | FilePreviewed | /sites/ymh-rdms-uat | ENG-GEN/YM-2393-04\_DWG\_1.000IN FLARELESS SLEEVE\_revB.pdf | 10.20.6.109 |
| 2026-08-24T12:33:46Z | e1207@yellowmillhyd.com | PageViewed | /sites/ymh-rdms-uat | PUR | 10.20.6.40 |
| 2026-08-24T12:35:57Z | e1012@yellowmillhyd.com | PageViewed | /sites/ymh-rdms-uat | QA-GEN | 10.20.4.229 |
| 2026-08-24T12:36:23Z | e1241@yellowmillhyd.com | FileDownloaded | /sites/ymh-rdms-uat | QA-GEN/COC-19972.pdf | 10.20.6.204 |
| 2026-08-24T12:39:45Z | e1090@yellowmillhyd.com | SearchQueryPerformed | /sites/ymh-rdms-uat | query: YM-5328-04 | 10.20.4.209 |
| 2026-08-24T12:40:23Z | e1167@yellowmillhyd.com | SearchQueryPerformed | /sites/ymh-rdms-uat | query: TRV-18155 | 10.20.4.153 |
| 2026-08-24T12:41:15Z | e1086@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | QA-GEN/COC-18633.pdf | 10.20.6.37 |
| 2026-08-24T12:41:53Z | e1042@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | ENG-ITAR/YM-5176-04\_SPC\_1.000IN REDUCER\_rev0.pdf | 10.20.8.186 |
| 2026-08-24T12:45:39Z | e1259@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | MFG-GEN/TRV-19332\_YM-7051-06.pdf | 10.20.4.136 |
| 2026-08-24T12:52:13Z | e1241@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | MFG-ITAR/TRV-19548\_YM-1746-04.pdf | 10.20.4.186 |
| 2026-08-24T12:55:24Z | e1156@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | CAL/CAL-GA-425-202302.xlsx | 10.20.6.229 |
| 2026-08-24T12:56:38Z | e1207@yellowmillhyd.com | SearchQueryPerformed | /sites/ymh-rdms-uat | query: TRV-20096 | 10.20.8.178 |
| 2026-08-24T12:59:08Z | e1042@yellowmillhyd.com | FileDownloaded | /sites/ymh-rdms-uat | QA-ITAR/FIR-19548\_YM-1746-04.xlsx | 10.20.8.220 |
| 2026-08-24T12:59:22Z | e1228@yellowmillhyd.com | FileDownloaded | /sites/ymh-rdms-uat | CAL/CAL-GA-261-201903.xlsx | 10.20.8.168 |
| 2026-08-24T12:59:50Z | e1034@yellowmillhyd.com | PageViewed | /sites/ymh-rdms-uat | ENG-GEN | 10.20.4.153 |
| 2026-08-24T13:06:18Z | e1167@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | MFG-GEN/TRV-19784\_YM-3288-10.pdf | 10.20.6.141 |
| 2026-08-24T13:10:04Z | e1273@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | MFG-GEN/TRV-18768\_YM-3466-16.pdf | 10.20.4.215 |
| 2026-08-24T13:13:44Z | e1316@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | QA-ITAR/COC-20422.pdf | 10.20.4.225 |
| 2026-08-24T13:16:55Z | e1203@yellowmillhyd.com | FileDownloaded | /sites/ymh-rdms-uat | PUR/PO-68271.pdf | 10.20.4.222 |
| 2026-08-24T13:19:31Z | e1150@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | PUR/PO-63681.docx | 10.20.5.164 |
| 2026-08-24T13:20:42Z | e1228@yellowmillhyd.com | SearchQueryPerformed | /sites/ymh-rdms-uat | query: MTR-K68940 | 10.20.6.104 |
| 2026-08-24T13:21:10Z | e1298@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | QA-GEN/COC-18484.pdf | 10.20.4.36 |
| 2026-08-24T13:21:53Z | e1259@yellowmillhyd.com | FilePreviewed | /sites/ymh-rdms-uat | PUR/PO-64146.docx | 10.20.8.22 |
| 2026-08-24T13:24:11Z | e1118@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | ENG-ITAR/YM-3325-02\_DWG\_0.500IN CHECK VALVE BODY\_rev0.pdf | 10.20.4.31 |
| 2026-08-24T13:26:47Z | e1298@yellowmillhyd.com | SearchQueryPerformed | /sites/ymh-rdms-uat | query: CAL-GA-206-202006 | 10.20.8.45 |
| 2026-08-24T13:27:36Z | e1023@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | ENG-ITAR/YM-1746-04\_DWG\_0.375IN MANIFOLD BLOCK\_revD.pdf | 10.20.6.229 |
| 2026-08-24T13:27:49Z | e1194@yellowmillhyd.com | PageViewed | /sites/ymh-rdms-uat | PUR | 10.20.6.36 |
| 2026-08-24T13:31:09Z | e1167@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | ENG-GEN/YM-4370-10\_DWG\_0.500IN BOSS PLUG\_rev0.dwg | 10.20.4.217 |
| 2026-08-24T13:31:32Z | e1302@yellowmillhyd.com | SearchQueryPerformed | /sites/ymh-rdms-uat | query: CAL-GA-163-202003 | 10.20.5.154 |
| 2026-08-24T13:32:57Z | e1259@yellowmillhyd.com | FileDownloaded | /sites/ymh-rdms-uat | ENG-GEN/YM-4471-08\_DWG\_0.750IN OFFSET FITTING TAIL RTR\_rev0.dwg | 10.20.8.115 |
| 2026-08-24T13:34:54Z | e1333@yellowmillhyd.com | FileAccessed | /sites/ymh-rdms-uat | PUR/PO-66426.pdf | 10.20.4.143 |

… (2,967 more rows in the original file)

## 09\_RDMS\_access\_and\_personnel.xlsx

[Open the file](inputs/09_RDMS_access_and_personnel.xlsx) · Excel workbook, 38 KB

**Sheet: Effective access**

| RDMS UAT site: effective access by library |   |   |   |
|---|---|---|---|
| Run 09/08/2026 07:30 ET by O. Hart. Group membership expanded to individual accounts. Site: /sites/ymh-rdms-uat |   |   |   |
| Library | UserId | Permission | Granted through |
| ENG-GEN | e1002@yellowmillhyd.com | Edit | YMH-ENG-GEN-Editors |
| ENG-GEN | e1003@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1005@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1007@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1008@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1009@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1010@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1012@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1013@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1016@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1018@yellowmillhyd.com | Approve | YMH-Document-Control |
| ENG-GEN | e1019@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1020@yellowmillhyd.com | Approve | YMH-Document-Control |
| ENG-GEN | e1021@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1022@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1023@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1024@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1028@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1030@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1031@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1034@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1035@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1036@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1039@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1040@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1041@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1042@yellowmillhyd.com | Approve | YMH-Document-Control |
| ENG-GEN | e1044@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1046@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1052@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1053@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1055@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1056@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1057@yellowmillhyd.com | Approve | YMH-Document-Control |
| ENG-GEN | e1058@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1060@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1063@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1065@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1067@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1068@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1071@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1072@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1073@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1075@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1076@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1079@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1080@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1086@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1087@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1088@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1090@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1092@yellowmillhyd.com | Edit | YMH-ENG-GEN-Editors |
| ENG-GEN | e1094@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1095@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1096@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1098@yellowmillhyd.com | Read | All Staff |
| ENG-GEN | e1100@yellowmillhyd.com | Read | All Staff |

… (1,288 more rows in the original file)

**Sheet: Personnel**

| Active personnel as of 08/31/2026 (names withheld) |   |   |   |   |   |
|---|---|---|---|---|---|
| Source: Human Resources and Export Compliance. Confidential. |   |   |   |   |   |
| UserId | Department | Position | Citizenship / immigration status | ITAR need-to-know (dept. head) | Export authorization on file |
| e1002@yellowmillhyd.com | Engineering | Manufacturing Engineer | U.S. citizen | N |   |
| e1003@yellowmillhyd.com | Assembly | Assembler | U.S. citizen | N |   |
| e1005@yellowmillhyd.com | Operations | VP Operations | U.S. citizen | N |   |
| e1007@yellowmillhyd.com | Assembly | Tube Bender | U.S. citizen | N |   |
| e1008@yellowmillhyd.com | Quality | Inspector | U.S. citizen | Y |   |
| e1009@yellowmillhyd.com | Information Technology | IT Manager | U.S. citizen | N |   |
| e1010@yellowmillhyd.com | Human Resources | HR Generalist | U.S. citizen | N |   |
| e1012@yellowmillhyd.com | Sales | Program Manager | U.S. citizen | N |   |
| e1013@yellowmillhyd.com | Assembly | Assembler | U.S. citizen | N |   |
| e1016@yellowmillhyd.com | Machining | CNC Machinist | U.S. citizen | N |   |
| e1018@yellowmillhyd.com | Quality Systems and Records | Director, Quality Systems and Records | U.S. citizen | Y |   |
| e1019@yellowmillhyd.com | Purchasing | Buyer | U.S. citizen | N |   |
| e1020@yellowmillhyd.com | Quality Systems and Records | Document Control Clerk | U.S. citizen | N |   |
| e1021@yellowmillhyd.com | Machining | CNC Machinist | U.S. citizen | Y |   |
| e1022@yellowmillhyd.com | Machining | CNC Machinist | U.S. citizen | N |   |
| e1023@yellowmillhyd.com | Export Compliance | Export Compliance Manager | U.S. citizen | Y |   |
| e1024@yellowmillhyd.com | Maintenance | Maintenance Mechanic | U.S. citizen | N |   |
| e1028@yellowmillhyd.com | Assembly | Tube Bender | U.S. citizen | N |   |
| e1030@yellowmillhyd.com | Assembly | Assembler | U.S. citizen | N |   |
| e1031@yellowmillhyd.com | Assembly | Assembler | U.S. citizen | N |   |
| e1034@yellowmillhyd.com | Finance | Accountant | U.S. citizen | N |   |
| e1035@yellowmillhyd.com | Assembly | Assembler | U.S. citizen | N |   |
| e1036@yellowmillhyd.com | Machining | CNC Machinist | U.S. citizen | N |   |
| e1039@yellowmillhyd.com | Machining | CNC Machinist | Lawful permanent resident | Y |   |
| e1040@yellowmillhyd.com | Machining | CNC Machinist | U.S. citizen | Y |   |
| e1041@yellowmillhyd.com | Machining | CNC Machinist | U.S. citizen | N |   |
| e1042@yellowmillhyd.com | Quality Systems and Records | Document Control Supervisor | U.S. citizen | Y |   |
| e1044@yellowmillhyd.com | Sales | Program Manager | U.S. citizen | Y |   |
| e1046@yellowmillhyd.com | Assembly | Assembler | U.S. citizen | N |   |
| e1052@yellowmillhyd.com | Machining | CNC Machinist | U.S. citizen | N |   |
| e1053@yellowmillhyd.com | Quality | Inspector | U.S. citizen | Y |   |
| e1055@yellowmillhyd.com | Quality | Inspector | U.S. citizen | Y |   |
| e1056@yellowmillhyd.com | Quality | Quality Engineer | U.S. citizen | Y |   |
| e1057@yellowmillhyd.com | Quality Systems and Records | Document Control Clerk | U.S. citizen | N |   |
| e1058@yellowmillhyd.com | Assembly | Assembler | U.S. citizen | N |   |
| e1060@yellowmillhyd.com | Assembly | Tube Bender | U.S. citizen | N |   |
| e1063@yellowmillhyd.com | Assembly | Assembler | U.S. citizen | N |   |
| e1065@yellowmillhyd.com | Maintenance | Maintenance Mechanic | U.S. citizen | N |   |
| e1067@yellowmillhyd.com | Sales | Program Manager | U.S. citizen | Y |   |
| e1068@yellowmillhyd.com | Machining | CNC Machinist | U.S. citizen | N |   |
| e1071@yellowmillhyd.com | Assembly | Tube Bender | U.S. citizen | N |   |
| e1072@yellowmillhyd.com | Maintenance | Maintenance Mechanic | U.S. citizen | N |   |
| e1073@yellowmillhyd.com | Shipping | Shipping Clerk | Lawful permanent resident | N |   |
| e1075@yellowmillhyd.com | Machining | CNC Machinist | U.S. citizen | N |   |
| e1076@yellowmillhyd.com | Assembly | Assembler | U.S. citizen | N |   |
| e1079@yellowmillhyd.com | Finance | Accountant | U.S. citizen | N |   |
| e1080@yellowmillhyd.com | Assembly | Assembler | Lawful permanent resident | N |   |
| e1086@yellowmillhyd.com | Machining | CNC Machinist | U.S. citizen | N |   |
| e1087@yellowmillhyd.com | Sales | Program Manager | U.S. citizen | Y |   |
| e1088@yellowmillhyd.com | Machining | CNC Machinist | U.S. citizen | Y |   |
| e1090@yellowmillhyd.com | Information Technology | Systems Administrator | U.S. citizen | N |   |
| e1092@yellowmillhyd.com | Engineering | Design Engineer | U.S. citizen | Y |   |
| e1094@yellowmillhyd.com | Assembly | Assembler | U.S. citizen | N |   |
| e1095@yellowmillhyd.com | Shipping | Shipping Clerk | U.S. citizen | N |   |
| e1096@yellowmillhyd.com | Information Technology | Systems Administrator | U.S. citizen | N |   |
| e1098@yellowmillhyd.com | Machining | CNC Machinist | Lawful permanent resident | N |   |
| e1100@yellowmillhyd.com | Quality | Inspector | U.S. citizen | N |   |

… (157 more rows in the original file)

## 10\_Records\_reference.xlsx

[Open the file](inputs/10_Records_reference.xlsx) · Excel workbook, 36 KB

**Sheet: Schedule**

| Records Retention Schedule RM-RS-02, Rev 5, effective July 1, 2024 |   |   |   |   |   |
|---|---|---|---|---|---|
| Retention runs from June 30 at the end of the fiscal year (July 1 to June 30) in which the trigger falls. A record may be destroyed from the July 1 after its retention runs out. |   |   |   |   |   |
| The 40-year classes were introduced July 1, 2018. The flight-safety period applies to MFG, QA and MTL records of the part, whenever created. |   |   |   |   |   |
| Records under an active legal hold are not destroyed, whatever their class or age. |   |   |   |   |   |
| Class | Records | Trigger | Retention | Exceptions | Former code |
| ENG-00 | Drawings, models, specifications (all revisions) | Life of the part | None; kept while the part number is active | Permanent until part retired |   |
| MFG-10 | Job travelers | Job closed | 10 years | 40 years for flight-safety parts (MFG-40) | TR-2 |
| QA-10 | First article, inspection, nonconformance and conformity records | Job closed | 10 years | 40 years for flight-safety parts (QA-40) | QC-1 |
| MTL-10 | Mill certificates and lab analyses, filed by heat lot | Last job drawn from the heat closed | 10 years | 40 years if the heat was drawn for any flight-safety job (MTL-40) | MC-1 |
| PUR-07 | Purchase orders | Order closed | 7 years |   |   |
| EXP-05 | Export shipping records | Shipment / job closed | 5 years |   |   |
| CAL-03 | Calibration records | Date of calibration | 3 years |   |   |
| TRN-05 | Training records | Employee separation (blank while employed) | 5 years |   |   |

**Sheet: Legal holds**

| Legal hold register RM-LH-01, printed September 8, 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Issued by outside counsel through the Director, Quality Systems and Records. |   |   |   |   |   |
| Hold | Issued | Status | Released | Matter | Scope |
| LH-2023-01 | 2023-02-06 | Released | 2025-11-14 | Coldwater Flight Systems, check valve returns | All records for part number YM-2210-04. |
| LH-2025-02 | 2025-03-18 | Active |   | Ansonia Rotorcraft, tail rotor offset fitting, field return | All records, in any system, relating to part number YM-4471, all dash numbers: drawings, travelers, inspection, conformity and nonconformance records, purchase orders and shipping records for every job, and the mill certificates and lab analyses for every heat lot drawn for those jobs. |
| LH-2026-01 | 2026-08-24 | Active |   | Merritt Aero Structures, dimensional dispute | Calibration records of coordinate measuring machine CMM-03 dated January 1, 2020 or later. |

**Sheet: Job master**

| Job master extract from shop system, closed jobs July 2013 to August 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| JobNo | PartNo | Description | Customer | Qty shipped | Opened | Closed | Flight-safety part | Export class | Heat lots drawn |
| J18013 | YM-2764-06 | TUBE ASSY HYD PRESS | Coldwater Flight Systems | 10 | 2013-04-28 | 2013-07-15 | Y | EAR99 | T30207 |
| J18022 | YM-4471-08 | OFFSET FITTING TAIL RTR | Ansonia Rotorcraft | 20 | 2013-04-22 | 2013-07-23 | N | EAR99 | A66213 |
| J18029 | YM-7460-06 | TUBE ASSY HYD RETURN | Coldwater Flight Systems | 120 | 2013-06-09 | 2013-07-29 | N | EAR99 | C15949 |
| J18038 | YM-4471-12 | OFFSET FITTING MAIN RTR | Ansonia Rotorcraft | 24 | 2013-03-15 | 2013-08-13 | Y | ITAR | C15949 |
| J18046 | YM-1783-10 | TUBE ASSY FUEL DRAIN | Seabright Helicopters | 75 | 2013-06-10 | 2013-08-19 | N | 9A991.d | B78585 |
| J18048 | YM-4471-08 | OFFSET FITTING TAIL RTR | Ansonia Rotorcraft | 16 | 2013-05-20 | 2013-09-16 | N | EAR99 | C15949, B78585 |
| J18057 | YM-5112-12 | TEE FITTING | Merritt Aero Structures | 10 | 2013-05-15 | 2013-10-01 | N | 9A991.d | B72671, B69063 |
| J18064 | YM-4471-16 | OFFSET FITTING MAIN RTR | Ansonia Rotorcraft | 16 | 2013-07-05 | 2013-10-14 | Y | ITAR | B78585 |
| J18065 | YM-2393-08 | FLARELESS SLEEVE | Tolland Actuation | 8 | 2013-09-27 | 2013-11-11 | N | 9A991.d | H91034 |
| J18073 | YM-4471-16 | OFFSET FITTING MAIN RTR | Ansonia Rotorcraft | 12 | 2013-09-02 | 2013-11-13 | Y | ITAR | B16765 |
| J18078 | YM-3867-02 | QUICK DISCONNECT HALF | Seabright Helicopters | 20 | 2013-09-07 | 2013-11-18 | N | 9A991.d | H45769 |
| J18081 | YM-5328-06 | ELBOW FITTING 90 DEG | Ansonia Rotorcraft | 20 | 2013-08-03 | 2013-11-25 | N | EAR99 | C15949 |
| J18090 | YM-2627-02 | MANIFOLD BLOCK | Merritt Aero Structures | 30 | 2013-08-23 | 2013-11-28 | N | ITAR | C15949 |
| J18093 | YM-4471-08 | OFFSET FITTING TAIL RTR | Ansonia Rotorcraft | 12 | 2013-08-07 | 2013-12-27 | N | EAR99 | H45769, H94588 |
| J18096 | YM-4471-16 | OFFSET FITTING MAIN RTR | Ansonia Rotorcraft | 6 | 2013-08-22 | 2013-12-30 | Y | ITAR | T39551, K82111 |
| J18100 | YM-4471-12 | OFFSET FITTING MAIN RTR | Ansonia Rotorcraft | 60 | 2013-09-17 | 2014-01-01 | Y | ITAR | H12107 |
| J18104 | YM-4471-04 | OFFSET FITTING TAIL RTR | Ansonia Rotorcraft | 30 | 2013-08-16 | 2014-01-09 | N | EAR99 | H45769, H94588 |
| J18113 | YM-4370-10 | BOSS PLUG | Seabright Helicopters | 30 | 2013-11-02 | 2014-01-20 | N | 9A991.d | H68231, H45769 |
| J18122 | YM-4471-04 | OFFSET FITTING TAIL RTR | Ansonia Rotorcraft | 120 | 2013-10-02 | 2014-02-03 | N | EAR99 | H94588 |
| J18125 | YM-4471-16 | OFFSET FITTING MAIN RTR | Ansonia Rotorcraft | 30 | 2013-10-15 | 2014-02-06 | Y | ITAR | K82111 |
| J18129 | YM-5595-10 | TUBE ASSY FUEL DRAIN | Tolland Actuation | 24 | 2013-11-10 | 2014-02-20 | N | ITAR | H12107 |
| J18130 | YM-4471-08 | OFFSET FITTING TAIL RTR | Ansonia Rotorcraft | 4 | 2013-11-22 | 2014-03-07 | N | EAR99 | A45190 |
| J18137 | YM-2210-04 | CHECK VALVE BODY | Coldwater Flight Systems | 10 | 2013-12-08 | 2014-03-14 | N | 9A991.d | H91034 |
| J18138 | YM-5112-12 | TEE FITTING | Merritt Aero Structures | 4 | 2013-10-26 | 2014-04-07 | N | 9A991.d | A45190 |
| J18142 | YM-4471-12 | OFFSET FITTING MAIN RTR | Ansonia Rotorcraft | 75 | 2013-11-17 | 2014-04-09 | Y | ITAR | H12107, H91034 |
| J18148 | YM-5328-06 | ELBOW FITTING 90 DEG | Ansonia Rotorcraft | 16 | 2013-12-14 | 2014-04-14 | N | EAR99 | H91034 |
| J18155 | YM-3774-04 | MANIFOLD BLOCK | Coldwater Flight Systems | 24 | 2014-02-23 | 2014-04-21 | N | EAR99 | A66774 |
| J18157 | YM-3325-02 | CHECK VALVE BODY | Tolland Actuation | 4 | 2014-02-06 | 2014-05-12 | N | ITAR | A45190 |
| J18162 | YM-7022-06 | SERVO PORT ADAPTER | Ansonia Rotorcraft | 120 | 2013-12-17 | 2014-05-12 | N | EAR99 | H12107 |
| J18163 | YM-1783-10 | TUBE ASSY FUEL DRAIN | Seabright Helicopters | 16 | 2014-03-20 | 2014-05-19 | N | 9A991.d | B85252, H12107 |
| J18171 | YM-3288-10 | BANJO FITTING | Seabright Helicopters | 120 | 2014-01-16 | 2014-05-26 | N | 9A991.d | H68231, K82111 |
| J18175 | YM-3466-16 | RESTRICTOR BODY | Coldwater Flight Systems | 75 | 2014-03-15 | 2014-06-06 | N | 9A991.d | A66774 |
| J18176 | YM-3111-08 | TUBE ASSY HYD RETURN | Merritt Aero Structures | 40 | 2014-03-29 | 2014-06-09 | N | ITAR | H86634 |
| J18180 | YM-5112-06 | TEE FITTING | Merritt Aero Structures | 6 | 2013-12-29 | 2014-06-16 | N | 9A991.d | C95469 |
| J18189 | YM-3325-12 | CHECK VALVE BODY | Tolland Actuation | 75 | 2014-04-08 | 2014-06-26 | N | ITAR | K18298, C95469 |
| J18197 | YM-2210-04 | CHECK VALVE BODY | Coldwater Flight Systems | 12 | 2014-05-01 | 2014-06-30 | N | 9A991.d | B85252 |
| J18200 | YM-3288-10 | BANJO FITTING | Seabright Helicopters | 40 | 2014-04-01 | 2014-07-21 | N | 9A991.d | H86634 |
| J18206 | YM-3291-06 | QUICK DISCONNECT HALF | Merritt Aero Structures | 16 | 2014-06-02 | 2014-07-22 | N | ITAR | A45190, A76738 |
| J18213 | YM-2069-16 | CLAMP BLOCK | Merritt Aero Structures | 60 | 2014-06-13 | 2014-07-28 | N | 9A991.d | A66774, A76738 |
| J18222 | YM-4471-12 | OFFSET FITTING MAIN RTR | Ansonia Rotorcraft | 24 | 2014-05-26 | 2014-07-31 | Y | ITAR | K18298 |
| J18231 | YM-2393-04 | FLARELESS SLEEVE | Tolland Actuation | 20 | 2014-04-11 | 2014-08-06 | N | 9A991.d | K18298 |
| J18235 | YM-4471-16 | OFFSET FITTING MAIN RTR | Ansonia Rotorcraft | 75 | 2014-05-09 | 2014-08-11 | Y | ITAR | C95469 |
| J18236 | YM-1809-02 | SERVO PORT ADAPTER | Tolland Actuation | 16 | 2014-03-12 | 2014-08-14 | N | EAR99 | A45190, T12916 |
| J18238 | YM-3288-10 | BANJO FITTING | Seabright Helicopters | 40 | 2014-06-09 | 2014-09-01 | N | 9A991.d | A76738, C85899 |
| J18243 | YM-7976-08 | TUBE ASSY HYD PRESS | Merritt Aero Structures | 60 | 2014-06-14 | 2014-09-01 | N | 9A991.d | A66774 |
| J18246 | YM-3666-04 | TUBE ASSY HYD RETURN | Seabright Helicopters | 6 | 2014-07-14 | 2014-09-08 | N | ITAR | H86634 |
| J18252 | YM-2681-04 | FLARELESS SLEEVE | Coldwater Flight Systems | 12 | 2014-07-08 | 2014-09-08 | N | ITAR | H86634, C85899 |
| J18259 | YM-5399-02 | MANIFOLD BLOCK | Tolland Actuation | 8 | 2014-06-23 | 2014-09-09 | N | EAR99 | H94781 |
| J18265 | YM-4471-12 | OFFSET FITTING MAIN RTR | Ansonia Rotorcraft | 30 | 2014-07-29 | 2014-09-15 | Y | ITAR | H86634 |
| J18266 | YM-2681-04 | FLARELESS SLEEVE | Coldwater Flight Systems | 10 | 2014-06-01 | 2014-09-18 | N | ITAR | A75203 |
| J18270 | YM-1783-08 | TUBE ASSY FUEL DRAIN | Seabright Helicopters | 30 | 2014-06-15 | 2014-09-29 | N | 9A991.d | A21205, K18298 |
| J18277 | YM-4471-12 | OFFSET FITTING MAIN RTR | Ansonia Rotorcraft | 30 | 2014-08-14 | 2014-11-10 | Y | ITAR | A75203, A21205 |
| J18280 | YM-3030-02 | BOSS PLUG | Seabright Helicopters | 12 | 2014-10-08 | 2014-11-24 | N | 9A991.d | C85899, C98503 |
| J18289 | YM-4471-08 | OFFSET FITTING TAIL RTR | Ansonia Rotorcraft | 120 | 2014-10-26 | 2014-12-10 | N | EAR99 | T32554 |
| J18298 | YM-2904-10 | FLARELESS SLEEVE | Seabright Helicopters | 120 | 2014-10-02 | 2014-12-12 | N | 9A991.d | T78429 |
| J18302 | YM-2210-04 | CHECK VALVE BODY | Coldwater Flight Systems | 6 | 2014-09-22 | 2014-12-15 | N | 9A991.d | T32554 |
| J18307 | YM-4471-04 | OFFSET FITTING TAIL RTR | Ansonia Rotorcraft | 40 | 2014-07-24 | 2014-12-31 | N | EAR99 | C98503, T78429 |
| J18310 | YM-1783-10 | TUBE ASSY FUEL DRAIN | Seabright Helicopters | 60 | 2014-11-28 | 2015-01-13 | N | 9A991.d | H94781 |

… (447 more rows in the original file)

## 11\_Larkfield\_email\_2026-09-11.eml

[Open the file](inputs/11_Larkfield_email_2026-09-11.eml) · email, 2 KB

```
From: Gary Martin <gmartin@larkfieldcontent.com>
To: Judith Wood <jwood@yellowmillhyd.com>
Cc: Lawrence Wright <lwright@yellowmillhyd.com>, Otis Hart <ohart@yellowmillhyd.com>, Henry Hawkins <hhawkins@larkfieldcontent.com>
Date: Fri, 11 Sep 2026 15:42:00 -0400
Subject: RDMS: certificate and release 1.5.0

Judith,

Following our call this morning, here is where we stand on the closeout package we sent on Wednesday.

We would like the signed certificate by Friday, September 18. If it reaches us by then, we will credit $4,000 against the final invoice. The team rolls onto another client in October, and an early close helps us keep Henry on your account through go-live.

You asked what would happen if YMH wanted something corrected first. The next release is 1.5.0:

- Defects reported to Henry by noon on Wednesday, September 16 will be in 1.5.0. Anything later goes into 1.6.0, which is set for October 14.
- 1.5.0 goes onto the test site on Wednesday, September 23. As planned today it changes the load tool, the site columns and label mapping, the permission groups, the release workflow, and the retention and audit settings. It does not change search, scanning or hosting.
- Any records that need reloading would be reloaded on September 24 and 25. For that Henry needs the PlantFile record numbers, by type of problem, with the defect report. He cannot work from totals.
- The site is then recrawled over the weekend. Search will be complete by 8:00 a.m. on Monday, September 28.
- The disposition simulation runs overnight. Ask by 3:00 p.m. and the list is ready the next morning.
- A restore from the nightly backup needs one day's notice to Otis.

If the open points are only the ones on our punch list, I would suggest three repeat tests (SRCH-02, META-02 and WF-03) after go-live, about six hours of your team's time.

Henry and I are both available next week.

Regards,
Gary

Gary Martin
Project Manager
Larkfield Content Systems, LLC
Shelton, CT
```

## 12\_Cycle\_2\_planning\_sheet.xlsx

[Open the file](inputs/12_Cycle_2_planning_sheet.xlsx) · Excel workbook, 8 KB

**Sheet: Testers**

| YMH staff available for a second test cycle |   |   |   |
|---|---|---|---|
| Name | Account | Position | Part in the project so far |
| Kelly Wang | e1118 | Document Management Specialist | Wrote the UAT Plan. Approver for Quality in test workflows. |
| Duane Cunningham | e1042 | Document Control Supervisor | Drew up the record class to label mapping and the scan profiles with H. Hawkins. |
| Arthur Carr | e1187 | Quality Engineer | Pilot user. No configuration work. |
| Igor Banks | e1023 | Export Compliance Manager | Reviewed the role matrix. No configuration work. |
| Otis Hart | e1009 | IT Manager | Set up the Entra ID groups and site permissions with H. Hawkins; runs the backup service. |

**Sheet: Hours**

| Hours released for testing by day |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Agreed with department heads September 11, 2026. No hours can be released after October 9 (quarter-end inventory, then surveillance audit). |   |   |   |   |   |   |   |   |   |   |   |
| Tester | Mon 09/28 | Tue 09/29 | Wed 09/30 | Thu 10/01 | Fri 10/02 | Mon 10/05 | Tue 10/06 | Wed 10/07 | Thu 10/08 | Fri 10/09 | Total |
| Kelly Wang | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 2 | 38 |
| Duane Cunningham | 2 | 2 | 2 | 0 | 0 | 2 | 2 | 2 | 2 | 2 | 16 |
| Arthur Carr | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 18 |
| Igor Banks | 0 | 2 | 0 | 2 | 0 | 0 | 2 | 0 | 2 | 0 | 8 |
| Otis Hart | 0 | 2 | 0 | 0 | 2 | 2 | 0 | 2 | 2 | 0 | 10 |
| Total | 8 | 12 | 8 | 8 | 8 | 10 | 10 | 10 | 11 | 5 | 90 |

**Sheet: Dates and costs**

| Key dates |   |   |
|---|---|---|
| Cutover from PlantFile to RDMS takes one weekend, with live use from the Monday. (The October 1 date assumed a midweek cutover evening; Larkfield has since asked for a full weekend.) |   |   |
| Date | Event | Note |
| 2026-09-23 | Last day for a PlantFile extension order to reach Dunmore Software | Month-to-month extension: \$4,150 per calendar month, whole months only. |
| 2026-09-30 | PlantFile license and support term ends | Without an extension PlantFile is read-only from October 1: no new records or revisions. |
| 2026-10-01 | Planned go-live | Set by the Steering Committee in March. |
| 2026-10-06 | Shop and quality systems change freeze begins | Runs through Friday, October 23. No production system may be introduced or changed. |
| 2026-10-09 | Papers for the Steering Committee due, 4:00 p.m. | Committee meets Tuesday, October 13. |
| 2026-10-20 | AS9100 surveillance audit | October 20 to 22. |
