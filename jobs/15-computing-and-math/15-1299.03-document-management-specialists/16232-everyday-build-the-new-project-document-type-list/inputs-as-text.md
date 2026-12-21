# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-11-09\_JHarris\_DocType\_load\_requirements.eml

[Open the file](inputs/2026-11-09_JHarris_DocType_load_requirements.eml) · email, 3 KB

```
From: Jack Harris <jharris@calicheridge.com>
To: Robert Ortega <rortega@calicheridge.com>
Cc: Anna Dominguez <adominguez@calicheridge.com>
Date: Mon, 09 Nov 2026 16:22:08 -0600
Subject: Doc Type column - what I need to load it

Robert, Anna,

Plan for Monday the 16th: I load the new term set, switch Doc Type in Project Docs from a fill-in choice column to a managed metadata column, then run a script that retags everything already in the library. Fill-ins get turned off for good. Three things feed it.

1. TERM SET CSV
Use ImportTermSet_template.csv. Term set name is "Project Document Type".
- Two levels: group = Level 1, type = Level 2. Each group gets its own row ahead of its types.
- Groups are Available for Tagging = FALSE, types are TRUE. LCID 1033.
- Type names: 40 characters or less, no repeats anywhere in the set. Don't use ; " < > | & or commas in a group or type name.
- Term Description is the hover text people see when they pick. Keep it under 250 characters.

2. TERMS SHEET (in the workbook, sheet name Terms)
Columns: Group | Type | Definition | Synonyms
Same groups, names and definitions as the CSV. The CSV format has no slot for synonyms, so I read them from here. Separate them with a pipe |. They go on the term as other labels, so type-ahead finds them when someone is tagging, and I feed the same list to the search page so a search on the synonym brings back that type. A synonym can sit on one type only, and it can't be the same as the name of any type. The loader kicks those out.

3. CROSSWALK SHEET (sheet name Crosswalk)
Columns: Old Value | Filename Contains | New Type | Set Status | Notes
- The script ignores upper/lower case and leading or trailing spaces in Old Value, so "FOR", "for" and "FOR " only need one row. Every old value in the library needs at least one row. For files where Doc Type is empty, put (blank).
- If everything under an old value goes to one type, leave Filename Contains empty.
- If an old value has to split, give it several rows. Filename Contains is plain text (not case sensitive, no wildcards) checked against the Name column. For each old value the script goes top to bottom and takes the first row that hits. An empty Filename Contains catches whatever is left, so put it last.
- New Type has to match a type name exactly, or say REVIEW. REVIEW leaves the file untagged and puts it on a list for a person to open.
- Set Status is for old values that are really a status. Allowed: Draft, Final, Superseded. Leave it empty otherwise and the Status column stays as it is.
- Notes is for you, the script skips it.

The library already has its own columns for Project No, Client, Service Line and Status, so none of that has to live in Doc Type.

On the search report: site search only looks at file names and column values, not inside the files. Results Returned is the number of files that matched every word of the query.

Jack
```

## Dept\_notes\_DocType\_Nov2026.docx

[Open the file](inputs/Dept_notes_DocType_Nov2026.docx) · Word document, 38 KB

#### Doc Type cleanup: what each group told me

R. Ortega, sit-downs Nov 3 to Nov 5, 2026. Where two people disagreed we settled it in the room, so treat these as decided.

##### Lucas Cox, Field Services

- Any write-up of a visit to an active construction job is a Field Observation Report. Daily report, obs report, site visit report, all the same thing. We observe, we don't inspect, so don't put “inspection” in the name. People will still search for it.

- Contractor's submittal and our stamped review have to be two different types. Somebody built off the unreviewed one last spring. Ours always has “Reviewed” in the file name.

- Shop drawings, product data and samples from the contractor are submittals, not drawings.

- Moisture surveys are one type no matter how we did it, infrared or nuclear gauge. The method is in the file name.

- Drone roof maps get their own type. File code is DRN.

- Punch lists stay separate from observation reports.

##### Marisol Peterson, Design

- Don't split drawings by phase or sheet. Plans, details, CAD, CD set are all just drawings. Record drawings (as-builts) are separate, because owners ask for those years later.

- Specs are one type whether it's a section, an outline or the full set.

- Calcs are one type: wind, drainage, R-value, dew point.

- Review comments on our sets, from the owner or from peer review, need a home. We've been using DSR.

- Bid phase: addenda, bids received, bid tab and our award recommendation (AWD) are four things she looks for separately. The signed owner-contractor agreement (AGR) is not one of our contracts. Keep it away from the PSAs.

##### Aaron Chapman, Forensics

- Expert reports never get mixed with condition assessments. Initial, rebuttal and supplemental are all Expert Report.

