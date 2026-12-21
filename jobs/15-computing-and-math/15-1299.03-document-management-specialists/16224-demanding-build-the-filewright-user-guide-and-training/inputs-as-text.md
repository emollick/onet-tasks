# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Filewright\_6\_User\_Guide.pdf

[Open the file](inputs/Filewright_6_User_Guide.pdf) · PDF, 175 KB

```
--- page 1 of 12 ---
Filewright 6
User Guide
Release 6.4   Document FW6-UG-04, January 2026
Filewright Systems, Inc.
This guide describes Filewright as delivered. Your administrator can
rename commands, change limits and switch features on or off. Where
your system differs, follow your organization's instructions.

--- page 2 of 12 ---
Contents
1  Basic ideas
2  Signing in
3  Finding documents
4  Viewing and printing
5  Drafts: check-out and check-in
6  Approval
7  Reading assignments
8  Records
9  Messages
Filewright 6 User Guide   FW6-UG-04
2

--- page 3 of 12 ---
1  Basic ideas
1.1 The library
Filewright keeps controlled documents and records in one library. There are no folders. Every item
carries index fields, and views use those fields to decide what is listed.
Term
Meaning
Document
Something that is revised over time: a procedure, form, formula, label or specification.
Record
Evidence that something happened. It is filed once and does not change.
Document
Number
The permanent identifier. It stays the same through all versions.
Version
Whole numbers are approved versions. Decimals are drafts. Draft 3.2 is the second draft
after version 3.
Class
The kind of document. The class decides the approval workflow.
Site
The place or places where the document applies. A document can list several sites.
1.2 Document states
State
What it means
Who normally sees it
Draft
Being written or revised.
Authors
In Review
Sent for approval. Locked for editing.
Authors, reviewers
Approved -
pending
All signatures are complete. The document is
waiting for its effective date.
Authors, reviewers, people with a
reading assignment
Effective
The version in force. Only one version of a
document can be Effective.
Everyone with access
Superseded
Replaced by a later version.
Document control, authors
Obsolete
Withdrawn without replacement.
Document control
1.3 From pending to Effective
A daily job checks for versions whose effective date has arrived. It makes each one Effective and
moves the earlier version to Superseded. The start time is set by the administrator. On delivery it is
06:00. Documents are handled one after another, so a large group takes several minutes.
Copies already printed or downloaded are not affected by the job. Filewright cannot recall paper.
Filewright 6 User Guide   FW6-UG-04
3

--- page 4 of 12 ---
2  Signing in
2.1 Desktop client
1. Open Filewright from the Start menu.
2. Type your user name and password.
3. Select Sign In.
The client signs you out after a period without activity. Open forms are not saved.
2.2 Shared kiosks
A kiosk starts with a shared account so that people can look things up without signing in. The name of
the account in use is at the top right of every screen.
1. Select Switch User.
2. Hold your badge to the reader, or type your user name and password.
3. Check the name at the top right.
When the idle limit passes without a touch, the kiosk goes back to the shared account. The limit on
delivery is 300 seconds. Touching or scrolling the screen starts the count again. The page that was
open stays open.
The administrator sets what the kiosk lists. The setting belongs to the kiosk, not to the person who
signs in.
2.3 Signing out of a kiosk
Select Switch User, then Done. The kiosk returns to the shared account.
Filewright 6 User Guide   FW6-UG-04
4

--- page 5 of 12 ---
3  Finding documents
3.1 Views
A view is a saved list with a condition, such as Site = Plant 2 or Class = Form. The name of the view is
above the list. On the desktop client, select the name to pick another view. On a kiosk the view may
be locked.
A document is listed when the field meets the condition. If the field holds several values, one match is
enough. A document with nothing in the field does not meet any condition on that field.
3.2 Search
1. Type one or more words in Search.
2. Select Search.
3. Select a document in the list to open it.
Search looks at title, Document Number and keywords. On delivery it looks through the whole library.
The administrator can limit it to the current view. If full-text search is licensed, it also looks inside
documents.
You type
Filewright finds
forklift check
Titles and keywords with both words
"forklift check"
The exact phrase
fork*
Words beginning with fork
3.3 Quick Open
Use Quick Open when you know the Document Number. It opens the document directly.
1. Type the complete Document Number, with the prefix and hyphens. Capital letters are not
needed. Leave out the version.
2. Select Open.
Quick Open does not use views. It opens the Effective version of any document that you have the right
to see. If the number is incomplete, the message No document with this number appears.
3.4 Favorites
On the desktop client, select the star beside a title to add it to Favorites. Kiosk accounts do not have
favorites.
Filewright 6 User Guide   FW6-UG-04
5

--- page 6 of 12 ---
4  Viewing and printing
4.1 The document page
The heading shows Document Number, title, state and version. The right side of the desktop page lists
the index fields, the effective date and any coming version.
Kiosks show the heading and the document only. The administrator can switch on a notice of coming
versions for kiosks.
4.2 Printing
1. Open the document.
2. Select Print. A preview appears.
3. Check the version and the number of copies.
4. Select Print 1 copy.
4.3 The control stamp
If stamping is on, the footer of each page shows the Document Number and version, when and where
it was printed, and a valid-until time. The valid-until time is the print time plus a number of hours set by
the administrator. On delivery it is 12 hours. It is worked out when the page is printed.
4.4 Downloading
Desktop users with the Download right can save a PDF copy. A downloaded copy does not update.
Filewright 6 User Guide   FW6-UG-04
6

--- page 7 of 12 ---
5  Drafts: check-out and check-in
5.1 How editing works
Only one person can edit a draft at a time. Check-out puts a lock on the draft and places a working
copy on your PC. Check-in sends the working copy back as a new draft version and removes the lock.
5.2 Start a revision
1. Open the Effective version.
2. Select New Draft. Filewright makes draft n.1 and adds it to My Drafts.
5.3 Check out and edit
1. Open the draft from My Drafts.
2. Select Check Out. The working copy opens in Word.
3. Make your changes.
4. Save and close Word.
Save in Word writes to the working copy on the PC in front of you. Others see your changes after
check-in.
5.4 Check in
1. Open the draft from My Drafts.
2. Select Check In.
3. Type a comment that says what you changed.
4. Select OK. The draft number goes up by 0.1.
Check in from the same PC that you used for check-out.
5.5 Undo check-out
Select Undo Check-Out to give up the changes. The lock is removed and the working copy is
deleted. You can do this from any PC.
5.6 The check-out limit
A check-out has a limit. On delivery the limit is 10 days, and at the limit Filewright checks the working
copy in if the PC is connected. The administrator can change the limit and what happens at the limit.
Filewright 6 User Guide   FW6-UG-04
7

--- page 8 of 12 ---
5.7 Icons and messages
Message
Meaning
Checked out to you
You hold the lock. The line shows the PC that has the working copy.
Checked out to you on another
computer
Go to the PC named in the message to check in.
Checked out to (name)
Another person holds the lock. You can view the last draft that was
checked in.
Working copy not found
The file was moved or deleted on this PC. Use Undo Check-Out.
Filewright 6 User Guide   FW6-UG-04
8

--- page 9 of 12 ---
6  Approval
6.1 Send a draft
1. Check in the draft.
2. Select Route.
3. Check the reviewer group for each step.
4. Enter the effective date and the people who must read the document.
5. Describe what changed.
6. Select Submit.
Reviewers see the last version that was checked in.
6.2 Review and sign
1. Open the document from Approvals.
2. Read it. Select Compare to see the changes since the last approved version.
3. Select Sign, or select Return and say what must change.
4. For Sign, type your password.
The signature carries your name, the date and time, and the step.
6.3 Separate people
The administrator can require that authors do not sign their own documents and that each step is
signed by a different person. If no member of the group qualifies, the document stays at that step.
6.4 Alternates
A step can have an alternate group for use when the main group cannot sign. On delivery Filewright
sends the document to the alternate after 48 hours. The administrator can have the author pick the
alternate on the form instead. To change the group after the document has been sent, the author
selects Cancel Routing and sends it again.
6.5 After the last signature
The state changes to Approved - pending. The document is not in force until the effective date. If the
date that was entered is too early when the last person signs, Filewright moves it to the first date
allowed.
Filewright 6 User Guide   FW6-UG-04
9

--- page 10 of 12 ---
7  Reading assignments
7.1 Assignments
When a document is approved, the people named by the author receive a reading assignment. Open
Assignments to see yours.
1. Select an assignment. The document opens.
2. Read to the last page.
3. Select Read and Sign.
The assignment leaves the list when your signature has been stored.
7.2 Reading a coming version
An assignment can open a version before its effective date, so that people can prepare. The heading
shows Approved - pending. The library continues to show the Effective version until the date arrives.
7.3 Assignments on a kiosk
Sign in with your own account first. Assignments belong to people. A shared account has none.
7.4 Reports
Supervisors can open Reading Report to see who has signed. The report counts signatures against
assignments.
Filewright 6 User Guide   FW6-UG-04
10

--- page 11 of 12 ---
8  Records
8.1 File a record
1. Scan the paper to PDF. Check that every page is there and can be read.
2. Select File a Record.
3. Choose the record type and complete the fields.
4. Add the scan. Look through the pages in the preview.
5. Select File.
If a record with the same identifying number exists, Filewright shows Possible duplicate. Select
Cancel to go back, or File to go on.
A record is read-only once it is filed. Check the fields before you select File.
8.2 Correct a record
1. Find the record.
2. Select Amend Record.
3. Describe the mistake. Attach a page if one is missing.
4. Select Send.
The request goes to document control. The first record is kept and the correction is linked to it.
8.3 Retention
The record type sets how long the record is kept. Users do not set or change the date.
Filewright 6 User Guide   FW6-UG-04
11

--- page 12 of 12 ---
9  Messages
Message
What to do
0 documents
Nothing in this view meets your search. Try another word or another view, or use
Quick Open.
No document with this
number
Check the complete number. The document may have no Effective version, or
you may not have the right to see it.
This version is no longer
Effective
The version changed while the page was open. Go back and open the document
again.
Possible duplicate
A record with this number has been filed. Open it before you go on.
You cannot sign this step
You are the author, or you signed an earlier step.
Read to the last page
The sign button is available after the last page has been shown.
Effective date is too early
Pick a later date.
Printer not ready
Check paper and power. Select Print again.
Session ended
You were signed out. Sign in again.
Library offline
Filewright cannot reach the server. Follow your organization's downtime
instructions.
Keyboard shortcuts, desktop client
Keys
Action
Ctrl+Q
Quick Open
Ctrl+F
Search
Ctrl+P
Print
F5
Refresh the list
Filewright 6 User Guide   FW6-UG-04
12
```

