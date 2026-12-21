# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Fileward\_8.3\_Cabinet\_Configuration\_excerpt.pdf

[Open the file](inputs/Fileward_8.3_Cabinet_Configuration_excerpt.pdf) · PDF, 19 KB

```
--- page 1 of 8 ---
FW-83-CFG rev 4  |  Fileward Content Services 8.3  |  Cabinet Configuration Guide, excerpt
1
Fileward Content Services 8.3
Cabinet Configuration Guide
Excerpt: Chapters 4 to 7 and Appendix C
Document FW-83-CFG, revision 4, October 2025
Standard edition
Chapter
Title
4
Cabinets, limits and settings
5
Security classes, access profiles and members
6
Document types, titles and index forms
7
Workflow
C
Import workbook reference

--- page 2 of 8 ---
FW-83-CFG rev 4  |  Fileward Content Services 8.3  |  Cabinet Configuration Guide, excerpt
2
4 Cabinets, limits and settings
A cabinet is the unit of configuration. It holds document types, the security classes those types belong to, the access
profiles that grant rights on the classes, the index forms used at capture and search, and any workflows that start on
documents in the cabinet. Nothing in one cabinet affects another.
4.1 Edition limits
The Standard edition enforces these limits for each cabinet. The loader stops if any of them is exceeded.
Item
Limit
Notes
Security classes
12
Includes the reserved class UNCLASSIFIED, which cannot be renamed or
removed
Access profiles
20
Access profiles per account
3
Counted after groups are expanded and Exclude rows are applied (5.5)
Clauses in a profile filter
3
Joined with AND. OR is not supported
Index forms
6
Fields per index form
10
HRIS-fed fields count
Workflow steps
14
END steps are not counted
Exits per TASK step
4
4.2 Cabinet settings
Setting
Default
Effect
HonorClassSecurityForAdmins
No
No: accounts in the Administrator role can browse, view and
print every document in the cabinet. Yes: administrators
configure the cabinet but open only what their access profiles
allow
UntypedCapture
Allow
Allow: pages captured without a document type are stored in
UNCLASSIFIED until someone types them. Block: the
capture screen will not release a batch until every document
has a type
SharingLinks
Allow
Allow: an account with P can create a link that opens the
document for anyone holding the link, for 14 days. Block: no
links
DefaultTitleMask
{DocType} -
{EmployeeName} -
{DocDate}
Used for any document type whose TitleMask is blank (6.2)
AuditLevel
Changes
Changes: adds, edits, deletes. Changes+Views: also every
view and print. Cabinet-wide
4.3 The UNCLASSIFIED class
Any access profile that holds Add on at least one class receives B, V and I on UNCLASSIFIED so that its members
can finish indexing what they captured. An explicit row for UNCLASSIFIED in the Grants sheet replaces this. A row
with the rights NONE withdraws it. Profile filters do not apply inside UNCLASSIFIED because the documents have no
index values yet.

--- page 3 of 8 ---
FW-83-CFG rev 4  |  Fileward Content Services 8.3  |  Cabinet Configuration Guide, excerpt
3
5 Security classes, access profiles and members
5.1 Security classes
Every document type belongs to exactly one security class. Rights are granted on classes. They cannot be granted
on a single document type or a single document.
5.2 Rights
Letter
Right
What it allows
B
Browse
The document appears in search results, folder views and counts. The account sees its title, document
type and all index values. The document does not open
V
View
Open the document. Requires B
P
Print
Print, download, send as attachment. Requires V
A
Add
Capture or file a new document of any type in the class. The person filing chooses the type and
completes the index form on the capture screen. Add does not let the account find or open the document
afterwards, including one it added. Does not require B
I
Index
Correct index values after filing. Requires V
D
Delete
Send to the disposal queue. Requires V
5.3 How rights are worked out
When an account reaches for a document, Fileward looks at every access profile the account holds:
1. If any of the profiles has a Deny row for the document's class, the rights named in that row are refused. A Deny is
absolute. It is tested before filters, so it covers every document in the class whatever the profile's filter says, and no
other profile can restore the right.
2. Otherwise each profile contributes the rights it grants on the class, but only for documents that pass that profile's
own filter. The account's rights are the sum of those contributions.
3. If nothing contributes a right, the account does not have it. A class with no row for a profile gives that profile
nothing.
Add is not filtered.
5.4 Filters
A profile has at most one filter. It applies to every Grant row of the profile except Add. A clause compares an index
field with a constant or with an attribute of the signed-in account.
Account attribute
Holds
@me.EmployeeID
The account's employee number. Blank for shared and service accounts
@me.Site
The site where the account's desk is. One value
@me.SupportSites
The sites the account supports. A list. The value ALL matches every site
Operators are =, <> and IN. IN is for lists. Examples:
Site IN @me.SupportSites
EmployeeID = @me.EmployeeID
Site = 'RAL' AND JobTitle <> 'Driver'
A clause is false when either side is blank, and it is false when the field is not on the document's index form. One
false clause makes the whole filter false, and the document is then not browsable or viewable through that profile.

--- page 4 of 8 ---
FW-83-CFG rev 4  |  Fileward Content Services 8.3  |  Cabinet Configuration Guide, excerpt
4
5.5 Members
A member row names one login or one directory group. Groups are read at every nightly sync, so a person added to
the group tomorrow has the profile the next morning. An Exclude row takes one login out of a profile it would
otherwise receive through a group. Expires is optional and ends the membership at the close of the date given.
Service accounts connect through the Integration role and do not take access profiles. A member row that would put
an account over three profiles stops the load.
5.6 Worked example
Account A holds profile YARD (Grant BV on class GATE, filter Site = 'RAL') and profile OFFICE (Grant BVP on class
GATE, filter Site = 'JAX'). A can print Jackson gate documents, can open but not print Raleigh gate documents, and
does not know that Mendenhall gate documents exist. If a third profile held by A carries Deny V on GATE with the
filter Site = 'MEN', A can open no gate document at any site.

--- page 5 of 8 ---
FW-83-CFG rev 4  |  Fileward Content Services 8.3  |  Cabinet Configuration Guide, excerpt
5
6 Document types, titles and index forms
6.1 Document types
A document type has a code, a name, one security class, one index form and one retention code. Types are chosen
at the capture screen or read from the separator sheet.
6.2 Titles
A document's title is built from its mask when it is filed and again whenever one of the values in it changes. The title
is shown in search results, folder views, task lists and as the subject line of every task notice (7.8). Tokens are
{DocType}, {TypeCode} and any field on the index form. Plain text is allowed.
6.3 Index forms
An index form is the panel of fields shown at capture and in search. Several document types can share one form. All
fields on the form are searchable, and all of them are displayed to any account with B. Each field has a label, an
order, a required flag and optional help text. EmployeeID and Site must be on every form. A required field must be
filled before the document is released from the capture screen.
Scan stations print and read a separator sheet that can carry the document type, the employee number and any one
date field.
6.4 Where field values come from
Source
Behavior
HRIS
Looked up from EmployeeID at capture. With refresh OnCapture the value is written once and stays as it was.
With refresh Nightly the value is updated whenever it changes in the HRIS. If a person has no value yet (a
separation date, for example), the field stays blank under OnCapture and fills in when the HRIS does under
Nightly. When a person separates, the last site and supervisor are kept
Manual
Typed or scanned at capture, or prompted by a workflow task
System
Written by Fileward
6.5 Retention codes
Retention codes are held at tenant level and cannot be changed from a cabinet. Each code names the index field or
fields that start its clock. The clock does not start while a named field is blank. The loader rejects a document type if a
field its retention code needs is not on its index form.

--- page 6 of 8 ---
FW-83-CFG rev 4  |  Fileward Content Services 8.3  |  Cabinet Configuration Guide, excerpt
6
7 Workflow
A workflow starts when a document of a listed type is filed. It carries a case: every document in the cabinet with the
same case field value (for example LeaveCaseNo). The current document is the one most recently received in the
case. A document that a workflow generates does not become the current document.
7.1 Step types
Type
What it does
TASK
Puts the current document in front of a person with instructions and up to four named exits. The person chooses
the exit. A task can prompt for any field in the tenant library. If the field is on the current document's form the
value is written there; if not, it is kept with the case for GENERATE and NOTIFY to use. Letters and forms the
person files from the task screen join the case without becoming the current document
WAIT
Holds the case until a document of a type in WaitFor is filed with the same case number. Exits are always
RECEIVED and TIMEOUT
GENERATE
Fills a template from form fields and task prompts and files it as a new document of the type in GenType, in that
type's own security class
NOTIFY
Sends one message from the Notifications sheet and moves on
END
Closes the case and writes CaseClosedDate on every document in it
7.2 Who gets the task
AssignTo takes one of these:
Value
Meaning
profile:CODE
A shared queue for everyone in the access profile. The first to open it owns it
manager
The person named as manager, in the directory, of the last person who owned the case
field:SupervisorID
The supervisor on the current document's index form
field:EmployeeID
The employee on the current document's index form
starter
The account that filed the starting document
7.3 ClassSecurity
Bypass (default): whoever the step reaches can open the current document for as long as the step is open and for
30 days after, whether or not an access profile would allow it. This applies to assignees, delegates, people the step
escalates to, and recipients of a notification that carries a link.
Enforce: the step gives nobody any right they do not already hold on the document. If the person or queue it reaches
has nobody with V on that document, the step goes to Fallback. For NOTIFY the test is made on the linked
document, and there is no test when Link is None.
7.4 Exclude
None (default), Subject, or Subject+Manager. Subject removes from the step the account whose employee number
is the document's EmployeeID. Subject+Manager also removes the account whose employee number is the
document's SupervisorID. Exclusions follow the step through delegation and escalation. If nobody is left, the step
goes to Fallback.
7.5 Delegation
Open (default): when the owner's out-of-office is on, the task goes to the delegate named in the owner's account.
SameProfile: it goes to the delegate only if the delegate is in the profile the step is assigned to, and otherwise
returns to the queue. Off: it stays with the owner.

--- page 7 of 8 ---
FW-83-CFG rev 4  |  Fileward Content Services 8.3  |  Cabinet Configuration Guide, excerpt
7
7.6 Timers
A TASK or WAIT step can have one timer. TimerDays is a whole number. TimerCalendar is CORP, PLANT or 24X7;
the first two are business calendars kept at tenant level and 24X7 counts every day. The day after the start date is
day 1, and the timer runs out at 11:59 p.m. on the last counted day.
TimerFrom is StepEntry (default) or field:NAME, which reads a date field from the current document. If the count
has already run out when the case enters the step, the timeout happens at once.
OnTimeout on a TASK is escalate:profile:CODE or escalate:manager (default). The task stays open and moves to
the new owner. On a WAIT, OnTimeout is goto:StepID. There is one timeout per step and no separate reminder.
7.7 Fallback
Fallback names the access profile that receives a step nobody else can take. The default is EXCEPTION-Q, the
tenant exception queue. EXCEPTION-Q is worked by administrators and opens the current document for them
regardless of ClassSecurity and HonorClassSecurityForAdmins. A named Fallback profile follows the step's
ClassSecurity setting.
7.8 Messages
Every TASK assignment, delegation and escalation sends a task notice to the new owner's mailbox. The subject line
is the title of the current document and cannot be changed. NOTIFY messages are written in the Notifications sheet.
Subjects and bodies accept the same tokens as titles, read from the current document and the case, plus {GenTitle}
for the last generated document. Attach sends a copy of the document in the message. Link is None, Current or
Generated. Messages leave Fileward as ordinary email.

--- page 8 of 8 ---
FW-83-CFG rev 4  |  Fileward Content Services 8.3  |  Cabinet Configuration Guide, excerpt
8
Appendix C Import workbook reference
The import workbook has ten sheets. Keep the sheet names and header rows. Leave no blank rows between
records. A blank cell in a column with a default takes the default.
Sheet
Columns and allowed values
Settings
Setting, Default, Value. One row for each setting in 4.2
SecurityClasses
ClassCode (capitals, digits and hyphens, 12 characters or fewer), ClassName, Description
DocTypes
TypeCode, DocType, ClassCode, FormCode, RetentionCode, TitleMask. Every type in the inventory once
Profiles
ProfileCode (same rule as ClassCode), ProfileName, Filter, Purpose
Grants
ProfileCode, ClassCode, Effect (Grant or Deny), Rights (letters in the order BVPAID, or NONE). One row
for each profile and class
Members
ProfileCode, MemberType (Login or Group), Member, Action (Include or Exclude), Expires (yyyy-mm-dd or
blank)
FormFields
FormCode, Order, FieldName, Label, Source (HRIS, Manual or System), Refresh (Nightly, OnCapture or
blank), Required (Y or N), HelpText. FieldName must be in the tenant field library
WorkflowSteps
StepID (whole number), StepType, StepName, AssignTo, ClassSecurity, Exclude, Delegation, TimerDays,
TimerCalendar, TimerFrom, OnTimeout, Fallback, WaitForOrGenType (type codes, comma separated),
Prompts (field names), Instructions. The first row is the start. Give the starting document types in its
WaitForOrGenType cell
WorkflowExits
StepID, ExitLabel, NextStep. One row for each exit. GENERATE and NOTIFY have one exit, labeled
NEXT
Notifications
StepID, Recipient (same values as AssignTo), Subject, Body, Attach (Y or N), Link (None, Current or
Generated)
C.1 What the loader checks
The loader reads the whole workbook before it changes anything. It stops at the first of these:
• a code used on one sheet that is not defined on another, or a type, login or group that does not exist
• any limit in 4.1 exceeded
• a document type missing, repeated, or on a form that lacks a field its retention code needs
• EmployeeID or Site missing from a form
• rights out of order, or V without B, or P, I or D without V
• a workflow step that cannot be reached, or an exit that goes nowhere
The loader does not check whether the result is what you wanted.
```

