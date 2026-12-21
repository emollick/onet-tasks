# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DC-40\_UAT\_Workbook\_Template.xlsx

[Open the file](inputs/DC-40_UAT_Workbook_Template.xlsx) · Excel workbook, 11 KB

**Sheet: Plan**

| UAT WORKBOOK |   |
|---|---|
| Form DC-40 Rev C, Document Control |   |
| Project |   |
| Requirements document and version |   |
| System and environment |   |
| Configuration date |   |
| UAT dates and room |   |
| Prepared by / date |   |
| Approved to start by / date |   |
| In scope |   |
| Not in scope, and why |   |
| Testers, accounts and roles |   |
| Test data used |   |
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

**Sheet: Traceability**

| Req ID | Requirement (short) | Priority | Script ID | Steps | Note |
|---|---|---|---|---|---|

**Sheet: Schedule**

| Date | Session | Order | Script ID | Script title | Tester | Station | Est. minutes | Must come after |
|---|---|---|---|---|---|---|---|---|

**Sheet: Defect Log**

| Defect No. | Date | Script ID | Step | Req ID | What happened | Severity | Owner | Fix / decision | Retest date | Status |
|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Example (Phase 1)**

| A finished script from the Accounts Payable UAT, October 2025, to show how the form is filled in. Delete this tab before issue. |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Script ID | Script title | Req ID | Tester / account | Before you start | Test data | Step | Do this | You should see | What you saw | Pass / Fail | Defect No. | Initials / date |
| AP-UAT-07 | Refuse a second copy of a filed invoice | AP-11 | Samantha Olson / uat.solson | Log on as uat.solson. AP-UAT-06 has passed, so invoice AP-D-14 is already filed. | AP-D-14 (Norwood Industrial Supply, invoice 88213, \$1,467.20) | 1 | Open Capture &gt; Import File. | The Import File window opens. | Opened | Pass |   | SO 10/14/25 |
|   |   |   |   |   |   | 2 | Drag AP-D-14.pdf from the UAT share into the window. | The invoice shows in the preview pane, 1 page. | 1 page | Pass |   | SO 10/14/25 |
|   |   |   |   |   |   | 3 | Choose type Invoice. Type 88213 in Invoice No. and 2207 in Vendor No., then press Tab. | Vendor Name fills with Norwood Industrial Supply. | Filled | Pass |   | SO 10/14/25 |
|   |   |   |   |   |   | 4 | Type 1467.20 in Amount and 09/22/2025 in Invoice Date. Select File. | Message: Possible duplicate of AP-000212. | No message. It filed as AP-000247. | Fail | D-05 | SO 10/14/25 |
|   |   |   |   |   |   | 5 | Select Cancel. | The window closes and nothing is filed. | Not reached | Not run |   | SO 10/14/25 |
|   |   |   |   |   |   | 6 | Open Search &gt; Index Search. Search Invoice No. = 88213. | 1 document found: AP-000212. | Not reached | Not run |   | SO 10/14/25 |

## Kai\_Singh\_test\_instance\_notes.eml

[Open the file](inputs/Kai_Singh_test_instance_notes.eml) · email, 2 KB

```
From: Kai Singh <ksingh@carthagevalveco.com>
To: Abebe Friedman <afriedman@carthagevalveco.com>
Cc: Katherine Jenkins <kjenkins@carthagevalveco.com>
Date: Mon, 13 Apr 2026 10:18:00 -0400
Subject: Test instance ready for the Quality Records UAT

Abebe,

STRATUM-UAT is set up and frozen. The config export from Friday is in the project folder. Things to know when you write the scripts:

- The 59 preloaded records are image only, with no text behind them. Index search finds them. Full text search only finds documents filed during UAT.
- None of the preloaded records started a workflow. The inboxes are empty now.
- Nothing is reset between sessions. What gets filed on Monday is still there on Friday.
- I print one paper set of the document pack, with plenty of extra coversheets. The same documents are on the share as PDFs: \\cvc-fs2\uat\pack. Anything can go in by scanner or by import.
- There is one scanner, on Station 1. Stations 2, 3 and 4 are PCs only. All four can export and print.
- Text recognition runs in the background after filing and takes up to 15 minutes.
- ERP data comes over at 1:00 am. SO-26140 has not shipped. I will put in a ship date of 05/05/2026 on Tuesday afternoon after 4:00, so it shows in Stratum from Wednesday morning.
- The overdue check runs at 5:15 pm on business days, same as live.
- Disposition Review runs against today's date whenever it is opened. Approving a record really destroys it. A restore takes me a full evening, so please keep approvals to one or two records and run that script near the end.
- Email from the system goes to one mailbox, which I will have up on the wall screen. Nobody needs to log on to it.
- A direct link is the address plus /doc/ and the Doc ID, for example https://stratum-uat.carthagevalveco.com/doc/QR-000153.
- New Doc IDs run in order from QR-000160, but with two or three people filing at once you can't know who gets which. Have testers write the number down.

I do the backup and restore test (QR-23) myself on April 21 and will file the result separately.

I have set aside Monday, April 27 for the dry run. Afterward I will put the instance back to the state it is in today, so the testers start clean.

Kai Singh
Systems Administrator, ext. 4417
```

## Phase\_1\_UAT\_Closeout.docx

[Open the file](inputs/Phase_1_UAT_Closeout.docx) · Word document, 38 KB

Accounts Payable and vendor files \| Katherine Jenkins, Document Control \| November 21, 2025

#### Result

UAT ran October 13 to 17, 2025 with five testers. There were 31 scripts; 24 passed the first time. We logged 9 defects. All were fixed and retested by October 30. After go-live, users reported 3 more faults that testing should have caught, all of them people seeing files they should not have seen.

#### What went wrong with the scripts

| **What happened**                                      | **Why**                                                                                             |
|--------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| Two testers passed the same step on different results. | The script said "the index fills in correctly" and did not say with what.                           |
| AP-UAT-12 failed and we could not tell where.          | One step told the tester to import, index and file, with one result at the end.                     |
| Search counts did not match the script.                | The script said "open any invoice", and earlier scripts had added invoices that nobody had counted. |
| The three access faults got through.                   | We only tested what people could do. No script tried something that should be refused.              |
| Four scripts were left unfinished.                     | They ran past an hour and people were called back to their jobs.                                    |
| AP-UAT-19 was run before AP-UAT-15.                    | It needed a vendor that AP-UAT-15 creates. Nothing on the script said so.                           |

#### How we write scripts from now on

1.  Name the exact document and the exact values to type. The tester should not have to choose or look anything up.

2.  One action to a step, and say exactly what the screen should show: the value, the count or the message.

3.  For each rule that blocks or limits something, include a try that should be refused.

4.  No script longer than 15 steps or 45 minutes.

5.  Say at the top what must be in place and which script has to come first.

6.  Testers use their own UAT account. If a script needs two people, split it into two scripts.

7.  Every requirement marked UAT traces to at least one script and the step that proves it.

8.  Put scripts in an order where each one finds what it needs, and keep Friday afternoon free for retests.

## QR\_UAT\_Config\_and\_Data\_2026-04-10.xlsx

[Open the file](inputs/QR_UAT_Config_and_Data_2026-04-10.xlsx) · Excel workbook, 26 KB

**Sheet: About**

| Item | Detail |
|---|---|
| System | Stratum Content 7.4, test instance (STRATUM-UAT) |
| Address | https://stratum-uat.carthagevalveco.com |
| Cabinet | Quality Records (QR) |
| Export taken | 04/10/2026 by Kai Singh, after configuration freeze |
| Matches | Quality Records Requirements v1.2 |
| Commands | Where things are in the menus, and who sees them |
| Index Fields | Fields by document type, with the rule on each |
| Lookups | Pick lists |
| Roles | Rights by role and document type, and the rights that are not tied to a type |
| Accounts | UAT logins |
| Messages | Exact wording on screen |
| Workflow | Receiving reject and NCR approval routes |
| Retention | Retention classes |
| ERP POs, ERP Sales Orders | Copy of the order data the test instance looks up |
| Preloaded Records | 59 records already in the test cabinet |

**Sheet: Commands**