## Filewright\_config\_export\_2026-04-10.xlsx

[Open the file](inputs/Filewright_config_export_2026-04-10.xlsx) · Excel workbook, 36 KB

**Sheet: Settings**

| Filewright configuration export - environment PRD |   |   |   |
|---|---|---|---|
| Run by s.luna 04/10/2026 16:12 |   |   |   |
| Area | Setting | Value | Note |
| General | site.name | Loup Bend Premix Co. - Production (PRD) |   |
| General | client.version | 6.4.1 |   |
| General | ui.language | en-US only | Language packs not licensed |
| General | timezone | America/Chicago |   |
| General | support.contact | Sanjay Luna ext. 214 | Shown on Help screen |
| Labels | label.quick\_open | Go To | Replaces "Quick Open" |
| Labels | label.read\_sign | Acknowledge | Replaces "Read and Sign" |
| Labels | label.reading\_list | My Reading | Replaces "Assignments" |
| Labels | label.route | Submit for Approval | Replaces "Route" |
| Labels | label.amend | Request Correction | Replaces "Amend Record" |
| Labels | label.document\_number | Doc No. | Replaces "Document Number" |
| Access | permission.union | true | Member of several groups gets all their rights |
| Access | permission.deny\_wins | true | A Deny beats any Allow |
| Access | reader.states\_visible | Effective | Readers see other states only through a reading task |
| Access | session.desktop.idle\_minutes | 30 |   |
| Access | password.lockout\_attempts | 3 |   |
| Search | search.full\_text | off | Title, Doc No., keywords only |
| Search | search.scope | current view | Search looks inside the view that is showing |
| Search | goto.scope | library | Needs the complete Doc No. |
| Search | desktop.default\_view | All Sites |   |
| Printing | print.allowed\_states | Effective |   |
| Printing | print.stamp.enabled | true | Footer stamp: date, time, terminal, Doc No., version, valid-until |
| Printing | print.stamp.valid\_hours | 24 | Counted from the print time |
| Printing | print.superseded | Document Control only | Watermark SUPERSEDED |
| Check-out | checkout.workspace | C:\\Filewright\\Work | On the PC used. Not synchronized |
| Check-out | checkout.max\_days | 5 | Calendar days |
| Check-out | checkout.at\_limit | release lock; do not upload working copy | Runs in the 23:30 nightly job |
| Check-out | checkout.undo | owner or Document Control | Working copy is deleted |
| Check-out | checkin.comment\_required | false |   |
| Check-out | submit.while\_checked\_out | blocked |   |
| Workflow | workflow.sod | author cannot sign any step; one person cannot sign two steps | Applies to all classes |
| Workflow | workflow.sod.on\_conflict | hold at step | No notice is sent |
| Workflow | workflow.alternate.selection | chosen by author on the submit form | No automatic routing to alternates |
| Workflow | workflow.return | any reviewer can return to Draft with a comment |   |
| Workflow | signature.method | password at each signature |   |
| Effective dates | effective.min\_lead\_days | 3 | Calendar days after final approval. Override: Document Control |
| Effective dates | effective.job.start | 00:00 | Daily. New version goes live, old version becomes Superseded |
| Effective dates | effective.job.expected\_minutes | 15 | Versions change one by one during the job |
| Effective dates | effective.notice.desktop | on | Banner shows the coming version and date |
| Effective dates | effective.notice.kiosk | off |   |
| Effective dates | effective.notice.email | author and approvers |   |
| Reading | reading.created\_at | final approval |   |
| Reading | reading.due\_days | 7 |   |
| Reading | reading.pending\_view | on | Assigned person can open the coming version from the reading task. Print is off |
| Reading | reading.require\_last\_page | true | Button stays gray until the last page has been shown in this session |
| Reading | reading.credit | account signed in at the moment of tapping |   |
| Reading | reading.accept\_without\_task | true | Stored as an event only |
| Reading | reading.reassign\_signoff | not available |   |
| Records | records.states | Filed | Read-only when filed. No delete, no replace |
| Records | records.duplicate\_check | warn only | Compares batch no. or VFD no. |
| Records | records.retention.BPR | 3 years from date made | Company rule |
| Records | records.retention.VFD | 2 years from date issued |   |
| Records | records.correction | routes to Document Control; original stays, correction is linked |   |
| Notices | email.enabled | true | Floor staff have no mailbox; overdue notices go to the lead |

**Sheet: Kiosks**

| Terminal | Location | Signed-in account | View shown | View can be changed by user | Session after badge | After idle limit | Idle limit (sec) | Printer |
|---|---|---|---|---|---|---|---|---|
| MILL-1 | Batching control room | KIOSK-MILL | Site = GI-MILL | No | View stays with the terminal | Returns to signed-in account; open document stays on screen | 180 | Yes |
| MILL-2 | Mixer deck | KIOSK-MILL | Site = GI-MILL | No | View stays with the terminal | Returns to signed-in account; open document stays on screen | 180 | Yes |
| MILL-3 | Loadout | KIOSK-MILL | Site = GI-MILL | No | View stays with the terminal | Returns to signed-in account; open document stays on screen | 180 | Yes |
| RECV-1 | Receiving office | KIOSK-RECV | Site = GI-WHSE | No | View stays with the terminal | Returns to signed-in account; open document stays on screen | 180 | Yes |
| SHOP-1 | Corridor by lab and shop | KIOSK-MNT | All Sites | No | View stays with the terminal | Returns to signed-in account; open document stays on screen | 180 | Yes |

**Sheet: Groups**

