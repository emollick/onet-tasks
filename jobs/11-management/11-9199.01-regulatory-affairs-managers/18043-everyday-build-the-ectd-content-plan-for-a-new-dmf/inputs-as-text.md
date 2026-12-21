# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MSS-PS-03\_v6\_eCTD\_Publishing\_Specification.pdf

[Open the file](inputs/MSS-PS-03_v6_eCTD_Publishing_Specification.pdf) · PDF, 159 KB

```
--- page 1 of 3 ---
Meduxnekeag Submission Services LLC
MSS-PS-03  eCTD Publishing Specification
Version 6, effective 5 January 2026. Approved: Keith Ross, Submissions Manager; Peggy Gonzalez, Publishing QC. Covers 
CMC-only submissions to FDA CDER in eCTD v3.2.2 (drug master files, ANDA and NDA quality amendments). Copies go 
to sponsors at kick-off.
1  Sequences and metadata

Numbering starts at 0001 and rises by one with each submission to the application.

Drug master files: the first sequence is submission type Original Application, sub-type Application, submission-id 
0001. Later technical or administrative changes to the DMF are sub-type Amendment under the same submission-id 
0001. Annual reports open their own submission-id.

The substance and manufacturer attributes set in the first sequence are used unchanged, letter for letter, in 2.3.S 
and 3.2.S of every later sequence.
2  Leaf titles and life cycle
2.1  A leaf title is the CTD heading or a short plain description, 80 characters at most. Where a section holds more than 
one leaf, the title names the method, material, lot or party.
2.2  Leave out section numbers, document and revision numbers, dates and stability time points. The title must still be 
true when the leaf is replaced.
2.3  Operations are New, Replace, Append and Delete. Reissued or cumulative documents go in as Replace and name 
the leaf they replace. Append is not used for CMC documents. Forms, cover letters and letters of authorization to new 
parties are always New.
2.4  A replacement leaf contains the whole of the current content for that leaf, and keeps the file name and title of the 
leaf it replaces.
2.5  Sections that do not change have no leaf in an amendment. Sections that do not apply have no leaf at all; no "not 
applicable" pages.
3  File names and paths
3.1  Lower-case letters, digits and hyphens only. 64 characters at most, extension included.
3.2  Single-leaf sections use the stem in Table 1 as it stands (specification.pdf). Per-document sections use the stem, a 
hyphen and a short descriptor (analytical-procedure-hplc.pdf). Forms are named by form number (form-3938.pdf).
3.3  The whole path, counted from the sequence folder through the extension (0001/m3/.../file.pdf), is 150 characters 
at most.
4  Sections, folders and granularity
Table 1 lists the sections used in CMC-only work. "Single" means one leaf for the section: where the sponsor has several 
documents for it, they are combined in one PDF. "Per document" means a leaf for each source document. A source 
document that covers several sections is divided at the section breaks; title pages, approval pages and change logs of 
divided documents are left out. {S} stands for m3/32-body-data/32s-drug-sub/[substance]-[manufacturer].
Table 1
Section
Heading
Folder
File name stem
Granularity
Links
1.1
Forms
m1/us
form
Per document
1.2
Cover letters
m1/us
cover-letter
Single
MSS-PS-03 v6  |  Effective 5 January 2026    Page 1

--- page 2 of 3 ---
Section
Heading
Folder
File name stem
Granularity
Links
1.3.3
Debarment certification
m1/us
debarment-certification
Single
1.4.1
Letter of authorization
m1/us
letter-of-authorization
Per document
1.4.2
Statement of right of reference
m1/us
right-of-reference
Per document
1.4.3
List of authorized persons to 
incorporate by reference
m1/us
authorized-persons
Single
1.12.14
Environmental analysis
m1/us
environmental-analysis
Single
1.13
Annual report
m1/us
annual-report
Per document
2.3.S
Quality overall summary: drug 
substance
m2/23-qos
drug-substance
Single
Yes
3.2.S.1.1
Nomenclature
{S}/32s1-gen-info
nomenclature
Single
3.2.S.1.2
Structure
{S}/32s1-gen-info
structure
Single
3.2.S.1.3
General properties
{S}/32s1-gen-info
general-properties
Single
3.2.S.2.1
Manufacturer(s)
{S}/32s2-manuf
manufacturer
Single
3.2.S.2.2
Description of manufacturing process 
and process controls
{S}/32s2-manuf
manuf-process-and-
controls
Single
Yes
3.2.S.2.3
Control of materials
{S}/32s2-manuf
control-of-materials
Per document
3.2.S.2.4
Controls of critical steps and 
intermediates
{S}/32s2-manuf
control-critical-steps
Single
Yes
3.2.S.2.5
Process validation and/or evaluation
{S}/32s2-manuf
process-validation
Per document
3.2.S.2.6
Manufacturing process development
{S}/32s2-manuf
manuf-process-
development
Single
Yes
3.2.S.3.1
Elucidation of structure and other 
characteristics
{S}/32s3-charac
structure-and-char
Single
3.2.S.3.2
Impurities
{S}/32s3-charac
impurities
Per document
Yes
3.2.S.4.1
Specification
{S}/32s4-contr-drug-sub/32s41-spec
specification
Single
Yes
3.2.S.4.2
Analytical procedures
{S}/32s4-contr-drug-sub/32s42-analyt-
proc
analytical-procedure
Per document
3.2.S.4.3
Validation of analytical procedures
{S}/32s4-contr-drug-sub/32s43-val-
analyt-proc
validation-analyt-
procedure
Per document
3.2.S.4.4
Batch analyses
{S}/32s4-contr-drug-sub/32s44-batch-
analys
batch-analyses
Per document
3.2.S.4.5
Justification of specification
{S}/32s4-contr-drug-sub/32s45-justif-
spec
justification-of-
specification
Single
Yes
3.2.S.5
Reference standards or materials
{S}/32s5-ref-stand
reference-standards
Per document
3.2.S.6
Container closure system
{S}/32s6-cont-closure-sys
container-closure-
system
Per document
3.2.S.7.1
Stability summary and conclusions
{S}/32s7-stab
stability-summary
Single
Yes
3.2.S.7.2
Post-approval stability protocol and 
stability commitment
{S}/32s7-stab
postapproval-stability
Single
3.2.S.7.3
Stability data
{S}/32s7-stab
stability-data
Per document
3.2.A.1
Facilities and equipment
m3/32-body-data/32a-app/32a1-fac-
equip
facilities-and-equipment
Per document
3.2.A.2
Adventitious agents safety evaluation
m3/32-body-data/32a-app/32a2-advent-
agent
adventitious-agents
Per document
3.2.R
Regional information
m3/32-body-data/32r-reg-info
regional-info
Per document
3.3
Literature references
m3/33-lit-ref
reference
Per document
Notes to Table 1. The list of raw materials goes in 3.2.S.2.3 together with the individual material specifications and the 
starting material justification. The primary stability protocol goes in 3.2.S.7.1 with the summary. Photostability and 
stress data go in 3.2.S.7.3. BSE/TSE statements go in 3.2.A.2. Master and executed batch records go in 3.2.R.
5  Navigation
5.1  Every leaf of more than 5 pages has bookmarks to at least the second heading level. The page count is that of the 
finished leaf.
5.2  Sections marked Yes under Links carry hyperlinks to each Module 3 leaf or literature reference they cite. Links are 
blue text, no box, relative path.
MSS-PS-03 v6  |  Effective 5 January 2026    Page 2

--- page 3 of 3 ---
5.3  All PDFs open at page 1, magnification and page layout set to default, bookmarks panel showing where there are 
bookmarks. Fast web view is on.
6  Source file acceptance
Each file is preflighted on receipt. Findings are cleared as follows.
Clause
Requirement
If not met
Cleared by
6.1
PDF version 1.4 to 1.7
Re-save or re-export in an accepted version
Sponsor
6.2
No password or security setting (blank or filled 
FDA forms excepted)
Supply an unrestricted copy
Sponsor
6.3
All fonts embedded
Re-export from the native file with fonts embedded
Sponsor
6.4
Scans at 300 dpi or better
Rescan, or supply an electronic original
Sponsor
6.5
Text searchable
Run OCR and check the text layer
MSS
6.6
Word files clean: no tracked changes or comments
Resolve and reissue the clean approved file
Sponsor
6.7
Word files in .docx with heading styles applied
Convert and apply styles; text is not altered
MSS
6.8
US Letter. A4 is accepted as supplied
None
-
6.9
Document approved in the sponsor's system
Supply the approved version. Forms and cover letters 
may stay in draft until Step 7
Sponsor
7  Standard publishing steps
Durations are working days, Monday to Friday, less the closures below. Each step starts on the working day after the 
step before it ends. Sponsor source files, with all sponsor corrections made, are due by close of the working day before 
Step 1. Dates are set by counting back from the filing date (Step 8).
Step
Activity
By
Full sequence (over 
25 leaves)
Short sequence (25 
leaves or fewer)
1
Render to PDF, divide and combine, OCR
MSS, J. Zhou
5
2
2
Bookmarks and hyperlinks
MSS, J. Zhou
3
1
3
Compile sequence; in-house validation
MSS, J. Zhou
2
1
4
Publishing QC against the content plan
MSS, P. Gonzalez
2
1
5
Sponsor review of compiled sequence
Sponsor
5
3
6
Corrections and recompile
MSS, J. Zhou
2
1
7
Sign forms and cover letter; final validation
Sponsor; MSS, K. Ross
1
1
8
Transmit through the FDA gateway; file 
acknowledgments
MSS, K. Ross
1
1
Office closures, January to June 2026: 1 January, 19 January, 16 February, 20 April (Patriots' Day), 25 May, 19 June.
8  Content plan
One workbook per application, on template MSS-T-11. It is the control document for the publishing steps and for QC, 
and it goes to the sponsor for approval before Step 1. Every document on the sponsor's register is accounted for on the 
Source Disposition sheet, filed or not.
Version
Date
Change
6
5 Jan 2026
2026 closures; gateway step reworded
5
14 Apr 2025
2.4 added; short-sequence durations added
4
8 Jan 2024
Path limit stated from sequence folder
MSS-PS-03 v6  |  Effective 5 January 2026    Page 3
```

