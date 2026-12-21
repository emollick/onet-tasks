# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CEC-FP-03\_File\_Plan\_Rev4.docx

[Open the file](inputs/CEC-FP-03_File_Plan_Rev4.docx) · Word document, 40 KB

#### File Plan and Classification Scheme

Campau Environmental Consultants, LLC Document CEC-FP-03 Revision 4 Effective January 12, 2026 Owner: Operations Manager

Use this plan for anything going into DocVault, whether born digital or scanned.

##### 1. What is one document

**1.1** One row per document. A document is what was issued, signed, filed or kept as one thing, together with the pages bound into it or numbered with it.

**1.2** Enclosures and email attachments that can stand by themselves get their own row. Put the row number of the covering letter or email in ParentRow.

**1.3** A lab report includes the chain of custody that came back inside it. A field copy of a chain of custody is a field record.

**1.4** Put stray pages back. Pages lists scan pages in reading order, for example 41-43,67,44.

**1.5** A copy that carries handwriting or marks the other copy does not is its own document. An identical copy is a duplicate: give it a row, set Disposition to DUP and put the row of the kept copy in ParentRow. Each issued revision is its own document.

**1.6** Folder tabs and blank sheets get no row.

**1.7** If pages are missing, index what is there and say so in Note.

##### 2. Function: record series

The series says what work produced the record. It does not change because a record was found in another folder. Default levels are where you start, not where you must end.

| **Series** | **Name**                         | **Holds**                                                                                                                            | **Default level** |
|------------|----------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|-------------------|
| AD-10      | Company organization             | Formation papers, State filings, licenses of the firm                                                                                | L2                |
| AD-20      | Insurance                        | Policies, certificates                                                                                                               | L2                |
| AD-30      | Marketing                        | Brochures, qualifications, web copy                                                                                                  | L1                |
| FN-10      | Payables and receivables         | Invoices from vendors (L2) and to clients (L3)                                                                                       | L2 / L3           |
| HR-10      | Personnel                        | Offers, pay, reviews, tax and deposit forms, separations                                                                             | L4-PII            |
| HR-20      | Work authorization               | Forms I-9 and copies kept with them                                                                                                  | L4-PII            |
| HR-30      | DOT drug and alcohol testing     | Part 40 and Part 382 records                                                                                                         | L4-MED            |
| HR-40      | Workers' compensation            | Injury reports and claims, by person                                                                                                 | L4-PII,MED        |
| HR-50      | Leave and accommodation          | FMLA and ADA records                                                                                                                 | L4-MED            |
| LG-10      | Legal matters                    | Engagement of and correspondence with outside counsel, hold notices, claims. Technical work done for counsel stays in its PR series. | L4-LEG            |
| PR-10      | Proposals and contracts          | Proposals, agreements, change orders                                                                                                 | L3                |
| PR-20      | Project correspondence           | Letters and email with clients and others outside the agencies                                                                       | L3                |
| PR-30      | Field records                    | Logs, notebooks, sketches, field chains of custody                                                                                   | L3                |
| PR-40      | Laboratory data                  | Lab reports on client projects                                                                                                       | L3                |
| PR-50      | Deliverables                     | Reports issued to the client                                                                                                         | L3                |
| PR-55      | Working drafts                   | Drafts, and forms prepared but not used                                                                                              | L3                |
| PR-60      | Agency file                      | Filings with, and letters, referrals and notices from, government agencies                                                           | L1                |
| PR-70      | Reference material from others   | Reports, drawings and plans prepared by others                                                                                       | L3                |
| QA-10      | Equipment                        | Calibration, service and maintenance of instruments                                                                                  | L2                |
| QA-20      | Personnel accreditation          | State asbestos and lead accreditations and certifications                                                                            | L2                |
| SH-10      | Employee medical records         | As defined in 29 CFR 1910.1020(c). Campau employees only.                                                                            | L4-MED            |
| SH-20      | Employee exposure records        | As defined in 29 CFR 1910.1020(c). Campau employees only. Takes precedence over PR-40.                                               | L2                |
| SH-30      | Safety programs and training     | Written programs, training certificates, respirator program records that are not SH-10                                               | L2                |
| SH-40      | Injury and illness recordkeeping | OSHA 300, 300A and 301                                                                                                               | L2                |

##### 3. Security level

[TABLE]

**3.1** The level follows what the document says and how it came to exist. A stamp, header or subject line is evidence, not the answer. Where the two disagree, assign the level the facts support and say so in Note.

**3.2** The most sensitive page sets the level of the whole document.

**3.3** When a document has been filed with a public agency, an identical copy of it, or of anything filed with it, is also L1.

**3.4** Do not go higher than the facts need. Staff have to be able to work.

##### 4. Index fields

| **Field**   | **Rule**                                                                                                                                                                                        |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Title       | Up to 80 characters. Say what it is so that a colleague can tell it from its neighbors.                                                                                                         |
| DocDate     | Date issued or signed, YYYY-MM-DD. Agreements: last signature. Logs: last entry. Never the date received, faxed or scanned. If undated, use the best supported date and give the basis in Note. |
| ProjectNo   | Current CEC number from the Project Register. Blank if the record does not belong to a project.                                                                                                 |
| SubjectID   | Employee number, for HR, SH and QA-20 records about one Campau employee. Otherwise blank.                                                                                                       |
| Version     | Final, Draft, Executed, Unsigned, Original (field records), Superseded, Annotated, Copy.                                                                                                        |
| HoldID      | Number of any open legal hold that covers the record, at any level and with any Disposition.                                                                                                    |
| Disposition | IMPORT, or DUP (duplicate), NONREC (not a company record), QUAR (should not be loaded until someone decides).                                                                                   |
| Note        | Anything the next person needs: conflicts, inferred dates, missing pages.                                                                                                                       |

##### 5. Paper after scanning

Paper for IMPORT rows goes to off-site storage until the load is checked. Duplicates, blank sheets and folder tabs may be shredded. A legal hold suspends disposal of everything it covers.

## DocVault\_Import\_Template.xlsx

[Open the file](inputs/DocVault_Import_Template.xlsx) · Excel workbook, 6 KB

**Sheet: Index**

| Row | ScanFile | Pages | Title | Series | Level | Codes | DocDate | ProjectNo | SubjectID | Version | ParentRow | HoldID | Disposition | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Lists**

| ScanFile | Series | Level | Codes | Version | Disposition | HoldID |
|---|---|---|---|---|---|---|
| 1 | AD-10 | L1 | MED | Final | IMPORT | LH-2026-02 |
| 2 | AD-20 | L2 | PII | Draft | DUP |   |
|   | AD-30 | L3 | LEG | Executed | NONREC |   |
|   | FN-10 | L4 | SEC | Unsigned | QUAR |   |
|   | HR-10 |   |   | Original |   |   |
|   | HR-20 |   |   | Superseded |   |   |
|   | HR-30 |   |   | Annotated |   |   |
|   | HR-40 |   |   | Copy |   |   |
|   | HR-50 |   |   |   |   |   |
|   | LG-10 |   |   |   |   |   |
|   | PR-10 |   |   |   |   |   |
|   | PR-20 |   |   |   |   |   |
|   | PR-30 |   |   |   |   |   |
|   | PR-40 |   |   |   |   |   |
|   | PR-50 |   |   |   |   |   |
|   | PR-55 |   |   |   |   |   |
|   | PR-60 |   |   |   |   |   |
|   | PR-70 |   |   |   |   |   |
|   | QA-10 |   |   |   |   |   |
|   | QA-20 |   |   |   |   |   |
|   | SH-10 |   |   |   |   |   |
|   | SH-20 |   |   |   |   |   |
|   | SH-30 |   |   |   |   |   |
|   | SH-40 |   |   |   |   |   |

## DocVault\_import\_notes.txt

[Open the file](inputs/DocVault_import_notes.txt) · text, 1 KB