| Group | Account | Name or position |
|---|---|---|
| READER-FLOOR | 109 | Shift Lead |
| READER-FLOOR | 110 | Jacob Ortega |
| READER-FLOOR | 111 | Shift Lead |
| READER-FLOOR | 112 | Mill Operator |
| READER-FLOOR | 113 | Mill Operator |
| READER-FLOOR | 114 | Mill Operator |
| READER-FLOOR | 115 | Mill Operator |
| READER-FLOOR | 116 | Mill Operator |
| READER-FLOOR | 117 | Mill Operator |
| READER-FLOOR | 118 | Mill Operator |
| READER-FLOOR | 119 | Mill Operator |
| READER-FLOOR | 120 | Mill Operator |
| READER-FLOOR | 121 | Mill Operator |
| READER-FLOOR | 122 | Mill Operator |
| READER-FLOOR | 123 | Mill Operator |
| READER-FLOOR | 124 | Mill Operator |
| READER-FLOOR | 125 | Mill Operator |
| READER-FLOOR | 126 | Receiving and Warehouse |
| READER-FLOOR | 127 | Receiving and Warehouse |
| READER-FLOOR | 128 | Receiving and Warehouse |
| READER-FLOOR | 129 | Receiving and Warehouse |
| READER-FLOOR | 130 | Maintenance Technician |
| READER-FLOOR | 131 | Maintenance Technician |
| READER-FLOOR | 132 | Senior QA Technician |
| READER-FLOOR | 133 | QA Technician |
| READER-FLOOR | 134 | QA Technician |
| READER-FLOOR | KIOSK-MILL | Kiosk account |
| READER-FLOOR | KIOSK-RECV | Kiosk account |
| READER-FLOOR | KIOSK-MNT | Kiosk account |
| READER-OFFICE | 101 | Mary Ross |
| READER-OFFICE | 102 | Omar Patterson |
| READER-OFFICE | 103 | Danielle Medina |
| READER-OFFICE | 104 | Sanjay Luna |
| READER-OFFICE | 105 | Folake Li |
| READER-OFFICE | 106 | Jesse Estrada |
| READER-OFFICE | 107 | Jessica Lindqvist |
| READER-OFFICE | 108 | Steven Mitchell |
| READER-OFFICE | 135 | Order Desk Clerk |
| READER-OFFICE | 136 | Order Desk Clerk |
| READER-OFFICE | 137 | Order Desk Clerk |
| READER-OFFICE | 138 | Production Scheduler |
| FILER-BPR | 109 | Shift Lead |
| FILER-BPR | 110 | Jacob Ortega |
| FILER-BPR | 111 | Shift Lead |
| FILER-BPR | 132 | Senior QA Technician |
| FILER-BPR | 133 | QA Technician |
| FILER-BPR | 134 | QA Technician |
| FILER-VFD | 135 | Order Desk Clerk |
| FILER-VFD | 136 | Order Desk Clerk |
| FILER-VFD | 137 | Order Desk Clerk |
| AUTHOR | 102 | Omar Patterson |
| AUTHOR | 103 | Danielle Medina |
| AUTHOR | 105 | Folake Li |
| AUTHOR | 106 | Jesse Estrada |
| AUTHOR | 107 | Jessica Lindqvist |
| AUTHOR | 108 | Steven Mitchell |
| AUTHOR | 132 | Senior QA Technician |
| SOP-TECH | 102 | Omar Patterson |
| SOP-TECH | 107 | Jessica Lindqvist |

… (6 more rows in the original file)

**Sheet: Permissions**

| Group | Class | State | Allow | Deny |
|---|---|---|---|---|
| READER-FLOOR | All controlled classes | Effective | View, Print, Acknowledge | Download |
| READER-OFFICE | All controlled classes | Effective | View, Print, Download, Acknowledge |   |
| FILER-BPR | Batch Production Record | - | File a Record, View, Request Correction |   |
| FILER-VFD | Veterinary Feed Directive | - | File a Record, View, Request Correction |   |
| AUTHOR | Procedure, Job Aid, Form, Label, Ingredient Specification, Master Formula | Draft | Create, View, Check Out, Check In, Undo Check-Out, Submit for Approval |   |
| AUTHOR | Same classes | In Review, Approved - pending, Superseded | View |   |
| SOP-TECH | Procedure, Job Aid, Form, Label, Ingredient Specification | In Review | View, Sign technical step, Return |   |
| FORM-TECH | Master Formula | In Review | View, Sign technical step, Return |   |
| ALT-FORM-TECH | Master Formula | In Review | View, Sign technical step, Return (only when chosen) |   |
| QA-FINAL | All controlled classes | In Review | View, Sign final step, Return |   |
| ALT-QA-FINAL | All controlled classes | In Review | View, Sign final step, Return (only when chosen) |   |
| DOC-CONTROL | All | All | View, Print, Reclassify, Override effective date, Process corrections, Undo any check-out |   |
| SYSADMIN | All | All | Settings, views, bulk metadata, workflow override |   |

**Sheet: Workflows**

| Class | Step 1 (technical) | Alternate for step 1 | Step 2 (final) | Alternate for step 2 |
|---|---|---|---|---|
| Procedure, Job Aid | SOP-TECH (any one member) | none | QA-FINAL | ALT-QA-FINAL |
| Form | SOP-TECH (any one member) | none | QA-FINAL | ALT-QA-FINAL |
| Label | SOP-TECH (any one member) | none | QA-FINAL | ALT-QA-FINAL |
| Ingredient Specification | SOP-TECH (any one member) | none | QA-FINAL | ALT-QA-FINAL |
| Master Formula | FORM-TECH | ALT-FORM-TECH | QA-FINAL | ALT-QA-FINAL |

**Sheet: Document\_index**

| Doc No. | Title | Class | Version | Status | Effective | Site | Owner | Coming version | Coming effective date | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| MF-1003 | Feedlot Receiving Starter Premix | Master Formula | 6 | Effective | 2025-04-27 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1007 | Feedlot Step-Up 1 Premix | Master Formula | 1 | Effective | 2025-07-19 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1008 | Feedlot Step-Up 2 Premix | Master Formula | 2 | Effective | 2025-06-23 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1014 | Feedlot Finisher Premix 250 | Master Formula | 2 | Effective | 2025-04-22 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1042 | Feedlot Finisher Premix 500 (monensin) | Master Formula | 6 | Effective | 2026-03-09 |   | Nutrition | v7 Approved - pending | 2026-04-28 | Migrated 02/28/2026 |
| MF-1043 | Feedlot Finisher Premix 500 (non-medicated) | Master Formula | 1 | Effective | 2025-12-28 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1017 | Heifer Finisher Premix | Master Formula | 4 | Effective | 2025-10-14 |   | Nutrition | v5 Approved - pending | 2026-04-28 | Migrated 02/28/2026 |
| MF-1019 | Heifer Development Premix | Master Formula | 1 | Effective | 2025-04-17 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1021 | Cow-Calf Mineral 8% Phos | Master Formula | 2 | Effective | 2025-06-28 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1022 | Cow-Calf Mineral 12% Phos | Master Formula | 5 | Effective | 2026-01-03 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1023 | Cow-Calf Mineral High Mag | Master Formula | 1 | Effective | 2025-12-13 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1026 | Breeder Mineral Chelated | Master Formula | 2 | Effective | 2025-12-05 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1028 | Creep Feed Premix 14 | Master Formula | 4 | Effective | 2025-06-21 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1029 | Creep Feed Premix 16 (decoquinate) | Master Formula | 4 | Effective | 2025-12-27 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1031 | Calf Grower Premix | Master Formula | 4 | Effective | 2026-03-18 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1032 | Calf Grower Premix (decoquinate) | Master Formula | 3 | Effective | 2026-03-13 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1035 | Stocker Mineral (monensin) | Master Formula | 3 | Effective | 2025-07-21 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1036 | Stocker Mineral (non-medicated) | Master Formula | 2 | Effective | 2026-03-30 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1044 | Dairy Lactation Premix A | Master Formula | 3 | Effective | 2025-04-22 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1045 | Dairy Lactation Premix B | Master Formula | 1 | Effective | 2025-09-11 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1047 | Dairy Close-Up Premix | Master Formula | 2 | Effective | 2025-09-22 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1048 | Dairy Dry Cow Premix | Master Formula | 3 | Effective | 2026-04-08 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1049 | Dairy Heifer Premix (monensin) | Master Formula | 3 | Effective | 2025-03-23 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1050 | Swine Nursery Premix 1 | Master Formula | 6 | Effective | 2025-10-22 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1051 | Swine Nursery Premix 2 | Master Formula | 5 | Effective | 2025-05-03 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1052 | Swine Grower Premix | Master Formula | 4 | Effective | 2025-04-10 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1055 | Swine Finisher Premix | Master Formula | 3 | Effective | 2026-03-16 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1056 | Swine Finisher Premix Low Phos | Master Formula | 6 | Effective | 2026-01-11 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1058 | Sow Gestation Premix | Master Formula | 5 | Effective | 2026-03-27 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1059 | Sow Lactation Premix | Master Formula | 2 | Effective | 2025-04-05 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1061 | Sheep Mineral No Added Copper | Master Formula | 1 | Effective | 2025-06-25 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1063 | Lamb Grower Premix (lasalocid) | Master Formula | 3 | Effective | 2025-04-10 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1064 | Goat Mineral | Master Formula | 2 | Effective | 2026-04-10 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1070 | Trace Mineral Base 1 | Master Formula | 4 | Effective | 2025-07-21 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1071 | Trace Mineral Base 2 | Master Formula | 4 | Effective | 2026-01-20 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1074 | Vitamin ADE Base | Master Formula | 3 | Effective | 2025-06-30 |   | Nutrition | v4 Approved - pending | 2026-05-06 | Migrated 02/28/2026 |
| MF-1075 | Vitamin E Selenium Base | Master Formula | 3 | Effective | 2025-08-29 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1080 | Feedlot Receiving Premix (CTC, VFD) | Master Formula | 2 | Effective | 2025-07-15 |   | Nutrition |   |   | Migrated 02/28/2026 |
| MF-1090 | Grower Premix Hi-Zinc | Master Formula | 1 | Effective | 2026-03-11 | GI-MILL | Nutrition |   |   | Created in Filewright |
| MF-1091 | Cow-Calf Mineral Fly Control | Master Formula | 1 | Effective | 2026-03-24 | GI-MILL | Nutrition |   |   | Created in Filewright |
| MF-1092 | Dairy Transition Premix | Master Formula | 1 | Effective | 2026-04-02 | GI-MILL | Nutrition |   |   | Created in Filewright |
| SOP-PR-001 | Mill Start-Up and Shutdown | Procedure | 2 | Effective | 2025-07-21 | GI-MILL | Production |   |   | Migrated 02/28/2026 |
| SOP-PR-002 | Batching Sequence and Scale Check | Procedure | 4 | Effective | 2026-03-16 | GI-MILL | Production |   |   | Migrated 02/28/2026 |
| SOP-PR-003 | Micro-Ingredient Weighing | Procedure | 4 | Effective | 2025-07-17 | GI-MILL | Production |   |   | Migrated 02/28/2026 |
| SOP-PR-004 | Hand-Add Verification | Procedure | 6 | Effective | 2025-12-11 | GI-MILL | Production |   |   | Migrated 02/28/2026 |
| SOP-PR-005 | Mixer Run Time | Procedure | 2 | Effective | 2025-08-14 | GI-MILL | Production |   |   | Migrated 02/28/2026 |
| SOP-PR-006 | Flush and Sequencing | Procedure | 3 | Effective | 2026-03-16 | GI-MILL | Production |   |   | Migrated 02/28/2026 |
| SOP-PR-007 | Magnet and Screener Inspection | Procedure | 4 | Effective | 2026-04-03 | GI-MILL | Production |   |   | Migrated 02/28/2026 |
| SOP-PR-008 | Pellet Line Set-Up | Procedure | 4 | Effective | 2025-07-16 | GI-MILL | Production |   |   | Migrated 02/28/2026 |
| SOP-PR-009 | Conditioner Temperature | Procedure | 1 | Effective | 2025-06-17 | GI-MILL | Production |   |   | Migrated 02/28/2026 |
| SOP-PR-010 | Bagging and Sewing | Procedure | 5 | Effective | 2025-08-09 | GI-MILL | Production |   |   | Migrated 02/28/2026 |
| SOP-PR-011 | Drug Ingredient Daily Inventory | Procedure | 2 | Effective | 2025-11-11 | GI-MILL | Production |   |   | Migrated 02/28/2026 |
| SOP-PR-012 | Bulk Loadout | Procedure | 4 | Effective | 2026-01-24 | GI-MILL | Production |   |   | Migrated 02/28/2026 |
| SOP-PR-013 | Rework and Salvage | Procedure | 4 | Effective | 2025-05-13 | GI-MILL | Production |   |   | Migrated 02/28/2026 |
| SOP-PR-014 | Carryover Clean-Out | Procedure | 4 | Effective | 2025-08-04 | GI-MILL | Production | v5 Approved - pending | 2026-04-24 | Migrated 02/28/2026 |
| SOP-PR-015 | Shift Handover | Procedure | 2 | Effective | 2025-12-13 | GI-MILL | Production |   |   | Migrated 02/28/2026 |
| SOP-WH-001 | Ingredient Receiving | Procedure | 5 | Effective | 2025-07-13 | GI-WHSE | Warehouse |   |   | Migrated 02/28/2026 |
| SOP-WH-002 | Receiving Scale Use | Procedure | 6 | Effective | 2025-12-25 | GI-WHSE | Warehouse |   |   | Migrated 02/28/2026 |
| SOP-WH-003 | Drug Ingredient Receipt and Lock-Up | Procedure | 2 | Effective | 2026-03-18 | GI-WHSE | Warehouse |   |   | Migrated 02/28/2026 |