| A command the user has no right to is left off the menu. It is not greyed out. |   |   |
|---|---|---|
| Command or screen | What it does | Who sees it |
| Capture &gt; Scan Batch | Scans a stack and splits it at each coversheet | Roles with Add |
| Capture &gt; Import File | Takes a PDF by browse or drag and drop. The user picks the document type. | Roles with Add |
| Capture &gt; Pending | Documents scanned or imported but not filed. Users see their own; QR-RECORDS sees all. | Roles with Add |
| Index panel &gt; File | Files the document and assigns the Doc ID | Roles with Add |
| Search &gt; Index Search | One or more index fields. Shows hit count and search time under the results. | All roles |
| Search &gt; Full Text | Word or phrase in quotes | All roles |
| Document &gt; Print | Prints the open document | Roles with Print/Export |
| Document &gt; Export PDF | Saves the open document as PDF | Roles with Print/Export |
| Document &gt; New Version | Adds a version to the open document | Roles with New Version |
| Document &gt; Correct Index | Opens the index fields of a filed document for correction | Roles with Correct Index |
| Properties tab | Index values, Doc ID, version, filed by, filed on | All roles |
| Versions tab | All versions with date and user | All roles |
| Retention tab | Class, trigger, trigger date, eligible date, hold | All roles |
| Audit tab | Event list for the document, with Export CSV button | Roles with Audit |
| Records &gt; Place Hold | Puts a hold on the selected document | Roles with Place Hold |
| Records &gt; Release Hold | Takes a hold off | Roles with Release Hold |
| Records &gt; Disposition Review | List of records past their eligible date, with Approve and Decline on each line | Roles with Disposition |
| Tools &gt; Build Cert Package | Asks for a sales order number, then builds one PDF | Roles with Cert Package |
| Tasks &gt; Inbox | Workflow tasks for the user or the user's role | All roles |

**Sheet: Index Fields**

| Doc ID, document type, filed by and filed on are set by the system for every type. ERP fields fill when the user tabs out of the order number. |   |   |   |   |
|---|---|---|---|---|
| Doc type | Field | Required to file | Filled by | Rule |
| MTR | Mill Cert No. (key number) | Yes | User | As printed |
| MTR | Document Date | Yes | User | Date, not later than today. Use the certification date. |
| MTR | PO No. | Yes | User | P- and 6 digits. Must exist in ERP. |
| MTR | Supplier | Yes | ERP | Filled from the PO. Read only. |
| MTR | Heat No. | Yes | User | Up to 12 characters. Stored in capitals whatever the user types. |
| MTR | Material Grade | Yes | Pick list | See Lookups |
| RIR | RIR No. (key number) | Yes | User | As printed |
| RIR | Document Date | Yes | User | Date, not later than today. Use the inspection date. |
| RIR | PO No. | Yes | User | P- and 6 digits. Must exist in ERP. |
| RIR | Supplier | Yes | ERP | Filled from the PO. Read only. |
| RIR | Heat No. | Yes | User | Up to 12 characters. Stored in capitals whatever the user types. |
| RIR | Part No. | Yes | User | Up to 20 characters, as printed |
| RIR | Result | Yes | Pick list | Accept, Reject |
| NDE | Report No. (key number) | Yes | User | As printed |
| NDE | Document Date | Yes | User | Date, not later than today. Use the examination date. |
| NDE | Sales Order No. | Yes | User | SO- and 5 digits. Must exist in ERP. |
| NDE | Customer | Yes | ERP | Filled from the sales order. Read only. |
| NDE | Serial No. | Yes | User | As printed |
| NDE | Heat No. | Yes | User | Up to 12 characters. Stored in capitals whatever the user types. |
| NDE | Method | Yes | Pick list | RT, MT, PT, UT |
| NDE | Result | Yes | Pick list | Accept, Reject |
| PTR | Report No. (key number) | Yes | User | As printed |
| PTR | Document Date | Yes | User | Date, not later than today. Use the test date. |
| PTR | Sales Order No. | Yes | User | SO- and 5 digits. Must exist in ERP. |
| PTR | Customer | Yes | ERP | Filled from the sales order. Read only. |
| PTR | Serial No. | Yes | User | As printed |
| PTR | Heat No. | Yes | User | Up to 12 characters. Stored in capitals whatever the user types. |
| PTR | Result | Yes | Pick list | Accept, Reject |
| COC | COC No. (key number) | Yes | User | As printed |
| COC | Document Date | Yes | User | Date, not later than today. |
| COC | Sales Order No. | Yes | User | SO- and 5 digits. Must exist in ERP. |
| COC | Customer | Yes | ERP | Filled from the sales order. Read only. |
| COC | Ship Date | No | ERP | Filled from the sales order when it ships. Read only. |
| NCR | NCR No. (key number) | Yes | User | As printed |
| NCR | Document Date | Yes | User | Date, not later than today. Use the date opened. |
| NCR | PO No. | Yes | User | P- and 6 digits. Must exist in ERP. |
| NCR | Supplier | Yes | ERP | Filled from the PO. Read only. |
| NCR | Heat No. | Yes | User | Up to 12 characters. Stored in capitals whatever the user types. |
| NCR | Part No. | Yes | User | Up to 20 characters, as printed |
| NCR | Disposition | Yes | Pick list | Use As Is, Rework, Scrap, Return to Vendor |
| NCR | Related RIR No. | No | User | As printed |
| NCR | Close Date | No | Workflow | Set on the day the Quality Manager approves. Read only. |

**Sheet: Lookups**

| List | Value |
|---|---|
| Material Grade | ASTM A105 |
| Material Grade | ASTM A182 F316 |
| Material Grade | ASTM A216 WCB |
| Material Grade | ASTM A351 CF8M |
| Material Grade | ASTM A479 316 |
| Material Grade | ASTM A193 B7 |
| Method | RT |
| Method | MT |
| Method | PT |
| Method | UT |
| Result | Accept |
| Result | Reject |
| Disposition | Use As Is |
| Disposition | Rework |
| Disposition | Scrap |
| Disposition | Return to Vendor |
| Hold type | Legal hold |
| Hold type | Customer hold |
| Correction reason | Keying error |
| Correction reason | Source document corrected |
| Correction reason | Wrong document type |

**Sheet: Roles**

| V = view, P = print and export, A = add, I = correct index, N = new version, - = no access. No role has a delete right. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Role | MTR | RIR | NDE | PTR | COC | NCR |
| QR-RECEIVING | V P A | V P A | - | - | - | - |
| QR-RECORDS | V P A I N | V P A I N | V P A I N | V P A I N | V P A I N | V P |
| QR-ENGINEER | V P | V P | V P A I N | V P A I N | V P | V P A I N |
| QR-MANAGER | V P | V P | V P | V P | V P | V P |
| PUR-READER | V P | V | - | - | - | - |
| CS-READER | V P | - | V P | V P | V P | - |
| Other rights | QR-RECEIVING | QR-RECORDS | QR-ENGINEER | QR-MANAGER | PUR-READER | CS-READER |
| Place Hold | - | Yes | - | Yes | - | - |
| Release Hold | - | - | - | Yes | - | - |
| Disposition | - | - | - | Yes | - | - |
| Audit | - | - | - | Yes | - | - |
| Cert Package | - | Yes | - | Yes | - | Yes |

**Sheet: Accounts**

| One role per account. Kai hands out passwords at the first session. |   |   |   |
|---|---|---|---|
| Tester | Job | UAT account | Role |
| Malia Carpenter | Receiving Inspector | uat.mcarpenter | QR-RECEIVING |
| Samantha Olson | Quality Records Clerk | uat.solson | QR-RECORDS |
| Oscar Myers | Quality Engineer | uat.omyers | QR-ENGINEER |
| Margaret Murray | Quality Manager | uat.mmurray | QR-MANAGER |
| John Silva | Buyer, Purchasing | uat.jsilva | PUR-READER |
| Roy Martinez | Customer Service Representative | uat.rmartinez | CS-READER |

**Sheet: Messages**

| Square brackets show where the system puts the value in. |   |
|---|---|
| When | Text on screen |
| A required field is empty at File | Required field missing: \[field name\]. Document saved to Pending. |
| PO number in the wrong form | PO No. must be P- followed by 6 digits. |
| Sales order number in the wrong form | Sales Order No. must be SO- followed by 5 digits. |
| PO number not in ERP | PO No. not found in ERP. Document saved to Pending. |
| Sales order number not in ERP | Sales Order No. not found in ERP. Document saved to Pending. |
| Document Date in the future | Document Date cannot be later than today. |
| Key fields match a filed document | Possible duplicate of \[Doc ID\]. Buttons: Cancel, and File as New Version if the user has that right. |
| Document filed | Filed as \[Doc ID\]. |
| New version filed | Version \[n\] of \[Doc ID\] filed. |
| Correct Index saved without a reason | Select a reason for this correction. |
| Link opened to a document the user may not view | Document not available. |
| Search finds nothing the user may see | 0 documents found. |
| Hold placed | \[Hold type\] placed on \[Doc ID\]. |
| Hold released | Hold released on \[Doc ID\]. |
| Disposition approved | \[Doc ID\] destroyed. Certificate \[number\] created. |
| Disposition declined | \[Doc ID\] retained. Next review \[date\]. |
| Cert package for an order that has no COC on file | No Certificate of Conformance on file for \[sales order\]. |