## HR-EMP\_import\_template.xlsx

[Open the file](inputs/HR-EMP_import_template.xlsx) · Excel workbook, 12 KB

**Sheet: Settings**

| Setting | Default | Value |
|---|---|---|
| HonorClassSecurityForAdmins | No |   |
| UntypedCapture | Allow |   |
| SharingLinks | Allow |   |
| DefaultTitleMask | {DocType} - {EmployeeName} - {DocDate} |   |
| AuditLevel | Changes |   |

**Sheet: SecurityClasses**

| ClassCode | ClassName | Description |
|---|---|---|
| UNCLASSIFIED | Unclassified | Reserved by Fileward. Untyped captures. |

**Sheet: DocTypes**

| TypeCode | DocType | ClassCode | FormCode | RetentionCode | TitleMask |
|---|---|---|---|---|---|

**Sheet: Profiles**

| ProfileCode | ProfileName | Filter | Purpose |
|---|---|---|---|

**Sheet: Grants**

| ProfileCode | ClassCode | Effect | Rights |
|---|---|---|---|

**Sheet: Members**

| ProfileCode | MemberType | Member | Action | Expires |
|---|---|---|---|---|

**Sheet: FormFields**

| FormCode | Order | FieldName | Label | Source | Refresh | Required | HelpText |
|---|---|---|---|---|---|---|---|