… (73 more rows in the original file)

**Sheet: Reading\_tasks**

| Doc No. | Version | Assigned to | Assigned | Due | Status on 04/10 | Completed |
|---|---|---|---|---|---|---|
| SOP-QA-002 | 3 | 101 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-09 15:40 |
| SOP-QA-002 | 3 | 102 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-04 09:34 |
| SOP-QA-002 | 3 | 103 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-02 08:53 |
| SOP-QA-002 | 3 | 104 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-03 08:49 |
| SOP-QA-002 | 3 | 105 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-09 15:00 |
| SOP-QA-002 | 3 | 106 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-03 09:45 |
| SOP-QA-002 | 3 | 107 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-09 09:25 |
| SOP-QA-002 | 3 | 108 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-06 11:13 |
| SOP-QA-002 | 3 | 109 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-09 12:49 |
| SOP-QA-002 | 3 | 110 | 2026-02-27 | 2026-03-06 | Overdue |   |
| SOP-QA-002 | 3 | 111 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-06 03:26 |
| SOP-QA-002 | 3 | 112 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-04 09:51 |
| SOP-QA-002 | 3 | 113 | 2026-02-27 | 2026-03-06 | Overdue |   |
| SOP-QA-002 | 3 | 114 | 2026-02-27 | 2026-03-06 | Overdue |   |
| SOP-QA-002 | 3 | 115 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-04 09:41 |
| SOP-QA-002 | 3 | 116 | 2026-02-27 | 2026-03-06 | Overdue |   |
| SOP-QA-002 | 3 | 117 | 2026-02-27 | 2026-03-06 | Overdue |   |
| SOP-QA-002 | 3 | 118 | 2026-02-27 | 2026-03-06 | Overdue |   |
| SOP-QA-002 | 3 | 119 | 2026-02-27 | 2026-03-06 | Overdue |   |
| SOP-QA-002 | 3 | 120 | 2026-02-27 | 2026-03-06 | Overdue |   |
| SOP-QA-002 | 3 | 121 | 2026-02-27 | 2026-03-06 | Overdue |   |
| SOP-QA-002 | 3 | 122 | 2026-02-27 | 2026-03-06 | Overdue |   |
| SOP-QA-002 | 3 | 123 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-03 01:55 |
| SOP-QA-002 | 3 | 124 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-06 04:02 |
| SOP-QA-002 | 3 | 125 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-05 05:53 |
| SOP-QA-002 | 3 | 126 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-09 07:00 |
| SOP-QA-002 | 3 | 127 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-09 11:53 |
| SOP-QA-002 | 3 | 128 | 2026-02-27 | 2026-03-06 | Overdue |   |
| SOP-QA-002 | 3 | 129 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-04 16:52 |
| SOP-QA-002 | 3 | 130 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-05 15:38 |
| SOP-QA-002 | 3 | 131 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-09 12:15 |
| SOP-QA-002 | 3 | 132 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-09 10:59 |
| SOP-QA-002 | 3 | 133 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-03 09:17 |
| SOP-QA-002 | 3 | 134 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-05 18:15 |
| SOP-QA-002 | 3 | 135 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-02 10:05 |
| SOP-QA-002 | 3 | 136 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-04 08:59 |
| SOP-QA-002 | 3 | 137 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-09 09:30 |
| SOP-QA-002 | 3 | 138 | 2026-02-27 | 2026-03-06 | Complete | 2026-03-06 15:34 |
| SOP-PR-006 | 3 | 109 | 2026-03-10 | 2026-03-17 | Complete | 2026-03-10 08:57 |
| SOP-PR-006 | 3 | 110 | 2026-03-10 | 2026-03-17 | Complete | 2026-03-16 21:24 |
| SOP-PR-006 | 3 | 111 | 2026-03-10 | 2026-03-17 | Complete | 2026-03-10 01:56 |
| SOP-PR-006 | 3 | 112 | 2026-03-10 | 2026-03-17 | Overdue |   |
| SOP-PR-006 | 3 | 113 | 2026-03-10 | 2026-03-17 | Complete | 2026-03-16 12:33 |
| SOP-PR-006 | 3 | 114 | 2026-03-10 | 2026-03-17 | Overdue |   |
| SOP-PR-006 | 3 | 115 | 2026-03-10 | 2026-03-17 | Overdue |   |
| SOP-PR-006 | 3 | 116 | 2026-03-10 | 2026-03-17 | Complete | 2026-03-10 10:44 |
| SOP-PR-006 | 3 | 117 | 2026-03-10 | 2026-03-17 | Complete | 2026-03-17 18:09 |
| SOP-PR-006 | 3 | 118 | 2026-03-10 | 2026-03-17 | Complete | 2026-03-19 16:57 |
| SOP-PR-006 | 3 | 119 | 2026-03-10 | 2026-03-17 | Overdue |   |
| SOP-PR-006 | 3 | 120 | 2026-03-10 | 2026-03-17 | Complete | 2026-03-16 18:56 |
| SOP-PR-006 | 3 | 121 | 2026-03-10 | 2026-03-17 | Complete | 2026-03-16 19:31 |
| SOP-PR-006 | 3 | 122 | 2026-03-10 | 2026-03-17 | Overdue |   |
| SOP-PR-006 | 3 | 123 | 2026-03-10 | 2026-03-17 | Overdue |   |
| SOP-PR-006 | 3 | 124 | 2026-03-10 | 2026-03-17 | Overdue |   |
| SOP-PR-006 | 3 | 125 | 2026-03-10 | 2026-03-17 | Complete | 2026-03-10 01:30 |
| SOP-PR-002 | 4 | 109 | 2026-03-11 | 2026-03-18 | Overdue |   |
| SOP-PR-002 | 4 | 110 | 2026-03-11 | 2026-03-18 | Overdue |   |
| SOP-PR-002 | 4 | 111 | 2026-03-11 | 2026-03-18 | Complete | 2026-03-16 03:20 |
| SOP-PR-002 | 4 | 112 | 2026-03-11 | 2026-03-18 | Complete | 2026-03-11 10:19 |