## MSS-T-11\_v4\_eCTD\_Content\_Plan\_template.xlsx

[Open the file](inputs/MSS-T-11_v4_eCTD_Content_Plan_template.xlsx) · Excel workbook, 9 KB

**Sheet: Submission Data**

| Meduxnekeag Submission Services LLC |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| eCTD Content Plan: Submission Data |   |   |   |   |   |   |   |
| Item | Entry |   |   |   |   |   |   |
| Sponsor |   |   |   |   |   |   |   |
| Application type and number |   |   |   |   |   |   |   |
| DMF type and subject |   |   |   |   |   |   |   |
| Responsible official |   |   |   |   |   |   |   |
| Regulatory contact |   |   |   |   |   |   |   |
| Technical contact |   |   |   |   |   |   |   |
| Substance attribute |   |   |   |   |   |   |   |
| Manufacturer attribute |   |   |   |   |   |   |   |
| Plan version and date |   |   |   |   |   |   |   |
| Prepared by |   |   |   |   |   |   |   |
| Sponsor approval (name, date) |   |   |   |   |   |   |   |
| Sequence | Description | Submission type | Submission sub-type | Submission-id | Filing date | No. of leaves | Total pages |

**Sheet: Content Plan**

| Meduxnekeag Submission Services LLC |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| eCTD Content Plan: Content Plan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Sequence | Section | Heading | Leaf title | Operation | Replaces (sequence / line) | File name | Folder path | Path length | Source doc no. and rev | Source pages used | Leaf pages | Preparation | Bookmarks (Y/N) | Links (Y/N) |