**Sheet: WorkflowSteps**

| StepID | StepType | StepName | AssignTo | ClassSecurity | Exclude | Delegation | TimerDays | TimerCalendar | TimerFrom | OnTimeout | Fallback | WaitForOrGenType | Prompts | Instructions |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: WorkflowExits**

| StepID | ExitLabel | NextStep |
|---|---|---|

**Sheet: Notifications**

| StepID | Recipient | Subject | Body | Attach | Link |
|---|---|---|---|---|---|

## HR-EMP\_requirements\_sessions\_Feb2026.docx

[Open the file](inputs/HR-EMP_requirements_sessions_Feb2026.docx) · Word document, 39 KB

#### HR-EMP cabinet: what people told us

Notes by C. Edwards, sessions held 02/10 to 02/25/2026. These are what each desk said it does and what it asked for. Nothing here has been agreed to yet.

##### 1. HR Services. Linda OBrien, the leave lead, the senior records specialist. 02/10, Jackson

The records desk pulls jackets for every site all day long. They need the whole jacket, reviews and corrective actions included, and PAFs, because every unemployment response needs the last rate. They add and correct documents and nobody else should delete.

The leave desk is three people: the lead, a specialist in Jackson, and a specialist who sits at Prentiss. Each has regular sites but they cover each other, so all three need all sites. Every certification, release, doctor's statement and accommodation file runs through them. Linda signs denials and steps in when a case is stuck.

Asked for, leave desk: search by last four of the Social and by condition. Their tracking spreadsheet has both columns and it is how they find a case when an employee calls and can't remember a date.

Asked for, Linda: when somebody is out, their tasks should go wherever their out-of-office says, same as email. And nothing should sit. If a specialist hasn't moved a case in time she wants it bumped to that person's manager by the system without anybody asking.

Asked for, Linda: let the window clerks at the plants at least see that a leave packet is in the system, even if they can't open it. Employees come to the window and ask, and today the clerk phones Jackson.

Scanning. The Friday pouch goes away. The windows at Mendenhall and Raleigh will scan the day paper comes in. Prentiss will scan Tuesdays and Fridays until the backlog is gone. Fleet scans when the driver room gets to it, call it once a week. All of the windows already date-stamp what they take in and that stays.

##### 2. Larry Marshall, VP Human Resources. 02/11, Jackson, 20 minutes

Asked for: one login that pulls anything on anybody. "It's HR's cabinet. If I'm deciding whether to let a director go I want the whole picture in front of me." Same for Linda.

On background checks, the plants get the clear / not clear slip and that's all they get. The report stays with the screening desk. He was firm about this; there was an incident at Prentiss in 2023.

Wants plant HR to have everything they need for their own people and nothing for anyone else's. If somebody transfers from Mendenhall to Prentiss, the jacket should be Prentiss's the next day.

##### 3. Gregory Mendoza and Amber Carr. 02/12, Jackson

Safety side. Plant safety managers work their own plant. Gregory and the industrial hygienist work all sites. They write up incidents and investigations, file sampling results and keep the logs. An injury counts against the plant where it happened. If the person later transfers, the report has to stay with that plant or the logs stop matching.

Asked for, Gregory: the safety managers should have the doctor's notes, the comp bills and any leave certification on an injured employee along with the incident report. "Half the time it's the same injury." He also wants them to see current work restrictions. He would like the same for himself and for the Raleigh coordinator at Raleigh.

Nurse side. Amber's nurses and the claims coordinator float, so all of them need charts for all sites. They use the incident reports and sampling results for surveillance. They write the work restriction notices. They have no reason to be in jackets or corrective actions and don't want to be.

The contract LPN at Prentiss stays through the end of May.

##### 4. Kenneth Silva, Fleet Compliance, with the fleet safety coordinator. 02/17, by phone from Magee

148 CDL drivers. Each one has a single folder, left side and right side. The coordinator keeps the folder current. The driver recruiter sends the inquiries to prior employers and covers for Kenneth as DER.

Asked for, Kenneth: keep it one folder. One class for the driver file, open to himself, the coordinator, the recruiter, and the dispatch and terminal supervisors, who need to know at 2 a.m. whether a driver is good to roll.

Fleet only deals with Fleet people. General HR for drivers is handled by the generalist in Jackson who covers Fleet and corporate.

##### 5. Payroll and Benefits. The manager and the senior benefits administrator. 02/18, Jackson

Payroll needs every pay and tax document, all sites. Benefits needs the elections and retirement papers. PAFs and time corrections start at the plants and land in Payroll. Once Payroll has them the plants don't need them back.

Asked for, the manager: one profile for the whole department. Everybody covers for everybody at year-end and she doesn't want to open a ticket each time.

The medical plan is self-funded. The outside administrator pays claims. Second-level appeals and the stop-loss notices come here and are handled by the senior administrator and her backup. The third administrator does retirement and life.

##### 6. Angela Delgado, Internal Audit. 02/19, Jackson

Two audits touch this cabinet: payroll every fall and I-9s twice a year. She and her senior auditor do the fieldwork themselves and sample across all sites.

Asked for: read-only on the whole cabinet. It saves coming back every time the audit plan changes.

##### 7. Mendenhall. Plant manager, plant HR manager, two superintendents, the HR window. 02/20, on site

Plant HR works the jackets, reviews, corrective actions and attendance for its own site, and starts PAFs. At every plant the generalists marked as verifiers do the I-9s, and no one else should be in them. The window takes in everything: applications, doctor's slips, leave forms, time corrections. The clerks open the mail and scan. They don't look things up.

Asked for, plant manager: superintendents need to see why somebody is off and what the doctor said they can't do. Right now they get a copy of the leave designation in the mail slot and read the doctor's slip in the attendance folder. "I can't staff debone off a rumor."

Superintendents also want reviews, corrective actions, attendance and certificates for their own people on screen, so they can quit asking HR for copies.

##### 8. HR Compliance, all three desks. 02/24, Jackson

Three people, one cabinet, two drawers. Screening orders background reports and makes the hire / no hire recommendation. The I-9 desk runs I-9 and E-Verify for the company and needs to see every site. Reporting keeps the self-identification pages and runs the annual workforce numbers.

Asked for: one profile for the three of them, since they are each other's backup.

##### 9. Employee Relations manager. 02/24, Jackson

Case files are Employee Relations and Legal. The investigators need jackets and corrective actions for any site while they work a case. Anything else they request.

##### 10. Raleigh HR and Safety Coordinator. 02/25, by phone

One person does all of it: jackets, reviews, I-9s, incident reports, the log, and the front office scanner. There is no nurse at Raleigh. The Mendenhall day nurse drives over on Thursdays.

Asked for: everything for Raleigh on one login, medical included, because she is the only one there when paper comes in.

##### Loose ends

SUPV_ALL is fed from the HRIS and has everyone with a direct report, 214 people today. The account export only covers HR and the departments next door to it, so most of SUPV_ALL is not on it. We won't be listing supervisors by login.

HR_ALL and the other HR groups are by request and nobody has cleaned them up since 2022.

Albert Ward was in trial and missed his session. He will send something.

## HRP-14\_Employee\_Records.docx

[Open the file](inputs/HRP-14_Employee_Records.docx) · Word document, 37 KB

#### HRP-14 Employee Records

Strong River Foods, Inc. \| Owner: Vice President, Human Resources \| Effective 07/01/2025 \| Replaces HRP-14 dated 03/2019

##### 1. Purpose