… (92 more rows in the original file)

**Sheet: Reading\_signoffs**

| Time | Doc No. | Version | Account | Terminal |
|---|---|---|---|---|
| 2026-03-02 08:53 | SOP-QA-002 | 3 | 103 | Desktop |
| 2026-03-02 10:05 | SOP-QA-002 | 3 | 135 | Desktop |
| 2026-03-03 01:55 | SOP-QA-002 | 3 | 123 | MILL-3 |
| 2026-03-03 08:49 | SOP-QA-002 | 3 | 104 | Desktop |
| 2026-03-03 09:17 | SOP-QA-002 | 3 | 133 | SHOP-1 |
| 2026-03-03 09:45 | SOP-QA-002 | 3 | 106 | Desktop |
| 2026-03-04 08:59 | SOP-QA-002 | 3 | 136 | Desktop |
| 2026-03-04 09:34 | SOP-QA-002 | 3 | 102 | Desktop |
| 2026-03-04 09:41 | SOP-QA-002 | 3 | 115 | MILL-2 |
| 2026-03-04 09:51 | SOP-QA-002 | 3 | 112 | MILL-2 |
| 2026-03-04 16:52 | SOP-QA-002 | 3 | 129 | RECV-1 |
| 2026-03-05 05:53 | SOP-QA-002 | 3 | 125 | MILL-2 |
| 2026-03-05 15:38 | SOP-QA-002 | 3 | 130 | SHOP-1 |
| 2026-03-05 18:15 | SOP-QA-002 | 3 | 134 | SHOP-1 |
| 2026-03-06 03:26 | SOP-QA-002 | 3 | 111 | MILL-1 |
| 2026-03-06 04:02 | SOP-QA-002 | 3 | 124 | MILL-1 |
| 2026-03-06 11:13 | SOP-QA-002 | 3 | 108 | Desktop |
| 2026-03-06 14:08 | SOP-QA-002 | 3 | KIOSK-MILL | MILL-1 |
| 2026-03-06 14:09 | SOP-QA-002 | 3 | KIOSK-MILL | MILL-1 |
| 2026-03-06 14:09 | SOP-QA-002 | 3 | KIOSK-MILL | MILL-1 |
| 2026-03-06 14:10 | SOP-QA-002 | 3 | KIOSK-MILL | MILL-1 |
| 2026-03-06 14:11 | SOP-QA-002 | 3 | KIOSK-MILL | MILL-1 |
| 2026-03-06 14:12 | SOP-QA-002 | 3 | KIOSK-MILL | MILL-1 |
| 2026-03-06 15:34 | SOP-QA-002 | 3 | 138 | Desktop |
| 2026-03-09 07:00 | SOP-QA-002 | 3 | 126 | RECV-1 |
| 2026-03-09 09:02 | SOP-QA-002 | 3 | KIOSK-MILL | MILL-1 |
| 2026-03-09 09:25 | SOP-QA-002 | 3 | 107 | Desktop |
| 2026-03-09 09:30 | SOP-QA-002 | 3 | 137 | Desktop |
| 2026-03-09 10:59 | SOP-QA-002 | 3 | 132 | SHOP-1 |
| 2026-03-09 11:53 | SOP-QA-002 | 3 | 127 | RECV-1 |
| 2026-03-09 12:15 | SOP-QA-002 | 3 | 131 | SHOP-1 |
| 2026-03-09 12:49 | SOP-QA-002 | 3 | 109 | MILL-3 |
| 2026-03-09 15:00 | SOP-QA-002 | 3 | 105 | Desktop |
| 2026-03-09 15:22 | SOP-QA-002 | 3 | KIOSK-RECV | RECV-1 |
| 2026-03-09 15:40 | SOP-QA-002 | 3 | 101 | Desktop |
| 2026-03-10 01:30 | SOP-PR-006 | 3 | 125 | MILL-2 |
| 2026-03-10 01:56 | SOP-PR-006 | 3 | 111 | MILL-2 |
| 2026-03-10 08:57 | SOP-PR-006 | 3 | 109 | MILL-1 |
| 2026-03-10 10:33 | SOP-QA-002 | 3 | KIOSK-MILL | MILL-2 |
| 2026-03-10 10:44 | SOP-PR-006 | 3 | 116 | MILL-1 |
| 2026-03-11 03:06 | SOP-QA-002 | 3 | KIOSK-MILL | MILL-1 |
| 2026-03-11 10:19 | SOP-PR-002 | 4 | 112 | MILL-3 |
| 2026-03-11 14:49 | SOP-PR-002 | 4 | 119 | MILL-2 |
| 2026-03-12 01:34 | SOP-PR-002 | 4 | 124 | MILL-2 |
| 2026-03-13 09:07 | SOP-WH-003 | 2 | KIOSK-RECV | RECV-1 |
| 2026-03-16 03:20 | SOP-PR-002 | 4 | 111 | MILL-1 |
| 2026-03-16 08:40 | SOP-PR-002 | 4 | 115 | MILL-3 |
| 2026-03-16 10:13 | SOP-WH-003 | 2 | KIOSK-RECV | RECV-1 |
| 2026-03-16 12:33 | SOP-PR-006 | 3 | 113 | MILL-3 |
| 2026-03-16 13:47 | SOP-SF-001 | 5 | 136 | Desktop |
| 2026-03-16 15:21 | SOP-MT-001 | 3 | 108 | Desktop |
| 2026-03-16 17:11 | SOP-PR-002 | 4 | 117 | MILL-3 |
| 2026-03-16 18:56 | SOP-PR-006 | 3 | 120 | MILL-1 |
| 2026-03-16 19:31 | SOP-PR-006 | 3 | 121 | MILL-2 |
| 2026-03-16 21:24 | SOP-PR-006 | 3 | 110 | MILL-3 |
| 2026-03-17 02:59 | SOP-PR-006 | 3 | KIOSK-MILL | MILL-1 |
| 2026-03-17 09:27 | SOP-MT-001 | 3 | 131 | SHOP-1 |
| 2026-03-17 15:26 | SOP-SF-001 | 5 | 106 | Desktop |
| 2026-03-17 17:55 | SOP-WH-003 | 2 | KIOSK-RECV | RECV-1 |

… (58 more rows in the original file)

**Sheet: TRN\_environment**

| Training environment (TRN) |   |
|---|---|
| Notes s.luna 04/09/2026 |   |
| Item | Detail |
| Address | training.filewright.loupbend (training room PCs only) |
| Training room | 6 PCs (TRN-PC1 to TRN-PC6). Projector on the instructor PC, signed in as Document Control. |
| Reset | Restored from the snapshot every night, 02:00 to 02:45. No other reset is possible before May; the vendor has to run it. |
| Client | Desktop client on all six PCs. The kiosk client cannot be installed there. Default view is All Sites. |
| Switch User | Works. No badge reader in the room: type the account and password. |
| Kiosk account | TRN-KIOSK behaves as a kiosk account and may be open on all six PCs at once. All other training accounts: one session at a time. |
| Idle limit | 900 seconds for every account. |
| Nightly effective-date job | Switched off. |
| Email | Switched off. |
| Printing | To the screen only. The stamp appears on the preview. |
| Workflows | Procedure workflow only. Other classes cannot be submitted. |
| Records | Duplicate check works as in production. A scan can be filed once. |

**Sheet: TRN\_accounts**

| Account | Password | Groups |
|---|---|---|
| TRN-KIOSK | training1 | READER-FLOOR |
| TRN-F1 | training1 | READER-FLOOR, FILER-BPR |
| TRN-F2 | training1 | READER-FLOOR, FILER-BPR |
| TRN-F3 | training1 | READER-FLOOR, FILER-BPR |
| TRN-F4 | training1 | READER-FLOOR, FILER-BPR |
| TRN-F5 | training1 | READER-FLOOR, FILER-BPR |
| TRN-F6 | training1 | READER-FLOOR, FILER-BPR |
| TRN-A1 | training1 | READER-OFFICE, AUTHOR |
| TRN-A2 | training1 | READER-OFFICE, AUTHOR |
| TRN-A3 | training1 | READER-OFFICE, AUTHOR |
| TRN-A4 | training1 | READER-OFFICE, AUTHOR |
| TRN-P1 | training1 | READER-OFFICE, SOP-TECH |
| TRN-P2 | training1 | READER-OFFICE, QA-FINAL |
| TRN-O1 | training1 | READER-OFFICE, FILER-VFD |
| TRN-O2 | training1 | READER-OFFICE, FILER-VFD |