… (more columns in the original file)

**Sheet: Source Disposition**

| Meduxnekeag Submission Services LLC |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| eCTD Content Plan: Source Disposition |   |   |   |   |   |   |
| Doc no. | Rev | Title | Filed (Y/N) | Sequence | Content plan line(s) | Reason if not filed |

**Sheet: Corrections**

| Meduxnekeag Submission Services LLC |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| eCTD Content Plan: Corrections |   |   |   |   |   |   |   |   |   |
| No. | Doc no. and rev | File | Finding | Spec clause | Action needed | Cleared by | Person | Due | Cleared (date) |

**Sheet: Schedule**

| Meduxnekeag Submission Services LLC |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| eCTD Content Plan: Schedule |   |   |   |   |   |   |   |
| Sequence | Step | Activity | By | Working days | Start | Finish | Remarks |

## RA-0199\_r02\_document\_register.xlsx

[Open the file](inputs/RA-0199_r02_document_register.xlsx) · Excel workbook, 12 KB

**Sheet: Register**

| Stillwater Fine Chemicals, Inc.   Document register: Aminocaproic Acid USP DMF |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| RA-0199 rev 02, 10 March 2026. Files sent to Meduxnekeag Submission Services 6 March 2026. Sorted by document number. |   |   |   |   |   |   |   |   |
| Doc no. | Rev | Title | Owner | Approval date | Status | Pages | File supplied | Remarks |
| AM-411 | 02 | Identification by Infrared Absorption | M. Simmons | 2025-04-14 | Effective | 4 | AM-411\_r02.docx |   |
| AM-412 | 02 | Assay and Related Substances by HPLC | M. Simmons | 2024-11-04 | Superseded | 11 |   | Replaced by rev 03 (column change) |
| AM-412 | 03 | Assay and Related Substances by HPLC | M. Simmons | 2025-06-09 | Effective | 12 | AM-412\_r03.docx | Includes caprolactam, dimer, trimer |
| AM-413 | 01 | Residual Ethanol by Headspace GC | M. Simmons | 2025-01-20 | Effective | 8 | AM-413\_r01.docx |   |
| AM-414 | 01 | Water by Karl Fischer (coulometric) | M. Simmons | 2025-01-20 | Effective | 4 | AM-414\_r01.docx | Compendial; no separate validation |
| AM-415 | 02 | Chloride, limit test | M. Simmons | 2025-04-14 | Effective | 3 | AM-415\_r02.docx | Compendial; no separate validation |
| AM-416 | 01 | Bacterial Endotoxins, kinetic chromogenic | Dirigo Analytical | 2025-02-11 | Effective | 7 | AM-416\_r01.pdf | Contract lab method, DAL ref. M-2207 |
| AM-417 | 01 | Microbial Enumeration (TAMC/TYMC) | Dirigo Analytical | 2025-02-11 | Effective | 6 | AM-417\_r01.doc | Contract lab method, DAL ref. M-2209 |
| AM-418 | 01 | Elemental Impurities by ICP-MS | Dirigo Analytical | 2025-03-03 | Effective | 9 | AM-418\_r01.pdf | Contract lab method, DAL ref. M-2215 |
| AU-921 | 00 | Supplier Audit Report, caprolactam | B. Scott | 2024-09-18 | Final | 17 |   | Site file only; not for filing |
| BA-441 | 01 | Batch Analysis Summary Tables, lots AC-2501 to AC-2503 | M. Simmons | 2025-07-15 | Effective | 5 | BA-441\_r01.docx |   |
| CA-2501 | 00 | Certificate of Analysis, lot AC-2501 | M. Simmons | 2025-03-07 | Final | 2 | CA-2501.pdf | Signed copy |
| CA-2502 | 00 | Certificate of Analysis, lot AC-2502 | M. Simmons | 2025-03-12 | Final | 2 | CA-2502.pdf | Signed copy |
| CA-2503 | 00 | Certificate of Analysis, lot AC-2503 | M. Simmons | 2025-03-18 | Final | 2 | CA-2503.pdf | Signed copy |
| CC-601 | 01 | Container Closure System: description and component specs | P. Ryan | 2025-05-21 | Effective | 7 | CC-601\_r01.docx | 25 kg fiber drum, double LDPE liner |
| CC-602 | 00 | LDPE Liner: supplier spec. and 21 CFR 177.1520 statement | Supplier | 2023-10-02 | Final | 4 | CC-602.pdf | From liner supplier |
| EB-2503 | 00 | Executed Batch Record, lot AC-2503 | P. Ryan | 2025-03-04 | Final | 96 | EB-2503.pdf | Scan of signed paper record |
| JS-451 | 01 | Justification of Specification | M. Simmons |   | In review | 14 | JS-451\_r01\_review.docx | Approval expected 20 Mar 2026 |
| LR-901 | 00 | Lit. ref. 1: hydrolysis kinetics of caprolactam in aqueous acid (journal article) | P. Ryan |   | Copy | 9 | LR-901.pdf | Cited in TP-014 and RP-121 |
| LR-902 | 00 | Lit. ref. 2: cyclic oligomers of caprolactam, isolation and assignment (journal article) | P. Ryan |   | Copy | 12 | LR-902.pdf | Cited in TD-302. Library photocopy |
| LR-903 | 00 | Lit. ref. 3: ion-exchange desalting of amino acids (journal article) | P. Ryan |   | Copy | 7 | LR-903.pdf | Cited in TP-014 |
| MB-210 | 03 | Master Batch Record, aminocaproic acid, 180 kg | P. Ryan | 2025-01-27 | Effective | 42 | MB-210\_r03.docx | Same rev. used for AC-2501/02/03 |
| MS-311 | 02 | Material Spec: caprolactam (starting material), with supplier CoA | B. Scott | 2024-12-02 | Effective | 6 | MS-311\_r02.pdf | CoA pages came from supplier |
| MS-312 | 01 | Material Spec: hydrochloric acid, 37% | B. Scott | 2024-10-14 | Effective | 2 | MS-312\_r01.docx |   |
| MS-313 | 01 | Material Spec: anion-exchange resin | B. Scott | 2024-10-14 | Effective | 3 | MS-313\_r01.docx |   |
| MS-314 | 02 | Material Spec: ethanol, 200 proof | B. Scott | 2025-01-13 | Effective | 2 | MS-314\_r02.docx |   |
| MS-315 | 01 | Material Spec: purified water | B. Scott | 2024-10-14 | Effective | 2 | MS-315\_r01.docx |   |
| PV-P-031 | 01 | Process Validation Protocol, lots AC-2601 to AC-2603 | P. Ryan | 2025-12-08 | Approved | 22 | PV-P-031\_r01.docx |   |
| PV-R-031 | 00 | Process Validation Report, lots AC-2601 to AC-2603 | P. Ryan |   | In approval | 58 |   | Will follow on approval, 27 Mar 2026. Page count from review copy. Word file |
| QA-811 | 01 | BSE/TSE Statement | B. Scott | 2025-08-04 | Final | 1 | QA-811\_r01.pdf | Signed |
| QA-831 | 00 | Quality Agreement, Dirigo Analytical Laboratories | B. Scott | 2024-08-26 | Final | 19 |   | Site file only; not for filing |
| RA-0201 | 00 | Form FDA 3938, Drug Master File | A. Gibson |   | Draft | 4 | RA-0201\_form3938.pdf | Fillable; B. Scott signs electronically at the end |
| RA-0202 | 00 | Cover Letter, original DMF | A. Gibson |   | Draft | 2 | RA-0202.docx | Contains statement of commitment. Date and signature at the end |
| RA-0203 | 00 | Form FDA 3794, GDUFA Cover Sheet | A. Gibson |   | Draft | 2 | RA-0203\_form3794.pdf |   |
| RA-0204 | 00 | Letter of Authorization, Kennebec Sterile Products, Inc. | A. Gibson | 2026-03-02 | Final | 1 | RA-0204.pdf | Signed |
| RA-0205 | 00 | Letter of Authorization, Narragansett Injectables LLC | A. Gibson | 2026-03-02 | Final | 1 | RA-0205.pdf | Signed |
| RA-0206 | 00 | List of Parties Authorized to Incorporate by Reference | A. Gibson | 2026-03-02 | Final | 1 | RA-0206.docx |   |
| RA-0207 | 00 | Debarment Certification | A. Gibson | 2026-03-02 | Final | 1 | RA-0207.pdf | Signed |
| RA-0208 | 00 | Claim for Categorical Exclusion, environmental assessment | A. Gibson | 2026-03-02 | Final | 1 | RA-0208.docx |   |
| RA-0210 | 01 | Quality Overall Summary, drug substance | A. Gibson | 2026-02-24 | Final | 38 | RA-0210\_r01.docx |   |
| RP-121 | 00 | Justification of Caprolactam as Starting Material | P. Ryan | 2025-05-12 | Final | 11 | RP-121.docx |   |
| RP-131 | 00 | Structure Elucidation Report (NMR, IR, MS, elemental) | M. Simmons | 2025-04-28 | Final | 46 | RP-131.pdf | Spectra in appendix are scans |
| RP-133 | 01 | Nitrosamine Risk Assessment | M. Simmons | 2025-09-22 | Final | 16 | RP-133\_r01.docx |   |
| RP-134 | 00 | Elemental Impurities Risk Assessment (ICH Q3D) | M. Simmons | 2025-09-22 | Final | 10 | RP-134.docx |   |
| RS-501 | 01 | Reference Standards: summary and USP lot listing | M. Simmons | 2025-06-30 | Effective | 4 | RS-501\_r01.docx |   |
| RS-502 | 00 | Qualification of Working Standard WS-ACA-03 | M. Simmons | 2025-06-30 | Final | 13 | RS-502.docx |   |
| RS-503 | 00 | Dimer and Trimer Impurity Standards: characterization | M. Simmons | 2025-06-30 | Final | 15 | RS-503.pdf |   |
| SD-841 | 04 | Safety Data Sheet, aminocaproic acid | B. Scott | 2024-05-06 | Effective | 8 | SD-841\_r04.pdf | For shipping. Not for filing; sent in error with the 6 March files |
| SP-401 | 03 | Drug Substance Specification | M. Simmons | 2024-11-18 | Superseded | 3 |   |   |
| SP-401 | 04 | Drug Substance Specification | M. Simmons | 2025-06-16 | Effective | 3 | SP-401\_r04.docx |   |
| ST-700 | 01 | Primary Stability Protocol, lots AC-2501 to AC-2503 | M. Simmons | 2025-03-10 | Approved | 9 | ST-700\_r01.docx | 25C/60%RH and 40C/75%RH |
| ST-701 | 01 | Stability Summary and Conclusions (through 6 M) | M. Simmons | 2025-10-20 | Final | 8 | ST-701\_r01.docx | Goes with ST-700 |
| ST-702 | 01 | Post-approval Stability Protocol and Commitment | M. Simmons | 2025-10-20 | Final | 4 | ST-702\_r01.docx |   |
| ST-711 | 01 | Stability Data Tables, lot AC-2501, 0-6 M | M. Simmons | 2025-10-13 | Final | 8 | ST-711\_r01.docx |   |
| ST-712 | 01 | Stability Data Tables, lot AC-2502, 0-6 M | M. Simmons | 2025-10-13 | Final | 8 | ST-712\_r01.docx |   |
| ST-713 | 01 | Stability Data Tables, lot AC-2503, 0-6 M | M. Simmons | 2025-10-13 | Final | 8 | ST-713\_r01.docx |   |
| ST-714 | 00 | Photostability and Stress Study Report | M. Simmons | 2025-08-18 | Final | 21 | ST-714.docx |   |