```
DOCVAULT ONLINE 8.2 - BULK IMPORT, NOTES FOR ADMINISTRATORS
(saved from the vendor help pages, 3 Aug 2026)

1. FILE
   Use the Index sheet of the import template. Keep the column names and order. One row per
   document. Row is a whole number from 1 with no gaps and runs on across both scan files.

2. FIELDS
   ScanFile     1 or 2, for Long_Boxes_Scan_1.pdf or Long_Boxes_Scan_2.pdf.
   Pages        PDF page numbers, not the numbers printed on the sheets. Ranges and single
                pages, separated by commas, no spaces: 12-14,31,15. The stored image is built
                in the order you list.
   Level        One per row. DocVault cannot give pages of one document different levels.
   Codes        Needed for L4, otherwise blank. More than one: separate with a comma.
   DocDate      YYYY-MM-DD as text or as an Excel date. Partial dates are rejected.
   ProjectNo    Must exist in the project table. Legacy numbers are rejected.
   ParentRow    Row number in the same file.
   Rows marked DUP, NONREC or QUAR are read into the index log but no image is stored.

3. SEARCH AND SECURITY
   Every index column is searchable, and search results show every column to all licensed users.
   Level and Codes decide who can open the image.

4. RENDITIONS
   A second PDF made from some of the pages of a stored document can be loaded later as its
   own row, with its own Level, and linked to the first through ParentRow.

5. LIMITS
   Title 80 characters. Note 250 characters. 5,000 rows per file.
```

## Hold\_Notice\_LH-2026-02.eml

[Open the file](inputs/Hold_Notice_LH-2026-02.eml) · email, 2 KB

```
From: Martha Nakamura <mnakamura@griswoldstreetlaw.com>
To: Heather Huang <hhuang@campau-env.com>
Cc: Tiffany Romero <tromero@campau-env.com>
Date: Wed, 22 Jul 2026 16:08:41 -0400
Subject: Legal hold LH-2026-02 - Lyndon Avenue

Heather,

The residents behind the Lyndon Avenue plant have sued our client KPW Surface
Technologies in Wayne County Circuit Court. Campau must keep the records below.
Please treat this as hold LH-2026-02.

1. Every record that concerns the Property and that Campau created or received on or
   after January 1, 2016, whoever the client was and whatever it was for. Contracts and
   invoices count. "The Property" is the land and all buildings on City of Detroit tax
   parcel 22014871-9, the former Kessler plating complex at 7214 Lyndon Avenue.

2. For each Campau employee who did field work at the Property: the training,
   accreditation, respirator fit test and respirator medical clearance records that were
   in force on the days that person was there, whatever the date of the record.

3. For each Campau instrument used at the Property: the calibration and service records
   that cover the days it was used there.

The suit is about this one parcel. KPW's other plant is not part of it, and I do not want
more of your staff's personal files on hold than items 2 and 3 call for.

Nothing covered by this hold may be thrown away until I release it in writing. Send me
questions, please, not guesses.

Martha Nakamura
Griswold Street Law Group PLLC
615 Griswold Street, Suite 1420, Detroit, Michigan 48226
```

## Long\_Boxes\_Scan\_1.pdf

[Open the file](inputs/Long_Boxes_Scan_1.pdf) · PDF, 1.6 MB