**Sheet: Workflow**

| Route | Starts when | Task title | Goes to | Choices | Due | What happens next |
|---|---|---|---|---|---|---|
| Rejected receipt | An RIR is filed with Result = Reject | Rejected receipt \[RIR No.\], \[PO No.\] | Inbox of every QR-ENGINEER user, plus email | Open NCR / Return to Receiving (comment required) | 5:00 pm on the second business day after the day the RIR was filed | Open NCR closes the task and opens the import screen with type NCR and the RIR number, PO, supplier, heat and part number filled in. Return to Receiving closes the task and puts a new one, Returned receipt \[RIR No.\], with the comment, in the inbox of the person who filed the RIR. |
| Rejected receipt, overdue | The task above is still open at the due time. Checked at 5:15 pm each business day. | OVERDUE: Rejected receipt \[RIR No.\], \[PO No.\] | Inbox of every QR-MANAGER user, plus email | Same as above | None | The original task stays in the engineer's inbox until somebody acts on it. |
| NCR approval | An NCR is filed | NCR approval \[NCR No.\] | Inbox of every QR-MANAGER user, plus email | Approve / Return to Engineer (comment required) | 5:00 pm on the fifth business day after the day the NCR was filed | Approve sets Close Date to that day, which starts retention. Return to Engineer closes the task and puts a new one, Returned NCR \[NCR No.\], with the comment, in the inbox of the engineer who filed it. The NCR stays open. |

**Sheet: Retention**

| Records show on Disposition Review once the eligible date has passed, unless they are on hold. From Records Retention Schedule RS-04, Quality section. |   |   |   |   |
|---|---|---|---|---|
| Class | Document types | Trigger | Years | How the eligible date is worked out |
| QR-10 | MTR | Document Date | 10 | Trigger date plus 10 years, then carried to December 31 of that year |
| QR-20 | RIR | Document Date | 7 | Trigger date plus 7 years, then carried to December 31 of that year |
| QR-30 | NDE, PTR, COC | Ship date of the sales order, from ERP | 10 | Trigger date plus 10 years, then carried to December 31 of that year. Until the order ships the Retention tab shows "Pending event" and no eligible date. |
| QR-40 | NCR | Close Date | 7 | Trigger date plus 7 years, then carried to December 31 of that year. Until the NCR closes the Retention tab shows "Pending event" and no eligible date. |

**Sheet: ERP POs**

| PO No. | Supplier | Order date | Description |
|---|---|---|---|
| P-074118 | Monongahela Castings Co. | 2014-02-10 | Body castings, 6-300 gate |
| P-075266 | Tri-County Alloy Forge Inc. | 2014-08-19 | Bonnet forgings |
| P-078903 | Monongahela Castings Co. | 2015-04-07 | Body castings, 4-150 check |
| P-079340 | Ohio Valley Ring &amp; Flange | 2015-09-01 | Flange rings |
| P-083571 | Monongahela Castings Co. | 2016-05-11 | Body castings, 8-150 gate |
| P-089215 | Great Lakes Stem &amp; Shaft | 2017-06-05 | Stem bar |
| P-093042 | Tri-County Alloy Forge Inc. | 2018-03-14 | Bonnet forgings |
| P-094410 | Monongahela Castings Co. | 2018-09-20 | Body castings, 6-150 gate |
| P-098127 | Ohio Valley Ring &amp; Flange | 2019-07-15 | Flange rings |
| P-111846 | Monongahela Castings Co. | 2023-08-22 | Body castings, 4-600 gate |
| P-114290 | Great Lakes Stem &amp; Shaft | 2024-05-06 | Stem bar |
| P-116802 | Monongahela Castings Co. | 2025-03-17 | Body castings, 6-300 gate |
| P-117055 | Monongahela Castings Co. | 2025-05-05 | Body castings, 6-300 gate |
| P-117415 | Tri-County Alloy Forge Inc. | 2025-05-27 | Bonnet forgings |
| P-117960 | Monongahela Castings Co. | 2025-09-29 | Body castings, 4-300 gate |
| P-118031 | Monongahela Castings Co. | 2025-10-20 | Body castings, 8-150 check |
| P-118377 | Monongahela Castings Co. | 2025-11-24 | Body castings, 4-300 gate |
| P-118402 | Tri-County Alloy Forge Inc. | 2026-01-26 | Bonnet forgings |
| P-118455 | Brandt Bar &amp; Alloy LLC | 2026-02-09 | Stem bar, 1-1/4 in. dia. |
| P-118510 | Ohio Valley Ring &amp; Flange | 2026-03-02 | Flange rings |

**Sheet: ERP Sales Orders**

| Sales Order No. | Customer | Ship date |
|---|---|---|
| SO-14207 | Licking Valley Gas Transmission | 2014-06-20 |
| SO-14533 | Kanawha Refining Partners | 2014-11-14 |
| SO-15118 | Great Miami Water Works | 2015-07-31 |
| SO-15390 | Maysville Power Cooperative | 2015-12-11 |
| SO-16044 | Whitewater Process Systems | 2016-08-26 |
| SO-23712 | Kanawha Refining Partners | 2023-12-15 |
| SO-25977 | Licking Valley Gas Transmission | 2025-09-12 |
| SO-26011 | Maysville Power Cooperative | 2025-11-21 |
| SO-26118 | Licking Valley Gas Transmission | 2026-03-27 |
| SO-26140 | Great Miami Water Works | Not shipped |
| SO-26152 | Hartwell Mechanical Supply | Not shipped |

**Sheet: Preloaded Records**