… (12 more rows in the original file)

**Sheet: June amendment**

| Documents planned for the 12-month stability amendment (filing 26 June 2026) |   |   |   |   |   |
|---|---|---|---|---|---|
| All will be Word files except the form and the letter of authorization. Page counts are estimates. |   |   |   |   |   |
| Doc no. | Rev | Title | Remarks | Pages (est.) | Approved by |
| RA-0211 | 00 | Form FDA 3938, Drug Master File | New form for the amendment | 4 | At signing |
| RA-0212 | 00 | Cover Letter, 12-month stability amendment |   | 2 | At signing |
| RA-0213 | 00 | Letter of Authorization, Merrimack Parenteral Company | New customer | 1 | 1 June 2026 |
| RA-0206 | 01 | List of Parties Authorized to Incorporate by Reference | Full list, three parties | 1 | 1 June 2026 |
| RA-0210 | 02 | Quality Overall Summary, drug substance | Whole document reissued; stability section changes | 39 | 5 June 2026 |
| ST-701 | 02 | Stability Summary and Conclusions (through 12 M) | ST-700 rev 01 is unchanged and still goes with it | 10 | 29 May 2026 |
| ST-711 | 02 | Stability Data Tables, lot AC-2501, 0-12 M | Cumulative | 10 | 29 May 2026 |
| ST-712 | 02 | Stability Data Tables, lot AC-2502, 0-12 M | Cumulative | 10 | 29 May 2026 |
| ST-713 | 02 | Stability Data Tables, lot AC-2503, 0-12 M | Cumulative | 10 | 29 May 2026 |
| ST-716 | 00 | Statistical Evaluation of Retest Period (12 M data) | Not in the original filing | 12 | 29 May 2026 |

