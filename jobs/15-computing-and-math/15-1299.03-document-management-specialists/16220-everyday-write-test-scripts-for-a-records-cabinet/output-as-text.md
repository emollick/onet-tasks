# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## QR\_Phase2\_UAT\_Workbook.xlsx

[Open the file](output/QR_Phase2_UAT_Workbook.xlsx) · Excel workbook, 55 KB

**Sheet: Plan**

| UAT WORKBOOK |   |
|---|---|
| Form DC-40 Rev C, Document Control |   |
| Project | Document Management System, Phase 2: Quality Records cabinet. Go-live planned for June 1, 2026. |
| Requirements document and version | Quality Records Requirements v1.2, approved March 20, 2026 |
| System and environment | Stratum Content 7.4, test instance STRATUM-UAT, https://stratum-uat.carthagevalveco.com. Cabinet: Quality Records (QR). |
| Configuration date | 04/10/2026. Export taken by Kai Singh after the configuration freeze. |
| UAT dates and room | May 4 to 8, 2026, Training Room B. AM is 8:30 to 11:30. PM is 1:00 to 4:00. Friday afternoon is held for retests. |
| Prepared by / date | Abebe Friedman, Document Management Specialist / \_\_\_\_\_\_\_\_\_\_\_\_ |
| Approved to start by / date |   |
| In scope | QR-01 to QR-22, tested by 40 scripts, QR-UAT-01 to QR-UAT-40. All six document types (MTR, RIR, NDE, PTR, COC, NCR) and all six roles. |
| Not in scope, and why | QR-23, nightly backup and 8-hour restore: IT test. Kai Singh runs it on April 21 and files the result separately.<br>QR-24, tablet capture at the dock: moved to Phase 3 in Requirements v1.2. It is not being delivered now. |
| Testers, accounts and roles | Malia Carpenter, Receiving Inspector: uat.mcarpenter, QR-RECEIVING<br>Samantha Olson, Quality Records Clerk: uat.solson, QR-RECORDS<br>Oscar Myers, Quality Engineer: uat.omyers, QR-ENGINEER<br>Margaret Murray, Quality Manager: uat.mmurray, QR-MANAGER<br>John Silva, Buyer, Purchasing: uat.jsilva, … |
| Test data used | Test document pack of April 10, 2026: D-01 to D-14 and coversheets C-1 to C-6. One paper set is at Station 1. PDFs are on \\\\cvc-fs2\\uat\\pack.<br>The 59 records already loaded, QR-000101 to QR-000159, and the ERP purchase order and sales order copy.<br>Wrong on purpose: the part number typed for … |
| STANDARD TEXT (leave as is) |   |
| Entry criteria | Configuration frozen. Accounts and test documents in place. Dry run of every script done by the system administrator with no blocking faults. |
| Exit criteria | Every script run. Every Must requirement passed. No open Severity 1 or 2 defects. Severity 3 defects have an owner and a date. |
| Severity 1 | Records lost, changed or shown to someone who should not see them, or the system is down. |
| Severity 2 | A Must requirement fails and there is no workaround. |
| Severity 3 | A Should requirement fails, or a Must fails but there is a workaround the users accept. |
| Severity 4 | Wording, layout or other cosmetic fault. |
| When a step fails | Tester marks Fail, writes what the screen showed, and tells the test lead. The test lead logs it on Defect Log and says whether to carry on. |
| Retest | Fixed scripts are run again from step 1 by the same tester. |

**Sheet: Scripts**