| Doc ID | Type | Key number | Document Date | PO No. | Supplier | Heat No. | Sales Order No. | Customer | Serial No. | Grade or Part No. | Result, method or disposition | Pages | Version | Retention class | Trigger date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QR-000101 | MTR | 14-02217 | 2014-03-21 | P-074118 | Monongahela Castings Co. | M21406 |   |   |   | ASTM A216 WCB |   | 2 | 1 | QR-10 | 2014-03-21 |
| QR-000102 | MTR | TC-19340 | 2014-09-12 | P-075266 | Tri-County Alloy Forge Inc. | 2K0871 |   |   |   | ASTM A105 |   | 1 | 1 | QR-10 | 2014-09-12 |
| QR-000103 | NDE | RT-14-0052 | 2014-05-28 |   |   | M21406 | SO-14207 | Licking Valley Gas Transmission | 14207-01 |   | RT, Accept | 2 | 1 | QR-30 | 2014-06-20 |
| QR-000104 | PTR | HT-14-0118 | 2014-06-11 |   |   | M21406 | SO-14207 | Licking Valley Gas Transmission | 14207-01 |   | Accept | 1 | 1 | QR-30 | 2014-06-20 |
| QR-000105 | PTR | HT-14-0119 | 2014-06-11 |   |   | M21406 | SO-14207 | Licking Valley Gas Transmission | 14207-02 |   | Accept | 1 | 1 | QR-30 | 2014-06-20 |
| QR-000106 | COC | COC-14207 | 2014-06-20 |   |   |   | SO-14207 | Licking Valley Gas Transmission |   |   |   | 1 | 1 | QR-30 | 2014-06-20 |
| QR-000107 | PTR | HT-14-0236 | 2014-11-05 |   |   | M21406 | SO-14533 | Kanawha Refining Partners | 14533-01 |   | Accept | 1 | 1 | QR-30 | 2014-11-14 |
| QR-000108 | COC | COC-14533 | 2014-11-14 |   |   |   | SO-14533 | Kanawha Refining Partners |   |   |   | 2 | 1 | QR-30 | 2014-11-14 |
| QR-000109 | MTR | 15-03390 | 2015-05-15 | P-078903 | Monongahela Castings Co. | M24877 |   |   |   | ASTM A216 WCB |   | 2 | 1 | QR-10 | 2015-05-15 |
| QR-000110 | MTR | OV-7712 | 2015-09-28 | P-079340 | Ohio Valley Ring &amp; Flange | R5520A |   |   |   | ASTM A105 |   | 1 | 1 | QR-10 | 2015-09-28 |
| QR-000111 | PTR | HT-15-0160 | 2015-07-22 |   |   | M24877 | SO-15118 | Great Miami Water Works | 15118-01 |   | Accept | 1 | 1 | QR-30 | 2015-07-31 |
| QR-000112 | PTR | HT-15-0161 | 2015-07-22 |   |   | M24877 | SO-15118 | Great Miami Water Works | 15118-02 |   | Accept | 1 | 1 | QR-30 | 2015-07-31 |
| QR-000113 | COC | COC-15118 | 2015-07-31 |   |   |   | SO-15118 | Great Miami Water Works |   |   |   | 1 | 1 | QR-30 | 2015-07-31 |
| QR-000114 | NDE | MT-15-0088 | 2015-11-30 |   |   | R5520A | SO-15390 | Maysville Power Cooperative | 15390-01 |   | MT, Accept | 1 | 1 | QR-30 | 2015-12-11 |
| QR-000115 | PTR | HT-15-0271 | 2015-12-04 |   |   | R5520A | SO-15390 | Maysville Power Cooperative | 15390-01 |   | Accept | 1 | 1 | QR-30 | 2015-12-11 |
| QR-000116 | COC | COC-15390 | 2015-12-11 |   |   |   | SO-15390 | Maysville Power Cooperative |   |   |   | 1 | 1 | QR-30 | 2015-12-11 |
| QR-000117 | MTR | 16-04108 | 2016-06-17 | P-083571 | Monongahela Castings Co. | M28351 |   |   |   | ASTM A216 WCB |   | 2 | 1 | QR-10 | 2016-06-17 |
| QR-000118 | PTR | HT-16-0189 | 2016-08-18 |   |   | M28351 | SO-16044 | Whitewater Process Systems | 16044-01 |   | Accept | 1 | 1 | QR-30 | 2016-08-26 |
| QR-000119 | COC | COC-16044 | 2016-08-26 |   |   |   | SO-16044 | Whitewater Process Systems |   |   |   | 1 | 1 | QR-30 | 2016-08-26 |
| QR-000120 | MTR | GL-30561 | 2017-07-06 | P-089215 | Great Lakes Stem &amp; Shaft | S81174 |   |   |   | ASTM A479 316 |   | 1 | 1 | QR-10 | 2017-07-06 |
| QR-000121 | RIR | RIR-17-0302 | 2017-07-12 | P-089215 | Great Lakes Stem &amp; Shaft | S81174 |   |   |   | CV-STM-100 | Accept | 1 | 1 | QR-20 | 2017-07-12 |
| QR-000122 | NCR | NCR-17-0019 | 2017-08-02 | P-089215 | Great Lakes Stem &amp; Shaft | S81174 |   |   |   | CV-STM-100 | Scrap | 2 | 1 | QR-40 | 2017-08-22 |
| QR-000123 | MTR | TC-27715 | 2018-04-03 | P-093042 | Tri-County Alloy Forge Inc. | 4K1152 |   |   |   | ASTM A105 |   | 1 | 1 | QR-10 | 2018-04-03 |
| QR-000124 | RIR | RIR-18-0127 | 2018-04-09 | P-093042 | Tri-County Alloy Forge Inc. | 4K1152 |   |   |   | CV-6300-12 | Accept | 1 | 1 | QR-20 | 2018-04-09 |
| QR-000125 | RIR | RIR-18-0341 | 2018-10-22 | P-094410 | Monongahela Castings Co. | M33960 |   |   |   | CV-6150-01 | Reject | 1 | 1 | QR-20 | 2018-10-22 |
| QR-000126 | NCR | NCR-18-0033 | 2018-10-23 | P-094410 | Monongahela Castings Co. | M33960 |   |   |   | CV-6150-01 | Return to Vendor | 3 | 1 | QR-40 | 2018-11-30 |
| QR-000127 | MTR | 18-06641 | 2018-10-11 | P-094410 | Monongahela Castings Co. | M33960 |   |   |   | ASTM A216 WCB |   | 2 | 1 | QR-10 | 2018-10-11 |
| QR-000128 | MTR | OV-9127 | 2019-08-08 | P-098127 | Ohio Valley Ring &amp; Flange | R7734B |   |   |   | ASTM A105 |   | 1 | 1 | QR-10 | 2019-08-08 |
| QR-000129 | RIR | RIR-19-0240 | 2019-08-13 | P-098127 | Ohio Valley Ring &amp; Flange | R7734B |   |   |   | CV-FLR-06 | Accept | 1 | 1 | QR-20 | 2019-08-13 |
| QR-000130 | MTR | 23-08820 | 2023-10-06 | P-111846 | Monongahela Castings Co. | M51093 |   |   |   | ASTM A216 WCB |   | 2 | 1 | QR-10 | 2023-10-06 |
| QR-000131 | RIR | RIR-23-0455 | 2023-10-12 | P-111846 | Monongahela Castings Co. | M51093 |   |   |   | CV-4600-01 | Accept | 1 | 1 | QR-20 | 2023-10-12 |
| QR-000132 | NDE | RT-23-0171 | 2023-11-20 |   |   | M51093 | SO-23712 | Kanawha Refining Partners | 23712-01 |   | RT, Accept | 2 | 1 | QR-30 | 2023-12-15 |
| QR-000133 | NDE | RT-23-0172 | 2023-11-20 |   |   | M51093 | SO-23712 | Kanawha Refining Partners | 23712-02 |   | RT, Accept | 2 | 1 | QR-30 | 2023-12-15 |
| QR-000134 | PTR | HT-23-0410 | 2023-12-06 |   |   | M51093 | SO-23712 | Kanawha Refining Partners | 23712-01 |   | Accept | 1 | 1 | QR-30 | 2023-12-15 |
| QR-000135 | PTR | HT-23-0411 | 2023-12-06 |   |   | M51093 | SO-23712 | Kanawha Refining Partners | 23712-02 |   | Accept | 1 | 2 | QR-30 | 2023-12-15 |
| QR-000136 | COC | COC-23712 | 2023-12-15 |   |   |   | SO-23712 | Kanawha Refining Partners |   |   |   | 1 | 1 | QR-30 | 2023-12-15 |
| QR-000137 | MTR | GL-41880 | 2024-05-30 | P-114290 | Great Lakes Stem &amp; Shaft | S97402 |   |   |   | ASTM A479 316 |   | 1 | 1 | QR-10 | 2024-05-30 |
| QR-000138 | RIR | RIR-24-0216 | 2024-06-04 | P-114290 | Great Lakes Stem &amp; Shaft | S97402 |   |   |   | CV-STM-100 | Accept | 1 | 1 | QR-20 | 2024-06-04 |
| QR-000139 | MTR | 25-10066 | 2025-04-25 | P-116802 | Monongahela Castings Co. | M57120 |   |   |   | ASTM A216 WCB |   | 2 | 1 | QR-10 | 2025-04-25 |
| QR-000140 | RIR | RIR-25-0205 | 2025-05-01 | P-116802 | Monongahela Castings Co. | M57120 |   |   |   | CV-6300-01 | Accept | 1 | 1 | QR-20 | 2025-05-01 |
| QR-000141 | MTR | 25-10214 | 2025-06-06 | P-117055 | Monongahela Castings Co. | M57188 |   |   |   | ASTM A216 WCB |   | 2 | 2 | QR-10 | 2025-06-06 |
| QR-000142 | RIR | RIR-25-0288 | 2025-06-12 | P-117055 | Monongahela Castings Co. | M57188 |   |   |   | CV-6300-01 | Reject | 1 | 1 | QR-20 | 2025-06-12 |
| QR-000143 | NCR | NCR-25-0041 | 2025-06-13 | P-117055 | Monongahela Castings Co. | M57188 |   |   |   | CV-6300-01 | Rework | 2 | 1 | QR-40 | 2025-07-08 |
| QR-000144 | MTR | TC-43309 | 2025-06-18 | P-117415 | Tri-County Alloy Forge Inc. | 6K1907 |   |   |   | ASTM A105 |   | 1 | 1 | QR-10 | 2025-06-18 |
| QR-000145 | RIR | RIR-25-0301 | 2025-06-24 | P-117415 | Tri-County Alloy Forge Inc. | 6K1907 |   |   |   | CV-6300-12 | Accept | 1 | 1 | QR-20 | 2025-06-24 |
| QR-000146 | NDE | RT-25-0119 | 2025-08-14 |   |   | M57120 | SO-25977 | Licking Valley Gas Transmission | 25977-01 |   | RT, Accept | 2 | 1 | QR-30 | 2025-09-12 |
| QR-000147 | NDE | RT-25-0120 | 2025-08-14 |   |   | M57188 | SO-25977 | Licking Valley Gas Transmission | 25977-02 |   | RT, Accept | 2 | 1 | QR-30 | 2025-09-12 |
| QR-000148 | NDE | RT-25-0121 | 2025-08-15 |   |   | M57188 | SO-25977 | Licking Valley Gas Transmission | 25977-03 |   | RT, Accept | 2 | 1 | QR-30 | 2025-09-12 |
| QR-000149 | PTR | HT-25-0287 | 2025-09-04 |   |   | M57120 | SO-25977 | Licking Valley Gas Transmission | 25977-01 |   | Accept | 1 | 1 | QR-30 | 2025-09-12 |
| QR-000150 | PTR | HT-25-0288 | 2025-09-04 |   |   | M57188 | SO-25977 | Licking Valley Gas Transmission | 25977-02 |   | Accept | 1 | 1 | QR-30 | 2025-09-12 |
| QR-000151 | PTR | HT-25-0289 | 2025-09-05 |   |   | M57188 | SO-25977 | Licking Valley Gas Transmission | 25977-03 |   | Accept | 1 | 1 | QR-30 | 2025-09-12 |
| QR-000152 | COC | COC-25977 | 2025-09-12 |   |   |   | SO-25977 | Licking Valley Gas Transmission |   |   |   | 2 | 1 | QR-30 | 2025-09-12 |
| QR-000153 | MTR | 25-10688 | 2025-11-07 | P-117960 | Monongahela Castings Co. | M58804 |   |   |   | ASTM A216 WCB |   | 2 | 1 | QR-10 | 2025-11-07 |
| QR-000154 | RIR | RIR-25-0611 | 2025-11-14 | P-117960 | Monongahela Castings Co. | M58804 |   |   |   | CV-4300-01 | Accept | 1 | 1 | QR-20 | 2025-11-14 |
| QR-000155 | PTR | HT-25-0365 | 2025-11-13 |   |   | 6K1907 | SO-26011 | Maysville Power Cooperative | 26011-01 |   | Accept | 1 | 1 | QR-30 | 2025-11-21 |
| QR-000156 | COC | COC-26011 | 2025-11-21 |   |   |   | SO-26011 | Maysville Power Cooperative |   |   |   | 1 | 1 | QR-30 | 2025-11-21 |
| QR-000157 | MTR | 25-10790 | 2025-12-02 | P-118031 | Monongahela Castings Co. | M59217 |   |   |   | ASTM A216 WCB |   | 2 | 1 | QR-10 | 2025-12-02 |
| QR-000158 | RIR | RIR-25-0649 | 2025-12-09 | P-118031 | Monongahela Castings Co. | M59217 |   |   |   | CV-8150-21 | Accept | 1 | 1 | QR-20 | 2025-12-09 |
| QR-000159 | NCR | NCR-26-0017 | 2026-02-24 | P-118031 | Monongahela Castings Co. | M59217 |   |   |   | CV-8150-21 | Use As Is | 2 | 1 | QR-40 | Pending event |