## RA-0200\_r01\_DMF\_filing\_data\_sheet.docx

[Open the file](inputs/RA-0200_r01_DMF_filing_data_sheet.docx) · Word document, 39 KB

**Stillwater Fine Chemicals, Inc.**

**DMF Filing Data Sheet: Aminocaproic Acid USP**

RA-0200 rev 01, 10 March 2026. Prepared by Andrea Gibson, Director of Regulatory Affairs.

#### 1 Application

| **Item**                                        | **Entry**                                                                  |
|-------------------------------------------------|----------------------------------------------------------------------------|
| DMF number                                      | 041877 (pre-assigned by FDA, 17 February 2026)                             |
| DMF type                                        | Type II, drug substance                                                    |
| Subject                                         | Aminocaproic Acid USP, non-sterile, for use in injectable products         |
| DMF holder                                      | Stillwater Fine Chemicals, Inc., 118 Gilman Falls Road, Old Town, ME 04468 |
| Responsible official                            | Bruce Scott, Vice President, Quality. Signs all forms and letters          |
| Regulatory contact                              | Andrea Gibson, Director of Regulatory Affairs, 207-555-0142                |
| Technical contact for the electronic submission | Keith Ross, Meduxnekeag Submission Services LLC, Houlton, ME, 207-555-0118 |
| eCTD attributes agreed at kick-off              | Substance: aminocaproic-acid Manufacturer: stillwater                      |