This policy says who may see employee records at Strong River Foods, on paper or on screen. It covers all sites and all employees, including employees who have left.

##### 2. General rule

Access follows the job a person does today. Rank, curiosity and convenience are not reasons. A person who changes jobs loses the access that went with the old one.

##### 3. Who may see what

3.1 Personnel jacket (hiring, job and separation papers). HR Services, Talent Acquisition, Employee Relations, Legal and the plant HR office that supports the employee's current site.

3.2 Evaluations, corrective action, attendance and training. HR Services, Employee Relations, Legal, plant HR for the current site, and the employee's current direct supervisor. Not other managers and not other departments.

3.3 Pay, tax and benefit election records. Payroll, Benefits, Compensation, HR Services, and Internal Audit for scheduled audits.

3.4 Form I-9 and its attachments. Designated verifiers for the sites they support, the I-9 program desk, Legal and Internal Audit. The I-9 is not part of the jacket.

3.5 Complaint and investigation files. Employee Relations and Legal.

3.6 Records that the law requires the company to hold in confidence or keep apart from the jacket are opened only by the people who run that program, at any level of the company. This policy does not list those documents one by one.

3.7 A notice written for a supervisor may be given to that supervisor. It says what the supervisor needs to act on and no more.

##### 4. Own records

Nobody opens, indexes or works on their own record in the system. Employees who want to see their file ask the records desk.

##### 5. Shared accounts

Shared and kiosk sign-ins may be used to put documents in. They may not be used to look at them.

##### 6. Exceptions

An exception is written, names the person, the records and the end date, and is signed by the Vice President, Human Resources and by Legal. It may not set aside 3.6.

## HR\_accounts\_export\_2026-03-06.csv

[Open the file](inputs/HR_accounts_export_2026-03-06.csv) · CSV table, 10 KB