- Site visit notes on a forensic matter (SVN) are not Field Observation Reports. Separate type, and the name should say forensic.

- Deposition transcripts, exhibits and errata go together.

- Evidence log, which includes custody sheets for samples we pull.

- Document production (PROD) is what we hand over or receive in discovery.

- Engagement and retention letters are just the client agreement for a forensic job. File them with the PSAs.

##### Gloria Edwards, Contracts and Accounting

- Our own added-services amendment to a PSA is NOT a change order. Change orders are between the owner and the contractor. People file ours under Change Order all the time. Ours say AMD, AddSvc or Amendment in the name.

- Invoices we send and invoices we get from subconsultants are two types. The ones we get say Subconsultant in the file name.

- Subconsultant agreements separate from client agreements.

- Insurance certificates are one type, doesn't matter whose.

- Letters, emails and transmittals (LTR, EML, TRN) are one type. She does not want three.

##### Adaeze Hill, Client Services

- Manufacturer's warranty (the NDL, 20 to 30 years) and the contractor's workmanship warranty (2 or 5 years) have to be separate. Clients call about a leak and it matters which one is still running.

- Roof asset plan (RAP), the multi-year budget plan for the district and county clients, gets its own type.

- Lien waivers and the closeout affidavits that come with them can be one type.

##### Joe Watkins

- Full words in the names, no codes. New hires don't know the codes. RFI and ASI are fine, everybody says those.

- The definition should tell somebody in one or two lines what goes there, and what doesn't when there's a near neighbor.

##### Ground rules I gave everybody

- 8 groups and 50 types at the outside. If it doesn't fit on one screen of the picker, the field guys won't use it.

- No type called Misc, Other or General. That is how we got here.

- If nobody above asked for it and we only have a handful, fold it into the nearest type. If it's a normal everyday document and nobody mentioned it (pay apps, RFIs, minutes, photos and so on), it still needs a type.

- Doc Type says what the document IS. Not whose job it is, not what year, not whether it's a draft, not the file format.

## Doc\_Type\_Codes\_Rev2\_2019.pdf

[Open the file](inputs/Doc_Type_Codes_Rev2_2019.pdf) · PDF, 5 KB

```
Document Type Codes  Rev 2  03/18/2019
Page 1
Caliche Ridge Roof & Envelope Consultants, Inc.
Document Type Codes for Project Files
File name: ProjectNo_CODE_number or short description_YYYY-MM-DD. Example: 19-006_FOR_003_2019-10-22.pdf.
Files loaded from the old server (2016 to 2018 jobs) keep their original names.
Code
Document type
Use for
PROP
Proposal
Our fee proposal to a client
PSA
Professional services agreement
Signed agreement with a client
AMD
Amendment
Added services under a PSA
SCA
Subconsultant agreement
Our agreement with a sub
COI
Certificate of insurance
Ours, subs, contractors
INV
Invoice
All invoices
RCA
Roof condition assessment
Assessment report with ratings and recommendations
IRS
Infrared survey
IR moisture scan report
NUC
Nuclear survey
Nuclear gauge moisture report
CORE
Core log
Core cuts: location, plies, moisture, deck
UPL
Uplift test
Bonded uplift (ASTM E907, FM 1-52) and fastener pull tests
WPT
Water penetration test
ASTM E1105, AAMA 501.2, flood test
LAB
Lab report
Asbestos, membrane, sealant, mortar results
DWG
Drawing
Our drawings, any phase
SPEC
Specification
Sections and full sets
CALC
Calculation
Wind, drainage, thermal
EST
Estimate
Construction cost estimate
ADD
Addendum
Issued during bidding
BID
Bid
Bids received from contractors
TAB
Bid tab
Comparison of bids received
SUB
Submittal
Contractor submittals, add “Reviewed” to the name when stamped
RFI
Request for information
Question and response
CO
Change order
Owner-contractor change orders, AIA G701
ASI
Supplemental instructions
Architect/consultant instruction, no cost change
PAY
Pay application
AIA G702/G703
SCH
Schedule
Contractor construction schedule
FOR
Field observation report
Site visit during construction
PL
Punch list
Items to finish or correct
CSC
Substantial completion
AIA G704
WTY
Warranty
NDL and contractor warranties
ASB
As-builts
Record drawings
OM
O&M manual
Operation and maintenance manual
LW
Lien waiver
Conditional/unconditional waivers, G706A
EXP
Expert report
Litigation reports
DEPO
Deposition
Transcripts, exhibits
EVID
Evidence log
Samples and custody
LTR
Letter
Letters in or out
EML
Email
Saved project emails
MTG
Meeting minutes
OAC, precon, prebid, kickoff
PHO
Photos
Photo logs and photo sets
```

## ImportTermSet\_template.csv