#### 2 Planned sequences

| **Sequence** | **Content**                                                        | **Filing date**        |
|--------------|--------------------------------------------------------------------|------------------------|
| 0001         | Original Type II DMF, 6-month stability data                       | Thursday 30 April 2026 |
| 0002         | 12-month stability amendment, with one new letter of authorization | Friday 26 June 2026    |

#### 3 Substance and process

| **Item**                  | **Entry**                                                                                                                                        |
|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| Chemical name             | 6-aminohexanoic acid                                                                                                                             |
| CAS number                | 60-32-2                                                                                                                                          |
| Formula, molecular weight | C6H13NO2, 131.17                                                                                                                                 |
| Process                   | Step 1, acid hydrolysis of caprolactam. Step 2, anion-exchange desalting. Step 3, crystallization from aqueous ethanol, drying, milling, packing |
| Batch size                | 180 kg                                                                                                                                           |
| Packaging                 | 25 kg fiber drum, double LDPE liner                                                                                                              |

#### 4 Sites

| **Site**                                      | **Function**                                          | **FEI**    |
|-----------------------------------------------|-------------------------------------------------------|------------|
| Stillwater Fine Chemicals, Inc., Old Town, ME | Manufacture, packaging, release and stability testing | 3018846201 |
| Dirigo Analytical Laboratories, Gorham, ME    | Endotoxin, microbial and elemental impurity testing   | 3012257940 |

#### 5 Primary lots

| **Lot** | **Size** | **Made**      | **On stability from** | **Time points in 0001** | **Time points in 0002** |
|---------|----------|---------------|-----------------------|-------------------------|-------------------------|
| AC-2501 | 180 kg   | February 2025 | 24 March 2025         | 0, 3, 6 M               | 0, 3, 6, 9, 12 M        |
| AC-2502 | 180 kg   | February 2025 | 24 March 2025         | 0, 3, 6 M               | 0, 3, 6, 9, 12 M        |
| AC-2503 | 180 kg   | March 2025    | 24 March 2025         | 0, 3, 6 M               | 0, 3, 6, 9, 12 M        |