| Script ID | Script title | Req ID | Tester / account | Before you start | Test data | Step | Do this | You should see | What you saw | Pass / Fail | Defect No. | Initials / date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QR-UAT-01 | Scan a stack of four documents with coversheets | QR-01 | Malia Carpenter /<br>uat.mcarpenter | Station 1. Log on as uat.mcarpenter.<br>No other script has to come first.<br>Have the paper set. Put the stack in this order, face up, barcode toward the feeder: C-1, D-01, C-1, D-02 (2 pages), C-2, D-04, C-2, D-05. | Paper: D-01 and D-02 (MTR), D-04 and D-05 (RIR), two C-1 and two C-2 coversheets. 9 sheets in all. | 1 | Open Capture &gt; Pending. | The list is empty. |   |   |   |   |
| QR-UAT-01 |   |   |   |   |   | 2 | Place the 9-sheet stack in the scanner. | 9 sheets are in the feeder, with a C-1 coversheet on top. |   |   |   |   |
| QR-UAT-01 |   |   |   |   |   | 3 | Start Capture &gt; Scan Batch. | All 9 sheets feed through with no jam or error. |   |   |   |   |
| QR-UAT-01 |   |   |   |   |   | 4 | Open Capture &gt; Pending. | 4 documents are listed: 2 of type MTR and 2 of type RIR. |   |   |   |   |
| QR-UAT-01 |   |   |   |   |   | 5 | Open the MTR with certificate TC-44871. | 1 page, Tri-County Alloy Forge. Type is already MTR. No coversheet page. |   |   |   |   |
| QR-UAT-01 |   |   |   |   |   | 6 | Open the MTR with certificate 25-10873. | 2 pages, Monongahela Castings. Page 2 is the process record. No coversheet page. |   |   |   |   |
| QR-UAT-01 |   |   |   |   |   | 7 | Open the RIR numbered RIR-26-0188. | 1 page. Type is already RIR. No coversheet page. |   |   |   |   |
| QR-UAT-01 |   |   |   |   |   | 8 | Open the RIR numbered RIR-26-0058. | 1 page. Type is already RIR. No coversheet page. |   |   |   |   |
| QR-UAT-01 |   |   |   |   |   | 9 | In Search &gt; Index Search, search Mill Cert No. = TC-44871. | 0 documents found. A scanned document is not on file until it is filed. |   |   |   |   |
| QR-UAT-02 | File the two scanned MTRs | QR-03<br>QR-04<br>QR-05<br>QR-18 | Malia Carpenter /<br>uat.mcarpenter | Station 1. Log on as uat.mcarpenter.<br>Must be done first: QR-UAT-01.<br>The four documents scanned in QR-UAT-01 are in Pending. | D-01: Tri-County cert TC-44871, heat 7K2214.<br>D-02: Monongahela cert 25-10873, heat M60931. Use the cert date, not the pour or ship date.<br>The mill prints the PO number without "P-". Type it with "P-". | 1 | In Capture &gt; Pending, open the MTR with certificate TC-44871. | The page and the MTR index fields show. |   |   |   |   |
| QR-UAT-02 |   |   |   |   |   | 2 | Type P-118402 in PO No. and press Tab. | Supplier fills in with Tri-County Alloy Forge Inc. |   |   |   |   |
| QR-UAT-02 |   |   |   |   |   | 3 | Type these. Leave Material Grade empty.<br>Mill Cert No.: TC-44871<br>Document Date: 03/11/2026<br>Heat No.: 7K2214 | The values show as typed. Material Grade is empty. |   |   |   |   |
| QR-UAT-02 |   |   |   |   |   | 4 | Select File. | Message: Required field missing: Material Grade. Document saved to Pending. |   |   |   |   |
| QR-UAT-02 |   |   |   |   |   | 5 | In Capture &gt; Pending, open the MTR with certificate TC-44871 again. | Still there: P-118402, Tri-County Alloy Forge Inc., TC-44871, 03/11/2026, 7K2214. Material Grade is empty. |   |   |   |   |
| QR-UAT-02 |   |   |   |   |   | 6 | Choose ASTM A105 in Material Grade. | Material Grade shows ASTM A105. |   |   |   |   |
| QR-UAT-02 |   |   |   |   |   | 7 | Select File. | Message: Filed as QR-\_\_\_\_\_\_. Write the number down in the next column. |   |   |   |   |
| QR-UAT-02 |   |   |   |   |   | 8 | In Capture &gt; Pending, open the MTR with certificate 25-10873. | Page 1 of 2 and the MTR index fields show. |   |   |   |   |
| QR-UAT-02 |   |   |   |   |   | 9 | Type P-118377 in PO No. and press Tab. | Supplier fills in with Monongahela Castings Co. |   |   |   |   |
| QR-UAT-02 | File the two scanned MTRs (continued) |   |   |   |   | 10 | Type the rest. Use a small m in the heat number.<br>Mill Cert No.: 25-10873<br>Document Date: 12/19/2025<br>Heat No.: m60931<br>Material Grade: ASTM A216 WCB | Every value is filled in. |   |   |   |   |
| QR-UAT-02 |   |   |   |   |   | 11 | Select File. | Message: Filed as QR-\_\_\_\_\_\_. Write the number down in the next column. |   |   |   |   |
| QR-UAT-02 |   |   |   |   |   | 12 | In Search &gt; Index Search, search Mill Cert No. = 25-10873. | 1 document found: MTR 25-10873. |   |   |   |   |
| QR-UAT-02 |   |   |   |   |   | 13 | Open the document. | MTR 25-10873 opens. |   |   |   |   |
| QR-UAT-02 |   |   |   |   |   | 14 | Select the Properties tab. | Heat No. is M60931, with a capital M. Filed by uat.mcarpenter. Filed on 05/04/2026. |   |   |   |   |
| QR-UAT-02 |   |   |   |   |   | 15 | Select the Retention tab. | Class QR-10. Trigger date 12/19/2025. Eligible date 12/31/2035. |   |   |   |   |
| QR-UAT-03 | File the two scanned RIRs, one accepted and one rejected | QR-03<br>QR-05<br>QR-15<br>QR-18 | Malia Carpenter /<br>uat.mcarpenter | Station 1. Log on as uat.mcarpenter.<br>Must be done first: QR-UAT-01.<br>RIR-26-0188 and RIR-26-0058 from QR-UAT-01 are in Pending. The UAT mailbox is up on the wall screen. | D-04: RIR-26-0188, accepted.<br>D-05: RIR-26-0058, rejected.<br>The part number for D-04 is typed wrong on purpose. QR-UAT-16 corrects it. | 1 | In Capture &gt; Pending, open RIR-26-0188. | The page and the RIR index fields show. |   |   |   |   |
| QR-UAT-03 |   |   |   |   |   | 2 | Type P-118402 in PO No. and press Tab. | Supplier fills in with Tri-County Alloy Forge Inc. |   |   |   |   |
| QR-UAT-03 |   |   |   |   |   | 3 | Type these exactly. The part number is wrong on purpose. Leave Result empty.<br>RIR No.: RIR-26-0188<br>Document Date: 03/16/2026<br>Heat No.: 7K2214<br>Part No.: CV-4300-21 | The values show as typed. Result is empty. |   |   |   |   |
| QR-UAT-03 |   |   |   |   |   | 4 | Select File. | Message: Required field missing: Result. Document saved to Pending. |   |   |   |   |
| QR-UAT-03 |   |   |   |   |   | 5 | In Capture &gt; Pending, open RIR-26-0188 again. | Still there: P-118402, RIR-26-0188, 03/16/2026, 7K2214, CV-4300-21. Result is empty. |   |   |   |   |
| QR-UAT-03 |   |   |   |   |   | 6 | Choose Accept in Result. | Result shows Accept. |   |   |   |   |
| QR-UAT-03 |   |   |   |   |   | 7 | Select File. | Message: Filed as QR-\_\_\_\_\_\_. Write the number down in the next column. |   |   |   |   |
| QR-UAT-03 |   |   |   |   |   | 8 | In Capture &gt; Pending, open RIR-26-0058. | The page and the RIR index fields show. |   |   |   |   |
| QR-UAT-03 |   |   |   |   |   | 9 | Type P-118377 in PO No. and press Tab. | Supplier fills in with Monongahela Castings Co. |   |   |   |   |
| QR-UAT-03 | File the two scanned RIRs, one accepted and one rejected (continued) |   |   |   |   | 10 | Type the rest.<br>RIR No.: RIR-26-0058<br>Document Date: 01/21/2026<br>Heat No.: M60931<br>Part No.: CV-4300-01<br>Result: Reject | Every value shows as typed. |   |   |   |   |
| QR-UAT-03 |   |   |   |   |   | 11 | Select File. | Message: Filed as QR-\_\_\_\_\_\_. Write the number down in the next column. |   |   |   |   |
| QR-UAT-03 |   |   |   |   |   | 12 | Look at the mailbox on the wall screen. | An email for Rejected receipt RIR-26-0058, P-118377. No email for RIR-26-0188, which was accepted. |   |   |   |   |
| QR-UAT-03 |   |   |   |   |   | 13 | In Search &gt; Index Search, search RIR No. = RIR-26-0058. | 1 document found: RIR-26-0058. |   |   |   |   |
| QR-UAT-03 |   |   |   |   |   | 14 | Open the document. | RIR-26-0058 opens. |   |   |   |   |
| QR-UAT-03 |   |   |   |   |   | 15 | Select the Retention tab. | Class QR-20. Trigger date 01/21/2026. Eligible date 12/31/2033. |   |   |   |   |
| QR-UAT-04 | Refuse a bad PO number and a future date, then file a rejected RIR | QR-03<br>QR-04<br>QR-05 | Malia Carpenter /<br>uat.mcarpenter | Station 1. Log on as uat.mcarpenter.<br>No other script has to come first.<br>This must be filed on Monday. Its task is left alone all week so that QR-UAT-33 can see it go overdue. | D-13: RIR-26-0229, flange rings from Ohio Valley Ring &amp; Flange, rejected.<br>P-118999 is not in ERP. | 1 | Use Capture &gt; Import File to bring in \\\\cvc-fs2\\uat\\pack\\D-13.pdf. | D-13 shows in the preview: RIR-26-0229, 1 page. |   |   |   |   |
| QR-UAT-04 |   |   |   |   |   | 2 | Choose document type RIR. | The RIR index fields show. |   |   |   |   |
| QR-UAT-04 |   |   |   |   |   | 3 | Type these.<br>RIR No.: RIR-26-0229<br>Document Date: 04/06/2026<br>Heat No.: R9048C<br>Part No.: CV-FLR-06<br>Result: Reject | The values show as typed. PO No. and Supplier are empty. |   |   |   |   |
| QR-UAT-04 |   |   |   |   |   | 4 | Type 118510 in PO No. and press Tab. | Supplier stays empty. |   |   |   |   |
| QR-UAT-04 |   |   |   |   |   | 5 | Select File. | Message: PO No. must be P- followed by 6 digits. |   |   |   |   |
| QR-UAT-04 |   |   |   |   |   | 6 | Change PO No. to P-118999 and press Tab. | Supplier stays empty. |   |   |   |   |
| QR-UAT-04 |   |   |   |   |   | 7 | Select File. | Message: PO No. not found in ERP. Document saved to Pending. |   |   |   |   |
| QR-UAT-04 |   |   |   |   |   | 8 | In Capture &gt; Pending, open RIR-26-0229. | Still there: RIR-26-0229, 04/06/2026, R9048C, CV-FLR-06, Reject. |   |   |   |   |
| QR-UAT-04 |   |   |   |   |   | 9 | Change PO No. to P-118510 and press Tab. | Supplier fills in with Ohio Valley Ring &amp; Flange. |   |   |   |   |
| QR-UAT-04 |   |   |   |   |   | 10 | Change Document Date to 12/31/2026. | Document Date shows 12/31/2026. |   |   |   |   |
| QR-UAT-04 |   |   |   |   |   | 11 | Select File. | Message: Document Date cannot be later than today. |   |   |   |   |
| QR-UAT-04 |   |   |   |   |   | 12 | Change Document Date to 04/06/2026. | Document Date shows 04/06/2026. |   |   |   |   |
| QR-UAT-04 |   |   |   |   |   | 13 | Select File. | Message: Filed as QR-\_\_\_\_\_\_. Write the number down in the next column. |   |   |   |   |
| QR-UAT-04 |   |   |   |   |   | 14 | In Search &gt; Index Search, search RIR No. = RIR-26-0229. | 1 document found: RIR-26-0229. It was filed once. |   |   |   |   |
| QR-UAT-05 | Find records by one index field at a time | QR-07 | Samantha Olson /<br>uat.solson | Station 2. Log on as uat.solson.<br>No other script has to come first.<br>Clear the last search before each new one. The search time shows under the results. | Records already loaded, QR-000101 to QR-000159. Nothing filed this week changes these counts. | 1 | In Search &gt; Index Search, search Mill Cert No. = 25-10688. | 1 document found: QR-000153 (MTR 25-10688). Search time is 5 seconds or less. |   |   |   |   |
| QR-UAT-05 |   |   |   |   |   | 2 | In Search &gt; Index Search, search RIR No. = RIR-25-0205. | 1 document found: QR-000140 (RIR-25-0205). Search time is 5 seconds or less. |   |   |   |   |
| QR-UAT-05 |   |   |   |   |   | 3 | In Search &gt; Index Search, search Report No. = RT-25-0119. | 1 document found: QR-000146 (NDE RT-25-0119). Search time is 5 seconds or less. |   |   |   |   |
| QR-UAT-05 |   |   |   |   |   | 4 | In Search &gt; Index Search, search COC No. = COC-26011. | 1 document found: QR-000156 (COC-26011). Search time is 5 seconds or less. |   |   |   |   |
| QR-UAT-05 |   |   |   |   |   | 5 | In Search &gt; Index Search, search NCR No. = NCR-25-0041. | 1 document found: QR-000143 (NCR-25-0041). Search time is 5 seconds or less. |   |   |   |   |
| QR-UAT-05 |   |   |   |   |   | 6 | In Search &gt; Index Search, search PO No. = P-117055. | 3 documents found: QR-000141 (MTR 25-10214), QR-000142 (RIR-25-0288), QR-000143 (NCR-25-0041). Search time is 5 seconds or less. |   |   |   |   |

