# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JCL\_Data\_Transfer\_Spec\_WYN204201\_v2.0.pdf

[Open the file](inputs/JCL_Data_Transfer_Spec_WYN204201_v2.0.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Jordan Creek Laboratories, Clinical Trials Data Services, Allentown, PA   |   DTS-WYN204201-01 v2.0   |   12 January 2026
Page 1
Data Transfer Specification
Central laboratory results, protocol WYN-204-201
Item
Detail
Sponsor
Wynmere Oncology, Inc., Conshohocken, PA
Document
DTS-WYN204201-01, version 2.0, effective 12 January 2026
Prepared by
Diane Smith, Data Transfer Specialist, Jordan Creek Laboratories
Reviewed by
Oscar Welch, Manager, Clinical Trials Data Services
Questions
trialsdata@jordancreeklabs.com
1. File and schedule
Comma-separated text, UTF-8, header row, one row per accession, test and revision. Files are named
JCL_WYN204201_LAB_YYYYMMDD.csv and sent monthly on the first Friday. Each transfer is cumulative: it holds
every result reported through the day before the transfer date and replaces the previous file.
2. Variables
Variable
Type
Description
STUDYID
Text
Protocol number
SITEID
Text
Three-digit site number. Sites 101 to 105 are in the US, 201 and 202 in Ontario.
SUBJID
Text
Subject number, site and sequence, e.g. 102-004. A rescreened subject gets a new
number.
SEX, BRTHYR
Text, integer
As given on the requisition
VISIT, VISITNUM
Text, decimal
SCR, CxDy, EOT, FU30 or UNS, with the order number in section 4
ACCSNUM
Text
Accession number. One per subject per draw.
COLLDT, COLLTM
Date, time
Collection date (YYYY-MM-DD) and local 24-hour time (HH:MM). Time is blank if the site
did not record it.
TESTCD, TESTNAM
Text
Test code and name, section 3
RESULT
Text
Reported result. Below the reporting limit it is sent as < and the limit, e.g. <0.10. Blank
when cancelled.
UNIT
Text
Reporting unit for the site, section 3
LLN, ULN
Decimal
Reference limits for the subject’s sex in force on the collection date, in the reporting unit
ABNFLG
Text
L below LLN, H above ULN, otherwise blank
RSTAT
Text
F final, C corrected, X cancelled
REVNO
Integer
1 for the first report, then 2, 3 and so on. Superseded revisions stay in the file.
COMCD
Text
Comment code, section 5
RPTDT
Date
Date this revision was reported
3. Tests, units and reference ranges
Code
Test
US sites
Ontario sites
HGB
Hemoglobin
g/dL; M 13.2–17.1, F 11.7–15.5
g/L; M 132–171, F 117–155
WBC
Leukocytes
10E3/uL; 3.8–10.8
10E9/L; 3.8–10.8
NEUT
Neutrophils, absolute
10E3/uL; 1.80–7.70
10E9/L; 1.80–7.70
LYM
Lymphocytes, absolute
10E3/uL; 1.00–3.90
10E9/L; 1.00–3.90
PLAT
Platelets
10E3/uL; 140–400
10E9/L; 140–400
ALT
Alanine aminotransferase
U/L; M 9–50, F 6–35 (see note)
U/L; same as US

--- page 2 of 2 ---
Jordan Creek Laboratories, Clinical Trials Data Services, Allentown, PA   |   DTS-WYN204201-01 v2.0   |   12 January 2026
Page 2
Code
Test
US sites
Ontario sites
AST
Aspartate aminotransferase
U/L; 10–40
U/L; 10–40
ALP
Alkaline phosphatase
U/L; 36–130
U/L; 36–130
BILI
Bilirubin, total
mg/dL; 0.2–1.2
umol/L; 3–21
CREAT
Creatinine
mg/dL; M 0.70–1.30, F 0.50–1.05
umol/L; M 62–115, F 44–93
K
Potassium
mmol/L; 3.5–5.3
mmol/L; 3.5–5.3
SODIUM
Sodium
mmol/L; 135–146
mmol/L; 135–146
ALB
Albumin
g/dL; 3.6–5.1
g/L; 36–51
CA
Calcium, total (not corrected)
mg/dL; 8.6–10.3
mmol/L; 2.15–2.57
MG
Magnesium
mg/dL; 1.6–2.5
mmol/L; 0.66–1.03
Note: the ALT range changed on 12 January 2026. Samples collected before that date carry M 9–55, F 6–40.
4. Visits
VISIT
VISITNUM
Meaning
SCR
1.00
Screening
CxDy
x.0y or x.yy
Cycle x, day y, e.g. C1D8 is 1.08 and C2D15 is 2.15
EOT
90.00
End of treatment
FU30
91.00
30-day follow-up
UNS
99.00
Unscheduled draw, any time including before first dose. A draw may be a partial panel.
5. Comment codes
Code
Meaning
Effect
CL
Specimen clotted
Test cancelled
HG
Gross hemolysis
Affected tests cancelled
QN
Quantity not sufficient
Test cancelled
HM
Moderate hemolysis, potassium may be falsely raised
Result reported with comment
PC
Platelet clumps seen, count may be falsely low
Result reported, smear review follows
SI
Sample identification discrepancy confirmed by site
Reported results withdrawn (RSTAT X on the
next revision)
6. Version history
Version
Date
Change
1.0
25 August 2025
First issue
2.0
12 January 2026
ALT reference range updated. Comment code SI added.
```

## JCL\_WYN204201\_LAB\_20260206.csv

[Open the file](inputs/JCL_WYN204201_LAB_20260206.csv) · CSV table, 558 KB

| STUDYID | SITEID | SUBJID | SEX | BRTHYR | VISIT | VISITNUM | ACCSNUM | COLLDT | COLLTM | TESTCD | TESTNAM | RESULT | UNIT | LLN | ULN |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | HGB | Hemoglobin | 10.3 | g/dL | 11.7 | 15.5 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | WBC | Leukocytes | 7.0 | 10E3/uL | 3.8 | 10.8 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | NEUT | Neutrophils, absolute | 5.16 | 10E3/uL | 1.80 | 7.70 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | LYM | Lymphocytes, absolute | 1.35 | 10E3/uL | 1.00 | 3.90 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | PLAT | Platelets | 237 | 10E3/uL | 140 | 400 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | ALT | Alanine aminotransferase | 72 | U/L | 6 | 40 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | AST | Aspartate aminotransferase | 85 | U/L | 10 | 40 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | ALP | Alkaline phosphatase | 362 | U/L | 36 | 130 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | BILI | Bilirubin, total | 1.9 | mg/dL | 0.2 | 1.2 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | CREAT | Creatinine | 0.76 | mg/dL | 0.50 | 1.05 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | K | Potassium | 4.9 | mmol/L | 3.5 | 5.3 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | SODIUM | Sodium | 140 | mmol/L | 135 | 146 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | ALB | Albumin | 4.2 | g/dL | 3.6 | 5.1 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | CA | Calcium, total | 9.3 | mg/dL | 8.6 | 10.3 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | MG | Magnesium | 1.8 | mg/dL | 1.6 | 2.5 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | HGB | Hemoglobin | 10.1 | g/dL | 11.7 | 15.5 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | WBC | Leukocytes | 7.3 | 10E3/uL | 3.8 | 10.8 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | NEUT | Neutrophils, absolute | 5.93 | 10E3/uL | 1.80 | 7.70 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | LYM | Lymphocytes, absolute | 0.91 | 10E3/uL | 1.00 | 3.90 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | PLAT | Platelets | 189 | 10E3/uL | 140 | 400 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | ALT | Alanine aminotransferase | 70 | U/L | 6 | 40 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | AST | Aspartate aminotransferase | 70 | U/L | 10 | 40 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | ALP | Alkaline phosphatase | 404 | U/L | 36 | 130 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | BILI | Bilirubin, total | 1.4 | mg/dL | 0.2 | 1.2 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | CREAT | Creatinine | 0.76 | mg/dL | 0.50 | 1.05 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | K | Potassium | 4.7 | mmol/L | 3.5 | 5.3 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | SODIUM | Sodium | 141 | mmol/L | 135 | 146 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | ALB | Albumin | 4.0 | g/dL | 3.6 | 5.1 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | CA | Calcium, total | 9.3 | mg/dL | 8.6 | 10.3 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | MG | Magnesium | 1.9 | mg/dL | 1.6 | 2.5 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | HGB | Hemoglobin | 9.5 | g/dL | 11.7 | 15.5 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | WBC | Leukocytes | 7.0 | 10E3/uL | 3.8 | 10.8 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | NEUT | Neutrophils, absolute | 5.12 | 10E3/uL | 1.80 | 7.70 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | LYM | Lymphocytes, absolute | 1.13 | 10E3/uL | 1.00 | 3.90 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | PLAT | Platelets | 159 | 10E3/uL | 140 | 400 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | ALT | Alanine aminotransferase | 98 | U/L | 6 | 40 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | AST | Aspartate aminotransferase | 84 | U/L | 10 | 40 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | ALP | Alkaline phosphatase | 358 | U/L | 36 | 130 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | BILI | Bilirubin, total | 1.7 | mg/dL | 0.2 | 1.2 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | CREAT | Creatinine | 0.92 | mg/dL | 0.50 | 1.05 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | K | Potassium | 4.2 | mmol/L | 3.5 | 5.3 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | SODIUM | Sodium | 144 | mmol/L | 135 | 146 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | ALB | Albumin | 4.1 | g/dL | 3.6 | 5.1 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | CA | Calcium, total | 9.5 | mg/dL | 8.6 | 10.3 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | MG | Magnesium | 1.8 | mg/dL | 1.6 | 2.5 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | HGB | Hemoglobin | 10.0 | g/dL | 11.7 | 15.5 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | WBC | Leukocytes | 3.5 | 10E3/uL | 3.8 | 10.8 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | NEUT | Neutrophils, absolute | 2.03 | 10E3/uL | 1.80 | 7.70 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | LYM | Lymphocytes, absolute | 1.04 | 10E3/uL | 1.00 | 3.90 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | PLAT | Platelets | 100 | 10E3/uL | 140 | 400 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | ALT | Alanine aminotransferase | 75 | U/L | 6 | 40 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | AST | Aspartate aminotransferase | 70 | U/L | 10 | 40 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | ALP | Alkaline phosphatase | 416 | U/L | 36 | 130 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | BILI | Bilirubin, total | 1.8 | mg/dL | 0.2 | 1.2 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | CREAT | Creatinine | 0.79 | mg/dL | 0.50 | 1.05 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | K | Potassium | 4.4 | mmol/L | 3.5 | 5.3 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | SODIUM | Sodium | 143 | mmol/L | 135 | 146 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | ALB | Albumin | 4.0 | g/dL | 3.6 | 5.1 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | CA | Calcium, total | 9.6 | mg/dL | 8.6 | 10.3 |

… (4,494 more rows and more columns in the original file)

## JCL\_WYN204201\_LAB\_20260306.csv

[Open the file](inputs/JCL_WYN204201_LAB_20260306.csv) · CSV table, 666 KB

| STUDYID | SITEID | SUBJID | SEX | BRTHYR | VISIT | VISITNUM | ACCSNUM | COLLDT | COLLTM | TESTCD | TESTNAM | RESULT | UNIT | LLN | ULN |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | HGB | Hemoglobin | 10.3 | g/dL | 11.7 | 15.5 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | WBC | Leukocytes | 7.0 | 10E3/uL | 3.8 | 10.8 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | NEUT | Neutrophils, absolute | 5.16 | 10E3/uL | 1.80 | 7.70 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | LYM | Lymphocytes, absolute | 1.35 | 10E3/uL | 1.00 | 3.90 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | PLAT | Platelets | 237 | 10E3/uL | 140 | 400 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | ALT | Alanine aminotransferase | 72 | U/L | 6 | 40 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | AST | Aspartate aminotransferase | 85 | U/L | 10 | 40 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | ALP | Alkaline phosphatase | 362 | U/L | 36 | 130 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | BILI | Bilirubin, total | 1.9 | mg/dL | 0.2 | 1.2 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | CREAT | Creatinine | 0.76 | mg/dL | 0.50 | 1.05 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | K | Potassium | 4.9 | mmol/L | 3.5 | 5.3 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | SODIUM | Sodium | 140 | mmol/L | 135 | 146 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | ALB | Albumin | 4.2 | g/dL | 3.6 | 5.1 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | CA | Calcium, total | 9.3 | mg/dL | 8.6 | 10.3 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | SCR | 1.00 | JC26014020 | 2025-09-12 | 09:35 | MG | Magnesium | 1.8 | mg/dL | 1.6 | 2.5 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | HGB | Hemoglobin | 10.1 | g/dL | 11.7 | 15.5 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | WBC | Leukocytes | 7.3 | 10E3/uL | 3.8 | 10.8 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | NEUT | Neutrophils, absolute | 5.93 | 10E3/uL | 1.80 | 7.70 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | LYM | Lymphocytes, absolute | 0.91 | 10E3/uL | 1.00 | 3.90 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | PLAT | Platelets | 189 | 10E3/uL | 140 | 400 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | ALT | Alanine aminotransferase | 70 | U/L | 6 | 40 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | AST | Aspartate aminotransferase | 70 | U/L | 10 | 40 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | ALP | Alkaline phosphatase | 404 | U/L | 36 | 130 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | BILI | Bilirubin, total | 1.4 | mg/dL | 0.2 | 1.2 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | CREAT | Creatinine | 0.76 | mg/dL | 0.50 | 1.05 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | K | Potassium | 4.7 | mmol/L | 3.5 | 5.3 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | SODIUM | Sodium | 141 | mmol/L | 135 | 146 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | ALB | Albumin | 4.0 | g/dL | 3.6 | 5.1 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | CA | Calcium, total | 9.3 | mg/dL | 8.6 | 10.3 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D1 | 1.01 | JC26014136 | 2025-09-26 | 07:52 | MG | Magnesium | 1.9 | mg/dL | 1.6 | 2.5 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | HGB | Hemoglobin | 9.5 | g/dL | 11.7 | 15.5 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | WBC | Leukocytes | 7.0 | 10E3/uL | 3.8 | 10.8 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | NEUT | Neutrophils, absolute | 5.12 | 10E3/uL | 1.80 | 7.70 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | LYM | Lymphocytes, absolute | 1.13 | 10E3/uL | 1.00 | 3.90 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | PLAT | Platelets | 159 | 10E3/uL | 140 | 400 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | ALT | Alanine aminotransferase | 98 | U/L | 6 | 40 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | AST | Aspartate aminotransferase | 84 | U/L | 10 | 40 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | ALP | Alkaline phosphatase | 358 | U/L | 36 | 130 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | BILI | Bilirubin, total | 1.7 | mg/dL | 0.2 | 1.2 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | CREAT | Creatinine | 0.92 | mg/dL | 0.50 | 1.05 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | K | Potassium | 4.2 | mmol/L | 3.5 | 5.3 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | SODIUM | Sodium | 144 | mmol/L | 135 | 146 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | ALB | Albumin | 4.1 | g/dL | 3.6 | 5.1 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | CA | Calcium, total | 9.5 | mg/dL | 8.6 | 10.3 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D8 | 1.08 | JC26014268 | 2025-10-03 | 12:30 | MG | Magnesium | 1.8 | mg/dL | 1.6 | 2.5 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | HGB | Hemoglobin | 10.0 | g/dL | 11.7 | 15.5 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | WBC | Leukocytes | 3.5 | 10E3/uL | 3.8 | 10.8 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | NEUT | Neutrophils, absolute | 2.03 | 10E3/uL | 1.80 | 7.70 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | LYM | Lymphocytes, absolute | 1.04 | 10E3/uL | 1.00 | 3.90 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | PLAT | Platelets | 100 | 10E3/uL | 140 | 400 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | ALT | Alanine aminotransferase | 75 | U/L | 6 | 40 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | AST | Aspartate aminotransferase | 70 | U/L | 10 | 40 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | ALP | Alkaline phosphatase | 416 | U/L | 36 | 130 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | BILI | Bilirubin, total | 1.8 | mg/dL | 0.2 | 1.2 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | CREAT | Creatinine | 0.79 | mg/dL | 0.50 | 1.05 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | K | Potassium | 4.4 | mmol/L | 3.5 | 5.3 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | SODIUM | Sodium | 143 | mmol/L | 135 | 146 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | ALB | Albumin | 4.0 | g/dL | 3.6 | 5.1 |
| WYN-204-201 | 101 | 101-001 | F | 1967 | C1D15 | 1.15 | JC26014369 | 2025-10-09 | 14:25 | CA | Calcium, total | 9.6 | mg/dL | 8.6 | 10.3 |

… (5,370 more rows and more columns in the original file)

## WYN204201\_EXPOSURE\_20260206.csv

[Open the file](inputs/WYN204201_EXPOSURE_20260206.csv) · CSV table, 4 KB

| STUDYID | SITEID | SUBJID | SEX | BRTHYR | ICFDT | SUBJSTAT | FDOSEDT | FDOSETM | DOSEMG | LDOSEDT | DISCREAS |
|---|---|---|---|---|---|---|---|---|---|---|---|
| WYN-204-201 | 101 | 101-001 | F | 1967 | 2025-09-11 | Discontinued | 2025-09-26 | 11:30 | 150 | 2025-10-23 | Progressive disease |
| WYN-204-201 | 101 | 101-002 | M | 1956 | 2025-09-30 | On treatment | 2025-10-17 | 12:33 | 150 |   |   |
| WYN-204-201 | 101 | 101-003 | M | 1978 | 2025-10-15 | Discontinued | 2025-10-27 | 11:20 | 150 | 2025-12-14 | Progressive disease |
| WYN-204-201 | 101 | 101-004 | M | 1966 | 2025-10-17 | Screen failure |   |   |   |   | Eligibility criteria not met |
| WYN-204-201 | 101 | 101-005 | F | 1970 | 2025-11-03 | Discontinued | 2025-11-10 | 11:15 | 150 | 2025-12-10 | Progressive disease |
| WYN-204-201 | 101 | 101-006 | M | 1961 | 2025-12-08 | Discontinued | 2025-12-17 | 11:05 | 150 | 2026-01-07 | Adverse event |
| WYN-204-201 | 101 | 101-007 | F | 1970 | 2025-12-17 | On treatment | 2025-12-29 | 12:30 | 150 |   |   |
| WYN-204-201 | 101 | 101-008 | F | 1952 | 2025-12-18 | On treatment | 2025-12-29 | 09:35 | 150 |   |   |
| WYN-204-201 | 102 | 102-001 | M | 1978 | 2025-10-03 | Discontinued | 2025-10-23 | 12:07 | 150 | 2026-01-28 | Adverse event |
| WYN-204-201 | 102 | 102-002 | F | 1955 | 2025-10-17 | Discontinued | 2025-11-03 | 09:40 | 150 | 2025-12-28 | Withdrawal by subject |
| WYN-204-201 | 102 | 102-003 | M | 1949 | 2025-10-28 | Screen failure |   |   |   |   | Withdrawal of consent |
| WYN-204-201 | 102 | 102-004 | F | 1957 | 2025-10-30 | On treatment | 2025-11-10 | 10:10 | 150 |   |   |
| WYN-204-201 | 102 | 102-005 | M | 1977 | 2025-10-31 | Discontinued | 2025-11-14 | 10:40 | 150 | 2025-12-29 | Adverse event |
| WYN-204-201 | 102 | 102-006 | F | 1955 | 2025-11-12 | Discontinued | 2025-11-20 | 10:00 | 150 | 2026-01-31 | Adverse event |
| WYN-204-201 | 102 | 102-007 | M | 1961 | 2025-11-17 | On treatment | 2025-12-01 | 10:58 | 150 |   |   |
| WYN-204-201 | 102 | 102-008 | M | 1962 | 2025-12-17 | Screen failure |   |   |   |   | Eligibility criteria not met |
| WYN-204-201 | 102 | 102-009 | M | 1962 | 2026-01-12 | On treatment | 2026-01-27 | 10:51 | 120 |   |   |
| WYN-204-201 | 103 | 103-001 | M | 1952 | 2025-09-22 | Discontinued | 2025-10-07 | 09:45 | 150 | 2025-12-01 | Progressive disease |
| WYN-204-201 | 103 | 103-002 | M | 1977 | 2025-10-21 | On treatment | 2025-11-06 | 10:50 | 150 |   |   |
| WYN-204-201 | 103 | 103-003 | F | 1974 | 2025-10-28 | On treatment | 2025-11-10 | 11:57 | 150 |   |   |
| WYN-204-201 | 103 | 103-004 | F | 1969 | 2025-12-09 | On treatment | 2025-12-22 | 09:05 | 150 |   |   |
| WYN-204-201 | 103 | 103-005 | F | 1960 | 2025-12-31 | Screen failure |   |   |   |   | Eligibility criteria not met |
| WYN-204-201 | 103 | 103-006 | M | 1958 | 2026-01-28 | In screening |   |   |   |   |   |
| WYN-204-201 | 104 | 104-001 | F | 1944 | 2025-09-19 | Discontinued | 2025-10-06 | 10:15 | 150 | 2026-01-07 | Progressive disease |
| WYN-204-201 | 104 | 104-002 | F | 1966 | 2025-10-01 | Screen failure |   |   |   |   | Eligibility criteria not met |
| WYN-204-201 | 104 | 104-003 | F | 1952 | 2025-11-07 | On treatment | 2025-11-17 | 09:27 | 150 |   |   |
| WYN-204-201 | 104 | 104-004 | M | 1968 | 2025-12-17 | On treatment | 2025-12-29 | 09:55 | 150 |   |   |
| WYN-204-201 | 104 | 104-005 | F | 1944 | 2026-01-09 | On treatment | 2026-01-28 | 12:00 | 120 |   |   |
| WYN-204-201 | 105 | 105-001 | M | 1969 | 2025-09-19 | On treatment | 2025-10-02 | 09:55 | 150 |   |   |
| WYN-204-201 | 105 | 105-002 | F | 1944 | 2025-10-31 | On treatment | 2025-11-21 | 11:55 | 150 |   |   |
| WYN-204-201 | 105 | 105-003 | F | 1970 | 2025-11-14 | Discontinued | 2025-11-25 | 12:35 | 150 | 2025-12-22 | Adverse event |
| WYN-204-201 | 105 | 105-004 | F | 1963 | 2025-12-12 | On treatment | 2025-12-29 | 09:59 | 150 |   |   |
| WYN-204-201 | 201 | 201-001 | M | 1948 | 2025-09-25 | Discontinued | 2025-10-08 | 09:49 | 150 | 2025-12-19 | Withdrawal by subject |
| WYN-204-201 | 201 | 201-002 | M | 1968 | 2025-09-30 | On treatment | 2025-10-13 | 12:22 | 150 |   |   |
| WYN-204-201 | 201 | 201-003 | F | 1948 | 2025-10-08 | Screen failure |   |   |   |   | Withdrawal of consent |
| WYN-204-201 | 201 | 201-004 | M | 1976 | 2025-11-17 | On treatment | 2025-11-28 | 09:00 | 150 |   |   |
| WYN-204-201 | 201 | 201-005 | M | 1963 | 2025-12-16 | On treatment | 2025-12-31 | 10:05 | 150 |   |   |
| WYN-204-201 | 201 | 201-006 | F | 1959 | 2026-01-12 | On treatment | 2026-01-23 | 10:30 | 120 |   |   |
| WYN-204-201 | 202 | 202-001 | M | 1944 | 2025-10-02 | On treatment | 2025-10-20 | 12:02 | 150 |   |   |
| WYN-204-201 | 202 | 202-002 | M | 1975 | 2025-10-03 | Screen failure |   |   |   |   | Eligibility criteria not met |
| WYN-204-201 | 202 | 202-003 | F | 1953 | 2025-11-28 | On treatment | 2025-12-15 | 12:31 | 150 |   |   |
| WYN-204-201 | 202 | 202-004 | M | 1973 | 2025-12-31 | On treatment | 2026-01-15 | 09:00 | 120 |   |   |
| WYN-204-201 | 202 | 202-005 | M | 1953 | 2026-01-09 | On treatment | 2026-01-26 | 12:06 | 120 |   |   |

## WYN204201\_EXPOSURE\_20260306.csv

[Open the file](inputs/WYN204201_EXPOSURE_20260306.csv) · CSV table, 4 KB

| STUDYID | SITEID | SUBJID | SEX | BRTHYR | ICFDT | SUBJSTAT | FDOSEDT | FDOSETM | DOSEMG | LDOSEDT | DISCREAS |
|---|---|---|---|---|---|---|---|---|---|---|---|
| WYN-204-201 | 101 | 101-001 | F | 1967 | 2025-09-11 | Discontinued | 2025-09-26 | 11:30 | 150 | 2025-10-23 | Progressive disease |
| WYN-204-201 | 101 | 101-002 | M | 1956 | 2025-09-30 | On treatment | 2025-10-17 | 12:33 | 150 |   |   |
| WYN-204-201 | 101 | 101-003 | M | 1978 | 2025-10-15 | Discontinued | 2025-10-27 | 11:20 | 150 | 2025-12-14 | Progressive disease |
| WYN-204-201 | 101 | 101-004 | M | 1966 | 2025-10-17 | Screen failure |   |   |   |   | Eligibility criteria not met |
| WYN-204-201 | 101 | 101-005 | F | 1970 | 2025-11-03 | Discontinued | 2025-11-10 | 11:15 | 150 | 2025-12-10 | Progressive disease |
| WYN-204-201 | 101 | 101-006 | M | 1961 | 2025-12-08 | Discontinued | 2025-12-17 | 11:05 | 150 | 2026-01-07 | Adverse event |
| WYN-204-201 | 101 | 101-007 | F | 1970 | 2025-12-17 | On treatment | 2025-12-29 | 12:30 | 150 |   |   |
| WYN-204-201 | 101 | 101-008 | F | 1952 | 2025-12-18 | On treatment | 2025-12-29 | 09:35 | 150 |   |   |
| WYN-204-201 | 102 | 102-001 | M | 1978 | 2025-10-03 | Discontinued | 2025-10-23 | 12:07 | 150 | 2026-01-28 | Adverse event |
| WYN-204-201 | 102 | 102-002 | F | 1955 | 2025-10-17 | Discontinued | 2025-11-03 | 09:40 | 150 | 2025-12-28 | Withdrawal by subject |
| WYN-204-201 | 102 | 102-003 | M | 1949 | 2025-10-28 | Screen failure |   |   |   |   | Withdrawal of consent |
| WYN-204-201 | 102 | 102-004 | F | 1957 | 2025-10-30 | On treatment | 2025-11-10 | 10:10 | 150 |   |   |
| WYN-204-201 | 102 | 102-005 | M | 1977 | 2025-10-31 | Discontinued | 2025-11-14 | 10:40 | 150 | 2025-12-29 | Adverse event |
| WYN-204-201 | 102 | 102-006 | F | 1955 | 2025-11-12 | Discontinued | 2025-11-20 | 10:00 | 150 | 2026-01-31 | Adverse event |
| WYN-204-201 | 102 | 102-007 | M | 1961 | 2025-11-17 | On treatment | 2025-12-01 | 10:58 | 150 |   |   |
| WYN-204-201 | 102 | 102-008 | M | 1962 | 2025-12-17 | Screen failure |   |   |   |   | Eligibility criteria not met |
| WYN-204-201 | 102 | 102-009 | M | 1962 | 2026-01-12 | On treatment | 2026-01-27 | 10:51 | 120 |   |   |
| WYN-204-201 | 103 | 103-001 | M | 1952 | 2025-09-22 | Discontinued | 2025-10-07 | 09:45 | 150 | 2025-12-01 | Progressive disease |
| WYN-204-201 | 103 | 103-002 | M | 1977 | 2025-10-21 | Discontinued | 2025-11-06 | 10:50 | 150 | 2026-02-07 | Progressive disease |
| WYN-204-201 | 103 | 103-003 | F | 1974 | 2025-10-28 | Discontinued | 2025-11-10 | 11:57 | 150 | 2026-02-15 | Adverse event |
| WYN-204-201 | 103 | 103-004 | F | 1969 | 2025-12-09 | On treatment | 2025-12-22 | 09:05 | 150 |   |   |
| WYN-204-201 | 103 | 103-005 | F | 1960 | 2025-12-31 | Screen failure |   |   |   |   | Eligibility criteria not met |
| WYN-204-201 | 103 | 103-006 | M | 1958 | 2026-01-28 | On treatment | 2026-02-09 | 12:50 | 120 |   |   |
| WYN-204-201 | 104 | 104-001 | F | 1944 | 2025-09-19 | Discontinued | 2025-10-06 | 10:15 | 150 | 2026-01-07 | Progressive disease |
| WYN-204-201 | 104 | 104-002 | F | 1966 | 2025-10-01 | Screen failure |   |   |   |   | Eligibility criteria not met |
| WYN-204-201 | 104 | 104-003 | F | 1952 | 2025-11-07 | Discontinued | 2025-11-17 | 09:27 | 150 | 2026-02-22 | Progressive disease |
| WYN-204-201 | 104 | 104-004 | M | 1968 | 2025-12-17 | Discontinued | 2025-12-29 | 09:55 | 150 | 2026-02-18 | Progressive disease |
| WYN-204-201 | 104 | 104-005 | F | 1944 | 2026-01-09 | On treatment | 2026-01-28 | 12:00 | 120 |   |   |
| WYN-204-201 | 105 | 105-001 | M | 1969 | 2025-09-19 | On treatment | 2025-10-02 | 09:55 | 150 |   |   |
| WYN-204-201 | 105 | 105-002 | F | 1944 | 2025-10-31 | On treatment | 2025-11-21 | 11:55 | 150 |   |   |
| WYN-204-201 | 105 | 105-003 | F | 1970 | 2025-11-14 | Discontinued | 2025-11-25 | 12:35 | 150 | 2025-12-22 | Adverse event |
| WYN-204-201 | 105 | 105-004 | F | 1963 | 2025-12-12 | On treatment | 2025-12-29 | 09:59 | 150 |   |   |
| WYN-204-201 | 105 | 105-005 | M | 1958 | 2026-02-17 | On treatment | 2026-03-02 | 12:25 | 120 |   |   |
| WYN-204-201 | 201 | 201-001 | M | 1948 | 2025-09-25 | Discontinued | 2025-10-08 | 09:49 | 150 | 2025-12-19 | Withdrawal by subject |
| WYN-204-201 | 201 | 201-002 | M | 1968 | 2025-09-30 | On treatment | 2025-10-13 | 12:22 | 150 |   |   |
| WYN-204-201 | 201 | 201-003 | F | 1948 | 2025-10-08 | Screen failure |   |   |   |   | Withdrawal of consent |
| WYN-204-201 | 201 | 201-004 | M | 1976 | 2025-11-17 | On treatment | 2025-11-28 | 09:00 | 150 |   |   |
| WYN-204-201 | 201 | 201-005 | M | 1963 | 2025-12-16 | On treatment | 2025-12-31 | 10:05 | 150 |   |   |
| WYN-204-201 | 201 | 201-006 | F | 1959 | 2026-01-12 | On treatment | 2026-01-23 | 10:30 | 120 |   |   |
| WYN-204-201 | 201 | 201-007 | M | 1975 | 2026-02-12 | On treatment | 2026-02-26 | 12:20 | 120 |   |   |
| WYN-204-201 | 202 | 202-001 | M | 1944 | 2025-10-02 | On treatment | 2025-10-20 | 12:02 | 150 |   |   |
| WYN-204-201 | 202 | 202-002 | M | 1975 | 2025-10-03 | Screen failure |   |   |   |   | Eligibility criteria not met |
| WYN-204-201 | 202 | 202-003 | F | 1953 | 2025-11-28 | On treatment | 2025-12-15 | 12:31 | 150 |   |   |
| WYN-204-201 | 202 | 202-004 | M | 1973 | 2025-12-31 | On treatment | 2026-01-15 | 09:00 | 120 |   |   |
| WYN-204-201 | 202 | 202-005 | M | 1953 | 2026-01-09 | On treatment | 2026-01-26 | 12:06 | 120 |   |   |

## WYN204201\_Lab\_Grading\_Rules\_v1.1.docx

[Open the file](inputs/WYN204201_Lab_Grading_Rules_v1.1.docx) · Word document, 40 KB

**Laboratory Toxicity Grading Rules**

| **Item**         | **Detail**                                                                                                                                    |
|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| Study            | WYN-204-201: open-label Phase 2 study of oral WYN-204 (days 1 to 14 of each 21-day cycle) in previously treated advanced biliary tract cancer |
| Grading standard | NCI CTCAE version 5.0, laboratory criteria only                                                                                               |
| Version          | 1.1, 2 March 2026. Adds section 6 (liver screen) and the corrected calcium rule. Replaces 1.0, 14 January 2026.                               |
| Author           | Alice Parker, Senior Biostatistician                                                                                                          |
| Approved         | Alan Rodriguez, MD, Medical Monitor                                                                                                           |

#### 1. Purpose

These rules turn the cumulative central laboratory transfer into graded results and a table of worst on-treatment grades for the monthly safety review. Grades come from the laboratory value alone. Nothing here replaces the investigator’s adverse event reporting.

#### 2. Which results count

- Subjects: everyone with a first dose date in the exposure file. Screen failures and subjects still in screening are left out of all outputs.

- Revisions: where a result has more than one revision, use only the highest revision number. If that revision is a cancellation, there is no result.

- Cancelled tests have no value and are not graded.

- Potassium with comment code HM (moderate hemolysis) is not graded and cannot serve as baseline. Other tests with that code on the sample are used as reported.

- A result reported as “\<x” is treated as x.

- Unscheduled draws count in the same way as scheduled ones.

#### 3. Baseline and on-treatment period

- Baseline is the last gradable result for that test collected at or before the date and time of first dose. If the collection time is missing on the day of first dose, treat the draw as pre-dose.

- On treatment means collected after first dose and up to 30 days after the last dose date, inclusive. For subjects with no last dose date, everything after first dose is on treatment.

- Results later than that are graded and shown as follow-up, but do not count toward worst grades.

- Study day is the collection date minus the first dose date, plus 1 for dates on or after first dose. There is no day 0.

#### 4. Grading table

Absolute limits are in the units shown. Sites 201 and 202 are reported in SI units, so convert results and their reference limits first: hemoglobin and albumin g/L × 0.1 = g/dL; calcium mmol/L × 4.008 = mg/dL; magnesium mmol/L × 2.431 = mg/dL. 10E3/uL and 10E9/L are the same number. Round converted values, corrected calcium, and multiples of ULN or baseline to 2 decimals (half up) before comparing them with a limit. LLN and ULN are the ones on the result’s own record.

| **CTCAE term**                                      | **Test** | **Grade 1**              | **Grade 2**                                      | **Grade 3**                               | **Grade 4**         |
|-----------------------------------------------------|----------|--------------------------|--------------------------------------------------|-------------------------------------------|---------------------|
| Anemia                                              | HGB      | \< LLN to 10.0 g/dL      | \< 10.0 to 8.0                                   | \< 8.0                                    | not graded from lab |
| White blood cell decreased                          | WBC      | \< LLN to 3.0 × 10E3/uL  | \< 3.0 to 2.0                                    | \< 2.0 to 1.0                             | \< 1.0              |
| Neutrophil count decreased                          | NEUT     | \< LLN to 1.5 × 10E3/uL  | \< 1.5 to 1.0                                    | \< 1.0 to 0.5                             | \< 0.5              |
| Lymphocyte count decreased                          | LYM      | \< LLN to 0.8 × 10E3/uL  | \< 0.8 to 0.5                                    | \< 0.5 to 0.2                             | \< 0.2              |
| Platelet count decreased                            | PLAT     | \< LLN to 75 × 10E3/uL   | \< 75 to 50                                      | \< 50 to 25                               | \< 25               |
| Hypokalemia                                         | K        | \< LLN to 3.0 mmol/L     | not used (a)                                     | \< 3.0 to 2.5                             | \< 2.5              |
| Hyperkalemia                                        | K        | \> ULN to 5.5 mmol/L     | \> 5.5 to 6.0                                    | \> 6.0 to 7.0                             | \> 7.0              |
| Hyponatremia                                        | SODIUM   | \< LLN to 130 mmol/L     | 125 to 129 (a)                                   | 120 to 124                                | \< 120              |
| Hypernatremia                                       | SODIUM   | \> ULN to 150 mmol/L     | \> 150 to 155                                    | \> 155 to 160                             | \> 160              |
| Hypoalbuminemia                                     | ALB      | \< LLN to 3.0 g/dL       | \< 3.0 to 2.0                                    | \< 2.0                                    | not graded from lab |
| Hypocalcemia (b)                                    | CA       | \< LLN to 8.0 mg/dL      | \< 8.0 to 7.0                                    | \< 7.0 to 6.0                             | \< 6.0              |
| Hypercalcemia (b)                                   | CA       | \> ULN to 11.5 mg/dL     | \> 11.5 to 12.5                                  | \> 12.5 to 13.5                           | \> 13.5             |
| Hypomagnesemia                                      | MG       | \< LLN to 1.2 mg/dL      | \< 1.2 to 0.9                                    | \< 0.9 to 0.7                             | \< 0.7              |
| ALT increased, AST increased: baseline normal       | ALT, AST | \> ULN to 3.0 × ULN      | \> 3.0 to 5.0 × ULN                              | \> 5.0 to 20.0 × ULN                      | \> 20.0 × ULN       |
| ALT increased, AST increased: baseline abnormal (c) | ALT, AST | 1.5 to 3.0 × baseline    | \> 3.0 to 5.0 × baseline                         | \> 5.0 to 20.0 × baseline                 | \> 20.0 × baseline  |
| ALP increased: baseline normal                      | ALP      | \> ULN to 2.5 × ULN      | \> 2.5 to 5.0 × ULN                              | \> 5.0 to 20.0 × ULN                      | \> 20.0 × ULN       |
| ALP increased: baseline abnormal (c)                | ALP      | 2.0 to 2.5 × baseline    | \> 2.5 to 5.0 × baseline                         | \> 5.0 to 20.0 × baseline                 | \> 20.0 × baseline  |
| Blood bilirubin increased: baseline normal          | BILI     | \> ULN to 1.5 × ULN      | \> 1.5 to 3.0 × ULN                              | \> 3.0 to 10.0 × ULN                      | \> 10.0 × ULN       |
| Blood bilirubin increased: baseline abnormal (c)    | BILI     | \> 1.0 to 1.5 × baseline | \> 1.5 to 3.0 × baseline                         | \> 3.0 to 10.0 × baseline                 | \> 10.0 × baseline  |
| Creatinine increased (d)                            | CREAT    | \> ULN to 1.5 × ULN      | \> 1.5 to 3.0 × baseline, or \> 1.5 to 3.0 × ULN | \> 3.0 × baseline, or \> 3.0 to 6.0 × ULN | \> 6.0 × ULN        |

A value that meets none of the grades is grade 0.

\(a\) CTCAE separates these grades by symptoms. We take the asymptomatic reading.

\(b\) Corrected calcium = reported calcium + 0.8 × (4.0 − albumin), in mg/dL and g/dL, using albumin from the same accession, when that albumin is below 4.0. At 4.0 or above use reported calcium. With no albumin on the accession, calcium is not graded.

\(c\) Baseline abnormal means baseline above its ULN. Multiples of baseline apply to results after first dose only. Results up to first dose, including baseline itself, are graded against ULN.

\(d\) If the ULN reading and the baseline reading differ, take the higher grade. Results up to first dose use the ULN reading only.

#### 5. Treatment-emergent grades

- An on-treatment result is treatment-emergent when its grade is higher than the baseline grade for the same term.

- For ALT, AST, ALP and bilirubin with an abnormal baseline, the grade is already relative to baseline, so any on-treatment grade of 1 or more is treatment-emergent.

- With no baseline result, take the baseline as normal and its grade as 0, and grade against ULN.

- Worst grade is the highest treatment-emergent grade per subject and term. Where it occurs more than once, report the first.

#### 6. Liver screen

List every on-treatment draw with ALT or AST at or above 3 × ULN where total bilirubin is at or above 2 × ULN on the same draw or on another on-treatment draw up to 14 days later. Use ULN here for all subjects, whatever the baseline. ALP is shown for the reviewer and is not used to exclude anyone. This is a screen for medical review, not a Hy’s Law determination.

#### 7. Output workbook

One workbook per transfer, named WYN204201_LABTOX_YYYYMMDD.xlsx with the date of the laboratory transfer, and these four sheets:

| **Sheet** | **One row per**                                                                            | **Columns**                                                                                                                                                                                                                                                 |
|-----------|--------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SUMMARY   | CTCAE term (all 18, in the order of section 4)                                             | Term; N with at least one graded on-treatment result; n and % with worst treatment-emergent grade 1, 2, 3, 4; n and % any grade; n and % grade 3 or higher. Percentages use that term’s N, 1 decimal.                                                       |
| SUBJECT   | Dosed subject and term with a treatment-emergent grade                                     | Subject; term; baseline result, unit, date and grade; worst grade; date, study day, visit and result where it was first reached; date and grade of the latest on-treatment result.                                                                          |
| RESULTS   | Current result and term, dosed subjects only (potassium, sodium and calcium give two rows) | Subject; visit; accession; collection date and time; study day; test; result, unit, LLN and ULN as reported; value used for grading; period (pre-dose, on treatment, follow-up); baseline flag; term; grade; treatment-emergent flag; reason if not graded. |
| LIVER     | Draw meeting section 6                                                                     | Subject; draw date; study day; ALT, AST and ALP as × ULN; date and × ULN of the first bilirubin that qualifies; baseline ALT, AST and bilirubin as × ULN.                                                                                                   |

The program should stop with a clear message if a transfer contains a test code or unit it does not know.