[Open the file](inputs/ImportTermSet_template.csv) · CSV table, 1 KB

| Term Set Name | Term Set Description | LCID | Available for Tagging | Term Description | Level 1 Term | Level 2 Term | Level 3 Term | Level 4 Term | Level 5 Term | Level 6 Term | Level 7 Term |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Service Line | Example only - already live. Delete these rows and follow the same pattern. |   | TRUE |   |   |   |   |   |   |   |   |
|   |   | 1033 | FALSE | Work under a design or construction phase agreement | Design and Construction |   |   |   |   |   |   |
|   |   | 1033 | TRUE | Reroof and envelope design through closeout | Design and Construction | Design and CA |   |   |   |   |   |
|   |   | 1033 | FALSE | Evaluation work with no construction phase | Evaluation |   |   |   |   |   |   |
|   |   | 1033 | TRUE | One-time roof or facade condition surveys | Evaluation | Assessment |   |   |   |   |   |
|   |   | 1033 | TRUE | Recurring multi-building programs | Evaluation | Asset Management |   |   |   |   |   |
|   |   | 1033 | TRUE | Claims and litigation support | Evaluation | Forensic |   |   |   |   |   |

## ProjectDocs\_library\_export\_2026-11-09.xlsx

[Open the file](inputs/ProjectDocs_library_export_2026-11-09.xlsx) · Excel workbook, 164 KB

**Sheet: ProjectDocs**

| ID | Name | Doc Type | Project No | Project Name | Client | Service Line | Status | Created | Path |
|---|---|---|---|---|---|---|---|---|---|
| 12 | Proposal - Harwell HS Gym Reroof.docx | Fee Letter - Proposal | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 13 | PSA Harwell HS Gym Reroof signed.pdf | Professional Services Agreement | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 14 | Meeting Minutes Kickoff 2016-04-04.docx | Minutes | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Superseded | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 15 | COI Contractor 2016-04-07.pdf | Other | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA |   | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 16 | Transmittal Owner 2016-04-14.pdf | Correspondence | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 17 | Core Sample Log 01 04-18-16.xlsx | Core Sample | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA |   | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 18 | IR Moisture Survey Roof-1 2016-04-19.pdf | Infrared | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Superseded | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 19 | IMG\_1464.jpg | Photo | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 20 | Lab Results Membrane 05-06-16.pdf | LAB | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA |   | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 21 | Calc Dew-Point 2016-06-03.pdf | Calcs | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Draft | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 22 | Cost Estimate CD 2016-06-13.xlsx | Misc | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 23 | Invoice 01 Harwell HS Gym Reroof 2016-06-13.pdf | Invoice | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Draft | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 24 | Drawings Details-A5 06-27-16.pdf | Drawings | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA |   | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 25 | Spec Section 02-41-19.docx | Specs | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA |   | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 26 | Spec Section 07-52-16.docx | Specs | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA |   | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 27 | Letter Adjuster 2016-07-15.docx | LTR | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 30 | Drawings CD-95pct 2016-07-18.pdf | Plans | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Draft | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 31 | Calc Wind-ASCE7 2016-07-18.pdf | Calcs | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 32 | Design review comments 50pct 2016-07-19.docx | Design Review | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA |   | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 33 | IMG\_2740.jpg | photos | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 34 | Invoice 02 Harwell HS Gym Reroof 08-04-16.pdf | Invoice | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Draft | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 35 | Drawings Roof-Plan 2016-08-05.pdf | Drawings | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 36 | Specifications 07-92-00 2016-08-08.pdf | Specs | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 39 | Cost Estimate DD 08-08-16.xlsx | Estimate | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 40 | Design review comments Peer 2016-08-08.docx | Redlines | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 41 | Meeting Minutes Prebid 2016-08-30.docx | Meeting Minutes | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 42 | Addendum 01 Harwell HS Gym Reroof.pdf | Addenda | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA |   | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 43 | Addendum 02 Harwell HS Gym Reroof.pdf | Addendum | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 44 | Bid Tab Harwell HS Gym Reroof.xlsx | Bid Tab | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 45 | Contractor Bid Tri-Creek-Roofing 2016-09-08.pdf | Bid | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 46 | Contractor Bid Acosta-Sheet-Metal 2016-09-08.pdf | Contractor Bid | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 47 | Contractor Bid Hollis-Roofing 2016-09-08.pdf | Contractor Bid | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 48 | Award Recommendation Harwell HS Gym Reroof.docx | Award Rec | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 49 | Owner-Contractor Agreement Harwell HS Gym Reroof.pdf | Contract | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Draft | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 50 | COI GL-Auto-WC 2016-10-03.pdf | Ins Cert | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 51 | Invoice 03 Harwell HS Gym Reroof 2016-10-03.pdf | INV | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 53 | Meeting Minutes Precon 2016-10-05.docx | MTG | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 54 | Contractor Schedule Lookahead 2016-10-10.pdf | Schedule | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 55 | Transmittal Contractor 2016-10-13.pdf | Correspondence | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 56 | Submittal 001 Sample-Warranty 2016-10-17.pdf | Submittal | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA |   | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 57 | Photos Before 2016-10-17.pdf | Photos | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA |   | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 58 | Submittal 001 Sample-Warranty Reviewed 2016-10-24.pdf | Stamped Submittal | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 59 | Submittal 002 Tapered-Layout 2016-10-24.pdf | SUB | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 60 | Submittal 003 Fasteners 2016-10-24.pdf | Product Data | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 63 | Submittal 004 Insulation 2016-10-25.pdf | Submittal | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 66 | RFI 001 10-28-16.pdf | CA Docs | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 67 | Submittal 003 Fasteners Reviewed 2016-10-31.pdf | Submittal | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 68 | Submittal 005 Insulation 2016-10-31.pdf | Submittal | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 69 | Meeting Minutes OAC 2016-11-02.docx | Minutes | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 70 | Submittal 004 Insulation Reviewed 2016-11-03.pdf | Reviewed Submittal | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA |   | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 71 | RFI 002 2016-11-10.pdf | RFIs | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Superseded | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 74 | Field Observation Report 001 2016-11-17.docx | FOR | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA |   | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 75 | AddSvc 01 - Harwell ISD.pdf | Change Order | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 76 | Field Observation Report 002 2016-11-28.docx | Field Report | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA |   | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 77 | Invoice 04 Harwell HS Gym Reroof 2016-11-28.pdf | Billing | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 78 | Meeting Minutes OAC 11-30-16.docx | Meeting Minutes | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA | Final | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 79 | Field Observation Report 003 2016-12-09.docx | Field Report | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA |   | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 80 | Pay App 01 12-13-16.pdf | Pay Application | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA |   | 2019-04-08 | sites/projects/ProjectDocs/16-009 |
| 82 | Observation Report 004 2016-12-19.pdf | FOR | 16-009 | Harwell HS Gym Reroof | Harwell ISD | Design and CA |   | 2019-04-08 | sites/projects/ProjectDocs/16-009 |