… (more columns in the original file)

## QR\_UAT\_Document\_Pack.pdf

[Open the file](inputs/QR_UAT_Document_Pack.pdf) · PDF, 43 KB

```
--- page 1 of 23 ---
Quality Records UAT: Document Pack
Carthage Valve & Controls Co., Document Control. Issued April 10, 2026. Test copies only; do not use for product
release. Kai Singh prints one paper set for the scanner station. The same documents are on the UAT share as
single PDFs named by pack ID (for example D-11.pdf).
Pack ID
Type
Content
Pages
PDF page
C-1
Coversheet
Barcode coversheet, MTR
1
2
C-2
Coversheet
Barcode coversheet, RIR
1
3
C-3
Coversheet
Barcode coversheet, NDE
1
4
C-4
Coversheet
Barcode coversheet, PTR
1
5
C-5
Coversheet
Barcode coversheet, COC
1
6
C-6
Coversheet
Barcode coversheet, NCR
1
7
D-01
MTR
Tri-County Alloy Forge, bonnet forgings
1
8
D-02
MTR
Monongahela Castings, body castings
2
9-10
D-03
MTR
Tri-County Alloy Forge, corrected copy of D-01
1
11
D-04
RIR
Bonnet forgings, accepted
1
12
D-05
RIR
Body castings, rejected
1
13
D-06
RIR
Stem bar, rejected
1
14
D-07
NDE
Radiographic report, SO-26118
2
15-16
D-08
PTR
Pressure test, SO-26118
1
17
D-09
COC
Certificate of conformance, SO-26118
1
18
D-10
NCR
Nonconformance for the D-05 receipt
1
19
D-11
MTR
Brandt Bar & Alloy, stem bar (arrived by email as PDF)
1
20
D-12
PTR
Pressure test, SO-26140
1
21
D-13
RIR
Flange rings, rejected
1
22
D-14
NCR
Nonconformance on bonnet forgings, found in machining
1
23

--- page 2 of 23 ---
UAT TEST COPY   C-1   1/1
QUALITY RECORDS  |  SCAN COVERSHEET
MTR
Material Test Report
*QR-MTR*
Place one coversheet in front of each document in the stack. Face up, barcode toward the feeder.
Do not copy or write over the barcode.
Form DC-31 Rev B

--- page 3 of 23 ---
UAT TEST COPY   C-2   1/1
QUALITY RECORDS  |  SCAN COVERSHEET
RIR
Receiving Inspection Report
*QR-RIR*
Place one coversheet in front of each document in the stack. Face up, barcode toward the feeder.
Do not copy or write over the barcode.
Form DC-31 Rev B

--- page 4 of 23 ---
UAT TEST COPY   C-3   1/1
QUALITY RECORDS  |  SCAN COVERSHEET
NDE
Nondestructive Examination Report
*QR-NDE*
Place one coversheet in front of each document in the stack. Face up, barcode toward the feeder.
Do not copy or write over the barcode.
Form DC-31 Rev B

--- page 5 of 23 ---
UAT TEST COPY   C-4   1/1
QUALITY RECORDS  |  SCAN COVERSHEET
PTR
Pressure Test Report
*QR-PTR*
Place one coversheet in front of each document in the stack. Face up, barcode toward the feeder.
Do not copy or write over the barcode.
Form DC-31 Rev B

--- page 6 of 23 ---
UAT TEST COPY   C-5   1/1
QUALITY RECORDS  |  SCAN COVERSHEET
COC
Certificate of Conformance
*QR-COC*
Place one coversheet in front of each document in the stack. Face up, barcode toward the feeder.
Do not copy or write over the barcode.
Form DC-31 Rev B

--- page 7 of 23 ---
UAT TEST COPY   C-6   1/1
QUALITY RECORDS  |  SCAN COVERSHEET
NCR
Nonconformance Report
*QR-NCR*
Place one coversheet in front of each document in the stack. Face up, barcode toward the feeder.
Do not copy or write over the barcode.
Form DC-31 Rev B

--- page 8 of 23 ---
UAT TEST COPY   D-01   1/1
Tri-County Alloy Forge Inc.
2215 Foundry Road, Hamilton, OH 45011   |   ISO 9001 certified
CERTIFIED MATERIAL TEST REPORT
Certificate No.
TC-44871
Date certified
03/11/2026
Sold to
Carthage Valve & Controls Co., Cincinnati, OH
Customer PO
118402
Material
ASTM A105 / ASME SA105
Heat No.
7K2214
Item
Bonnet forging, 4 in. Class 300, dwg CV-4300-12
Quantity
24 pcs
Condition
Normalized 1650 F, air cooled
Packing list
PL-60733
Chemical analysis (weight %)
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
Heat
0.21
0.94
0.011
0.006
0.24
0.18
0.09
0.11
0.03
0.004
Max/range
0.35 max
0.60-1.05
0.035
0.040
0.10-0.35
0.40
0.40
0.30
0.12
0.08
Mechanical properties
Tensile (ksi)
Yield 0.2% (ksi)
Elongation in 2 in.
(%)
Reduction of area
(%)
Hardness (HBW)
Result
76.4
47.4
31
58
156
Required
70 min
36 min
22 min
30 min
187 max
We certify that the material described was manufactured, sampled, tested and inspected in accordance with the specification and
purchase order, and that the results above are a true copy of the records on file. No weld repair was performed. Melted and forged in the
USA. Certified to EN 10204 type 3.1.
R. Haverkamp
R. Haverkamp, Quality Manager
Form TC-QA-07   Page 1 of 1

--- page 9 of 23 ---
UAT TEST COPY   D-02   1/2
Monongahela Castings Co.
410 River Avenue, Fairmont, WV 26554
MATERIAL CERTIFICATION
Customer
Carthage Valve & Controls Co.
Cert No.
25-10873
P.O. Number
118377
Cert date
December 19, 2025
Specification
ASTM A216 Gr. WCB / ASME SA216
Heat Number
M60931
Pattern
CV-4300-01, 4 in. Class 300 gate body
Pieces
16
Pour date
12/04/2025
Ship date
12/22/2025
Ladle chemistry, %
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
CE
0.23
0.82
0.017
0.012
0.46
0.11
0.08
0.14
0.04
0.005
0.41
0.30 max
1.00 max
0.035
max
0.035
max
0.60 max
0.30 max
0.50 max
0.50 max
0.20 max
0.03 max
0.50 max
Tensile test (bar attached to casting)
Test bar
Tensile, ksi
Yield, ksi
Elongation, %
Reduction of area, %
M60931-T1
77.9
46.2
27
49
Required
70 to 95
36 min
22 min
35 min
Castings were normalized at 1700 F for 4 hours and tempered at 1150 F. See page 2 for the process record and visual inspection
summary.
Cert 25-10873
Page 1 of 2

--- page 10 of 23 ---
UAT TEST COPY   D-02   2/2
Monongahela Castings Co.
410 River Avenue, Fairmont, WV 26554
MATERIAL CERTIFICATION (continued)
Cert No.
25-10873
Heat Number
M60931
Process record
Step
Record
Melt
Electric induction furnace, 4,200 lb
Refining
Steel was vacuum degassed before pouring
Pour temperature
2,885 F
Heat treat lot
HT-5127, charts on file
Visual inspection
MSS SP-55, all 16 pieces acceptable at shipment
Weld repair
Minor repairs on 3 pieces, procedure WPS-1-11, post-weld heat treated
The undersigned certifies that the castings listed were produced and tested in accordance with the referenced specification and that this
report is correct as contained in the records of the company.
Dale Prentiss
Dale Prentiss, Metallurgist
Cert 25-10873
Page 2 of 2

--- page 11 of 23 ---
UAT TEST COPY   D-03   1/1
Tri-County Alloy Forge Inc.
2215 Foundry Road, Hamilton, OH 45011   |   ISO 9001 certified
CERTIFIED MATERIAL TEST REPORT
CORRECTED COPY: replaces certificate TC-44871 dated 03/11/2026
Certificate No.
TC-44871
Date certified
03/25/2026
Sold to
Carthage Valve & Controls Co., Cincinnati, OH
Customer PO
118402
Material
ASTM A105 / ASME SA105
Heat No.
7K2214
Item
Bonnet forging, 4 in. Class 300, dwg CV-4300-12
Quantity
24 pcs
Condition
Normalized 1650 F, air cooled
Packing list
PL-60733
Chemical analysis (weight %)
C
Mn
P
S
Si
Cu
Ni
Cr
Mo
V
Heat
0.21
0.94
0.011
0.006
0.24
0.18
0.09
0.11
0.03
0.004
Max/range
0.35 max
0.60-1.05
0.035
0.040
0.10-0.35
0.40
0.40
0.30
0.12
0.08
Mechanical properties
Tensile (ksi)
Yield 0.2% (ksi)
Elongation in 2 in.
(%)
Reduction of area
(%)
Hardness (HBW)
Result
76.4
44.7
31
58
156
Required
70 min
36 min
22 min
30 min
187 max
Correction: yield strength on the original certificate was typed as 47.4 ksi. The laboratory result is 44.7 ksi. No other values
changed.
We certify that the material described was manufactured, sampled, tested and inspected in accordance with the specification and
purchase order, and that the results above are a true copy of the records on file. No weld repair was performed. Melted and forged in the
USA. Certified to EN 10204 type 3.1.
R. Haverkamp
R. Haverkamp, Quality Manager
Form TC-QA-07   Page 1 of 1

--- page 12 of 23 ---
UAT TEST COPY   D-04   1/1
CV
Carthage Valve & Controls Co.
6840 Vine Street, Cincinnati, OH 45216
RECEIVING INSPECTION REPORT
RIR No.
RIR-26-0188
Inspection date
03/16/2026
PO No.
P-118402
Supplier
Tri-County Alloy Forge Inc.
Part No.
CV-4300-12
Description
Bonnet forging, 4-300 gate
Heat No.
7K2214
Material
ASTM A105
Qty received
24
Qty accepted
24
Mill cert
TC-44871
Cert reviewed
Yes
Check
Requirement
Found
OK?
Count
24 per packing list PL-60733
24
Yes
Heat marking
7K2214 stamped on rim
Legible, 24 of 24
Yes
Flange OD
10.00 in. +/- 0.06
9.98 to 10.02 in.
Yes
Visual
No laps, seams or cracks
None seen
Yes
Hardness (3 pcs)
187 HBW max
152, 155, 158
Yes
RESULT:
Accept
Reject
Remarks: Released to stock location B-14.
M. Carpenter
Receiving inspector
Form QF-801 Rev F

--- page 13 of 23 ---
UAT TEST COPY   D-05   1/1
CV
Carthage Valve & Controls Co.
6840 Vine Street, Cincinnati, OH 45216
RECEIVING INSPECTION REPORT
RIR No.
RIR-26-0058
Inspection date
01/21/2026
PO No.
P-118377
Supplier
Monongahela Castings Co.
Part No.
CV-4300-01
Description
Gate body casting, 4-300
Heat No.
M60931
Material
ASTM A216 WCB
Qty received
16
Qty accepted
0
Mill cert
25-10873
Cert reviewed
Yes
Check
Requirement
Found
OK?
Count
16
16
Yes
Heat marking
M60931 cast on body
Legible, 16 of 16
Yes
Wall thickness
0.44 in. min
0.47 to 0.52 in.
Yes
Visual, MSS SP-55
No open shrinkage on gasket faces
Open shrinkage at end flange face,
pcs 3, 7, 8 and 12
No
Flange drilling
Not drilled
As ordered
Yes
RESULT:
Accept
Reject
Remarks: Whole lot held in the red cage pending NCR. Photos sent to Quality Engineering.
M. Carpenter
Receiving inspector
Form QF-801 Rev F

--- page 14 of 23 ---
UAT TEST COPY   D-06   1/1
CV
Carthage Valve & Controls Co.
6840 Vine Street, Cincinnati, OH 45216
RECEIVING INSPECTION REPORT
RIR No.
RIR-26-0221
Inspection date
03/31/2026
PO No.
P-118455
Supplier
Brandt Bar & Alloy LLC
Part No.
CV-STM-125
Description
Stem bar, 1-1/4 in. dia. x 12 ft
Heat No.
B4417C
Material
ASTM A479 Type 316
Qty received
10
Qty accepted
0
Mill cert
B-90215
Cert reviewed
Yes
Check
Requirement
Found
OK?
Count
10 bars
10
Yes
Heat marking
B4417C on end tag
Tagged, 10 of 10
Yes
Diameter
1.250 in. +0.000 / -0.003
1.243 to 1.245 in.
No
Straightness
1/8 in. in 5 ft
Within
Yes
PMI (2 bars)
Type 316 confirmed
16.6 Cr / 10.3 Ni / 2.1 Mo
Yes
RESULT:
Accept
Reject
Remarks: All bars undersize. Segregated at receiving bench 2.
M. Carpenter
Receiving inspector
Form QF-801 Rev F

--- page 15 of 23 ---
UAT TEST COPY   D-07   1/2
CV
Carthage Valve & Controls Co.
6840 Vine Street, Cincinnati, OH 45216
RADIOGRAPHIC EXAMINATION REPORT
Report No.
RT-26-0036
Examination date
03/05/2026
Sales Order
SO-26118
Customer
Licking Valley Gas Transmission
Serial No.
26118-01
Heat No.
M58804
Part
CV-4300-01 body, 4 in. Class 300 gate
Material
ASTM A216 WCB
Method
RT
Result
Accept
Technique
Value
Procedure
NDE-RT-03 Rev 4, ASTM E94
Acceptance
ASME B16.34, Mandatory Appendix I
Source
Ir-192, 41 Ci, focal spot 0.12 in.
Film
Class II, 4.5 x 17 in., single wall
Image quality indicator
ASTM wire set B, source side
Density
2.2 to 3.1
Reader sheet is on page 2.
T. Renner
T. Renner, RT Level II
Form QF-822 Rev C
Page 1 of 2

--- page 16 of 23 ---
UAT TEST COPY   D-07   2/2
CV
Carthage Valve & Controls Co.
6840 Vine Street, Cincinnati, OH 45216
RADIOGRAPHIC EXAMINATION REPORT
Report No.
RT-26-0036
Serial No.
26118-01
Film
Location
Thickness (in.)
Indications
Severity
Result
1
End flange A neck
0.75
Gas porosity
1
Accept
2
End flange B neck
0.75
None
-
Accept
3
Bonnet flange neck
0.81
Sand
1
Accept
4
Body at seat A
0.50
None
-
Accept
5
Body at seat B
0.50
Shrinkage
1
Accept
6
Body bottom
0.50
None
-
Accept
Severity compared with ASTM E446 reference radiographs.
T. Renner
T. Renner, RT Level II
Form QF-822 Rev C
Page 2 of 2

--- page 17 of 23 ---
UAT TEST COPY   D-08   1/1
CV
Carthage Valve & Controls Co.
6840 Vine Street, Cincinnati, OH 45216
PRESSURE TEST REPORT
Report No.
HT-26-0093
Test date
03/19/2026
Sales Order
SO-26118
Customer
Licking Valley Gas Transmission
Serial No.
26118-01
Body Heat No.
M58804
Valve
4 in. Class 300 gate, WCB
Standard
API 598
Test fluid
Water with inhibitor, 68 F
Gauge
PG-114, cal. due 08/2026
Test
Pressure
Duration
Leakage
Result
Shell
1,125 psig
60 s
None visible
Accept
Backseat
815 psig
60 s
None visible
Accept
Seat A, high pressure
815 psig
60 s
0 drops
Accept
Seat B, high pressure
815 psig
60 s
0 drops
Accept
Seats, low pressure air
80 psig
60 s
0 bubbles
Accept
RESULT:  ACCEPT
L. Baumer
L. Baumer, Test stand operator
Form QF-830 Rev D

--- page 18 of 23 ---
UAT TEST COPY   D-09   1/1
CV
Carthage Valve & Controls Co.
6840 Vine Street, Cincinnati, OH 45216
CERTIFICATE OF CONFORMANCE
COC No.
COC-26118
Date
03/27/2026
Sales Order
SO-26118
Customer
Licking Valley Gas Transmission
Customer PO
LV-58120
Shipped
03/27/2026
Line
Qty
Description
Serial No.
Body heat
1
1
Gate valve, 4 in. Class 300, RF, ASTM A216 WCB body, trim 8,
handwheel
26118-01
M58804
Carthage Valve & Controls Co. certifies that the valve listed above was made, inspected and tested in accordance
with ASME B16.34, API 600, API 598 and the customer purchase order. Material, radiographic and pressure test
records are on file and are supplied with this certificate.
M. Murray
Margaret Murray, Quality Manager
Form QF-840 Rev B

--- page 19 of 23 ---
UAT TEST COPY   D-10   1/1
CV
Carthage Valve & Controls Co.
6840 Vine Street, Cincinnati, OH 45216
NONCONFORMANCE REPORT
NCR No.
NCR-26-0006
Date opened
01/22/2026
PO No.
P-118377
Supplier
Monongahela Castings Co.
Part No.
CV-4300-01
Heat No.
M60931
Related RIR
RIR-26-0058
Qty affected
16 (4 found, lot held)
Status
Open
Date closed
Nonconformance: Open shrinkage on the end flange gasket face of pieces 3, 7, 8 and 12, up to 5/16 in. long. Exceeds
MSS SP-55 and drawing note 6.
Cause: Riser placement at the foundry. Supplier corrective action request sent 01/22/2026.
Disposition
Use As Is
Rework
Scrap
Return to Vendor
O. Myers
Oscar Myers, Quality Engineer
Quality Manager approval
Form QF-850 Rev E   INTERNAL: not for release to customers or suppliers

--- page 20 of 23 ---
UAT TEST COPY   D-11   1/1
BRANDT BAR & ALLOY LLC
1900 Distribution Pkwy, Florence, KY 41042
MILL TEST CERTIFICATE
Certificate
B-90215
Certified
27 MAR 2026
Sold to
Carthage Valve & Controls
Your order
P118455
Grade
ASTM A479 / ASME SA479 Type 316
Heat
B4417C
Size
1.250 in. rd x 12 ft, centerless ground
Quantity
10 bars, 501 lb
C
Mn
P
S
Si
Cr
Ni
Mo
N
0.022
1.48
0.032
0.021
0.41
16.62
10.18
2.06
0.051
Tensile, ksi
Yield, ksi
Elong., %
RA, %
Hardness, HBW
89.5
41.8
52
71
167
Solution annealed 1920 F, water quenched. No mercury contamination. Material made free of
radioactive contamination. DFARS compliant melt.
This certificate was produced electronically and is valid without signature.

--- page 21 of 23 ---
UAT TEST COPY   D-12   1/1
CV
Carthage Valve & Controls Co.
6840 Vine Street, Cincinnati, OH 45216
PRESSURE TEST REPORT
Report No.
HT-26-0112
Test date
04/09/2026
Sales Order
SO-26140
Customer
Great Miami Water Works
Serial No.
26140-01
Body Heat No.
M59217
Valve
8 in. Class 150 swing check, WCB
Standard
API 598
Test fluid
Water with inhibitor, 68 F
Gauge
PG-114, cal. due 08/2026
Test
Pressure
Duration
Leakage
Result
Shell
450 psig
120 s
None visible
Accept
Seat, high pressure
315 psig
120 s
0.5 cc/min
Accept
Seat, low pressure air
80 psig
120 s
0 bubbles
Accept
RESULT:  ACCEPT
L. Baumer
L. Baumer, Test stand operator
Form QF-830 Rev D

--- page 22 of 23 ---
UAT TEST COPY   D-13   1/1
CV
Carthage Valve & Controls Co.
6840 Vine Street, Cincinnati, OH 45216
RECEIVING INSPECTION REPORT
RIR No.
RIR-26-0229
Inspection date
04/06/2026
PO No.
P-118510
Supplier
Ohio Valley Ring & Flange
Part No.
CV-FLR-06
Description
Flange ring, 6 in. Class 300
Heat No.
R9048C
Material
ASTM A105
Qty received
20
Qty accepted
0
Mill cert
Not received
Cert reviewed
No
Check
Requirement
Found
OK?
Count
20
20
Yes
Heat marking
R9048C on rim
Legible, 20 of 20
Yes
Outside diameter
12.50 in. +/- 0.06
12.49 to 12.52 in.
Yes
Visual
No laps, seams or cracks
None seen
Yes
Mill cert
With shipment
Not in the box
No
RESULT:
Accept
Reject
Remarks: Dimensions good. No mill cert with the shipment. Held at receiving bench 1.
M. Carpenter
Receiving inspector
Form QF-801 Rev F

--- page 23 of 23 ---
UAT TEST COPY   D-14   1/1
CV
Carthage Valve & Controls Co.
6840 Vine Street, Cincinnati, OH 45216
NONCONFORMANCE REPORT
NCR No.
NCR-26-0028
Date opened
04/08/2026
PO No.
P-117415
Supplier
Tri-County Alloy Forge Inc.
Part No.
CV-6300-12
Heat No.
6K1907
Related RIR
None, found in machining
Qty affected
2
Status
Open
Date closed
Nonconformance: Stem bore on two bonnets machined 0.004 in. over the drawing limit (found 1.508 in., limit 1.504 in.).
Cause: Worn boring insert on machine 14. Insert replaced, first piece rechecked.
Disposition
Use As Is
Rework
Scrap
Return to Vendor
O. Myers
Oscar Myers, Quality Engineer
Quality Manager approval
Form QF-850 Rev E   INTERNAL: not for release to customers or suppliers
```