**Sheet: TRN\_content**

| Doc No. | Title or file | Class | Version | State in snapshot | Detail |
|---|---|---|---|---|---|
| SOP-9001 | Hand Tool Check (training) | Procedure | 2 | Effective | 5 pages. Reading task open for TRN-F1 to TRN-F6 |
| SOP-9002 | Spill Clean-Up (training) | Procedure | 1 | Effective | 4 pages. Reading task open for TRN-F1 to TRN-F6 |
| SOP-9003 | Visitor Sign-In (training) | Procedure | 3 | Effective | 2 pages. Reading task open for TRN-F1 to TRN-F3 |
| MF-9042 | Training Finisher Premix | Master Formula | 3 | Effective | Version 4 is Approved - pending, effective 05/01/2026. Site blank |
| MF-9051 | Training Mineral | Master Formula | 3 | Effective | Version 2 is Superseded. Site blank |
| MF-9060 | Training Starter | Master Formula | 1 | Effective | Site GI-MILL |
| SOP-9101 | Training Draft 1 | Procedure | 0.3 | Draft | Owner TRN-A1. Checked in |
| SOP-9102 | Training Draft 2 | Procedure | 0.2 | Draft | Owner TRN-A2. Checked in |
| SOP-9103 | Training Draft 3 | Procedure | 0.2 | Draft | Owner TRN-A3. Checked in |
| SOP-9104 | Training Draft 4 | Procedure | 0.4 | Draft | Owner TRN-A4. Checked out by TRN-A4 on PC LAPTOP-07 |
| SOP-9201 | Training Review 1 | Procedure | 0.5 | In Review | Author TRN-A1. Waiting at step 1 (technical) |
| SOP-9202 | Training Review 2 | Procedure | 0.5 | In Review | Author TRN-A2. Step 1 signed by TRN-P1. Waiting at step 2 (final) |
| BPR scans | T:\\Scans\\BPR\_01.pdf to BPR\_12.pdf | Scan files |   | Not filed | 12 different batch numbers, 990101-01 to 990101-12 |
| VFD scans | T:\\Scans\\VFD\_01.pdf to VFD\_04.pdf | Scan files |   | Not filed | 4 different VFD numbers |

## Filewright\_support\_log\_2026-03-02\_to\_04-10.xlsx

[Open the file](inputs/Filewright_support_log_2026-03-02_to_04-10.xlsx) · Excel workbook, 18 KB

**Sheet: Tickets**

| Ticket | Opened | Reported by (emp. no.) | Category | What they said | What was done | Close code | Minutes |
|---|---|---|---|---|---|---|---|
| FW-0001 | 2026-03-02 09:51 | 115 | Login and badge | badge not recognised | Enrolled badge. | Resolved | 3 |
| FW-0002 | 2026-03-03 03:25 | 122 | Printing | no print MILL-2 | Power cycled printer. | Open with vendor | 36 |
| FW-0003 | 2026-03-03 08:05 | 112 | Printing | MILL-1 prints half a page | Restarted spooler. | Open with vendor | 35 |
| FW-0004 | 2026-03-03 11:07 | 102 | Check-out | Edited the start-up procedure and saved it. Jessica opens it and none of my changes are there. | He saved in Word but never checked in. Walked him through Check In. | User education | 10 |
| FW-0005 | 2026-03-03 15:59 | 108 | Check-out | Where did my screen change procedure edits go? I saved three times | Not checked in. | User education | 13 |
| FW-0006 | 2026-03-03 19:56 | 117 | Printing | printer at batching not printing | Driver issue, with vendor. | Open with vendor | 10 |
| FW-0007 | 2026-03-03 20:47 | 121 | Login and badge | badge not recognised | Enrolled badge. | Resolved | 8 |
| FW-0008 | 2026-03-04 04:44 | 123 | Search | Nothing comes up for step up 2. Had to wait for day shift. | Called back next morning. Opens fine from office. | Cannot reproduce | 14 |
| FW-0009 | 2026-03-04 05:31 | 125 | Login and badge | badge not recognized, kiosk MILL-3 | Enrolled badge. | Resolved | 4 |
| FW-0010 | 2026-03-04 09:03 | 112 | Search | Typed feedlot receiving starter at the batching kiosk, zero results. It was in the binder. | Found it from my PC on the first try. Showed him how to spell check the search. | User education | 9 |
| FW-0011 | 2026-03-04 11:56 | 109 | Permissions | My guys can not see any formulas. Are they set up right? | Checked group, operators have View on Master Formula. Access is correct. | No fault found | 24 |
| FW-0012 | 2026-03-04 12:32 | 105 | Check-out | Saved the action plan yesterday, today the library has the old one | Explained Check In. | User education | 15 |
| FW-0013 | 2026-03-04 19:37 | 118 | Search | cannot find MF-1007 in search, kiosk MILL-1 | Tried it on my own login, comes right up. Asked her to try again. | Cannot reproduce | 20 |
| FW-0014 | 2026-03-05 00:38 | 122 | Search | MF 1042 not in there. Third night this week. | Typed MF-1042 into the Go To box while on the phone and it opened. | Resolved by phone | 21 |
| FW-0015 | 2026-03-05 11:00 | 101 | Approval | I approved the flush SOP yesterday, Omar says the floor still sees the old one | Effective date was set for Mon 16 Mar. | No fault found | 9 |
| FW-0016 | 2026-03-05 12:07 | 114 | Search | Search "finisher 500" gives me procedures and labels, no formula | Explained search ranks by title. Suggested fewer words. | User education | 26 |
| FW-0017 | 2026-03-05 14:27 | 131 | Login and badge | No badge enrolled | Enrolled badge. | Resolved | 10 |
| FW-0018 | 2026-03-05 14:45 | 135 | Login and badge | password reset | Reset. | Resolved | 7 |
| FW-0019 | 2026-03-05 15:02 | 103 | Check-out | Version in the library is 3.1, my copy has the new zinc level. Which one is real? | Hers was never checked in. | User education | 24 |
| FW-0020 | 2026-03-05 15:26 | 120 | Search | Search says 0 documents for heifer finisher | Works on my PC. | Cannot reproduce | 5 |
| FW-0021 | 2026-03-05 17:05 | 129 | Login and badge | badge | Enrolled badge. | Resolved | 6 |
| FW-0022 | 2026-03-06 03:18 | 125 | Search | Looked up cow calf 8 phos by name, got the label but not the formula | Sent her the PDF by text so the run could start. | Workaround | 17 |
| FW-0023 | 2026-03-06 07:30 | 116 | Permissions | no access to formulas, other guys same | Re-added to READER-FLOOR, no change. Will watch. | No fault found | 18 |
| FW-0024 | 2026-03-06 08:09 | 138 | Login and badge | password reset | Reset. | Resolved | 3 |
| FW-0025 | 2026-03-06 10:01 | 126 | Reading tasks | Already acknowledged receiving SOP. Folake says I have not | Task is open. Asked to redo. | User education | 5 |
| FW-0026 | 2026-03-06 10:25 | 109 | Printing | Print comes out with boxes instead of letters | Cleared queue. | Open with vendor | 13 |
| FW-0027 | 2026-03-06 11:04 | 109 | Scanning and records | Batch 260305-02 scanned crooked, scanned again. Now there are two | Left both, told Jesse. | Passed to Document Control | 18 |
| FW-0028 | 2026-03-06 11:59 | 136 | Login and badge | locked out after 3 tries | Reset. | Resolved | 5 |
| FW-0029 | 2026-03-06 14:09 | 138 | Other | can I get a list of all formulas in Excel | Exported. | Resolved | 11 |
| FW-0030 | 2026-03-06 15:15 | 107 | Check-out | Submitted for approval is grey on SOP-LB-002 | Still checked out to her. Check in first. | User education | 24 |
| FW-0031 | 2026-03-06 19:20 | 118 | Printing | stamp prints on top of the mineral table | Restarted spooler. | Open with vendor | 23 |
| FW-0032 | 2026-03-09 04:58 | 122 | Reading tasks | My Reading is empty when I open it but HR says I have 3 | Probably looking before badge in. | Resolved by phone | 8 |
| FW-0033 | 2026-03-09 09:08 | 113 | Search | Dairy lactation A, no results | Found from my PC, MF-1044. Read him the batch weights page. | Resolved by phone | 25 |
| FW-0034 | 2026-03-09 09:08 | 108 | Login and badge | forgot which password, the new one or windows | Reset. | Resolved | 5 |
| FW-0035 | 2026-03-09 09:19 | 127 | Login and badge | badge beeps but nothing | Enrolled badge. | Resolved | 3 |
| FW-0036 | 2026-03-09 10:52 | 107 | Check-out | SOP-PR-004 locked by Omar since Tuesday | Asked Omar to check in. | Resolved | 15 |
| FW-0037 | 2026-03-09 12:00 | 102 | Login and badge | password | Reset. | Resolved | 7 |
| FW-0038 | 2026-03-09 12:53 | 126 | Printing | receiving printer offline | Driver issue, with vendor. | Open with vendor | 33 |
| FW-0039 | 2026-03-09 14:34 | 110 | Reading tasks | Whole crew read and tapped Acknowledge after the toolbox talk. Report shows none of them. | Nothing under their numbers. Not sure where they went. | Monitoring | 12 |
| FW-0040 | 2026-03-09 16:00 | 117 | Reading tasks | I signed the new document control procedure last week and it still says overdue | Report shows no signature from him. Asked him to sign again. | User education | 13 |
| FW-0041 | 2026-03-09 18:00 | 134 | Login and badge | badge not recognised | Enrolled badge. | Resolved | 3 |
| FW-0042 | 2026-03-09 21:10 | 110 | Search | B shift has no luck with formulas on any of the mill kiosks. They walk over to the corridor kiosk by the shop and it finds them there. | Good to know. Kiosk by the shop is same version. Restarted MILL-1 and MILL-2. | Monitoring | 18 |
| FW-0043 | 2026-03-10 08:49 | 114 | Login and badge | badge in then it kicks me off while I am reading | Idle timeout. Told him to keep moving the page. | User education | 4 |
| FW-0044 | 2026-03-10 13:34 | 132 | Check-out | two drafts of same SOP, one on my desktop one in Filewright | Deleted desktop copy after comparing. | Resolved | 26 |
| FW-0045 | 2026-03-10 15:16 | 104 | Other | MILL-2 touch screen calibration | Done. | Resolved | 20 |
| FW-0046 | 2026-03-10 18:16 | 110 | Scanning and records | Wrong formula number on batch record, filed it already. Scanned a second one | Jesse used a correction on the first, marked second as duplicate. | Passed to Document Control | 7 |
| FW-0047 | 2026-03-10 20:10 | 117 | Search | Search broken again | Restarted kiosk. Still no formulas. Other document types show. | Monitoring | 24 |
| FW-0048 | 2026-03-11 02:24 | 123 | Printing | Print button does nothing MILL-1 | Cleared queue. | Open with vendor | 18 |
| FW-0049 | 2026-03-11 05:55 | 124 | Search | swine nursery 1 not there | Walked him to Go To, typed MF-1050 with the dash. Opened. | Resolved by phone | 7 |
| FW-0050 | 2026-03-11 10:12 | 102 | Check-out | cannot edit, opens read only | Opened it with View, not Check Out. | User education | 16 |
| FW-0051 | 2026-03-11 10:57 | 113 | Printing | printed 14 copies of same page | Power cycled printer. | Open with vendor | 13 |
| FW-0052 | 2026-03-11 12:19 | 102 | Approval | approved but kiosk shows old version | Effective date not reached. | No fault found | 3 |
| FW-0053 | 2026-03-11 12:30 | 133 | Login and badge | account not found | Enrolled badge. | Resolved | 3 |
| FW-0054 | 2026-03-12 08:00 | 108 | Check-out | Approver says she got the draft without my last changes | He submitted before checking in the second edit. Returned to draft, redone. | Resolved | 9 |
| FW-0055 | 2026-03-12 09:10 | 103 | Approval | MF-1055 submitted, no movement for a week | Sitting at technical step. Only reviewer in FORM-TECH is Danielle and she wrote it. Pushed it past with the admin override. | Resolved | 9 |
| FW-0056 | 2026-03-12 11:58 | 112 | Other | on-screen keyboard covers the Go To box | Drag it down by the bar. | Resolved | 19 |
| FW-0057 | 2026-03-12 12:05 | 105 | Check-out | Word closed, what do I do now | Check In. | Resolved by phone | 28 |
| FW-0058 | 2026-03-12 14:03 | 137 | Login and badge | password reset | Reset. | Resolved | 3 |
| FW-0059 | 2026-03-12 14:17 | 110 | Printing | two kiosks down for printing on B | Restarted spooler. | Open with vendor | 15 |