```
--- page 1 of 109 ---
PENDAFLEX  1/3 CUT  LETTER

--- page 2 of 109 ---
STATE OF MICHIGAN
DEPARTMENT OF ENVIRONMENTAL QUALITY
SOUTHEAST MICHIGAN DISTRICT OFFICE - WARREN
January 14, 2016
Mr. Alan Long
Campau Environmental Consultants, LLC
2840 Bagley Street
Detroit, Michigan 48216
SUBJECT: Freedom of Information Act Request No. 0214-16
Facility ID 00-013377, 7214 Lyndon Avenue, Detroit
This letter responds to your request dated January 7, 2016, received in this office on January 8, 2016, for storage
tank records for the facility named above. Your request is granted.
One responsive record was located and is enclosed: the closure report for one 2,000-gallon gasoline underground
storage tank, dated August 14, 1998 (3 pages). No other responsive records were found for this address. No portion
of the record has been withheld.
The fee of $11.40 has been received. Facility files may also be reviewed in person at the district office by
appointment.
Sincerely,
FOIA Liaison, Remediation and Redevelopment Division
Enclosure

--- page 3 of 109 ---
DOWNRIVER TANK SERVICE CO.
Wyandotte, Michigan
CLOSURE REPORT   1
August 14, 1998
UNDERGROUND STORAGE TANK CLOSURE REPORT
Kessler Plating Works, 7214 Lyndon, Detroit, Wayne County
Facility ID 00-013377
Owner
Kessler Plating Works, Inc.
Tank
One (1) 2,000 gal. bare steel, gasoline, installed approx.
1966
Location
East of main shop, 22 ft off alley
Removed
July 28, 1998
Contractor lic.
Cert. UST professional, number on file
The tank was emptied, purged and lifted on July 28, 1998. The tank was observed to
have moderate pitting on the bottom third. No holes were observed. The fire inspector
was present for the lift. Stained soil was not observed in the excavation walls. A
slight odor was noted at the fill end.
The excavation measured 18 ft by 12 ft by 9 ft deep. Groundwater was not encountered.
The excavation was backfilled with clean sand the same day.

--- page 4 of 109 ---
DOWNRIVER TANK SERVICE CO.
Wyandotte, Michigan
CLOSURE REPORT   2
VERIFICATION SAMPLING
Five soil samples were collected on July 28, 1998, and analyzed for BTEX. Results in
micrograms per kilogram (ug/kg):
Sample
Location
Benzene
Toluene
Ethylbenzene
Xylenes
KS-1
North wall, 7 ft
<10
<10
<10
<30
KS-2
South wall, 7 ft
<10
14
<10
<30
KS-3
East wall, 7 ft
<10
<10
<10
<30
KS-4
West wall, 7 ft
<10
<10
<10
<30
KS-5
Floor, fill end, 9 ft
22
61
18
94
All results are below the Tier 1 levels in use at the date of this report.

--- page 5 of 109 ---
DOWNRIVER TANK SERVICE CO.
Wyandotte, Michigan
CLOSURE REPORT   3
CONCLUSION
Based on the field observations and laboratory results, no further work is
recommended and closure of Facility ID 00-013377 is requested.
Project Supervisor
Date

--- page 6 of 109 ---
CAMPAU ENVIRONMENTAL CONSULTANTS, LLC
2840 Bagley Street, Detroit, Michigan 48216   (313) 555-0142
Page 1 of 2
December 4, 2015
Commercial Credit Department
Wolverine Shores Bank
400 West Fort Street
Detroit, Michigan 48226
RE: Proposal for Phase I Environmental Site Assessment
Kessler Plating Works, Inc., 7214 Lyndon Avenue, Detroit
Campau Proposal 15-166 / Project 16-008
Campau Environmental Consultants, LLC (Campau) is pleased to offer this proposal to Wolverine Shores Bank
(Bank) for a Phase I Environmental Site Assessment of the above property. We understand that the Bank is
considering a $1,850,000 refinancing of the borrower's real estate loan and that the Bank, not the borrower, is our
client.
Scope of Services
The assessment will follow ASTM Practice E1527-13 and will consist of a records review, a site reconnaissance,
interviews with the owner and occupants, and a written report. No sampling is included. The records review will
include a request to the Michigan Department of Environmental Quality (MDEQ) under the Freedom of
Information Act for any underground storage tank files.
Schedule and Fee
We will issue the report within four weeks of authorization. The lump sum fee is $2,850, invoiced on delivery.
Agency copy charges are passed through at cost.
Reliance and Confidentiality
The report is prepared for the exclusive use of the Bank. Campau will hold the report, and information the borrower
gives us, in confidence and will not release either to others without the Bank's written consent, except as law
requires.

--- page 7 of 109 ---
Wolverine Shores Bank - Phase I ESA
December 4, 2015
Page 2 of 2
Authorization
If this proposal is acceptable, please sign below and return one copy. The terms on the reverse of our standard rate
sheet (Form T-3, rev. 2014) apply.
Alan Long, Principal
Date
ACCEPTED for Wolverine Shores Bank:
Vice President, Commercial Credit
Date
Fee item
Basis
Amount
Phase I ESA
Lump sum
$2,850.00
MDEQ FOIA copies
At cost
est. $40.00
Additional copies of report
Each
$35.00

--- page 8 of 109 ---
CAMPAU ENVIRONMENTAL CONSULTANTS, LLC
2840 Bagley Street, Detroit, Michigan 48216   (313) 555-0142
Page 1 of 5
Prepared for Wolverine Shores Bank
PHASE I ENVIRONMENTAL SITE ASSESSMENT
Kessler Plating Works, Inc.
7214 Lyndon Avenue
Detroit, Wayne County, Michigan
Prepared for:
Wolverine Shores Bank
Commercial Credit Department
Campau Project 16-008
January 29, 2016
Appendices A through F (site photographs, Sanborn maps, interview records, database report) are on the compact disc in the back
pocket.

--- page 9 of 109 ---
Phase I ESA - 7214 Lyndon Avenue
Project 16-008
Page 2 of 5
Prepared for Wolverine Shores Bank
1.0 Summary
Campau Environmental Consultants, LLC performed this Phase I Environmental Site Assessment in general
conformance with ASTM Practice E1527-13. This assessment has revealed evidence of the following recognized
environmental conditions (RECs):
1. Use of a vapor degreaser in the southeast corner of the main shop from about 1958 until 2004, with solvent
odor noted on January 11, 2016.
2. A wet-floored pit beneath plating line 3, with a sump whose discharge point the owner could not confirm.
3. Damaged hexavalent chromium plating tank linings reported by plant staff in 2009.
A former 2,000-gallon gasoline tank, removed in 1998 and closed with the MDEQ, is considered a historical REC.
2.0 Property Description
The Property is one parcel of 2.31 acres, City of Detroit tax parcel 22014871-9. It is improved with two buildings.
The Main Shop (41,200 square feet, 1951, enlarged 1964) holds the plating operation and is addressed 7214
Lyndon Avenue. The North Building (12,600 square feet, 1938) faces the side street and carries its own address,
14480 Ilene Street. Kessler Plating Works, Inc. owns both. It leases the North Building to a cold storage tenant.
The Property is zoned M2. Adjoining uses are residential to the east across a public alley, and light industrial on the
other sides.

--- page 10 of 109 ---
Phase I ESA - 7214 Lyndon Avenue
Project 16-008
Page 3 of 5
Prepared for Wolverine Shores Bank
3.0 Records Review
Source
Search distance
Property listed
Other sites
Federal NPL
1.0 mile
No
0
Federal RCRA generators
Property and adjoining
Yes (LQG)
1
State Part 201 sites
1.0 mile
No
6
State registered UST
0.25 mile
Yes (closed)
4
State leaking UST
0.5 mile
No
9
Brownfield / BEA records
0.5 mile
No
3
City directories list the Property as Kessler Plating Works from 1953 to the present. The 1929 Sanborn map shows
the land vacant, except for a coal yard shed along Ilene Street. The 1951 map shows the Main Shop under
construction and the North Building labeled "Ice & Cold Stge."
4.0 Site Reconnaissance
The site was visited on January 11, 2016 by Alan Long and Alexander Franklin of Campau, escorted by the plant
manager. The weather was clear and 14 degrees F. Four plating lines were operating. Eleven labeled drums were
stored on pallets without secondary containment. A strip of stressed vegetation about 30 feet long was seen along
the alley fence on the east side.

--- page 11 of 109 ---
Phase I ESA - 7214 Lyndon Avenue
Project 16-008
Page 4 of 5
Prepared for Wolverine Shores Bank
5.0 Interviews
The plant manager, employed at the Property since 1994, stated that the degreaser used trichloroethylene and was
removed in 2004. He had no knowledge of spills. He stated that the pit sump was "pumped when needed" and that
floor drains lead to the pretreatment system. Plans confirming this were not available.
6.0 Data Gaps
The North Building was viewed from the loading dock only, since the tenant was not present. In our opinion this
gap is not significant to the conclusions. Building materials were not assessed for asbestos, which is outside ASTM
E1527-13. Damaged pipe insulation was seen in the North Building and an asbestos survey is suggested.
7.0 Findings and Opinion
In our opinion the degreaser and pit are RECs that merit subsurface investigation before the Bank relies on the real
estate as collateral. A Phase II investigation consisting of six soil borings and soil gas points near the southeast
corner and the alley fence would be a reasonable first step. Our opinion of cost is $18,000 to $24,000.

--- page 12 of 109 ---
Phase I ESA - 7214 Lyndon Avenue
Project 16-008
Page 5 of 5
Prepared for Wolverine Shores Bank
8.0 Signatures of Environmental Professionals
We declare that, to the best of our professional knowledge and belief, we meet the definition of environmental
professional in 40 CFR 312.10 and have developed and performed the all appropriate inquiries in conformance with
40 CFR Part 312.
Alan Long, Principal
Date
Alexander Franklin, Project Scientist
Date
9.0 Limitations
This report is for the exclusive use of Wolverine Shores Bank. Under ASTM E1527-13, certain components must
be updated if more than 180 days pass before the transaction. No other party may rely on this report without the
written consent of Campau and the Bank.

--- page 13 of 109 ---


--- page 14 of 109 ---


--- page 15 of 109 ---
CAMPAU ENVIRONMENTAL CONSULTANTS, LLC
2840 Bagley Street, Detroit, Michigan 48216   (313) 555-0142
Page 1 of 5
December 1, 2017
ASBESTOS BUILDING SURVEY REPORT
Site
7214 Lyndon Avenue, Detroit (Main Shop and North Building)
Client
Kessler Plating Works, Inc.
Inspector
Duane Duncan, Michigan Accredited Asbestos Inspector A41877
1. Introduction
Campau surveyed the site for asbestos-containing material (ACM) on November 14 and 15, 2017. The survey
supports planned roof and piping repairs. Suspect materials were grouped into homogeneous areas (HA) and
sampled following the method in 40 CFR 763.86. Bulk samples were analyzed by Huron Analytical
Laboratories by polarized light microscopy (PLM), EPA/600/R-93/116, report HAL-17-3318.
2. Summary
Ten homogeneous areas were sampled. Eight contain more than one percent asbestos. Significantly
damaged pipe insulation above the North Building dock should be repaired or removed before anyone works
in the area.

--- page 16 of 109 ---
Asbestos Building Survey
Project 17-112
Page 2 of 5
3. Results - Main Shop
HA
Material
Location
Quantity
Condition
Result
1
9" x 9" floor tile, tan
Main Shop offices
1,140 sq ft
Good
Chrysotile 4%
2
Black mastic under HA 1
Main Shop offices
1,140 sq ft
Good
Chrysotile 6%
3
Tank insulation, block
Line 2 rinse tank
85 sq ft
Damaged
Amosite 15%
4
2 x 4 ceiling tile
Main Shop offices
2,300 sq ft
Good
None detected
5
Drywall joint compound
Lunch room
600 sq ft
Good
None detected
Floor tile and mastic are Category I nonfriable material in good condition. The block insulation on the Line 2
rinse tank is friable. Access panels on tanks 1, 3 and 4 were welded shut; insulation under them is presumed
to contain asbestos.

--- page 17 of 109 ---
Asbestos Building Survey
Project 17-112
Page 3 of 5
4. Assessment method
Each ACM was assessed for condition, accessibility and potential for disturbance. "Significantly damaged"
means that damage covers 10 percent or more of the surface if distributed, or 25 percent or more if localized.
Each sample was double-bagged, labeled with a unique number and recorded on a chain of custody.
Regulated areas must be posted and the building owner must tell contractors and tenants about the presence,
location and quantity of ACM under 29 CFR 1926.1101(k).

--- page 18 of 109 ---
Asbestos Building Survey
Project 17-112
Page 5 of 5
6. Recommendations
1. Clean up debris and remove HA 6 and HA 7 in the near term. Opinion of cost $9,500 to $13,000.
2. Repair the rinse tank insulation (HA 3) or remove it during the next shutdown.
3. Manage the remaining materials in place under a written operations and maintenance plan.
4. Notify the State at least ten working days before removing more than 260 linear feet or 160 square feet of
regulated material.
Duane Duncan, Asbestos Inspector A41877
Date
Alan Long, Principal
Date

--- page 19 of 109 ---
CAMPAU FIELD LOG
Sheet 2 of 2
Project no.
Site
Date
Staff

--- page 20 of 109 ---
CAMPAU FIELD LOG
Sheet 1 of 2
Project no.
Site
Date
Staff

--- page 21 of 109 ---
HURON ANALYTICAL LABORATORIES, INC.
1190 Research Park Drive, Ann Arbor, MI 48108  (734) 555-0177
Report HAL-17-3318
Page 1 of 2
Results relate only to the items tested. Report may not be reproduced except in full.
Client
Campau Environmental Consultants, LLC
Project
17-112 Kessler
Received
11/16/2017
Reported
11/22/2017
Method
PLM EPA/600/R-93/116
Sample
Description
Asbestos
Non-asbestos
17-112-01
Tan floor tile
Chrysotile 4%
Binder 96%
17-112-02
Black mastic
Chrysotile 6%
Tar 94%
17-112-03
Gray block insulation
Amosite 15%
Binder 85%
17-112-04
White ceiling tile
None detected
Cellulose 60%
17-112-05
White joint compound
None detected
Calcite 99%
17-112-06
Gray air-cell
Chrysotile 60%
Cellulose 40%
17-112-07
Gray mud
Chrysotile 12%
Binder 88%
17-112-08
Brown adhesive
Chrysotile 3%
Cork 10%
17-112-09
Black tar
Chrysotile 8%
Tar 92%
17-112-10
Gray cement panel
Chrysotile 20%
Cement 80%
Authorized by:
Laboratory Director

--- page 22 of 109 ---
HURON ANALYTICAL LABORATORIES, INC.
1190 Research Park Drive, Ann Arbor, MI 48108  (734) 555-0177
Report HAL-17-3318
Page 2 of 2
Results relate only to the items tested. Report may not be reproduced except in full.
CHAIN OF CUSTODY (returned with report)
Sampler
Duane Duncan
Collected
11/14/17 - 11/15/17
Turnaround
5 day
Samples
10 bulk, sealed bags
Relinquished by
Date / time
Received by
Date / time
11/16/17 08:40
11/16/17 11:15

--- page 23 of 109 ---
CAMPAU ENVIRONMENTAL CONSULTANTS, LLC
2840 Bagley Street, Detroit, Michigan 48216   (313) 555-0142
INVOICE
Invoice no.
17-1129
Date
December 8, 2017
Project
17-112
Bill to
Kessler Plating Works, Inc., 7214 Lyndon Avenue, Detroit
Description
Qty
Amount
Asbestos building survey, lump sum
1
$3,400.00
PLM analysis, 10 samples at $14.00
10
$140.00
Lift rental, pass-through
1
$265.00
TOTAL DUE
$3,805.00
Payment terms net 30 days.

--- page 24 of 109 ---
Tiffany Romero
From:
Tiffany Romero <tromero@campau-env.com>
Sent:
Monday, June 3, 2019 2:31 PM
To:
Alexander Franklin <afranklin@kpwsurface.com>
Cc:
Martha Nakamura <mnakamura@griswoldstreetlaw.com>
Subject:
PRIVILEGED - September monitoring round, PO 4471
Alex,
For the fall chromium round under PO 4471 we are looking at Tuesday, September 10, first shift. Andrea will
need a parking pass, a badge for the plating floor, and five volunteers from lines 1 to 4, the same jobs as in
March.
Please tell the shift lead that pumps go on at 6:45 and come off at 2:45. Fee is the same as March, $2,950.
Tiffany
1

--- page 25 of 109 ---
Campau Environmental
2840 Bagley Street, Detroit MI 48216
313.555.0142   campau-env.com
Page 1 of 3
KPW purchase order 4471
April 2, 2019
EMPLOYEE EXPOSURE MONITORING: HEXAVALENT CHROMIUM
Client
KPW Surface Technologies
Attention
Alexander Franklin, Environmental Manager
Site
7214 Lyndon Avenue, Detroit
Sampled
March 12, 2019, by Andrea Walker
Purpose
KPW retains Campau to measure employee exposure to hexavalent chromium twice a year, as its compliance
program under 29 CFR 1910.1026 and the matching MIOSHA rule requires. The action level is 2.5
micrograms per cubic meter (ug/m3) and the permissible exposure limit is 5 ug/m3, both as 8-hour averages.
Summary
Two of five employees were above the action level. None was above the permissible exposure limit.

--- page 26 of 109 ---
Chromium Exposure Monitoring
Project 19-031
Page 2 of 3
KPW purchase order 4471
Results
Employee
Job
Minutes
Volume (L)
8-hr TWA ug/m3
Alexander Franklin
Environmental manager, rounds
455
910
0.4
Plater 1
Line 1 operator
471
942
1.9
Plater 2
Line 2 operator
468
936
3.6
Plater 3
Line 3 operator
462
924
2.2
Helper
Tank additions
470
940
2.8
Samples were collected on PVC filters at 2 liters per minute and analyzed by OSHA Method ID-215. Pumps:
GilAir-5 s/n 20170418-03, -05, -06, -08 and -11. Pumps were calibrated before and after use and changed by
less than 5 percent.
Each employee named must be told his or her own result in writing within 15 working days of KPW receiving
this report.

--- page 27 of 109 ---
Chromium Exposure Monitoring
Project 19-031
Page 3 of 3
KPW purchase order 4471
Recommendations
1. Repair the lip exhaust on line 2, which measured 60 percent of design airflow.
2. Continue half-mask respirators for tank additions.
3. Repeat monitoring in six months.
Andrea Walker, Industrial Hygienist
Tiffany Romero, Senior Project Manager

--- page 28 of 109 ---
Tiffany Romero
From:
Martha Nakamura <mnakamura@griswoldstreetlaw.com>
Sent:
Wednesday, March 20, 2019 4:52 PM
To:
Tiffany Romero <tromero@campau-env.com>
Subject:
Lyndon - borings
Tiffany,
Thanks for the call Monday. Letter to follow but please go ahead and line up the driller.
Six locations is fine. I would put two on the alley side even though it is the expensive part, because that is
where the neighbors will say it went. If the alley numbers are bad I want to know before anybody else at KPW
does, so please report to me and not to the plant.
On the indoor air piece: wait until we have soil. I need to think through what we have to do with the numbers
once we have them.
Martha
1

--- page 29 of 109 ---
HURON ANALYTICAL LABORATORIES, INC.
1190 Research Park Drive, Ann Arbor, MI 48108  (734) 555-0177
Report HAL-19-2207
Page 1 of 3
Results relate only to the items tested. Report may not be reproduced except in full.
Client
Campau Environmental Consultants, LLC
Project
19-063L
Received
04/11/2019
Reported
04/24/2019
Methods
SW-846 8260C, 7196A
Seven soil samples were received intact at 3.1 deg C. Holding times were met. Surrogate
recoveries were within limits except as flagged.
Flags: J = estimated D = reported from dilution U = not detected at the limit shown
Laboratory Director

--- page 30 of 109 ---
HURON ANALYTICAL LABORATORIES, INC.
1190 Research Park Drive, Ann Arbor, MI 48108  (734) 555-0177
Report HAL-19-2207
Page 2 of 3
Results relate only to the items tested. Report may not be reproduced except in full.
VOLATILE ORGANICS, ug/kg dry weight
Sample
Trichloroethylene
cis-1,2-DCE
Vinyl chloride
Tetrachloroethylene
SB-1 (6-7)
1,900
210
40 U
55 U
SB-2 (3-4)
2,450 D
180
40 U
55 U
SB-3 (3-4)
4,100 D
3,300 D
120 J
71 J
SB-3 (7-8)
9,700 D
1,150
64 J
55 U
SB-4 (3-4)
640
92
40 U
55 U
SB-5 (4-5)
50 U
50 U
40 U
55 U
SB-6 (2-3)
50 U
50 U
40 U
55 U
HEXAVALENT CHROMIUM, mg/kg dry weight
Sample
Cr VI
SB-1 (6-7)
0.8 U
SB-2 (3-4)
1.1
SB-3 (3-4)
0.8 U
SB-3 (7-8)
0.8 U
SB-4 (3-4)
0.8 U
SB-5 (4-5)
0.8 U
SB-6 (2-3)
37

--- page 31 of 109 ---
HURON ANALYTICAL LABORATORIES, INC.
1190 Research Park Drive, Ann Arbor, MI 48108  (734) 555-0177
Report HAL-19-2207
Page 3 of 3
Results relate only to the items tested. Report may not be reproduced except in full.
CHAIN OF CUSTODY (returned with report)
Sampler
Andrea Walker
Samples
7 soil
Temperature
3.1 C
Seals
Intact
QC item
Result
Limits
Method blank, TCE
ND
< 50
LCS recovery, TCE
97%
75 - 125
MS / MSD RPD, TCE
11%
< 20
LCS recovery, Cr VI
94%
80 - 120

--- page 32 of 109 ---
GRISWOLD STREET LAW GROUP PLLC
615 Griswold Street, Suite 1420, Detroit, Michigan 48226
March 29, 2019
Tiffany Romero
Campau Environmental Consultants, LLC
2840 Bagley Street
Detroit, Michigan 48216

… (the rest is in the original file)
```

