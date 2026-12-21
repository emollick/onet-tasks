# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvane\_Bulk\_Import\_Spec\_GPES\_v4.2.pdf

[Open the file](inputs/Corvane_Bulk_Import_Spec_GPES_v4.2.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Corvane Content Suite 9.3  |  Bulk Import Specification v4.2  |  Prepared for Gulf Prairie Environmental Services, 05/22/2026
Page 1
Corvane Content Suite 9.3
Bulk Import Specification v4.2
Configuration: Gulf Prairie Environmental Services, production repository. Issued 05/22/2026. Technical contact at
GPES: Sven Hanson, Enterprise Applications.
1. File format
• CSV, UTF-8 without byte order mark, comma separated. Quote a field only if it holds a comma, a quote mark or a
line break. Double any quote mark inside it.
• CRLF line endings. First row holds the 17 field names exactly as in section 2, in that order.
• At most 5,000 rows. Plain text values only, with no formulas.
• The import is all or nothing. One failed row rejects the whole file.
2. Fields
No.
Field
Required
Max
length
Content
1
ImportKey
Yes
12
Unique in the file. Batch code, hyphen, four digits from 0001 in row
order: B07-0001.
2
SiteID
Yes
12
From the customer site list.
3
DocumentNumber
Yes
24
Capitals A-Z, digits and hyphens only.
4
Title
Yes
100
No leading, trailing or double spaces.
5
DocumentClass
Yes
40
Pick list, section 3.
6
RecordSeries
Yes
10
Must be the series assigned to the class.
7
Version
Yes
6
Major.minor: 0.1, 1.0, 12.0.
8
LifecycleState
Yes
20
Effective, Superseded or Cancelled for controlled classes. Final
Record for all others.
9
DocumentDate
Yes
10
YYYY-MM-DD
10
EffectiveDate
Controlled
10
YYYY-MM-DD. Required for controlled classes, blank for all others.
11
RetentionStartDate
By series
10
YYYY-MM-DD, or blank where the trigger has not happened.
12
OwnerDepartment
Yes
40
Pick list, section 3.
13
SecurityGroup
Yes
20
General, Internal, Confidential or Restricted-Legal.
14
HoldMatter
No
20
Number of an open matter. Blank if none. A value locks the object
against disposal.
15
PrimaryFile
Yes
120
Path exactly as in the staging manifest. Accepted: pdf, docx, xlsx, tif,
jpg, msg.
16
NativeFile
No
120
Path as in the staging manifest. Accepted: dwg, docx, doc, xlsx, xls,
pptx.
17
LegacyID
Yes
40
Seven digits with leading zero. Where a native is attached: primary ID,
vertical bar, native ID.
3. Pick lists
DocumentClass
Controlled
RecordSeries
Agency Correspondence
No
ENV-140
Compliance Plan
Yes
ENV-120

--- page 2 of 3 ---
Corvane Content Suite 9.3  |  Bulk Import Specification v4.2  |  Prepared for Gulf Prairie Environmental Services, 05/22/2026
Page 2
DocumentClass
Controlled
RecordSeries
Construction QA Report
No
ENG-310
Enforcement Action
No
ENV-145
Engineering Drawing
Yes
ENG-320
Equipment Calibration
No
OPS-230
Inspection Record
No
OPS-220
Monitoring Report
No
ENV-130
Permit
No
ENV-110
Permit Modification
No
ENV-110
Procedure
Yes
OPS-210
Site Operating Plan
Yes
ENV-115
Training Record
No
SAF-240
OwnerDepartment: Engineering & Construction, Environmental Compliance, Health & Safety, Site Operations.
4. Documents and versions
• Rows that share a DocumentNumber form one document. Each row is one version, and a version may appear
only once.
• Sort the file by SiteID, then DocumentNumber, then Version ascending. Versions are created in row order.
• A document can have one Effective version at most, and it must be the last.
• The sequence may have gaps. A version cannot be inserted below one that is already in the repository.
5. Validation messages
Code
Message
Cause
E101
Header mismatch
Field missing, renamed or out of order
E114
Value too long
Over the maximum length in section 2
E120
Not on pick list
Spelling, spacing or capitals differ
E127
Series does not match class
See section 3
E133
Duplicate version
DocumentNumber and Version repeated
E134
Version order
Rows of a document are not in ascending order
E136
State not valid for class
Final Record on a controlled class, or the reverse
E141
Bad date
Not YYYY-MM-DD, or later than the load date
E152
Matter not open
HoldMatter is closed, released or unknown
E160
File not found
Path is not in staging
E161
File type not accepted
See fields 15 and 16
E163
File already used
Same path on more than one row

--- page 3 of 3 ---
Corvane Content Suite 9.3  |  Bulk Import Specification v4.2  |  Prepared for Gulf Prairie Environmental Services, 05/22/2026
Page 3
6. Example
ImportKey,SiteID,DocumentNumber,Title,DocumentClass,RecordSeries,Version,LifecycleState,DocumentDate,EffectiveDate,
RetentionStartDate,OwnerDepartment,SecurityGroup,HoldMatter,PrimaryFile,NativeFile,LegacyID
B99-0001,TX-LF-000,DEMO-PLAN-0001,Demonstration Storm Water Plan,Compliance
Plan,ENV-120,1.0,Superseded,2019-02-11,2019-03-01,2022-05-16,Environmental
Compliance,Internal,,b99/0100/0100001.pdf,b99/0100/0100002.docx,0100001|0100002
B99-0002,TX-LF-000,DEMO-PLAN-0001,Demonstration Storm Water Plan,Compliance
Plan,ENV-120,2.0,Effective,2022-05-02,2022-05-16,,Environmental Compliance,Internal,,b99/0100/0100044.pdf,,0100044
B99-0003,TX-TS-000,DEMO-CAL-0001,"Scale Certificate, Inbound",Equipment Calibration,OPS-230,1.0,Final
Record,2025-08-06,,2025-08-06,Site Operations,Internal,,b99/0100/0100051.pdf,,0100051
```

## DocKeeper\_Corvane\_crosswalk\_v1.6.xlsx

[Open the file](inputs/DocKeeper_Corvane_crosswalk_v1.6.xlsx) · Excel workbook, 14 KB

**Sheet: Read me**

| Item | Detail |
|---|---|
| Document | DocKeeper 5 to Corvane crosswalk, v1.6, issued 06/12/2026 |
| Owner | Jeanette Wood, Records &amp; Information Management. Changes go through her. |
| Use | Every batch uses the same crosswalk. A legacy value that is not listed here has no approved target. |
| Dates in the export | DocKeeper 5 writes MM/DD/YYYY. Rows carried over from DocKeeper 4 (CREATED\_BY = DK4CONV) still print DD-MON-YYYY. |
| v1.5 to v1.6 | Added Gulf region sites for batches 06-08. Added EC and TRNG, the department codes retired in the 2017 and 2019 reorganizations. |

**Sheet: Sites**

| Legacy SITE\_CD | Also seen as | Site name | Corvane SiteID | Batch |
|---|---|---|---|---|
| PIBL |   | Pine Island Bayou Landfill | TX-LF-009 | 06 |
| OCTS |   | Orange County Line Transfer Station | TX-TS-004 | 06 |
| CYPR |   | Cypress Prairie Landfill | TX-LF-014 | 07 |
| OYST | OCLF | Oyster Creek Landfill | TX-LF-017 | 07 |
| SJBD | SJB | San Jacinto Bend Landfill | TX-LF-021 | 07 |
| ALMD |   | Almeda Road Transfer Station | TX-TS-006 | 07 |
| HRDY |   | Hardy Street Transfer Station | TX-TS-009 | 07 |
| CBMR |   | Cedar Bayou Materials Recovery Facility | TX-MR-003 | 07 |
| BRZP | BRZ | Brazosport Landfill | TX-LF-023 | 08 |
| VCTA |   | Victoria Crossroads Landfill | TX-LF-026 | 08 |
| WHRT |   | Wharton Transfer Station | TX-TS-011 | 08 |

**Sheet: Doc types**

| Legacy DOC\_TYPE | What it is in DocKeeper | Corvane DocumentClass | Controlled | RecordSeries | Minimum SecurityGroup | Content owner |
|---|---|---|---|---|---|---|
| PMT | Permits, registrations, authorizations | Permit | N | ENV-110 | General | Martha Price |
| PMOD | Permit and registration modifications | Permit Modification | N | ENV-110 | General | Martha Price |
| SOP | Site Operating Plan required by 30 TAC 330. Not operating procedures; those are PROC. | Site Operating Plan | Y | ENV-115 | Internal | Martha Price |
| PLAN | Groundwater, landfill gas, storm water and leachate plans | Compliance Plan | Y | ENV-120 | Internal | Martha Price |
| GWM | Groundwater monitoring reports | Monitoring Report | N | ENV-130 | Internal | Martha Price |
| GAS | Landfill gas monitoring reports | Monitoring Report | N | ENV-130 | Internal | Martha Price |
| COR | Letters to and from agencies | Agency Correspondence | N | ENV-140 | Internal | Martha Price |
| NOV | Notices of violation, enforcement, compliance agreements | Enforcement Action | N | ENV-145 | Restricted-Legal | Martha Price |
| PROC | Operating procedures | Procedure | Y | OPS-210 | Internal | Gregory Guerrero |
| INS | Daily and weekly site inspection forms | Inspection Record | N | OPS-220 | Internal | Gregory Guerrero |
| LCK | Random load inspections and rejected loads | Inspection Record | N | OPS-220 | Internal | Gregory Guerrero |
| CAL | Truck scale calibration certificates | Equipment Calibration | N | OPS-230 | Internal | Gregory Guerrero |
| TRN | Training rosters and evaluations | Training Record | N | SAF-240 | Confidential | Gregory Guerrero |
| CQA | Liner evaluation reports (SLER, GLER) | Construction QA Report | N | ENG-310 | Internal | Sandra Walsh |
| DWG | Engineering drawings | Engineering Drawing | Y | ENG-320 | Internal | Sandra Walsh |
| MISC | Unsorted. No Corvane class of its own. | Assign one of the types above |   |   |   | Martha Price |

**Sheet: Retention**

| RecordSeries | Series title | Trigger | Years after trigger | RetentionStartDate to load |
|---|---|---|---|---|
| ENV-110 | Permits and modifications | Facility closure | Life of facility + 30 | Blank |
| ENV-115 | Site operating plans | Facility closure | Life of facility + 30 | Blank |
| ENV-120 | Compliance plans | Superseded or cancelled | 5 | Date superseded or cancelled. Blank while Effective. |
| ENV-130 | Monitoring reports | Facility closure | Life of facility + 30 | Blank |
| ENV-140 | Agency correspondence | Document date | 10 | DocumentDate |
| ENV-145 | Enforcement | Document date | 10 | DocumentDate |
| OPS-210 | Operating procedures | Superseded or cancelled | 5 | Date superseded or cancelled. Blank while Effective. |
| OPS-220 | Inspections and load checks | Document date | 5 | DocumentDate |
| OPS-230 | Scale calibration | Document date | 3 | DocumentDate |
| SAF-240 | Safety training | Document date | 5 | DocumentDate |
| ENG-310 | Construction quality assurance | Facility closure | Life of facility + 30 | Blank |
| ENG-320 | Engineering drawings | Superseded or cancelled | 10 | Date superseded or cancelled. Blank while Effective. |

**Sheet: Status**

| Legacy STAT | Meaning | Corvane LifecycleState |
|---|---|---|
| A | Approved | Effective (controlled, current revision) or Superseded (a later approved or cancelled revision exists) |
| S | Superseded | Superseded |
| X | Cancelled / retired | Cancelled |
| F | Filed record, no revisions | Final Record |
| D | Draft | Not migrated |

**Sheet: Revisions**

| Legacy REV | Corvane Version | Note |
|---|---|---|
| A, B, C | 0.1, 0.2, 0.3 | Lettered issues for permit or review, before the first numbered revision |
| 1, 2, 3 ... | 1.0, 2.0, 3.0 ... | 01, R1 and Rev 1 are all revision 1 |
| (blank) | 1.0 | Filed records only |

**Sheet: Departments**

| Legacy DEPT | Corvane OwnerDepartment | Note |
|---|---|---|
| ENV | Environmental Compliance |   |
| EC | Environmental Compliance | Retired code, pre-2017 |
| OPS | Site Operations |   |
| ENG | Engineering &amp; Construction |   |
| SAF | Health &amp; Safety |   |
| TRNG | Health &amp; Safety | Retired code, pre-2019 |

**Sheet: Security**

| Legacy SEC | Corvane SecurityGroup | Rank |
|---|---|---|
| 1 | General | 1 |
| 2 | Internal | 2 |
| (blank) | Internal | 2 |
| 3 | Confidential | 3 |
| 4 | Restricted-Legal | 4 |

**Sheet: Action owners**

| Reason code | Action owner |
|---|---|
| H1, H2, U1 | Sanjay McDonald, DocKeeper administration |
| H3 | Tyler Ford, scanning and conversion |
| H4, H7 | Content owner for the document type |
| H5 | Jeanette Wood, crosswalk owner |
| H6 | Martha Price |
| H8 | Sandra Walsh |
| H9 | Same owner as the object it is waiting on |
| R1 | Kayla Martinez, disposition review |
| X1, X2 | None |

## DocKeeper\_index\_export\_B07.csv

[Open the file](inputs/DocKeeper_index_export_B07.csv) · CSV table, 217 KB

| OBJ\_ID | SITE\_CD | DOC\_NO | REV | TITLE | DOC\_TYPE | STAT | STAT\_DATE | DOC\_DATE | EFF\_DATE | DEPT | SEC | ORIG\_NAME | EXT | SIZE\_B | MD5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0301004 | SJBD | SJBD-PMT-0001 |   | TCEQ MSW Permit No. MSW-1752B - San Jacinto Bend Landfill | PMT | F | 02-APR-2004 | 14-MAR-2004 |   | EC | 1 | scan\_67B.pdf | pdf | 1561334 | 973fb99f9657b066f182422559854dbd |
| 0301012 | SJBD | SJBD-DWG-0003 | A | Final Contour Plan - San Jacinto Bend Landfill | DWG | S | 18-JUL-2020 | 24-FEB-2005 | 08-MAR-2005 | ENG | 2 | Final\_Contour\_Plan\_rA.pdf | pdf | 5864800 | 89e227dd83d214f54517391b520e92b9 |
| 0301017 | SJBD | SJBD-DWG-0003 | A | Final Contour Plan - San Jacinto Bend Landfill | DWG | S | 18-JUL-2020 | 24-FEB-2005 | 08-MAR-2005 | ENG | 2 | Final\_Contour\_Plan\_rA.dwg | dwg | 4996022 | e82a5026e997f438d806853d5b980a25 |
| 0301019 | SJBD | SJBD-PLAN-0003 | 1 | Storm Water Pollution Prevention Plan (SWP3) - San Jacinto Bend Landfill | PLAN | S | 26-DEC-2011 | 02-JUL-2005 | 15-JUL-2005 | EC | 2 | Storm\_Water\_Pollution\_Prevention\_Plan\_\_r1.pdf | pdf | 7146395 | 783720580a89ce7edaad84d6bb93c320 |
| 0301027 | SJBD | SJBD-PLAN-0003 | 1 | Storm Water Pollution Prevention Plan (SWP3) - San Jacinto Bend Landfill | PLAN | S | 26-DEC-2011 | 02-JUL-2005 | 15-JUL-2005 | EC | 2 | Storm\_Water\_Pollution\_Prevention\_Plan\_\_r1.doc | doc | 422889 | b82e664c9f106ea5802d496d4cfb0fb0 |
| 0301036 | SJB | SJBD-DWG-0004 | A | Leachate Collection System Details - San Jacinto Bend Landfill | DWG | S | 19-JUL-2010 | 10-MAR-2006 | 21-MAR-2006 | ENG | 2 | Leachate\_Collection\_System\_Details\_rA.dwg | dwg | 454626 | 3ffb122592f81db25576b70bd7dda8dd |
| 0301044 | SJBD | SJBD-DWG-0004 | A | Leachate Collection System Details - San Jacinto Bend Landfill | DWG | S | 19-JUL-2010 | 10-MAR-2006 | 21-MAR-2006 | ENG | 2 | Leachate\_Collection\_System\_Details\_rA.pdf | pdf | 4225421 | 888cc458f48d4ef1496cdd5e4f10f4a8 |
| 0301045 | CYPR | CYPR-PMT-0001 |   | TCEQ MSW Permit No. MSW-1894A - Cypress Prairie Landfill | PMT | F | 04-APR-2006 | 14-MAR-2006 |   | EC |   | scan\_52K.pdf | pdf | 8554292 | 8ea449528708fc47eb368a5ae2aae5ac |
| 0301046 | SJB | SJBD-DWG-0002 | A | Base Grade Plan - Cells 4-9 - San Jacinto Bend Landfill | DWG | S | 28-SEP-2007 | 16-AUG-2006 | 04-SEP-2006 | ENG | 2 | Base\_Grade\_Plan\_rA.dwg | dwg | 5410418 | e7f0eb3232b0f178e252cca5efe46be7 |
| 0301054 | SJBD | SJBD-DWG-0002 | A | Base Grade Plan - Cells 4-9 - San Jacinto Bend Landfill | DWG | S | 28-SEP-2007 | 16-AUG-2006 | 04-SEP-2006 | ENG | 2 | Base\_Grade\_Plan\_rA.pdf | pdf | 3605970 | d7b649a0c5686777ff2fcffedeb4eb4c |
| 0301063 | CYPR | CYPR-DWG-0002 | A | Base Grade Plan - Cells 4-9 - Cypress Prairie Landfill | DWG | S | 24-FEB-2008 | 07-JAN-2007 | 15-JAN-2007 | ENG | 2 | Base\_Grade\_Plan\_rA.pdf | pdf | 4708867 | ede5ebaac1edc40898af542d849cd7f0 |
| 0301068 | CYPR | CYPR-DWG-0002 | A | Base Grade Plan - Cells 4-9 - Cypress Prairie Landfill | DWG | S | 24-FEB-2008 | 07-JAN-2007 | 15-JAN-2007 | ENG | 2 | Base\_Grade\_Plan\_rA.dwg | dwg | 2221343 | c7e6f762f461fa444238e1b74e2b61ba |
| 0301073 | SJB | SJBD-DWG-0001 | A | Overall Site Plan - San Jacinto Bend Landfill | DWG | S | 25-DEC-2019 | 11-APR-2007 | 27-APR-2007 | ENG | 2 | Overall\_Site\_Plan\_rA.pdf | pdf | 6724430 | e113d9086be4c2875aabd03db03e7ad7 |
| 0301078 | SJB | SJBD-DWG-0001 | A | Overall Site Plan - San Jacinto Bend Landfill | DWG | S | 25-DEC-2019 | 11-APR-2007 | 27-APR-2007 | ENG | 2 | Overall\_Site\_Plan\_rA.dwg | dwg | 3406667 | 4b45ab3588ac03755afcc993890bd1d6 |
| 0301080 | CYPR | CYPR-PLAN-0001 | 1 | Groundwater Sampling and Analysis Plan - Cypress Prairie Landfill | PLAN | S | 31-OCT-2012 | 09-AUG-2007 | 15-AUG-2007 | EC | 2 | Groundwater\_Sampling\_and\_Analysis\_Plan\_r1.pdf | pdf | 5725240 | 07b83c64ce7cebf322b89fdc6eec49c1 |
| 0301086 | SJB | SJBD-DWG-0002 | B | Base Grade Plan - Cells 4-9 - San Jacinto Bend Landfill | DWG | S | 19-OCT-2010 | 17-SEP-2007 | 20-SEP-2007 | ENG | 2 | Base\_Grade\_Plan\_rB.pdf | pdf | 7678526 | 462787f4dc13bae6c4efed35e34c8ef5 |
| 0301095 | SJBD | SJBD-DWG-0002 | B | Base Grade Plan - Cells 4-9 - San Jacinto Bend Landfill | DWG | S | 19-OCT-2010 | 17-SEP-2007 | 20-SEP-2007 | ENG | 2 | Base\_Grade\_Plan\_rB.dwg | dwg | 4613418 | 5028bf1a5e30581a443e8b314fa2f18c |
| 0301098 | CYPR | CYPR-PLAN-0003 | 1 | Storm Water Pollution Prevention Plan (SWP3) - Cypress Prairie Landfill | PLAN | S | 26-JAN-2012 | 04-NOV-2007 | 09-NOV-2007 | EC | 2 | Storm\_Water\_Pollution\_Prevention\_Plan\_\_r1.pdf | pdf | 4293390 | 0d8e8bca6c04d2ef7e3e48aa86deadeb |
| 0301107 | SJBD | SJBD-PMOD-0001 |   | Temporary Authorization - Wet Weather Disposal Area - MSW-1752B | PMOD | F | 03-DEC-2007 | 11-NOV-2007 |   | EC | 1 | scan\_62F.pdf | pdf | 4189722 | 326318949da98f6fb8ffb69af0a25a51 |
| 0301109 | CYPR | CYPR-DWG-0002 | 1 | Base Grade Plan - Cells 4-9 - Cypress Prairie Landfill | DWG | S | 29-SEP-2010 | 08-FEB-2008 | 18-FEB-2008 | ENG | 2 | Base\_Grade\_Plan\_r1.pdf | pdf | 112903 | 96edf0e49cb2858bd710d595e15f4ff8 |
| 0301114 | CYPR | CYPR-DWG-0002 | 1 | Base Grade Plan - Cells 4-9 - Cypress Prairie Landfill | DWG | S | 29-SEP-2010 | 08-FEB-2008 | 18-FEB-2008 | ENG | 2 | Base\_Grade\_Plan\_r1.dwg | dwg | 3011387 | 00f57dcb9e5b83339ba3a6167535d558 |
| 0301116 | OCLF | OYST-PMT-0001 |   | TCEQ MSW Permit No. MSW-2071 - Oyster Creek Landfill | PMT | F | 25-MAR-2008 | 14-MAR-2008 |   | EC | 1 | scan\_53G.pdf | pdf | 6389323 | e3c757c9120dfc4e8f40c4ab71cabef2 |
| 0301125 | CYPR | CYPR-PMOD-0001 |   | Class I Permit Modification - Revised Closure Cost Estimate - MSW-1894A | PMOD | F | 07-JUL-2008 | 17-JUN-2008 |   | EC | 1 | scan\_65K.pdf | pdf | 1791098 | c23fdeca98a02995df3f1157c85403f7 |
| 0301128 | SJB | SJBD-PMT-0002 |   | Title V General Operating Permit O-03579 - San Jacinto Bend Landfill | PMT | F | 06-OCT-2008 | 20-SEP-2008 |   | EC | 1 | scan\_49G.pdf | pdf | 1451436 | f3d4284c86d96bbe5d24fa4a4fdf90de |
| 0301135 | SJB | SJBD-PLAN-0002 | Rev 1 | Landfill Gas Management Plan - San Jacinto Bend Landfill | PLAN | S | 20-APR-2009 | 28-OCT-2008 | 17-NOV-2008 | EC | 2 | Landfill\_Gas\_Management\_Plan\_r1.pdf | pdf | 8301203 | 9ef7bedb732b90a26732d3c213e62750 |
| 0301140 | CYPR | CYPR-DWG-0001 | 1 | Overall Site Plan - Cypress Prairie Landfill | DWG | S | 25-NOV-2011 | 02-MAR-2009 | 16-MAR-2009 | ENG | 2 | Overall\_Site\_Plan\_r1.pdf | pdf | 1610066 | c3efa931eb4304d8e0368a3cdaa21905 |
| 0301141 | OCLF | OYST-DWG-0002 | A | Base Grade Plan - Cells 4-9 - Oyster Creek Landfill | DWG | S | 24-SEP-2016 | 06-APR-2009 | 13-APR-2009 | ENG | 2 | Base\_Grade\_Plan\_rA.pdf | pdf | 4920296 | 73fb59f5e0e843a04dfc8b29ddf14181 |
| 0301148 | OCLF | OYST-DWG-0002 | A | Base Grade Plan - Cells 4-9 - Oyster Creek Landfill | DWG | S | 24-SEP-2016 | 06-APR-2009 | 13-APR-2009 | ENG | 2 | Base\_Grade\_Plan\_rA.dwg | dwg | 4482175 | 9246f56e0ae20f12d7525f314b73aee6 |
| 0301150 | SJB | SJBD-PLAN-0002 | 2 | Landfill Gas Management Plan - San Jacinto Bend Landfill | PLAN | S | 11-MAR-2015 | 09-APR-2009 | 20-APR-2009 | EC | 2 | Landfill\_Gas\_Management\_Plan\_r2.pdf | pdf | 8961432 | 373b4c9745084ebf921cd87a0d2fa1ad |
| 0301151 | CYPR | CYPR-DWG-0004 | A | Leachate Collection System Details - Cypress Prairie Landfill | DWG | S | 21-FEB-2012 | 21-APR-2009 | 24-APR-2009 | ENG | 2 | Leachate\_Collection\_System\_Details\_rA.pdf | pdf | 4051931 | d71b5e7be9a90edc8e198188ddb13159 |
| 0301160 | CYPR | CYPR-DWG-0004 | A | Leachate Collection System Details - Cypress Prairie Landfill | DWG | S | 21-FEB-2012 | 21-APR-2009 | 24-APR-2009 | ENG | 2 | Leachate\_Collection\_System\_Details\_rA.dwg | dwg | 1911307 | da4527fbb57693f4723c783eb798c054 |
| 0301163 | CYPR | CYPR-DWG-0006 | 1 | Perimeter Drainage Plan and Profiles - Cypress Prairie Landfill | DWG | S | 22-MAY-2013 | 31-JUL-2009 | 05-AUG-2009 | ENG | 2 | Perimeter\_Drainage\_Plan\_and\_Profiles\_r1.pdf | pdf | 3505528 | b3c28985dfd0e3481e6d2a51ddccf315 |
| 0301169 | SJBD | SJBD-SOP-0001 | 1 | Site Operating Plan (Part IV) - San Jacinto Bend Landfill | SOP | S | 29-APR-2010 | 30-JUL-2009 | 17-AUG-2009 | EC | 2 | SOP\_PartIV\_r1.pdf | pdf | 5380886 | 709a4e4f6078b326e16bb40f451ec57e |
| 0301177 | CYPR | CYPR-PLAN-0002 | 1 | Landfill Gas Management Plan - Cypress Prairie Landfill | PLAN | S | 28-NOV-2011 | 02-AUG-2009 | 20-AUG-2009 | EC | 2 | Landfill\_Gas\_Management\_Plan\_r1.pdf | pdf | 6964013 | 3f89d588a93f3da6085b04ce10c291e0 |
| 0301182 | CYPR | CYPR-PLAN-0002 | 1 | Landfill Gas Management Plan - Cypress Prairie Landfill | PLAN | S | 28-NOV-2011 | 02-AUG-2009 | 20-AUG-2009 | EC | 2 | Landfill\_Gas\_Management\_Plan\_r1.doc | doc | 3924602 | 1947cb225b452f152a4abcbc15150960 |
| 0301184 | SJB | SJBD-CQA-0001 |   | Soil and Liner Evaluation Report (SLER) - Cell 7A - MSW-1752B | CQA | F | 17-SEP-2009 | 15-SEP-2009 |   | ENG | 2 | scan\_64G.pdf | pdf | 4407839 | 83c6aabf4d27aaa7a896fa924b4c9eff |
| 0301191 | SJB | SJBD-SOP-0001 | 2 | Site Operating Plan (Part IV) - San Jacinto Bend Landfill | SOP | S | 19-APR-2023 | 24-APR-2010 | 27-APR-2010 | EC | 2 | SOP\_PartIV\_r2.pdf | pdf | 1744984 | f15b864873dcc7cedff47b96a3533bcd |
| 0301199 | SJBD | SJBD-SOP-0001 | 2 | Site Operating Plan (Part IV) - San Jacinto Bend Landfill | SOP | S | 19-APR-2023 | 24-APR-2010 | 27-APR-2010 | EC | 2 | SOP\_PartIV\_r2.doc | doc | 8461193 | 7dc203c338b9b94d3bd2f024ecb39977 |
| 0301203 | HRDY | HRDY-PMT-0001 |   | TCEQ MSW Reg. No. 40193 - Hardy Street Transfer Station | PMT | F | 25-MAY-2010 | 18-MAY-2010 |   | EC | 1 | scan\_74H.pdf | pdf | 1307962 | 4df54a8293163795aa089b180185d3e9 |
| 0301212 | OCLF | OYST-SOP-0001 | 1 | Site Operating Plan (Part IV) - Oyster Creek Landfill | SOP | S | 28-SEP-2020 | 24-MAY-2010 | 10-JUN-2010 | EC | 2 | SOP\_PartIV\_r1.pdf | pdf | 7227887 | b834d344815e93ba91577ed192fcdbb7 |
| 0301216 | SJB | SJBD-DWG-0004 | B | Leachate Collection System Details - San Jacinto Bend Landfill | DWG | S | 09-DEC-2013 | 25-JUN-2010 | 12-JUL-2010 | ENG | 2 | Leachate\_Collection\_System\_Details\_rB.dwg | dwg | 4322960 | 62e70efc2c5e36a50fe4c82f3edb4e7f |
| 0301222 | SJBD | SJBD-DWG-0004 | B | Leachate Collection System Details - San Jacinto Bend Landfill | DWG | S | 09-DEC-2013 | 25-JUN-2010 | 12-JUL-2010 | ENG | 2 | Leachate\_Collection\_System\_Details\_rB.pdf | pdf | 598483 | 26ca3711f590c73625386538d3b371f6 |
| 0301229 | OCLF | OYST-DWG-0001 | A | Overall Site Plan - Oyster Creek Landfill | DWG | S | 17-MAR-2014 | 29-AUG-2010 | 15-SEP-2010 | ENG | 2 | Overall\_Site\_Plan\_rA.pdf | pdf | 3492765 | ce069cf0c0dbae701633170035160ef2 |
| 0301236 | OCLF | OYST-PLAN-0001 | 1 | Groundwater Sampling and Analysis Plan - Oyster Creek Landfill | PLAN | A | 04-OCT-2010 | 06-SEP-2010 | 16-SEP-2010 | EC | 2 | Groundwater\_Sampling\_and\_Analysis\_Plan\_r1.pdf | pdf | 164257 | 9cb61f1b562619d5034a38be407641cf |
| 0301237 | CYPR | CYPR-PMT-0002 |   | Title V General Operating Permit O-02452 - Cypress Prairie Landfill | PMT | F | 05-OCT-2010 | 20-SEP-2010 |   | EC | 1 | scan\_15B.pdf | pdf | 7286101 | 9929f349f91fe2b6dd86da8e18ce17fe |
| 0301243 | CYPR | CYPR-DWG-0002 | 2 | Base Grade Plan - Cells 4-9 - Cypress Prairie Landfill | DWG | S | 03-JAN-2025 | 09-SEP-2010 | 27-SEP-2010 | ENG | 2 | Base\_Grade\_Plan\_r2.pdf | pdf | 7208990 | 7c16bf9513fb73cfe3c5e0f1dcd60290 |
| 0301250 | SJB | SJBD-DWG-0002 | 1 | Base Grade Plan - Cells 4-9 - San Jacinto Bend Landfill | DWG | S | 18-MAY-2019 | 27-SEP-2010 | 11-OCT-2010 | ENG | 2 | Base\_Grade\_Plan\_r1.dwg | dwg | 4814543 | bde9d2df78b7024d588e6db4db6612a1 |
| 0301251 | SJBD | SJBD-DWG-0002 | 1 | Base Grade Plan - Cells 4-9 - San Jacinto Bend Landfill | DWG | S | 18-MAY-2019 | 27-SEP-2010 | 11-OCT-2010 | ENG | 2 | Base\_Grade\_Plan\_r1.pdf | pdf | 8101048 | 2f223daf357e277d92cd83171b4b9188 |
| 0301253 | HRDY | HRDY-PROC-0006 | 1 | Procedure - Spill Response and Cleanup | PROC | S | 10-MAR-2015 | 05-JAN-2011 | 10-JAN-2011 | OPS | 2 | PROC\_Spill\_Response\_and\_Cleanup\_r1.pdf | pdf | 5911278 | 5cd1da059dad073728d2eeeb4b831b15 |
| 0301259 | OYST | OYST-COR-0001 |   | Letter to TCEQ - Notice of Intent to Operate Cell | COR | F | 21-MAR-2011 | 23-FEB-2011 |   | EC | 2 | scan\_97B.pdf | pdf | 3093995 | 1569f6585c07495932dbf608eae924ad |
| 0301267 | SJBD | SJBD-PLAN-0001 | 1 | Groundwater Sampling and Analysis Plan - San Jacinto Bend Landfill | PLAN | S | 22-APR-2014 | 27-FEB-2011 | 07-MAR-2011 | EC | 2 | Groundwater\_Sampling\_and\_Analysis\_Plan\_r1.pdf | pdf | 5040103 | a5521c08578961a086a23ad33b75f8f2 |
| 0301271 | ALMD | ALMD-PROC-0007 | 1 | Procedure - Spill Response and Cleanup | PROC | S | 13-JAN-2015 | 04-MAR-2011 | 24-MAR-2011 | OPS | 2 | PROC\_Spill\_Response\_and\_Cleanup\_r1.pdf | pdf | 73182 | 4600c890f9723099411be826772e6df6 |
| 0301274 | CYPR | CYPR-PROC-0002 | 1 | Procedure - Tipping Floor Traffic Control | PROC | S | 18-JAN-2018 | 05-MAR-2011 | 25-MAR-2011 | OPS | 2 | PROC\_Tipping\_Floor\_Traffic\_Control\_r1.pdf | pdf | 7703246 | 4b811e5f75d1b88427d3b6e92129bbb4 |
| 0301283 | CYPR | CYPR-PROC-0002 | 1 | Procedure - Tipping Floor Traffic Control | PROC | S | 18-JAN-2018 | 05-MAR-2011 | 25-MAR-2011 | OPS | 2 | PROC\_Tipping\_Floor\_Traffic\_Control\_r1.doc | doc | 8882834 | 41c20309319b327401ebe70bcb8efc08 |
| 0301286 | ALMD | ALMD-PROC-0008 | 1 | Procedure - Hot Load Response | PROC | S | 19-SEP-2020 | 31-MAR-2011 | 13-APR-2011 | OPS | 2 | PROC\_Hot\_Load\_Response\_r1.pdf | pdf | 7881433 | 4985d84da6d1fe832019e2199ac7f241 |
| 0301290 | ALMD | ALMD-PROC-0008 | 1 | Procedure - Hot Load Response | PROC | S | 19-SEP-2020 | 31-MAR-2011 | 13-APR-2011 | OPS | 2 | PROC\_Hot\_Load\_Response\_r1.doc | doc | 3592157 | 81bea23c36a2dee25a8fbce8461e52bc |
| 0301292 | HRDY | HRDY-PLAN-0001 | 1 | Storm Water Pollution Prevention Plan (SWP3) - Hardy Street Transfer Station | PLAN | S | 10-MAR-2015 | 21-APR-2011 | 25-APR-2011 | EC | 2 | Storm\_Water\_Pollution\_Prevention\_Plan\_\_r1.pdf | pdf | 1989987 | 70f2ec26bc8a050ec0afcb46d0122fc1 |
| 0301301 | HRDY | HRDY-PLAN-0001 | 1 | Storm Water Pollution Prevention Plan (SWP3) - Hardy Street Transfer Station | PLAN | S | 10-MAR-2015 | 21-APR-2011 | 25-APR-2011 | EC | 2 | Storm\_Water\_Pollution\_Prevention\_Plan\_\_r1.doc | doc | 2372342 | 342e1948d6d518bd819968dc93231861 |
| 0301307 | ALMD | ALMD-PMT-0001 |   | TCEQ MSW Reg. No. 40218 - Almeda Road Transfer Station | PMT | F | 10-JUN-2011 | 18-MAY-2011 |   | EC | 1 | scan\_73K.pdf | pdf | 3550297 | 82020bfc93838fab4090f05d4c6551a1 |

… (934 more rows and more columns in the original file)

## GPES\_B06\_LOG.xlsx

[Open the file](inputs/GPES_B06_LOG.xlsx) · Excel workbook, 12 KB

**Sheet: Log**

| Legacy ID | Document number | Rev | Title | SiteID | Outcome | Code | Detail | Action needed | Action owner | Hold matter |
|---|---|---|---|---|---|---|---|---|---|---|
| 0288745 | PIBL-INS-0011 |   | Weekly Site Inspection Forms - January 2024 - Pine Island Bayou Landfill | TX-LF-009 | Held | H1 | In index, no file in staging | Find and stage the file | Sanjay McDonald |   |
| 0288854 | OCTS-PROC-0003 | 4 | Procedure - Scale House Operation and Ticketing | TX-TS-004 | Held | H1 | In index, no file in staging | Find and stage the file | Sanjay McDonald |   |
| 0288836 | PIBL-GAS-0012 |   | 4th Quarter 2024 Landfill Gas Probe Monitoring Report - Pine Island Bayou Landfill | TX-LF-009 | Held | H2 | Staged MD5 and size differ from index | Pull the file from DocKeeper again | Sanjay McDonald |   |
| 0288653 | PIBL-LCK-0004 |   | Random Load Inspection and Rejected Load Log - May 2023 | TX-LF-009 | Held | H3 | .xls with no PDF | Convert to PDF and stage | Tyler Ford |   |
| 0288509 | OCTS-COR-0003 |   | Letter to TCEQ - Change of Site Contact | TX-TS-004 | Held | H4 | No document date in index, title or file name | Supply document date | Martha Price |   |
| 0288522 | OCTS-MISC-0001 |   | Misc papers | TX-TS-004 | Held | H6 | Title and file name do not show what it is | Open it and assign a type | Martha Price |   |
| 0288881 | OCTS-COR-0005 |   | Houston Public Works - Industrial Discharge Permit Renewal Letter | TX-TS-004 | Held | H7 | Two different files carry this revision | Say which file is the record | Martha Price |   |
| 0288894 | OCTS-COR-0005 |   | Houston Public Works - Industrial Discharge Permit Renewal Letter | TX-TS-004 | Held | H7 | Two different files carry this revision | Say which file is the record | Martha Price |   |
| 0288387 | OCTS-PROC-0003 | 2 | Procedure - Scale House Operation and Ticketing | TX-TS-004 | Held | H9 | Waiting on 0288854 | Release with 0288854 | Sanjay McDonald |   |
| 0288389 | OCTS-PROC-0003 | 2 | Procedure - Scale House Operation and Ticketing | TX-TS-004 | Held | H9 | Waiting on 0288854 | Release with 0288854 | Sanjay McDonald |   |
| 0288685 | OCTS-PROC-0003 | 3 | Procedure - Scale House Operation and Ticketing | TX-TS-004 | Held | H9 | Waiting on 0288854 | Release with 0288854 | Sanjay McDonald |   |
| 0288693 | OCTS-PROC-0003 | 3 | Procedure - Scale House Operation and Ticketing | TX-TS-004 | Held | H9 | Waiting on 0288854 | Release with 0288854 | Sanjay McDonald |   |
| 0288254 | PIBL-CAL-0001 |   | Truck Scale Calibration Certificate - Inbound Scale - January 2018 | TX-LF-009 | Retention review | R1 | OPS-230, trigger date 01/23/2018 | Disposition review | Kayla Martinez |   |
| 0288022 | PIBL-COR-0001 |   | TCEQ Technical Notice of Deficiency - Permit Modification Application | TX-LF-009 | Retention review | R1 | ENV-140, trigger date 08/14/2011 | Disposition review | Kayla Martinez |   |
| 0288089 | PIBL-COR-0002 |   | EPA Region 6 Letter - GHG Report (Subpart HH) Data Query | TX-LF-009 | Retention review | R1 | ENV-140, trigger date 01/22/2013 | Disposition review | Kayla Martinez |   |
| 0288269 | PIBL-INS-0001 |   | Weekly Site Inspection Forms - May 2018 - Pine Island Bayou Landfill | TX-LF-009 | Retention review | R1 | OPS-220, trigger date 05/31/2018 | Disposition review | Kayla Martinez |   |
| 0288283 | PIBL-INS-0002 |   | Weekly Site Inspection Forms - July 2018 - Pine Island Bayou Landfill | TX-LF-009 | Retention review | R1 | OPS-220, trigger date 07/31/2018 | Disposition review | Kayla Martinez |   |
| 0288311 | PIBL-INS-0003 |   | Weekly Site Inspection Forms - December 2018 - Pine Island Bayou Landfill | TX-LF-009 | Retention review | R1 | OPS-220, trigger date 12/31/2018 | Disposition review | Kayla Martinez |   |
| 0288372 | PIBL-INS-0004 |   | Weekly Site Inspection Forms - February 2020 - Pine Island Bayou Landfill | TX-LF-009 | Retention review | R1 | OPS-220, trigger date 02/29/2020 | Disposition review | Kayla Martinez |   |
| 0288006 | PIBL-PLAN-0001 | 1 | Groundwater Sampling and Analysis Plan - Pine Island Bayou Landfill | TX-LF-009 | Retention review | R1 | ENV-120, trigger date 10/24/2011 | Disposition review | Kayla Martinez |   |
| 0288025 | PIBL-PLAN-0002 | 1 | Landfill Gas Management Plan - Pine Island Bayou Landfill | TX-LF-009 | Retention review | R1 | ENV-120, trigger date 08/14/2012 | Disposition review | Kayla Martinez |   |
| 0288031 | PIBL-PLAN-0002 | 1 | Landfill Gas Management Plan - Pine Island Bayou Landfill | TX-LF-009 | Retention review | R1 | ENV-120, trigger date 08/14/2012 | Disposition review | Kayla Martinez |   |
| 0288083 | PIBL-PLAN-0002 | 2 | Landfill Gas Management Plan - Pine Island Bayou Landfill | TX-LF-009 | Retention review | R1 | ENV-120, trigger date 09/23/2013 | Disposition review | Kayla Martinez |   |
| 0288111 | PIBL-PLAN-0002 | 3 | Landfill Gas Management Plan - Pine Island Bayou Landfill | TX-LF-009 | Retention review | R1 | ENV-120, trigger date 08/15/2018 | Disposition review | Kayla Martinez |   |
| 0288116 | PIBL-PLAN-0002 | 3 | Landfill Gas Management Plan - Pine Island Bayou Landfill | TX-LF-009 | Retention review | R1 | ENV-120, trigger date 08/15/2018 | Disposition review | Kayla Martinez |   |
| 0288071 | PIBL-PROC-0001 | 1 | Procedure - Equipment Pre-Trip Inspection | TX-LF-009 | Retention review | R1 | OPS-210, trigger date 09/18/2017 | Disposition review | Kayla Martinez |   |
| 0288076 | PIBL-PROC-0001 | 1 | Procedure - Equipment Pre-Trip Inspection | TX-LF-009 | Retention review | R1 | OPS-210, trigger date 09/18/2017 | Disposition review | Kayla Martinez |   |
| 0288230 | PIBL-PROC-0001 | 2 | Procedure - Equipment Pre-Trip Inspection | TX-LF-009 | Retention review | R1 | OPS-210, trigger date 09/20/2019 | Disposition review | Kayla Martinez |   |
| 0288040 | PIBL-PROC-0002 | 1 | Procedure - Hot Load Response | TX-LF-009 | Retention review | R1 | OPS-210, trigger date 10/06/2014 | Disposition review | Kayla Martinez |   |
| 0288046 | PIBL-PROC-0002 | 1 | Procedure - Hot Load Response | TX-LF-009 | Retention review | R1 | OPS-210, trigger date 10/06/2014 | Disposition review | Kayla Martinez |   |
| 0288017 | PIBL-PROC-0003 | 1 | Procedure - Severe Weather and Hurricane Shutdown | TX-LF-009 | Retention review | R1 | OPS-210, trigger date 01/23/2012 | Disposition review | Kayla Martinez |   |
| 0288215 | PIBL-TRN-0001 |   | Spotter and Backing Safety Roster - February 2017 | TX-LF-009 | Retention review | R1 | SAF-240, trigger date 02/27/2017 | Disposition review | Kayla Martinez |   |
| 0288302 | PIBL-TRN-0002 |   | Forklift Operator Evaluation Forms - November 2018 | TX-LF-009 | Retention review | R1 | SAF-240, trigger date 11/23/2018 | Disposition review | Kayla Martinez |   |
| 0288479 | OCTS-CAL-0001 |   | Truck Scale Calibration Certificate - Outbound Scale - June 2021 | TX-TS-004 | Retention review | R1 | OPS-230, trigger date 06/06/2021 | Disposition review | Kayla Martinez |   |
| 0288315 | OCTS-INS-0001 |   | Daily Facility Inspection Checklists - March 2019 - Orange County Line Transfer Station | TX-TS-004 | Retention review | R1 | OPS-220, trigger date 03/31/2019 | Disposition review | Kayla Martinez |   |
| 0288398 | OCTS-INS-0002 |   | Daily Facility Inspection Checklists - April 2020 - Orange County Line Transfer Station | TX-TS-004 | Retention review | R1 | OPS-220, trigger date 04/30/2020 | Disposition review | Kayla Martinez |   |
| 0288424 | OCTS-INS-0003 |   | Daily Facility Inspection Checklists - October 2020 - Orange County Line Transfer Station | TX-TS-004 | Retention review | R1 | OPS-220, trigger date 10/31/2020 | Disposition review | Kayla Martinez |   |
| 0288092 | OCTS-PLAN-0001 | 1 | Storm Water Pollution Prevention Plan (SWP3) - Orange County Line Transfer Station | TX-TS-004 | Retention review | R1 | ENV-120, trigger date 02/23/2018 | Disposition review | Kayla Martinez |   |
| 0288263 | OCTS-PLAN-0001 | 2 | Storm Water Pollution Prevention Plan (SWP3) - Orange County Line Transfer Station | TX-TS-004 | Retention review | R1 | ENV-120, trigger date 03/05/2020 | Disposition review | Kayla Martinez |   |
| 0288170 | OCTS-PROC-0003 | 1 | Procedure - Scale House Operation and Ticketing | TX-TS-004 | Retention review | R1 | OPS-210, trigger date 04/22/2020 | Disposition review | Kayla Martinez |   |
| 0288313 | OCTS-TRN-0001 |   | Forklift Operator Evaluation Forms - February 2019 | TX-TS-004 | Retention review | R1 | SAF-240, trigger date 02/16/2019 | Disposition review | Kayla Martinez |   |
| 0288422 | OCTS-TRN-0002 |   | Lockout/Tagout Annual Training Roster - October 2020 | TX-TS-004 | Retention review | R1 | SAF-240, trigger date 10/26/2020 | Disposition review | Kayla Martinez |   |
| 0288751 | PIBL-GAS-0004 |   | 4th Quarter 2022 Landfill Gas Probe Monitoring Report - Pine Island Bayou Landfill | TX-LF-009 | Excluded | X2 | Same file as 0288605 | None |   |   |
| 0288871 | PIBL-GAS-0006 |   | 2nd Quarter 2023 Landfill Gas Probe Monitoring Report - Pine Island Bayou Landfill | TX-LF-009 | Excluded | X2 | Same file as 0288668 | None |   |   |
| 0288798 | PIBL-INS-0008 |   | Weekly Site Inspection Forms - November 2022 - Pine Island Bayou Landfill | TX-LF-009 | Excluded | X2 | Same file as 0288596 | None |   |   |
| 0288462 | OCTS-INS-0003 |   | Daily Facility Inspection Checklists - October 2020 - Orange County Line Transfer Station | TX-TS-004 | Excluded | X2 | Same file as 0288424 | None |   |   |
| 0288097 | OCTS-PLAN-0001 | 1 | Storm Water Pollution Prevention Plan (SWP3) - Orange County Line Transfer Station | TX-TS-004 | Excluded | X2 | Same file as 0288092 | None |   |   |
| 0288884 |   |   |   |   | Not in index | U1 | Staged file b06/0288/0288884.pdf has no index row | Identify or remove | Sanjay McDonald |   |

**Sheet: Values changed**

| Legacy ID | Document number | Field | Legacy value | Loaded value | Basis |
|---|---|---|---|---|---|
| 0288195 | PIBL-PMOD-0002 | Title | Class I Permit Modification - Leachate Storage Tank Replacement - MSW-1630 (30 TAC Â§330.305) | Class I Permit Modification - Leachate Storage Tank Replacement - MSW-1630 (30 TAC §330.305) | Encoding repaired |
| 0288575 | PIBL-GWM-0005 | DocumentDate |   | 2022-06-30 | From title or file name |
| 0288584 | OCTS-INS-0005 | DocumentDate |   | 2022-10-31 | From title or file name |
| 0288592 | PIBL-CQA-0003 | Title | Geomembrane Liner Evaluation Report (GLER) for Cell 3B with Destructive Seam Test Results and Leak Location Survey, Pine Island Bayou Landfill, MSW-1630, December 2022 | GLER - Cell 3B with Seam Tests and Leak Location Survey - MSW-1630 - December 2022 | Shortened to 100 |
| 0288608 | PIBL-MISC-0002 | DocumentClass | MISC | Agency Correspondence | Assigned type COR from title |
| 0288778 | PIBL-MISC-0001 | DocumentClass | MISC | Inspection Record | Assigned type INS from title |
| 0288804 | PIBL-GAS-0010 | DocumentNumber | PIBL GAS-0010 | PIBL-GAS-0010 | Characters not allowed |
| 0288904 | PIBL-PLAN-0001 | EffectiveDate |   | 2025-08-08 | DocumentDate used |

**Sheet: Reconciliation**

| Outcome | TX-LF-009 | TX-TS-004 | Total |
|---|---|---|---|
| Load file rows | 86 | 33 | 119 |
| Native files attached to load rows | 18 | 9 | 27 |
| Excluded | 3 | 2 | 5 |
| Retention review | 21 | 9 | 30 |
| Held | 3 | 9 | 12 |
| Accounted for | 131 | 62 | 193 |
| Rows in DocKeeper index | 131 | 62 | 193 |
| Difference | 0 | 0 | 0 |
| Staging check | Files |   |   |
| Files in staging manifest | 192 |   |   |
| Less: staged, not in index (U1) | -1 |   |   |
| Plus: in index, not staged (H1) | 2 |   |   |
| Should equal index rows | 193 |   |   |
| Difference | 0 |   |   |
| Code | Objects |   |   |
| H1 File not staged | 2 |   |   |
| H2 File damaged | 1 |   |   |
| H3 Format not accepted | 1 |   |   |
| H4 No usable date | 1 |   |   |
| H5 No crosswalk value | 0 |   |   |
| H6 Type unclear | 1 |   |   |
| H7 Two files, one revision | 2 |   |   |
| H8 Drawing without PDF | 0 |   |   |
| H9 Held with related object | 4 |   |   |
| R1 Retention met | 30 |   |   |
| U1 Staged, not in index | 1 |   |   |
| X1 Draft | 0 |   |   |
| X2 Duplicate | 5 |   |   |

## Legal\_Hold\_Register\_2026-07-10.pdf

[Open the file](inputs/Legal_Hold_Register_2026-07-10.pdf) · PDF, 3 KB

```
Gulf Prairie Environmental Services, Inc.  |  Legal Department  |  Confidential
Page 1
Legal Hold Register
As of July 10, 2026. Maintained by Svetlana Bryant, Legal. Extract for Records & Information Management: matters
touching records held in DocKeeper.
Matter
Status
Site or unit
Records in scope
LM-2023-0096
Released
11/14/2025
San Jacinto Bend Landfill
Groundwater monitoring reports, all dates.
LM-2024-0131
Open
Pine Island Bayou Landfill
Construction quality assurance reports for Cell 3, all dates.
LM-2025-0187
Open
Oyster Creek Landfill
Landfill gas monitoring reports, all agency correspondence
and all notices of violation or enforcement, with document
dates 01/01/2019 through 12/31/2024, whatever the subject.
Landfill Gas Management Plan OYST-PLAN-0002, every
revision.
LM-2025-0209
Open
Fleet, Pasadena yard
Driver qualification files and vehicle maintenance records for
unit 4471.
LM-2026-0042
Open
Almeda Road Transfer
Station
Inspection and load check records and training records with
document dates 01/01/2019 through 03/31/2023. Operating
procedures, every revision.
A released matter needs no further preservation under that number. Questions about scope go to Svetlana Bryant,
svetlana.bryant@gulfprairie-env.com.
```

## RIM-MIG-003\_Migration\_Rules\_rev2.docx

[Open the file](inputs/RIM-MIG-003_Migration_Rules_rev2.docx) · Word document, 39 KB

#### DocKeeper to Corvane Migration Rules

Gulf region site records, batches 06 through 08. RIM-MIG-003 rev 2. Approved by Jeanette Wood (RIM), Martha Price (Environmental Compliance) and Svetlana Bryant (Legal), 06/15/2026.

##### 1. What gets migrated

Every row in the DocKeeper index ends with one outcome: loaded, attached as a native to a loaded row, excluded, sent to retention review, or held. Nothing in DocKeeper is deleted until the batch is closed.

Apply the checks in this order: draft, duplicate, retention, then the hold-back reasons in section 8. If an object has more than one hold-back reason, code the first in the table and mention the others.

##### 2. Drafts and duplicates

- Drafts (STAT = D) are excluded. A draft does not supersede the approved revision under it.

- A duplicate is the same MD5 on the same document number and revision. Keep the lowest OBJ_ID and exclude the rest.

- The same file under two different document numbers is not a duplicate.

##### 3. Revisions and lifecycle state

- For controlled types, the highest revision that is not a draft is the current one. It loads as Effective, or as Cancelled if its STAT is X.

- Every lower revision loads as Superseded, even where DocKeeper still shows it as approved.

- The superseded date is the effective date of the next higher revision. The cancelled date is STAT_DATE.

- If EFF_DATE is blank on an approved revision, use the document date.

##### 4. Dates

- If DOC_DATE is blank or later than the export date (07/08/2026 for batch 07), take the date from the title or original file name. Where that gives only a month, quarter or half-year, use the last day of the period.

- Do not use CREATED or STAT_DATE as a document date. If the title and file name give nothing, hold the object.

##### 5. Document numbers and titles

- Keep the legacy document number. Change spaces and underscores to hyphens and use capitals.

- Keep the legacy title unless it breaks the import specification. Over-length titles are shortened by hand. Keep the document kind, the subject (cell, well, probe, plan section), the period and the permit number where the legacy title has them.

- Repair encoding damage in titles. Remove stray spaces.

- MISC objects get a type from the doc types list, based on title and original file name.

##### 6. PDF and native pairs

Where a PDF and a Word or CAD file share a document number and revision, they go on one row: the PDF is the primary file and the other is the native. The PDF row supplies the metadata. Both go wherever the pair goes.

##### 7. Legal holds and retention review

- An object is in scope of a hold by what it is and its document date, not by its legacy type code. Only matters marked Open count.

- Objects in scope load with the matter number, whether or not their retention has run out.

- If an object in scope is a draft, a duplicate or held back, it is treated like any other, but the matter number goes in the log so that the DocKeeper copy is preserved.

- Retention years run from December 31 of the year of the trigger date. If they ended before the load date, the object goes to retention review and is not loaded. Each version is judged on its own.

##### 8. Reason codes

| Code | Reason                   | When                                                                                                                                                                |
|------|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| X1   | Draft                    | Excluded under section 2                                                                                                                                            |
| X2   | Duplicate                | Excluded under section 2                                                                                                                                            |
| R1   | Retention met            | Retention review under section 7                                                                                                                                    |
| H1   | File not staged          | Index row with no file in the staging manifest                                                                                                                      |
| H2   | File damaged             | Staged file is zero bytes, or its MD5 does not match the index                                                                                                      |
| H3   | Format not accepted      | Not an accepted primary format, and no PDF beside it                                                                                                                |
| H4   | No usable date           | See section 4                                                                                                                                                       |
| H5   | No crosswalk value       | Legacy value is not on the crosswalk                                                                                                                                |
| H6   | Type unclear             | MISC object that cannot be typed from title and file name                                                                                                           |
| H7   | Two files, one revision  | Two PDFs with different MD5s on the same document number and revision. Hold both.                                                                                   |
| H8   | Drawing without PDF      | CAD file with no PDF at that revision                                                                                                                               |
| H9   | Held with related object | Another version or file of the same document is held. Corvane cannot insert a version later, so everything from that document that would have loaded waits with it. |
| U1   | Staged, not in index     | File in the staging manifest with no index row                                                                                                                      |

##### 9. What goes with each load

- Load file: GPES_Bnn_LOAD.csv, built to the Corvane import specification.

- Log workbook: GPES_Bnn_LOG.xlsx with three tabs. Log has one row for each object that is excluded, in retention review, held, or staged without an index row. Values changed has one row for each value typed or altered (type assigned, date supplied, title shortened or repaired, number corrected, approved revision stepped down) on objects that load or go to retention review. Straight crosswalk conversions and stray spaces are not listed. Reconciliation accounts for every index row and every staged file, by site.

## staging\_manifest\_B07.csv

[Open the file](inputs/staging_manifest_B07.csv) · CSV table, 80 KB

| staged\_path | bytes | md5 | staged\_at |
|---|---|---|---|
| b07/0301/0301004.pdf | 1561334 | 973fb99f9657b066f182422559854dbd | 2026-07-10 19:02:14 |
| b07/0301/0301012.pdf | 5864800 | 89e227dd83d214f54517391b520e92b9 | 2026-07-10 19:02:14 |
| b07/0301/0301017.dwg | 4996022 | e82a5026e997f438d806853d5b980a25 | 2026-07-10 19:02:16 |
| b07/0301/0301019.pdf | 7146395 | 783720580a89ce7edaad84d6bb93c320 | 2026-07-10 19:02:18 |
| b07/0301/0301027.doc | 422889 | b82e664c9f106ea5802d496d4cfb0fb0 | 2026-07-10 19:02:18 |
| b07/0301/0301036.dwg | 454626 | 3ffb122592f81db25576b70bd7dda8dd | 2026-07-10 19:02:22 |
| b07/0301/0301044.pdf | 4225421 | 888cc458f48d4ef1496cdd5e4f10f4a8 | 2026-07-10 19:02:24 |
| b07/0301/0301045.pdf | 8554292 | 8ea449528708fc47eb368a5ae2aae5ac | 2026-07-10 19:02:25 |
| b07/0301/0301046.dwg | 5410418 | e7f0eb3232b0f178e252cca5efe46be7 | 2026-07-10 19:02:29 |
| b07/0301/0301054.pdf | 3605970 | d7b649a0c5686777ff2fcffedeb4eb4c | 2026-07-10 19:02:31 |
| b07/0301/0301063.pdf | 4708867 | ede5ebaac1edc40898af542d849cd7f0 | 2026-07-10 19:02:31 |
| b07/0301/0301068.dwg | 2221343 | c7e6f762f461fa444238e1b74e2b61ba | 2026-07-10 19:02:34 |
| b07/0301/0301073.pdf | 6724430 | e113d9086be4c2875aabd03db03e7ad7 | 2026-07-10 19:02:35 |
| b07/0301/0301078.dwg | 3406667 | 4b45ab3588ac03755afcc993890bd1d6 | 2026-07-10 19:02:38 |
| b07/0301/0301080.pdf | 5725240 | 07b83c64ce7cebf322b89fdc6eec49c1 | 2026-07-10 19:02:39 |
| b07/0301/0301086.pdf | 7678526 | 462787f4dc13bae6c4efed35e34c8ef5 | 2026-07-10 19:02:41 |
| b07/0301/0301095.dwg | 4613418 | 5028bf1a5e30581a443e8b314fa2f18c | 2026-07-10 19:02:42 |
| b07/0301/0301098.pdf | 4293390 | 0d8e8bca6c04d2ef7e3e48aa86deadeb | 2026-07-10 19:02:42 |
| b07/0301/0301107.pdf | 4189722 | 326318949da98f6fb8ffb69af0a25a51 | 2026-07-10 19:02:45 |
| b07/0301/0301109.pdf | 112903 | 96edf0e49cb2858bd710d595e15f4ff8 | 2026-07-10 19:02:49 |
| b07/0301/0301114.dwg | 3011387 | 00f57dcb9e5b83339ba3a6167535d558 | 2026-07-10 19:02:51 |
| b07/0301/0301116.pdf | 6389323 | e3c757c9120dfc4e8f40c4ab71cabef2 | 2026-07-10 19:02:55 |
| b07/0301/0301125.pdf | 1791098 | c23fdeca98a02995df3f1157c85403f7 | 2026-07-10 19:02:58 |
| b07/0301/0301128.pdf | 1451436 | f3d4284c86d96bbe5d24fa4a4fdf90de | 2026-07-10 19:02:59 |
| b07/0301/0301135.pdf | 8301203 | 9ef7bedb732b90a26732d3c213e62750 | 2026-07-10 19:02:59 |
| b07/0301/0301140.pdf | 1610066 | c3efa931eb4304d8e0368a3cdaa21905 | 2026-07-10 19:03:03 |
| b07/0301/0301141.pdf | 4920296 | 73fb59f5e0e843a04dfc8b29ddf14181 | 2026-07-10 19:03:07 |
| b07/0301/0301148.dwg | 4482175 | 9246f56e0ae20f12d7525f314b73aee6 | 2026-07-10 19:03:07 |
| b07/0301/0301150.pdf | 8961432 | 373b4c9745084ebf921cd87a0d2fa1ad | 2026-07-10 19:03:08 |
| b07/0301/0301151.pdf | 4051931 | d71b5e7be9a90edc8e198188ddb13159 | 2026-07-10 19:03:11 |
| b07/0301/0301160.dwg | 1911307 | da4527fbb57693f4723c783eb798c054 | 2026-07-10 19:03:13 |
| b07/0301/0301163.pdf | 3505528 | b3c28985dfd0e3481e6d2a51ddccf315 | 2026-07-10 19:03:13 |
| b07/0301/0301169.pdf | 5380886 | 709a4e4f6078b326e16bb40f451ec57e | 2026-07-10 19:03:14 |
| b07/0301/0301177.pdf | 6964013 | 3f89d588a93f3da6085b04ce10c291e0 | 2026-07-10 19:03:16 |
| b07/0301/0301182.doc | 3924602 | 1947cb225b452f152a4abcbc15150960 | 2026-07-10 19:03:20 |
| b07/0301/0301184.pdf | 4407839 | 83c6aabf4d27aaa7a896fa924b4c9eff | 2026-07-10 19:03:24 |
| b07/0301/0301191.pdf | 1744984 | f15b864873dcc7cedff47b96a3533bcd | 2026-07-10 19:03:26 |
| b07/0301/0301199.doc | 8461193 | 7dc203c338b9b94d3bd2f024ecb39977 | 2026-07-10 19:03:28 |
| b07/0301/0301203.pdf | 1307962 | 4df54a8293163795aa089b180185d3e9 | 2026-07-10 19:03:30 |
| b07/0301/0301212.pdf | 7227887 | b834d344815e93ba91577ed192fcdbb7 | 2026-07-10 19:03:34 |
| b07/0301/0301216.dwg | 4322960 | 62e70efc2c5e36a50fe4c82f3edb4e7f | 2026-07-10 19:03:37 |
| b07/0301/0301222.pdf | 598483 | 26ca3711f590c73625386538d3b371f6 | 2026-07-10 19:03:41 |
| b07/0301/0301229.pdf | 3492765 | ce069cf0c0dbae701633170035160ef2 | 2026-07-10 19:03:43 |
| b07/0301/0301236.pdf | 164257 | 9cb61f1b562619d5034a38be407641cf | 2026-07-10 19:03:46 |
| b07/0301/0301237.pdf | 7286101 | 9929f349f91fe2b6dd86da8e18ce17fe | 2026-07-10 19:03:50 |
| b07/0301/0301243.pdf | 7208990 | 7c16bf9513fb73cfe3c5e0f1dcd60290 | 2026-07-10 19:03:54 |
| b07/0301/0301250.dwg | 4814543 | bde9d2df78b7024d588e6db4db6612a1 | 2026-07-10 19:03:55 |
| b07/0301/0301251.pdf | 8101048 | 2f223daf357e277d92cd83171b4b9188 | 2026-07-10 19:03:55 |
| b07/0301/0301253.pdf | 5911278 | 5cd1da059dad073728d2eeeb4b831b15 | 2026-07-10 19:03:59 |
| b07/0301/0301259.pdf | 3093995 | 1569f6585c07495932dbf608eae924ad | 2026-07-10 19:04:01 |
| b07/0301/0301267.pdf | 5040103 | a5521c08578961a086a23ad33b75f8f2 | 2026-07-10 19:04:05 |
| b07/0301/0301271.pdf | 73182 | 4600c890f9723099411be826772e6df6 | 2026-07-10 19:04:05 |
| b07/0301/0301274.pdf | 7703246 | 4b811e5f75d1b88427d3b6e92129bbb4 | 2026-07-10 19:04:07 |
| b07/0301/0301283.doc | 8882834 | 41c20309319b327401ebe70bcb8efc08 | 2026-07-10 19:04:10 |
| b07/0301/0301286.pdf | 7881433 | 4985d84da6d1fe832019e2199ac7f241 | 2026-07-10 19:04:12 |
| b07/0301/0301290.doc | 3592157 | 81bea23c36a2dee25a8fbce8461e52bc | 2026-07-10 19:04:16 |
| b07/0301/0301292.pdf | 1989987 | 70f2ec26bc8a050ec0afcb46d0122fc1 | 2026-07-10 19:04:19 |
| b07/0301/0301301.doc | 2372342 | 342e1948d6d518bd819968dc93231861 | 2026-07-10 19:04:20 |
| b07/0301/0301307.pdf | 3550297 | 82020bfc93838fab4090f05d4c6551a1 | 2026-07-10 19:04:21 |

… (932 more rows in the original file)