… (91 more rows in the original file)

## RE\_Filewright\_training\_week.eml

[Open the file](inputs/RE_Filewright_training_week.eml) · email, 3 KB

```
From: Omar Patterson <opatterson@loupbendpremix.com>
To: Jesse Estrada <jestrada@loupbendpremix.com>
Cc: Mary Ross <mross@loupbendpremix.com>, Folake Li <fli@loupbendpremix.com>, Sanjay Luna <sluna@loupbendpremix.com>
Date: Fri, 10 Apr 2026 16:47:00 -0500
Subject: RE: Filewright training week - what the plant can spare

Jesse,

Here is what I can live with for the week of the 20th.

- On A and B shift I can let two people go from the mill at one time. The lead counts as one of the two.
- C shift has no slack at all. Nobody leaves the floor between 22:00 and 06:00. They can stay after, 06:00 to 06:45, as paid overtime. I have 4 hours of overtime in total for this training, all shifts together. Please do not plan to bring A or B people in early or keep them late.
- Receiving and the maintenance technicians: one at a time from each group on each shift.
- Wednesday the 22nd is the big MF-1042 run. Nobody from any shift, or from the lab, attends anything between 06:00 and 22:00 that day.
- All training happens in the training room. My people do not have Filewright on phones.

What I need out of it: an operator walks up to the kiosk with a batch ticket in his hand and has the right formula on paper inside a minute. They know the product by name and the ticket has the number on it. If they come away with nothing else I am happy.

Jacob asked me for one thing on the card. After a toolbox talk he would like to badge in once and tap Acknowledge for the whole crew, since everyone heard it. It would save a lot of standing in line. Please put that on there if you can.

Also, can we keep the card to what they do at the kiosk? The old vendor sheet had 40 things on it and nobody read it.

Omar Patterson
Plant Manager, Loup Bend Premix Co.


From: Folake Li
Sent: Friday, April 10, 2026 2:15 PM
To: Jesse Estrada; Omar Patterson
Cc: Mary Ross; Sanjay Luna
Subject: RE: Filewright training week - what the plant can spare

Jesse,

The training room has six PCs plus yours. It is yours all week from 06:00 to 22:00, except Tuesday the 21st from 13:00 to 17:00, when I have new-hire orientation in there.

The staff list is attached to the file you have. Please check the planned absences. The order desk must have at least one clerk on the phones at all times from 08:00 to 17:00.

I will send the user guide and the card to our translator on Monday the 20th. Nine of our mill and warehouse people read Spanish more easily than English. She works straight into the files I give her and charges by the word. The screens themselves stay in English.

Folake Li
HR and Training Coordinator


From: Sanjay Luna
Sent: Friday, April 10, 2026 1:30 PM
To: Jesse Estrada
Cc: Mary Ross; Omar Patterson; Folake Li
Subject: Filewright training week - what the plant can spare

Jesse,

I put the configuration export, the support log and six screen captures in your folder. The training environment is described on the last tabs of the export. I tested the logins yesterday and they all work.

Settings changes in production need a change request from Mary, and then I can usually make them the same day. I am at ext. 214, Monday to Friday 08:00 to 17:00. For anything about documents or records, people should call you at ext. 206.

Sanjay Luna
IT and Systems Coordinator
```

## SOP-QA-002\_Document\_Control\_v3.docx

[Open the file](inputs/SOP-QA-002_Document_Control_v3.docx) · Word document, 39 KB

#### 1. Purpose

This procedure sets out how controlled documents and production records are approved, issued, used and corrected at Loup Bend Premix Co. Filewright is the official library from 2 March 2026.

#### 2. Scope

It applies to procedures (SOP), master formulas (MF), forms (FRM), ingredient specifications (SPEC), labels (LBL), job aids (JA), batch production records and Veterinary Feed Directives (VFD). Equipment manuals are not controlled documents.

#### 3. Responsibilities

| Role                               | Duty                                                                                                                                             |
|------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| Authors                            | Write and revise documents. Name the people who must read each new version.                                                                      |
| Technical reviewers                | Confirm that the content is correct and can be carried out.                                                                                      |
| Director of Quality and Compliance | Gives final approval.                                                                                                                            |
| Document Control                   | Issues numbers, maintains the library, processes corrections, issues posted copies.                                                              |
| Shift leads                        | Confirm that their crew works from the Effective version. File batch production records at the desktop PC in the shift office before they leave. |
| Order desk                         | Files each VFD on the day it arrives.                                                                                                            |
| QA technicians                     | File batch production records for reworked batches. Issue copies during a system outage.                                                         |
| All employees                      | Use Effective documents only. Complete reading tasks on time.                                                                                    |

#### 4. Numbers and versions

4.1 Document Control issues every number. Numbers are never reused.

4.2 The number does not change when a document is revised. The version does.

4.3 The first approved version is 1. Drafts carry a decimal.

#### 5. Approval and effective date