| Login | EmployeeID | DeptHead | Title | Department | Site | SupportSites | ManagerLogin | DirectoryGroups | Status | Duties |
|---|---|---|---|---|---|---|---|---|---|---|
| hrscan-flt |   |   | Shared scan station | Fleet and Live Haul | FLT | FLT | srf10302 | HR\_SCAN;FLEET\_ALL | Active - shared | Driver room scanner |
| hrscan-jax |   |   | Shared scan station | HR Services | JAX | JAX | srf10164 | HR\_SCAN | Active - shared | Records desk scanner |
| hrscan-men |   |   | Shared scan station | Plant HR | MEN | MEN | srf10347 | HR\_SCAN;HR\_PLANT\_MEN | Active - shared | HR window scanner |
| hrscan-pre |   |   | Shared scan station | Plant HR | PRE | PRE | srf10421 | HR\_SCAN;HR\_PLANT\_PRE | Active - shared | HR window scanner |
| hrscan-ral |   |   | Shared scan station | Plant HR | RAL | RAL | srf10668 | HR\_SCAN;HR\_PLANT\_RAL | Active - shared | Front office scanner |
| srf10011 | 100118 | Larry Marshall | Vice President, Human Resources | Human Resources | JAX | ALL | srf10001 | HR\_ALL;HR\_EXEC;SUPV\_ALL | Active | Final say on salaried hiring, discipline and terminations |
| srf10036 | 100361 |   | Plant Manager | Operations | MEN | MEN | srf10004 | SUPV\_ALL | Active | Mendenhall processing complex |
| srf10058 | 100582 | Albert Ward | Associate General Counsel, Employment | Legal | JAX | ALL | srf10008 | LEGAL;SUPV\_ALL | Active | Employment matters, agency charges |
| srf10075 | 100750 | Gregory Mendoza | Director, Safety and Health | Safety and Health | JAX | ALL | srf10004 | EHS\_ALL;SUPV\_ALL | Active | Safety program, OSHA logs, all sites |
| srf10081 | 100819 |   | Plant Manager | Operations | PRE | PRE | srf10004 | SUPV\_ALL | Active | Prentiss further processing |
| srf10097 | 100970 |   | Hatchery and Feed Mill Manager | Operations | RAL | RAL | srf10004 | SUPV\_ALL | Active | Raleigh |
| srf10129 | 101292 | Carol Edwards | Director, Information Governance | Information Technology | JAX | ALL | srf10009 | ECM\_OWNERS;SUPV\_ALL | Active | Records program, Fileward owner |
| srf10164 | 101640 | Linda OBrien | Manager, HR Services | HR Services | JAX | ALL | srf10011 | HR\_ALL;HR\_SERVICES;SUPV\_ALL | Active | Runs the records desk and the leave desk. Signs leave denials |
| srf10190 | 101905 | Angela Delgado | Director, Internal Audit | Internal Audit | JAX | ALL | srf10006 | AUDIT;SUPV\_ALL | Active | Annual payroll audit, semiannual I-9 audit |
| srf10233 | 102336 |   | Payroll and Benefits Manager | Payroll and Benefits | JAX | ALL | srf10006 | PAYBEN;SUPV\_ALL | Active | Payroll operations. Benefits reports to this desk for budget only |
| srf10240 | 102406 | Amber Carr | Manager, Occupational Health (RN, COHN-S) | Occupational Health | JAX | ALL | srf10075 | EHS\_ALL;EHS\_NURSE;SUPV\_ALL | Active | Nurse stations, medical surveillance, comp claims |
| srf10302 | 103023 | Kenneth Silva | Fleet Compliance Manager | Fleet and Live Haul | FLT | FLT | srf10004 | FLEET\_ALL;SUPV\_ALL | Active | Driver qualification program. Designated employer representative (DER) |
| srf10347 | 103478 |   | Plant HR Manager | Plant HR | MEN | MEN | srf10011 | HR\_ALL;HR\_PLANT\_MEN;SUPV\_ALL | Active | Mendenhall HR; hourly terminations. Backup I-9 verifier |
| srf10388 | 103882 |   | HR Records Specialist, Senior | HR Services | JAX | ALL | srf10164 | HR\_ALL;HR\_SERVICES | Active | Personnel jackets, all sites |
| srf10421 | 104215 |   | Plant HR Manager | Plant HR | PRE | PRE | srf10011 | HR\_ALL;HR\_PLANT\_PRE;SUPV\_ALL | Active | Prentiss HR; hourly terminations |
| srf10455 | 104558 |   | Employee Relations Manager | Employee Relations | JAX | ALL | srf10011 | HR\_ALL;HR\_ER;SUPV\_ALL | Active | Complaints and investigations, all sites |
| srf10482 | 104820 |   | Superintendent, First Processing | Operations | MEN | MEN | srf10036 | SUPV\_ALL | Active | Kill and evisceration |
| srf10517 | 105176 |   | Plant Safety Manager | Safety and Health | MEN | MEN | srf10075 | EHS\_ALL;SUPV\_ALL | Active | Mendenhall; keeps the plant log |
| srf10559 | 105591 |   | Superintendent, Debone | Operations | MEN | MEN | srf10036 | SUPV\_ALL | Active | Debone and packout |
| srf10590 | 105903 |   | Leave and Accommodation Lead | HR Services | JAX | ALL | srf10164 | HR\_ALL;HR\_LEAVE;SUPV\_ALL | Active | Leave and accommodation cases, MEN and JAX; assigns the rest |
| srf10629 | 106297 |   | Benefits Administrator, Senior | Payroll and Benefits | JAX | ALL | srf10233 | PAYBEN | Active | Medical plan administrator of record; appeals and stop-loss. Also elections |
| srf10668 | 106683 |   | HR and Safety Coordinator | Plant HR | RAL | RAL | srf10097 | HR\_ALL;HR\_PLANT\_RAL;EHS\_ALL;SUPV\_ALL | Active | All Raleigh HR, I-9 verifier, keeps the Raleigh OSHA log, supervises one yard clerk |
| srf10702 | 107026 |   | Talent Acquisition Manager | Talent Acquisition | JAX | ALL | srf10011 | HR\_ALL;HR\_TALENT;SUPV\_ALL | Active | Salaried and hourly recruiting |
| srf10761 | 107613 |   | Occupational Health Nurse (RN) | Occupational Health | MEN | MEN;RAL | srf10240 | EHS\_ALL;EHS\_NURSE | Active | Days |
| srf10816 | 108168 |   | Terminal Supervisor | Fleet and Live Haul | FLT | FLT | srf10302 | FLEET\_ALL;SUPV\_ALL | Active | Live haul crews |
| srf10844 | 108440 |   | Payroll Specialist, Senior | Payroll and Benefits | JAX | ALL | srf10233 | PAYBEN | Active | Processing plants, weekly payroll |
| srf10877 | 108770 |   | Production Scheduler | Operations | MEN | MEN | srf10036 | HR\_ALL;HR\_PLANT\_MEN | Active | Line scheduling since 01/12/2026. Was HR Generalist, Mendenhall |
| srf10885 | 108856 |   | HR Generalist | Plant HR | MEN | MEN | srf10347 | HR\_ALL;HR\_PLANT\_MEN | Active | First shift. I-9 verifier |
| srf10933 | 109330 |   | Plant Safety Manager | Safety and Health | PRE | PRE | srf10075 | EHS\_ALL;SUPV\_ALL | Active | Prentiss; keeps the plant log |
| srf10978 | 109789 |   | Dispatch Supervisor | Fleet and Live Haul | FLT | FLT | srf10302 | FLEET\_ALL;SUPV\_ALL | Active | Night dispatch |
| srf11008 | 110087 | Keoni Pruitt | Document Management Specialist, Senior | Information Technology | JAX | ALL | srf10129 | ECM\_ADMINS | Active | Fileward administrator |
| srf11019 | 110194 |   | Industrial Hygienist | Safety and Health | JAX | ALL | srf10075 | EHS\_ALL | Active | Exposure sampling, ammonia and PAA, all sites |
| srf11054 | 110541 |   | HR Compliance Specialist | HR Compliance | JAX | ALL | srf10011 | HR\_ALL;HR\_COMPLIANCE | Active | Orders background reports, reads them against the hiring guideline, recommends hire or no hire |
| srf11093 | 110930 |   | HR Generalist | Plant HR | PRE | PRE | srf10421 | HR\_ALL;HR\_PLANT\_PRE | Active | I-9 verifier, onboarding |
| srf11126 | 111264 |   | HR Compliance Specialist | HR Compliance | JAX | ALL | srf10011 | HR\_ALL;HR\_COMPLIANCE | Active | I-9 and E-Verify program, all sites; reverification calendar |
| srf11157 | 111579 |   | Workers' Compensation Claims Coordinator | Occupational Health | JAX | ALL | srf10240 | EHS\_ALL;EHS\_NURSE | Active | Comp claims, all sites; first reports, provider bills |
| srf11207 | 112071 |   | HR Records Specialist | HR Services | JAX | ALL | srf10164 | HR\_ALL;HR\_SERVICES | Active | Personnel jackets, all sites; file requests |
| srf11245 | 112450 |   | Occupational Health Nurse (RN) | Occupational Health | PRE | PRE;FLT | srf10240 | EHS\_ALL;EHS\_NURSE | Active | Days |
| srf11277 | 112774 |   | Benefits Administrator | Payroll and Benefits | JAX | ALL | srf10233 | PAYBEN | Active | Elections and enrollment; backup on medical plan appeals |
| srf11301 | 113019 |   | HR Generalist | Plant HR | JAX | FLT;JAX | srf10011 | HR\_ALL;HR\_PLANT\_FLT | Active | HR for fleet and corporate office; I-9 verifier. Desk is in Jackson |
| srf11342 | 113425 |   | Employee Relations Investigator | Employee Relations | JAX | ALL | srf10455 | HR\_ALL;HR\_ER | Active | Investigations |
| srf11376 | 113760 |   | Fleet Safety Coordinator | Fleet and Live Haul | FLT | FLT | srf10302 | FLEET\_ALL | Active | Driver files, MVR pulls, card and license renewals |
| srf11405 | 114057 |   | Payroll Specialist | Payroll and Benefits | JAX | ALL | srf10233 | PAYBEN | Active | Garnishments, tax forms |
| srf11460 | 114604 |   | Senior Internal Auditor | Internal Audit | JAX | ALL | srf10190 | AUDIT | Active | Payroll and I-9 audit fieldwork |
| srf11488 | 114881 |   | HR Compliance Analyst | HR Compliance | JAX | ALL | srf10011 | HR\_ALL;HR\_COMPLIANCE | Active | Self-identification data and annual workforce reports. No part in hiring |
| srf11512 | 115122 |   | HR Generalist | Plant HR | MEN | MEN | srf10347 | HR\_ALL;HR\_PLANT\_MEN | Active | Second shift. I-9 verifier |
| srf11560 | 115600 |   | Compensation Analyst | Payroll and Benefits | JAX | ALL | srf10233 | HR\_ALL;PAYBEN | Active | Pay grades, PAF review |
| srf11591 | 115914 |   | Paralegal | Legal | JAX | ALL | srf10058 | LEGAL | Active | Charge responses, holds |
| srf11633 | 116336 |   | Leave and Accommodation Specialist | HR Services | JAX | MEN;RAL | srf10590 | HR\_ALL;HR\_LEAVE | Active | Leave and accommodation cases, MEN second shift and RAL |
| srf11688 | 116889 |   | Occupational Health Nurse (LPN) | Occupational Health | MEN | MEN | srf10240 | EHS\_ALL;EHS\_NURSE | Active | Nights |
| srf11719 | 117194 |   | Payroll Specialist | Payroll and Benefits | JAX | ALL | srf10233 | PAYBEN | Disabled 2026-01-16 |   |
| srf11739 | 117396 |   | HR Clerk | Plant HR | MEN | MEN | srf10347 | HR\_ALL;HR\_PLANT\_MEN | Active | HR window, mail, scanning |
| srf11790 | 117905 |   | Leave and Accommodation Specialist | HR Services | PRE | PRE;FLT | srf10421 | HR\_ALL;HR\_LEAVE;HR\_PLANT\_PRE | Active | Leave and accommodation cases, PRE and FLT. Sits at Prentiss; plant HR Manager signs timecard |
| srf11822 | 118225 |   | HR Generalist | Plant HR | PRE | PRE | srf10421 | HR\_ALL;HR\_PLANT\_PRE | Active | Attendance, corrective action |

… (15 more rows in the original file)

## HR\_document\_inventory.xlsx

[Open the file](inputs/HR_document_inventory.xlsx) · Excel workbook, 14 KB

**Sheet: Inventory**