#### 6 Authorized parties

| **Party**                       | **Letter** | **Sequence** |
|---------------------------------|------------|--------------|
| Kennebec Sterile Products, Inc. | RA-0204    | 0001         |
| Narragansett Injectables LLC    | RA-0205    | 0001         |
| Merrimack Parenteral Company    | RA-0213    | 0002         |

#### 7 Who holds what at Stillwater

| **Person**                              | **Area**                                                                        |
|-----------------------------------------|---------------------------------------------------------------------------------|
| Andrea Gibson                           | RA- and TD- documents                                                           |
| Matthew Simmons, QC Laboratory Manager  | Methods, validation, specifications, stability, standards; all Dirigo documents |
| Peter Ryan, Process Engineering Manager | TP-014, batch records, process validation, packaging, literature copies         |
| Bruce Scott                             | Material specifications, suppliers, quality statements                          |

## TP-014\_r02\_contents\_page.pdf

[Open the file](inputs/TP-014_r02_contents_page.pdf) · PDF, 48 KB

```
Stillwater Fine Chemicals, Inc.
Process Technical Package
TP-014  Rev. 02
Old Town, Maine
Aminocaproic Acid USP
Effective 17 Nov 2025
Owner: P. Ryan
Approved: B. Scott
Page 3 of 84
Contents
Section
Title
Pages
Title page, approvals and contents
1-4
1
Process overview and reaction scheme
5-9
2
Detailed process description, Steps 1 to 3
10-27
     2.1  Step 1: acid hydrolysis of caprolactam
10
     2.2  Step 2: anion-exchange desalting
16
     2.3  Step 3: crystallization, drying, milling and packing
21
3
Process flow diagrams
28-31
4
Reprocessing and solvent recovery
32-34
5
Raw materials list and points of use
35-39
6
Critical steps, in-process controls and intermediate limits
40-49
     6.1  Critical steps and process parameters
40
     6.2  In-process controls
44
     6.3  Intermediate limits
47
7
Process development history
50-71
     7.1  Route selection and early batches
50
     7.2  Scale-up from 20 kg to 180 kg
59
     7.3  Changes between development and commercial process
67
8
Yield and cost-of-goods review (company internal)
72-78
9
Document change log (company internal)
79-84
Each numbered section starts on a new page.
```

## preflight\_SFC\_2026-03-10.csv

[Open the file](inputs/preflight_SFC_2026-03-10.csv) · CSV table, 4 KB