5.1 Procedures, forms, labels and specifications need a technical signature and the final signature. Master formulas need the signature of a second person qualified in formulation and the final signature.

5.2 Authors do not approve their own work.

5.3 The effective date leaves at least three calendar days for reading. Where feed safety requires it, the Director may ask Document Control for an earlier date.

#### 6. Using documents in production

6.1 A batch is started only from the Effective version of its master formula.

6.2 The version that is Effective when the batch starts is the version of record for that batch. A batch in progress is completed on the version it was started with.

6.3 The formula number is printed at the top right of the batch ticket. The batch production record shows the formula number and version.

6.4 The floor binders are withdrawn on Monday 27 April 2026 at 14:00. From then on, Filewright is the only source of master formulas and procedures on the floor.

#### 7. Printed copies

7.1 A printed copy may be used during the shift in which it was printed. It may not be used after the time shown in its stamp.

7.2 Printed copies are put in the gray bin at the end of the shift. They are not kept in lockers, desks or vehicles, and they are not photographed.

7.3 A printed copy on which production entries have been made is part of the batch production record. It goes to the shift lead, not to the gray bin.

#### 8. Reading tasks

8.1 Each named employee reads and acknowledges each new version within seven days.

8.2 Supervisors review the Reading Report every Monday.

#### 9. Records

9.1 Batch production records are kept for three years from the date made. VFDs are kept for two years from the date issued.

9.2 A filed record is not deleted or replaced. Mistakes are corrected with Request Correction.

9.3 Paper batch production records are sent to the QA laboratory after scanning. The laboratory holds them until Document Control confirms that the scan is complete.

#### 10. Job aids

10.1 A job aid is a short instruction kept at the place of work. It is approved in the same way as a procedure.

10.2 Document Control issues the posted copies and keeps a list of where each one hangs. When a job aid is revised, every posted copy is exchanged on the effective date.

#### 11. System outage

11.1 If a kiosk is down, use the next kiosk.

11.2 If Filewright is down, call the QA laboratory, ext. 231. Between 22:00 and 06:00 call the on-call technician at 308-555-0142. QA issues a signed copy from the outage set. No other copy may be used.

#### 12. Revision history

| Version | Date       | Change                                                              |
|---------|------------|---------------------------------------------------------------------|
| 1       | 06/11/2019 | First issue                                                         |
| 2       | 01/18/2023 | Binder locations updated                                            |
| 3       | 03/02/2026 | Rewritten for Filewright. Printed copies, job aids and outage added |

## Screen\_1\_kiosk\_home.png

[Open the file](inputs/Screen_1_kiosk_home.png) · picture, 75 KB

Picture, 1280 x 1024 pixels (75 KB).

## Screen\_2\_kiosk\_formula\_and\_print.png

[Open the file](inputs/Screen_2_kiosk_formula_and_print.png) · picture, 119 KB

Picture, 1280 x 1024 pixels (119 KB).

## Screen\_3\_kiosk\_my\_reading.png

[Open the file](inputs/Screen_3_kiosk_my_reading.png) · picture, 146 KB

Picture, 1280 x 1024 pixels (146 KB).

## Screen\_4\_desktop\_draft\_checked\_out.png

[Open the file](inputs/Screen_4_desktop_draft_checked_out.png) · picture, 97 KB

Picture, 1440 x 860 pixels (97 KB).

## Screen\_5\_desktop\_submit\_for\_approval.png

[Open the file](inputs/Screen_5_desktop_submit_for_approval.png) · picture, 83 KB

Picture, 1440 x 860 pixels (83 KB).

## Screen\_6\_desktop\_file\_a\_record.png

[Open the file](inputs/Screen_6_desktop_file_a_record.png) · picture, 105 KB

Picture, 1440 x 860 pixels (105 KB).

## Staff\_roster\_April\_2026.xlsx

[Open the file](inputs/Staff_roster_April_2026.xlsx) · Excel workbook, 7 KB

**Sheet: Staff**

| Loup Bend Premix Co. - staff list for training planning |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| HR extract 04/10/2026. Names shown for managers and leads who agreed to be listed. Badge number = employee number. |   |   |   |   |   |   |
| Emp. no. | Name | Position | Shift | Hours | Work area | Planned absence 20-24 Apr |
| 101 | Mary Ross | Director of Quality and Compliance | Days | Mon-Fri 08:00-17:00 | Office |   |
| 102 | Omar Patterson | Plant Manager | Days | Mon-Fri 07:00-16:00 | Office |   |
| 103 | Danielle Medina | Nutritionist | Days | Mon-Fri 08:00-17:00 | Office | Leave Wed 22 - Fri 24 Apr |
| 104 | Sanjay Luna | IT and Systems Coordinator | Days | Mon-Fri 08:00-17:00 | Office |   |
| 105 | Folake Li | HR and Training Coordinator | Days | Mon-Fri 08:00-17:00 | Office |   |
| 106 | Jesse Estrada | Document Management Specialist | Days | Mon-Fri, hours flex with sessions | Office |   |
| 107 | Jessica Lindqvist | QA Laboratory Supervisor | Days | Mon-Fri 07:00-16:00 | Lab |   |
| 108 | Steven Mitchell | Maintenance Lead | Days | Mon-Fri 07:00-15:30 | Shop |   |
| 109 | (name withheld) | Shift Lead | A | Mon-Fri 06:00-14:00 | Mill |   |
| 110 | Jacob Ortega | Shift Lead | B | Mon-Fri 14:00-22:00 | Mill |   |
| 111 | (name withheld) | Shift Lead | C | Sun-Thu nights 22:00-06:00 | Mill |   |
| 112 | (name withheld) | Mill Operator | A | Mon-Fri 06:00-14:00 | Mill |   |
| 113 | (name withheld) | Mill Operator | A | Mon-Fri 06:00-14:00 | Mill |   |
| 114 | (name withheld) | Mill Operator | A | Mon-Fri 06:00-14:00 | Mill | Vacation Mon 20 - Wed 22 Apr |
| 115 | (name withheld) | Mill Operator | A | Mon-Fri 06:00-14:00 | Mill |   |
| 116 | (name withheld) | Mill Operator | A | Mon-Fri 06:00-14:00 | Mill |   |
| 117 | (name withheld) | Mill Operator | B | Mon-Fri 14:00-22:00 | Mill |   |
| 118 | (name withheld) | Mill Operator | B | Mon-Fri 14:00-22:00 | Mill |   |
| 119 | (name withheld) | Mill Operator | B | Mon-Fri 14:00-22:00 | Mill | Off Thu 23 and Fri 24 Apr |
| 120 | (name withheld) | Mill Operator | B | Mon-Fri 14:00-22:00 | Mill |   |
| 121 | (name withheld) | Mill Operator | B | Mon-Fri 14:00-22:00 | Mill |   |
| 122 | (name withheld) | Mill Operator | C | Sun-Thu nights 22:00-06:00 | Mill |   |
| 123 | (name withheld) | Mill Operator | C | Sun-Thu nights 22:00-06:00 | Mill |   |
| 124 | (name withheld) | Mill Operator | C | Sun-Thu nights 22:00-06:00 | Mill |   |
| 125 | (name withheld) | Mill Operator | C | Sun-Thu nights 22:00-06:00 | Mill | Off the Mon 20 and Tue 21 Apr nights; back for the Wed 22 Apr night |
| 126 | (name withheld) | Receiving and Warehouse | A | Mon-Fri 06:00-14:00 | Warehouse |   |
| 127 | (name withheld) | Receiving and Warehouse | A | Mon-Fri 06:00-14:00 | Warehouse |   |
| 128 | (name withheld) | Receiving and Warehouse | B | Mon-Fri 14:00-22:00 | Warehouse |   |
| 129 | (name withheld) | Receiving and Warehouse | B | Mon-Fri 14:00-22:00 | Warehouse |   |
| 130 | (name withheld) | Maintenance Technician | Days | Mon-Fri 07:00-15:30 | Shop |   |
| 131 | (name withheld) | Maintenance Technician | Days | Mon-Fri 07:00-15:30 | Shop |   |
| 132 | (name withheld) | Senior QA Technician | Days | Mon-Fri 06:00-14:00 | Lab |   |
| 133 | (name withheld) | QA Technician | Days | Mon-Fri 06:00-14:00 | Lab |   |
| 134 | (name withheld) | QA Technician | Evenings | Mon-Fri 14:00-22:00 | Lab |   |
| 135 | (name withheld) | Order Desk Clerk | Days | Mon-Fri 08:00-17:00 | Office |   |
| 136 | (name withheld) | Order Desk Clerk | Days | Mon-Fri 08:00-17:00 | Office |   |
| 137 | (name withheld) | Order Desk Clerk | Days | Mon-Fri 08:00-17:00 | Office |   |
| 138 | (name withheld) | Production Scheduler | Days | Mon-Fri 07:00-16:00 | Office |   |