| HR document inventory for Fileward cabinet HR-EMP |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Walked 01/26 to 02/06/2026 with each desk. Counts are new documents in calendar 2025, rounded by the desks. Back-file not counted. Sorted by where we found it. |   |   |   |   |   |   |   |
| Type code | Document | What it is | Who files it | Where it lives now | Format | New docs, 2025 | Retention code |
| EM-01 | Employment application | Hourly and salaried application, signed | Talent Acquisition / plant HR | Personnel jacket, section 1 | Paper + PDF | 2140 | R-PERS7 |
| EM-02 | Offer letter | Position, start date, site. No pay rate since 2019; rate is on the PAF | Talent Acquisition | Personnel jacket, section 1 | PDF | 1610 | R-PERS7 |
| EM-03 | Handbook acknowledgment | Signature page, current edition | Plant HR | Personnel jacket, section 1 | Paper | 1720 | R-PERS7 |
| EM-04 | Job description acknowledgment | Signed copy with essential functions listed | Plant HR | Personnel jacket, section 1 | Paper | 1690 | R-PERS7 |
| EM-05 | Transfer / shift change letter | Site, shift or department move | Plant HR | Personnel jacket, section 2 | PDF | 905 | R-PERS7 |
| EM-06 | Resignation letter | Includes text and email printouts | Plant HR | Personnel jacket, section 2 | Mixed | 870 | R-PERS7 |
| EM-07 | Separation notice | Last day worked, reason code, equipment return | Plant HR | Personnel jacket, section 2 | Paper | 1385 | R-PERS7 |
| EM-08 | Exit interview form | Two pages, optional comments | Plant HR | Personnel jacket, section 2 | Paper | 410 | R-PERS7 |
| EM-09 | Screening result slip | One line: clear / not clear, date, initials | Screening desk | Personnel jacket, section 1 | Paper | 1655 | R-PERS7 |
| EM-10 | Tuition assistance agreement | Repayment terms | HR Services | Personnel jacket, section 2 | PDF | 38 | R-PERS7 |
| EM-11 | Equipment and locker receipt | Boots, knives, gloves, locker number | Plant HR | Personnel jacket, section 2 | Paper | 1890 | R-PERS7 |
| PF-01 | Performance evaluation | Annual for salaried, 90-day for hourly | Supervisor via plant HR | Personnel jacket, section 3 | PDF | 1940 | R-PERF4 |
| PF-02 | Performance improvement plan | 30/60/90 plan with sign-offs | Supervisor via plant HR | Personnel jacket, section 3 | PDF | 64 | R-PERF4 |
| PF-03 | Corrective action form | Verbal, written, final, suspension | Supervisor via plant HR | Personnel jacket, section 3 | Paper | 2310 | R-PERF4 |
| PF-04 | Attendance point notice | Points and running total. System-printed, no reason for absence shown | Plant HR | Attendance folder | Paper | 5120 | R-PERF4 |
| PF-05 | Commendation / safety recognition | Letters and certificates | Supervisor via plant HR | Personnel jacket, section 3 | Mixed | 290 | R-PERF4 |
| TR-01 | Job-skill and equipment certificate | Forklift, pallet jack, deboning line, ammonia awareness | Plant training | Training binder | Paper | 3350 | R-PERF4 |
| TR-02 | Food safety / GMP training sign-off | Annual, by person | Plant training | Training binder | Paper | 2980 | R-PERF4 |
| AT-01 | Doctor's excuse slip | Handed in at the HR window after an absence. Clinic letterhead, usually says what the visit was for | Plant HR window | Attendance folder | Paper | 3870 | R-LEAVE4 |
| AT-02 | Work restriction notice | Our form. Lifting, standing, cold-room and line limits with start and end dates. No clinic information | Occupational Health / leave desk | Attendance folder | Paper | 960 | R-PERF4 |
| AT-03 | Leave dates notice | Our form. Expected out and back dates, continuous or intermittent. Nothing else on it | Leave desk | Attendance folder | Paper | 1180 | R-PERF4 |
| LV-01 | Leave of absence request | Employee's form. Dates, own health or family member, free-text reason | Plant HR window / leave desk | Leave desk file room | Paper | 1460 | R-LEAVE4 |
| LV-02 | Certification of health care provider, employee's condition | WH-380-E, completed by provider | Leave desk | Leave desk file room | Paper / fax | 1010 | R-LEAVE4 |
| LV-03 | Certification of health care provider, family member | WH-380-F, completed by provider | Leave desk | Leave desk file room | Paper / fax | 430 | R-LEAVE4 |
| LV-04 | Eligibility and rights notice | WH-381, our copy | Leave desk | Leave desk file room | PDF | 1440 | R-LEAVE4 |
| LV-05 | Designation notice | WH-382, our copy | Leave desk | Leave desk file room | PDF | 1295 | R-LEAVE4 |
| LV-06 | Certification deficiency letter | What is missing or unclear and the date it is due | Leave desk | Leave desk file room | PDF | 210 | R-LEAVE4 |
| LV-07 | Return-to-work / fitness-for-duty release | Provider's release, diagnosis often on it | Leave desk / plant HR window | Leave desk file room | Paper / fax | 890 | R-LEAVE4 |
| LV-08 | Short-term disability physician statement | Attending physician's page of the STD carrier's claim form; our copy comes in with the leave packet | Leave desk | Benefits share, STD | PDF | 345 | R-LEAVE4 |
| AC-01 | Accommodation request | Employee's form or a memo of a conversation | Leave desk | Leave desk file room | Mixed | 175 | R-LEAVE4 |
| AC-02 | Accommodation provider questionnaire | Functional limits and underlying condition | Leave desk | Leave desk file room | Paper / fax | 120 | R-LEAVE4 |
| AC-03 | Accommodation meeting notes and decision | Options discussed, what was agreed | Leave desk | Leave desk file room | PDF | 160 | R-LEAVE4 |
| MD-01 | Post-offer physical | Nurse or clinic exam before first shift | Occupational Health | Nurse station, red folders | Paper | 1530 | R-MED30 |
| MD-02 | Audiogram | Annual hearing test, kill floor, debone and feed mill | Occupational Health | Nurse station, red folders | PDF | 1120 | R-MED30 |
| MD-03 | Nurse station visit note | Complaint, treatment, disposition | Occupational Health | Nurse station, red folders | Paper | 4410 | R-MED30 |
| MD-04 | Hepatitis B / flu vaccination record | Consent or declination | Occupational Health | Nurse station, red folders | Paper | 640 | R-MED30 |
| MD-05 | Workers' comp provider notes and bills | From treating clinic, by claim | Occupational Health (claims coordinator) | WC claim files | Paper / fax | 1975 | R-MED30 |
| MD-06 | Company-policy drug screen result | Post-accident and reasonable-suspicion, plant employees, not DOT | Occupational Health | Nurse station, red folders | PDF | 520 | R-DA5 |
| RS-01 | Respirator questionnaire | Employee's health-history answers, Appendix C form | Occupational Health | Respirator binder, safety office | Paper | 385 | R-MED30 |
| RS-02 | Respirator clearance and fit-test record | Cleared / not cleared, mask make and size, test date | Occupational Health / safety office | Respirator binder, safety office | Paper | 385 | R-EXP30 |
| SF-01 | Injury and illness incident report | OSHA 301 equivalent | Safety office | Safety office, by plant | PDF | 310 | R-OSHA5 |
| SF-02 | Supervisor accident investigation | Cause, witnesses, corrective steps | Safety office | Safety office, by plant | PDF | 305 | R-OSHA5 |
| SF-03 | First report of injury, workers' comp | State filing copy | Occupational Health (claims coordinator) | WC claim files | PDF | 240 | R-OSHA5 |
| SF-04 | Personal exposure sampling result | Ammonia, peracetic acid, noise dosimetry, by person | Safety office | Safety office, IH binder | PDF | 145 | R-EXP30 |
| SF-05 | PPE assessment sign-off | By job, signed by employee | Safety office | Safety office, by plant | Paper | 820 | R-OSHA5 |
| DR-01 | Driver application | Three-year history, separate from EM-01 | Fleet | Driver file, left side | Paper | 96 | R-DQ3 |
| DR-02 | Motor vehicle record | Initial and annual | Fleet | Driver file, left side | PDF | 190 | R-DQ3 |
| DR-03 | Annual review of driving record | Signed review note | Fleet | Driver file, left side | Paper | 148 | R-DQ3 |
| DR-04 | Road test certificate / CDL copy | Either one | Fleet | Driver file, left side | Paper | 71 | R-DQ3 |
| DR-05 | Medical examiner's certificate | MCSA-5876, the card | Fleet | Driver file, left side | Paper | 104 | R-DQ3 |
| DR-06 | Medical examination report | MCSA-5875, the long form. Clinic sends it along with the card about half the time | Fleet | Driver file, left side | Paper | 55 | R-MED30 |
| DR-07 | Previous-employer safety performance response | Reply to our inquiry to prior DOT employers, three years back, accident history and testing questions | Fleet | Driver file, left side | Fax / PDF | 83 | R-DQ3 |
| DR-08 | Entry-level driver training certificate | From training provider | Fleet | Driver file, left side | PDF | 22 | R-DQ3 |
| DA-01 | DOT test result and custody form | Employer copy of CCF, lab or BAT | Fleet | Driver file, right side | PDF | 215 | R-DA5 |
| DA-02 | MRO verification letter | Verified result | Fleet | Driver file, right side | PDF | 190 | R-DA5 |
| DA-03 | Random selection notice | Quarterly draw, by driver | Fleet | Driver file, right side | PDF | 88 | R-DA5 |
| DA-04 | Clearinghouse query and consent | Pre-employment full, annual limited | Fleet | Driver file, right side | PDF | 205 | R-DA5 |