… (388 more rows in the original file)

**Sheet: Traceability**

| Req ID | Requirement (short) | Priority | Script ID | Steps | Note |
|---|---|---|---|---|---|
| QR-01 | Scan a stack with coversheets. One document per coversheet, type from the barcode, coversheet left out. | Must | QR-UAT-01<br>QR-UAT-08<br>QR-UAT-21 | 4-8<br>3-6<br>3 | All six coversheet types are scanned. Both stacks include a 2-page document. |
| QR-02 | Import a PDF. Every page is kept and it can be exported again. | Must | QR-UAT-13<br>QR-UAT-15 | 1, 5, 7-9<br>1, 7-9 | QR-UAT-13 is the 1-page emailed certificate. QR-UAT-15 is a 2-page PDF, imported and exported. |
| QR-03 | Cannot file until every required field is filled in. Waits in Pending, nothing typed is lost. | Must | QR-UAT-02<br>QR-UAT-03<br>QR-UAT-04<br>QR-UAT-09<br>QR-UAT-10<br>QR-UAT-11<br>QR-UAT-21 | 4, 5, 7<br>4, 5, 7<br>8<br>5, 6, 8<br>4, 5, 7, 11, 12, 14<br>8<br>6, 7, 9 | Each of the six document types is tried once with one required field empty. Not every field of every type is tried. |
| QR-04 | PO numbers, sales order numbers and dates are checked and bad values refused. Heat numbers stored in capitals. | Must | QR-UAT-02<br>QR-UAT-04<br>QR-UAT-11 | 14<br>5, 7, 11, 13<br>5, 7, 10 | Refused: PO with no P-, sales order with no SO-, both kinds of number not in ERP, and a future date. The 12 and 20 character limits are configuration settings, not part of QR-04, and are not tested. |
| QR-05 | Supplier and customer fill in from ERP and cannot be typed over. Order numbers not in ERP are refused. | Should | QR-UAT-02<br>QR-UAT-03<br>QR-UAT-04<br>QR-UAT-07<br>QR-UAT-09<br>QR-UAT-10<br>QR-UAT-11 | 2<br>2<br>7, 9<br>3, 4<br>2, 3<br>9<br>7, 9 | Type-over is tried on Supplier (QR-UAT-07) and Customer (QR-UAT-09). |
| QR-06 | Warns when a document is already on file. User can cancel, or file a new version with that right. | Must | QR-UAT-12<br>QR-UAT-15<br>QR-UAT-25 | 5-7, 12-14<br>5, 6<br>5, 6 | QR-UAT-12: Receiving can only cancel. QR-UAT-25: Records can file a new version. QR-UAT-15: same supplier and heat with another cert number gives no warning, as changed in v1.1.<br>Dry run: check what is left in Pending after Cancel. The export does not say. |
| QR-07 | Search any index field, alone or combined, within 5 seconds. Only the current version is listed. | Must | QR-UAT-05<br>QR-UAT-06<br>QR-UAT-17<br>QR-UAT-19<br>QR-UAT-25<br>QR-UAT-37 | 1-13<br>1-10, 12, 13<br>8<br>9<br>7, 11<br>6 | QR-UAT-05 and QR-UAT-06 try every index field except Related RIR No., which is in QR-UAT-19. Counts use loaded records that the week's filing does not change. |
| QR-08 | Words inside a document can be searched within 15 minutes of filing. | Should | QR-UAT-09<br>QR-UAT-13<br>QR-UAT-22 | 12, 13<br>11, 12<br>13 | Scanned: QR-UAT-09. Imported: QR-UAT-13. Each search is made at 15 minutes after filing. |
| QR-09 | Build one PDF certificate package from a sales order number, in order, with bookmarks. | Must | QR-UAT-28<br>QR-UAT-29<br>QR-UAT-30<br>QR-UAT-36 | 3-8<br>6-8, 11<br>12<br>13 | Refused: an order with no COC (QR-UAT-29).<br>Dry run: page counts assume no cover page is added. |
| QR-10 | A corrected document is filed as a new version. The old one stays readable, marked Superseded. | Must | QR-UAT-06<br>QR-UAT-17<br>QR-UAT-22<br>QR-UAT-25 | 12<br>5-8<br>10, 11<br>6-10 | Both routes are used: the duplicate warning (QR-UAT-25) and Document &gt; New Version (QR-UAT-17, QR-UAT-22). |
| QR-11 | Nobody can delete a filed document or remove, replace or reorder its pages. | Must | QR-UAT-14<br>QR-UAT-26<br>QR-UAT-30<br>QR-UAT-31<br>QR-UAT-32<br>QR-UAT-36 | 5, 6<br>7, 9<br>3-7, 9, 14, 15<br>3-5, 7<br>4-8, 10, 13<br>4-8, 10, 15 | Every role's Document menu is checked on each type it can see. The Delete key is tried by three roles with a 2-page record open (QR-UAT-30, QR-UAT-32, QR-UAT-36). |
| QR-12 | Index values can be corrected by users with that right, and only with a reason. | Must | QR-UAT-16<br>QR-UAT-22<br>QR-UAT-39 | 3, 5, 7-9, 11<br>5, 7, 12<br>3 | Refused: saving with no reason (both roles with the right), and Records on an NCR, where it has no right. |
| QR-13 | Each role can do what the role table allows, by document type, and nothing more. | Must | QR-UAT-12<br>QR-UAT-14<br>QR-UAT-16<br>QR-UAT-17<br>QR-UAT-18<br>QR-UAT-19<br>QR-UAT-21<br>QR-UAT-22<br>QR-UAT-25<br>QR-UAT-26<br>QR-UAT-27<br>QR-UAT-28<br>QR-UAT-30<br>QR-UAT-31<br>QR-UAT-32<br>QR-UAT-35<br>QR-UAT-36 | 5<br>1-8<br>3, 11<br>3<br>4<br>6<br>9<br>3, 8, 10<br>5<br>1-10<br>1-3<br>1, 3<br>1-12<br>1-9, 15<br>1-11, 14<br>6, 10<br>1-13 | Can and cannot, by role:<br>Receiving 14. Records 30. Engineering 32. Quality Manager 36. Purchasing 26 and 27. Customer Service 28 and 31.<br>The other scripts show a right in use.<br>Dry run: check that the type list in Import File shows only types the role can add. The export does not say. |
| QR-14 | No right to a type means no sign the document exists: not in results, hit count or direct link. | Must | QR-UAT-14<br>QR-UAT-26<br>QR-UAT-27<br>QR-UAT-28<br>QR-UAT-31 | 4, 9-15<br>6<br>3-13<br>8<br>2, 10-14 | Index search, hit count, full text and direct link are tried for each role with a closed type: Receiving, Purchasing and Customer Service. |
| QR-15 | A filed rejected RIR sends a task to Quality Engineering, who opens an NCR or returns it with a comment. | Must | QR-UAT-03<br>QR-UAT-07<br>QR-UAT-19<br>QR-UAT-20<br>QR-UAT-24 | 11, 12<br>6, 7<br>1-3, 6, 7<br>2, 4, 5<br>1, 2 | One task becomes an NCR, one is returned. Samantha files RIR-26-0221 so that she gets it back on Wednesday.<br>Dry run: get the message for a return with no comment. It is not in the Messages list. |
| QR-16 | A rejected receipt not acted on by the end of the second business day goes to the Quality Manager too. | Should | QR-UAT-33<br>QR-UAT-37 | 1-4<br>1 | Filed Monday, due Wednesday 5:00 PM, checked 5:15 PM, seen Thursday. This cannot be dry run in one day. |
| QR-17 | A filed NCR goes to the Quality Manager, who approves or returns it. Approval closes it. | Must | QR-UAT-19<br>QR-UAT-21<br>QR-UAT-34<br>QR-UAT-37 | 8<br>10<br>1, 2, 5, 8, 10, 11, 14, 15<br>1, 2, 5, 6 | One NCR is approved, one returned. Refused: a return with no comment. |
| QR-18 | Retention class and eligible date are set by the system at filing, from RS-04. | Must | QR-UAT-02<br>QR-UAT-03<br>QR-UAT-07<br>QR-UAT-09<br>QR-UAT-11<br>QR-UAT-13<br>QR-UAT-19<br>QR-UAT-21<br>QR-UAT-23<br>QR-UAT-29<br>QR-UAT-34 | 15<br>15<br>10<br>11<br>13<br>10<br>11<br>13<br>3, 6<br>3<br>6, 15 | All four classes are checked. QR-40 is checked before and after the NCR closes. |
| QR-19 | NDE, PTR and COC retention starts when the order ships. The eligible date appears after that. | Must | QR-UAT-09<br>QR-UAT-11<br>QR-UAT-23<br>QR-UAT-29 | 11<br>13<br>3<br>3 | Before shipping: QR-UAT-11. After: QR-UAT-23. Needs Kai's ship date on Tuesday and the overnight ERP load, so it cannot be dry run in one day. |
| QR-20 | Held records stay out of Disposition Review. Records or the Quality Manager can hold, only the Quality Manager can release. | Must | QR-UAT-18<br>QR-UAT-30<br>QR-UAT-35<br>QR-UAT-39 | 4, 6-8<br>11<br>1, 2, 6, 7, 10, 11, 14, 15<br>6 | Includes records held before UAT, a hold by each role, and Records having no Release Hold. |
| QR-21 | Quality Manager approves (destroys all versions, with certificate) or declines (next review in 12 months). | Must | QR-UAT-40 | 1-7, 9, 10, 12 | QR-000102 has two versions by then, so "all versions" is tested. If QR-UAT-40 must be repeated, QR-000102 needs a restore.<br>Dry run: check where the certificate opens, how a destroyed record shows in search, and that next review counts from the day of decline. |
| QR-22 | Audit trail lists every event with user, date and time. Nobody can edit it. CSV export. | Must | QR-UAT-30<br>QR-UAT-38<br>QR-UAT-39<br>QR-UAT-40 | 10<br>3-10<br>3, 6<br>8, 13 | QR-UAT-38: filing, viewing, printing, exporting, new version, edit refused, CSV. QR-UAT-39: correction and hold. QR-UAT-40: disposition. |
| QR-23 | Nightly backup, restore within 8 hours. | Must | None | None | Not in UAT. IT test: Kai Singh runs the backup and restore test on April 21 and files the result separately. |
| QR-24 | Photograph and file from a tablet at the dock. | Should | None | None | Not in UAT. Moved to Phase 3 in Requirements v1.2 (March 20, 2026). Not being delivered now. |

