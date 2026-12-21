# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1\_RDMS\_Cycle1\_Results\_Workbook.xlsx

[Open the file](output/1_RDMS_Cycle1_Results_Workbook.xlsx) · Excel workbook, 385 KB

**Sheet: Summary**

| RDMS acceptance testing, Cycle 1: YMH determination of results |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Yellow Mill Hydraulics, Inc.  UAT Plan RM-UAT-01 Rev 2.  SOW LCS-2026-017.  Release tested: 1.4.0 to 1.4.2.  September 16, 2026 |   |   |   |   |   |   |
| Result: the exit criteria are not met. 21 of 51 tests passed (41.2%), against the 95% required. 4 of the 22 Critical tests passed. 17 defects of Severity 1 or 2 are open. |   |   |   |   |   |   |
| 1. Results |   |   |   |   |   |   |
|   | Pass | Fail | Inconclusive | Not run | Total | Pass rate, all tests |
| YMH: Critical | 4 | 10 | 8 | 0 | 22 | 0.1818 |
| YMH: Major | 10 | 3 | 4 | 4 | 21 | 0.4762 |
| YMH: Desirable | 7 | 0 | 0 | 1 | 8 | 0.875 |
| YMH: all tests | 21 | 13 | 12 | 5 | 51 | 0.4118 |
| Larkfield: all tests | 45 | 1 | 0 | 5 | 51 | 0.8824 |
| Larkfield reports 97.8%, which is 45 of the 46 tests it executed. The plan counts all 51 (Section 7), so its own figures give 88.2%. |   |   |   |   |   |   |
| 2. Exit criteria (plan, Section 7) |   |   |   |   |   |   |
| Criterion | Required | Found | Met? |   |   |   |
| Critical tests passed | 22 | 4 | No |   |   |   |
| Share of all 51 tests passed | 0.95 | 0.4118 | No |   |   |   |
| Severity 1 defects open | 0 | 9 | No |   |   |   |
| Severity 2 defects open | 0 | 8 | No |   |   |   |
| 3. Sheets in this workbook |   |   |   |   |   |   |
| Sheet | Use |   |   |   |   |   |
| Results | Each of the 51 tests: both results, reason, evidence |   |   |   |   |   |
| Defect log | 25 defects with severity, extent, correction and owner |   |   |   |   |   |
| Corrections | One row per record, with every correction it needs. Start here for the reload |   |   |   |   |   |
| L01 to L11, L16 | Records by type of problem, for load, label, hold, date and revision |   |   |   |   |   |
| L12 Disposition | The October 1 destruction list, each line checked |   |   |   |   |   |
| L13 ITAR access | Accounts to add and remove |   |   |   |   |   |
| L14, L15 | Office files to verify; illegible scans |   |   |   |   |   |
| 4. How the tests were judged |   |   |   |   |   |   |
| A result stands only if the run was made on the test site, by YMH staff, with an account that tests the requirement, and after the last release that changed the component. Where that was not so, the result is Inconclusive, even if what was seen was good. |   |   |   |   |   |   |
| Where a full comparison of the exports was possible it was made for every record, and it outweighs a sample. |   |   |   |   |   |   |
| MIG-04 is judged on its prescribed sample of 50 files; the 27 files cut off at 10 MB are counted under MIG-02. ESG-01 is judged on all 300 signed certificates in the load as well as the one uploaded by hand, because no other test covers signatures. |   |   |   |   |   |   |
| Items and records: RDMS counts items. A record loaded twice is one record and two items. |   |   |   |   |   |   |
| 5. Assumptions |   |   |   |   |   |   |
| Hold LH-2025-02 is read as written: every dash number of the part, every job, and every heat lot drawn for those jobs, even if the heat was also used for other parts. No hold is to be narrowed without written instruction from YMH. |   |   |   |   |   |   |
| Flight-safety status is taken from the job master extract. The 40-year period applies whenever the record was created, as the schedule says. |   |   |   |   |   |   |
| USML VIII(h) is treated as ITAR-controlled, since the category is part of the U.S. Munitions List. |   |   |   |   |   |   |
| The role matrix for SEC-01 was not among the files, so Section 4 of the plan was used. |   |   |   |   |   |   |
| The 180-day figure for Audit (Standard) is Microsoft's published default. The tenant's actual setting should be shown by screen capture. |   |   |   |   |   |   |
| Calibration, purchase and training records are judged on the dates and classes in PlantFile; no other source was available to check them. |   |   |   |   |   |   |

**Sheet: Results**