… (30 more rows in the original file)

**Sheet: Retention codes**

| Tenant retention codes in use for HR (read-only, Records schedule rev. 11, effective 10/01/2025) |   |   |   |
|---|---|---|---|
| Code | Index field(s) that start the clock | Period | Series |
| R-PERS7 | SeparationDate | 7 years after separation | Company standard |
| R-PERF4 | SeparationDate | 4 years after separation | Company standard |
| R-PAY4 | SeparationDate | 4 years after separation | Payroll tax, wage and hour |
| R-BEN6 | SeparationDate | 6 years after separation | Plan records |
| R-PLAN6 | CaseClosedDate | 6 years after the case closes | Plan records |
| R-I9 | HireDate, SeparationDate | Later of 3 years after hire and 1 year after separation | Form I-9 |
| R-LEAVE4 | CaseClosedDate | 4 years after the case closes | Leave and accommodation |
| R-MED30 | SeparationDate | 30 years after separation | Employee medical records |
| R-EXP30 | DocDate | 30 years after document date | Employee exposure records |
| R-OSHA5 | EventDate | 5 years after the end of the calendar year of the event | Injury and illness recordkeeping |
| R-DQ3 | SeparationDate | 3 years after separation | Driver qualification |
| R-DA5 | DocDate | 5 years after document date | Alcohol and drug testing |
| R-BG5 | DocDate | 5 years after document date | Background screening |
| R-EEO3 | DocDate | 3 years after document date | Self-identification |
| R-CASE7 | CaseClosedDate | 7 years after the case closes | Employee Relations / Legal |

## LD-07\_leave\_certification\_desk\_procedure.docx

[Open the file](inputs/LD-07_leave_certification_desk_procedure.docx) · Word document, 37 KB

#### LD-07 Leave certification, desk procedure

HR Services, leave desk. Last revised 05/20/2024. How a request for leave under FMLA gets from the plant window to a designation.

| Step | Who              | What happens                                                                                                                                                                                                |
|------|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1    | Window clerk     | Takes the leave request (LV-01) and anything the employee brings with it. Stamps the date. Drops it in the Friday pouch to Jackson.                                                                         |
| 2    | Leave desk       | Opens the pouch Monday. Logs the case on the tracking spreadsheet with name, last four, condition and site. Assigns the next LV number.                                                                     |
| 3    | Leave specialist | Checks 12 months of service and 1,250 hours. Within five working days of logging the case, sends the eligibility and rights notice (LV-04) with the blank certification form.                               |
| 4    | Employee         | Has ten days to get the certification back from the doctor (LV-02, or LV-03 for a family member).                                                                                                           |
| 5    | Leave desk       | If nothing is back by the due date, marks the case Denied, tells plant HR, and the absences are pointed.                                                                                                    |
| 6    | Leave specialist | Reads the certification. If it is incomplete or vague, calls the employee and says what is missing. Employee gets another week. If it can't be read, the specialist or the superintendent calls the clinic. |
| 7    | Leave specialist | When the review is finished, has five working days to send the designation notice (LV-05).                                                                                                                  |
| 8    | Leave desk       | Sends a copy of the designation and the certification to the superintendent through the plant mail so the line can be covered.                                                                              |
| 9    | Leave specialist | If the employee does not qualify (short on service or hours, or leave is used up), sends the letter saying so and closes the case.                                                                          |
| 10   | Linda OBrien     | Signs any denial in steps 5 and 9.                                                                                                                                                                          |

2025 volume: 1,460 requests, 1,440 certifications received (first and corrected), 210 sent back as incomplete, 117 denied. Forms used: WH-380-E, WH-380-F, WH-381, WH-382, current Department of Labor versions.

Baby bonding, adoption and foster placement do not need a medical certification. Go from step 3 to step 7. Second opinions are rare (two in 2025) and the desk handles them with Occupational Health.

## Out\_of\_office\_delegates\_2026-03-06.csv

[Open the file](inputs/Out_of_office_delegates_2026-03-06.csv) · CSV table, 1 KB

| Login | DelegateLogin | OutFrom | OutTo |
|---|---|---|---|
| srf10011 | srf10455 | 2026-03-19 | 2026-03-27 |
| srf10058 | srf11591 |   |   |
| srf10075 | srf10517 |   |   |
| srf10164 | srf10011 | 2026-03-09 | 2026-03-11 |
| srf10190 | srf11460 |   |   |
| srf10233 | srf10844 |   |   |
| srf10240 | srf10075 | 2026-04-13 | 2026-04-17 |
| srf10302 | srf10816 |   |   |
| srf10347 | srf11966 |   |   |
| srf10388 | srf11207 |   |   |
| srf10421 | srf11822 |   |   |
| srf10455 | srf11342 |   |   |
| srf10590 | srf10388 | 2026-04-06 | 2026-04-10 |
| srf10629 | srf12090 |   |   |
| srf10668 | srf10097 |   |   |
| srf10702 | srf12206 |   |   |
| srf10761 | srf11688 |   |   |
| srf11008 | srf12133 |   |   |
| srf11054 | srf11488 |   |   |
| srf11126 | srf11054 | 2026-03-30 | 2026-04-03 |
| srf11157 | srf10240 |   |   |
| srf11245 | srf10933 |   |   |
| srf11488 | srf11054 |   |   |
| srf11633 | srf11918 |   |   |
| srf11790 | srf10421 |   |   |

## RE\_HR\_cabinet\_what\_Legal\_needs.eml

[Open the file](inputs/RE_HR_cabinet_what_Legal_needs.eml) · email, 2 KB