## Quality\_Records\_Requirements\_v1.2.docx

[Open the file](inputs/Quality_Records_Requirements_v1.2.docx) · Word document, 40 KB

Carthage Valve & Controls Co. \| Document Management System, Phase 2 \| Version 1.2

#### What this phase covers

Phase 2 moves quality records from paper folders and the Q: drive into a new cabinet in Stratum. Accounts Payable and vendor files went live in Phase 1 in November 2025. About 230 people work here; some 40 of them will use the new cabinet. Go-live is planned for Monday, June 1, 2026.

| **Code** | **Document type**                     | **Where it comes from**                            |
|----------|---------------------------------------|----------------------------------------------------|
| MTR      | Material Test Report                  | Mills and foundries, with the shipment or by email |
| RIR      | Receiving Inspection Report           | Receiving                                          |
| NDE      | Nondestructive Examination Report     | NDE lab                                            |
| PTR      | Pressure Test Report                  | Test stand                                         |
| COC      | Certificate of Conformance            | Quality                                            |
| NCR      | Nonconformance Report (internal only) | Quality Engineering                                |

#### Requirements

"Tested by" shows how each one is accepted. UAT is testing by users. IT test is done by the system administrator. Phase 3 is not being delivered now.

##### Capture

| **ID** | **Requirement**                                                                                                                                                                                                                                              | **Priority** | **Tested by** |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|---------------|
| QR-01  | A user can scan a stack of documents with a barcode coversheet in front of each one. The system makes one document per coversheet, sets the document type from the barcode, and leaves the coversheet out of the stored document.                            | Must         | UAT           |
| QR-02  | A user can import a PDF, such as a certificate a supplier sent by email. Every page is kept and the PDF can be exported again.                                                                                                                               | Must         | UAT           |
| QR-03  | A document cannot be filed until every required field for its type is filled in. It waits in Pending and nothing typed is lost.                                                                                                                              | Must         | UAT           |
| QR-04  | PO numbers, sales order numbers and document dates are checked when the document is filed, and bad values are refused. Heat numbers are stored in capitals.                                                                                                  | Must         | UAT           |
| QR-05  | Supplier fills in from the PO, and customer from the sales order, using ERP data. Users cannot type over them. An order number that is not in ERP is refused.                                                                                                | Should       | UAT           |
| QR-06  | The system warns when a document is already on file. For an MTR the match is supplier, heat number and mill cert number together. For other types it is the key number. The user can cancel. A user with the New Version right can file it as a new version. | Must         | UAT           |