**Sheet: Schedule**

| Date | Session | Order | Script ID | Script title | Tester | Station | Est. minutes | Must come after |
|---|---|---|---|---|---|---|---|---|
| 2026-05-04 | AM | 1 | QR-UAT-01 | Scan a stack of four documents with coversheets | Malia Carpenter | Station 1 (scanner) | 20 | None |
| 2026-05-04 | AM | 2 | QR-UAT-02 | File the two scanned MTRs | Malia Carpenter | Station 1 (scanner) | 40 | QR-UAT-01 |
| 2026-05-04 | AM | 3 | QR-UAT-03 | File the two scanned RIRs, one accepted and one rejected | Malia Carpenter | Station 1 (scanner) | 35 | QR-UAT-01 |
| 2026-05-04 | AM | 4 | QR-UAT-04 | Refuse a bad PO number and a future date, then file a rejected RIR | Malia Carpenter | Station 1 (scanner) | 40 | None |
| 2026-05-04 | AM | 1 | QR-UAT-05 | Find records by one index field at a time | Samantha Olson | Station 2 | 35 | None |
| 2026-05-04 | AM | 2 | QR-UAT-06 | Find records by combined fields, and only the current version | Samantha Olson | Station 2 | 35 | QR-UAT-05 |
| 2026-05-04 | AM | 3 | QR-UAT-07 | File a rejected RIR that will be returned | Samantha Olson | Station 2 | 20 | None |
| 2026-05-04 | PM | 1 | QR-UAT-08 | Scan the SO-26118 reports with coversheets | Samantha Olson | Station 1 (scanner) | 20 | None |
| 2026-05-04 | PM | 2 | QR-UAT-09 | File the NDE report and find words inside it | Samantha Olson | Station 1 (scanner) | 40 | QR-UAT-08 |
| 2026-05-04 | PM | 3 | QR-UAT-10 | File the PTR and the COC for SO-26118 | Samantha Olson | Station 1 (scanner) | 40 | QR-UAT-08 |
| 2026-05-04 | PM | 4 | QR-UAT-11 | Refuse a bad sales order number, then file a PTR before the order ships | Samantha Olson | Station 1 (scanner) | 35 | None |
| 2026-05-05 | AM | 1 | QR-UAT-12 | Refuse a second copy of a filed MTR and a filed RIR | Malia Carpenter | Station 2 | 35 | QR-UAT-02, QR-UAT-03 |
| 2026-05-05 | AM | 2 | QR-UAT-13 | Import an emailed certificate, export it, and find words inside it | Malia Carpenter | Station 2 | 40 | None |
| 2026-05-05 | AM | 3 | QR-UAT-14 | Receiving: what the role can and cannot do | Malia Carpenter | Station 2 | 35 | QR-UAT-09 |
| 2026-05-05 | AM | 1 | QR-UAT-15 | Same heat, different cert number: no duplicate warning | Samantha Olson | Station 3 | 25 | QR-UAT-02, QR-UAT-03 |
| 2026-05-05 | AM | 2 | QR-UAT-16 | Correct a wrong part number on a filed RIR | Samantha Olson | Station 3 | 25 | QR-UAT-03 |
| 2026-05-05 | AM | 3 | QR-UAT-17 | Add a second version to an old record | Samantha Olson | Station 3 | 20 | None |
| 2026-05-05 | AM | 4 | QR-UAT-18 | Place a legal hold | Samantha Olson | Station 3 | 15 | None |
| 2026-05-05 | PM | 1 | QR-UAT-19 | Open an NCR from a rejected receipt | Oscar Myers | Station 1 (scanner) | 30 | QR-UAT-03, QR-UAT-04, QR-UAT-07 |
| 2026-05-05 | PM | 2 | QR-UAT-20 | Return a rejected receipt with a comment | Oscar Myers | Station 1 (scanner) | 15 | QR-UAT-07, QR-UAT-19 |
| 2026-05-05 | PM | 3 | QR-UAT-21 | Scan and file an NCR that did not start from a receipt | Oscar Myers | Station 1 (scanner) | 35 | None |
| 2026-05-05 | PM | 4 | QR-UAT-22 | Correct a filed PTR and add a version | Oscar Myers | Station 1 (scanner) | 30 | QR-UAT-10, QR-UAT-19 |
| 2026-05-06 | AM | 1 | QR-UAT-23 | Eligible date appears after the order ships | Samantha Olson | Station 2 | 15 | QR-UAT-11 |
| 2026-05-06 | AM | 2 | QR-UAT-24 | Receive the returned receipt | Samantha Olson | Station 2 | 10 | QR-UAT-20 |
| 2026-05-06 | AM | 3 | QR-UAT-25 | File a corrected MTR as a new version | Samantha Olson | Station 2 | 35 | QR-UAT-02, QR-UAT-12 |
| 2026-05-06 | AM | 1 | QR-UAT-26 | Purchasing: find, read, print and export | John Silva | Station 3 | 30 | QR-UAT-02 |
| 2026-05-06 | AM | 2 | QR-UAT-27 | Purchasing: what the role cannot see or do | John Silva | Station 3 | 30 | QR-UAT-09, QR-UAT-22 |
| 2026-05-06 | PM | 1 | QR-UAT-28 | Build the certificate package for SO-25977 | Roy Martinez | Station 2 | 25 | None |
| 2026-05-06 | PM | 2 | QR-UAT-29 | Build the package for SO-26118, and refuse an order with no COC | Roy Martinez | Station 2 | 25 | QR-UAT-09, QR-UAT-10, QR-UAT-11, QR-UAT-22 |
| 2026-05-07 | AM | 1 | QR-UAT-30 | Records: what the role can and cannot do | Samantha Olson | Station 2 | 35 | None |
| 2026-05-07 | AM | 1 | QR-UAT-31 | Customer Service: what the role can and cannot do | Roy Martinez | Station 3 | 35 | QR-UAT-22 |
| 2026-05-07 | AM | 1 | QR-UAT-32 | Quality Engineering: what the role can and cannot do | Oscar Myers | Station 4 | 35 | None |
| 2026-05-07 | PM | 1 | QR-UAT-33 | See the overdue rejected receipt | Margaret Murray | Station 2 | 15 | QR-UAT-04, QR-UAT-19, QR-UAT-20, QR-UAT-21 |
| 2026-05-07 | PM | 2 | QR-UAT-34 | Approve one NCR and return the other | Margaret Murray | Station 2 | 35 | QR-UAT-19, QR-UAT-21, QR-UAT-33 |
| 2026-05-07 | PM | 3 | QR-UAT-35 | Keep held records out of Disposition Review | Margaret Murray | Station 2 | 35 | QR-UAT-18 |
| 2026-05-07 | PM | 4 | QR-UAT-36 | Quality Manager: what the role can and cannot do | Margaret Murray | Station 2 | 35 | None |
| 2026-05-08 | AM | 1 | QR-UAT-37 | Receive the returned NCR | Oscar Myers | Station 3 | 15 | QR-UAT-33, QR-UAT-34 |
| 2026-05-08 | AM | 1 | QR-UAT-38 | Read, test and export the audit trail | Margaret Murray | Station 2 | 30 | QR-UAT-02, QR-UAT-25, QR-UAT-26 |
| 2026-05-08 | AM | 2 | QR-UAT-39 | Read the audit trail for a correction and a hold | Margaret Murray | Station 2 | 20 | QR-UAT-16, QR-UAT-18, QR-UAT-35 |
| 2026-05-08 | AM | 3 | QR-UAT-40 | Approve one disposition and decline another | Margaret Murray | Station 2 | 40 | QR-UAT-17, QR-UAT-35, QR-UAT-39 |
| 2026-05-08 | PM | None | None | Held for retests. No scripts. | As needed | As needed | 180 | No tester is marked available on Friday afternoon. Release is needed for any retest. |

**Sheet: Defect Log**

| Defect No. | Date | Script ID | Step | Req ID | What happened | Severity | Owner | Fix / decision | Retest date | Status |
|---|---|---|---|---|---|---|---|---|---|---|