```
From: Albert Ward <award@strongriverfoods.com>
To: Carol Edwards <cedwards@strongriverfoods.com>
Cc: Larry Marshall <lmarshall@strongriverfoods.com>
Date: Thu, 05 Mar 2026 18:47:12 -0600
Subject: RE: HR cabinet, what Legal needs

Carol,

Sorry I missed the session. Verdict came in Tuesday, so I can finally answer this.

For me and the paralegal, standing access to: the personnel jacket, reviews and corrective actions, the investigation and charge files, and I-9s. If an inspection notice shows up, the I-9s go out through my office and the clock on those is short.

I do not want standing access to medical, leave or testing records. When a case needs something from there I'll ask the people who hold it and we'll have a record of what was asked for and why. Same for pay records. Payroll has always turned those around in a day.

The case files have my memos in them. Those stay between Employee Relations and Legal. Larry, you'll keep getting the summary from me or from the ER manager, as now. If the memos spread any further I have to argue about whether they're still privileged, and I'd rather not.

I haven't gone through the inventory type by type and I don't have time to before the load. I'll read whatever note comes with it.

Albert

Albert Ward
Associate General Counsel, Employment
Strong River Foods, Inc. | 1180 East Pascagoula Street, Jackson, MS


-----Original Message-----
From: Carol Edwards
Sent: Thursday, February 26, 2026 9:15 AM
To: Albert Ward
Cc: Larry Marshall
Subject: HR cabinet, what Legal needs

Albert, when you come up for air: what do you and the paralegal need to get at in the new HR cabinet day to day? We had you down for everything as a placeholder. Two or three sentences is fine.

Carol
```

## tenant\_export\_strongriver-test.json

[Open the file](inputs/tenant_export_strongriver-test.json) · JSON data, 6 KB

```
{
  "tenant": "strongriver-test",
  "edition": "Standard",
  "version": "8.3.2",
  "exportedBy": "srf11008",
  "exportedOn": "2026-03-06T16:22:41-06:00",
  "sites": [
    {
      "code": "JAX",
      "name": "Corporate office, Jackson",
      "headcount": 236
    },
    {
      "code": "MEN",
      "name": "Mendenhall processing complex",
      "headcount": 1312
    },
    {
      "code": "PRE",
      "name": "Prentiss further processing",
      "headcount": 874
    },
    {
      "code": "RAL",
      "name": "Raleigh hatchery and feed mill",
      "headcount": 261
    },
    {
      "code": "FLT",
      "name": "Fleet and live haul, Magee",
      "headcount": 207
    }
  ],
  "cabinet": {
    "code": "HR-EMP",
    "status": "empty",
    "settings": {
      "HonorClassSecurityForAdmins": "No",
      "UntypedCapture": "Allow",
      "SharingLinks": "Allow",
      "DefaultTitleMask": "{DocType} - {EmployeeName} - {DocDate}",
      "AuditLevel": "Changes"
    },
    "securityClasses": [
      "UNCLASSIFIED"
    ],
    "accessProfiles": [],
    "indexForms": [],
    "workflows": []
  },
  "calendars": {
    "CORP": {
      "workdays": [
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri"
      ],
      "closed2026": [
        "2026-01-01",
        "2026-01-19",
        "2026-04-03",
        "2026-05-25",
        "2026-07-03",
        "2026-09-07",
        "2026-11-26",
        "2026-11-27",
        "2026-12-24",
        "2026-12-25"
      ]
    },
    "PLANT": {
      "workdays": [
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat"
      ],
      "closed2026": [
        "2026-01-01",
        "2026-07-04",
        "2026-11-26",
        "2026-12-25"
      ]
    }
  },
  "directoryGroups": [
    {
      "name": "SUPV_ALL",
      "members": 214,
      "maintainedBy": "HRIS sync, anyone with a direct report"
    },
    {
      "name": "HR_ALL",
      "members": 32,
      "maintainedBy": "by request"
    },
    {
      "name": "HR_COMPLIANCE",
      "members": 3,
      "maintainedBy": "by request"
    },
    {
      "name": "HR_LEAVE",
      "members": 3,
      "maintainedBy": "by request"
    },
    {
      "name": "HR_SCAN",
      "members": 5,
      "maintainedBy": "by request"
    },
    {
      "name": "PAYBEN",
      "members": 9,
      "maintainedBy": "by request"
    },
    {
      "name": "EHS_ALL",
      "members": 11,
      "maintainedBy": "by request"
    },
    {
      "name": "EHS_NURSE",
      "members": 6,
      "maintainedBy": "by request"
    },
    {
      "name": "FLEET_ALL",
      "members": 6,
      "maintainedBy": "by request"
    },
    {
      "name": "LEGAL",
      "members": 2,
      "maintainedBy": "by request"
    },
    {
      "name": "AUDIT",
      "members": 2,
      "maintainedBy": "by request"
    },
    {
      "name": "ECM_ADMINS",
      "members": 2,
      "maintainedBy": "IT",
      "role": "Administrator"
    }
  ],
  "fieldLibrary": [
    {
      "name": "EmployeeID",
      "source": "HRIS",
      "note": "Employee number"
    },
    {
      "name": "EmployeeName",
      "source": "HRIS",
      "note": "Last, First"
    },
    {
      "name": "Site",
      "source": "HRIS",
      "note": "Current assigned site code"
    },
    {
      "name": "SupervisorID",
      "source": "HRIS",
      "note": "Employee number of current direct supervisor"
    },
    {
      "name": "HireDate",
      "source": "HRIS",
      "note": "Most recent hire date"
    },
    {
      "name": "SeparationDate",
      "source": "HRIS",
      "note": "Last day worked"
    },
    {
      "name": "JobTitle",
      "source": "HRIS",
      "note": ""
    },
    {
      "name": "Shift",
      "source": "HRIS",
      "note": ""
    },
    {
      "name": "PayGrade",
      "source": "HRIS",
      "note": ""
    },
    {
      "name": "BirthDate",
      "source": "HRIS",
      "note": ""
    },
    {
      "name": "SSN",
      "source": "HRIS",
      "note": "Full number"
    },
    {
      "name": "SSNLast4",
      "source": "HRIS",
      "note": "Last four digits"
    },
    {
      "name": "DocDate",
      "source": "Manual",
      "note": "Date on the document"
    },
    {
      "name": "DateReceived",
      "source": "Manual",
      "note": "Date the company got it, from the stamp"
    },
    {
      "name": "NoticeSentDate",
      "source": "Manual",
      "note": "Date our letter went out"
    },
    {
      "name": "EventDate",
      "source": "Manual",
      "note": "Date of injury, exposure or incident"
    },
    {
      "name": "ExpiresOn",
      "source": "Manual",
      "note": "Expiration date shown"
    },
    {
      "name": "LeaveCaseNo",
      "source": "Manual",
      "note": "LV-yyyy-nnnn"
    },
    {
      "name": "CaseNo",
      "source": "Manual",
      "note": "Case, claim, charge or appeal number"
    },
    {
      "name": "Condition",
      "source": "Manual",
      "note": "Free text, 80"
    },
    {
      "name": "LeaveType",
      "source": "Manual",
      "note": "Picklist: Continuous, Intermittent, Reduced schedule"
    },
    {
      "name": "ExpectedOut",
      "source": "Manual",
      "note": "First day out"
    },
    {
      "name": "ExpectedBack",
      "source": "Manual",
      "note": "Expected return"
    },
    {
      "name": "Restrictions",
      "source": "Manual",
      "note": "Free text, 200"
    },
    {
      "name": "Notes",
      "source": "Manual",
      "note": "Free text, 200"
    },
    {
      "name": "CaseClosedDate",
      "source": "System",
      "note": "Written when the case closes; can also be keyed"
    },
    {
      "name": "CapturedOn",
      "source": "System",
      "note": "Scan or upload date"
    },
    {
      "name": "CapturedBy",
      "source": "System",
      "note": "Login"
    }
  ]
}
```