| file | doc\_no | rev | format | pages | page\_size | pdf\_version | security | fonts\_embedded | scanned | scan\_dpi | text\_searchable | bookmarks | heading\_styles | tracked\_changes | comments |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AM-411\_r02.docx | AM-411 | 02 | DOCX | 4 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| AM-412\_r03.docx | AM-412 | 03 | DOCX | 12 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| AM-413\_r01.docx | AM-413 | 01 | DOCX | 8 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| AM-414\_r01.docx | AM-414 | 01 | DOCX | 4 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| AM-415\_r02.docx | AM-415 | 02 | DOCX | 3 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| AM-416\_r01.pdf | AM-416 | 01 | PDF | 7 | Letter | 1.7 | None | Y | N |   | Y | 0 |   |   |   |
| AM-417\_r01.doc | AM-417 | 01 | DOC | 6 | Letter |   |   |   |   |   |   |   | N | N | 0 |
| AM-418\_r01.pdf | AM-418 | 01 | PDF | 9 | Letter | 1.7 | None | Y | N |   | Y | 0 |   |   |   |
| BA-441\_r01.docx | BA-441 | 01 | DOCX | 5 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| CA-2501.pdf | CA-2501 | 00 | PDF | 2 | Letter | 1.7 | None | Y | Y | 300 | N | 0 |   |   |   |
| CA-2502.pdf | CA-2502 | 00 | PDF | 2 | Letter | 1.7 | None | Y | Y | 300 | N | 0 |   |   |   |
| CA-2503.pdf | CA-2503 | 00 | PDF | 2 | Letter | 1.7 | None | Y | Y | 300 | N | 0 |   |   |   |
| CC-601\_r01.docx | CC-601 | 01 | DOCX | 7 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| CC-602.pdf | CC-602 | 00 | PDF | 4 | Letter | 1.3 | None | Y | N |   | Y | 0 |   |   |   |
| EB-2503.pdf | EB-2503 | 00 | PDF | 96 | Letter | 1.7 | None | Y | Y | 300 | N | 0 |   |   |   |
| JS-451\_r01\_review.docx | JS-451 | 01 | DOCX | 14 | Letter |   |   |   |   |   |   |   | Y | Y | 9 |
| LR-901.pdf | LR-901 | 00 | PDF | 9 | Letter | 1.7 | None | Y | N |   | Y | 0 |   |   |   |
| LR-902.pdf | LR-902 | 00 | PDF | 12 | Letter | 1.4 | None | Y | Y | 150 | N | 0 |   |   |   |
| LR-903.pdf | LR-903 | 00 | PDF | 7 | A4 | 1.7 | None | Y | N |   | Y | 0 |   |   |   |
| MB-210\_r03.docx | MB-210 | 03 | DOCX | 42 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| MS-311\_r02.pdf | MS-311 | 02 | PDF | 6 | Letter | 1.7 | Password: editing and copying restricted | Y | N |   | Y | 0 |   |   |   |
| MS-312\_r01.docx | MS-312 | 01 | DOCX | 2 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| MS-313\_r01.docx | MS-313 | 01 | DOCX | 3 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| MS-314\_r02.docx | MS-314 | 02 | DOCX | 2 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| MS-315\_r01.docx | MS-315 | 01 | DOCX | 2 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| PV-P-031\_r01.docx | PV-P-031 | 01 | DOCX | 22 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| QA-811\_r01.pdf | QA-811 | 01 | PDF | 1 | Letter | 1.7 | None | Y | Y | 300 | N | 0 |   |   |   |
| RA-0201\_form3938.pdf | RA-0201 | 00 | PDF | 4 | Letter | 1.7 | FDA form security | Y | N |   | Y | 0 |   |   |   |
| RA-0202.docx | RA-0202 | 00 | DOCX | 2 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| RA-0203\_form3794.pdf | RA-0203 | 00 | PDF | 2 | Letter | 1.7 | FDA form security | Y | N |   | Y | 0 |   |   |   |
| RA-0204.pdf | RA-0204 | 00 | PDF | 1 | Letter | 1.7 | None | Y | N |   | Y | 0 |   |   |   |
| RA-0205.pdf | RA-0205 | 00 | PDF | 1 | Letter | 1.7 | None | Y | N |   | Y | 0 |   |   |   |
| RA-0206.docx | RA-0206 | 00 | DOCX | 1 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| RA-0207.pdf | RA-0207 | 00 | PDF | 1 | Letter | 1.7 | None | Y | N |   | Y | 0 |   |   |   |
| RA-0208.docx | RA-0208 | 00 | DOCX | 1 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| RA-0210\_r01.docx | RA-0210 | 01 | DOCX | 38 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| RP-121.docx | RP-121 | 00 | DOCX | 11 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| RP-131.pdf | RP-131 | 00 | PDF | 46 | Letter | 1.7 | None | Y | Part (pp. 19-46) | 200 | Part | 0 |   |   |   |
| RP-133\_r01.docx | RP-133 | 01 | DOCX | 16 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| RP-134.docx | RP-134 | 00 | DOCX | 10 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| RS-501\_r01.docx | RS-501 | 01 | DOCX | 4 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| RS-502.docx | RS-502 | 00 | DOCX | 13 | Letter |   |   |   |   |   |   |   | Y | Y | 2 |
| RS-503.pdf | RS-503 | 00 | PDF | 15 | Letter | 1.7 | None | Y | N |   | Y | 11 |   |   |   |
| SD-841\_r04.pdf | SD-841 | 04 | PDF | 8 | Letter | 1.7 | None | N | N |   | Y | 0 |   |   |   |
| SP-401\_r04.docx | SP-401 | 04 | DOCX | 3 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| ST-700\_r01.docx | ST-700 | 01 | DOCX | 9 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| ST-701\_r01.docx | ST-701 | 01 | DOCX | 8 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| ST-702\_r01.docx | ST-702 | 01 | DOCX | 4 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| ST-711\_r01.docx | ST-711 | 01 | DOCX | 8 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| ST-712\_r01.docx | ST-712 | 01 | DOCX | 8 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| ST-713\_r01.docx | ST-713 | 01 | DOCX | 8 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| ST-714.docx | ST-714 | 00 | DOCX | 21 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| TD-101\_r01.docx | TD-101 | 01 | DOCX | 1 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| TD-102\_r01.docx | TD-102 | 01 | DOCX | 1 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| TD-103\_r01.docx | TD-103 | 01 | DOCX | 2 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| TD-201\_r01.docx | TD-201 | 01 | DOCX | 2 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| TD-202.docx | TD-202 | 00 | DOCX | 1 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| TD-302\_r02.docx | TD-302 | 02 | DOCX | 18 | Letter |   |   |   |   |   |   |   | Y | N | 0 |
| TP-014\_r02.docx | TP-014 | 02 | DOCX | 84 | Letter |   |   |   |   |   |   |   | N | N | 0 |

… (5 more rows in the original file)