##### Search and retrieval

| **ID** | **Requirement**                                                                                                                                                                                                                                     | **Priority** | **Tested by** |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|---------------|
| QR-07  | Users can search on any index field, alone or combined with others. Results show within 5 seconds. Only the current version of a document is listed.                                                                                                | Must         | UAT           |
| QR-08  | Words inside a scanned or imported document can be searched within 15 minutes of filing.                                                                                                                                                            | Should       | UAT           |
| QR-09  | From a sales order number the system builds one PDF certificate package: the COC first, then every PTR and NDE report for the order, then the MTR for each heat number on those reports. Each document has a bookmark with its type and key number. | Must         | UAT           |

##### Control of filed records

| **ID** | **Requirement**                                                                                              | **Priority** | **Tested by** |
|--------|--------------------------------------------------------------------------------------------------------------|--------------|---------------|
| QR-10  | A corrected document is filed as a new version. The earlier version stays readable and is marked Superseded. | Must         | UAT           |
| QR-11  | Nobody can delete a filed document or remove, replace or reorder its pages.                                  | Must         | UAT           |
| QR-12  | Index values on a filed document can be corrected by users with that right, and only with a reason.          | Must         | UAT           |

##### Access

| **ID** | **Requirement**                                                                                                                                                | **Priority** | **Tested by** |
|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|---------------|
| QR-13  | Each role can do what the role table allows, by document type, and nothing more.                                                                               | Must         | UAT           |
| QR-14  | A user with no right to a document type gets no sign that a document exists. It is not in the results or the hit count, and a direct link to it does not open. | Must         | UAT           |