| Results by test: YMH determination beside Larkfield's |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One row per test in RM-UAT-01 Rev 2, Section 9. Results use the four terms in Section 5 of the plan. "Larkfield" is the last entry in the execution log. Numbers in brackets refer to the files supplied (02 = execution log, 05 = PlantFile export, and so on). Lists L01 to L16 are in this workbook. |   |   |   |   |   |   |   |   |   |   |
| Test | Rank | Requirement | Acceptance criterion | Larkfield | YMH | Reason | Evidence relied on | Runs | Defects | Cycle 2 |
| MIG-01 | Critical | Every record and revision held in PlantFile is carried into RDMS. | Each PlantFile record number is present in RDMS once. | Pass | Fail | 70 PlantFile records are not in RDMS and another 70 are in it twice. The two errors cancel, which is why the totals agree at 4,377. Every missing record has a double quote or a slash in its file name (for example 1/2"), and no record with such a name was loaded. All 70 duplicates are in Wave 2, the … | PlantFile export (05) against RDMS export (06), by record number. Lists L01, L02. | R-001 | D-08, D-09 | Repeat |
| MIG-02 | Critical | Migrated files are true copies of the PlantFile originals. | Values match. Scanned PDFs to which an OCR text layer is added on loading are excepted. | Pass with deviation | Fail | 2,368 values differ, and the plan excepts only scanned PDFs given a text layer (1,319 of them). Among the rest, 27 files were cut off at exactly 10,485,760 bytes (10 MB): every file over 10 MB in Wave 2. 44 digitally signed certificates were rewritten by the OCR step. The other 978 are Office … | SHA256 and Bytes in 05 and 06, with file type, Capture, DigSig, OCRLayer and LoadWave. Lists L03, L04, L14. | R-002 | D-02 (split), D-10, D-11, D-12 | Repeat |
| MIG-03 | Critical | ITAR-controlled records are held only in the ITAR libraries. | Every ITAR-controlled record is in an -ITAR library (Section 4). | Pass | Fail | 64 records (65 items) classed USML VIII(h) in PlantFile are ITAR-controlled but sit in ENG-GEN, MFG-GEN and QA-GEN, which are open to all staff. The routing rule recognizes only the value "ITAR". The log checked only records "classed ITAR". | ExportClass against Library in 06; job master (10) confirms the class. List L05. | R-020 | D-13 | Repeat |
| MIG-04 | Major | Migrated files open in the RDMS viewer or native application. | All 50 open and display complete. | Pass | Pass | 50 of 50 opened, and the audit log shows all 50. Two limits: no EXP-RESTR file was in the sample, and none of the 27 cut-off files (counted under MIG-02). | Sheet MIG-04; audit log (08), account e1187, Aug 26, 1:01 to 3:17 p.m. ET. | R-007 |   | Repeat (load tool changes) |
| MIG-05 | Major | Scanned records are legible. | Lot accepted under the sampling plan. | Pass | Fail | The lot is rejected. For 1,415 scanned records at Level II the code letter is K: inspect 125, accept on 2 defectives, reject on 3. Only 80 were inspected, and 3 were illegible; 45 more could not bring the count back to 2. 96.3% is not the criterion. The audit log shows no opening of these files in … | Sheet MIG-05; Capture = Scan in 05; ANSI/ASQ Z1.4 Tables I and II-A. List L15. | R-022 | D-22 | Left out |
| MIG-06 | Major | A delta load adds new and changed PlantFile records only. | 20 items updated or added; nothing else changes. | Not executed (blocked) | Not run | Connector not available. This load is also needed at cutover, to bring over everything added or changed in PlantFile since August 21. | Execution log (02), row 54. | None | D-24 | Run |
| META-01 | Critical | Every migrated record carries the retention label for its record class. | Label agrees with the retention schedule for every record. | Pass | Fail | The log checked only "labels present". 50 items (48 records) have no label; their PlantFile class is a former code, QC-1 or MC-1. A further 139 records (145 items) of flight-safety parts carry the 10-year label and should carry the 40-year one, because the schedule applies the flight-safety period … | RetentionLabel in 06 against RecordClass in 05, retention schedule and job master (10). Lists L06, L07. | R-021 | D-14, D-15 | Repeat |
| META-02 | Major | The revision level of each document is carried over. | Revision in RDMS equals revision in PlantFile for every record. | Pass with deviation | Fail | Revision is blank on 250 items (247 records, 67 of the items current) where PlantFile shows "-", the first release. The criterion is equality for every record. Not cosmetic: a blank cannot be told from a value that was never filled in. The file name carries rev0, so there is a workaround. | Rev in 05 against RevLevel in 06. List L11. | R-028 | D-04 | Repeat |
| META-03 | Critical | Trigger and approval dates are carried over and used correctly by RDMS. | Dates agree for every record. | Pass | Fail | The date text agrees, but RDMS acts on the wrong day. Dates were loaded as midnight UTC, which is the evening before in Eastern time. A trigger of July 1 is therefore read as June 30, in the previous fiscal year, and retention ends a year early. 60 records are affected; 23 of them are on the … | TriggerDate in 06 (T00:00:00Z) against RetentionStart in the simulation (07). List L10. | R-042 | D-16 | Repeat |
| META-04 | Major | Part, job and heat lot numbers are carried over exactly. | No differences, including leading characters and dashes. | Pass | Pass | No differences in part, job or heat lot number on any of the 4,377 items, compared as text so that leading characters and dashes count. | PartNo, JobNo, HeatLot in 05 and 06. | R-031 |   | Repeat (site columns change) |
| META-05 | Major | Required fields cannot be left empty when a document is filed. | RDMS refuses check-in and names the field, five of five. | Pass | Inconclusive | Run on August 26. Release 1.4.2 (September 2, 1:30 p.m. ET) re-provisioned the required-field settings on all content types, so the result does not describe the release offered for acceptance. | Execution log; audit log; Larkfield release history (03, section 4). | R-006 |   | Repeat |
| SEC-01 | Critical | Each role sees and edits only the libraries in the role matrix. | All 80 results agree with the role matrix. | Pass | Inconclusive | Run on August 25; release 1.4.2 rebuilt the reader and editor groups. Also, the matrix used is not on file, and the log does not fit Section 4 of the plan: test accounts were denied libraries open to all staff (shop floor: PUR; quality: ENG-GEN; engineering: QA-GEN, PUR, CAL), and the quality … | Audit log, Aug 25, 1:02 to 4:06 p.m. ET; access list (09); plan, Section 4. | R-005 |   | Repeat |
| SEC-02 | Critical | Shop-floor users cannot reach HR-restricted records. | No access by any route. | Pass | Inconclusive | Not run as a shop-floor user. The audit log shows Larkfield's administrator account, svc-lcs-admin, viewing the shop-floor page. No direct link and no search was tried. The September 8 access list shows no shop-floor account on HR-RESTR, which is encouraging but is not this test. | Audit log, Sep 2, 4:34 to 5:02 p.m. ET; access list (09). | R-025 |   | Repeat |
| SEC-03 | Critical | The ITAR libraries are open to U.S. persons with a need to know, and to a foreign person only where Export Compliance holds a current authorization. Those entitled can do their work. | Everyone entitled has access and nobody else does. | Pass | Fail | Both halves fail. (a) Two YMH accounts not entitled can open all three ITAR libraries through the group QA-Engineers, nested in YMH-ITAR-Readers; the run counted direct members only. (b) Seven entitled employees were removed on September 2, because the group was limited to U.S. citizens. ITAR … | Access list and personnel list (09), run Sep 8; AccessDenied entries in 08. List L13. | R-008, R-027 | D-03, D-19 | Repeat |
| SEC-04 | Critical | Records cannot be shared outside YMH. | Both refused. | Pass | Pass | File and folder both refused, after release 1.4.2. | Audit log, Sep 3, 9:28 and 9:34 a.m. ET. | R-029 |   | Repeat (groups change) |
| SEC-05 | Major | A disabled account cannot open RDMS. | Both refused. | Pass | Pass | Sign-in and saved link both refused. | Audit log, Sep 3, 10:03 and 10:11 a.m. ET. | R-030 |   | Repeat (groups change) |
| SEC-06 | Major | A change of group membership takes effect within 60 minutes. | Both effective within 60 minutes. | Pass | Pass | Added 3:14, effective by 3:31 p.m. (17 minutes). Removed 3:40, effective by 4:12 p.m. (32 minutes or less). | Audit log, Sep 2. | R-024 |   | Repeat (groups change) |
| WF-01 | Critical | A new or revised document is released only after Document Control and Quality approval, in that order. | Three of three follow the route; release only after both approvals. | Pass | Inconclusive | Run 12:10 to 1:05 p.m. ET on September 2. Release 1.4.2 went in at 1:30 p.m. the same day and rebuilt this flow with a parallel branch. Three later releases did go Document Control, then Quality, but none was run to show that the order is enforced. | Audit log, Sep 2 (runs), 17:30 UTC (deployment), Sep 3 and 4 (later releases). | R-023 |   | Repeat |
| WF-02 | Critical | An author cannot approve his or her own document. | Approval refused. | Pass | Inconclusive | Run on Larkfield's development site, /sites/ymh-rdms-dev, not on the test site. | Audit log, Sep 3, 1:03 to 1:20 p.m. ET: SiteUrl on all five entries. | R-034 |   | Repeat |
| WF-03 | Major | A rejected document returns to its author with the reviewer's comments. | Returned with comments, two of two. | Pass | Pass | Returned to the author at both steps, with comments, after release 1.4.2. Old logo on the e-mail is appearance only. | Audit log, Sep 3, 1:31 to 2:01 p.m. ET; tester's note for the comments. | R-035 | D-05 | Repeat (flow changes) |
| WF-04 | Critical | Release of a new revision withdraws the old one from shop-floor view. | Only Rev B visible; Rev A kept as superseded. | Pass | Pass | Rev B replaced Rev A in the shop-floor account's view. | Audit log, Sep 3, 2:12 to 2:46 p.m. ET; tester's note. | R-036 |   | Repeat (flow changes) |
| WF-05 | Major | Engineering changes are approved by Quality and Engineering in parallel. | Released only when both have approved. | Pass | Inconclusive | The log cites the audit log, but no entry for UAT-WF-05 exists on either site. The result cannot be traced. | Audit log, searched for the object and for Sep 3, 3:00 to 3:30 p.m. ET. | R-037 |   | Repeat |
| WF-06 | Major | An approval outstanding for three working days is escalated to the supervisor. | Supervisor notified. | Pass | Pass | The supervisor was notified when the timer ran out. The timer was shortened to 5 minutes and set back to three working days; both changes are logged. Counting of working days was not shown, so Cycle 2 uses the real timer. | Audit log, Sep 4, 1:03 to 1:31 p.m. ET. | R-046 |   | Repeat (flow changes) |
| WF-07 | Major | A document released with a future effective date stays hidden until that date. | Hidden on day one, visible on day two. | Not executed (not reached) | Not run | Not reached. | Execution log, row 55. | None |   | Run |
| RET-01 | Critical | New records are labeled automatically by record class. | Correct label within 24 hours, nine of nine. | Pass | Inconclusive | Run on August 27; release 1.4.2 republished the label policy with new auto-apply rules. The nine files also did not include an engineering or a training library. | Audit log, Aug 27; release history (03). | R-009 |   | Repeat |
| RET-02 | Critical | A declared record is locked against change and deletion. | Both refused. | Pass | Inconclusive | Tried as uat.shop01, which has read access only. Edit and Delete are not offered to a reader on any document, locked or not, so the lock itself was not tested. | Audit log, Sep 3, 3:45 p.m. ET; access list (09): uat.shop01 Read on QA-GEN. | R-038 |   | Repeat |
| RET-03 | Critical | Records under an active legal hold are never proposed for destruction. | No held record on the list. | Pass | Fail | 214 items (210 records) under an active hold are on the destruction list: 207 under LH-2025-02 and 7 under LH-2026-01. Holds came from the PlantFile flag, which covers only one dash number of the part on hold and no mill certificates. One record was checked. Of 842 records under active hold, 654 … | Simulation (07) against hold register and job master (10). Lists L08, L09, L12. | R-043 | D-17, D-18 | Repeat |
| RET-04 | Critical | RDMS proposes for destruction exactly those records whose retention has run out. | List agrees with the schedule. | Pass | Fail | Of 1,306 items listed, 1,040 are right and 266 (262 records) must not be destroyed: 214 on hold, 30 more flight-safety, 22 more a year early. 33 expired records are missing from the list. The 25 checked were all drawn from the list and all happened to be right. | 07 recalculated for every record from 05, 06 and 10. List L12. | R-044 | D-14 to D-18 | Repeat |
| RET-05 | Critical | Nothing is destroyed without a named reviewer's approval. | Three destroyed, two kept, reviewer named. | Pass | Pass | Three destroyed, two kept; reviewer e1042 named on each. | Audit log, Sep 4, 11:32 a.m. to 12:05 p.m. ET. | R-045 |   | Repeat (retention settings change) |
| RET-06 | Major | A destruction record is kept for each destroyed item. | Item, class, date and approver shown for each. | Not executed (blocked) | Not run | Logged as needing a live disposition batch. It can be run on the test site, with the items destroyed in RET-05. | Execution log, row 56. | None |   | Run |
| RET-07 | Major | A retention label cannot be removed or changed by a contributor. | Both refused. | Pass | Pass | Change and removal both refused to a contributor, after release 1.4.2. | Audit log, Sep 3, 4:13 and 4:18 p.m. ET. | R-039 |   | Repeat (retention settings change) |
| SRCH-01 | Major | A document is found by its number, part number or job number. | 40 of 40 on the first page of results. | Pass | Pass | 40 of 40 after release 1.4.1; 40 queries logged. No later change to search. | Audit log, Sep 1, 9:01 to 9:54 a.m. ET. | R-012, R-018 | D-06 | Carried forward |
| SRCH-02 | Major | The text of scanned records can be searched. | At least 38 of 40 found. | Fail | Inconclusive | 31 of 40 found, but run on September 1 while the site was still being indexed (completed September 2, 6:15 a.m. ET). All nine misses are Wave 3 records late in the load. The sample was all PDF: 114 scanned records (71 TIFF, 43 Word) have no text layer and were not represented. | Release history (03); sheet SRCH-02 against ItemId, LoadWave and OCRLayer in 06. List L16. | R-019 | D-01, D-23 | Repeat |
| SRCH-03 | Critical | Search never shows a user a record the user may not open. | None of the ten appears. | Pass | Inconclusive | Not run as a shop-floor user. All ten searches were made by Larkfield's administrator account through the shop-floor page. | Audit log, Sep 3, 10:32 to 10:57 a.m. ET. | R-032 |   | Repeat |
| SRCH-04 | Major | Search shows the current revision unless superseded revisions are asked for. | Current revision only, ten of ten. | Pass | Pass | Ten of ten; run as uat.shop01 after indexing finished. All ten documents have three or more revisions. | Audit log, Sep 3, 8:22 to 8:47 a.m. ET; revisions counted in 05. | R-026 |   | Carried forward |
| SRCH-05 | Desirable | Search results appear within five seconds. | 19 of 20 within five seconds. | Pass | Pass | 20 of 20; slowest 3.1 seconds. Run at 2:00 p.m., not mid-morning; the margin is wide enough to accept. | Audit log, Aug 31, 2:01 to 2:38 p.m. ET; tester's timings. | R-017 |   | Carried forward |
| SRCH-06 | Desirable | A user can save a search and receive alerts. | Alert within one day. | Not executed (not reached) | Not run | Not reached. | Execution log, row 57. | None |   | Left out |
| CAP-01 | Major | Barcode cover sheets index shop travelers on scanning. | 20 of 20 indexed to the right job. | Pass | Inconclusive | The first run failed, 16 of 20. The passing repeat was made by Larkfield: account hhawkins.lcs filed all 20 scans. Under Section 3 of the plan, YMH staff carry out acceptance tests. | Audit log, Aug 31, 8:42 to 9:47 a.m. ET. | R-010, R-013 | D-07 | Repeat |
| CAP-02 | Desirable | Blank pages are dropped on scanning. | Six dropped, 24 kept. | Pass | Pass | Six dropped, 24 kept. | Audit log, Aug 31, 10:04 a.m. ET; tester's count. | R-014 |   | Carried forward |
| CAP-03 | Desirable | The shop copiers scan directly to a library. | Three of three arrive. | Pass | Pass | Three of three arrived. | Audit log, Aug 31, 10:36 to 10:57 a.m. ET. | R-015 |   | Carried forward |
| CAP-04 | Desirable | E-mail can be filed from Outlook with its attachments. | Messages and attachments open from RDMS. | Pass | Pass | Three messages filed and opened with their attachments. | Audit log, Aug 31, 1:03 to 1:25 p.m. ET. | R-016 |   | Carried forward |
| ESG-01 | Critical | A digitally signed PDF keeps a valid signature after filing. | Signature valid. | Pass | Fail | The one certificate uploaded by hand kept its signature. But the OCR step rewrote 44 of the 300 signed certificates in the load, and a PDF altered after signing no longer carries a valid signature. | DigSig = Y, hash and OCRLayer in 05 and 06. List L04. | R-040 | D-11 | Repeat |
| ESG-02 | Major | Printed controlled copies show approver, date and meaning of approval. | All three shown. | Pass | Pass | Approver, date and meaning all printed in the footer. The print-out itself is not on file. | Tester's note. | R-041 |   | Repeat (flow changes) |
| AUD-01 | Critical | Views, downloads, edits and deletions are logged with user and time. | Four of four logged to the right account. | Pass | Pass | View, download, edit and deletion all logged to e1118. | Audit log, Sep 3, 11:13 to 11:40 a.m. ET. | R-033 |   | Repeat (audit settings change) |
| AUD-02 | Critical | The audit trail identifies the individual who approved each release. | Entry names the person who approved. | Pass | Fail | Both approvals are logged to svc-lcs-flow, the workflow's service account. The entries name the step, not the person. The same is true of all 15 approval entries in the log. | Audit log, Sep 4, 2:02 and 2:09 p.m. ET. | R-047 | D-20 | Repeat |
| AUD-03 | Major | Audit entries can be retrieved for at least three years (customer clause Q-14). | Three-year retrieval assured. | Pass | Fail | Audit (Standard) at default settings keeps entries for 180 days. Clause Q-14 asks for three years. Retrieving an 11-day-old entry shows nothing about three years. | Closeout package (03, section 3); Microsoft's published default for Audit (Standard). The tenant's setting is to be confirmed. | R-048 | D-21 | Repeat |
| OPS-01 | Critical | A lost record can be restored from backup with its metadata within eight business hours. | Restored to its library with metadata within eight business hours. | Pass | Inconclusive | The file was restored from the site recycle bin, not from backup. The backup was not used. | Audit log, Aug 28, 10:09 and 10:14 a.m. ET. | R-011 |   | Repeat |
| OPS-02 | Desirable | Files up to 250 MB can be filed. | Uploads and opens. | Pass | Pass | 250 MB file uploaded and opened. | Audit log, Aug 25, 9:06 and 9:14 a.m. ET. | R-003 |   | Carried forward |
| OPS-03 | Major | The shop floor can read current documents during an internet outage. | Ten of ten open from the offline copy. | Not executed (blocked) | Not run | Offline copy not configured on the kiosk. | Execution log, row 58. | None | D-25 | Run |
| OPS-04 | Desirable | RDMS displays correctly on the shop kiosks. | All six usable. | Pass | Pass | Six of six page types usable. | Audit log, Aug 25, 10:03 to 10:33 a.m. ET. | R-004 |   | Carried forward |
| RPT-01 | Desirable | The monthly filing report can be run by Document Control. | Totals by library agree with library counts. | Pass | Pass | Report run; totals agree. | Audit log, Sep 4, 3:06 p.m. ET; tester's note. | R-049 |   | Repeat (site columns change) |

**Sheet: Defect log**

| Defect log |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Severities as defined in Section 6 of the plan. D-01 to D-07 keep Larkfield's numbers; D-08 onward are new. Most serious first. "List" names the sheet with the records affected. |   |   |   |   |   |   |   |   |   |   |
| Defect | Test | Severity | Status | Description | Why this severity | Extent | List | Correction required | Owner | Note |
| D-03 | SEC-03 | 1 | Reopened | Two YMH accounts that are not entitled can open ENG-ITAR, MFG-ITAR and QA-ITAR through the nested group QA-Engineers. Larkfield administrator and service accounts also have full control or edit rights; no confirmation that their users are U.S. persons is on file. | Controlled information open to persons not entitled. | 2 accounts; 3 Larkfield accounts | L13 | Take the nested group out. Build the ITAR groups from YMH's entitlement list (L13), never from a citizenship field. Name each user of the Larkfield accounts and confirm U.S.-person status in writing. | Larkfield; YMH IT | Was closed by Larkfield. |
| D-08 | MIG-01 | 1 | Open | 70 engineering records (22 current, 48 superseded) were not loaded. Each file name has a double quote or a slash, which SharePoint does not allow. No load error was reported. | Records lost, if PlantFile is retired. | 70 records | L01 | Add a naming rule to the load tool (proposed names are in L01), keep the original name in a column, load the 70, and make the tool report every file it refuses. | Larkfield | New |
| D-10 | MIG-02 | 1 | Open | 27 files are cut off at 10,485,760 bytes. They are all of the files over 10 MB in Wave 2. Waves 1 and 3 are not affected. Four of the 27 are under an active hold. | Records altered. | 27 records | L03 | Correct the load tool for files over 10 MB; reload the 27; report size and hash for each file after loading. | Larkfield | New. Within D-02, closed by Larkfield. |
| D-11 | MIG-02, ESG-01 | 1 | Open | 44 digitally signed certificates of conformance had no text layer, and the OCR step rewrote them. A PDF altered after signing no longer carries a valid signature. 14 of the 44 are under an active hold. | Records altered. | 44 records | L04 | Exclude signed PDFs from OCR; reload the 44 from PlantFile. | Larkfield | New. Within D-02, closed by Larkfield. |
| D-13 | MIG-03 | 1 | Open | 64 records classed USML VIII(h) are ITAR-controlled but are in libraries open to all staff. The routing rule recognizes only the value "ITAR". | Controlled information disclosed. | 64 records (65 items) | L05 | Now: restrict the 65 items. In 1.5.0: route every USML value to the ITAR libraries; move the items. | Larkfield; YMH IT for the immediate restriction | New |
| D-15 | META-01, RET-04 | 1 | Open | 143 records of flight-safety parts, created before the 40-year classes existed, need the 40-year label. 139 carry the 10-year label and 4 carry none (those 4 are in L06). 101 items are on the destruction list for October 1. | Records destroyed up to 30 years early, if the list is run. | 139 records (145 items), and 4 in L06 | L07 | Set the labels in L07 and L06. Assign the label from the flight-safety flag in the job master, not from the PlantFile class code alone. | Larkfield, from YMH list | New. The PlantFile class codes predate the 40-year classes. |
| D-16 | META-03, RET-04 | 1 | Open | Dates were loaded as midnight UTC. In Eastern time that is the evening before, and RDMS acts on it. A July 1 trigger falls into the previous fiscal year and retention ends one year early. | Records destroyed a year early, if the list is run. | 3,533 items have the wrong date; 60 records (July 1 triggers) have the wrong retention end | L10 | Load trigger dates as date only, or as midnight Eastern. Correct all 3,533 items, then check the 60. | Larkfield | New |
| D-17 | RET-03, RET-04 | 1 | Open | 654 of the 842 records under active holds LH-2025-02 and LH-2026-01 are not held in RDMS. 214 items are on the destruction list for October 1. RDMS took its holds from the PlantFile HoldFlag field, which is not complete. | Legal duty to preserve breached, if the list is run. | 654 records (669 items) | L08 | Set holds from L08. From now on set them from the hold register, not from HoldFlag. Include the mill certificates and lab analyses of every heat listed. | Larkfield, from YMH list | New. LH-2026-01 was issued after the August 21 export. |
| D-21 | AUD-03 | 1 | Open | Audit entries are kept for 180 days, the default for Audit (Standard). Customer clause Q-14 asks for three years. | Contract duty breached. | All audit entries |   | Set an audit retention policy of at least three years (or a scheduled export to a controlled archive) and show the setting. Say whether further licenses are needed, and their cost. | Larkfield; YMH IT for licenses | New |
| D-01 | SRCH-02 | 2 | Open | Nine of 40 phrases not found. The test was run before indexing finished and all nine misses are late Wave 3 records, so the cause is probably the timing and not the OCR engine. | Required function not shown to work. | 9 records in the sample |   | No change to OCR settings until the test is repeated on a complete index. | Larkfield; YMH to retest | Larkfield proposed the punch list. Not accepted. |
| D-07 | CAP-01 | 2 | Reopened | Four of 20 barcodes misread on August 28. The correction in 1.4.1 was tested by Larkfield, not by YMH. | Required function not shown to work. | n/a |   | None, if YMH's repeat passes. | YMH to retest | Was closed by Larkfield. |
| D-09 | MIG-01 | 2 | Open | 70 records are in RDMS twice after Wave 2 was resumed. 24 duplicates are on the destruction list. In 45 of the pairs the export shows one hash but two different sizes, which cannot both be right. | Required function wrong; locked records cannot be tidied later by users. | 70 records (140 items) | L02 | Remove the second item of each pair after checking the first against PlantFile. Make the load tool safe to resume. Recompute size and hash for the 45 pairs and explain the difference. | Larkfield | New |
| D-14 | META-01, RET-04 | 2 | Open | 50 items have no retention label. Their PlantFile class is a former code (QC-1, MC-1) that the mapping does not know. | Required function missing. | 48 records (50 items) | L06 | Map QC-1 to QA-10 or QA-40 and MC-1 to MTL-10 or MTL-40, as listed. Map TR-2 as well. | Larkfield | New |
| D-19 | SEC-03 | 2 | Open | Seven entitled employees lost access to the ITAR libraries in release 1.4.2, because the group was limited to U.S. citizens. | Entitled staff cannot do their work. | 7 accounts | L13 | Restore the seven accounts in L13. | Larkfield; YMH IT | New. Caused by the fix for D-03. |
| D-20 | AUD-02 | 2 | Open | The audit trail records each approval under the service account svc-lcs-flow. It does not show who approved. | Required function missing. | All releases through the workflow |   | Record each approval under the approver's own account, or write the approver's identity into an audit entry that users cannot change. | Larkfield | New |
| D-24 | MIG-06 | 2 | Open | The PlantFile delta connector was not available. Without it, records added or changed since August 21 cannot be brought over at cutover. | Required function missing. | n/a |   | Deliver the connector to the test site by September 25. | Larkfield | New |
| D-25 | OPS-03 | 2 | Open | Offline library copy is not configured on the shop kiosks. | Required function missing. | Shop kiosks |   | Configure by September 25. Larkfield has said that 1.5.0 does not change hosting, so this needs its own date. | Larkfield; YMH IT | New |
| D-04 | META-02 | 3 | Open | Revision is blank on 250 items where PlantFile shows "-". | Required field wrong; the file name carries "rev0" as a workaround. | 247 records (250 items) | L11 | Load the value "-". | Larkfield | Larkfield: Severity 4, deferred. Raised to 3. |
| D-12 | MIG-02 | 3 | Open | 978 Office files differ from PlantFile. Properties written by SharePoint are the likely cause; unchanged content has not been shown. | Provisional severity, until content is compared. | 978 items | L14 | Compare document content with properties left out, and give YMH the result per file. | Larkfield, checked by YMH | Within D-02, closed by Larkfield. |
| D-18 | RET-03, RET-04 | 3 | Open | 66 records are still held under LH-2023-01, released November 14, 2025. 19 of them have expired and should be on the list. | Nothing is lost by keeping them; the list is wrong. | 66 records | L09 | Release the hold on these records. | Larkfield, from YMH list | New. PlantFile flag was still set on August 21. |
| D-22 | MIG-05 | 3 | Open | The lot of scanned records is rejected: three illegible in a sample of 80. It is not yet known whether the fault is in PlantFile's own scans. | Provisional severity. Workaround: rescan from paper where it exists. | 3 found; lot of 1,415 records | L15 | Compare the three with PlantFile. If PlantFile is no better, YMH plans an inspection and rescan of its own; if it is, Larkfield corrects the load. | YMH first | New |
| D-23 | SRCH-02 | 3 | Open | 114 scanned records are TIFF or Word files. The OCR step handles only PDF, so their text cannot be searched. | Records can still be found by number. | 114 records (117 items) | L16 | Make the text searchable during the September 24 to 25 reload, without altering the original file or adding a second item. | Larkfield | New |
| D-05 | WF-03 | 4 | Deferred | Rejection e-mail carries the old YMH logo. | Appearance only. | n/a |   | Correct when convenient. | Larkfield | Agreed as logged. |
| D-02 | MIG-02 | n/a | Closed: split | SHA-256 differs on 2,368 items. | Replaced by D-10, D-11 and D-12. The other 1,319 are scanned PDFs, which the plan excepts. | 2,368 items |   | See D-10, D-11, D-12. | n/a | Larkfield: Severity 4, closed. |
| D-06 | SRCH-01 | 2 | Closed | Part number not searchable. | Corrected in 1.4.1; repeat passed. | n/a |   | None. | n/a | Agreed as logged. |

**Sheet: Corrections**

| Corrections: one row per record, for Larkfield to work from |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1,363 records need at least one correction. Each column gives the value to set; blank means no change. Filter on a column to get the record numbers for one type of problem. The trigger date must be corrected on all 3,533 dated items; only the 60 July 1 records, where retention changes, are marked … |   |   |   |   |   |   |   |   |   |   |   |   |
| RecordNo | RDMS ItemId(s) | DocNo | PlantFile file name | Library now | Load or reload | Delete ItemId | Library to be | Label to be | Hold | Trigger date | Revision to be | No. of corrections |
| PF-100001 | 2001 | MDL-7976-08 | YM-7976-08\_MDL\_0.375IN TUBE ASSY HYD PRESS\_rev0.stp | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100002 | 2002 | DWG-5344-02P | YM-5344-02\_DWG\_1.000IN RESTRICTOR BODY\_rev0.pdf | ENG-ITAR |   |   |   |   |   |   | - | 1 |
| PF-100003 | 2003 | DWG-5344-02 | YM-5344-02\_DWG\_1.000IN RESTRICTOR BODY\_rev0.dwg | ENG-ITAR |   |   |   |   |   |   | - | 1 |
| PF-100004 | 2004 | MDL-5176-04 | YM-5176-04\_MDL\_1.000IN REDUCER\_rev0.stp | ENG-ITAR |   |   |   |   |   |   | - | 1 |
| PF-100005 | 2005 | SPC-5639-08 | YM-5639-08\_SPC\_0.250IN TUBE ASSY FUEL DRAIN\_rev0.pdf | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100006 | 2007 | MDL-2069-16 | YM-2069-16\_MDL\_0.750IN CLAMP BLOCK\_rev0.stp | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100007 | 2008 | SPC-1746-04 | YM-1746-04\_SPC\_0.375IN MANIFOLD BLOCK\_rev0.pdf | ENG-ITAR |   |   |   |   |   |   | - | 1 |
| PF-100008 | 2009 | DWG-5328-04 | YM-5328-04\_DWG\_0.375IN ELBOW FITTING 90 DEG\_rev0.dwg | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100009 | 2010 | DWG-5328-04P | YM-5328-04\_DWG\_0.375IN ELBOW FITTING 90 DEG\_rev0.pdf | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100010 | 2011 | SPC-7460-12 | YM-7460-12\_SPC\_0.250IN TUBE ASSY HYD RETURN\_rev0.pdf | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100011 | 2013 | DWG-6704-16 | YM-6704-16\_DWG\_1.000IN SWIVEL FITTING\_rev0.dwg | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100012 | 2014 | DWG-6704-16P | YM-6704-16\_DWG\_1.000IN SWIVEL FITTING\_rev0.pdf | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100013 | 2016 | MDL-2764-06 | YM-2764-06\_MDL\_0.500IN TUBE ASSY HYD PRESS\_rev0.stp | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100017 | 2021 | MDL-7090-04 | YM-7090-04\_MDL\_0.375IN TEE FITTING\_rev0.stp | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100018 | 2022 | MTR-C15949 | MTR-C15949\_mill\_cert.pdf | QA-GEN |   |   |   | MTL-40 | Set LH-2025-02 |   |   | 2 |
| PF-100019 | 2023 | DWG-3666-04 | YM-3666-04\_DWG\_0.250IN TUBE ASSY HYD RETURN\_rev0.dwg | ENG-ITAR |   |   |   |   |   |   | - | 1 |
| PF-100020 | 2024 | DWG-3666-04P | YM-3666-04\_DWG\_0.250IN TUBE ASSY HYD RETURN\_rev0.pdf | ENG-ITAR |   |   |   |   |   |   | - | 1 |
| PF-100023 | 2028 | MDL-5732-16 | YM-5732-16\_MDL\_1.000IN BOSS PLUG\_rev0.stp | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100024 | 2029 | DWG-7976-16P | YM-7976-16\_DWG\_0.250IN TUBE ASSY HYD PRESS\_rev0.pdf | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100026 | 2031 | DWG-7976-16 | YM-7976-16\_DWG\_0.250IN TUBE ASSY HYD PRESS\_rev0.dwg | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100029 | 2034 | PO-61125 | PO-61125.docx | PUR | Make text searchable |   |   |   | Set LH-2025-02 |   |   | 2 |
| PF-100030 | 2035 | DWG-2904-16P | YM-2904-16\_DWG\_0.750IN FLARELESS SLEEVE\_rev0.pdf | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100031 | 2036 | DWG-2904-16 | YM-2904-16\_DWG\_0.750IN FLARELESS SLEEVE\_rev0.dwg | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100032 | 2037 | MTR-A66213 | MTR-A66213\_mill\_cert.pdf | QA-GEN |   |   |   |   | Set LH-2025-02 |   |   | 1 |
| PF-100033 | 2038 | MTL-T30207 | MTL-T30207\_lab\_analysis.pdf | QA-GEN |   |   |   | MTL-40 |   |   |   | 1 |
| PF-100034 | 2039 | MTR-T30207 | MTR-T30207\_mill\_cert.pdf | QA-GEN |   |   |   | MTL-40 |   |   |   | 1 |
| PF-100035 | 2040 | DWG-6896-02 | YM-6896-02\_DWG\_0.500IN MANIFOLD BLOCK\_rev0.dwg | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100036 | 2041 | DWG-6896-02P | YM-6896-02\_DWG\_0.500IN MANIFOLD BLOCK\_rev0.pdf | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100037 | 2043 | DWG-3325-12 | YM-3325-12\_DWG\_0.500IN CHECK VALVE BODY\_rev0.dwg | ENG-ITAR |   |   |   |   |   |   | - | 1 |
| PF-100038 | 2045 | DWG-3325-12P | YM-3325-12\_DWG\_0.500IN CHECK VALVE BODY\_rev0.pdf | ENG-ITAR |   |   |   |   |   |   | - | 1 |
| PF-100041 | 2050 | SPC-5639-06 | YM-5639-06\_SPC\_0.375IN TUBE ASSY FUEL DRAIN\_rev0.pdf | ENG-GEN |   |   | ENG-ITAR |   |   |   | - | 2 |
| PF-100042 | 2051 | PO-61077 | PO-61077.docx | PUR | Make text searchable |   |   |   |   |   |   | 1 |
| PF-100043 | 2052 | MTR-B69063 | MTR-B69063\_mill\_cert.tif | QA-GEN | Make text searchable |   |   |   |   |   |   | 1 |
| PF-100045 | 2054 | MDL-6704-16 | YM-6704-16\_MDL\_1.000IN SWIVEL FITTING\_rev0.stp | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100046 | 2056 | MTR-B78585 | MTR-B78585\_mill\_cert.pdf | QA-GEN |   |   |   | MTL-40 | Set LH-2025-02 |   |   | 2 |
| PF-100049 | 2060 | DWG-5639-08P | YM-5639-08\_DWG\_0.250IN TUBE ASSY FUEL DRAIN\_rev0.pdf | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100050 | 2062 | DWG-5639-08 | YM-5639-08\_DWG\_0.250IN TUBE ASSY FUEL DRAIN\_rev0.dwg | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100056 | 2069 | PO-61149 | PO-61149.docx | PUR | Make text searchable |   |   |   |   |   |   | 1 |
| PF-100061 | 2075 | FAI-18013 | FAI-18013\_YM-2764-06.pdf | QA-GEN |   |   |   | QA-40 |   |   |   | 1 |
| PF-100062 | 2077 | COC-18013 | COC-18013.pdf | QA-GEN |   |   |   | QA-40 |   |   |   | 1 |
| PF-100063 | 2079 | TRV-18013 | TRV-18013\_YM-2764-06.pdf | MFG-GEN |   |   |   | MFG-40 |   |   |   | 1 |
| PF-100065 | 2081 | FIR-18013 | FIR-18013\_YM-2764-06.pdf | QA-GEN |   |   |   | QA-40 |   |   |   | 1 |
| PF-100068 | 2084 | FIR-18022 | FIR-18022\_YM-4471-08.pdf | QA-GEN |   |   |   | QA-10 |   |   |   | 1 |
| PF-100071 | 2089 | MDL-3030-04 | YM-3030-04\_MDL\_0.375IN BOSS PLUG\_rev0.stp | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100076 | 2095 | PO-61203 | PO-61203.docx | PUR | Make text searchable |   |   |   | Set LH-2025-02 |   |   | 2 |
| PF-100078 | 2098 | MTR-H94588 | MTR-H94588\_mill\_cert.pdf | QA-GEN |   |   |   | MTL-10 | Set LH-2025-02 |   |   | 2 |
| PF-100079 | 2099 | MTR-H45769 | MTR-H45769\_mill\_cert.pdf | QA-GEN |   |   |   |   | Set LH-2025-02 |   |   | 1 |
| PF-100080 | 2100 | MDL-5639-08 | YM-5639-08\_MDL\_0.250IN TUBE ASSY FUEL DRAIN\_rev0.stp | ENG-GEN |   |   |   |   |   |   | - | 1 |
| PF-100081 | 2102 | FIR-18038 | FIR-18038\_YM-4471-12.pdf | QA-ITAR |   |   |   | QA-40 | Set LH-2025-02 |   |   | 2 |
| PF-100082 | 2103 | TRV-18038 | TRV-18038\_YM-4471-12.pdf | MFG-ITAR |   |   |   | MFG-40 | Set LH-2025-02 |   |   | 2 |
| PF-100083 | 2104 | EXS-18038 | EXS-18038\_shipping\_record.pdf | EXP-RESTR |   |   |   |   | Set LH-2025-02 |   |   | 1 |
| PF-100085 | 2106 | COC-18038 | COC-18038.pdf | QA-ITAR |   |   |   | QA-40 | Set LH-2025-02 |   |   | 2 |
| PF-100098 | 2121 | MTR-K82111 | MTR-K82111\_mill\_cert.pdf | QA-GEN |   |   |   | MTL-40 | Set LH-2025-02 |   |   | 2 |
| PF-100099 | 2122 | MTR-T39551 | MTR-T39551\_mill\_cert.tif | QA-GEN | Make text searchable |   |   | MTL-40 | Set LH-2025-02 |   |   | 3 |
| PF-100100 | 2123 | MTL-K82111 | MTL-K82111\_lab\_analysis.pdf | QA-GEN |   |   |   | MTL-40 | Set LH-2025-02 |   |   | 2 |
| PF-100102 | 2126 | PO-61323 | PO-61323.pdf | PUR |   |   |   |   | Set LH-2025-02 |   |   | 1 |
| PF-100104 | 2128 | MTR-B16765 | MTR-B16765\_mill\_cert.pdf | QA-GEN |   |   |   | MTL-40 | Set LH-2025-02 |   |   | 2 |

… (1,306 more rows in the original file)

**Sheet: L01 Missing**

| L01  Records in PlantFile that are not in RDMS |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| D-08, MIG-01. 70 records. The proposed names follow the style already used for other drawings (0.500IN for 1/2"). |   |   |   |   |   |   |   |   |   |   |
| RecordNo | DocNo | Rev | Status | Part | Export class | Load to | PlantFile file name | Proposed RDMS file name | Bytes | PlantFile SHA-256 |
| PF-100107 | DWG-2681-04P | - | Superseded | YM-2681-04 | ITAR | ENG-ITAR | YM-2681-04\_DWG\_1/2" FLARELESS SLEEVE\_rev0.pdf | YM-2681-04\_DWG\_0.500IN FLARELESS SLEEVE\_rev0.pdf | 1970518 | 1d0b970e14674a22b873547a47ea8332ec18e0240c333085381aee3c1a4e1e57 |
| PF-100109 | DWG-2681-04 | - | Superseded | YM-2681-04 | ITAR | ENG-ITAR | YM-2681-04\_DWG\_1/2" FLARELESS SLEEVE\_rev0.dwg | YM-2681-04\_DWG\_0.500IN FLARELESS SLEEVE\_rev0.dwg | 3377264 | 0bfc80dae33a53ef5fdedeabe86c23d21197160a3c1b8a94e57b7356fb8c9c77 |
| PF-100246 | MDL-3774-04 | - | Superseded | YM-3774-04 | EAR99 | ENG-GEN | YM-3774-04\_MDL\_1/4" MANIFOLD BLOCK\_rev0.stp | YM-3774-04\_MDL\_0.250IN MANIFOLD BLOCK\_rev0.stp | 3829831 | 12f8051418fd265a8c04de3d91da20952f25a56e69b8c33c4eb36acabf9a50ad |
| PF-100278 | DWG-2681-04P | A | Superseded | YM-2681-04 | ITAR | ENG-ITAR | YM-2681-04\_DWG\_1/2" FLARELESS SLEEVE\_revA.pdf | YM-2681-04\_DWG\_0.500IN FLARELESS SLEEVE\_revA.pdf | 912337 | 595ae15b88adbde446d8995e41de8f23065f4ad0ec828dfdfdde2217e64d0a9b |
| PF-100279 | DWG-2681-04 | A | Superseded | YM-2681-04 | ITAR | ENG-ITAR | YM-2681-04\_DWG\_1/2" FLARELESS SLEEVE\_revA.dwg | YM-2681-04\_DWG\_0.500IN FLARELESS SLEEVE\_revA.dwg | 7738252 | 7b705f17d4324ed367bc68ccb31775102e827d625311431bff2fee0e04d3029a |
| PF-100337 | MDL-5732-06 | - | Superseded | YM-5732-06 | 9A991.d | ENG-GEN | YM-5732-06\_MDL\_1/2" BOSS PLUG\_rev0.stp | YM-5732-06\_MDL\_0.500IN BOSS PLUG\_rev0.stp | 7073338 | 245d3f7e552ed5a1b3b806029c079d2fd57c3b0c46b78dc90a05620917ce4920 |
| PF-100483 | MDL-3774-04 | A | Superseded | YM-3774-04 | EAR99 | ENG-GEN | YM-3774-04\_MDL\_1/4" MANIFOLD BLOCK\_revA.stp | YM-3774-04\_MDL\_0.250IN MANIFOLD BLOCK\_revA.stp | 1661432 | b6700ddc451d4eff9bb0443a7e5b1987b5349b5de7fa73e6ad9eec2ffff07acb |
| PF-100500 | DWG-2681-04P | B | Current | YM-2681-04 | ITAR | ENG-ITAR | YM-2681-04\_DWG\_1/2" FLARELESS SLEEVE\_revB.pdf | YM-2681-04\_DWG\_0.500IN FLARELESS SLEEVE\_revB.pdf | 2178981 | 484c3045fc0885613956ef8963b8adf612aa8c8a6d46b5adf2a19f5b77ec0236 |
| PF-100501 | DWG-2681-04 | B | Current | YM-2681-04 | ITAR | ENG-ITAR | YM-2681-04\_DWG\_1/2" FLARELESS SLEEVE\_revB.dwg | YM-2681-04\_DWG\_0.500IN FLARELESS SLEEVE\_revB.dwg | 2424498 | 7f13067ae56e9f87be91ab3378cde8447b4e465166bee98969d1884e42f7414b |
| PF-100509 | MDL-5732-06 | A | Superseded | YM-5732-06 | 9A991.d | ENG-GEN | YM-5732-06\_MDL\_1/2" BOSS PLUG\_revA.stp | YM-5732-06\_MDL\_0.500IN BOSS PLUG\_revA.stp | 3709320 | 9cfb4c0c972f09ec7b88662af0a493206a546224180459609ef6bbf1a503db87 |
| PF-100596 | SPC-3774-04 | - | Superseded | YM-3774-04 | EAR99 | ENG-GEN | YM-3774-04\_SPC\_1/4" MANIFOLD BLOCK\_rev0.pdf | YM-3774-04\_SPC\_0.250IN MANIFOLD BLOCK\_rev0.pdf | 1916771 | b9a95aeed8c18b6d4d16986686366a44a37068ef9bc6deff1c7fd122d4379deb |
| PF-100743 | SPC-3774-04 | A | Superseded | YM-3774-04 | EAR99 | ENG-GEN | YM-3774-04\_SPC\_1/4" MANIFOLD BLOCK\_revA.pdf | YM-3774-04\_SPC\_0.250IN MANIFOLD BLOCK\_revA.pdf | 2140432 | f56c964f7f19a954e8af92153ef85410ccf9e29d7cb23793eef0ae07a3282047 |
| PF-100805 | MDL-3867-10 | - | Superseded | YM-3867-10 | 9A991.d | ENG-GEN | YM-3867-10\_MDL\_1/4" QUICK DISCONNECT HALF\_rev0.stp | YM-3867-10\_MDL\_0.250IN QUICK DISCONNECT HALF\_rev0.stp | 8502287 | 1da0ee6fb378b65062ced4f47ad4e9f9a42b0d4f5319165f4935ae4e1fc8570d |
| PF-100862 | MDL-3774-04 | B | Current | YM-3774-04 | EAR99 | ENG-GEN | YM-3774-04\_MDL\_1/4" MANIFOLD BLOCK\_revB.stp | YM-3774-04\_MDL\_0.250IN MANIFOLD BLOCK\_revB.stp | 1652801 | a279aafa9cdf8aedd0f2956007daba50eabb5e788a7359012aa9ba6b17098846 |
| PF-100879 | MDL-3867-10 | A | Superseded | YM-3867-10 | 9A991.d | ENG-GEN | YM-3867-10\_MDL\_1/4" QUICK DISCONNECT HALF\_revA.stp | YM-3867-10\_MDL\_0.250IN QUICK DISCONNECT HALF\_revA.stp | 4792364 | 1ff43592bbe9b0adce96523b674a07767ff35a03688e97f79d54a7c5096d460e |
| PF-100887 | MDL-5732-06 | B | Current | YM-5732-06 | 9A991.d | ENG-GEN | YM-5732-06\_MDL\_1/2" BOSS PLUG\_revB.stp | YM-5732-06\_MDL\_0.500IN BOSS PLUG\_revB.stp | 3876725 | ac4ef84c1d1b323b1bb173b31e6da965f5270f8d2f5aae709835960c026d31b8 |
| PF-101164 | SPC-3774-04 | B | Superseded | YM-3774-04 | EAR99 | ENG-GEN | YM-3774-04\_SPC\_1/4" MANIFOLD BLOCK\_revB.pdf | YM-3774-04\_SPC\_0.250IN MANIFOLD BLOCK\_revB.pdf | 1277867 | 6098a4bbaa2f0b7cde30fd494f5afa2764f9a6cda775f1eaa20e91aa21cb9102 |
| PF-101196 | MDL-3867-10 | B | Current | YM-3867-10 | 9A991.d | ENG-GEN | YM-3867-10\_MDL\_1/4" QUICK DISCONNECT HALF\_revB.stp | YM-3867-10\_MDL\_0.250IN QUICK DISCONNECT HALF\_revB.stp | 2583437 | e55d38263c4bfee73669009d116efd07ef7aed3fbd29a29f83e445dadee25b2f |
| PF-101237 | SPC-5732-06 | - | Superseded | YM-5732-06 | 9A991.d | ENG-GEN | YM-5732-06\_SPC\_1/2" BOSS PLUG\_rev0.pdf | YM-5732-06\_SPC\_0.500IN BOSS PLUG\_rev0.pdf | 1984334 | f45cf8ecdbba7124b0a4cb731a251c49f37637f8eb5ae95ff6142a5154e396be |
| PF-101328 | SPC-3774-04 | C | Current | YM-3774-04 | EAR99 | ENG-GEN | YM-3774-04\_SPC\_1/4" MANIFOLD BLOCK\_revC.pdf | YM-3774-04\_SPC\_0.250IN MANIFOLD BLOCK\_revC.pdf | 661135 | 1c84f9f6dd3f56bc8094f03afa15593bc0fd49eccceefa4a0713b4a6989637b3 |
| PF-101443 | DWG-6108-16 | - | Superseded | YM-6108-16 | EAR99 | ENG-GEN | YM-6108-16\_DWG\_3/8" TUBE ASSY HYD PRESS\_rev0.dwg | YM-6108-16\_DWG\_0.375IN TUBE ASSY HYD PRESS\_rev0.dwg | 3966630 | ac1f32739e0f6b61d1a2ecf8e529bd7ffc17ffa644c324c179ab5237324cd4f3 |
| PF-101444 | DWG-6108-16P | - | Superseded | YM-6108-16 | EAR99 | ENG-GEN | YM-6108-16\_DWG\_3/8" TUBE ASSY HYD PRESS\_rev0.pdf | YM-6108-16\_DWG\_0.375IN TUBE ASSY HYD PRESS\_rev0.pdf | 2358057 | 18d18b06a6b7e3d7b479a03bb88797414c7392e59401e1e2cf44debd7095f3c7 |
| PF-101479 | DWG-5732-06P | - | Superseded | YM-5732-06 | 9A991.d | ENG-GEN | YM-5732-06\_DWG\_1/2" BOSS PLUG\_rev0.pdf | YM-5732-06\_DWG\_0.500IN BOSS PLUG\_rev0.pdf | 300636 | 5e16b5961c1e54c43d323c08459350c5dacc6a3f0e365b935aac20725ecb9519 |
| PF-101482 | DWG-5732-06 | - | Superseded | YM-5732-06 | 9A991.d | ENG-GEN | YM-5732-06\_DWG\_1/2" BOSS PLUG\_rev0.dwg | YM-5732-06\_DWG\_0.500IN BOSS PLUG\_rev0.dwg | 3257911 | 02792f584e644aac99f70d10b3caab4fc136d238c361fb0de7f6c15efdb85cc2 |
| PF-101591 | SPC-5732-06 | A | Superseded | YM-5732-06 | 9A991.d | ENG-GEN | YM-5732-06\_SPC\_1/2" BOSS PLUG\_revA.pdf | YM-5732-06\_SPC\_0.500IN BOSS PLUG\_revA.pdf | 876934 | b83cfdf3c39287b029ba473392bb358c73d16415ec77e6932fdb2add4e3eb0b5 |
| PF-101592 | DWG-3774-04P | - | Current | YM-3774-04 | EAR99 | ENG-GEN | YM-3774-04\_DWG\_1/4" MANIFOLD BLOCK\_rev0.pdf | YM-3774-04\_DWG\_0.250IN MANIFOLD BLOCK\_rev0.pdf | 2142163 | cdfdae6b23b60bc495283796a6d7d559ace9c8f08e1f41fdf3a7d167008ef7af |
| PF-101594 | DWG-3774-04 | - | Current | YM-3774-04 | EAR99 | ENG-GEN | YM-3774-04\_DWG\_1/4" MANIFOLD BLOCK\_rev0.dwg | YM-3774-04\_DWG\_0.250IN MANIFOLD BLOCK\_rev0.dwg | 7166723 | faf31f8c3ddaf68e9007081f820c52f8453435a7cfd2d52deaf651d22625b619 |
| PF-101644 | MDL-7022-06 | - | Superseded | YM-7022-06 | EAR99 | ENG-GEN | YM-7022-06\_MDL\_1/4" SERVO PORT ADAPTER\_rev0.stp | YM-7022-06\_MDL\_0.250IN SERVO PORT ADAPTER\_rev0.stp | 8896006 | 0dd828a7cbe3d6b6873f15711580d65adb5fed99493163fbaad36322d731a52f |
| PF-101675 | SPC-5732-06 | B | Superseded | YM-5732-06 | 9A991.d | ENG-GEN | YM-5732-06\_SPC\_1/2" BOSS PLUG\_revB.pdf | YM-5732-06\_SPC\_0.500IN BOSS PLUG\_revB.pdf | 1193109 | 1709837c0e71d3378292fef652640db04ee85cf3b4af4949f8b50ffee0a821eb |
| PF-101697 | DWG-6108-16P | A | Superseded | YM-6108-16 | EAR99 | ENG-GEN | YM-6108-16\_DWG\_3/8" TUBE ASSY HYD PRESS\_revA.pdf | YM-6108-16\_DWG\_0.375IN TUBE ASSY HYD PRESS\_revA.pdf | 673055 | 27431bf4f3b1d4dc6da87964aff56d61951a116c3e6848688d888db47e676e51 |
| PF-101698 | DWG-6108-16 | A | Superseded | YM-6108-16 | EAR99 | ENG-GEN | YM-6108-16\_DWG\_3/8" TUBE ASSY HYD PRESS\_revA.dwg | YM-6108-16\_DWG\_0.375IN TUBE ASSY HYD PRESS\_revA.dwg | 6858561 | e2e134793cedc02e918710c33d2caf571b105ca0d808e404b7d67c6da4eed747 |
| PF-101739 | SPC-2681-04 | - | Superseded | YM-2681-04 | ITAR | ENG-ITAR | YM-2681-04\_SPC\_1/2" FLARELESS SLEEVE\_rev0.pdf | YM-2681-04\_SPC\_0.500IN FLARELESS SLEEVE\_rev0.pdf | 1963864 | 42b11d0512f7de282544dea640901c567180b924484f5206c2e763ec1ab213fc |
| PF-101742 | DWG-7022-06P | - | Superseded | YM-7022-06 | EAR99 | ENG-GEN | YM-7022-06\_DWG\_1/4" SERVO PORT ADAPTER\_rev0.pdf | YM-7022-06\_DWG\_0.250IN SERVO PORT ADAPTER\_rev0.pdf | 685212 | e22dfbb88397ea0bb0bd94ba8275b28d388e596e10fc6208129db6af5821aa58 |
| PF-101743 | MDL-7022-06 | A | Superseded | YM-7022-06 | EAR99 | ENG-GEN | YM-7022-06\_MDL\_1/4" SERVO PORT ADAPTER\_revA.stp | YM-7022-06\_MDL\_0.250IN SERVO PORT ADAPTER\_revA.stp | 1898973 | 8f263ca572103801a6d077ddfc9238d101a31857fb45e5355742a73072e51be9 |
| PF-101744 | DWG-7022-06 | - | Superseded | YM-7022-06 | EAR99 | ENG-GEN | YM-7022-06\_DWG\_1/4" SERVO PORT ADAPTER\_rev0.dwg | YM-7022-06\_DWG\_0.250IN SERVO PORT ADAPTER\_rev0.dwg | 7627556 | 5186ebbe8b942569e9ef3484e36b950feda2403910d5e62fe1fffa71d6ad9f10 |
| PF-101767 | DWG-5732-06 | A | Superseded | YM-5732-06 | 9A991.d | ENG-GEN | YM-5732-06\_DWG\_1/2" BOSS PLUG\_revA.dwg | YM-5732-06\_DWG\_0.500IN BOSS PLUG\_revA.dwg | 7162465 | 5c0aec402d4cd79b518a029242788d44edd8bb789c239028647e0064c890efff |
| PF-101768 | DWG-5732-06P | A | Superseded | YM-5732-06 | 9A991.d | ENG-GEN | YM-5732-06\_DWG\_1/2" BOSS PLUG\_revA.pdf | YM-5732-06\_DWG\_0.500IN BOSS PLUG\_revA.pdf | 1309705 | 9a80dfd946b6f9147cb49bd429ad97af7012306d28c2584b63ddcf4054c80b27 |
| PF-101841 | SPC-2681-04 | A | Superseded | YM-2681-04 | ITAR | ENG-ITAR | YM-2681-04\_SPC\_1/2" FLARELESS SLEEVE\_revA.pdf | YM-2681-04\_SPC\_0.500IN FLARELESS SLEEVE\_revA.pdf | 1305406 | 6c93bbd8d091931c76e83fc7e888fcf5e42dbcd7dca3228efcf86287b064a1c3 |
| PF-101865 | MDL-7022-06 | B | Current | YM-7022-06 | EAR99 | ENG-GEN | YM-7022-06\_MDL\_1/4" SERVO PORT ADAPTER\_revB.stp | YM-7022-06\_MDL\_0.250IN SERVO PORT ADAPTER\_revB.stp | 4070599 | dcc110d175b490ab5f53f76fc9098d6267c66c188759b8276f6a6cc95bfbacac |
| PF-101877 | SPC-5732-06 | C | Superseded | YM-5732-06 | 9A991.d | ENG-GEN | YM-5732-06\_SPC\_1/2" BOSS PLUG\_revC.pdf | YM-5732-06\_SPC\_0.500IN BOSS PLUG\_revC.pdf | 356035 | 59e21bb2ddfd3cc5d92df2b996c08d188dc84fddf30b38966c095368cf8a440d |
| PF-101881 | DWG-5732-06 | B | Current | YM-5732-06 | 9A991.d | ENG-GEN | YM-5732-06\_DWG\_1/2" BOSS PLUG\_revB.dwg | YM-5732-06\_DWG\_0.500IN BOSS PLUG\_revB.dwg | 2457645 | fcd2b5719be4759ed55dca0f704ea598af9ce080d6f3eba50da43f1082e67ce3 |
| PF-101882 | DWG-5732-06P | B | Current | YM-5732-06 | 9A991.d | ENG-GEN | YM-5732-06\_DWG\_1/2" BOSS PLUG\_revB.pdf | YM-5732-06\_DWG\_0.500IN BOSS PLUG\_revB.pdf | 657645 | 7d391c41bb32d41df64c09ad7db51d7e69b4a0c7ce740ccfacde0559728c2a22 |
| PF-101888 | DWG-7022-06 | A | Superseded | YM-7022-06 | EAR99 | ENG-GEN | YM-7022-06\_DWG\_1/4" SERVO PORT ADAPTER\_revA.dwg | YM-7022-06\_DWG\_0.250IN SERVO PORT ADAPTER\_revA.dwg | 933224 | ae8001e2879846651bceca6935b4091960446f0875a1735a7398381573cf5baa |
| PF-101889 | DWG-7022-06P | A | Superseded | YM-7022-06 | EAR99 | ENG-GEN | YM-7022-06\_DWG\_1/4" SERVO PORT ADAPTER\_revA.pdf | YM-7022-06\_DWG\_0.250IN SERVO PORT ADAPTER\_revA.pdf | 815088 | 9a284f9ef6d5e573a818773a2aa51a6d1535807b0a2b886258acfd3737e1da56 |
| PF-101934 | DWG-7022-06P | B | Superseded | YM-7022-06 | EAR99 | ENG-GEN | YM-7022-06\_DWG\_1/4" SERVO PORT ADAPTER\_revB.pdf | YM-7022-06\_DWG\_0.250IN SERVO PORT ADAPTER\_revB.pdf | 745846 | 7defe9bd4b2edb723a284e6a3ddaeba66d7decd1e33ddfb4abb705e30b3f9694 |
| PF-101936 | DWG-7022-06 | B | Superseded | YM-7022-06 | EAR99 | ENG-GEN | YM-7022-06\_DWG\_1/4" SERVO PORT ADAPTER\_revB.dwg | YM-7022-06\_DWG\_0.250IN SERVO PORT ADAPTER\_revB.dwg | 5970700 | d62cefa3974c475a341b457ccf8c3296da764d79931576597cb9073b56f72899 |
| PF-102020 | DWG-6108-16P | B | Superseded | YM-6108-16 | EAR99 | ENG-GEN | YM-6108-16\_DWG\_3/8" TUBE ASSY HYD PRESS\_revB.pdf | YM-6108-16\_DWG\_0.375IN TUBE ASSY HYD PRESS\_revB.pdf | 1678008 | 0304893fe60c544e3f57fbedad3a03114c5b5c3b6f2d4a6af1e6ad6e8068186f |
| PF-102022 | DWG-6108-16 | B | Superseded | YM-6108-16 | EAR99 | ENG-GEN | YM-6108-16\_DWG\_3/8" TUBE ASSY HYD PRESS\_revB.dwg | YM-6108-16\_DWG\_0.375IN TUBE ASSY HYD PRESS\_revB.dwg | 6580592 | a94e3a347170f42bbdf3350776756c67c791c11b52d67f690238faf13ce05d62 |
| PF-102097 | SPC-6108-16 | - | Superseded | YM-6108-16 | EAR99 | ENG-GEN | YM-6108-16\_SPC\_3/8" TUBE ASSY HYD PRESS\_rev0.pdf | YM-6108-16\_SPC\_0.375IN TUBE ASSY HYD PRESS\_rev0.pdf | 1364231 | eda9bccc7af1727e6f7aa3fffb5f7ccbc0ea938cdae530f4a1b7d8ec826dd926 |
| PF-102123 | SPC-2681-04 | B | Current | YM-2681-04 | ITAR | ENG-ITAR | YM-2681-04\_SPC\_1/2" FLARELESS SLEEVE\_revB.pdf | YM-2681-04\_SPC\_0.500IN FLARELESS SLEEVE\_revB.pdf | 1836844 | 5bed9d84da30bab0691463d46713e501e4a01b876c7c861ff101c8bf94f40c50 |
| PF-102136 | SPC-5732-06 | D | Current | YM-5732-06 | 9A991.d | ENG-GEN | YM-5732-06\_SPC\_1/2" BOSS PLUG\_revD.pdf | YM-5732-06\_SPC\_0.500IN BOSS PLUG\_revD.pdf | 116468 | 064ec78f52e6ccacef4735df4db0f33100785c396bff6c262f036f69cca6df66 |
| PF-102155 | SPC-6108-16 | A | Superseded | YM-6108-16 | EAR99 | ENG-GEN | YM-6108-16\_SPC\_3/8" TUBE ASSY HYD PRESS\_revA.pdf | YM-6108-16\_SPC\_0.375IN TUBE ASSY HYD PRESS\_revA.pdf | 1522898 | 9be801798a3628446b414f7910b7f151352cac187491ad4f25f9a904283f6ce4 |
| PF-102232 | DWG-7022-06P | C | Superseded | YM-7022-06 | EAR99 | ENG-GEN | YM-7022-06\_DWG\_1/4" SERVO PORT ADAPTER\_revC.pdf | YM-7022-06\_DWG\_0.250IN SERVO PORT ADAPTER\_revC.pdf | 347335 | a253d5f9fdd56d17345cbd90d0ec4f2abf66c38a08482290bd9e20592c287499 |
| PF-102233 | DWG-7022-06 | C | Superseded | YM-7022-06 | EAR99 | ENG-GEN | YM-7022-06\_DWG\_1/4" SERVO PORT ADAPTER\_revC.dwg | YM-7022-06\_DWG\_0.250IN SERVO PORT ADAPTER\_revC.dwg | 5095869 | 483eb49908390209d6341d0533a8b76cff07c1a773c661f58b11099f174b76d2 |
| PF-102261 | DWG-6108-16 | C | Current | YM-6108-16 | EAR99 | ENG-GEN | YM-6108-16\_DWG\_3/8" TUBE ASSY HYD PRESS\_revC.dwg | YM-6108-16\_DWG\_0.375IN TUBE ASSY HYD PRESS\_revC.dwg | 1790197 | 550d2a1c221ca22ba9126a722fb7b21ea92f9914cf413767e8b8511a23569477 |
| PF-102262 | DWG-6108-16P | C | Current | YM-6108-16 | EAR99 | ENG-GEN | YM-6108-16\_DWG\_3/8" TUBE ASSY HYD PRESS\_revC.pdf | YM-6108-16\_DWG\_0.375IN TUBE ASSY HYD PRESS\_revC.pdf | 213604 | ca8350c83d079b2baab28b89cdb99be120fae35601e653048b3b8dffd1c1aff4 |
| PF-102366 | DWG-7022-06 | D | Current | YM-7022-06 | EAR99 | ENG-GEN | YM-7022-06\_DWG\_1/4" SERVO PORT ADAPTER\_revD.dwg | YM-7022-06\_DWG\_0.250IN SERVO PORT ADAPTER\_revD.dwg | 4794283 | cae44a8cfdbbf68abfc65e0b02f86808a8f5315fbff7dd78252bc288e9805d66 |

… (13 more rows in the original file)

**Sheet: L02 Duplicates**

| L02  Records in RDMS twice |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D-09, MIG-01. 70 records, all Wave 2. Delete the second item only after the first has been checked against PlantFile. Both items of a pair have the same hash in the export; where the sizes differ, one value is wrong. |   |   |   |   |   |   |   |   |   |   |   |
| RecordNo | DocNo | Library | Keep ItemId | Delete ItemId | First file | Second file | PlantFile bytes | First bytes | Second bytes | Sizes differ | Both on destruction list |
| PF-101562 | PO-63777 | PUR | 3924 | 5524 | PO-63777.pdf | PO-63777 (1).pdf | 511910 | 511910 | 511910 | No | Yes |
| PF-101566 | FAI-18867 | QA-GEN | 3930 | 5525 | FAI-18867\_YM-3030-02.xlsx | FAI-18867\_YM-3030-02 (1).xlsx | 128866 | 141974 | 135306 | Yes | No |
| PF-101570 | MDL-5344-02 | ENG-ITAR | 3935 | 5526 | YM-5344-02\_MDL\_1.000IN RESTRICTOR BODY\_revD.stp | YM-5344-02\_MDL\_1.000IN RESTRICTOR BODY\_revD (1).stp | 5285824 | 5285824 | 5285824 | No | No |
| PF-101574 | FIR-18880 | QA-GEN | 3940 | 5527 | FIR-18880\_YM-7022-06.pdf | FIR-18880\_YM-7022-06 (1).pdf | 1425678 | 1444327 | 1436185 | Yes | No |
| PF-101578 | TRV-18874 | MFG-ITAR | 3945 | 5529 | TRV-18874\_YM-4471-12.pdf | TRV-18874\_YM-4471-12 (1).pdf | 1137797 | 1302121 | 1152983 | Yes | No |
| PF-101582 | MTL-B60630 | QA-GEN | 3950 | 5530 | MTL-B60630\_lab\_analysis.pdf | MTL-B60630\_lab\_analysis (1).pdf | 2105539 | 2223147 | 2292459 | Yes | No |
| PF-101586 | MTR-B58660 | QA-GEN | 3956 | 5531 | MTR-B58660\_mill\_cert.pdf | MTR-B58660\_mill\_cert (1).pdf | 1588773 | 1637698 | 1701966 | Yes | No |
| PF-101590 | PO-63825 | PUR | 3960 | 5533 | PO-63825.docx | PO-63825 (1).docx | 358894 | 365568 | 366831 | Yes | Yes |
| PF-101597 | MDL-1746-04 | ENG-ITAR | 3966 | 5534 | YM-1746-04\_MDL\_0.375IN MANIFOLD BLOCK\_rev0.stp | YM-1746-04\_MDL\_0.375IN MANIFOLD BLOCK\_rev0 (1).stp | 4372241 | 4372241 | 4372241 | No | No |
| PF-101601 | FIR-18890 | QA-GEN | 3971 | 5535 | FIR-18890\_YM-4471-08.pdf | FIR-18890\_YM-4471-08 (1).pdf | 703539 | 886472 | 865485 | Yes | No |
| PF-101606 | PO-63846 | PUR | 3976 | 5536 | PO-63846.pdf | PO-63846 (1).pdf | 1118109 | 1118109 | 1118109 | No | Yes |
| PF-101610 | FIR-18899 | QA-ITAR | 3981 | 5537 | FIR-18899\_YM-5595-08.pdf | FIR-18899\_YM-5595-08 (1).pdf | 133021 | 261498 | 207735 | Yes | No |
| PF-101614 | PO-63951 | PUR | 3985 | 5538 | PO-63951.pdf | PO-63951 (1).pdf | 1115635 | 1115635 | 1115635 | No | Yes |
| PF-101618 | FIR-18895 | QA-GEN | 3990 | 5539 | FIR-18895\_YM-6704-06.pdf | FIR-18895\_YM-6704-06 (1).pdf | 488147 | 578300 | 593007 | Yes | No |
| PF-101622 | MDL-1809-02 | ENG-GEN | 3995 | 5540 | YM-1809-02\_MDL\_1.000IN SERVO PORT ADAPTER\_revA.stp | YM-1809-02\_MDL\_1.000IN SERVO PORT ADAPTER\_revA (1).stp | 4061003 | 4061003 | 4061003 | No | No |
| PF-101626 | DWG-6704-10P | ENG-GEN | 4000 | 5542 | YM-6704-10\_DWG\_0.500IN SWIVEL FITTING\_revA.pdf | YM-6704-10\_DWG\_0.500IN SWIVEL FITTING\_revA (1).pdf | 1960018 | 1960018 | 1960018 | No | No |
| PF-101630 | COC-18917 | QA-GEN | 4004 | 5544 | COC-18917.pdf | COC-18917 (1).pdf | 1088378 | 1252464 | 1127195 | Yes | No |
| PF-101634 | TRV-18922 | MFG-GEN | 4008 | 5545 | TRV-18922\_YM-4471-04.pdf | TRV-18922\_YM-4471-04 (1).pdf | 1153860 | 1201989 | 1237773 | Yes | No |
| PF-101638 | EXS-18917 | EXP-RESTR | 4014 | 5546 | EXS-18917\_shipping\_record.pdf | EXS-18917\_shipping\_record (1).pdf | 2121684 | 2121684 | 2121684 | No | Yes |
| PF-101642 | CAL-GA-169-201801 | CAL | 4019 | 5548 | CAL-GA-169-201801.pdf | CAL-GA-169-201801 (1).pdf | 778484 | 778484 | 778484 | No | Yes |
| PF-101648 | CAL-GA-120-201801 | CAL | 4024 | 5549 | CAL-GA-120-201801.xlsx | CAL-GA-120-201801 (1).xlsx | 244468 | 258060 | 258027 | Yes | Yes |
| PF-101653 | EXS-18929 | EXP-RESTR | 4030 | 5550 | EXS-18929\_shipping\_record.pdf | EXS-18929\_shipping\_record (1).pdf | 1134133 | 1134133 | 1134133 | No | Yes |
| PF-101657 | MTR-K77486 | QA-GEN | 4036 | 5551 | MTR-K77486\_mill\_cert.tif | MTR-K77486\_mill\_cert (1).tif | 3271305 | 3271305 | 3271305 | No | No |
| PF-101661 | NCR-18938 | QA-ITAR | 4041 | 5552 | NCR-18938\_YM-2115-06.docx | NCR-18938\_YM-2115-06 (1).docx | 503461 | 516053 | 510495 | Yes | No |
| PF-101665 | PO-64011 | PUR | 4045 | 5554 | PO-64011.pdf | PO-64011 (1).pdf | 1778832 | 1778832 | 1778832 | No | Yes |
| PF-101669 | DWG-3288-06 | ENG-GEN | 4050 | 5555 | YM-3288-06\_DWG\_1.000IN BANJO FITTING\_rev0.dwg | YM-3288-06\_DWG\_1.000IN BANJO FITTING\_rev0 (1).dwg | 1297280 | 1297280 | 1297280 | No | No |
| PF-101673 | MTL-T85057 | QA-GEN | 4054 | 5556 | MTL-T85057\_lab\_analysis.pdf | MTL-T85057\_lab\_analysis (1).pdf | 843128 | 908117 | 974480 | Yes | No |
| PF-101678 | COC-18940 | QA-GEN | 4059 | 5557 | COC-18940.pdf | COC-18940 (1).pdf | 1897730 | 1975805 | 2067545 | Yes | No |
| PF-101682 | CAL-GA-127-201801 | CAL | 4063 | 5558 | CAL-GA-127-201801.xlsx | CAL-GA-127-201801 (1).xlsx | 473357 | 486797 | 488109 | Yes | Yes |
| PF-101686 | MTL-C70559 | QA-GEN | 4069 | 5559 | MTL-C70559\_lab\_analysis.pdf | MTL-C70559\_lab\_analysis (1).pdf | 167976 | 204044 | 202680 | Yes | No |
| PF-101690 | MTR-H82100 | QA-GEN | 4074 | 5560 | MTR-H82100\_mill\_cert.tif | MTR-H82100\_mill\_cert (1).tif | 4238838 | 4238838 | 4238838 | No | No |
| PF-101694 | PO-64089 | PUR | 4079 | 5562 | PO-64089.docx | PO-64089 (1).docx | 367497 | 375566 | 376637 | Yes | Yes |
| PF-101700 | MTR-T83370 | QA-GEN | 4085 | 5563 | MTR-T83370\_mill\_cert.pdf | MTR-T83370\_mill\_cert (1).pdf | 2221594 | 2348417 | 2328228 | Yes | No |
| PF-101704 | TRN-4085-FPI | HR-RESTR | 4089 | 5565 | TRN-4085\_FPI\_LevelII.docx | TRN-4085\_FPI\_LevelII (1).docx | 340314 | 355014 | 353277 | Yes | No |
| PF-101708 | CAL-GA-317-201802 | CAL | 4094 | 5566 | CAL-GA-317-201802.xlsx | CAL-GA-317-201802 (1).xlsx | 316005 | 325412 | 326367 | Yes | Yes |
| PF-101712 | FIR-18949 | QA-GEN | 4098 | 5567 | FIR-18949\_YM-5639-08.pdf | FIR-18949\_YM-5639-08 (1).pdf | 1029321 | 1197784 | 1075315 | Yes | No |
| PF-101716 | TRN-4016-EXP | HR-RESTR | 4103 | 5568 | TRN-4016\_Export\_awareness.pdf | TRN-4016\_Export\_awareness (1).pdf | 1482180 | 1606741 | 1615692 | Yes | Yes |
| PF-101720 | COC-18950 | QA-GEN | 4109 | 5569 | COC-18950.pdf | COC-18950 (1).pdf | 2344587 | 2489826 | 2495195 | Yes | No |
| PF-101724 | FAI-18950 | QA-GEN | 4114 | 5570 | FAI-18950\_YM-2393-04.pdf | FAI-18950\_YM-2393-04 (1).pdf | 1413281 | 1413281 | 1413281 | No | No |
| PF-101728 | CAL-GA-373-201803 | CAL | 4118 | 5571 | CAL-GA-373-201803.pdf | CAL-GA-373-201803 (1).pdf | 1420907 | 1420907 | 1420907 | No | Yes |
| PF-101732 | PO-64074 | PUR | 4123 | 5573 | PO-64074.pdf | PO-64074 (1).pdf | 241521 | 241521 | 241521 | No | Yes |
| PF-101736 | CAL-GA-372-201803 | CAL | 4128 | 5574 | CAL-GA-372-201803.pdf | CAL-GA-372-201803 (1).pdf | 1333734 | 1333734 | 1333734 | No | Yes |
| PF-101741 | TRN-4113-ISO | HR-RESTR | 4134 | 5576 | TRN-4113\_ISO\_orientation.docx | TRN-4113\_ISO\_orientation (1).docx | 550627 | 562430 | 562424 | Yes | No |
| PF-101748 | DWG-4471-16P | ENG-ITAR | 4138 | 5577 | YM-4471-16\_DWG\_0.375IN OFFSET FITTING MAIN RTR\_rev0.pdf | YM-4471-16\_DWG\_0.375IN OFFSET FITTING MAIN RTR\_rev0 (1).pdf | 1433364 | 1433364 | 1433364 | No | No |
| PF-101752 | DWG-3291-06P | ENG-ITAR | 4142 | 5578 | YM-3291-06\_DWG\_0.500IN QUICK DISCONNECT HALF\_revC.pdf | YM-3291-06\_DWG\_0.500IN QUICK DISCONNECT HALF\_revC (1).pdf | 1347486 | 1347486 | 1347486 | No | No |
| PF-101756 | TRV-18966 | MFG-GEN | 4147 | 5579 | TRV-18966\_YM-2069-16.pdf | TRV-18966\_YM-2069-16 (1).pdf | 118555 | 261545 | 260575 | Yes | No |
| PF-101760 | MTR-C43596 | QA-GEN | 4152 | 5580 | MTR-C43596\_mill\_cert.tif | MTR-C43596\_mill\_cert (1).tif | 1933168 | 1933168 | 1933168 | No | No |
| PF-101764 | FIR-18974 | QA-ITAR | 4156 | 5582 | FIR-18974\_YM-1746-04.pdf | FIR-18974\_YM-1746-04 (1).pdf | 1067764 | 1189632 | 1153723 | Yes | No |
| PF-101770 | CAL-GA-186-201804 | CAL | 4162 | 5584 | CAL-GA-186-201804.xlsx | CAL-GA-186-201804 (1).xlsx | 149191 | 157166 | 162056 | Yes | Yes |
| PF-101774 | FIR-18976 | QA-GEN | 4168 | 5585 | FIR-18976\_YM-4471-04.pdf | FIR-18976\_YM-4471-04 (1).pdf | 1036878 | 1153585 | 1198737 | Yes | No |
| PF-101778 | CAL-GA-475-201804 | CAL | 4173 | 5586 | CAL-GA-475-201804.pdf | CAL-GA-475-201804 (1).pdf | 1529295 | 1529295 | 1529295 | No | Yes |
| PF-101782 | CAL-GA-176-201804 | CAL | 4179 | 5587 | CAL-GA-176-201804.xlsx | CAL-GA-176-201804 (1).xlsx | 228663 | 240305 | 238688 | Yes | Yes |
| PF-101786 | FIR-18987 | QA-GEN | 4184 | 5588 | FIR-18987\_YM-3030-04.pdf | FIR-18987\_YM-3030-04 (1).pdf | 1839664 | 1887896 | 1916799 | Yes | No |
| PF-101790 | CAL-GA-234-201804 | CAL | 4190 | 5589 | CAL-GA-234-201804.xlsx | CAL-GA-234-201804 (1).xlsx | 81282 | 86797 | 87292 | Yes | Yes |
| PF-101794 | COC-18987 | QA-GEN | 4195 | 5591 | COC-18987.pdf | COC-18987 (1).pdf | 1637007 | 1718715 | 1722275 | Yes | No |
| PF-101798 | TRV-18987 | MFG-GEN | 4199 | 5593 | TRV-18987\_YM-3030-04.pdf | TRV-18987\_YM-3030-04 (1).pdf | 1960175 | 2095435 | 2131158 | Yes | No |
| PF-101802 | TRV-18988 | MFG-GEN | 4205 | 5594 | TRV-18988\_YM-2393-02.pdf | TRV-18988\_YM-2393-02 (1).pdf | 2233752 | 2311644 | 2407203 | Yes | No |

… (13 more rows in the original file)

**Sheet: L03 Cut off**

| L03  Files cut off at 10 MB |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| D-10, MIG-02. 27 records, all Wave 2. Reload from PlantFile. |   |   |   |   |   |   |   |   |   |
| RecordNo | ItemId | DocNo | Library | File name | PlantFile bytes | RDMS bytes | Share loaded | Active hold | PlantFile SHA-256 |
| PF-101325 | 3633 | PO-63282 | PUR | PO-63282.docx | 37862256 | 10485760 | 0.277 | No | 96f11ed7dc8a612387b7e9a0e9fa993b2bef0fdef493a9f936d105dcc4af6807 |
| PF-101357 | 3671 | COC-18736 | QA-GEN | COC-18736.pdf | 12496342 | 10485760 | 0.839 | Yes | b674d8e95428ffe2a3bae07143db496a8bc7a9d01d0f35102a92a4188bdff056 |
| PF-101364 | 3680 | COC-18742 | QA-GEN | COC-18742.pdf | 15533298 | 10485760 | 0.675 | No | d17ed5d717d7e5a0dac1424f0ffb7e15496ccc65f8ab4eccd17fe4240bb37542 |
| PF-101377 | 3696 | DWG-3172-12 | ENG-GEN | YM-3172-12\_DWG\_0.375IN REDUCER\_revD.dwg | 34287687 | 10485760 | 0.306 | No | 495a71767c836c0c2d076757fb5ff607c7193d38618f44c633992b7ebcd5f1fa |
| PF-101436 | 3772 | DWG-7090-02 | ENG-GEN | YM-7090-02\_DWG\_0.375IN TEE FITTING\_rev0.dwg | 31749629 | 10485760 | 0.33 | No | b6727d4d822e497fc75f47898c6022caa82e7e44df7cacea52a5214bdbae12ba |
| PF-101446 | 3782 | FIR-18782 | QA-ITAR | FIR-18782\_YM-5176-04.pdf | 36559867 | 10485760 | 0.287 | No | 76703183d81087a2abe40d44e125cbd88aec9d9f365eda6eefdf62fa2ba70464 |
| PF-101468 | 3810 | DWG-4471-08 | ENG-GEN | YM-4471-08\_DWG\_0.750IN OFFSET FITTING TAIL RTR\_revC.dwg | 44745349 | 10485760 | 0.234 | Yes | 8b2976fe8c0939b2e60badcbff39eb706df0a7d4e646eb3c7d9c0446fcc38e7b |
| PF-101545 | 3902 | DWG-3291-06 | ENG-ITAR | YM-3291-06\_DWG\_0.500IN QUICK DISCONNECT HALF\_revB.dwg | 17982351 | 10485760 | 0.583 | No | 1d02e55b88f3796d15f28e85bad808467869b67ee53a543c71405ae4f7160aa3 |
| PF-101602 | 3972 | MDL-6241-10 | ENG-GEN | YM-6241-10\_MDL\_0.250IN BULKHEAD UNION\_revB.stp | 19303244 | 10485760 | 0.543 | No | 99690c5934f4950d75535aa9849b48fe19a668f3ba448bc7ae9763c4a42e7f7e |
| PF-101646 | 4022 | COC-18929 | QA-ITAR | COC-18929.pdf | 30418157 | 10485760 | 0.345 | No | f03d7560b535efa70fc220b53e52b2f5f93b3e670ccb70a98bc43de121b28a90 |
| PF-101650 | 4027 | DWG-6241-10 | ENG-GEN | YM-6241-10\_DWG\_0.250IN BULKHEAD UNION\_revA.dwg | 42177562 | 10485760 | 0.249 | No | ef04cc026292abfaf41343e652920965bbb0627bfe9f6d09863625008ae956de |
| PF-101911 | 4338 | MDL-5587-16 | ENG-GEN | YM-5587-16\_MDL\_1.000IN BANJO FITTING\_revA.stp | 27431786 | 10485760 | 0.382 | No | 2f200fd9bf6cbd4039a8da440093ecce82b081f312204a1682930f76752f951d |
| PF-101915 | 4343 | MTR-A78931 | QA-GEN | MTR-A78931\_mill\_cert.pdf | 37144937 | 10485760 | 0.282 | Yes | 73b0055e2d881eb8b9d2dab79e4287c16899dbfc33397fb464541e22d484d1bd |
| PF-102060 | 4523 | FIR-19135 | QA-GEN | FIR-19135\_YM-5328-08.pdf | 26635800 | 10485760 | 0.394 | No | e815d5eb3b80b7dcf1a1f2b0695507035feebb398d040a574926aec7a538e31c |
| PF-102176 | 4660 | DWG-4370-10 | ENG-GEN | YM-4370-10\_DWG\_0.500IN BOSS PLUG\_rev0.dwg | 34921710 | 10485760 | 0.3 | No | f5f603aa47788359cb2fee20644fe9c5fef10a9630fa81806e8f1cf6b3513ebf |
| PF-102215 | 4706 | PO-64689 | PUR | PO-64689.docx | 44445515 | 10485760 | 0.236 | No | 2c239d03e6b082929007c6bcaa34b7d8d4d84a740f7b1ae4f46397a8a8d21514 |
| PF-102222 | 4717 | PO-64791 | PUR | PO-64791.docx | 18395194 | 10485760 | 0.57 | No | bba2b1e6652bd2f96f7a6cd87e9b382b4029092cb132ea3104b640c587bd94a5 |
| PF-102371 | 4893 | MTR-B56119 | QA-GEN | MTR-B56119\_mill\_cert.tif | 15068793 | 10485760 | 0.696 | No | 1aaeb593be9d0cc23f9149efe5b64a4975e99c8b7bebb9be640af02b4b989fd1 |
| PF-102565 | 5137 | DWG-1746-04 | ENG-ITAR | YM-1746-04\_DWG\_0.375IN MANIFOLD BLOCK\_revB.dwg | 40561773 | 10485760 | 0.259 | No | ca03cf7915a72721caae7cabea9d903f70ef318a23da7a298b240f696bea980b |
| PF-102590 | 5168 | TRN-4083-DEB | HR-RESTR | TRN-4083\_Deburr\_cert.docx | 18715523 | 10485760 | 0.56 | No | f6ad6c25de40926be1eebd06d05014813b2adc6a551d7bfbe2d259d21cd4d9d5 |
| PF-102637 | 5222 | MTR-K53136 | QA-GEN | MTR-K53136\_mill\_cert.pdf | 31829800 | 10485760 | 0.329 | No | b960a7acec68030c8e844fb7f88019fe69ba02f27975d4ca1bd8ca12103041e5 |
| PF-102677 | 5268 | DWG-3324-04 | ENG-GEN | YM-3324-04\_DWG\_0.375IN BOSS PLUG\_rev0.dwg | 22479815 | 10485760 | 0.466 | No | 21152cdd0cfa20a052deff03acfce30b5a5366bc6f606c5d595b6f41b3f359d9 |
| PF-102680 | 5272 | DWG-1746-04 | ENG-ITAR | YM-1746-04\_DWG\_0.375IN MANIFOLD BLOCK\_revC.dwg | 45774871 | 10485760 | 0.229 | No | f3690f80140cbc4e57060671452faaf936fa5e3e0b3f3c3728fa0043f197f315 |
| PF-102717 | 5314 | MDL-4471-08 | ENG-GEN | YM-4471-08\_MDL\_0.750IN OFFSET FITTING TAIL RTR\_revB.stp | 21062178 | 10485760 | 0.498 | Yes | ffdf3825bd60b5e589a636df8ae87dcef4bd14a77b26a779e10e54568be2ed98 |
| PF-102868 | 5498 | FAI-19536 | QA-ITAR | FAI-19536\_YM-3666-04.xlsx | 44375288 | 10485760 | 0.236 | No | 63352d0063f0504b54a06ff7d8232e6514850a5728219e5860116e9dbdeb9bea |
| PF-102870 | 5500 | TRN-4057-FPI | HR-RESTR | TRN-4057\_FPI\_LevelII.docx | 45025434 | 10485760 | 0.233 | No | 2f47e11b1d4cf9285daa26a7bf54488c6b93a77e1aa52ec43fa124f056533189 |
| PF-102884 | 5517 | DWG-3288-10 | ENG-GEN | YM-3288-10\_DWG\_0.750IN BANJO FITTING\_revA.dwg | 20534567 | 10485760 | 0.511 | No | 6bc6f29d66611ef72f899adfa59c84ec11b9189fa7dd427f9d53883bfda2cf7e |

**Sheet: L04 Signed PDFs**

| L04  Digitally signed certificates altered by OCR |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| D-11, MIG-02 and ESG-01. 44 records, all Wave 3. Reload from PlantFile with OCR switched off. |   |   |   |   |   |   |   |   |
| RecordNo | ItemId | DocNo | Library | File name | PlantFile bytes | RDMS bytes | Active hold | PlantFile SHA-256 |
| PF-102897 | 5618 | COC-19548 | QA-ITAR | COC-19548.pdf | 576176 | 734221 | No | c2b0a7436af556d43a194248e505b1c95b1cf823bf52e685398c71b3c1b5a61d |
| PF-102921 | 5649 | COC-19569 | QA-ITAR | COC-19569.pdf | 1727364 | 1831059 | Yes | 1c2ef2a36ad392e48e375cc578d4d82eb806e3cc13b15b67db105ece6c5a2b9d |
| PF-102946 | 5678 | COC-19580 | QA-GEN | COC-19580.pdf | 1310601 | 1327766 | No | a61646845d5b529f0468a390f97d65627844ec1b15dcedb45d8b197568ff8341 |
| PF-102971 | 5711 | COC-19586 | QA-ITAR | COC-19586.pdf | 2089429 | 2191284 | No | 79680140ceb6d63575b437ac4328b6ea9802e31685d0107653a407271162514a |
| PF-102985 | 5729 | COC-19595 | QA-GEN | COC-19595.pdf | 658031 | 689565 | Yes | 4af9c425d86bf167414d034b18a136ca88726f93c6a4da160a7003cb4c8d9dac |
| PF-102997 | 5744 | COC-19604 | QA-GEN | COC-19604.pdf | 236569 | 264558 | No | 1f4e585b01c9354e5cad124f757b6fc89ded9b6734935f715456d53d704dfae3 |
| PF-103010 | 5756 | COC-19615 | QA-GEN | COC-19615.pdf | 365816 | 452629 | No | 30a6b7e3303010f77d853f78b0b40ea6f47a1b37545ad0cd26a9dc95211aac18 |
| PF-103057 | 5813 | COC-19641 | QA-ITAR | COC-19641.pdf | 1231076 | 1366814 | No | 6e9117335717392b81f6ffd5fc59cf5ad46dcd65ba3570e172e5bc666bc9dca7 |
| PF-103077 | 5837 | COC-19642 | QA-GEN | COC-19642.pdf | 660604 | 811874 | Yes | cf5439b92fc5bdf7b62d7c826fa551eb999e6b6826ccf4d35e9c8f1ec9df5e53 |
| PF-103093 | 5857 | COC-19663 | QA-GEN | COC-19663.pdf | 2333491 | 2348910 | No | a9a2ea4b218a2a1560cf71e0bc219a3157cdb8d291f3b7b81b4e7aa3b3f841cc |
| PF-103100 | 5866 | COC-19683 | QA-ITAR | COC-19683.pdf | 824965 | 971610 | No | 60c7b6a420e3d10f98cf16f983773cbd0ed9c8e0507758c4378d8dd2db26cc57 |
| PF-103107 | 5873 | COC-19677 | QA-GEN | COC-19677.pdf | 528061 | 568593 | Yes | d5c68550b93ac2f9f087d16584a94eaf6f3ab790cc3cc924848317fa1a4e2540 |
| PF-103147 | 5926 | COC-19703 | QA-GEN | COC-19703.pdf | 2155180 | 2296435 | No | 532c6839f7c04f73583c85b7d7df4feac811f8c2cf7361404b889268dce99270 |
| PF-103175 | 5956 | COC-19719 | QA-GEN | COC-19719.pdf | 1439262 | 1579884 | No | 46bc57f36a71358e20d18dea95607dd550aeefa384d7e90fa8559669487c7343 |
| PF-103195 | 5981 | COC-19729 | QA-GEN | COC-19729.pdf | 502086 | 662967 | Yes | d7dc8da0de2eb6a075845b1b489b0c55487f378c3d990cd761718e1da4cd6606 |
| PF-103220 | 6012 | COC-19757 | QA-GEN | COC-19757.pdf | 2022564 | 2033090 | No | 1ab868dad2ec09f0141bdd24ebaf6f139f99e33750bcd640ee2d97c0b93749c4 |
| PF-103329 | 6150 | COC-19792 | QA-GEN | COC-19792.pdf | 1314873 | 1425092 | Yes | 15cf53bbea2c139059e6fdca4160dc9709f04c521bdb3a9153c9da982137e979 |
| PF-103336 | 6159 | COC-19798 | QA-ITAR | COC-19798.pdf | 1993570 | 2154782 | No | 1646ded6c91431c7a18aacd674d25afdba2808bdfa5f9ff70f1350ccacd5e914 |
| PF-103347 | 6174 | COC-19802 | QA-GEN | COC-19802.pdf | 1572770 | 1595707 | No | 69458803f245ebcde6656f17b558b3bdc982e0614fe44ef0f8727d1a3ca2b231 |
| PF-103499 | 6368 | COC-19873 | QA-GEN | COC-19873.pdf | 1403512 | 1560329 | Yes | d038c91e21901ea834ce51add0a1e32f591bc045c2c43473376418f743807058 |
| PF-103510 | 6383 | COC-19874 | QA-GEN | COC-19874.pdf | 1544910 | 1561690 | No | fa6a88f3ace41db650c3aea59b7628a58f4f21ddb759fdc0194468e3de5c4a46 |
| PF-103521 | 6397 | COC-19881 | QA-ITAR | COC-19881.pdf | 1909796 | 1994218 | Yes | f02cb5fe7bb73b6d80f8a64f75a9fdc99901ac822a66e137c3420ee65fd2f2ec |
| PF-103556 | 6442 | COC-19890 | QA-ITAR | COC-19890.pdf | 1881658 | 2008936 | Yes | e0bd0452df65a10d1dfdaa82985e5fcda48932fc097b3f089ccd3a4438b17ee2 |
| PF-103615 | 6508 | COC-19923 | QA-GEN | COC-19923.pdf | 1625731 | 1689153 | No | 94872c9d0b143291ef41791bb5b59cb291a9aac1d2dadbeafdf4596ec10efae7 |
| PF-103621 | 6514 | COC-19940 | QA-GEN | COC-19940.pdf | 2068075 | 2213869 | No | befe39ebf52660d9eeacf9c3e49a1723d161d90724f57c6a9d22e881579cffe9 |
| PF-103652 | 6554 | COC-19972 | QA-GEN | COC-19972.pdf | 701009 | 832095 | No | 9b12931bb0bce5a285aecff30aa8db4200ca474a67db648131d7437cf639ddd5 |
| PF-103728 | 6654 | COC-20043 | QA-ITAR | COC-20043.pdf | 243544 | 362921 | No | a72397d380ae378c11853ade9f7cf348967aab866ec19d41900e8e1e24dca565 |
| PF-103740 | 6670 | COC-20046 | QA-GEN | COC-20046.pdf | 317855 | 436264 | No | 46153e56146888f71855d358e9ff6e19662e30356cda4b0e8cb5271093bf3dbd |
| PF-103841 | 6804 | COC-20086 | QA-GEN | COC-20086.pdf | 2180401 | 2309687 | No | e58633b6e34699e02ae47c927053c077666472a684ccc6386017e814e2da5281 |
| PF-103875 | 6846 | COC-20104 | QA-GEN | COC-20104.pdf | 1696447 | 1741156 | No | 6a5f363d49126feca9c1b7591c0fe91299d99e9bec4b1871731ea6ba3ecdbfa3 |
| PF-103881 | 6854 | COC-20110 | QA-GEN | COC-20110.pdf | 566848 | 708158 | Yes | 3d8239bb452a91391c8fd4941fe5fbf883ccd40f1d41bfd6a4b449d925a2e03d |
| PF-103890 | 6864 | COC-20136 | QA-ITAR | COC-20136.pdf | 190573 | 237015 | Yes | c497a6b44df45ff7cebe6b5a225a643f09e528b1700e6894b89e2f47c24a5554 |
| PF-103900 | 6875 | COC-20139 | QA-ITAR | COC-20139.pdf | 1967969 | 1984279 | No | 7c02ce6642802faffa16f6cbca1ea3ec00996e709b64ad29c9de3904ee8950d3 |
| PF-103926 | 6906 | COC-20162 | QA-GEN | COC-20162.pdf | 970444 | 1061995 | No | 0ac8cc10adbc63d2c3194fe4278d0f9191ec09e4e57a5e455e49b641de338119 |
| PF-104026 | 7024 | COC-20236 | QA-GEN | COC-20236.pdf | 624561 | 669813 | No | cb339ee93d918adc81b34f3c2ce288cd7dcdd5059806be50c2ce6b967c26e038 |
| PF-104065 | 7073 | COC-20263 | QA-ITAR | COC-20263.pdf | 1083301 | 1110235 | No | 61e878584d8e1af391d18ed41d38966382c6aa96640f326754e81163db74e657 |
| PF-104076 | 7088 | COC-20266 | QA-GEN | COC-20266.pdf | 873233 | 1045304 | No | 7723b88ba6bb745cc552ca996734f80fc393366040cdd86ce1795dafc90bc28b |
| PF-104083 | 7096 | COC-20268 | QA-GEN | COC-20268.pdf | 1145936 | 1297583 | Yes | 1dde1d62e2f52856949219424a64b0084e28c09259407248a6301e4bc5a3f1d7 |
| PF-104117 | 7137 | COC-20285 | QA-ITAR | COC-20285.pdf | 1652310 | 1794107 | No | 226c2b1389653712f2e983599080e00207bec9d9a32b9ac603979979a3ff9d5a |
| PF-104181 | 7217 | COC-20357 | QA-GEN | COC-20357.pdf | 1023042 | 1082030 | No | 285a8f28c1a66a84347974d839a4395d8f5eaf8e4c8f9fcbe5b2353c196efaf4 |
| PF-104190 | 7228 | COC-20360 | QA-GEN | COC-20360.pdf | 114739 | 209257 | No | ae71bcd02096e20d2dda9727e1b41b10a61da8ebb5aebb63d5046416574f8c85 |
| PF-104211 | 7253 | COC-20393 | QA-GEN | COC-20393.pdf | 257224 | 287422 | No | 90128b0f65cb0c07b6465492a5d3b274d37828784baf72111fc2885577f2bf3b |
| PF-104306 | 7365 | COC-20443 | QA-GEN | COC-20443.pdf | 440903 | 624613 | Yes | 654d3e34777812df98004cfc7033ca049ce411ae8c0e6b512f44ab5ef5614c04 |
| PF-104316 | 7380 | COC-20452 | QA-GEN | COC-20452.pdf | 664965 | 841939 | Yes | 8fa6fce489be7b4b25278128a5dd539412785ef4e67c469ed48fd06330522b67 |

**Sheet: L05 ITAR misplaced**

| L05  ITAR-controlled records in general libraries |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| D-13, MIG-03. 65 items (64 records), class USML VIII(h), parts YM-3324-04, YM-3324-08 and YM-5639-06. Restrict now; move when 1.5.0 is in. |   |   |   |   |   |   |   |
| RecordNo | ItemId | DocNo | Part | File name | Export class | Library now | Library to be |
| PF-100041 | 2050 | SPC-5639-06 | YM-5639-06 | YM-5639-06\_SPC\_0.375IN TUBE ASSY FUEL DRAIN\_rev0.pdf | USML VIII(h) | ENG-GEN | ENG-ITAR |
| PF-100338 | 2419 | SPC-5639-06 | YM-5639-06 | YM-5639-06\_SPC\_0.375IN TUBE ASSY FUEL DRAIN\_revA.pdf | USML VIII(h) | ENG-GEN | ENG-ITAR |
| PF-100387 | 2479 | DWG-3324-08P | YM-3324-08 | YM-3324-08\_DWG\_1.000IN BOSS PLUG\_rev0.pdf | USML VIII(h) | ENG-GEN | ENG-ITAR |
| PF-100389 | 2483 | DWG-3324-08 | YM-3324-08 | YM-3324-08\_DWG\_1.000IN BOSS PLUG\_rev0.dwg | USML VIII(h) | ENG-GEN | ENG-ITAR |
| PF-100486 | 2604 | DWG-3324-08 | YM-3324-08 | YM-3324-08\_DWG\_1.000IN BOSS PLUG\_revA.dwg | USML VIII(h) | ENG-GEN | ENG-ITAR |
| PF-100487 | 2606 | DWG-3324-08P | YM-3324-08 | YM-3324-08\_DWG\_1.000IN BOSS PLUG\_revA.pdf | USML VIII(h) | ENG-GEN | ENG-ITAR |

… (the rest is in the original file)

## 2\_RDMS\_Cycle2\_Test\_Plan.docx

[Open the file](output/2_RDMS_Cycle2_Test_Plan.docx) · Word document, 46 KB

Yellow Mill Hydraulics, Inc.

RDMS User Acceptance Testing: Cycle 2 Test Plan

Supplement to RM-UAT-01 Rev 2. Prepared by K. Wang for approval. Draft of September 16, 2026

#### 1. The plan in brief

- **When:** Monday, September 28 to Friday, October 9, 2026, on release 1.5.0, on the test site /sites/ymh-rdms-uat only.

- **What:** 41 of the 51 tests are run. Eight Cycle 1 passes are carried forward. Two tests are left out: MIG-05 and SRCH-06.

- **Who:** five YMH testers, 90 hours, which is every hour the department heads released.

- **Margin:** none. All 41 must pass for the exit criteria to be met (Section 5).

- **Result:** by noon on October 9, for the Steering Committee papers due at 4:00 p.m.

#### 2. Which tests, and why

Larkfield says release 1.5.0 changes the load tool, site columns and label mapping, permission groups, the release workflow, and retention and audit settings. It does not change search, scanning or hosting. A pass counts only for the release on which it was obtained, or a later one that left the component alone.

| **Group**                                                           | **Tests**                                                                                                                                               | **No.** | **Hours** |
|---------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|---------|-----------|
| Not passed in Cycle 1 (failed, inconclusive or not run), to be run  | MIG-01, 02, 03, 06; META-01, 02, 03, 05; SEC-01, 02, 03; WF-01, 02, 05, 07; RET-01, 02, 03, 04, 06; SRCH-02, 03; CAP-01; ESG-01; AUD-02, 03; OPS-01, 03 | 28      | 71        |
| Passed in Cycle 1, but 1.5.0 changes the component, to be run again | MIG-04; META-04; SEC-04, 05, 06; WF-03, 04, 06; RET-05, 07; ESG-02; AUD-01; RPT-01                                                                      | 13      | 19        |
| **Run in Cycle 2**                                                  |                                                                                                                                                         | **41**  | **90**    |
| Passed in Cycle 1 and not touched by 1.5.0, carried forward         | SRCH-01, 04, 05; CAP-02, 03, 04; OPS-02, 04                                                                                                             | 8       | 9         |
| Left out (Section 5)                                                | MIG-05, SRCH-06                                                                                                                                         | 2       | 7         |
| **All tests**                                                       |                                                                                                                                                         | **51**  | **106**   |

#### 3. Schedule

Hours are in brackets. Every tester's daily total equals the hours released; the Critical tests finish by Thursday, October 8.

[TABLE]

**Fixed points in the schedule**

- The disposition simulation is requested by 3:00 p.m. on Monday, September 28, as of October 1, 2026, and is ready on Tuesday for RET-03 and RET-04.

- MIG-06 is run by September 30, while PlantFile can still be changed whether or not the license extension is in place. OPS-03 is finished on October 5, before the change freeze of October 6 to 23, because it disconnects the kiosk network.

- Comparison tests use one RDMS export taken at 8:00 a.m. on September 28, so MIG-06 does not disturb them.

- WF-06 starts on Monday; three working days run out on Thursday, October 1. WF-07 is released on October 8 with an effective date of October 9. OPS-01 is filed on October 5, so that it is in the nightly backup before it is deleted on October 7. Otis Hart is told on October 5.

- Where an approval is needed, Duane Cunningham acts for Document Control and Kelly Wang for Quality. This takes a few minutes and is not in the hours above. Otis Hart makes the account changes for SEC-05 and SEC-06, and the restore for OPS-01, on days he is released.

#### 4. Who tests what

Nobody tests what he or she set up, and nobody opens ITAR records without entitlement.

| **Tester**       | **Does not test**                                                                        | **Because**                                                                                             |
|------------------|------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| Kelly Wang       | Workflow tests; AUD-02                                                                   | Approves for Quality in the test workflows.                                                             |
| Duane Cunningham | META-01, RET-01, CAP-01, MIG-05                                                          | Drew up the label mapping and the scan profiles with Larkfield.                                         |
| Arthur Carr      | Any test that opens the ITAR libraries (MIG-02, MIG-03, MIG-04, SEC-01, SEC-03, SRCH-03) | Not on the entitlement list for ITAR records. He is the main workflow tester, using non-ITAR documents. |
| Igor Banks       | SEC-01                                                                                   | Reviewed the role matrix it is judged against.                                                          |
| Otis Hart        | SEC tests, SRCH-03, OPS-01                                                               | Set up the groups and permissions with Larkfield; runs the backup.                                      |

#### 5. What is left out, and what that costs

Carrying forward eight passes (9 hours) leaves 97 hours of tests for 90 hours of people, so at least 7 hours must go. The 95% criterion needs 49 passes of 51, so at most two tests may be without one, and neither may be Critical. MIG-05 is the only test below Critical that takes more than three hours. No pair without it frees 7 hours.

| **Left out**                       | **Rank, hours** | **Why it can be**                                                                            | **What we do instead**                                                                                                                                                                   |
|------------------------------------|-----------------|----------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| MIG-05 Scanned records are legible | Major, 6        | Nothing in 1.5.0 changes the scans, so a repeat would give the same result. It stays failed. | Compare the three illegible records with PlantFile by September 23. Then plan YMH's own inspection (125 of 1,415 records) and rescan. No paper original is discarded until that is done. |
| SRCH-06 Saved search and alerts    | Desirable, 1    | Lowest rank of the tests without a pass. Nothing else depends on it. It stays not run.       | Try it after go-live. Users are not told that alerts are available.                                                                                                                      |

**Consequence.** 8 carried passes and 41 new ones make 49 of 51, or 96.1%. One failure makes 48, or 94.1%, and the criterion is missed. One more tester hour would let us run SRCH-06 and, if it passes, allow one failure among the Major and Desirable tests. I recommend asking for it by September 25. Seven more hours would cover MIG-05 as well, but it can pass only after rescans.

#### 6. How tests are judged

The acceptance criteria of RM-UAT-01 and its four results stand. These rules apply to every test:

- A run counts only on the test site, by the YMH tester named here, with an account that fits the requirement. Larkfield attends in support and does not run tests.

- The log entry gives the exact release number, the account used and the time, and the entry is found in the audit log before a Pass is given. Print-outs and screen captures are attached.

- After 8:00 a.m. on September 28 nothing on the site is changed without Ms. Wood's written agreement. A change reopens every test of that component.

- Where a full comparison is possible, no sample is taken. Totals alone prove nothing.

Tests not in this table are judged as in Cycle 1. The items marked \* change or add to the criterion in RM-UAT-01 and take effect when this plan is approved.

| **Test**            | **How it is judged in Cycle 2**                                                                                                                                                                                                                        |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **MIG-01**          | Match record numbers in both directions. Each of the 4,377 appears once, including the 70 with a quote or slash in the name. Larkfield's list of refused files is empty.                                                                               |
| **MIG-02**\*        | Hashes match except for scanned PDFs given a text layer. Added exception: Office files pass if their content matches with document properties left out. Signed PDFs must match exactly. No file is shorter than its original unless that is explained. |
| **MIG-03**          | ITAR-controlled means class ITAR or any USML category, checked against the job master.                                                                                                                                                                 |
| **MIG-04**          | The sample of 50 has at least two files from each of the ten libraries, and includes 10 that were over 10 MB and 5 that were renamed.                                                                                                                  |
| **MIG-06**          | The 20 test records include a name with a quote, a file over 10 MB, a July 1 trigger, a USML record and a flight-safety record. Genuine changes since August 21 are listed first and expected as well.                                                 |
| **META-01**         | The correct label is worked out from the schedule and the job master, not copied from the PlantFile code. A blank label fails.                                                                                                                         |
| **META-02**         | A blank revision fails.                                                                                                                                                                                                                                |
| **META-03**         | Judged on the date RDMS shows in Eastern time and on the retention start in the simulation. All 60 July 1 records are checked one by one.                                                                                                              |
| **SEC-01**          | The role matrix is attached to the log. Test accounts are placed in the groups staff will use. All 80 results are written down.                                                                                                                        |
| **SEC-02, SRCH-03** | Signed in as uat.shop01, not through a page opened by an administrator. SEC-02 tries all three routes for each record. SRCH-03 uses the full site search and includes titles from the USML records.                                                    |
| **SEC-03**          | Effective access, with nested groups opened out, against a dated entitlement list. One restored user opens a file. Larkfield's accounts are counted.                                                                                                   |
| **WF-01**           | Also try to approve out of order and to release with one approval. Both must be refused.                                                                                                                                                               |
| **WF-02**           | Try by direct link and from the approval e-mail as well as by the button.                                                                                                                                                                              |
| **WF-05**           | Both approvals and the release are in the audit log.                                                                                                                                                                                                   |
| **WF-06**           | The real timer of three working days is used.                                                                                                                                                                                                          |
| **RET-01**\*        | One record for each of the 11 labels on the schedule, so that engineering, training and the 40-year classes are covered. Eleven of eleven.                                                                                                             |
| **RET-02**          | Tried with an account that can edit in the library, and then as site administrator.                                                                                                                                                                    |
| **RET-03**          | The whole list against the whole hold register and heat list. No held record appears.                                                                                                                                                                  |
| **RET-04**          | Recalculated for every record. Nothing listed that should not be, and nothing missing that should be.                                                                                                                                                  |
| **RET-06**          | Run on the test site with the three items destroyed in RET-05. It does not need live records.                                                                                                                                                          |
| **SRCH-02**         | Started only when indexing is complete. The 40 are drawn at random from all 1,415 scanned records, TIFF and Word files included.                                                                                                                       |
| **CAP-01**          | A new set of 20 travelers, scanned by the YMH tester.                                                                                                                                                                                                  |
| **ESG-01**          | Two certificates, one with a text layer and one without, and five of the 44 reloaded. All signatures valid in Acrobat.                                                                                                                                 |
| **AUD-02**          | The entry names a person. A service account fails.                                                                                                                                                                                                     |
| **AUD-03**          | The retention setting itself is shown, at three years or more, with any license it needs in place.                                                                                                                                                     |
| **OPS-01**          | Restored from the nightly backup. The item is removed from the recycle bin first.                                                                                                                                                                      |
| **OPS-03**          | One of the ten drawings is revised the day before, to show that the offline copy is current.                                                                                                                                                           |

#### 7. What must be in place first

| **By**              | **What**                                                                                                   | **From**                      |
|---------------------|------------------------------------------------------------------------------------------------------------|-------------------------------|
| Sept. 16, noon      | Defect log and record lists reach Henry Hawkins.                                                           | J. Wood                       |
| Sept. 18            | This plan is approved. Larkfield states which defects 1.5.0 will correct, with dates for the rest.         | J. Wood, L. Wright; Larkfield |
| Sept. 23            | Release 1.5.0 on the test site, with a list of what changed in each component.                             | Larkfield                     |
| Sept. 25            | Reload finished, with size and hash for every file loaded. Delta connector and offline kiosk copy working. | Larkfield; O. Hart for kiosks |
| Sept. 25            | Role matrix, dated ITAR entitlement list, and hold register to hand.                                       | I. Banks; K. Wang             |
| Sept. 28, 8:00 a.m. | Indexing complete. New RDMS export and effective access list delivered.                                    | Larkfield; O. Hart            |

If the last line is not met, testing does not start and I tell Ms. Wood the same morning. There are no spare days: no hours can be released after October 9.

#### 8. Reporting and decision

- A failed Critical test is reported to Ms. Wood the same day. Corrections then wait for release 1.6.0 on October 14, after testing ends, so a failure cannot be repaired within this cycle.

- A summary goes to Ms. Wood on Thursday evening, October 8. Final results follow by noon on October 9.

- Acceptance needs all of: 22 of 22 Critical tests passed; at least 49 of 51 passed; no Severity 1 or 2 defect open.

- If these are met, cutover can take the weekend of October 24 and 25, after the freeze. The cutover includes a delta load of everything added to PlantFile since August 21, checked as in MIG-06.

#### 9. Assumptions

- Hours per test are those in RM-UAT-01, Section 9.

- Larkfield delivers release 1.5.0 on September 23 with the contents described in its e-mail of September 11.

- The delta connector and kiosk copy are ready, although 1.5.0 as described does not cover the kiosks.

- Larkfield's support is included in the contract price for this one cycle (SOW 7.6).

#### 10. Approval

| **Name**        | **Title**                             | **Signature** | **Date** |
|-----------------|---------------------------------------|---------------|----------|
| Judith Wood     | Director, Quality Systems and Records |               |          |
| Lawrence Wright | VP Operations                         |               |          |

#### Appendix: the 41 tests in register order

| **Test** | **Requirement**                                                                                                                                                                        | **Rank**  | **Cycle 1**  | **Tester**    | **Day**    | **Hours** | **New rule** |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|--------------|---------------|------------|-----------|--------------|
| MIG-01   | Every record and revision held in PlantFile is carried into RDMS.                                                                                                                      | Critical  | Fail         | K. Wang       | 9/28       | 3         | Yes          |
| MIG-02   | Migrated files are true copies of the PlantFile originals.                                                                                                                             | Critical  | Fail         | K. Wang       | 10/2, 10/5 | 5         | Yes          |
| MIG-03   | ITAR-controlled records are held only in the ITAR libraries.                                                                                                                           | Critical  | Fail         | I. Banks      | 9/29, 10/1 | 3         | Yes          |
| MIG-04   | Migrated files open in the RDMS viewer or native application.                                                                                                                          | Major     | Pass         | K. Wang       | 10/8, 10/9 | 3         | Yes          |
| MIG-06   | A delta load adds new and changed PlantFile records only.                                                                                                                              | Major     | Not run      | D. Cunningham | 9/29, 9/30 | 3         | Yes          |
| META-01  | Every migrated record carries the retention label for its record class.                                                                                                                | Critical  | Fail         | K. Wang       | 9/30       | 2         | Yes          |
| META-02  | The revision level of each document is carried over.                                                                                                                                   | Major     | Fail         | O. Hart       | 9/29       | 2         | Yes          |
| META-03  | Trigger and approval dates are carried over and used correctly by RDMS.                                                                                                                | Critical  | Fail         | D. Cunningham | 9/28       | 2         | Yes          |
| META-04  | Part, job and heat lot numbers are carried over exactly.                                                                                                                               | Major     | Pass         | O. Hart       | 10/7       | 2         |              |
| META-05  | Required fields cannot be left empty when a document is filed.                                                                                                                         | Major     | Inconclusive | D. Cunningham | 9/30       | 1         |              |
| SEC-01   | Each role sees and edits only the libraries in the role matrix.                                                                                                                        | Critical  | Inconclusive | K. Wang       | 10/6       | 4         | Yes          |
| SEC-02   | Shop-floor users cannot reach HR-restricted records.                                                                                                                                   | Critical  | Inconclusive | K. Wang       | 10/5       | 2         | Yes          |
| SEC-03   | The ITAR libraries are open to U.S. persons with a need to know, and to a foreign person only where Export Compliance holds a current authorization. Those entitled can do their work. | Critical  | Fail         | I. Banks      | 10/1, 10/6 | 3         | Yes          |
| SEC-04   | Records cannot be shared outside YMH.                                                                                                                                                  | Critical  | Pass         | K. Wang       | 10/7       | 1         |              |
| SEC-05   | A disabled account cannot open RDMS.                                                                                                                                                   | Major     | Pass         | A. Carr       | 10/7       | 1         |              |
| SEC-06   | A change of group membership takes effect within 60 minutes.                                                                                                                           | Major     | Pass         | A. Carr       | 10/7       | 1         |              |
| WF-01    | A new or revised document is released only after Document Control and Quality approval, in that order.                                                                                 | Critical  | Inconclusive | A. Carr       | 9/28, 9/29 | 3         | Yes          |
| WF-02    | An author cannot approve his or her own document.                                                                                                                                      | Critical  | Inconclusive | A. Carr       | 10/2       | 2         | Yes          |
| WF-03    | A rejected document returns to its author with the reviewer's comments.                                                                                                                | Major     | Pass         | A. Carr       | 9/29, 10/1 | 1         |              |
| WF-04    | Release of a new revision withdraws the old one from shop-floor view.                                                                                                                  | Critical  | Pass         | A. Carr       | 10/5       | 2         |              |
| WF-05    | Engineering changes are approved by Quality and Engineering in parallel.                                                                                                               | Major     | Inconclusive | A. Carr       | 10/6       | 2         | Yes          |
| WF-06    | An approval outstanding for three working days is escalated to the supervisor.                                                                                                         | Major     | Pass         | A. Carr       | 9/28, 10/1 | 1         | Yes          |
| WF-07    | A document released with a future effective date stays hidden until that date.                                                                                                         | Major     | Not run      | A. Carr       | 10/8, 10/9 | 2         |              |
| RET-01   | New records are labeled automatically by record class.                                                                                                                                 | Critical  | Inconclusive | K. Wang       | 9/28, 9/29 | 2         | Yes          |
| RET-02   | A declared record is locked against change and deletion.                                                                                                                               | Critical  | Inconclusive | D. Cunningham | 10/6       | 2         | Yes          |
| RET-03   | Records under an active legal hold are never proposed for destruction.                                                                                                                 | Critical  | Fail         | K. Wang       | 9/29       | 3         | Yes          |
| RET-04   | RDMS proposes for destruction exactly those records whose retention has run out.                                                                                                       | Critical  | Fail         | K. Wang       | 9/30, 10/1 | 5         | Yes          |
| RET-05   | Nothing is destroyed without a named reviewer's approval.                                                                                                                              | Critical  | Pass         | D. Cunningham | 10/5       | 2         |              |
| RET-06   | A destruction record is kept for each destroyed item.                                                                                                                                  | Major     | Not run      | D. Cunningham | 10/8       | 2         | Yes          |
| RET-07   | A retention label cannot be removed or changed by a contributor.                                                                                                                       | Major     | Pass         | D. Cunningham | 10/9       | 1         |              |
| SRCH-02  | The text of scanned records can be searched.                                                                                                                                           | Major     | Inconclusive | K. Wang       | 10/8       | 3         | Yes          |
| SRCH-03  | Search never shows a user a record the user may not open.                                                                                                                              | Critical  | Inconclusive | I. Banks      | 10/8       | 2         | Yes          |
| CAP-01   | Barcode cover sheets index shop travelers on scanning.                                                                                                                                 | Major     | Inconclusive | O. Hart       | 10/8       | 2         | Yes          |
| ESG-01   | A digitally signed PDF keeps a valid signature after filing.                                                                                                                           | Critical  | Fail         | O. Hart       | 10/5       | 1         | Yes          |
| ESG-02   | Printed controlled copies show approver, date and meaning of approval.                                                                                                                 | Major     | Pass         | A. Carr       | 10/1       | 1         |              |
| AUD-01   | Views, downloads, edits and deletions are logged with user and time.                                                                                                                   | Critical  | Pass         | D. Cunningham | 10/7       | 2         |              |
| AUD-02   | The audit trail identifies the individual who approved each release.                                                                                                                   | Critical  | Fail         | A. Carr       | 9/30       | 2         | Yes          |
| AUD-03   | Audit entries can be retrieved for at least three years (customer clause Q-14).                                                                                                        | Major     | Fail         | K. Wang       | 10/1       | 1         | Yes          |
| OPS-01   | A lost record can be restored from backup with its metadata within eight business hours.                                                                                               | Critical  | Inconclusive | K. Wang       | 10/5, 10/7 | 4         | Yes          |
| OPS-03   | The shop floor can read current documents during an internet outage.                                                                                                                   | Major     | Not run      | O. Hart       | 10/2, 10/5 | 3         | Yes          |
| RPT-01   | The monthly filing report can be run by Document Control.                                                                                                                              | Desirable | Pass         | D. Cunningham | 10/9       | 1         |              |

## 3\_Memorandum\_RDMS\_Acceptance.docx

[Open the file](output/3_Memorandum_RDMS_Acceptance.docx) · Word document, 40 KB

**MEMORANDUM**

**To:** Judith Wood, Director, Quality Systems and Records  
Lawrence Wright, VP Operations

**From:** Kelly Wang, Document Management Specialist

**Date:** September 16, 2026

**Subject:** New records system: do not accept it yet; October 1 cannot be met

**Recommendation.** Ms. Wood should not sign the Certificate of Acceptance. She should send the attached notice of rejection **before noon today**. The system fails its acceptance tests, and signing would start the erasure of the old system while the new one is incomplete. The earliest go-live I can support is **Monday, October 26**, if a second round of tests passes. Silence is not safe: without a written answer by **Friday, September 18**, the contract treats the system as accepted.

**Background.** RDMS is to replace PlantFile, which holds our 4,377 controlled drawings and quality records. Larkfield Content Systems built it and loaded a full copy for testing. Acceptance requires that all 22 critical tests pass, that 95% of all 51 tests pass, and that no serious defect (Severity 1 or 2) is open.

#### What I found

| **51 tests**     | **Passed** | **Failed** | **Run, but proves nothing either way** | **Not run** | **Pass rate**             |
|------------------|------------|------------|----------------------------------------|-------------|---------------------------|
| Larkfield        | 45         | 1          | 0                                      | 5           | 88.2% (reported as 97.8%) |
| My determination | 21         | 13         | 12                                     | 5           | 41.2%                     |

Larkfield leaves the five tests it did not run out of its percentage. By the plan's count its own figures also fall short of 95%. I count 4 of the 22 critical tests as passed, and 17 serious defects are open. Four findings matter most:

1.  **Records we must keep would be destroyed.** At 2:00 a.m. on October 1 RDMS is set to begin disposing of a list of 1,306 items. I checked every line: 266 must not be destroyed. Of these, 214 are under legal hold, nearly all for the Ansonia tail rotor fitting; 101 belong to flight-safety parts and must be kept 40 years, not 10; and 23 are a year early because dates were loaded in the wrong time zone. Some fall under more than one heading.

2.  **PlantFile is the only complete copy, and signing erases it.** Larkfield wipes PlantFile within five days of acceptance unless we forbid it in writing first. Yet 70 drawing records never reached RDMS, 27 files were cut off at 10 MB, and 44 signed certificates were altered. The totals agreed only because another 70 records were loaded twice. The Ansonia hold also covers records "in any system", so PlantFile itself must be preserved while that hold stands.

3.  **Export-controlled records were open to all staff.** 64 records controlled under ITAR, the U.S. arms export rules, are in general libraries. The audit log shows two employees with no export authorization on file opening seven ITAR records: account e1187, our own tester, five on August 26; and account e1266, two on August 27 and September 3, one of them downloaded. Mr. Banks must assess, with counsel, whether this has to be reported. Meanwhile seven entitled employees are locked out.

4.  **The audit trail does not meet our obligations.** Approvals are logged to a system account, not to the person who approved. Entries are kept 180 days; customer clause Q-14 requires three years.

Not all of this is Larkfield's doing. Some wrong labels and holds came from PlantFile fields that we had not kept up. I also made eleven of the Cycle 1 runs myself, and three results I had passed (SEC-01, ESG-01, AUD-02) do not stand.

#### What must be done

| **By**               | **Action**                                                                                                                                                                                                   | **Who**            |
|----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| Today, noon          | Sign and send the letter and workbook. The letter forbids Larkfield to wipe PlantFile or run the October 1 destruction. Defects reported after noon miss the September 23 release and wait until October 14. | J. Wood            |
| Today                | Close off the 64 ITAR records, and remove the two accounts that still reach the ITAR libraries without entitlement (e1187, e1275). Begin the export review.                                                  | O. Hart, I. Banks  |
| Fri., Sept. 18       | Approve the Cycle 2 test plan. Ask counsel to confirm how I have read the Ansonia hold.                                                                                                                      | J. Wood, L. Wright |
| Wed., Sept. 23       | Place the PlantFile extension order for October with Dunmore Software: \$4,150. Without it PlantFile takes no new records or revisions from October 1.                                                       | L. Wright          |
| Sept. 23 to 28       | Larkfield installs the corrected release, reloads 141 records and re-indexes the site.                                                                                                                       | Larkfield          |
| Sept. 28 to Oct. 9   | Second round: 41 tests, using all 90 hours released.                                                                                                                                                         | Five YMH testers   |
| Fri., Oct. 9, 4 p.m. | Results to the Steering Committee, which meets on Tuesday, October 13. Ms. Wood signs the certificate only if every criterion is met.                                                                        | K. Wang, J. Wood   |

#### What it means for October 1

October 1 cannot be met. Corrections arrive on September 23, and testing needs until October 9; less than half of the hours fall before the last weekend ahead of the October 6 to 23 change freeze. Cutover takes a full weekend, so the first one open is October 24 and 25, with live use on October 26. PlantFile stays in use through the AS9100 audit of October 20 to 22.

**Cost.** \$4,150 for October, and the same for each further month if the date slips. We also give up the \$4,000 credit Larkfield offers for signing by Friday; it is not worth what signing would cost us. The final payment of \$58,380 is not due until acceptance.

**Main risk.** The hours allow no margin. Two tests must be left out, and 95% allows only two without a pass, so all 41 others must pass. One more tester hour would let us run the smaller of the two and allow one failure; I suggest asking for it. If the second round fails, Larkfield's support for a third costs \$185 an hour, and the date moves again.

**Decisions needed.** Ms. Wood: sign the letter today. Mr. Wright: approve the \$4,150, and take October 26 to the Steering Committee as the planning date in place of October 1.

## 4\_Letter\_to\_Larkfield\_Notice\_of\_Rejection.docx

[Open the file](output/4_Letter_to_Larkfield_Notice_of_Rejection.docx) · Word document, 42 KB

**Yellow Mill Hydraulics, Inc.**

Bridgeport, Connecticut

September 16, 2026

By e-mail: gmartin@larkfieldcontent.com

Mr. Gary Martin  
Project Manager  
Larkfield Content Systems, LLC  
Shelton, Connecticut

**Notice of rejection: RDMS, Cycle 1 closeout package LCS-CP-04  
Statement of Work LCS-2026-017, Section 7**

Dear Mr. Martin:

Yellow Mill Hydraulics rejects the Deliverable, RDMS release 1.4.2. This letter is our notice of rejection under Section 7.2. I will not be signing the Certificate of Acceptance.

We judged all 51 tests from the exports and logs. Of these, 21 passed, 13 failed, 12 were inconclusive and 5 were not run. That is 41.2% against the 95% required. Only 4 of 22 Critical tests passed, and 17 defects of Severity 1 or 2 are open. None of the three exit criteria in RM-UAT-01 is met. They would not be met on your own figures either: 45 of 51 is 88.2%, and D-01 is an open Severity 2 defect.

Attachment A names each test that has not been passed, with the nonconformance or the reason, as Section 7.3 requires. Attachment B names 13 tests that passed but must be repeated, because release 1.5.0 changes what they tested. The enclosed workbook gives the evidence, the defect log and the affected records.

##### Instructions that take effect now

1.  **Do not wipe PlantFile.** This is our written instruction under Section 9.1. The PlantFile server and database, and all copies and backups you hold, are to be left intact. The instruction stands after any later Acceptance, until I withdraw it in writing.

2.  **Do not run any disposition of Yellow Mill records.** The run set for 2:00 a.m. on October 1 is not to take place, and the job is to be disabled. Of the 1,306 items proposed, 266 must not be destroyed. Testing uses only records created for the purpose.

3.  **Restrict 65 items today.** They are ITAR-controlled and stand in libraries open to all staff (workbook, list L05). Please do this with Otis Hart.

4.  **Do not prepare for go-live on October 1.** We will give you a new date after the next test cycle.

##### What we need corrected

This letter reaches you before the cut-off for release 1.5.0, noon today. We ask that every open defect that the log assigns to Larkfield, Severity 1 to 3, be corrected in that release, or in the reload of September 24 and 25. The "Corrections" sheet has one row for each record and the value to set. In summary:

| **Correction**                                          | **Records**               | **Defect** | **List** |
|---------------------------------------------------------|---------------------------|------------|----------|
| Load records never loaded                               | 70                        | D-08       | L01      |
| Reload files cut off at 10 MB                           | 27                        | D-10       | L03      |
| Reload signed certificates, without OCR                 | 44                        | D-11       | L04      |
| Remove second copies                                    | 70                        | D-09       | L02      |
| Move ITAR-controlled records                            | 64                        | D-13       | L05      |
| Correct or add retention labels                         | 187                       | D-14, D-15 | L06, L07 |
| Set legal holds / release them                          | 654 / 66                  | D-17, D-18 | L08, L09 |
| Correct trigger dates loaded as midnight UTC            | all dated items; check 60 | D-16       | L10      |
| Restore the revision "-"                                | 247                       | D-04       | L11      |
| Make the text of scanned TIFF and Word files searchable | 114                       | D-23       | L16      |
| Show that Office file content is unchanged              | 978 items                 | D-12       | L14      |

Four corrections concern the configuration: approvals recorded under the approver's own name (D-20), audit entries kept for at least three years (D-21), ITAR access built from our entitlement list (D-03 and D-19, list L13), and the delta connector and offline kiosk copy (D-24 and D-25). Where a wrong value was already in PlantFile, the lists supply the right one.

##### Please confirm in writing by Friday, September 18

- that the instructions above have been carried out;

- which defects release 1.5.0 will correct, and the date for any it will not. You have said it does not change search, scanning or hosting, so please address D-23 and D-25 in particular;

- the name of every person who uses the accounts svc-lcs-admin, svc-lcs-flow and hhawkins.lcs, and whether each is a U.S. person. These accounts can open our ITAR libraries.

##### The next test cycle

Under Section 7.6 we will carry out one further test cycle from September 28 to October 9, and your support for it is included in the price. Yellow Mill staff will run every test, on /sites/ymh-rdms-uat only. Two of the Cycle 1 passes were in fact run by Larkfield accounts as if by a shop-floor user, one was a repeat made from Mr. Hawkins's account, and one was run on your development site. We cannot accept results obtained in that way. By 8:00 a.m. on September 28 we need indexing complete, a new RDMS export, and the size and hash of every reloaded file. After that, please change nothing on the test site without my written agreement.

We do not accept your proposal to repeat three tests after go-live and leave the rest to warranty. Signature would be Acceptance of the whole Deliverable (Section 7.5), and reloading records is outside the warranty (Section 8.2). We therefore decline the \$4,000 credit. The final milestone of \$58,380 falls due on Acceptance, not before.

We value the work done so far, and Mr. Hawkins's attention in the coming weeks will matter. Kelly Wang is your contact for the record lists and the schedule. This notice does not waive any right Yellow Mill has under the Statement of Work.

Sincerely,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Judith Wood  
Director, Quality Systems and Records  
Contract Representative, Yellow Mill Hydraulics, Inc.

Attachments: A. Tests not passed in Cycle 1. B. Passed tests to be repeated.  
Enclosure: RDMS Cycle 1 results workbook (.xlsx)  
cc: Lawrence Wright, VP Operations; Henry Hawkins, Larkfield

#### Attachment A. Tests not passed in Cycle 1

Notice under SOW Section 7.3. 30 tests: 13 failed, 12 inconclusive, 5 not run. Details and record numbers are in the workbook.

| **Test** | **Result**   | **Nonconformance, or reason not accepted as passed**                                                                                                             | **Defect**       |
|----------|--------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| MIG-01   | Fail         | 70 PlantFile records are not in RDMS; 70 others are in it twice. Equal totals hid both.                                                                          | D-08, D-09       |
| MIG-02   | Fail         | 27 files cut off at 10 MB. 44 signed certificates altered by OCR. 978 Office files differ and their content has not been shown to be unchanged.                  | D-10, D-11, D-12 |
| MIG-03   | Fail         | 64 records classed USML VIII(h) are ITAR-controlled but stand in general libraries.                                                                              | D-13             |
| MIG-05   | Fail         | Lot rejected. The lot of 1,415 calls for a sample of 125, accepting on 2 and rejecting on 3. 80 were inspected and 3 were illegible.                             | D-22             |
| MIG-06   | Not run      | Not carried out. Delta connector not available.                                                                                                                  | D-24             |
| META-01  | Fail         | 48 records have no label. 139 records of flight-safety parts carry a 10-year label where the schedule requires 40 years.                                         | D-14, D-15       |
| META-02  | Fail         | Revision blank on 247 records where PlantFile shows "-".                                                                                                         | D-04             |
| META-03  | Fail         | Trigger dates loaded as midnight UTC are acted on as the day before. July 1 triggers fall into the wrong fiscal year; retention ends a year early on 60 records. | D-16             |
| META-05  | Inconclusive | Run before release 1.4.2, which re-provisioned the required-field settings. Not evidence for the release offered.                                                | None             |
| SEC-01   | Inconclusive | Run before release 1.4.2, which rebuilt the groups. Results in the audit log also do not agree with Section 4 of the plan.                                       | None             |
| SEC-02   | Inconclusive | Run from svc-lcs-admin, not from a shop-floor account. Direct link and search not tried.                                                                         | None             |
| SEC-03   | Fail         | Two accounts that are not entitled have access through a nested group. Seven that are entitled were removed. Status of Larkfield's own accounts not confirmed.   | D-03, D-19       |
| WF-01    | Inconclusive | Run before release 1.4.2, which rebuilt the release flow.                                                                                                        | None             |
| WF-02    | Inconclusive | Run on the development site, not the test site.                                                                                                                  | None             |
| WF-05    | Inconclusive | No trace of the run in the audit log of either site.                                                                                                             | None             |
| WF-07    | Not run      | Not carried out.                                                                                                                                                 | None             |
| RET-01   | Inconclusive | Run before release 1.4.2, which republished the label policy with new rules.                                                                                     | None             |
| RET-02   | Inconclusive | Tried with a read-only account, which is never offered Edit or Delete. The lock was not tested.                                                                  | None             |
| RET-03   | Fail         | 214 items under active hold are proposed for destruction. 654 records under hold are not held in RDMS. One record was checked.                                   | D-17, D-18       |
| RET-04   | Fail         | 266 of the 1,306 items proposed must not be destroyed, and 33 expired records are missing from the list.                                                         | D-14 to D-18     |
| RET-06   | Not run      | Not carried out. It can be run on the test site.                                                                                                                 | None             |
| SRCH-02  | Inconclusive | Run before indexing was complete. The sample also left out TIFF and Word scans, which have no text layer.                                                        | D-01, D-23       |
| SRCH-03  | Inconclusive | Run from svc-lcs-admin, not from a shop-floor account.                                                                                                           | None             |
| SRCH-06  | Not run      | Not carried out.                                                                                                                                                 | None             |
| CAP-01   | Inconclusive | First run failed. The repeat was run by Larkfield (hhawkins.lcs), not by Yellow Mill staff as Section 3 of the plan requires.                                    | D-07             |
| ESG-01   | Fail         | 44 of the 300 signed certificates in the load were altered after signing. The single certificate uploaded by hand does not answer this.                          | D-11             |
| AUD-02   | Fail         | Approvals are logged to svc-lcs-flow. The entry does not name the person.                                                                                        | D-20             |
| AUD-03   | Fail         | Default settings keep entries for 180 days. Three years are required.                                                                                            | D-21             |
| OPS-01   | Inconclusive | Restored from the recycle bin. The backup was not tested.                                                                                                        | None             |
| OPS-03   | Not run      | Not carried out. Offline copy not configured.                                                                                                                    | D-25             |

#### Attachment B. Passed tests to be repeated

These 13 tests passed in Cycle 1. Release 1.5.0 changes the components they tested, so the passes will not describe the system we are asked to accept. They are to be repeated within the further cycle under Section 7.6: MIG-04, META-04, SEC-04, SEC-05, SEC-06, WF-03, WF-04, WF-06, RET-05, RET-07, ESG-02, AUD-01, RPT-01.

We accept the remaining eight as passed, provided 1.5.0 and the reload leave search, scanning and hosting unchanged: SRCH-01, SRCH-04, SRCH-05, CAP-02, CAP-03, CAP-04, OPS-02, OPS-04.