… (2,606 more rows in the original file)

## site\_search\_queries\_2026-08-10\_to\_2026-11-06.csv

[Open the file](inputs/site_search_queries_2026-08-10_to_2026-11-06.csv) · CSV table, 2 KB

| Query | Searches | Results Returned |
|---|---|---|
| blackland county | 59 | 293 |
| colvin creek | 45 | 330 |
| for | 43 | 163 |
| reviewed submittal | 40 | 109 |
| observation report | 39 | 129 |
| invoice | 37 | 135 |
| 25-012 | 34 | 91 |
| natatorium | 33 | 90 |
| 26-003 | 31 | 67 |
| oac | 29 | 75 |
| rfi | 28 | 101 |
| warranty | 28 | 66 |
| rca | 27 | 63 |
| g701 | 23 | 0 |
| parmer | 23 | 147 |
| 25-019 | 22 | 36 |
| g704 | 22 | 0 |
| lamar lofts | 22 | 38 |
| cut sheet | 21 | 0 |
| proposal | 21 | 38 |
| psa | 21 | 48 |
| drawings | 20 | 59 |
| submittal | 20 | 191 |
| acord | 19 | 0 |
| addendum | 19 | 28 |
| bulletin | 19 | 0 |
| core | 19 | 41 |
| request for information | 19 | 0 |
| sandoval | 19 | 156 |
| shops | 19 | 0 |
| courthouse | 18 | 93 |
| lab results | 18 | 20 |
| pay app | 18 | 75 |
| project manual | 18 | 0 |
| walkthrough list | 18 | 0 |
| 24-026 | 17 | 97 |
| asbestos | 17 | 25 |
| chain of custody | 17 | 0 |
| change order | 17 | 42 |
| draw request | 17 | 0 |
| inspection report | 17 | 0 |
| tapered | 17 | 37 |
| lien waiver | 16 | 19 |
| specs | 16 | 31 |
| bid tab | 15 | 22 |
| estimate | 15 | 30 |
| o&amp;m manual | 15 | 16 |
| photos | 15 | 66 |
| award recommendation | 14 | 21 |
| hose test | 14 | 0 |
| punch list | 14 | 29 |
| wind calc | 14 | 11 |
| amendment | 13 | 12 |
| coi | 13 | 68 |
| meeting minutes | 13 | 81 |
| substantial completion | 13 | 14 |
| drone | 12 | 17 |
| infrared | 12 | 14 |
| lien release | 12 | 0 |

… (55 more rows in the original file)