## Long\_Boxes\_Scan\_2.pdf

[Open the file](inputs/Long_Boxes_Scan_2.pdf) · PDF, 711 KB

```
--- page 1 of 54 ---
PENDAFLEX  1/3 CUT  LETTER

--- page 2 of 54 ---
EMPLOYMENT ELIGIBILITY VERIFICATION
Department of Homeland Security, U.S. Citizenship and Immigration Services Form I-9
Section 1. Employee Information and Attestation
Last name
First name
Date of birth
U.S. Social Security number
Duncan
Duane
06/17/1991
987-65-4322
[X] A citizen of the United States [ ] A noncitizen national [ ] A lawful permanent resident [ ] An alien authorized
to work
Duane Duncan, Employee
Date
Section 2. Employer Review and Verification
List A
List B
List C
Driver license, State of Michigan
No. D 525 117 204 455
Expires 06/17/2019
Social Security card
No. 987-65-4322
First day of employment: 02/15/2016
Alan Long, Employer representative
Date

--- page 3 of 54 ---
COPIES OF DOCUMENTS PRESENTED
MICHIGAN  DRIVER LICENSE
photo
DUANE DUNCAN
DOB 06-17-1991
EXP 06-17-2019
D 525 117 204 455
SOCIAL SECURITY
987-65-4322
DUANE DUNCAN

--- page 4 of 54 ---
CAMPAU ENVIRONMENTAL CONSULTANTS, LLC
2840 Bagley Street, Detroit, Michigan 48216   (313) 555-0142
January 29, 2016
Duane Duncan
(home address on application)
Dear Duane:
We are pleased to offer you the position of Field Technician, starting February 15, 2016, at $19.25 per hour, with
overtime after 40 hours. You will report to the Principal.
The offer depends on a medical clearance for respirator use, proof that you may work in the United States, and
passing the Michigan asbestos inspector course within 90 days.
Health insurance begins on the first of the month after 60 days. Please sign and return one copy.
Alan Long, Principal
Date
Accepted:
Duane Duncan, Candidate
Date

--- page 5 of 54 ---
Copy of card, front and back
STATE OF MICHIGAN
Asbestos Program
ASBESTOS INSPECTOR
DUANE DUNCAN
Accreditation no. A41877
Issued  02/20/2017
Expires 02/20/2018
Employer: Campau Environmental Consultants, LLC
This card must be carried on the job. It is valid only with
a current certificate from an approved annual refresher course.

--- page 6 of 54 ---
CAMPAU ENVIRONMENTAL CONSULTANTS, LLC
2840 Bagley Street, Detroit, Michigan 48216   (313) 555-0142
RESPIRATOR FIT TEST RECORD
Employee
Duane Duncan
Date
October 5, 2017
Respirator
North 7700 half mask, size M, P100 cartridges
Protocol
Irritant smoke, qualitative, 29 CFR 1910.134 App. A
Exercises
8 of 8 completed, no reaction
Result
PASS
Next test due
October 5, 2018
Alexander Franklin, Fit test operator
Date

--- page 7 of 54 ---
Corktown Occupational Medicine, P.C.
1450 Michigan Avenue, Detroit, Michigan 48216
WRITTEN RECOMMENDATION FOR RESPIRATOR USE
29 CFR 1910.134(e)(6)
Employee
Duane Duncan
Date of birth
06/17/1991
Employer
Campau Environmental
Evaluated
10/03/2017
[X] Able to use a half-mask or full-face air-purifying respirator.
[ ] Able to use with these limits:
[ ] Not able to use.
Follow-up evaluation needed: none. Next routine evaluation: October 2019.
The employee has been given a copy of this recommendation.
Physician, Occupational Medicine
Date

--- page 8 of 54 ---
Copy of card, front and back
STATE OF MICHIGAN
Asbestos Program
ASBESTOS INSPECTOR
DUANE DUNCAN
Accreditation no. A41877
Issued  02/19/2018
Expires 02/19/2019
Employer: Campau Environmental Consultants, LLC
This card must be carried on the job. It is valid only with
a current certificate from an approved annual refresher course.

--- page 9 of 54 ---
Corktown Occupational Medicine, P.C.
Mobile hearing van
AUDIOGRAM REPORT
Employee
Duane Duncan
Date of birth
06/17/1991
Employer
Campau Environmental
Test date
April 21, 2020
Mail to
Campau Environmental, Attn. Safety, 2840 Bagley Street, Detroit
Ear
500
1000
2000
3000
4000
6000 Hz
Left
10
10
15
20
30
25
Right
10
5
15
15
20
20
Compared with baseline of March 2016. No standard threshold shift. Next test April 2021.

--- page 10 of 54 ---
CORKTOWN OCCUPATIONAL MEDICINE, P.C. - LABORATORY RESULT
Patient
DUNCAN, DUANE
DOB
06/17/1991
Employer
Campau Environmental
Collected
05/12/2022 07:50
Reported
05/16/2022
Ordered for
Employer lead program
Test
Result
Units
Reference
Lead, whole blood, venous
22 H
ug/dL
< 3.5
Repeat in 30 days recommended. Result sent to the employer lead program under 29 CFR
1926.62(j).

--- page 11 of 54 ---
EMPLOYER'S BASIC REPORT OF INJURY
Michigan Workers' Disability Compensation Agency Form WC-100
Employee
Duane Duncan
Social Security no.
987-65-4322
Employer
Campau Environmental
Date of injury
September 14, 2022, about 11:20 AM
Where
Customer plant, Romulus, Michigan
How
Slipped from the third rung of a fixed ladder while looking at a fan mount
Nature / body part
Strain, lower back
Lost time
September 15 and 16, 2022
Average weekly wage
$1,184.00
Treated by
Corktown Occupational Medicine, P.C.
Heather Huang, Operations Manager
Date

--- page 12 of 54 ---
WOLVERINE SAFETY TRAINING INSTITUTE, LLC
8-HOUR HAZWOPER REFRESHER
This certifies that
Paul Mejia
has completed the annual refresher required by 29 CFR 1910.120(e)(8) and passed the written test
Completed January 17, 2019. Valid for 12 months.
Certificate no. R19-0117-03
Training Director

--- page 13 of 54 ---
MEDICAL REVIEW OFFICER VERIFICATION
U.S. DOT workplace testing program, 49 CFR Part 40
Donor
Paul Mejia
Employer
Campau Environmental Consultants, LLC
Position
CDL driver, drill rig
Reason
Pre-employment
Specimen ID
CR-40871662
Collected
January 3, 2018
Verified
January 5, 2018
Result
NEGATIVE for amphetamines, cocaine, marijuana, opioids, phencyclidine
Medical Review Officer
Date

--- page 14 of 54 ---
Form W-4 Employee's Withholding Allowance Certificate
Department of the Treasury, Internal Revenue Service 2018
1 Name
Paul Mejia
2 Social Security number
987-65-4329
3 Filing status
[ ] Single [X] Married [ ] Married, but withhold at higher single rate
5 Total allowances
3
6 Additional amount
$0
Paul Mejia, Employee
Date
Employer: Campau Environmental Consultants, LLC

--- page 15 of 54 ---
CAMPAU ENVIRONMENTAL CONSULTANTS, LLC
2840 Bagley Street, Detroit, Michigan 48216   (313) 555-0142
DIRECT DEPOSIT AUTHORIZATION
Employee
Paul Mejia
Bank
Wolverine Shores Bank
Routing number
072499999
Account number
4410 0093 27
Type
[X] Checking [ ] Savings
Amount
Entire net pay
I authorize Campau to deposit my pay to this account and to correct any deposit made in error.
Paul Mejia, Employee
Date

--- page 16 of 54 ---
WOLVERINE SAFETY TRAINING INSTITUTE, LLC
8-HOUR HAZWOPER REFRESHER
This certifies that
Paul Mejia
has completed the annual refresher required by 29 CFR 1910.120(e)(8) and passed the written test
Completed January 22, 2018. Valid for 12 months.
Certificate no. R18-0122-07
Training Director

--- page 17 of 54 ---
Corktown Occupational Medicine, P.C.
1450 Michigan Avenue, Detroit, Michigan 48216
WRITTEN RECOMMENDATION FOR RESPIRATOR USE
29 CFR 1910.134(e)(6)
Employee
Paul Mejia
Date of birth
11/30/1984
Employer
Campau Environmental
Evaluated
02/11/2019
[ ] Able to use any air-purifying respirator.
[X] Able to use with these limits: half mask only; no more than 2 hours at a time above 85 degrees F.
[ ] Not able to use.
Follow-up evaluation needed: blood pressure check in 60 days. Next routine evaluation: February 2020.
The employee has been given a copy of this recommendation.
Physician, Occupational Medicine
Date

--- page 18 of 54 ---
WOLVERINE SAFETY TRAINING INSTITUTE, LLC
8-HOUR HAZWOPER REFRESHER
This certifies that
Paul Mejia
has completed the annual refresher required by 29 CFR 1910.120(e)(8) and passed the written test
Completed January 16, 2020. Valid for 12 months.
Certificate no. R20-0116-11
Training Director

--- page 19 of 54 ---
WOLVERINE SAFETY TRAINING INSTITUTE, LLC
40-HOUR HAZWOPER
This certifies that
Andrea Walker
has completed the 40-hour course required by 29 CFR 1910.120(e)(3) and passed the written test
Completed June 15, 2018. Refresher due within 12 months.
Certificate no. H40-18-0615-02
Training Director

--- page 20 of 54 ---
Campau Environmental
2840 Bagley Street, Detroit MI 48216
313.555.0142   campau-env.com
ANNUAL PERFORMANCE REVIEW
Employee
Andrea Walker
Position
Industrial Hygienist
Reviewer
Tiffany Romero
Date
December 18, 2020
Area
Rating (1-5)
Comment
Technical quality
5
Field notes are the best in the office.
Timeliness
3
Two reports went out late in the fall.
Client contact
4
Clients ask for her by name.
Safety
5
No incidents.
Salary change effective January 1, 2021: $71,500 to $74,000.
Andrea Walker, Employee
Date
Tiffany Romero, Reviewer
Date

--- page 21 of 54 ---
CERTIFICATION OF HEALTH CARE PROVIDER
For employee's serious health condition, Family and Medical Leave Act Form WH-380-E
Employee
Andrea Walker
Employer
Campau Environmental
Condition began
March 1, 2021
Expected length
6 weeks
Medical facts
Shoulder surgery March 1, 2021; physical therapy twice a week
Job functions not possible
Lifting over 5 pounds, field sampling, driving
Intermittent leave needed
Yes, therapy visits through June 2021
Health care provider, Orthopedics
Date

--- page 22 of 54 ---
WOLVERINE SAFETY TRAINING INSTITUTE, LLC
8-HOUR HAZWOPER REFRESHER
This certifies that
Andrea Walker
has completed the annual refresher required by 29 CFR 1910.120(e)(8) and passed the written test
Completed June 12, 2019. Valid for 12 months.
Certificate no. R19-0612-05
Training Director

--- page 23 of 54 ---
CAMPAU ENVIRONMENTAL CONSULTANTS, LLC
2840 Bagley Street, Detroit, Michigan 48216   (313) 555-0142
June 15, 2018
Alexander Franklin
By hand
Dear Alex:
This confirms your resignation. Your last day is Friday, June 29, 2018. Your final pay, with 46.5 hours of unused
vacation at $34.10 per hour, will be deposited on July 6. Your health coverage ends June 30 and you will get a
COBRA notice by mail.
We are sorry to lose you and wish you well at Kessler. Your confidentiality agreement continues. Please return
camera 2 and the gate keys.
Alan Long, Principal

--- page 24 of 54 ---
Corktown Occupational Medicine, P.C.
Mobile hearing van
AUDIOGRAM REPORT
Employee
Alexander Franklin
Date of birth
04/02/1979
Employer
KPW Surface Technologies (Plant 2)
Test date
October 12, 2021
Mail to
Campau Environmental, Attn. Safety, 2840 Bagley Street, Detroit
Ear
500
1000
2000
3000
4000
6000 Hz
Left
15
15
20
35
45
40
Right
10
15
20
30
40
35
Compared with baseline of October 2018. Standard threshold shift, left ear: average change of 12 dB at 2000, 3000
and 4000 Hz. Employer must tell the employee in writing within 21 days. Retest within 30 days suggested.

--- page 25 of 54 ---
WOLVERINE SAFETY TRAINING INSTITUTE, LLC
8-HOUR HAZWOPER REFRESHER
This certifies that
Alexander Franklin
has completed the annual refresher required by 29 CFR 1910.120(e)(8) and passed the written test
Completed March 12, 2015. Valid for 12 months.
Certificate no. R15-0312-09
Training Director

--- page 26 of 54 ---
HURON ANALYTICAL LABORATORIES, INC.
1190 Research Park Drive, Ann Arbor, MI 48108  (734) 555-0177
Report HAL-17-1406
Page 1 of 1
Results relate only to the items tested. Report may not be reproduced except in full.
Client
Campau Environmental Consultants, LLC
Project
17-046 Ilene Cold Storage
Sampled
05/16/2017
Reported
05/18/2017
Method
NIOSH 7400 (PCM), personal
Sample
Worn by
Task / location
Minutes
f/cc, 8-hr TWA
P-1
A. Franklin (Campau)
Observe pipe wrap patching, 14480
Ilene, dock
388
0.034
BLANK
-
Field blank
-
ND
OSHA / MIOSHA permissible exposure limit: 0.1 f/cc as an 8-hour TWA.
Laboratory Director

--- page 27 of 54 ---
PENDAFLEX  1/3 CUT  LETTER

--- page 28 of 54 ---
GREAT LAKES INSTRUMENT SERVICE, INC.
Livonia, Michigan Factory-authorized service
CERTIFICATE OF CALIBRATION GL-19-0288
Instrument
MiniRAE 3000 photoionization detector, 10.6 eV lamp
Serial number
592-914207
Service date
February 12, 2019
Found
Within 10% of standard
Work done
Lamp cleaned, filter replaced, two-point calibration
Standards
Isobutylene 10.0 ppm and 100 ppm, NIST traceable
As left
10.1 ppm / 99.6 ppm
Next service due
February 12, 2020
Service technician

--- page 29 of 54 ---
Campau Environmental
2840 Bagley Street, Detroit MI 48216
313.555.0142   campau-env.com
PID DAILY CALIBRATION LOG
Model
MiniRAE 3000
Serial no.
592-914270
Span gas
Isobutylene 100 ppm
Date
Zero
Span reading
Project
By
4/9/2019
0.0
101.0
19-040
D. Duncan
4/10/2019
0.0
100.4
19-040
D. Duncan
4/11/2019
0.2
97.7
19-040
D. Duncan

--- page 30 of 54 ---
Campau Environmental
2840 Bagley Street, Detroit MI 48216
313.555.0142   campau-env.com
PID DAILY CALIBRATION LOG
Model
MiniRAE 3000
Serial no.
592-914207
Span gas
Isobutylene 100 ppm
Date
Zero
Span reading
Project
By
4/9/2019
0.0
99.8
19-063L
A. Walker
4/10/2019
0.0
100.2
19-063L
A. Walker
4/11/2019
0.1
98.9
19-063L
A. Walker
4/12/2019
0.0
99.5
shop check
A. Walker

--- page 31 of 54 ---
GREAT LAKES INSTRUMENT SERVICE, INC.
Livonia, Michigan Factory-authorized service
CERTIFICATE OF CALIBRATION GL-20-0301
Instrument
MiniRAE 3000 photoionization detector, 10.6 eV lamp
Serial number
592-914207
Service date
February 18, 2020
Found
Within 10% of standard
Work done
Lamp cleaned, filter replaced, two-point calibration
Standards
Isobutylene 10.0 ppm and 100 ppm, NIST traceable
As left
10.1 ppm / 99.6 ppm
Next service due
February 18, 2021
Service technician

--- page 32 of 54 ---
Campau Environmental
2840 Bagley Street, Detroit MI 48216
313.555.0142   campau-env.com
AIR SAMPLING PUMP CALIBRATION RECORD
Sampling date
June 20 and 21, 2018
Project
18-022
Calibrator
Defender 510, s/n 117320
GilAir-5 serial no.
Before (L/min)
After (L/min)
Change
20170418-03
2.01
1.97
1.5%
20170418-05
2.02
1.98
2.0%
Calibrated by: D. Duncan

--- page 33 of 54 ---
Campau Environmental
2840 Bagley Street, Detroit MI 48216
313.555.0142   campau-env.com
AIR SAMPLING PUMP CALIBRATION RECORD
Sampling date
March 12, 2019
Project
19-031
Calibrator
Defender 510, s/n 117320
GilAir-5 serial no.
Before (L/min)
After (L/min)
Change
20170418-03
2.01
1.97
1.5%
20170418-05
2.02
1.98
2.0%
20170418-06
2.03
1.97
2.5%
20170418-08
2.01
1.98
1.5%
20170418-11
2.02
1.97
2.0%
Calibrated by: A. Walker

--- page 34 of 54 ---
WOLVERINE SAFETY TRAINING INSTITUTE, LLC
8-HOUR HAZWOPER REFRESHER
This certifies that
Paul Mejia
has completed the annual refresher required by 29 CFR 1910.120(e)(8) and passed the written test
Completed January 17, 2019. Valid for 12 months.
Certificate no. R19-0117-03
Training Director

--- page 35 of 54 ---
PENDAFLEX  1/3 CUT  LETTER

--- page 36 of 54 ---
Campau Environmental
2840 Bagley Street, Detroit MI 48216
313.555.0142   campau-env.com
Page 1 of 2
RESPIRATORY PROTECTION PROGRAM
Edition of January 2, 2019. Replaces edition of 2016.
1. Purpose
This program meets 29 CFR 1910.134. It applies to every Campau employee who wears a respirator on the
job.
2. Program Administrator
The Principal, Alan Long, is the program administrator.
3. Selection
Half mask with P100 cartridges is the minimum for asbestos and lead oversight. Organic vapor cartridges are
used at solvent sites when the PID reads over 5 ppm for more than one minute in the breathing zone.
4. Medical Evaluation
No one is fitted until the clinic has given us a written recommendation. Campau pays for the visit.

--- page 37 of 54 ---
Respiratory Protection Program
Edition of January 2, 2019
Page 2 of 2
5. Fit Testing
Fit tests are done before first use, once a year after that, and when a different mask is issued.
6. Cleaning and Storage
Wash after each day of use. Store in a sealed bag away from sun. Do not leave masks on the dashboard.
7. Training
Training is given every January.
Alan Long, Principal
Date

--- page 38 of 54 ---
SAFETY DATA SHEET
Nitric acid, 5% solution   1/2
1. Identification
Product: Nitric acid solution, 5% v/v, sample preservative. Supplier: Lakeland Reagent Company, Toledo, Ohio.
Revision date: March 1, 2018. Emergency: 24-hour number on label.
2. Hazard identification
DANGER. Causes severe skin burns and eye damage. May be corrosive to metals.
3. Composition
Nitric acid, CAS 7697-37-2, 5%. Water, CAS 7732-18-5, 95%.
4. First aid
Skin: rinse with water for 15 minutes and remove contaminated clothing. Eyes: rinse for 15 minutes and get medical
help at once. Swallowed: do not cause vomiting.
7. Handling and storage
Keep away from bases, metals and organic material. Store in a cool, ventilated place.

--- page 39 of 54 ---
SAFETY DATA SHEET
Nitric acid, 5% solution   2/2
8. Exposure controls
OSHA PEL 2 ppm (5 mg/m3) TWA. Wear goggles and acid-resistant gloves.
9. Physical properties
Clear, colorless liquid. pH under 1.
11. Toxicology
Mist irritates the airways. Long exposure may wear tooth enamel.
14. Transport
UN2031, Nitric acid solution, 8, PG II.

--- page 40 of 54 ---
OSHA FORM 300
Log of Work-Related Injuries and Illnesses Year 2019 Campau Environmental
Case Employee
Job
Date
Where
Description
Class
1
Paul Mejia
Driller
2/27
Shop yard
Laceration, left hand, auger flight, 6
stitches
Days away: 4
2
Duane Duncan
Field tech
7/19
Rosedale
cleaners
Sprain, right ankle, stepped off dock
edge
Restricted: 2
3
Andrea Walker
Ind. hyg.
11/5
Annual test
Standard threshold shift, right ear
Other

--- page 41 of 54 ---
OSHA FORM 300A
Summary of Work-Related Injuries and Illnesses Year 2019
Establishment
Campau Environmental, 2840 Bagley Street, Detroit
Average employees
29
Hours worked
54,310
Deaths
0
Cases with days away
1
Cases with transfer or restriction
1
Other recordable cases
1
Injuries
2
Hearing loss
1
Post this page from February 1 to April 30 of the next year.
Alan Long, Principal
Date

--- page 42 of 54 ---
CERTIFICATE OF LIABILITY INSURANCE
Issued July 1, 2020
Insured
Campau Environmental Consultants, LLC
Agent
Corktown Insurance Agency
General liability
$1,000,000 each occurrence, $2,000,000 aggregate
Professional / pollution
$2,000,000 each claim
Auto
$1,000,000 combined single limit
Policy period
07/01/2020 to 07/01/2021
Certificate holder
TO WHOM IT MAY CONCERN

--- page 43 of 54 ---
ANNUAL STATEMENT
Michigan Department of Licensing and Regulatory Affairs, Corporations, Securities and Commercial Licensing Bureau
Entity
CAMPAU ENVIRONMENTAL CONSULTANTS, LLC
Identification no.
800417733
Year
2020
Resident agent
Alan Long
Registered office
2840 Bagley Street, Detroit, Michigan 48216
Fee
$25.00
Alan Long, Member
Date

--- page 44 of 54 ---
Campau Environmental
2840 Bagley Street, Detroit MI 48216
313.555.0142   campau-env.com
STATEMENT OF QUALIFICATIONS
Environmental and industrial hygiene services for Detroit since 1996
February 2019
We are a firm of 29 scientists, technicians and support staff. Owners, lenders, schools and builders hire us to
find out what is in the ground, the walls and the air, and to tell them in plain words what to do about it.
Services
Phase I and II environmental site assessments
Asbestos and lead surveys, management plans and project monitoring
Exposure monitoring for chromium, lead, silica and noise
Sediment, soil and groundwater sampling

--- page 45 of 54 ---
Selected experience
School district asbestos programs for 14 buildings. Pre-demolition surveys of more than 600 houses. Phase I
assessments for five lenders. Sediment sampling at three Detroit River docks.
Accreditations
Michigan asbestos contractor, inspector and management planner accreditations. Michigan lead inspector and
risk assessor certifications. 40-hour HAZWOPER training for all field staff.
Take one. Call us at (313) 555-0142.

--- page 46 of 54 ---
CAMPAU ENVIRONMENTAL CONSULTANTS, LLC
2840 Bagley Street, Detroit, Michigan 48216   (313) 555-0142
INVOICE
Invoice no.
18-0611
Date
June 29, 2018
Project
18-022
Bill to
Eastside Blocks Community Development Corporation, 1380 East Jefferson, Detroit
Description
Qty
Amount
Pre-demolition survey, 2621 Hurlbut
1
$575.00
Pre-demolition survey, 3044 Crane
1
$575.00
Return visit, measure siding
1
$0.00
PLM analysis at $14.00
31
$434.00
TOTAL DUE
$1,584.00
Payment terms net 30 days.

--- page 47 of 54 ---
STATE OF MICHIGAN
DEPARTMENT OF ENVIRONMENT, GREAT LAKES, AND ENERGY
WARREN DISTRICT OFFICE
October 22, 2019
Alexander Franklin, Environmental Manager
KPW Surface Technologies

… (the rest is in the original file)
```

