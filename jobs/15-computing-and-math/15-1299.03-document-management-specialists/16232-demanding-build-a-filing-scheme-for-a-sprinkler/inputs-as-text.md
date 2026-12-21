# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## cabinetline\_setup\_guide.pdf

[Open the file](inputs/cabinetline_setup_guide.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Cabinetline Team – New Account Setup Guide, release 7.3, March 2026
Page 1
Cabinetline Team
New Account Setup Guide
This guide covers what your setup workbook has to contain before we can switch your account on. It
applies to the Team plan (up to 50 users). Return the workbook to your onboarding contact; we load it
as it stands and send back a load report.
1. Groups and document types
Documents are filed under a document type. Document types sit inside groups. There are two levels
and no more. A group is a heading in the type list: nothing can be filed to it, and it carries no fields and
no rights.
A Team account has room for 8 groups and 30 document types. Each file has exactly one document
type. The built-in Inbox, where files wait until somebody gives them a type, does not count toward the
30.
A type can be renamed or moved to another group at any time. Once a file has been stored under a
type, that type keeps its place in the 30 for the life of the account, even if it is emptied or hidden. Types
cannot be split or merged after files are stored; the files must be opened and retyped one at a time.
Each type has a code and a name. Codes are 2 to 8 letters or digits and are permanent. Names are at
most 32 characters: letters, digits, spaces and hyphens. The description (up to 400 characters) appears
on screen when the person filing rests on the name.
In the filing screen, types are listed under their group in the order given in the workbook.
2. Fields
Fields are the details recorded about a file. An account may define 10 fields in all. Any type may use up
to 6 of them, of which no more than 3 may be required. A file cannot leave the Inbox until its required
fields are filled.
The following are kept for every file automatically and do not use up a field: file name, date added,
added by, page count. The date on the document itself is not among them.
Kind
Holds
Notes
Text
Up to 60 characters
Searches match whole words
Date
One date
Can be searched by range, including ranges such as
“next 30 days”
Pick list
One or more values from a fixed list
Up to 20 values. A field has one list, the same on every
type that uses it
Lookup
One row from a list you supply
See section 3
Field values can be changed after filing by anyone with edit rights to the type. Nothing changes a field
by itself.

--- page 2 of 3 ---
Cabinetline Team – New Account Setup Guide, release 7.3, March 2026
Page 2
3. Lookup lists
A lookup list is loaded from a spreadsheet of up to 5,000 rows. The first column is the key (up to 12
characters). The second is the name shown on screen. Up to three further columns can be marked as
also known as; searching on any of them finds the same row.
The key has to be unique. If a key appears more than once the last row loaded replaces the ones
before it. The load report gives the number of rows read; it does not list replacements.
4. Rights
Rights are given by document type. A type is either Open (all users) or Restricted (named users).
Rights cannot be set on a group, a field value, a binder or a single file. Files of a restricted type do not
appear in search results for other users.
5. Binders
A binder is a named set of files of any type, kept in a fixed order. A file can be in any number of binders.
Binders can be opened, printed or sent as one PDF. A binder is not a file: it has no type and no fields,
only a name of up to 80 characters. A user who opens a binder sees only the files in it that he or she
has the right to see.
6. Search
Typed text is read when a file is added and can be searched. Handwriting is not read. A search can
combine any number of types with up to three fields and can be saved and shared. Results can be
sorted on any date field.
Synonyms let people search in their own words. Each synonym is a word or phrase that points to one
target: a document type or one value of a pick list. When a person types a synonym the search goes to
the target and only there. If the same synonym is entered twice, the last one is used. Synonyms are not
case-sensitive. Up to 300 can be loaded.
7. Form rules
If your own printed forms carry a form number in a corner, Cabinetline can read it and set the document
type without anyone choosing. Each rule is one form number and one type. The form number alone is
read, not the revision or the date. Rules run on every file that arrives, whether scanned that day or
brought over in bulk from an earlier system, and the rule's type replaces any other type given to the file.
Rules can be added, changed or switched off at any time; a change affects files that arrive after it.
A form number with no rule is ignored, and the file is treated like any other.
8. Bringing over older files
Older files can be brought over with their index. Use the Label map tab to show which document type
each old label becomes. Where one old label becomes more than one type, use one line for each and
state the condition that separates them in terms of columns in the old index. Lines marked Inbox are
brought over with no type and wait there.

--- page 3 of 3 ---
Cabinetline Team – New Account Setup Guide, release 7.3, March 2026
Page 3
9. The setup workbook
Use the blank workbook supplied. Keep the tab names, the order of the columns and the headings. You
may add tabs after the last one; we ignore them.
Tab
What goes in it
Types
One line for each document type, in the order you want them listed
Fields
One line for each field
Type fields
One line for each field used by a type, marked Required or Optional
Pick lists
One line for each value
Synonyms
One line for each synonym
Form rules
One line for each form number that should set a type
Label map
One line for each old label, or for each part of an old label
10. Limits at a glance
Item
Team plan
Groups / document types
8 / 30
Fields in the account / on one type / required on one type
10 / 6 / 3
Values in a pick list
20
Lookup list rows / also-known-as columns
5,000 / 3
Synonyms
300
Type name / type code / description
32 / 8 / 400 characters
```

## cabinetline\_setup\_workbook\_blank.xlsx

[Open the file](inputs/cabinetline_setup_workbook_blank.xlsx) · Excel workbook, 9 KB

**Sheet: Types**

| Group | Type code | Type name | Description (400 max) | Rights (Open / Restricted) |
|---|---|---|---|---|

**Sheet: Fields**

| Field name | Kind (Text / Date / Pick list / Lookup) | Lookup file or pick list name | Notes |
|---|---|---|---|

**Sheet: Type fields**

| Type code | Field name | Required / Optional |
|---|---|---|

**Sheet: Pick lists**

| Pick list name | Value |
|---|---|

**Sheet: Synonyms**

| Synonym | Target kind (Type / Pick list value) | Target |
|---|---|---|

**Sheet: Form rules**

| Form number | Type code |
|---|---|

**Sheet: Label map**

| Old label | Condition (columns in old index) | Type code or Inbox | Documents |
|---|---|---|---|

## can\_anyone\_find\_log.xlsx

[Open the file](inputs/can_anyone_find_log.xlsx) · Excel workbook, 20 KB

**Sheet: Can anyone find**

| No. | Date | Who asked | What they asked for | Minutes to find / give up | Found? | What it was filed under |
|---|---|---|---|---|---|---|
| 1 | 2026-01-05 | truck 3 | backflow test Big Hollow Bowl, water co. says they never got it | 25 | yes | CERT |
| 2 | 2026-01-05 | truck 6 | as builts Reservoir Child Care - alarm only | 30 | yes | MISC |
| 3 | 2026-01-05 | Diana Lopez | backflow cert East Peoria Levee Shops for city | 19 | yes | CERT |
| 4 | 2026-01-06 | truck 6 | last 2 inspections Northpoint Clinic | 5 | yes | INSP RPT |
| 5 | 2026-01-07 | Douglas Perry | insurance wants the hydro test from when Reservoir Supper Club went in | 58 | yes | CERT |
| 6 | 2026-01-07 | truck 6 | last inspection at Moss Avenue Residence | 8 | yes | ANNUAL |
| 7 | 2026-01-07 | Amber Mensah | acceptance paperwork on the alarm system at Northpoint Clinic | 90 | yes | CERT |
| 8 | 2026-01-08 | Amber Mensah | pics of the leak at Veterans Self Storage | 14 | yes | PHOTOS |
| 9 | 2026-01-09 | Igor Scott | the test cert from install, Willow Knolls Supper Club | 110 | no |   |
| 10 | 2026-01-09 | Amber Mensah | who was at Radnor Business Center in December | 11 | yes | WO |
| 11 | 2026-01-09 | Igor Scott | AB dwg Veterans Bowl, the plan room copy is gone | 48 | yes | AS-BUILT |
| 12 | 2026-01-09 | truck 2 | need the as-built for Northmoor Data Suite before I cut into anything | 44 | yes | inside a closeout book |
| 13 | 2026-01-09 | truck 6 | RPZ Garfield Offices | 25 | yes | CERT |
| 14 | 2026-01-09 | Douglas Perry | the test cert from install, old Bergstrom | 86 | yes | inside a closeout book |
| 15 | 2026-01-09 | drafting | any hydrant flow near W Farmington Rd, last 12 mo | 26 | yes | FLOW TEST |
| 16 | 2026-01-09 | truck 2 | fire pump test Riverline Distribution - Adams | 32 | yes | PUMP TEST |
| 17 | 2026-01-12 | Elizabeth Snyder | partial waivers from Midstate Pipe &amp; Fitting for job 1366 | 22 | yes | WAIVER |
| 18 | 2026-01-12 | truck 2 | record drawings, Canton Harvester Works, they're remodeling | 31 | yes | AS-BUILT |
| 19 | 2026-01-13 | truck 3 | original test certificate for Spoon River Outfitters | 34 | no |   |
| 20 | 2026-01-13 | truck 2 | backflow test Garfield Medical Office, water co. says they never got it | 7 | yes | CERT |
| 21 | 2026-01-14 | Douglas Perry | city permit Knoxville Medical Arts | 11 | yes | PERMIT |
| 22 | 2026-01-14 | Svetlana Dixon | latest drawings for Bartonville Business Park C? | 53 | yes | AS-BUILT |
| 23 | 2026-01-15 | Tyrone Gutierrez | latest annual for Hotel Alder, owner lost theirs | 10 | yes | INSP RPT |
| 24 | 2026-01-15 | Svetlana Dixon | hyd calcs Veterans Offices | 20 | yes | CALCS |
| 25 | 2026-01-16 | Igor Scott | service ticket Libbing Cannery, they're disputing hours | 6 | yes | WO |
| 26 | 2026-01-16 | Diana Lopez | inspection report Linden Medical Office from last fall | 14 | yes | ANNUAL |
| 27 | 2026-01-16 | Elizabeth Snyder | cert payroll for Farmdale General Contracting, state is auditing | 17 | yes | inside a closeout book |
| 28 | 2026-01-16 | truck 2 | quarterlies for Hanna City Machine Shop, all of 2025 | 19 | yes | QTRLY |
| 29 | 2026-01-16 | Svetlana Dixon | calcs for Broadway Bowl, adding heads | 30 | yes | CALCS |
| 30 | 2026-01-16 | Elizabeth Snyder | waivers on 1456 | 13 | yes | WAIVER |
| 31 | 2026-01-16 | Douglas Perry | latest drawings for Muller Medical Office? | 52 | yes | RECORD DWG |
| 32 | 2026-01-16 | Igor Scott | last inspection at Linden Medical Office | 4 | yes | INSP RPT |
| 33 | 2026-01-19 | truck 2 | cut sheet for the panel at Forest Hill Church | 18 | yes | inside a submittal |
| 34 | 2026-01-19 | Svetlana Dixon | water supply info around N Sterling Ave | 37 | yes | FLOW TEST |
| 35 | 2026-01-19 | truck 3 | open deficiencies Legion Hall Middle School | 17 | yes | DEFICIENCY |
| 36 | 2026-01-20 | Igor Scott | as-builts for Canton Square Theater | 23 | yes | inside a closeout book |
| 37 | 2026-01-20 | Samuel Brown | whose certs run out this month | 22 | yes | CERT |
| 38 | 2026-01-21 | Samuel Brown | NICET cards for everyone going to the Hangar job | 30 | yes | CERT |
| 39 | 2026-01-23 | Douglas Perry | our insurance cert to Orchard Mines Builders | 14 | yes | INS CERT |
| 40 | 2026-01-23 | Douglas Perry | record drawings, Broadway Bowl, they're remodeling | 24 | yes | RECORD DWG |
| 41 | 2026-01-23 | Amber Mensah | record drawings, Forest Hill Apartments, they're remodeling | 46 | yes | RECORD DWG |
| 42 | 2026-01-23 | Samuel Brown | COs for Tri-Bluff Builders, 1322 | 9 | yes | CO |
| 43 | 2026-01-26 | Douglas Perry | plan review letter Big Hollow Truck Terminal | 13 | yes | PERMIT |
| 44 | 2026-01-27 | Samuel Brown | what did we turn over on Forest Hill Apartments | 25 | yes | CLOSEOUT |
| 45 | 2026-01-28 | Douglas Perry | quote we did for Hotel Alder couple years back | 19 | yes | QUOTE |
| 46 | 2026-01-28 | Svetlana Dixon | density used at Metamora Ag Museum? | 19 | yes | CALCS |
| 47 | 2026-01-28 | Igor Scott | repair quote Moss Avenue Residence | 19 | yes | PROPOSAL |
| 48 | 2026-01-28 | Diana Lopez | matl &amp; test cert, Teton Warehouse | 67 | yes | inside a closeout book |
| 49 | 2026-01-29 | Igor Scott | what's still not fixed at Ashland Assisted Living | 25 | yes | DEF LIST |
| 50 | 2026-01-29 | truck 2 | RPZ tests we sent last fall | 15 | yes | BACKFLOW |
| 51 | 2026-01-30 | truck 6 | pump curve Levee District Suites, every year we have | 31 | yes | PUMP TEST |
| 52 | 2026-01-30 | Igor Scott | do we have dwgs on Kickapoo Apartments | 15 | no |   |
| 53 | 2026-01-30 | truck 2 | as builts Pioneer Park Warehouse 3 - pump only | 53 | no |   |
| 54 | 2026-01-30 | Svetlana Dixon | data sheet for dry valve Glen Oak Assisted Living | 13 | yes | inside a submittal |
| 55 | 2026-01-30 | Svetlana Dixon | calcs for Laramie Supper Club, adding heads | 32 | yes | CALCS |
| 56 | 2026-01-30 | truck 2 | what's still not fixed at St. Brendan School - Gym | 19 | yes | DEFICIENCY |
| 57 | 2026-01-30 | Igor Scott | as-builts for Field Pond Offices | 55 | yes | AS-BUILT |
| 58 | 2026-01-30 | Diana Lopez | matl &amp; test cert, Ashland Assisted Living | 54 | yes | TEST CERT |
| 59 | 2026-01-30 | Igor Scott | inspection report Springfield Rd Apartments from last fall | 11 | yes | INSP RPT |

… (211 more rows in the original file)

## forms\_register.xlsx

[Open the file](inputs/forms_register.xlsx) · Excel workbook, 9 KB

**Sheet: Forms**

| Form | Title | Rev | Rev date | Owner | Status | Notes |
|---|---|---|---|---|---|---|
| F-010 | Time Off Request | A | 02/2005 | Office | Superseded |   |
| F-010 | Time Off Request | B | 01/2014 | Office | Active |   |
| F-011 | Expense Report | A | 02/2005 | Office | Superseded |   |
| F-011 | Expense Report | B | 03/2017 | Office | Active |   |
| F-012 | New Hire Checklist | A | 06/2008 | Office | Superseded |   |
| F-012 | New Hire Checklist | B | 01/2020 | Office | Active |   |
| F-060 | Purchase Order | A | 03/2003 | Accounting | Superseded |   |
| F-060 | Purchase Order | B | 01/2016 | Accounting | Active | new accounting package prints its own header |
| F-061 | Weekly Time Sheet | A | 03/2003 | Accounting | Superseded |   |
| F-061 | Weekly Time Sheet | B | 04/2010 | Accounting | Superseded |   |
| F-061 | Weekly Time Sheet | C | 01/2016 | Accounting | Active |   |
| F-062 | Waiver of Lien to Date (partial) | A | 03/2003 | Accounting | Superseded |   |
| F-062 | Waiver of Lien to Date (partial) | B | 09/2012 | Accounting | Active |   |
| F-063 | Final Waiver of Lien | A | 03/2003 | Accounting | Superseded |   |
| F-063 | Final Waiver of Lien | B | 09/2012 | Accounting | Active |   |
| F-064 | Contractor's Sworn Statement | A | 03/2003 | Accounting | Superseded |   |
| F-064 | Contractor's Sworn Statement | B | 09/2012 | Accounting | Active |   |
| F-070 | Truck Inspection | A | 05/2006 | Shop | Superseded |   |
| F-070 | Truck Inspection | B | 05/2018 | Shop | Active | not scanned, kept in trucks |
| F-071 | Fuel Log | A | 05/2006 | Shop | Retired |   |
| F-090 | Proposal | A | 03/2003 | Sales | Superseded |   |
| F-090 | Proposal | B | 02/2011 | Sales | Superseded |   |
| F-090 | Proposal | C | 08/2019 | Sales | Active |   |
| F-091 | Repair Proposal | A | 10/2009 | Service | Superseded |   |
| F-091 | Repair Proposal | B | 08/2019 | Service | Active |   |
| F-092 | Site Survey Checklist | A | 02/2011 | Sales | Active | stays in estimator's folder |
| F-095 | Change Order | A | 03/2003 | Sales | Superseded |   |
| F-095 | Change Order | B | 02/2011 | Sales | Active |   |
| F-118 | Flow Test Data Sheet | A | 02/2004 | Design | Superseded |   |
| F-118 | Flow Test Data Sheet | B | 05/2009 | Design | Superseded |   |
| F-118 | Flow Test Data Sheet | C | 03/2012 | Design | Withdrawn 03/2017 | use F-212 |
| F-118 | Main Drain / Alarm Device Test | 1 | 09/2018 | Service | Active | NCR pads, 2-part |
| F-120 | Hydrant Use Request | A | 02/2004 | Design | Superseded |   |
| F-120 | Hydrant Use Request | B | 03/2017 | Design | Active | goes to water co., no copy kept |
| F-131 | Sprinkler Inspection Report | A | 02/2004 | Service | Superseded |   |
| F-131 | Sprinkler Inspection Report | B | 01/2008 | Service | Superseded |   |
| F-131 | Sprinkler Inspection Report | C | 03/2012 | Service | Withdrawn 06/2016 | use F-231 |
| F-132 | Internal Pipe Examination | A | 01/2009 | Service | Superseded |   |
| F-132 | Internal Pipe Examination | B | 06/2016 | Service | Active |   |
| F-133 | Dry Valve Trip Test | A | 02/2004 | Service | Superseded |   |
| F-133 | Dry Valve Trip Test | B | 06/2016 | Service | Active |   |
| F-134 | Fire Pump Annual Test | A | 02/2004 | Service | Superseded |   |
| F-134 | Fire Pump Annual Test | B | 01/2008 | Service | Superseded |   |
| F-134 | Fire Pump Annual Test | C | 06/2016 | Service | Active |   |
| F-135 | Standpipe Test | A | 02/2004 | Service | Superseded |   |
| F-135 | Standpipe Test | B | 06/2016 | Service | Active |   |
| F-137 | Kitchen Hood Inspection | A | 02/2004 | Service | Superseded |   |
| F-137 | Kitchen Hood Inspection | B | 06/2016 | Service | Superseded |   |
| F-137 | Kitchen Hood Inspection | C | 02/2022 | Service | Active |   |
| F-140 | Field Report | A | 01/2007 | Service | Superseded |   |
| F-140 | Field Report | B | 06/2016 | Service | Active | check box at top: service / inspection / deficiency / backflow / hot work |
| F-150 | Material &amp; Test - Aboveground | A | 02/2004 | Design | Superseded |   |
| F-150 | Material &amp; Test - Aboveground | B | 03/2012 | Design | Superseded |   |
| F-150 | Material &amp; Test - Aboveground | C | 04/2019 | Design | Active |   |
| F-151 | Material &amp; Test - Underground | A | 02/2004 | Design | Superseded |   |
| F-151 | Material &amp; Test - Underground | B | 03/2012 | Design | Active |   |
| F-160 | Alarm System Inspection | A | 02/2006 | Alarm | Superseded |   |
| F-160 | Alarm System Inspection | B | 07/2013 | Alarm | Superseded |   |
| F-160 | Alarm System Inspection | C | 01/2021 | Alarm | Active | also used for CO detection and releasing panels |

… (26 more rows in the original file)

## interview\_notes.docx

[Open the file](inputs/interview_notes.docx) · Word document, 39 KB

#### Interview notes – Galena Road Fire Protection

Kickapoo Creek Records & Imaging \| internal working notes, B. Lynch \| interviews at their office June 2–3, 2026

##### The shop

34 people. Sprinkler contracting and design since 2003, inspections and service, and an alarm side (6 people) that was bought in and folded into the same building. Our scans go back to 2011; we boxed and scanned their older paper first, then everything since, month by month. Labels were typed by whoever was on the desk, theirs or ours. There was never a list. The index export is everything we hold for them.

Extinguishers start this fall: Igor has two people training, figures 60 to 70 customers by Christmas, monthly and annual tags plus six-year and hydro paperwork. Samuel is also pricing a special hazards line for next year.

##### Igor Scott – service and inspections

Wants to open the list and see exactly the report he's after: “Wet Annual, Wet Quarterly, Dry Annual, and so on.” Nine systems by four intervals is his grid, 36 in all, plus six more (list at the back). Says interval is how his people think. He was firm about this one and his is the biggest department.

On install-day test sheets: “A test's a test. Same building, same pipe. Put the original in with the annuals and let the date sort it out.”

Technicians tick the system box nearly every time. The interval box, he says, “maybe half.” Most inspection forms are handwritten.

Red tags: wants to pull up what's open today. Right now that's a clipboard.

##### Svetlana Dixon – design

Joined in 2018. Files by job and phase. “Job number has never let me down. Hang everything on the job number and you can't go wrong.” Asked whether the job list is clean: “It comes straight out of accounting. It's clean.”

Hydrant tests belong to Design. They get reused: if somebody flowed a hydrant down the street this year she would sooner use that one than send a truck. Usually can't find them.

A shop drawing and an as-built are often the same sheet with a different stamp in the corner. She has sent the wrong one to the field twice.

##### Amber Mensah – alarm

Wants an Alarm section of her own at the top with her own fourteen types in it, so her people never have to look at sprinkler paperwork. Her techs' inspection form is different from Igor's but it goes to the same customers, usually in the same week.

Record of completion: “It's just the last page of a closeout. File it there.”

In her shop CO means the detectors.

##### Elizabeth Snyder – accounting

Open and paid need to be apart. Waivers go both ways: the ones we give the general contractor to get paid, and the ones we collect from suppliers and subs before we pay them. Partial and final for each. Insurance certificates go both ways too.

Certified payroll has names, addresses, rates. “Me, Samuel and Diana. Nobody else in this building.” Same with the personnel files. The NICET cards and licenses are different, Douglas staples those to bids.

New accounting package went in over the 2015–16 holidays. Invoices and POs can be looked up there too, so for her the scans are backup.

##### Douglas Perry – sales and project management

Sorts by pending, won, lost. The closeout book goes to the GC as one PDF and he keeps one PDF. What's in it depends on the job: as-builts, test certs, manuals, warranty, and on public work the payrolls. “If the GC says they never got the warranty, I want to show them the exact book we sent.” Nobody has ever pulled the books apart. A lot of the time the book holds the only copy, he thinks, but couldn't say how often.

##### Tyrone Gutierrez – front desk, does the daily scanning

Does 60 to 90 pieces a day between phone calls. “I've got about fifteen seconds. I look at the top of page one. If the list makes me think, I pick the first one that looks close.” Uses MISC when stuck. “Put a Misc in or I'll make one.” Not from the trade; doesn't know a main drain from a storm drain.

##### Samuel Brown – owner

Wants it simple and wants it to last. “I don't want to do this twice.” Happy for people to be told no as long as they are told why.

He walked me out to the car. He is talking to a buyer about the alarm side and it could be gone by the end of the year. Amber hasn't been told and neither has anybody else. He told me so we don't build something he'll have to rip up.

##### Diana Lopez – office manager, our contact

Started the “can anyone find” log in January after a bad week. It covers what reached her; she thinks that's most of it.

Backfile clean-up: whatever we can move over by rule is in the conversion price. Hand work is extra and she has 20 hours approved, not a minute more this year. Our rates: 2 minutes to open and label one document; 15 minutes to take apart one closeout book and label the pieces.

##### What each department asked for

| Who       | Types they want                                                                                                                                                                                                                                                                 | Count |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------|
| Igor      | Wet, Dry, Preaction, Deluge, Standpipe, Fire Pump, Underground, Antifreeze, Clean Agent – each one as Quarterly, Semiannual, Annual, Five-Year. Also: Service Ticket; Deficiency – Open; Deficiency – Closed; Red Tag; Backflow; Hood                                           | 42    |
| Svetlana  | Preliminary Dwg; Shop Dwg; Approved Dwg; Field Markup; As-Built; Preliminary Calc; Final Calc; Water Supply; Submittal – Sent; Submittal – Returned; Cut Sheet – Sprinklers; Cut Sheet – Valves; Cut Sheet – Hangers; Stocklist; Fab Release; Test Certs                        | 16    |
| Amber     | Alarm Dwg; Alarm As-Built; Battery Calc; Alarm Cut Sheet; Alarm Annual; Alarm Semiannual; Sensitivity Test; CO Detector Test; Releasing Panel Test; Record of Completion; Alarm Deficiency; Alarm Ticket; Monitoring Agreement; Alarm Permit                                    | 14    |
| Elizabeth | Invoice – Open; Invoice – Paid; Pay App; Vendor Invoice – Open; Vendor Invoice – Paid; PO – Open; PO – Closed; Packing Slip; Waiver From Us – Partial; Waiver From Us – Final; Waiver To Us – Partial; Waiver To Us – Final; Sworn Statement; Certified Payroll; Insurance Cert | 15    |
| Douglas   | Bid – Pending; Bid – Won; Bid – Lost; Contract; Change Order – Pending; Change Order – Approved; Permit; Closeout Book                                                                                                                                                          | 8     |

Details they said they'd like to fill in or search on, all departments together: job number, site, customer, bill-to, general contractor, vendor, document date, received date, system, interval, technician, result, open or closed, date corrected, drawing number, revision, drawing stage, permit number, invoice number, PO number, amount, partial or final, in or out, expiration date, employee, serial number, manufacturer, project phase, project manager.

## job\_ledger.csv

[Open the file](inputs/job_ledger.csv) · CSV table, 91 KB

| JobNo | Opened | Closed | BillTo | SiteID | Work | PM |
|---|---|---|---|---|---|---|
| 1001 | 03/04/2003 | 12/18/2003 | Veterans Assisted Living | S-117 | kitchen hood suppression | SB |
| 1002 | 03/10/2003 | 09/03/2003 | Limestone Equity Partners | S-137 | wet riser replacement | SB |
| 1003 | 03/17/2003 | 12/13/2003 | Orchard Mines Builders | S-123 | TI - relocate heads | SB |
| 1004 | 03/24/2003 | 10/08/2003 | Hollis &amp; Kern Contractors | S-081 | TI - relocate heads | DP |
| 1005 | 04/02/2003 | 06/12/2003 | Limestone Equity Partners | S-030 | alarm device additions | SB |
| 1006 | 04/10/2003 | 07/22/2003 | Tri-Bluff Builders | S-049 | TI - relocate heads | SB |
| 1007 | 04/17/2003 | 01/04/2004 | Germantown Wood Products | S-064 | add heads, remodel | SB |
| 1008 | 04/23/2003 | 01/03/2004 | Grandview Retail Trust | S-114 | fire alarm panel replacement | SB |
| 1009 | 05/02/2003 | 02/11/2004 | Tri-Bluff Builders | S-026 | new dry system, dock | SB |
| 1010 | 05/08/2003 | 07/05/2003 | Limestone Equity Partners | S-036 | CO detection, classrooms | DP |
| 1011 | 05/14/2003 | 09/20/2003 | Morton Parts Depot | S-034 | TI - relocate heads | SB |
| 1012 | 05/21/2003 | 03/20/2004 | Grandview Retail Trust | S-093 | fire pump replacement | SB |
| 1013 | 06/02/2003 | 03/21/2004 | Farmdale General Contracting | S-098 | TI - relocate heads | SB |
| 1014 | 06/09/2003 | 07/14/2003 | Tri-Bluff Builders | S-019 | wet system addition | SB |
| 1015 | 06/12/2003 | 04/16/2004 | Senachwine Construction | S-041 | TI - relocate heads | SB |
| 1016 | 06/20/2003 | 10/30/2003 | Senachwine Construction | S-048 | CO detection, classrooms | DP |
| 1017 | 06/27/2003 | 12/23/2003 | Limestone Equity Partners | S-122 | alarm device additions | DP |
| 1018 | 07/07/2003 | 10/19/2003 | Orchard Mines Builders | S-124 | TI - relocate heads | SB |
| 1019 | 07/14/2003 | 01/22/2004 | Farmdale General Contracting | S-026 | fire pump replacement | SB |
| 1020 | 07/21/2003 | 01/15/2004 | Tri-Bluff Builders | S-030 | alarm device additions | SB |
| 1022 | 07/28/2003 | 11/13/2003 | Prairie Crest Management | S-055 | TI - relocate heads | SB |
| 1023 | 08/04/2003 | 05/07/2004 | Marquette Heights Realty | S-092 | add heads, remodel | DP |
| 1024 | 08/11/2003 | 03/27/2004 | Hollis &amp; Kern Contractors | S-112 | alarm device additions | SB |
| 1026 | 08/18/2003 | 02/05/2004 | Coal Hollow Constructors | S-061 | fire alarm panel replacement | SB |
| 1027 | 08/26/2003 | 11/02/2003 | Coal Hollow Constructors | S-016 | preaction system | SB |
| 1028 | 09/01/2003 | 06/22/2004 | East Peoria Levee Shops | S-070 | add heads, remodel | SB |
| 1029 | 09/08/2003 | 10/21/2003 | Grandview Retail Trust | S-081 | wet system addition | SB |
| 1030 | 09/15/2003 | 05/18/2004 | Germantown Wood Products | S-064 | new dry system, dock | DP |
| 1031 | 09/24/2003 | 05/23/2004 | Mackinaw Valley Construction | S-099 | dry valve changeout | SB |
| 1032 | 09/30/2003 | 01/24/2004 | Mackinaw Valley Construction | S-082 | wet system addition | DP |
| 1033 | 10/08/2003 | 05/28/2004 | Farmdale General Contracting | S-116 | fire alarm panel replacement | DP |
| 1034 | 10/16/2003 | 07/01/2004 | Orchard Mines Builders | S-082 | wet system addition | DP |
| 1035 | 10/21/2003 | 11/30/2003 | Mackinaw Valley Construction | S-120 | dry valve changeout | DP |
| 1036 | 10/29/2003 | 03/16/2004 | Coal Hollow Constructors | S-036 | CO detection, classrooms | SB |
| 1037 | 11/06/2003 | 07/30/2004 | Farmdale General Contracting | S-133 | wet riser replacement | SB |
| 1039 | 11/12/2003 | 05/31/2004 | Veterans Bowl | S-115 | kitchen hood suppression | SB |
| 1040 | 11/20/2003 | 01/23/2004 | Orchard Mines Builders | S-130 | TI - relocate heads | SB |
| 1041 | 11/28/2003 | 07/02/2004 | Starr Truck Terminal | S-120 | dry system replacement | SB |
| 1042 | 12/05/2003 | 03/10/2004 | Tri-Bluff Builders | S-016 | preaction system | SB |
| 1043 | 12/12/2003 | 03/26/2004 | Tri-Bluff Builders | S-005 | dry system replacement | SB |
| 1044 | 12/18/2003 | 10/03/2004 | Spoon River Outfitters | S-027 | dry valve changeout | SB |
| 1045 | 12/25/2003 | 08/09/2004 | Delavan Seed Plant | S-040 | dry system replacement | DP |
| 1046 | 01/05/2004 | 09/18/2004 | Jubilee Commercial | S-049 | wet riser replacement | SB |
| 1047 | 01/12/2004 | 02/16/2004 | Tri-Bluff Builders | S-099 | dry valve changeout | DP |
| 1048 | 01/19/2004 | 07/13/2004 | Coal Hollow Constructors | S-126 | wet riser replacement | SB |
| 1049 | 01/26/2004 | 10/28/2004 | Jubilee Commercial | S-022 | TI - relocate heads | DP |
| 1050 | 02/02/2004 | 11/27/2004 | Coal Hollow Constructors | S-029 | TI - relocate heads | SB |
| 1051 | 02/09/2004 | 09/07/2004 | Senachwine Construction | S-069 | wet riser replacement | SB |
| 1052 | 02/16/2004 | 08/07/2004 | Tri-Bluff Builders | S-065 | kitchen hood suppression | SB |
| 1053 | 02/23/2004 | 12/26/2004 | Marquette Heights Realty | S-013 | fire alarm panel replacement | DP |
| 1054 | 03/02/2004 | 11/05/2004 | Canton Harvester Works | S-113 | 750 gpm pump and controller | SB |
| 1055 | 03/08/2004 | 01/04/2005 | Coal Hollow Constructors | S-036 | alarm device additions | SB |
| 1056 | 03/15/2004 | 09/12/2004 | Grandview Retail Trust | S-035 | TI - relocate heads | SB |
| 1057 | 03/23/2004 | 11/03/2004 | Hollis &amp; Kern Contractors | S-019 | new wet system | DP |
| 1058 | 03/31/2004 | 11/11/2004 | Orchard Mines Builders | S-130 | wet system addition | DP |
| 1059 | 04/06/2004 | 10/08/2004 | Central Valley Health Partners | S-132 | standpipe repair/retrofit | SB |
| 1060 | 04/13/2004 | 06/26/2004 | Farmdale General Contracting | S-026 | dry system replacement | SB |
| 1061 | 04/20/2004 | 09/21/2004 | Orchard Mines Builders | S-099 | new dry system, dock | SB |
| 1062 | 04/27/2004 | 10/08/2004 | Tri-Bluff Builders | S-084 | new addressable alarm | SB |

… (1,058 more rows in the original file)

## old\_index\_export.csv

[Open the file](inputs/old_index_export.csv) · CSV table, 752 KB

| DocID | ScanDate | DocDate | Dept | OldLabel | FormNo | JobNo | Customer | Title | Pages |
|---|---|---|---|---|---|---|---|---|---|
| 100242 | 03/02/2011 | 03/09/2010 | ACCTG | PACK SLIP |   | 1360 | Farmdale General Contracting | Sangamon Fastener 3676 | 3 |
| 100243 | 03/02/2011 | 01/03/2011 | DESIGN | SUB |   | 1409 | Bluffline Property Group | resubmit ROHMANN COLD STORAGE, calcs + cut sheets | 70 |
| 100244 | 03/03/2011 | 03/20/2009 | OFFICE | NICET |   |   |   | NICET III water-based emp 16 exp 3/12 | 2 |
| 100245 | 03/03/2011 | 10/30/2009 | ACCTG | VENDOR INV |   | 1341 | Senachwine Construction | Delavan Boring 1383 | 1 |
| 100246 | 03/03/2011 | 05/17/2004 | PM | MISC |   | 1063 | Reservoir Machine Shop | quote - Reservoir Mach Shop - 5 zone, \$42,600 | 2 |
| 100247 | 03/04/2011 | 03/10/2006 | SERVICE | DEF QUOTE |   |   | Lindqvist Holdings | dry valve trim rebuild Laramie Church | 1 |
| 100248 | 03/04/2011 | 10/16/2006 | FRONT | INSP RPT |   |   |   |   | 1 |
| 100249 | 03/04/2011 | 10/07/2005 | SERVICE | QTRLY | F-131 |   | Hanna City Apartments | Hanna City Apartments wet | 4 |
| 100251 | 03/04/2011 | 08/11/2006 | ALARM | ALARM INSP | F-160 |   | Central Valley Health Partners | Knoxville Medical Arts sensitivity | 3 |
| 100252 | 03/07/2011 | 02/28/2011 | OFFICE | DRUG TEST |   |   |   | emp 30 DOT | 2 |
| 100253 | 03/07/2011 | 06/15/2005 | PM | BID |   | 1124 | Limestone Equity Partners | Dunlap Self Storage base + alt 3 | 6 |
| 100254 | 03/07/2011 | 04/23/2008 | PM | CERT |   | 1255 | Bluffline Property Group | UG main Garfield Self Storage, 200 psi | 2 |
| 100256 | 03/09/2011 | 11/23/2007 | DESIGN | WATER SUPPLY | F-118 |   |   | hyd 1337 N Galena &amp; Cloverdale | 1 |
| 100257 | 03/11/2011 | 02/19/2007 | ACCTG | PACK SLIP |   | 1197 | Farmdale General Contr. | Heartwood Alarm Supply short 1 pcs | 1 |
| 100258 | 03/11/2011 | 03/05/2010 | OFFICE | LICENSE |   |   |   | NICET II emp 31 exp 3/13 | 1 |
| 100260 | 03/11/2011 | 02/09/2007 | ALARM | SHOP DWG |   | 1205 | Limestone Equity Partners | Linden Church device layout rev 5 | 5 |
| 100261 | 03/11/2011 | 10/19/2004 | PM | CHANGE ORDER | F-095 | 1063 | Reservoir Machine Shop | Reservoir Machine Shop #4 signed | 1 |
| 100262 | 03/11/2011 | 04/25/2003 | PM | PROPOSAL |   | 1007 | Germantown Wood Products | Germantown Wood Products - 5 zone, \$27,050 | 6 |
| 100263 | 03/11/2011 | 04/14/2010 | OFFICE | NICET |   |   |   | NICET III water-based emp 11 exp 4/13 | 1 |
| 100265 | 03/11/2011 | 05/06/2005 | ACCTG | PO |   | 1117 | Farmdale General Contracting | Farmdale General Contracting PO 9520 rec'd | 3 |
| 100266 | 03/11/2011 | 03/05/2004 | ALARM | O&amp;M |   | 1024 | Hollis &amp; Kern Contractors | Willow Knolls Apartments panel operating instr. | 40 |
| 100268 | 03/14/2011 | 09/22/2008 | SERVICE | INSP RPT | F-131 |   | Marquette Heights Realty | Glen Hollow Clinic Q3 | 3 |
| 100269 | 03/15/2011 | 08/13/2010 | ACCTG | CERT |   |   |   | Sangamon Fastener GL/WC exp 8/1/11 | 1 |
| 100270 | 03/16/2011 | 12/26/2008 | DESIGN | SHOP DWG |   | 1295 | JUBILEE COMMERCIAL | FP-2 JUBILEE COMMERCIAL WHSE | 5 |
| 100271 | 03/16/2011 | 03/10/2011 | SERVICE | PICS |   |   | Marquette Heights Realty | Pekin Ethanol Maint Shop heads | 12 |
| 100272 | 03/17/2011 | 01/13/2005 | ACCTG | DELIV TKT |   |   | Tri-Bluff Builders | Heartwood Alarm Supply, Germantown Wood Products | 1 |
| 100274 | 03/17/2011 | 08/28/2009 | ACCTG | DELIV TKT |   | 1337 | Hollis &amp; Kern Contractors | Heartwood Alarm Supply, ROHMANN COLD STORAGE | 1 |
| 100276 | 03/17/2011 | 11/18/2010 | PM | Proposal | F-090 | 1404 | Orchard Mines Builders | Hanna City Supper Club base + alt 6 | 4 |
| 100277 | 03/17/2011 | 10/23/2009 | DESIGN | HYD CALCS |   | 1347 | Senachwine Construction | Limestone Wire Annex remote area 2 | 6 |
| 100279 | 03/18/2011 | 02/20/2009 | ALARM | O&amp;M |   | 1299 | Mackinaw Valley Construction | Jubilee Commercial Whse valve maint. instr. | 40 |
| 100281 | 03/18/2011 | 11/20/2009 | PM | BID | F-090 | 1355 | Grandview Retail Trust | SHERIDAN VILLAGE SHOPS base + alt 2 | 2 |
| 100282 | 03/18/2011 | 10/20/2006 | PM | CHANGE ORDER |   | 1186 | Farmdale General Contracting | #4 add 12 heads Allen Road Distribution | 1 |
| 100283 | 03/18/2011 | 12/10/2007 | PM | Change Order |   | 1246 | SENACHWINE CONSTRUCTION | #5 add 18 heads Havana Cold Pack | 1 |
| 100284 | 03/18/2011 | 12/30/2005 | ACCTG | PAY APP |   | 1124 | Limestone Equity Partners | Limestone Equity Partners no. 4 | 3 |
| 100285 | 03/22/2011 | 01/21/2004 | DESIGN | SUB |   | 1041 | Starr Truck Terminal | Starr Truck Terminal dwgs + data sheets, rev 1 | 52 |
| 100286 | 03/23/2011 | 11/12/2004 | DESIGN | LISTING |   | 1080 | Starr Truck Terminal | area 1 mains Starr Truck Terminal | 1 |
| 100287 | 03/24/2011 | 11/03/2006 | ACCTG | LIEN WAIVER | F-062 | 1187 | Farmdale General Contracting | partial thru 10/31 Farmdale General Contracting | 1 |
| 100288 | 03/25/2011 | 06/25/2008 | ACCTG | PACK SLIP |   | 1274 | Canton Square Theater | Delavan Lift Rental, CANTON SQUARE THEATER | 2 |
| 100289 | 03/28/2011 | 09/27/2005 | PM | CO | F-095 | 1113 | Senachwine Construction | extra - relocate main, Northmoor Data Suite \$17,450 | 2 |
| 100290 | 03/29/2011 | 12/15/2009 | DESIGN | SUBMITTAL |   | 1357 | Veterans Machine Shop | Veterans Machine Shop heads/valves/hangers/dwgs | 18 |
| 100291 | 03/30/2011 | 03/21/2011 | ACCTG | VENDOR INV |   | 1402 | WHITMORE &amp; VANCE PROPERTIES | Delavan Lift Rental 1853 | 2 |
| 100292 | 03/30/2011 | 06/27/2007 | ACCTG | INVOICE |   |   | Limestone Equity Partners | Alta Truck Terminal inspection | 3 |
| 100294 | 03/30/2011 | 05/03/2010 | PM | TURNOVER |   | 1360 | Farmdale General Contracting | Camp Street Hotel - keys rec'd, O&amp;M | 96 |
| 100295 | 03/30/2011 | 07/11/2003 | DESIGN | HYD CALCS |   | 1018 | Orchard Mines Builders | area 1 .20/1500 FIELD POND OFFICES | 6 |
| 100296 | 03/31/2011 | 04/29/2008 | ACCTG | AP INV |   |   | Farmdale General Contracting | Midstate Pipe &amp; Fitting \$7,725 | 3 |
| 100297 | 04/01/2011 | 03/14/2011 | SERVICE | QUOTE | F-091 |   | Tazewell Air Service | repairs from annual, Hangar 7 | 1 |
| 100298 | 04/01/2011 | 09/21/2006 | PM | CUST PO |   | 1186 | Farmdale General Contracting | customer PO 7360 Allen Road Distribution | 1 |
| 100299 | 04/01/2011 | 03/11/2011 | ACCTG | CO |   | 1412 | Central Valley Health Partners | #3 signed, Knoxville Medical Arts | 2 |
| 100300 | 04/01/2011 | 01/02/2004 | ACCTG | LIEN WAIVER | F-062 | 1037 | Farmdale General Contracting | partial thru 1/2 Farmdale General Contracting | 1 |
| 100301 | 04/01/2011 | 10/19/2010 | SERVICE | Qtrly insp |   |   | Havana Cold Pack | HAVANA COLD PACK wet | 4 |
| 100302 | 04/04/2011 | 04/01/2011 | DESIGN | cut sheets |   |   | Tazewell Air Service | upright/pendent K5.6 Hangar 7 | 4 |
| 100303 | 04/04/2011 | 07/20/2010 | ALARM | WO | F-180 |   | Limestone Equity Partners | Veterans Offices reset | 1 |
| 100305 | 04/04/2011 | 07/03/2009 | PM | AGMT |   | 1333 | Detweiller Warehouse | contract w/ exhibits Detweiller Warehouse | 22 |
| 100306 | 04/07/2011 | 03/17/2006 | SERVICE | RPZ |   |   | Bluffline Property Group | Rohmann Cold Storage 3in pass | 1 |
| 100307 | 04/07/2011 | 03/18/2008 | PM | TURNOVER |   | 1245 | Salt Creek Manufacturing | Salt Creek Mfg - Morton - AB dwgs, O&amp;M, warranty, spare head list, M&amp;T cert | 273 |
| 100308 | 04/07/2011 | 03/23/2011 | SERVICE | SVC TKT | F-180 |   | Bluffline Property Group | Garfield Self Storage 13 heads | 3 |
| 100310 | 04/08/2011 | 12/12/2008 | DESIGN | RELEASE |   | 1298 | Jubilee Commercial | release 1 to shop, Broadway Bowl 4in mains | 1 |
| 100311 | 04/08/2011 | 04/04/2011 | PM | M&amp;T CERT |   | 1389 | Parkway Inn | matl/test, Parkway Inn, witnessed by FD | 1 |
| 100312 | 04/08/2011 | 03/18/2011 | ACCTG | DELIV TKT |   | 1407 | Hollis &amp; Kern Contractors | Delavan Lift Rental, Pekin Riverside Elevator | 3 |

… (7,072 more rows in the original file)

## site\_list.xlsx

[Open the file](inputs/site_list.xlsx) · Excel workbook, 13 KB

**Sheet: Sites**

| Site ID | Building | Street | City | Bill to (now) | Old names / notes | Systems |
|---|---|---|---|---|---|---|
| S-001 | Centennial Supper Club | 4845 W Glen Ave | Peoria | Marquette Heights Realty |   | wet, hood, FA |
| S-002 | Washington Community Center | 105 S Spruce St | Washington | Washington Community Center |   | wet, FA |
| S-003 | Morton Pottery Lofts | 180 W Jefferson St | Morton | Morton Pottery Lofts | old Cliff City Pottery | wet, FA |
| S-004 | Hanna City Apartments | 6409 W Glen Ave | Peoria | Hanna City Apartments |   | wet, FA |
| S-005 | Kickapoo Self Storage | 3301 N Main St | Washington | Kickapoo Self Storage |   | dry |
| S-006 | Laramie Apartments | 3736 W Glen Ave | Peoria | Whitmore &amp; Vance Properties |   | wet, FA |
| S-007 | Garfield Warehouse | 1131 NE Monroe St | East Peoria | Jubilee Commercial |   | wet |
| S-008 | Rohmann Cold Storage | 7340 W Glen Ave | Peoria | Bluffline Property Group |   | dry, pump |
| S-009 | St. Brendan School | 614 W Nebraska Ave | Peoria | Diocesan Schools Office |   | wet, FA, CO det |
| S-010 | Mossville Child Care | 3145 W Detweiller Dr | Peoria | Lindqvist Holdings |   | wet, FA, CO det |
| S-011 | Loucks Hill Grade School | 807 W Columbia Ter | Peoria | Loucks Hill Grade School |   | wet, FA, CO det |
| S-012 | Ashland Assisted Living | 190 E Queenwood Rd | Morton | Prairie Crest Management |   | wet, dry, FA, hood |
| S-013 | Glen Hollow Clinic | 7325 N Glen Hollow Dr | Peoria | Marquette Heights Realty |   | wet, FA |
| S-014 | Centennial Offices | 5826 S Laramie St | Pekin | Centennial Offices |   | wet |
| S-015 | Teton Bowl | 3806 N Main St | Peoria | Prairie Crest Management |   | wet, hood |
| S-016 | Pinecrest Records Vault | 2040 W Pinecrest Dr | Peoria | Lindqvist Holdings |   | preaction, FA |
| S-017 | Garfield Offices | 1106 NE Monroe St | Peoria | Bluffline Property Group |   | wet |
| S-018 | Garfield Medical Office | 1703 W Farmington Rd | Washington | Bluffline Property Group |   | wet, FA |
| S-019 | Westlake Crossing | 2601 W Lake Ave | Peoria | Westlake Crossing |   | wet |
| S-020 | Meadow Avenue Truck Shop | 1501 Meadow Ave | East Peoria | Marquette Heights Realty |   | wet, dry |
| S-021 | Limestone Wire Annex | 7100 S Adams St | Bartonville | Prairie Crest Management |   | wet, pump |
| S-022 | Griswold Assisted Living | 830 W Glen Ave | Peoria | Jubilee Commercial |   | wet, dry, FA, hood |
| S-023 | Bergstrom Cold Storage | 1120 SW Adams St | Peoria | Bergstrom Cold Storage |   | wet, dry, pump |
| S-024 | Camp Street Hotel | 200 Eastlight Dr | East Peoria | Three Rivers Lodging | was the Levee District Suites until 2019 | wet, standpipe, pump, FA, hood |
| S-025 | Teton Offices | 3904 NE Monroe St | Peoria | Jubilee Commercial |   | wet |
| S-026 | Broadway Cold Storage | 7210 W Detweiller Dr | Washington | Broadway Cold Storage |   | dry, pump |
| S-027 | Spoon River Outfitters | 1225 N Fifth Ave | Canton | Spoon River Outfitters |   | dry |
| S-028 | Fondulac Plaza | 2400 E Washington St | East Peoria | Fondulac Plaza |   | wet |
| S-029 | Eureka Cannery Lofts | 300 S Darst St | Eureka | Prairie Crest Management | fka Libbing Cannery | wet, FA |
| S-030 | Linden Church | 7027 Springfield Rd | Peoria | Limestone Equity Partners |   | FA |
| S-031 | Cherry Tree Dental | 1220 Peoria St | Washington | Limestone Equity Partners |   | wet |
| S-032 | Main Street Tower | 331 Main St | Peoria | Main Street Tower | fka Savings Center bldg | wet, standpipe, pump, FA |
| S-033 | Kellar Machine Shop | 4521 Springfield Rd | Peoria Heights | Bluffline Property Group |   | wet, dry |
| S-034 | Morton Parts Depot | 501 W Courtland St | Morton | Morton Parts Depot |   | wet, pump |
| S-035 | Kickapoo Machine Shop | 3104 S Laramie St | Peoria | Grandview Retail Trust |   | wet, dry |
| S-036 | Fredonia Annex | 1619 W Fredonia Ave | Peoria | Limestone Equity Partners |   | FA, CO det |
| S-037 | Ridgeway Supper Club | 2901 W Farmington Rd | Peoria | Bluffline Property Group |   | wet, hood, FA |
| S-038 | Hangar 4 | 6210 W Airport Access Rd | Peoria | Tazewell Air Service |   | deluge, pump, FA |
| S-039 | Lacon Woolen Mill | 102 Main St | Lacon | Marquette Heights Realty |   | wet, standpipe |
| S-040 | Delavan Seed Plant | 1001 E Third St | Delavan | Delavan Seed Plant |   | dry |
| S-041 | Mackinaw Depot | 101 N Orchard St | Mackinaw | Mackinaw Depot |   | wet |
| S-042 | Willow Knolls Child Care | 7805 W Farmington Rd | Morton | Limestone Equity Partners |   | wet, FA, CO det |
| S-043 | Reservoir Self Storage | 9838 NE Monroe St | Peoria | Bluffline Property Group |   | dry |
| S-044 | Southside Grain Dryer Bldg | 3100 S Washington St | Peoria | Marquette Heights Realty |   | dry |
| S-045 | Ridgeway Truck Terminal | 435 NE Monroe St | Pekin | Jubilee Commercial |   | dry, pump |
| S-046 | Orange Prairie Machine Shop | 6209 N Sterling Ave | East Peoria | Orange Prairie Machine Shop |   | wet, dry |
| S-047 | Cole Hollow Church | 1810 Highview Rd | East Peoria | Limestone Equity Partners |   | FA |
| S-048 | Santa Fe Grade School | 900 W Moffitt St | Chillicothe | Santa Fe Grade School |   | wet, FA, CO det |
| S-049 | East Court Village | 3200 E Court St | Pekin | Jubilee Commercial |   | wet |
| S-050 | Canton Square Theater | 45 N Main St | Canton | Canton Square Theater |   | wet, FA |
| S-051 | Veterans Machine Shop | 6805 NE Monroe St | Peoria | Veterans Machine Shop |   | wet, dry |
| S-052 | Allen Road Distribution | 9120 N Allen Rd | Peoria | Prairie Crest Management | fka Kress Dist. Ctr | wet, pump |
| S-053 | Reservoir Bowl | 642 W Farmington Rd | Peoria | Reservoir Bowl |   | wet, hood |
| S-054 | Broadway Bowl | 8539 N Cummings Ln | Peoria | Jubilee Commercial |   | wet, hood |
| S-055 | Glen Oak Assisted Living | 8226 NE Monroe St | Peoria | Prairie Crest Management |   | wet, dry, FA, hood |
| S-056 | Rohmann Machine Shop | 4508 N Orange Prairie Rd | Peoria | Rohmann Machine Shop |   | wet, dry |
| S-057 | Pioneer Park Warehouse 3 | 8710 N Pioneer Ct | Peoria | Prairie Crest Management |   | wet, pump |
| S-058 | Moss Avenue Residence | 1427 W Moss Ave | Peoria | Marquette Heights Realty |   | wet, FA |
| S-059 | Forest Hill Church | 9524 N Orange Prairie Rd | Peoria | Forest Hill Church |   | FA |

… (90 more rows in the original file)

## sixteen\_questions.docx

[Open the file](inputs/sixteen_questions.docx) · Word document, 37 KB

#### Sixteen questions

I asked everybody for the ones that make them groan. These are theirs, I just typed them up. – Diana

| No. | Question                                                                                                                      | From      |
|-----|-------------------------------------------------------------------------------------------------------------------------------|-----------|
| 1   | As-builts for the old Bergstrom warehouse on Adams. It's changed hands twice.                                                 | Svetlana  |
| 2   | The final waiver we gave on job 1187.                                                                                         | Elizabeth |
| 3   | A hydrant test near War Memorial and University I can use for a new design.                                                   | Svetlana  |
| 4   | The sign-off that lets the school open its new wing. The principal calls it “the CO.”                                         | Douglas   |
| 5   | NICET cards for everybody we're sending to the hangar job.                                                                    | Douglas   |
| 6   | Which buildings still have the recalled O-ring sprinkler heads in them?                                                       | Igor      |
| 7   | Who's overdue for a five-year internal?                                                                                       | Igor      |
| 8   | The original underground test for Freedom Parkway Storage, from when we put the main in back in 2004. Their insurer wants it. | Samuel    |
| 9   | Every red tag that's open right now.                                                                                          | Igor      |
| 10  | The backflow tests we sent the water company this spring.                                                                     | Tyrone    |
| 11  | Which subs' insurance runs out in the next 30 days?                                                                           | Elizabeth |
| 12  | Certified payroll for the Hangar 4 job, without the whole office being able to open it.                                       | Elizabeth |
| 13  | Every flow test on the pump at Main Street Tower, oldest to newest, starting with the day it was accepted.                    | Igor      |
| 14  | The closeout book for job 1240, exactly as the GC got it.                                                                     | Douglas   |
| 15  | CO detector results for St. Brendan School, last two years.                                                                   | Amber     |
| 16  | Everything we have on the Levee District Suites, or whatever it's called now.                                                 | Samuel    |