##### Workflow

| **ID** | **Requirement**                                                                                                                  | **Priority** | **Tested by** |
|--------|----------------------------------------------------------------------------------------------------------------------------------|--------------|---------------|
| QR-15  | Filing a rejected RIR sends a task to Quality Engineering. The engineer opens an NCR from the task or returns it with a comment. | Must         | UAT           |
| QR-16  | A rejected receipt that nobody has acted on by the end of the second business day goes to the Quality Manager as well.           | Should       | UAT           |
| QR-17  | A filed NCR goes to the Quality Manager, who approves it or returns it with a comment. Approval closes the NCR.                  | Must         | UAT           |

##### Retention, holds and disposition

| **ID** | **Requirement**                                                                                                                                                                                                                                                                                                                  | **Priority** | **Tested by** |
|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|---------------|
| QR-18  | The retention class and eligible date are set by the system when a document is filed, from schedule RS-04.                                                                                                                                                                                                                       | Must         | UAT           |
| QR-19  | For NDE, PTR and COC the retention period starts when the order ships. The eligible date appears after the ship date comes over from ERP.                                                                                                                                                                                        | Must         | UAT           |
| QR-20  | A record on hold is kept out of Disposition Review however old it is. Records or the Quality Manager can place a hold. Only the Quality Manager can release one.                                                                                                                                                                 | Must         | UAT           |
| QR-21  | The Quality Manager approves or declines each record on Disposition Review. Approval destroys all versions, keeps the index values with status Destroyed, and creates a certificate of destruction showing the Doc ID, type, key number, approver and date. Declining keeps the record and sets the next review 12 months later. | Must         | UAT           |

##### Audit trail and operations

| **ID** | **Requirement**                                                                                                                                                                                                                                 | **Priority** | **Tested by** |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|---------------|
| QR-22  | The audit trail lists filing, viewing, printing, exporting, index corrections (old and new value and reason), new versions, holds and disposition, each with user, date and time. Nobody can edit it. The Quality Manager can export it as CSV. | Must         | UAT           |
| QR-23  | The cabinet is backed up every night and can be restored within 8 hours.                                                                                                                                                                        | Must         | IT test       |
| QR-24  | Receiving can photograph and file documents from a tablet at the dock.                                                                                                                                                                          | Should       | Phase 3       |

#### Approval

| **Name**          | **Role**                             | **Date**       |
|-------------------|--------------------------------------|----------------|
| Margaret Murray   | Quality Manager                      | March 20, 2026 |
| Katherine Jenkins | Records and Document Control Manager | March 20, 2026 |
| Kai Singh         | Systems Administrator                | March 19, 2026 |

#### Changes

| **Version** | **Date**          | **Change**                                                                                               |
|-------------|-------------------|----------------------------------------------------------------------------------------------------------|
| 1.0         | February 6, 2026  | First issue                                                                                              |
| 1.1         | February 27, 2026 | QR-16 added. QR-06 match rule for MTRs changed from heat number alone to supplier, heat and cert number. |
| 1.2         | March 20, 2026    | QR-24 moved to Phase 3. QR-14 extended to direct links. Approved.                                        |

## UAT\_Tester\_Availability\_May\_4-8.xlsx

[Open the file](inputs/UAT_Tester_Availability_May_4-8.xlsx) · Excel workbook, 6 KB

**Sheet: Availability**

| Training Room B, May 4 to 8, 2026. AM = 8:30 to 11:30. PM = 1:00 to 4:00. Blank = not available. Confirmed with supervisors April 13, 2026. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Tester | Mon 5/4 | Tue 5/5 | Wed 5/6 | Thu 5/7 | Fri 5/8 | Note |
| Malia Carpenter | AM | AM |   |   |   | Dock coverage needed from 1:00 every day. |
| Samantha Olson | AM, PM | AM | AM | AM |   | Out Friday. |
| Oscar Myers |   | PM |   | AM | AM | Wednesday is a customer source inspection. |
| Margaret Murray |   |   |   | PM | AM | Audit closing meeting Thursday morning. |
| John Silva |   |   | AM |   |   | One session is all Purchasing can give. |
| Roy Martinez |   |   | PM | AM |   |   |
| Kai Singh (support, not a tester) | AM, PM | AM, PM | AM, PM | AM, PM | AM, PM | In the room or on ext. 4417 |