## Personnel\_lookup.csv

[Open the file](inputs/Personnel_lookup.csv) · CSV table, 1 KB

| EmpNo | Name | Position | Hired | Separated |
|---|---|---|---|---|
| E-0012 | Alan Long | Principal | 1996-03-01 | 2026-06-30 |
| E-0058 | Tiffany Romero | Senior Project Manager | 2009-05-11 |   |
| E-0098 | Alexander Franklin | Project Scientist | 2012-09-10 | 2018-06-29 |
| E-0117 | Duane Duncan | Field Technician | 2016-02-15 |   |
| E-0131 | Paul Mejia | Driller / CDL Driver | 2018-01-08 |   |
| E-0134 | Andrea Walker | Industrial Hygienist | 2018-05-21 | 2022-12-16 |
| E-0142 | Heather Huang | Operations Manager | 2019-04-15 |   |

## Project\_Register\_extract.xlsx

[Open the file](inputs/Project_Register_extract.xlsx) · Excel workbook, 8 KB

**Sheet: Register**

| Legacy no. | Current no. | Client when opened | Client now | Site | Description | Project manager | Opened | Closed |
|---|---|---|---|---|---|---|---|---|
| 15-140 | CEC-00398 | Delray Forge Company | Delray Forge Company | 1125 Anderdon St, Detroit | Stormwater plan update | Alan Long | 2015-09-14 | 2016-02-26 |
| 16-008 | CEC-00412 | Wolverine Shores Bank | Wolverine Shores Bank | 7214 Lyndon Ave, Detroit | Phase I ESA for lender | Alan Long | 2015-12-04 | 2016-02-12 |
| 16-031 | CEC-00425 | Rosedale Dry Cleaners | Rosedale Dry Cleaners | 18440 Grand River Ave, Detroit | Phase II ESA | Tiffany Romero | 2016-04-18 | 2016-11-30 |
| 16-077 | CEC-00458 | Warren Avenue Bakery Lofts LLC | Warren Avenue Bakery Lofts LLC | 5601 W Warren Ave, Detroit | Asbestos and lead survey | Alan Long | 2016-08-02 | 2017-01-20 |
| 17-019 | CEC-00471 | Delray Forge Company | Delray Forge Company | 1125 Anderdon St, Detroit | Silica exposure monitoring | Alexander Franklin | 2017-02-13 | 2017-04-28 |
| 17-046 | CEC-00487 | Ilene Cold Storage LLC | Ilene Cold Storage LLC (dissolved) | 14480 Ilene St, Detroit | Pipe wrap repair, air monitoring | Alan Long | 2017-05-02 | 2017-06-09 |
| 17-083 | CEC-00502 | Wolverine Shores Bank | Wolverine Shores Bank | 8800 Gratiot Ave, Detroit | Phase I ESA for lender | Alan Long | 2017-08-21 | 2017-09-29 |
| 17-112 | CEC-00519 | Kessler Plating Works, Inc. | KPW Surface Technologies | 7214 Lyndon Ave, Detroit | Asbestos survey | Alan Long | 2017-11-06 | 2017-12-29 |
| 18-022 | CEC-00541 | Eastside Blocks CDC | Eastside Blocks CDC | Scattered sites, Detroit | Pre-demolition surveys (split at conversion, see 18-022 air) | Alan Long | 2018-04-16 | 2018-12-21 |
| 18-022 air | CEC-00542 | Eastside Blocks CDC | Eastside Blocks CDC | Scattered sites, Detroit | Project monitoring and air sampling (split at conversion) | Alan Long | 2018-04-16 | 2018-12-21 |
| 18-055 | CEC-00553 | Kessler Machine Tool Co. | Kessler Machine Tool Co. | 31200 Stephenson Hwy, Madison Heights | Noise survey | Tiffany Romero | 2018-06-11 | 2018-08-03 |
| 18-090 | CEC-00566 | St. Bronislava Parish | St. Bronislava Parish | 3900 Campbell St, Detroit | School asbestos program | Alan Long | 2018-06-04 | 2021-06-30 |
| 19-012 | CEC-00579 | Warren Avenue Bakery Lofts LLC | Bakery Lofts Condominium Assn. | 5601 W Warren Ave, Detroit | Lead clearance | Tiffany Romero | 2019-01-22 | 2019-03-15 |
| 19-031 | CEC-00588 | KPW Surface Technologies | KPW Surface Technologies | 7214 Lyndon Ave, Detroit | Chromium exposure monitoring, PO 4471 | Tiffany Romero | 2019-02-18 | 2020-12-31 |
| 19-040 | CEC-00592 | Rosedale Dry Cleaners | Rosedale Dry Cleaners | 18440 Grand River Ave, Detroit | Groundwater monitoring | Tiffany Romero | 2019-03-11 | 2021-12-17 |
| 19-063L | CEC-00604 | Griswold Street Law Group PLLC | Griswold Street Law Group PLLC | 7214 Lyndon Ave, Detroit | File 1907-04 | Tiffany Romero | 2019-03-18 | open |
| 20-017 | CEC-00633 | Delray Forge Company | Delray Forge Company | 1125 Anderdon St, Detroit | Ventilation survey | Tiffany Romero | 2020-02-24 | 2020-07-31 |
| 20-048 | CEC-00651 | Hope Block Homes | Hope Block Homes | Scattered sites, Detroit | Lead paint inspections | Tiffany Romero | 2020-09-08 | 2021-05-14 |
| 21-055 | CEC-00688 | Jefferson Marine Terminal Company | Jefferson Marine Terminal Company | 9500 W Jefferson Ave, Detroit | Sediment sampling | Alan Long | 2021-08-16 | 2021-12-10 |
| 22-019 | CEC-00709 | Hope Block Homes | Hope Block Homes | Scattered sites, Detroit | Lead inspection and clearance | Tiffany Romero | 2022-02-15 | 2022-06-10 |
| 22-074 | CEC-00731 | KPW Surface Technologies | KPW Surface Technologies | 9080 Harrison Rd, Romulus | Noise survey, Plant 2 | Tiffany Romero | 2022-08-11 | 2022-10-14 |
| 22-081 | CEC-00738 | Wolverine Shores Bank | Wolverine Shores Bank | 2200 Michigan Ave, Detroit | Phase I ESA for lender | Alan Long | 2022-09-26 | 2022-11-04 |
|   | CEC-00752 | Eastside Blocks CDC | Eastside Blocks CDC | Scattered sites, Detroit | Survey on-call 2023 | Tiffany Romero | 2023-01-17 | 2024-01-31 |
|   | CEC-00790 | Delray Forge Company | Delray Forge Company | 1125 Anderdon St, Detroit | Stormwater plan, five-year update | Tiffany Romero | 2024-03-04 | 2024-08-30 |
|   | CEC-00823 | Hope Block Homes | Hope Block Homes | Scattered sites, Detroit | Lead program 2025 | Tiffany Romero | 2025-01-13 | 2025-12-19 |

**Sheet: Read me**

- Project Register, extract for the Long boxes
- Legacy numbers (YY-NNN) were used through 2022. Every project was given a CEC number at the January 2023 conversion. Site is the address given when the project was opened.
