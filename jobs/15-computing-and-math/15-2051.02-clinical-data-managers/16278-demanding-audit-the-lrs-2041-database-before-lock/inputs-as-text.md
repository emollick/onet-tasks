# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LRS-2041\_EDC\_build\_3.0\_release\_notes.pdf

[Open the file](inputs/LRS-2041_EDC_build_3.0_release_notes.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
LRS-2041 EDC build 3.0 release notes, final 16-MAR-2026
Page 1
LRS-2041 EDC build 3.0: release notes
Released to production 16-MAR-2026, 02:00 UTC. Prepared by Logan Wright, EDC Systems. Reviewed by Kwame
Myers, study lead data manager, 11-MAR-2026.
1. Reason for release
Protocol Amendment 3 (approved 19-FEB-2026) and change requests gathered since go-live of build 2.0 on
12-SEP-2025.
2. Changes
Request
Form / area
Change
CR-112
VS
Weight range check widened to 35 to 200 kg.
CR-114
CM
CMDOSE changed from number plus unit list to free text, to allow combination inhalers.
CR-115
SIXMWT
Help text added: distance is total meters, not laps.
CR-118
AE
DEVREL: "Unlikely related" added, as in Amendment 3. The list now has five answers, coded
1 to 5 in order of strength. Lists are in Appendix A.
CR-121
Casebook
Casebook signature is kept when a form is edited later. In build 2.0 any edit set the casebook
back to unsigned, and investigators complained about repeat requests. The signature status
report shows the most recent signature.
CR-123
Clinical view export
Labels are now read once from the current form library instead of form by form. The nightly
export runs in 4 minutes instead of 50.
CR-125
Coding
AEDECOD screen shows the MedDRA version.
CR-127
Audit trail export
Session ID and FORM_VER columns added. FORM_VER is the form version in force at that
save.
3. Deployment
No data were migrated. A form saved under 2.0 stays on 2.0, and shows its 2.0 lists on screen, until a site user next
saves it; it then moves to 3.0. Stored values carry over as they are. Coding, source verification marks and signatures do
not count as a save.
Site notice SN-07 (12-MAR-2026) told sites about the new relationship answer. No retraining was required.
4. Testing
14 scripts run in UAT 04 to 10-MAR-2026, all passed. Test subjects were created new in build 3.0. Export labels were
checked against the 3.0 library for all forms.
5. Environment
Hosting unchanged. Sponsor users and contract monitors connect through the company VPN (outbound address
192.0.2.40). Sites connect directly from their own networks.
Appendix A. Code lists
Field
Build 2.0
Build 3.0
DEVREL
1 Not related
2 Possibly related
3 Probably related
4 Definitely related
1 Not related
2 Unlikely related
3 Possibly related
4 Probably related
5 Definitely related
AESER
1 Yes, 2 No
no change
AESEV
1 Mild, 2 Moderate, 3 Severe
no change

--- page 2 of 2 ---
LRS-2041 EDC build 3.0 release notes, final 16-MAR-2026
Page 2
Field
Build 2.0
Build 3.0
AEOUT
1 Recovered / resolved, 2 Ongoing at last report
no change
SEX
1 Male, 2 Female
no change
ETHNIC
1 Hispanic or Latino, 2 Not Hispanic or Latino
no change
RACE
1 White, 2 Black or African American, 3 Asian, 4 Other,
9 Not reported
no change
SMOKE
1 Current, 2 Former, 3 Never
no change
DSSTAT
1 Completed, 2 Withdrawn
no change
Audit trail action codes: I insert, U update, C coding, V source verification, S signature.
```

## LRS-2041\_EDC\_extract\_2026-08-07.xlsx

[Open the file](inputs/LRS-2041_EDC_extract_2026-08-07.xlsx) · Excel workbook, 165 KB

**Sheet: EXPORT\_INFO**

| Item | Value |
|---|---|
| Study | LRS-2041 |
| Export | Clinical view, decoded labels, all sites |
| Run (UTC) | 2026-08-07T21:40:12Z |
| Run by | u9005 |
| Form library | 3.0 |
| Subjects | 214 |
| Treatment assignment | Not included (blinded) |
| DM records | 214 |
| MH records | 214 |
| VS records | 627 |
| ABG records | 413 |
| SPIRO records | 413 |
| SIXMWT records | 413 |
| DEVICE records | 413 |
| AE records | 342 |
| CM records | 439 |
| DISP records | 214 |

**Sheet: DM**

| SITE | SUBJID | VISIT | REC | CONSDT | BRTHYR | AGE | SEX | ETHNIC | RACE |
|---|---|---|---|---|---|---|---|---|---|
| 01 | 01-001 | BL | 1 | 24-SEP-2025 | 1952 | 73 | Female | Not Hispanic or Latino | Asian |
| 01 | 01-002 | BL | 1 | 06-OCT-2025 | 1952 | 73 | Female | Not Hispanic or Latino | White |
| 01 | 01-003 | BL | 1 | 13-OCT-2025 | 1952 | 73 | Female | Not Hispanic or Latino | Black or African American |
| 01 | 01-004 | BL | 1 | 24-OCT-2025 | 1965 | 60 | Female | Not Hispanic or Latino | White |
| 01 | 01-005 | BL | 1 | 31-OCT-2025 | 1952 | 73 | Female | Not Hispanic or Latino | White |
| 01 | 01-006 | BL | 1 | 11-NOV-2025 | 1955 | 70 | Male | Not Hispanic or Latino | Asian |
| 01 | 01-007 | BL | 1 | 21-NOV-2025 | 1951 | 74 | Male | Not Hispanic or Latino | Black or African American |
| 01 | 01-008 | BL | 1 | 01-DEC-2025 | 1949 | 76 | Male | Not Hispanic or Latino | White |
| 01 | 01-009 | BL | 1 | 10-DEC-2025 | 1967 | 58 | Female | Not Hispanic or Latino | Black or African American |
| 01 | 01-010 | BL | 1 | 22-DEC-2025 | 1947 | 78 | Female | Not Hispanic or Latino | White |
| 01 | 01-011 | BL | 1 | 30-DEC-2025 | 1966 | 59 | Female | Not Hispanic or Latino | White |
| 01 | 01-012 | BL | 1 | 09-JAN-2026 | 1964 | 62 | Female | Not Hispanic or Latino | White |
| 01 | 01-013 | BL | 1 | 16-JAN-2026 | 1952 | 74 | Female | Not Hispanic or Latino | White |
| 01 | 01-014 | BL | 1 | 27-JAN-2026 | 1961 | 65 | Male | Not Hispanic or Latino | Black or African American |
| 01 | 01-015 | BL | 1 | 06-FEB-2026 | 1949 | 77 | Male | Not Hispanic or Latino | Black or African American |
| 01 | 01-016 | BL | 1 | 16-FEB-2026 | 1966 | 60 | Female | Not Hispanic or Latino | White |
| 01 | 01-017 | BL | 1 | 25-FEB-2026 | 1971 | 55 | Female | Not Hispanic or Latino | Black or African American |
| 01 | 01-018 | BL | 1 | 09-MAR-2026 | 1960 | 66 | Male | Not Hispanic or Latino | White |
| 01 | 01-019 | BL | 1 | 16-MAR-2026 | 1949 | 77 | Male | Not Hispanic or Latino | White |
| 01 | 01-020 | BL | 1 | 26-MAR-2026 | 1968 | 58 | Female | Hispanic or Latino | White |
| 01 | 01-021 | BL | 1 | 03-APR-2026 | 1956 | 70 | Male | Not Hispanic or Latino | White |
| 01 | 01-022 | BL | 1 | 14-APR-2026 | 1970 | 56 | Male | Hispanic or Latino | Black or African American |
| 02 | 02-001 | BL | 1 | 17-SEP-2025 | 1944 | 81 | Male | Not Hispanic or Latino | White |
| 02 | 02-002 | BL | 1 | 30-SEP-2025 | 1946 | 79 | Male | Not Hispanic or Latino | White |
| 02 | 02-003 | BL | 1 | 10-OCT-2025 | 1951 | 74 | Female | Not Hispanic or Latino | White |
| 02 | 02-004 | BL | 1 | 23-OCT-2025 | 1967 | 58 | Male | Not Hispanic or Latino | White |
| 02 | 02-005 | BL | 1 | 03-NOV-2025 | 1971 | 54 | Female | Not Hispanic or Latino | White |
| 02 | 02-006 | BL | 1 | 13-NOV-2025 | 1946 | 79 | Female | Not Hispanic or Latino | White |
| 02 | 02-007 | BL | 1 | 25-NOV-2025 | 1946 | 79 | Male | Not Hispanic or Latino | White |
| 02 | 02-008 | BL | 1 | 08-DEC-2025 | 1956 | 69 | Female | Not Hispanic or Latino | White |
| 02 | 02-009 | BL | 1 | 22-DEC-2025 | 1963 | 62 | Male | Not Hispanic or Latino | White |
| 02 | 02-010 | BL | 1 | 30-DEC-2025 | 1963 | 62 | Male | Not Hispanic or Latino | White |
| 02 | 02-011 | BL | 1 | 12-JAN-2026 | 1951 | 75 | Female | Not Hispanic or Latino | White |
| 02 | 02-012 | BL | 1 | 26-JAN-2026 | 1953 | 73 | Male | Not Hispanic or Latino | Black or African American |
| 02 | 02-013 | BL | 1 | 04-FEB-2026 | 1961 | 65 | Male | Not Hispanic or Latino | White |
| 02 | 02-014 | BL | 1 | 16-FEB-2026 | 1958 | 68 | Female | Not Hispanic or Latino | Black or African American |
| 02 | 02-015 | BL | 1 | 02-MAR-2026 | 1954 | 72 | Female | Not Hispanic or Latino | White |
| 02 | 02-016 | BL | 1 | 10-MAR-2026 | 1969 | 57 | Male | Not Hispanic or Latino | White |
| 02 | 02-017 | BL | 1 | 23-MAR-2026 | 1950 | 76 | Male | Not Hispanic or Latino | White |
| 02 | 02-018 | BL | 1 | 01-APR-2026 | 1968 | 58 | Female | Not Hispanic or Latino | White |
| 02 | 02-019 | BL | 1 | 14-APR-2026 | 1969 | 57 | Female | Not Hispanic or Latino | White |
| 03 | 03-001 | BL | 1 | 23-SEP-2025 | 1961 | 64 | Female | Not Hispanic or Latino | White |
| 03 | 03-002 | BL | 1 | 06-OCT-2025 | 1960 | 65 | Female | Not Hispanic or Latino | Black or African American |
| 03 | 03-003 | BL | 1 | 16-OCT-2025 | 1945 | 80 | Female | Not Hispanic or Latino | White |
| 03 | 03-004 | BL | 1 | 29-OCT-2025 | 1952 | 73 | Male | Not Hispanic or Latino | White |
| 03 | 03-005 | BL | 1 | 10-NOV-2025 | 1950 | 75 | Male | Not Hispanic or Latino | White |
| 03 | 03-006 | BL | 1 | 24-NOV-2025 | 1946 | 79 | Female | Not Hispanic or Latino | Asian |
| 03 | 03-007 | BL | 1 | 03-DEC-2025 | 1967 | 58 | Female | Not Hispanic or Latino | White |
| 03 | 03-008 | BL | 1 | 17-DEC-2025 | 1971 | 54 | Female | Not Hispanic or Latino | White |
| 03 | 03-009 | BL | 1 | 29-DEC-2025 | 1944 | 81 | Male | Not Hispanic or Latino | White |
| 03 | 03-010 | BL | 1 | 07-JAN-2026 | 1952 | 74 | Female | Not Hispanic or Latino | White |
| 03 | 03-011 | BL | 1 | 21-JAN-2026 | 1961 | 65 | Male | Not Hispanic or Latino | Black or African American |
| 03 | 03-012 | BL | 1 | 02-FEB-2026 | 1962 | 64 | Female | Not Hispanic or Latino | White |
| 03 | 03-013 | BL | 1 | 16-FEB-2026 | 1955 | 71 | Male | Not Hispanic or Latino | Black or African American |
| 03 | 03-014 | BL | 1 | 25-FEB-2026 | 1947 | 79 | Male | Hispanic or Latino | White |
| 03 | 03-015 | BL | 1 | 10-MAR-2026 | 1958 | 68 | Female | Not Hispanic or Latino | White |
| 03 | 03-016 | BL | 1 | 23-MAR-2026 | 1947 | 79 | Female | Not Hispanic or Latino | Not reported |
| 03 | 03-017 | BL | 1 | 02-APR-2026 | 1952 | 74 | Male | Not Hispanic or Latino | White |
| 03 | 03-018 | BL | 1 | 14-APR-2026 | 1962 | 64 | Male | Not Hispanic or Latino | White |

… (155 more rows in the original file)

**Sheet: MH**

| SITE | SUBJID | VISIT | REC | SMOKE | PACKYR | GOLD | HOMEO2 | EXACPY |
|---|---|---|---|---|---|---|---|---|
| 01 | 01-001 | BL | 1 | Former | 21 | 4 | 3 | 1 |
| 01 | 01-002 | BL | 1 | Current | 18 | 4 | 2 | 4 |
| 01 | 01-003 | BL | 1 | Former | 61 | 4 | 2 | 2 |
| 01 | 01-004 | BL | 1 | Former | 40 | 2 | 2 | 1 |
| 01 | 01-005 | BL | 1 | Never | 0 | 4 | 4 | 2 |
| 01 | 01-006 | BL | 1 | Former | 38 | 4 | 2 | 4 |
| 01 | 01-007 | BL | 1 | Former | 24 | 4 | 2 | 1 |
| 01 | 01-008 | BL | 1 | Former | 28 | 4 | 3 | 2 |
| 01 | 01-009 | BL | 1 | Former | 77 | 3 | 1 | 2 |
| 01 | 01-010 | BL | 1 | Former | 70 | 3 | 3 | 0 |
| 01 | 01-011 | BL | 1 | Former | 73 | 3 | 3 | 3 |
| 01 | 01-012 | BL | 1 | Former | 62 | 3 | 2 | 0 |
| 01 | 01-013 | BL | 1 | Current | 50 | 2 | 2 | 2 |
| 01 | 01-014 | BL | 1 | Former | 35 | 2 | 1 | 2 |
| 01 | 01-015 | BL | 1 | Former | 21 | 3 | 4 | 1 |
| 01 | 01-016 | BL | 1 | Former | 81 | 3 | 3 | 2 |
| 01 | 01-017 | BL | 1 | Former | 41 | 4 | 0 | 2 |
| 01 | 01-018 | BL | 1 | Current | 32 | 4 | 2 | 1 |
| 01 | 01-019 | BL | 1 | Former | 20 | 2 | 4 | 1 |
| 01 | 01-020 | BL | 1 | Former | 36 | 4 | 3 | 2 |
| 01 | 01-021 | BL | 1 | Former | 60 | 3 | 2 | 2 |
| 01 | 01-022 | BL | 1 | Current | 37 | 4 | 4 | 0 |
| 02 | 02-001 | BL | 1 | Current | 79 | 3 | 2 | 3 |
| 02 | 02-002 | BL | 1 | Former | 29 | 4 | 3 | 1 |
| 02 | 02-003 | BL | 1 | Current | 35 | 3 | 3 | 0 |
| 02 | 02-004 | BL | 1 | Current | 70 | 4 | 4 | 3 |
| 02 | 02-005 | BL | 1 | Former | 79 | 3 | 4 | 2 |
| 02 | 02-006 | BL | 1 | Former | 48 | 3 | 3 | 2 |
| 02 | 02-007 | BL | 1 | Former | 45 | 4 | 1 | 1 |
| 02 | 02-008 | BL | 1 | Former | 70 | 3 | 3 | 2 |
| 02 | 02-009 | BL | 1 | Current | 20 | 3 | 0 | 3 |
| 02 | 02-010 | BL | 1 | Former | 29 | 4 | 0 | 4 |
| 02 | 02-011 | BL | 1 | Current | 61 | 4 | 3 | 3 |
| 02 | 02-012 | BL | 1 | Former | 72 | 4 | 2 | 1 |
| 02 | 02-013 | BL | 1 | Former | 49 | 3 | 1 | 2 |
| 02 | 02-014 | BL | 1 | Current | 55 | 3 | 1 | 3 |
| 02 | 02-015 | BL | 1 | Current | 45 | 4 | 4 | 4 |
| 02 | 02-016 | BL | 1 | Current | 37 | 3 | 1 | 3 |
| 02 | 02-017 | BL | 1 | Former | 59 | 3 | 3 | 2 |
| 02 | 02-018 | BL | 1 | Former | 32 | 3 | 2 | 0 |
| 02 | 02-019 | BL | 1 | Current | 38 | 4 | 3 | 1 |
| 03 | 03-001 | BL | 1 | Current | 45 | 2 | 2 | 1 |
| 03 | 03-002 | BL | 1 | Former | 44 | 3 | 2 | 1 |
| 03 | 03-003 | BL | 1 | Former | 53 | 3 | 3 | 2 |
| 03 | 03-004 | BL | 1 | Former | 53 | 4 | 1 | 2 |
| 03 | 03-005 | BL | 1 | Current | 73 | 3 | 2 | 3 |
| 03 | 03-006 | BL | 1 | Former | 58 | 2 | 3 | 3 |
| 03 | 03-007 | BL | 1 | Former | 71 | 4 | 2 | 1 |
| 03 | 03-008 | BL | 1 | Former | 28 | 4 | 2 | 1 |
| 03 | 03-009 | BL | 1 | Former | 39 | 4 | 2 | 4 |
| 03 | 03-010 | BL | 1 | Former | 75 | 3 | 3 | 2 |
| 03 | 03-011 | BL | 1 | Former | 53 | 2 | 2 | 1 |
| 03 | 03-012 | BL | 1 | Former | 65 | 4 | 3 | 2 |
| 03 | 03-013 | BL | 1 | Former | 59 | 4 | 2 | 3 |
| 03 | 03-014 | BL | 1 | Former | 72 | 3 | 2 | 1 |
| 03 | 03-015 | BL | 1 | Former | 46 | 4 | 2 | 2 |
| 03 | 03-016 | BL | 1 | Former | 57 | 3 | 2 | 0 |
| 03 | 03-017 | BL | 1 | Former | 41 | 3 | 3 | 4 |
| 03 | 03-018 | BL | 1 | Never | 0 | 3 | 3 | 2 |

… (155 more rows in the original file)

**Sheet: VS**

| SITE | SUBJID | VISIT | REC | VSDT | HEIGHT | WEIGHT | BMI | SBP | DBP | HR | SPO2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 | 01-001 | BL | 1 | 02-OCT-2025 | 164 | 99.8 | 37.1 | 112 | 78 | 83 | 92 |
| 01 | 01-001 | W4 | 1 | 30-OCT-2025 |   | 97.8 | 36.4 | 112 | 67 | 91 | 95 |
| 01 | 01-002 | BL | 1 | 10-OCT-2025 | 164 | 74.2 | 27.6 | 115 | 76 | 80 | 96 |
| 01 | 01-002 | W4 | 1 | 10-NOV-2025 |   | 76.1 | 28.3 | 136 | 72 | 100 | 96 |
| 01 | 01-002 | W12 | 1 | 05-JAN-2026 |   | 74.7 | 27.8 | 116 | 65 | 75 | 95 |
| 01 | 01-003 | BL | 1 | 21-OCT-2025 | 161 | 82 | 31.6 | 150 | 81 | 83 | 92 |
| 01 | 01-003 | W4 | 1 | 18-NOV-2025 |   | 82.3 | 31.8 | 149 | 73 | 83 | 96 |
| 01 | 01-003 | W12 | 1 | 15-JAN-2026 |   | 83.9 | 32.4 | 131 | 86 | 81 | 92 |
| 01 | 01-004 | BL | 1 | 27-OCT-2025 | 162 | 68.6 | 26.1 | 126 | 75 | 97 | 94 |
| 01 | 01-004 | W4 | 1 | 25-NOV-2025 |   | 69.6 | 26.5 | 157 | 63 | 62 | 95 |
| 01 | 01-004 | W12 | 1 | 20-JAN-2026 |   | 69.5 | 26.5 | 150 | 71 | 76 | 96 |
| 01 | 01-005 | BL | 1 | 10-NOV-2025 | 156 | 87.8 | 36.1 | 125 | 65 | 83 | 90 |
| 01 | 01-005 | W4 | 1 | 08-DEC-2025 |   | 85.8 | 35.3 | 110 | 72 | 67 | 88 |
| 01 | 01-005 | W12 | 1 | 30-JAN-2026 |   | 88 | 36.2 | 152 | 81 | 92 | 95 |
| 01 | 01-006 | BL | 1 | 19-NOV-2025 | 183 | 72 | 21.5 | 134 | 77 | 102 | 88 |
| 01 | 01-006 | W4 | 1 | 17-DEC-2025 |   | 71.2 | 21.3 | 144 | 86 | 80 | 88 |
| 01 | 01-006 | W12 | 1 | 10-FEB-2026 |   | 68.9 | 20.6 | 117 | 62 | 75 | 92 |
| 01 | 01-007 | BL | 1 | 01-DEC-2025 | 172 | 110 | 37.2 | 142 | 77 | 63 | 93 |
| 01 | 01-007 | W4 | 1 | 29-DEC-2025 |   | 108.3 | 36.6 | 111 | 89 | 82 | 93 |
| 01 | 01-007 | W12 | 1 | 27-FEB-2026 |   | 108.4 | 36.6 | 127 | 72 | 74 | 90 |
| 01 | 01-008 | BL | 1 | 08-DEC-2025 | 174 | 91 | 30.1 | 141 | 79 | 89 | 93 |
| 01 | 01-008 | W4 | 1 | 05-JAN-2026 |   | 92.1 | 30.4 | 114 | 77 | 93 | 88 |
| 01 | 01-008 | W12 | 1 | 02-MAR-2026 |   | 91 | 30.1 | 156 | 65 | 102 | 92 |
| 01 | 01-009 | BL | 1 | 15-DEC-2025 | 151 | 107.2 | 47 | 118 | 79 | 87 | 90 |
| 01 | 01-009 | W4 | 1 | 12-JAN-2026 |   | 108.7 | 47.7 | 121 | 60 | 74 | 96 |
| 01 | 01-009 | W12 | 1 | 10-MAR-2026 |   | 108.7 | 47.7 | 124 | 64 | 76 | 94 |
| 01 | 01-010 | BL | 1 | 29-DEC-2025 | 156 | 75.4 | 31 | 144 | 76 | 91 | 88 |
| 01 | 01-010 | W4 | 1 | 29-JAN-2026 |   | 75.6 | 31.1 | 112 | 82 | 75 | 95 |
| 01 | 01-010 | W12 | 1 | 20-MAR-2026 |   | 76.9 | 31.6 | 141 | 79 | 85 | 94 |
| 01 | 01-011 | BL | 1 | 08-JAN-2026 | 148 | 61.1 | 27.9 | 133 | 64 | 96 | 94 |
| 01 | 01-011 | W4 | 1 | 09-FEB-2026 |   | 59.6 | 27.2 | 115 | 92 | 65 | 91 |
| 01 | 01-011 | W12 | 1 | 06-APR-2026 |   | 57.3 | 26.2 | 118 | 80 | 92 | 95 |
| 01 | 01-012 | BL | 1 | 15-JAN-2026 | 153 | 105.2 | 44.9 | 158 | 87 | 102 | 88 |
| 01 | 01-012 | W4 | 1 | 10-FEB-2026 |   | 107.4 | 45.9 | 156 | 81 | 77 | 89 |
| 01 | 01-012 | W12 | 1 | 08-APR-2026 |   | 105.6 | 45.1 | 156 | 67 | 64 | 90 |
| 01 | 01-013 | BL | 1 | 26-JAN-2026 | 150 | 111.5 | 49.6 | 138 | 81 | 100 | 90 |
| 01 | 01-013 | W4 | 1 | 23-FEB-2026 |   | 109.9 | 48.8 | 135 | 72 | 101 | 89 |
| 01 | 01-013 | W12 | 1 | 20-APR-2026 |   | 111.5 | 49.6 | 110 | 89 | 84 | 94 |
| 01 | 01-014 | BL | 1 | 05-FEB-2026 | 183 | 58.7 | 17.5 | 115 | 89 | 72 | 92 |
| 01 | 01-014 | W4 | 1 | 03-MAR-2026 |   | 58 | 17.3 | 128 | 92 | 90 | 88 |
| 01 | 01-014 | W12 | 1 | 04-MAY-2026 |   | 59.4 | 17.7 | 131 | 84 | 89 | 94 |
| 01 | 01-015 | BL | 1 | 09-FEB-2026 | 172 | 103.2 | 34.9 | 148 | 60 | 79 | 94 |
| 01 | 01-015 | W4 | 1 | 09-MAR-2026 |   | 100.5 | 34 | 138 | 61 | 86 | 95 |
| 01 | 01-015 | W12 | 1 | 01-MAY-2026 |   | 101.4 | 34.3 | 128 | 78 | 95 | 91 |
| 01 | 01-016 | BL | 1 | 23-FEB-2026 | 149 | 113.3 | 51 | 109 | 80 | 78 | 94 |
| 01 | 01-016 | W4 | 1 | 23-MAR-2026 |   | 113.8 | 51.3 | 121 | 82 | 98 | 92 |
| 01 | 01-016 | W12 | 1 | 21-MAY-2026 |   | 113.1 | 50.9 | 138 | 85 | 81 | 94 |
| 01 | 01-017 | BL | 1 | 03-MAR-2026 | 171 | 110.1 | 37.7 | 147 | 83 | 74 | 88 |
| 01 | 01-017 | W4 | 1 | 03-APR-2026 |   | 109.8 | 37.6 | 123 | 78 | 67 | 88 |
| 01 | 01-017 | W12 | 1 | 26-MAY-2026 |   | 112 | 38.3 | 138 | 61 | 84 | 95 |
| 01 | 01-018 | BL | 1 | 18-MAR-2026 | 184 | 72.3 | 21.4 | 143 | 80 | 75 | 91 |
| 01 | 01-018 | W4 | 1 | 17-APR-2026 |   | 70.7 | 20.9 | 128 | 83 | 96 | 95 |
| 01 | 01-018 | W12 | 1 | 10-JUN-2026 |   | 72.2 | 21.3 | 116 | 72 | 79 | 91 |
| 01 | 01-019 | BL | 1 | 25-MAR-2026 | 179 | 88.6 | 27.7 | 136 | 78 | 70 | 91 |
| 01 | 01-019 | W4 | 1 | 22-APR-2026 |   | 90 | 28.1 | 132 | 74 | 94 | 92 |
| 01 | 01-019 | W12 | 1 | 22-JUN-2026 |   | 91.9 | 28.7 | 115 | 64 | 83 | 93 |
| 01 | 01-020 | BL | 1 | 03-APR-2026 | 171 | 62.1 | 21.2 | 149 | 87 | 70 | 88 |
| 01 | 01-020 | W4 | 1 | 30-APR-2026 |   | 60.6 | 20.7 | 141 | 67 | 93 | 92 |
| 01 | 01-020 | W12 | 1 | 23-JUN-2026 |   | 58.5 | 20 | 128 | 69 | 95 | 91 |

… (568 more rows in the original file)

**Sheet: ABG**

| SITE | SUBJID | VISIT | REC | ABGDT | ABGTM | PH | PACO2 | HCO3 | PAO2 | O2FLOW |
|---|---|---|---|---|---|---|---|---|---|---|
| 01 | 01-001 | BL | 1 | 02-OCT-2025 | 12:47 | 7.375 | 60 | 34.7 | 61.8 | 3 |
| 01 | 01-002 | BL | 1 | 10-OCT-2025 | 09:36 | 7.389 | 53.8 | 32.1 | 72.9 | 2 |
| 01 | 01-002 | W12 | 1 | 05-JAN-2026 | 11:28 | 7.381 | 54.6 | 32 | 61 | 2 |
| 01 | 01-003 | BL | 1 | 21-OCT-2025 | 13:20 | 7.354 | 62.4 | 34.4 | 75.8 | 2 |
| 01 | 01-003 | W12 | 1 | 15-JAN-2026 | 08:26 | 7.372 | 56 | 32.2 | 58.6 | 2 |
| 01 | 01-004 | BL | 1 | 27-OCT-2025 | 11:19 | 7.389 | 54.4 | 32.5 | 61.6 | 2 |
| 01 | 01-004 | W12 | 1 | 20-JAN-2026 | 09:51 | 7.381 | 57.1 | 33.5 | 61.6 | 2 |
| 01 | 01-005 | BL | 1 | 10-NOV-2025 | 15:27 | 7.348 | 53.1 | 28.9 | 72.2 | 4 |
| 01 | 01-005 | W12 | 1 | 30-JAN-2026 | 13:41 | 7.355 | 50.1 | 27.7 | 75.5 | 4 |
| 01 | 01-006 | BL | 1 | 19-NOV-2025 | 12:13 | 7.381 | 57.6 | 33.8 | 70.1 | 2 |
| 01 | 01-006 | W12 | 1 | 10-FEB-2026 | 11:34 | 7.395 | 50.9 | 30.8 | 73.6 | 2 |
| 01 | 01-007 | BL | 1 | 01-DEC-2025 | 09:10 | 7.362 | 52.5 | 29.5 | 69.6 | 2 |
| 01 | 01-007 | W12 | 1 | 27-FEB-2026 | 09:18 | 7.364 | 50.5 | 28.5 | 73.4 | 1 |
| 01 | 01-008 | BL | 1 | 08-DEC-2025 | 09:08 | 7.352 | 53.1 | 29.1 | 70.9 | 3 |
| 01 | 01-008 | W12 | 1 | 02-MAR-2026 | 10:17 | 7.371 | 47.2 | 27 | 60.2 | 3 |
| 01 | 01-009 | BL | 1 | 15-DEC-2025 | 12:44 | 7.374 | 56.2 | 32.4 | 63.4 | 1 |
| 01 | 01-009 | W12 | 1 | 10-MAR-2026 | 10:08 | 7.381 | 54.2 | 31.8 | 62.5 | 1 |
| 01 | 01-010 | BL | 1 | 29-DEC-2025 | 10:28 | 7.362 | 52.5 | 29.5 | 69.9 | 3 |
| 01 | 01-010 | W12 | 1 | 20-MAR-2026 | 15:54 | 7.386 | 43.7 | 25.9 | 62.9 | 4 |
| 01 | 01-011 | BL | 1 | 08-JAN-2026 | 13:33 | 7.373 | 53.6 | 30.9 | 70.8 | 3 |
| 01 | 01-011 | W12 | 1 | 06-APR-2026 | 14:22 | 7.366 | 56 | 31.7 | 57.9 | 3 |
| 01 | 01-012 | BL | 1 | 15-JAN-2026 | 15:02 | 7.348 | 60.5 | 32.9 | 77 | 2 |
| 01 | 01-012 | W12 | 1 | 08-APR-2026 | 13:08 | 7.358 | 57.8 | 32.1 | 58 | 3 |
| 01 | 01-013 | BL | 1 | 26-JAN-2026 | 13:12 | 7.353 | 56.8 | 31.2 | 61.5 | 2 |
| 01 | 01-013 | W12 | 1 | 20-APR-2026 | 14:45 | 7.375 | 49.1 | 28.4 | 58.3 | 2 |
| 01 | 01-014 | BL | 1 | 05-FEB-2026 | 15:30 | 7.382 | 56.4 | 33.1 | 63.5 | 1 |
| 01 | 01-014 | W12 | 1 | 04-MAY-2026 | 08:20 | 7.409 | 48.5 | 30.3 | 64 | 1 |
| 01 | 01-015 | BL | 1 | 09-FEB-2026 | 13:04 | 7.373 | 60.9 | 35.1 | 76.6 | 4 |
| 01 | 01-015 | W12 | 1 | 01-MAY-2026 | 13:21 | 7.385 | 57.4 | 34 | 65.2 | 4 |
| 01 | 01-016 | BL | 1 | 23-FEB-2026 | 08:48 | 7.353 | 60.6 | 33.3 | 71.9 | 3 |
| 01 | 01-016 | W12 | 1 | 21-MAY-2026 | 08:51 | 7.364 | 57.6 | 32.5 | 65.3 | 4 |
| 01 | 01-017 | BL | 1 | 03-MAR-2026 | 09:43 | 7.348 | 58.9 | 32 | 64.3 | 0 |
| 01 | 01-017 | W12 | 1 | 26-MAY-2026 | 11:25 | 7.36 | 52.8 | 29.5 | 76.6 | 0 |
| 01 | 01-018 | BL | 1 | 18-MAR-2026 | 08:34 | 7.362 | 59.5 | 33.4 | 65 | 2 |
| 01 | 01-018 | W12 | 1 | 10-JUN-2026 | 14:41 | 7.372 | 56 | 32.2 | 70.1 | 1 |
| 01 | 01-019 | BL | 1 | 25-MAR-2026 | 12:19 | 7.361 | 53.8 | 30.1 | 64.4 | 4 |
| 01 | 01-019 | W12 | 1 | 22-JUN-2026 | 11:26 | 7.369 | 51.5 | 29.4 | 65 | 4 |
| 01 | 01-020 | BL | 1 | 03-APR-2026 | 12:11 | 7.383 | 57 | 33.6 | 70.1 | 3 |
| 01 | 01-020 | W12 | 1 | 23-JUN-2026 | 12:28 | 7.381 | 58 | 34 | 61.4 | 2 |
| 01 | 01-021 | BL | 1 | 13-APR-2026 | 14:48 | 7.373 | 55.1 | 31.7 | 61 | 2 |
| 01 | 01-021 | W12 | 1 | 07-JUL-2026 | 11:56 | 7.386 | 52.1 | 30.9 | 71.6 | 1 |
| 01 | 01-022 | BL | 1 | 22-APR-2026 | 15:17 | 7.351 | 53.1 | 29.1 | 59.8 | 4 |
| 02 | 02-001 | BL | 1 | 22-SEP-2025 | 12:27 | 7.373 | 61.8 | 35.6 | 65.7 | 2 |
| 02 | 02-001 | W12 | 1 | 18-DEC-2025 | 08:58 | 7.392 | 54.5 | 32.8 | 64 | 2 |
| 02 | 02-002 | BL | 1 | 06-OCT-2025 | 14:18 | 7.345 | 53.1 | 28.7 | 62.1 | 3 |
| 02 | 02-002 | W12 | 1 | 29-DEC-2025 | 09:51 | 7.349 | 52.7 | 28.7 | 71.5 | 3 |
| 02 | 02-003 | BL | 1 | 16-OCT-2025 | 15:20 | 7.385 | 61.6 | 36.5 | 58.2 | 3 |
| 02 | 02-003 | W12 | 1 | 08-JAN-2026 | 13:28 | 7.38 | 64.1 | 37.5 | 55.2 | 3 |
| 02 | 02-004 | BL | 1 | 03-NOV-2025 | 13:34 | 7.36 | 57.2 | 32 | 58.8 | 4 |
| 02 | 02-004 | W12 | 1 | 26-JAN-2026 | 10:30 | 7.381 | 48.1 | 28.2 | 70.9 | 5 |
| 02 | 02-005 | BL | 1 | 12-NOV-2025 | 08:03 | 7.38 | 57.4 | 33.6 | 54.5 | 4 |
| 02 | 02-005 | W12 | 1 | 09-FEB-2026 | 09:50 | 7.4 | 50.4 | 30.9 | 67.8 | 4 |
| 02 | 02-006 | BL | 1 | 18-NOV-2025 | 12:25 | 7.367 | 52.4 | 29.7 | 59.6 | 3 |
| 02 | 02-006 | W12 | 1 | 13-FEB-2026 | 09:09 | 7.391 | 45.4 | 27.2 | 75.4 | 4 |
| 02 | 02-007 | BL | 1 | 01-DEC-2025 | 13:52 | 7.355 | 61.8 | 34.1 | 63.3 | 1 |
| 02 | 02-007 | W12 | 1 | 25-FEB-2026 | 10:54 | 7.372 | 57.4 | 33 | 77.5 | 1 |
| 02 | 02-008 | BL | 1 | 16-DEC-2025 | 11:21 | 7.387 | 62.1 | 36.9 | 62 | 3 |
| 02 | 02-009 | BL | 1 | 26-DEC-2025 | 12:27 | 7.359 | 53.3 | 29.7 | 57.1 | 0 |
| 02 | 02-009 | W12 | 1 | 23-MAR-2026 | 08:36 | 7.371 | 46.7 | 26.8 | 66.2 | 0 |

… (354 more rows in the original file)

**Sheet: SPIRO**

| SITE | SUBJID | VISIT | REC | SPDT | FEV1 | FVC | FEV1PP |
|---|---|---|---|---|---|---|---|
| 01 | 01-001 | BL | 1 | 02-OCT-2025 | 1.01 | 2.62 | 39 |
| 01 | 01-002 | BL | 1 | 10-OCT-2025 | 1.13 | 2.85 | 43 |
| 01 | 01-002 | W12 | 1 | 05-JAN-2026 | 1.2 | 2.93 | 46 |
| 01 | 01-003 | BL | 1 | 21-OCT-2025 | 0.71 | 1.51 | 37 |
| 01 | 01-003 | W12 | 1 | 15-JAN-2026 | 0.82 | 1.68 | 43 |
| 01 | 01-004 | BL | 1 | 27-OCT-2025 | 1.1 | 2.61 | 45 |
| 01 | 01-004 | W12 | 1 | 20-JAN-2026 | 1.22 | 2.57 | 50 |
| 01 | 01-005 | BL | 1 | 10-NOV-2025 | 0.62 | 1.26 | 37 |
| 01 | 01-005 | W12 | 1 | 30-JAN-2026 | 0.67 | 1.2 | 40 |
| 01 | 01-006 | BL | 1 | 19-NOV-2025 | 0.61 | 1.21 | 41 |
| 01 | 01-006 | W12 | 1 | 10-FEB-2026 | 0.55 | 1.26 | 37 |
| 01 | 01-007 | BL | 1 | 01-DEC-2025 | 1.23 | 3.26 | 44 |
| 01 | 01-007 | W12 | 1 | 27-FEB-2026 | 1.2 | 3.42 | 43 |
| 01 | 01-008 | BL | 1 | 08-DEC-2025 | 0.93 | 2.15 | 31 |
| 01 | 01-008 | W12 | 1 | 02-MAR-2026 | 0.94 | 2.2 | 31 |
| 01 | 01-009 | BL | 1 | 15-DEC-2025 | 0.6 | 1.25 | 41 |
| 01 | 01-009 | W12 | 1 | 10-MAR-2026 | 0.56 | 1.33 | 38 |
| 01 | 01-010 | BL | 1 | 29-DEC-2025 | 0.9 | 2.19 | 34 |
| 01 | 01-010 | W12 | 1 | 20-MAR-2026 | 0.88 | 2.1 | 33 |
| 01 | 01-011 | BL | 1 | 08-JAN-2026 | 0.66 | 1.56 | 34 |
| 01 | 01-011 | W12 | 1 | 06-APR-2026 | 0.59 | 1.54 | 30 |
| 01 | 01-012 | BL | 1 | 15-JAN-2026 | 0.63 | 1.49 | 23 |
| 01 | 01-012 | W12 | 1 | 08-APR-2026 | 0.7 | 1.62 | 26 |
| 01 | 01-013 | BL | 1 | 26-JAN-2026 | 0.87 | 1.97 | 33 |
| 01 | 01-013 | W12 | 1 | 20-APR-2026 | 0.93 | 1.96 | 35 |
| 01 | 01-014 | BL | 1 | 05-FEB-2026 | 0.65 | 1.32 | 28 |
| 01 | 01-014 | W12 | 1 | 04-MAY-2026 | 0.73 | 1.46 | 31 |
| 01 | 01-015 | BL | 1 | 09-FEB-2026 | 1.11 | 2.14 | 44 |
| 01 | 01-015 | W12 | 1 | 01-MAY-2026 | 1.22 | 2.27 | 48 |
| 01 | 01-016 | BL | 1 | 23-FEB-2026 | 1 | 2.49 | 42 |
| 01 | 01-016 | W12 | 1 | 21-MAY-2026 | 1.01 | 2.65 | 42 |
| 01 | 01-017 | BL | 1 | 03-MAR-2026 | 0.6 | 1.63 | 32 |
| 01 | 01-017 | W12 | 1 | 26-MAY-2026 | 0.61 | 1.58 | 33 |
| 01 | 01-018 | BL | 1 | 18-MAR-2026 | 0.77 | 1.91 | 48 |
| 01 | 01-018 | W12 | 1 | 10-JUN-2026 | 0.75 | 2.09 | 47 |
| 01 | 01-019 | BL | 1 | 25-MAR-2026 | 0.76 | 2.08 | 37 |
| 01 | 01-019 | W12 | 1 | 22-JUN-2026 | 0.86 | 2 | 42 |
| 01 | 01-020 | BL | 1 | 03-APR-2026 | 1.02 | 2.15 | 35 |
| 01 | 01-020 | W12 | 1 | 23-JUN-2026 | 1.14 | 2.35 | 39 |
| 01 | 01-021 | BL | 1 | 13-APR-2026 | 0.78 | 1.99 | 38 |
| 01 | 01-021 | W12 | 1 | 07-JUL-2026 | 0.83 | 2.09 | 40 |
| 01 | 01-022 | BL | 1 | 22-APR-2026 | 0.97 | 1.9 | 28 |
| 02 | 02-001 | BL | 1 | 22-SEP-2025 | 1.09 | 2.44 | 28 |
| 02 | 02-001 | W12 | 1 | 18-DEC-2025 | 1.1 | 2.61 | 28 |
| 02 | 02-002 | BL | 1 | 06-OCT-2025 | 1.18 | 2.98 | 25 |
| 02 | 02-002 | W12 | 1 | 29-DEC-2025 | 1.14 | 3.02 | 24 |
| 02 | 02-003 | BL | 1 | 16-OCT-2025 | 1.21 | 3.41 | 41 |
| 02 | 02-003 | W12 | 1 | 08-JAN-2026 | 1.17 | 3.6 | 40 |
| 02 | 02-004 | BL | 1 | 03-NOV-2025 | 0.65 | 1.29 | 28 |
| 02 | 02-004 | W12 | 1 | 26-JAN-2026 | 0.7 | 1.26 | 30 |
| 02 | 02-005 | BL | 1 | 12-NOV-2025 | 0.76 | 2.03 | 42 |
| 02 | 02-005 | W12 | 1 | 09-FEB-2026 | 0.72 | 2.19 | 40 |
| 02 | 02-006 | BL | 1 | 18-NOV-2025 | 0.76 | 1.9 | 23 |
| 02 | 02-006 | W12 | 1 | 13-FEB-2026 | 0.84 | 2.07 | 25 |
| 02 | 02-007 | BL | 1 | 01-DEC-2025 | 0.66 | 1.36 | 43 |
| 02 | 02-007 | W12 | 1 | 25-FEB-2026 | 0.59 | 1.55 | 38 |
| 02 | 02-008 | BL | 1 | 16-DEC-2025 | 0.87 | 2.13 | 24 |
| 02 | 02-009 | BL | 1 | 26-DEC-2025 | 0.74 | 2.19 | 26 |
| 02 | 02-009 | W12 | 1 | 23-MAR-2026 | 0.8 | 2.3 | 28 |

… (354 more rows in the original file)

**Sheet: SIXMWT**

| SITE | SUBJID | VISIT | REC | WKDT | DIST |
|---|---|---|---|---|---|
| 01 | 01-001 | BL | 1 | 02-OCT-2025 | 249 |
| 01 | 01-002 | BL | 1 | 10-OCT-2025 | 155 |
| 01 | 01-002 | W12 | 1 | 05-JAN-2026 | 145 |
| 01 | 01-003 | BL | 1 | 21-OCT-2025 | 149 |
| 01 | 01-003 | W12 | 1 | 15-JAN-2026 | 130 |
| 01 | 01-004 | BL | 1 | 27-OCT-2025 | 176 |
| 01 | 01-004 | W12 | 1 | 20-JAN-2026 | 185 |
| 01 | 01-005 | BL | 1 | 10-NOV-2025 | 173 |
| 01 | 01-005 | W12 | 1 | 30-JAN-2026 | 212 |
| 01 | 01-006 | BL | 1 | 19-NOV-2025 | 249 |
| 01 | 01-006 | W12 | 1 | 10-FEB-2026 | 294 |
| 01 | 01-007 | BL | 1 | 01-DEC-2025 | 380 |
| 01 | 01-007 | W12 | 1 | 27-FEB-2026 | 425 |
| 01 | 01-008 | BL | 1 | 08-DEC-2025 | 369 |
| 01 | 01-008 | W12 | 1 | 02-MAR-2026 | 356 |
| 01 | 01-009 | BL | 1 | 15-DEC-2025 | 372 |
| 01 | 01-009 | W12 | 1 | 10-MAR-2026 | 350 |
| 01 | 01-010 | BL | 1 | 29-DEC-2025 | 204 |
| 01 | 01-010 | W12 | 1 | 20-MAR-2026 | 177 |
| 01 | 01-011 | BL | 1 | 08-JAN-2026 | 334 |
| 01 | 01-011 | W12 | 1 | 06-APR-2026 | 333 |
| 01 | 01-012 | BL | 1 | 15-JAN-2026 | 189 |
| 01 | 01-012 | W12 | 1 | 08-APR-2026 | 244 |
| 01 | 01-013 | BL | 1 | 26-JAN-2026 | 241 |
| 01 | 01-013 | W12 | 1 | 20-APR-2026 | 243 |
| 01 | 01-014 | BL | 1 | 05-FEB-2026 | 378 |
| 01 | 01-014 | W12 | 1 | 04-MAY-2026 | 374 |
| 01 | 01-015 | BL | 1 | 09-FEB-2026 | 163 |
| 01 | 01-015 | W12 | 1 | 01-MAY-2026 | 197 |
| 01 | 01-016 | BL | 1 | 23-FEB-2026 | 389 |
| 01 | 01-016 | W12 | 1 | 21-MAY-2026 | 416 |
| 01 | 01-017 | BL | 1 | 03-MAR-2026 | 191 |
| 01 | 01-017 | W12 | 1 | 26-MAY-2026 | 245 |
| 01 | 01-018 | BL | 1 | 18-MAR-2026 | 167 |
| 01 | 01-018 | W12 | 1 | 10-JUN-2026 | 213 |
| 01 | 01-019 | BL | 1 | 25-MAR-2026 | 335 |
| 01 | 01-019 | W12 | 1 | 22-JUN-2026 | 317 |
| 01 | 01-020 | BL | 1 | 03-APR-2026 | 255 |
| 01 | 01-020 | W12 | 1 | 23-JUN-2026 | 294 |
| 01 | 01-021 | BL | 1 | 13-APR-2026 | 312 |
| 01 | 01-021 | W12 | 1 | 07-JUL-2026 | 282 |
| 01 | 01-022 | BL | 1 | 22-APR-2026 | 184 |
| 02 | 02-001 | BL | 1 | 22-SEP-2025 | 339 |
| 02 | 02-001 | W12 | 1 | 18-DEC-2025 | 390 |
| 02 | 02-002 | BL | 1 | 06-OCT-2025 | 195 |
| 02 | 02-002 | W12 | 1 | 29-DEC-2025 | 232 |
| 02 | 02-003 | BL | 1 | 16-OCT-2025 | 367 |
| 02 | 02-003 | W12 | 1 | 08-JAN-2026 | 378 |
| 02 | 02-004 | BL | 1 | 03-NOV-2025 | 219 |
| 02 | 02-004 | W12 | 1 | 26-JAN-2026 | 222 |
| 02 | 02-005 | BL | 1 | 12-NOV-2025 | 279 |
| 02 | 02-005 | W12 | 1 | 09-FEB-2026 | 307 |
| 02 | 02-006 | BL | 1 | 18-NOV-2025 | 193 |
| 02 | 02-006 | W12 | 1 | 13-FEB-2026 | 177 |
| 02 | 02-007 | BL | 1 | 01-DEC-2025 | 270 |
| 02 | 02-007 | W12 | 1 | 25-FEB-2026 | 278 |
| 02 | 02-008 | BL | 1 | 16-DEC-2025 | 369 |
| 02 | 02-009 | BL | 1 | 26-DEC-2025 | 241 |
| 02 | 02-009 | W12 | 1 | 23-MAR-2026 | 281 |

… (354 more rows in the original file)

**Sheet: DEVICE**

| SITE | SUBJID | VISIT | REC | DLDT | DAYSUSED | AVGHRS | LEAK |
|---|---|---|---|---|---|---|---|
| 01 | 01-001 | W4 | 1 | 30-OCT-2025 | 25 | 7.1 | 9 |
| 01 | 01-002 | W4 | 1 | 10-NOV-2025 | 20 | 7.9 | 22 |
| 01 | 01-002 | W12 | 1 | 05-JAN-2026 | 44 | 4.5 | 23 |
| 01 | 01-003 | W4 | 1 | 18-NOV-2025 | 24 | 5.3 | 33 |
| 01 | 01-003 | W12 | 1 | 15-JAN-2026 | 47 | 5.1 | 28 |
| 01 | 01-004 | W4 | 1 | 25-NOV-2025 | 24 | 6.4 | 23 |
| 01 | 01-004 | W12 | 1 | 20-JAN-2026 | 56 | 4.9 | 17 |
| 01 | 01-005 | W4 | 1 | 08-DEC-2025 | 28 | 4.6 | 37 |
| 01 | 01-005 | W12 | 1 | 30-JAN-2026 | 44 | 5.9 | 17 |
| 01 | 01-006 | W4 | 1 | 17-DEC-2025 | 22 | 7.3 | 25 |
| 01 | 01-006 | W12 | 1 | 10-FEB-2026 | 52 | 8.1 | 26 |
| 01 | 01-007 | W4 | 1 | 29-DEC-2025 | 21 | 5.1 | 34 |
| 01 | 01-007 | W12 | 1 | 27-FEB-2026 | 47 | 6.4 | 14 |
| 01 | 01-008 | W4 | 1 | 05-JAN-2026 | 22 | 7.6 | 35 |
| 01 | 01-008 | W12 | 1 | 02-MAR-2026 | 55 | 6.5 | 10 |
| 01 | 01-009 | W4 | 1 | 12-JAN-2026 | 23 | 4.5 | 13 |
| 01 | 01-009 | W12 | 1 | 10-MAR-2026 | 44 | 5.6 | 21 |
| 01 | 01-010 | W4 | 1 | 29-JAN-2026 | 19 | 5.2 | 20 |
| 01 | 01-010 | W12 | 1 | 20-MAR-2026 | 56 | 3.6 | 15 |
| 01 | 01-011 | W4 | 1 | 09-FEB-2026 | 23 | 6.1 | 15 |
| 01 | 01-011 | W12 | 1 | 06-APR-2026 | 44 | 4.4 | 30 |
| 01 | 01-012 | W4 | 1 | 10-FEB-2026 | 23 | 4 | 21 |
| 01 | 01-012 | W12 | 1 | 08-APR-2026 | 53 | 7.5 | 19 |
| 01 | 01-013 | W4 | 1 | 23-FEB-2026 | 20 | 5.3 | 35 |
| 01 | 01-013 | W12 | 1 | 20-APR-2026 | 44 | 5 | 13 |
| 01 | 01-014 | W4 | 1 | 03-MAR-2026 | 23 | 7.9 | 28 |
| 01 | 01-014 | W12 | 1 | 04-MAY-2026 | 51 | 4.4 | 36 |
| 01 | 01-015 | W4 | 1 | 09-MAR-2026 | 19 | 8 | 33 |
| 01 | 01-015 | W12 | 1 | 01-MAY-2026 | 44 | 5.9 | 17 |
| 01 | 01-016 | W4 | 1 | 23-MAR-2026 | 24 | 7.7 | 32 |
| 01 | 01-016 | W12 | 1 | 21-MAY-2026 | 53 | 4 | 30 |
| 01 | 01-017 | W4 | 1 | 03-APR-2026 | 22 | 4.6 | 16 |
| 01 | 01-017 | W12 | 1 | 26-MAY-2026 | 44 | 7.8 | 36 |
| 01 | 01-018 | W4 | 1 | 17-APR-2026 | 21 | 4.9 | 17 |
| 01 | 01-018 | W12 | 1 | 10-JUN-2026 | 53 | 6.9 | 29 |
| 01 | 01-019 | W4 | 1 | 22-APR-2026 | 25 | 5.3 | 10 |
| 01 | 01-019 | W12 | 1 | 22-JUN-2026 | 50 | 6.1 | 22 |
| 01 | 01-020 | W4 | 1 | 30-APR-2026 | 22 | 5 | 36 |
| 01 | 01-020 | W12 | 1 | 23-JUN-2026 | 47 | 5.4 | 37 |
| 01 | 01-021 | W4 | 1 | 14-MAY-2026 | 26 | 6.2 | 33 |
| 01 | 01-021 | W12 | 1 | 07-JUL-2026 | 44 | 7.2 | 29 |
| 01 | 01-022 | W4 | 1 | 18-MAY-2026 | 24 | 3.7 | 36 |
| 02 | 02-001 | W4 | 1 | 21-OCT-2025 | 21 | 7.3 | 23 |
| 02 | 02-001 | W12 | 1 | 18-DEC-2025 | 55 | 3.9 | 36 |
| 02 | 02-002 | W4 | 1 | 03-NOV-2025 | 22 | 7.4 | 35 |
| 02 | 02-002 | W12 | 1 | 29-DEC-2025 | 52 | 4.2 | 10 |
| 02 | 02-003 | W4 | 1 | 17-NOV-2025 | 20 | 7.1 | 13 |
| 02 | 02-003 | W12 | 1 | 08-JAN-2026 | 45 | 7.2 | 30 |
| 02 | 02-004 | W4 | 1 | 03-DEC-2025 | 28 | 4.3 | 35 |
| 02 | 02-004 | W12 | 1 | 26-JAN-2026 | 54 | 5.4 | 20 |
| 02 | 02-005 | W4 | 1 | 12-DEC-2025 | 25 | 8.3 | 27 |
| 02 | 02-005 | W12 | 1 | 09-FEB-2026 | 50 | 8.4 | 13 |
| 02 | 02-006 | W4 | 1 | 15-DEC-2025 | 23 | 3.7 | 24 |
| 02 | 02-006 | W12 | 1 | 13-FEB-2026 | 56 | 5.7 | 10 |
| 02 | 02-007 | W4 | 1 | 01-JAN-2026 | 28 | 8.1 | 24 |
| 02 | 02-007 | W12 | 1 | 25-FEB-2026 | 53 | 6.2 | 18 |
| 02 | 02-008 | W4 | 1 | 15-JAN-2026 | 21 | 7.4 | 13 |
| 02 | 02-009 | W4 | 1 | 21-JAN-2026 | 20 | 4.3 | 28 |
| 02 | 02-009 | W12 | 1 | 23-MAR-2026 | 53 | 5.7 | 27 |

… (354 more rows in the original file)

**Sheet: AE**

| SITE | SUBJID | VISIT | REC | AETERM | AEDECOD | AESTDT | AEENDT | AESEV | AESER | DEVREL | AEOUT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 | 01-001 | LOG | 1 | Nasal congestion | Nasal congestion | 09-OCT-2025 | 29-OCT-2025 | Mild | No | Unlikely related | Recovered / resolved |
| 01 | 01-001 | LOG | 2 | Fall at home | Fall | 03-NOV-2025 | 09-NOV-2025 | Mild | No | Not related | Recovered / resolved |
| 01 | 01-002 | LOG | 1 | Morning headache | Headache | 28-NOV-2025 | 10-DEC-2025 | Mild | No | Unlikely related | Recovered / resolved |
| 01 | 01-002 | LOG | 2 | Rash on forearm | Rash | 15-NOV-2025 | 26-NOV-2025 | Moderate | No | Not related | Recovered / resolved |
| 01 | 01-003 | LOG | 1 | COPD exacerbation | Chronic obstructive pulmonary disease | 13-DEC-2025 | 14-DEC-2025 | Severe | Yes | Unlikely related | Recovered / resolved |
| 01 | 01-004 | LOG | 1 | Insomnia | Insomnia | 06-NOV-2025 | 28-NOV-2025 | Moderate | No | Not related | Recovered / resolved |
| 01 | 01-004 | LOG | 2 | COPD exacerbation | Chronic obstructive pulmonary disease | 01-DEC-2025 |   | Mild | No | Not related | Ongoing at last report |
| 01 | 01-004 | LOG | 3 | Nasal bridge pressure sore | Pressure ulcer | 13-JAN-2026 | 24-FEB-2026 | Mild | No | Possibly related | Recovered / resolved |
| 01 | 01-006 | LOG | 1 | Common cold | Nasopharyngitis | 26-NOV-2025 | 06-DEC-2025 | Mild | No | Not related | Recovered / resolved |
| 01 | 01-006 | LOG | 2 | Nasal bridge pressure sore | Pressure ulcer | 23-NOV-2025 | 09-DEC-2025 | Mild | No | Unlikely related | Recovered / resolved |
| 01 | 01-007 | LOG | 1 | Leg swelling | Peripheral swelling | 27-DEC-2025 | 10-JAN-2026 | Moderate | No | Not related | Recovered / resolved |
| 01 | 01-007 | LOG | 2 | Left knee pain | Arthralgia | 19-FEB-2026 | 28-FEB-2026 | Moderate | No | Not related | Recovered / resolved |
| 01 | 01-007 | LOG | 3 | Fatigue | Fatigue | 16-FEB-2026 | 02-MAR-2026 | Mild | No | Not related | Recovered / resolved |
| 01 | 01-008 | LOG | 1 | Insomnia | Insomnia | 20-DEC-2025 | 13-JAN-2026 | Mild | No | Not related | Recovered / resolved |
| 01 | 01-008 | LOG | 2 | Dry eyes | Dry eye | 28-DEC-2025 | 06-JAN-2026 | Mild | No | Unlikely related | Recovered / resolved |
| 01 | 01-008 | LOG | 3 | Heartburn | Dyspepsia | 02-FEB-2026 | 09-FEB-2026 | Moderate | No | Not related | Recovered / resolved |
| 01 | 01-009 | LOG | 1 | Pneumonia | Pneumonia | 20-JAN-2026 | 25-JAN-2026 | Severe | Yes | Not related | Recovered / resolved |
| 01 | 01-009 | LOG | 2 | Skin irritation from mask | Skin irritation | 24-JAN-2026 | 16-MAR-2026 | Mild | No | Probably related | Recovered / resolved |
| 01 | 01-009 | LOG | 3 | Claustrophobia with mask | Claustrophobia | 03-MAR-2026 | 09-MAR-2026 | Moderate | No | Unlikely related | Recovered / resolved |
| 01 | 01-010 | LOG | 1 | COPD exacerbation | Chronic obstructive pulmonary disease | 08-MAR-2026 | 25-MAR-2026 | Mild | No | Not related | Recovered / resolved |
| 01 | 01-011 | LOG | 1 | Low back pain | Back pain | 06-FEB-2026 | 20-FEB-2026 | Mild | No | Not related | Recovered / resolved |
| 01 | 01-011 | LOG | 2 | Constipation | Constipation | 16-MAR-2026 | 09-APR-2026 | Mild | No | Unlikely related | Recovered / resolved |
| 01 | 01-011 | LOG | 3 | Left knee pain | Arthralgia | 13-MAR-2026 |   | Moderate | No | Not related | Ongoing at last report |
| 01 | 01-012 | LOG | 1 | Morning headache | Headache | 26-JAN-2026 | 09-FEB-2026 | Moderate | No | Possibly related | Recovered / resolved |
| 01 | 01-012 | LOG | 2 | Dizziness | Dizziness | 15-MAR-2026 | 26-MAR-2026 | Mild | No | Not related | Recovered / resolved |
| 01 | 01-012 | LOG | 3 | Left knee pain | Arthralgia | 01-APR-2026 | 15-APR-2026 | Mild | No | Not related | Recovered / resolved |
| 01 | 01-013 | LOG | 1 | Dizziness | Dizziness | 11-MAR-2026 | 03-APR-2026 | Mild | No | Not related | Recovered / resolved |
| 01 | 01-014 | LOG | 1 | Nosebleed | Epistaxis | 25-FEB-2026 | 01-MAR-2026 | Mild | No | Possibly related | Recovered / resolved |
| 01 | 01-014 | LOG | 2 | Gout flare right foot | Gout | 17-MAR-2026 | 24-MAR-2026 | Mild | No | Not related | Recovered / resolved |
| 01 | 01-015 | LOG | 1 | Sore throat | Oropharyngeal pain | 21-MAR-2026 | 04-APR-2026 | Moderate | No | Not related | Recovered / resolved |
| 01 | 01-015 | LOG | 2 | Fall at home | Fall | 12-APR-2026 | 05-MAY-2026 | Moderate | No | Unlikely related | Recovered / resolved |
| 01 | 01-016 | LOG | 1 | Low back pain | Back pain | 18-MAR-2026 | 11-APR-2026 | Moderate | No | Unlikely related | Recovered / resolved |
| 01 | 01-017 | LOG | 1 | Dry mouth | Dry mouth | 20-APR-2026 | 10-MAY-2026 | Mild | No | Possibly related | Recovered / resolved |
| 01 | 01-018 | LOG | 1 | COPD exacerbation | Chronic obstructive pulmonary disease | 01-MAY-2026 | 07-MAY-2026 | Severe | Yes | Unlikely related | Recovered / resolved |
| 01 | 01-019 | LOG | 1 | Common cold | Nasopharyngitis | 05-APR-2026 | 09-APR-2026 | Mild | No | Not related | Recovered / resolved |
| 01 | 01-019 | LOG | 2 | Productive cough | Productive cough | 01-MAY-2026 | 22-MAY-2026 | Mild | No | Not related | Recovered / resolved |
| 01 | 01-020 | LOG | 1 | Low back pain | Back pain | 05-JUN-2026 |   | Mild | No | Not related | Ongoing at last report |
| 01 | 01-021 | LOG | 1 | Fall at home | Fall | 15-APR-2026 | 09-MAY-2026 | Moderate | No | Not related | Recovered / resolved |
| 01 | 01-021 | LOG | 2 | Left knee pain | Arthralgia | 08-JUN-2026 | 29-JUN-2026 | Mild | No | Not related | Recovered / resolved |
| 01 | 01-021 | LOG | 3 | Urinary tract infection | Urinary tract infection | 06-JUN-2026 | 12-JUN-2026 | Mild | No | Not related | Recovered / resolved |
| 01 | 01-022 | LOG | 1 | Nasal congestion | Nasal congestion | 04-MAY-2026 | 11-MAY-2026 | Mild | No | Possibly related | Recovered / resolved |
| 01 | 01-022 | LOG | 2 | Low back pain | Back pain | 16-MAY-2026 | 02-JUN-2026 | Mild | No | Unlikely related | Recovered / resolved |
| 02 | 02-001 | LOG | 1 | Heartburn | Dyspepsia | 30-SEP-2025 | 06-OCT-2025 | Mild | No | Not related | Recovered / resolved |
| 02 | 02-001 | LOG | 2 | Dry eyes | Dry eye | 03-DEC-2025 | 14-FEB-2026 | Mild | No | Possibly related | Recovered / resolved |
| 02 | 02-001 | LOG | 3 | Urinary tract infection | Urinary tract infection | 25-NOV-2025 | 30-NOV-2025 | Moderate | No | Not related | Recovered / resolved |
| 02 | 02-003 | LOG | 1 | Constipation | Constipation | 22-OCT-2025 | 31-OCT-2025 | Mild | No | Not related | Recovered / resolved |
| 02 | 02-003 | LOG | 2 | Dry eyes | Dry eye | 16-NOV-2025 | 19-NOV-2025 | Mild | No | Unlikely related | Recovered / resolved |
| 02 | 02-003 | LOG | 3 | Nosebleed | Epistaxis | 08-NOV-2025 | 16-NOV-2025 | Mild | No | Probably related | Recovered / resolved |
| 02 | 02-004 | LOG | 1 | Skin irritation from mask | Skin irritation | 08-NOV-2025 | 27-NOV-2025 | Mild | No | Possibly related | Recovered / resolved |
| 02 | 02-004 | LOG | 2 | Urinary tract infection | Urinary tract infection | 28-DEC-2025 | 04-JAN-2026 | Moderate | No | Not related | Recovered / resolved |
| 02 | 02-004 | LOG | 3 | Nosebleed | Epistaxis | 07-JAN-2026 | 14-MAR-2026 | Moderate | No | Possibly related | Recovered / resolved |
| 02 | 02-005 | LOG | 1 | Aspiration pneumonia | Pneumonia aspiration | 20-NOV-2025 | 29-NOV-2025 | Severe | Yes | Unlikely related | Recovered / resolved |
| 02 | 02-006 | LOG | 1 | Nasal congestion | Nasal congestion | 19-JAN-2026 | 02-APR-2026 | Mild | No | Possibly related | Recovered / resolved |
| 02 | 02-006 | LOG | 2 | Left knee pain | Arthralgia | 09-FEB-2026 | 15-FEB-2026 | Mild | No | Not related | Recovered / resolved |
| 02 | 02-007 | LOG | 1 | Gout flare right foot | Gout | 04-DEC-2025 | 26-DEC-2025 | Moderate | No | Not related | Recovered / resolved |
| 02 | 02-007 | LOG | 2 | Claustrophobia with mask | Claustrophobia | 08-JAN-2026 | 26-JAN-2026 | Mild | No | Unlikely related | Recovered / resolved |
| 02 | 02-008 | LOG | 1 | Heartburn | Dyspepsia | 26-DEC-2025 | 30-DEC-2025 | Moderate | No | Not related | Recovered / resolved |
| 02 | 02-008 | LOG | 2 | Insomnia | Insomnia | 20-JAN-2026 | 11-FEB-2026 | Mild | No | Not related | Recovered / resolved |
| 02 | 02-008 | LOG | 3 | Morning headache | Headache | 21-JAN-2026 | 26-JAN-2026 | Mild | No | Unlikely related | Recovered / resolved |

… (283 more rows in the original file)

**Sheet: CM**

| SITE | SUBJID | VISIT | REC | CMTRT | CMDOSE | CMSTDT | CMENDT |
|---|---|---|---|---|---|---|---|
| 01 | 01-001 | LOG | 1 | Fluticasone/salmeterol | 250/50 mcg | 02-AUG-2024 |   |
| 01 | 01-001 | LOG | 2 | Albuterol HFA | 90 mcg | 29-JUN-2023 |   |
| 01 | 01-001 | LOG | 3 | Tiotropium | 18 mcg | 01-JUN-2024 |   |
| 01 | 01-002 | LOG | 1 | Roflumilast | 500 mcg | 25-NOV-2024 |   |
| 01 | 01-003 | LOG | 1 | Ipratropium/albuterol neb | 3 mL | 08-NOV-2023 |   |
| 01 | 01-003 | LOG | 2 | Prednisone | 40 mg | 13-DEC-2025 | 18-DEC-2025 |
| 01 | 01-004 | LOG | 1 | Albuterol HFA | 90 mcg | 10-MAY-2024 |   |
| 01 | 01-004 | LOG | 2 | Tiotropium | 18 mcg | 12-MAR-2025 |   |
| 01 | 01-004 | LOG | 3 | Prednisone | 40 mg | 01-DEC-2025 | 06-DEC-2025 |
| 01 | 01-005 | LOG | 1 | Fluticasone/salmeterol | 250/50 mcg | 26-JUN-2024 |   |
| 01 | 01-006 | LOG | 1 | Tiotropium | 18 mcg | 30-MAY-2025 |   |
| 01 | 01-007 | LOG | 1 | Tiotropium | 18 mcg | 08-JUN-2025 |   |
| 01 | 01-007 | LOG | 2 | Albuterol HFA | 90 mcg | 11-SEP-2023 |   |
| 01 | 01-008 | LOG | 1 | Umeclidinium/vilanterol | 62.5/25 mcg | 12-JUN-2024 |   |
| 01 | 01-008 | LOG | 2 | Ipratropium/albuterol neb | 3 mL | 05-FEB-2025 |   |
| 01 | 01-009 | LOG | 1 | Albuterol HFA | 90 mcg | 14-NOV-2023 |   |
| 01 | 01-009 | LOG | 2 | Tiotropium | 18 mcg | 04-DEC-2024 |   |
| 01 | 01-009 | LOG | 3 | Fluticasone/salmeterol | 250/50 mcg | 01-JAN-2025 |   |
| 01 | 01-009 | LOG | 4 | Levofloxacin | 750 mg | 20-JAN-2026 | 27-JAN-2026 |
| 01 | 01-010 | LOG | 1 | Budesonide/formoterol | 160/4.5 mcg | 02-JAN-2025 |   |
| 01 | 01-010 | LOG | 2 | Prednisone | 40 mg | 08-MAR-2026 | 13-MAR-2026 |
| 01 | 01-011 | LOG | 1 | Fluticasone/salmeterol | 250/50 mcg | 10-JUN-2025 |   |
| 01 | 01-012 | LOG | 1 | Roflumilast | 500 mcg | 15-JUL-2025 |   |
| 01 | 01-012 | LOG | 2 | Fluticasone/salmeterol | 250/50 mcg | 22-JUL-2024 |   |
| 01 | 01-012 | LOG | 3 | Budesonide/formoterol | 160/4.5 mcg | 15-OCT-2025 |   |
| 01 | 01-013 | LOG | 1 | Umeclidinium/vilanterol | 62.5/25 mcg | 07-JUN-2025 |   |
| 01 | 01-013 | LOG | 2 | Tiotropium | 18 mcg | 17-OCT-2025 |   |
| 01 | 01-014 | LOG | 1 | Tiotropium | 18 mcg | 17-MAY-2024 |   |
| 01 | 01-014 | LOG | 2 | Umeclidinium/vilanterol | 62.5/25 mcg | 06-JUN-2025 |   |
| 01 | 01-014 | LOG | 3 | Fluticasone/salmeterol | 250/50 mcg | 25-JAN-2025 |   |
| 01 | 01-015 | LOG | 1 | Umeclidinium/vilanterol | 62.5/25 mcg | 29-NOV-2023 |   |

… (the rest is in the original file)

## LRS-2041\_QC\_Plan\_v2.docx

[Open the file](inputs/LRS-2041_QC_Plan_v2.docx) · Word document, 39 KB

#### 1. Study

LRS-2041 is a randomized, sham-controlled trial of the Larimer home bilevel ventilator in adults with COPD and daytime hypercapnia. 214 subjects were enrolled at 12 US sites between September 2025 and April 2026. Visits: baseline (BL), Week 4 (W4), Week 8 by telephone, Week 12 (W12). Coordinators, investigators and sponsor staff other than the unblinded device team are blinded to assignment.

#### 2. Endpoints that depend on the database

| **Endpoint**          | **Definition**                                                                                                                                                                                                                  |
|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Primary effectiveness | Responder: PaCO2 at Week 12 at least 5.0 mmHg below baseline. Arterial sample, value reported at 37 °C. Subjects without a Week 12 gas are non-responders in the primary analysis and are excluded from the completer analysis. |
| Primary safety        | Subject with at least one device-related SAE from first use through the Week 12 visit. Device-related means investigator relationship of possibly, probably or definitely related.                                              |

An SAE is an adverse event that meets the criteria in protocol section 9.2 (ISO 14155 definition). Admissions planned before consent are not adverse events.

#### 3. Sample

214 enrolled: square root 14.6, rounded up to 15, plus one, gives 16. Drawn 17-JUL-2026 with a random number list (seed 2041).

| 01-006 | 01-017 | 02-011 | 03-009 |
|--------|--------|--------|--------|
| 04-003 | 05-008 | 05-015 | 06-010 |
| 07-004 | 07-013 | 08-007 | 09-012 |
| 10-002 | 11-009 | 12-005 | 12-014 |

#### 4. Fields

C = critical, N = non-critical, E = excluded (derived, coded or key). Site, subject, visit and record number are keys and are excluded.

| **Form** | **Visits**   | **Critical**          | **Non-critical**                                   | **Excluded** |
|----------|--------------|-----------------------|----------------------------------------------------|--------------|
| DM       | BL           | CONSDT                | BRTHYR, SEX, ETHNIC, RACE                          | AGE          |
| MH       | BL           |                       | SMOKE, PACKYR, GOLD, HOMEO2, EXACPY                |              |
| VS       | BL, W4, W12  |                       | VSDT, HEIGHT (BL only), WEIGHT, SBP, DBP, HR, SPO2 | BMI          |
| ABG      | BL, W12      | ABGDT, PACO2          | ABGTM, PH, HCO3, PAO2, O2FLOW                      |              |
| SPIRO    | BL, W12      |                       | SPDT, FEV1, FVC, FEV1PP                            |              |
| SIXMWT   | BL, W12      |                       | WKDT, DIST                                         |              |
| DEVICE   | W4, W12      |                       | DLDT, DAYSUSED, AVGHRS, LEAK                       |              |
| AE       | Log          | AESTDT, AESER, DEVREL | AETERM, AEENDT, AESEV, AEOUT                       | AEDECOD      |
| CM       | Log          |                       | CMTRT, CMDOSE, CMSTDT, CMENDT                      |              |
| DISP     | End of study | DSSTAT, DSDT          |                                                    |              |

The medication log collects respiratory medicines, systemic corticosteroids and antibiotics only.

#### 5. Comparison conventions

- Visit dates on VS, ABG, SPIRO, SIXMWT and DEVICE are compared with the visit or draw date in source.

- Sites 02 and 08 record height in inches and weight in pounds. The database holds centimeters (x 2.54) and kilograms (x 0.45359237), each rounded to one decimal.

- CONSDT is the date the first consent form was signed. Later consent to an amended form is not entered.

- Unknown day is entered as UN, for example UN-MAR-2026.

- Times are entered on the 24-hour clock.

- Capitals, abbreviations and spelling are not errors if the meaning is the same.

- AEOUT is compared with the stop date: an event with a stop date is recovered.

- A dated and initialed correction or clarification in the packet replaces the earlier entry.

#### 6. Source packets

Certified copies of worksheets, analyzer printouts, logs and progress notes for the sampled subjects, in one PDF. Everything in the packet is source.

#### 7. System review

As SOP-CDM-014 section 6, using the exports of 07-AUG-2026.

## LRS-2041\_QC\_source\_packets.pdf

[Open the file](inputs/LRS-2041_QC_source_packets.pdf) · PDF, 280 KB

```
--- page 1 of 96 ---
LRS-2041  Source packets for pre-lock QC sample
Sixteen subjects. Certified copies requested from sites 20-JUL-2026, received complete 28-JUL-2026 (T. Tidwell).
Each packet: baseline worksheet, blood gas printouts, Week 4 and Week 8, Week 12, AE and medication logs, progress notes.
Subjects who stopped early have no Week 12 page.
Subject
Site
First page
01-006
Erie, PA
2
01-017
Erie, PA
8
02-011
Louisville, KY
14
03-009
Rochester, NY
20
04-003
Des Moines, IA
26
05-008
Knoxville, TN
32
05-015
Knoxville, TN
38
06-010
Tulsa, OK
44
07-004
Dayton, OH
50
07-013
Dayton, OH
56
08-007
Richmond, VA
62
09-012
Spokane, WA
68
10-002
Omaha, NE
74
11-009
Boise, ID
80
12-005
Green Bay, WI
86
12-014
Green Bay, WI
91

--- page 2 of 96 ---
Screening and baseline worksheet
Site 01, Erie, PA    Study LRS-2041    WS-01 rev B
Subject no.
01-006
LRS-2041 QC source packets, page 2
Certified copy from site file, received 28-JUL-2026
Consent and demographics
ICF signed
11 Nov 2025
Year of birth
1955
Sex
Male
Ethnicity
Not Hispanic
Race
Asian
Respiratory history
Smoking status
Former
Pack-years
38
GOLD grade
4
Home oxygen
2 L/min
Exacerbations, past 12 mo
4
Baseline visit
Visit date
19 Nov 2025
Height
183 cm
Weight
72.0 kg
Systolic BP
134 mmHg
Diastolic BP
77 mmHg
Heart rate
102 /min
SpO2, resting
88 %
Arterial blood gas (copied from analyzer printout)
Time drawn
12:13 pm
pH
7.381
PaCO2
57.6 mmHg
HCO3-
33.8 mmol/L
PaO2
70.1 mmHg
O2 flow at draw
2 L/min
Spirometry and walk test
FEV1
0.61 L
FVC
1.21 L
FEV1 % predicted
41 %
6-minute walk
249 m
Completed by (initials / date)
AJB   19 Nov 2025

--- page 3 of 96 ---
Blood gas printouts
Site 01, Erie, PA    Study LRS-2041    mounted originals
Subject no.
01-006
LRS-2041 QC source packets, page 3
Certified copy from site file, received 28-JUL-2026
BGA STATION 3
ARTERIAL SAMPLE
Patient ID   01-006
Sample no.   6859
Drawn   19-NOV-2025 12:13
Printed 19-NOV-2025 12:21
Temp         37.0 C
MEASURED AT 37.0 C
pH           7.381
pCO2         57.6  mmHg
pO2          70.1  mmHg
CALCULATED
HCO3-(act)   33.8  mmol/L
sO2          93    %
Operator     RT36
QC status    PASS
Baseline   AJB 19NOV25
BGA STATION 3
ARTERIAL SAMPLE
Patient ID   01-006
Sample no.   7166
Drawn   10-FEB-2026 11:34
Printed 10-FEB-2026 11:39
Temp         37.0 C
MEASURED AT 37.0 C
pH           7.395
pCO2         50.9  mmHg
pO2          73.6  mmHg
CALCULATED
HCO3-(act)   30.8  mmol/L
sO2          95    %
Operator     RT48
QC status    PASS
Week 12   AJB 10FEB26

--- page 4 of 96 ---
Week 4 visit and Week 8 call
Site 01, Erie, PA    Study LRS-2041    WS-02 rev A
Subject no.
01-006
LRS-2041 QC source packets, page 4
Certified copy from site file, received 28-JUL-2026
Week 4 visit
Visit date
17 Dec 2025
Weight
71.2 kg
Systolic BP
144 mmHg
Diastolic BP
86 mmHg
Heart rate
80 /min
SpO2, resting
88 %
Device download
Download date
17 Dec 2025
Days used since fitting
22
Average hours per night
7.3 h
Mask leak, median
25 L/min
Completed by (initials / date)
AJB   17 Dec 2025
Week 8 telephone contact
Date of call
15 Jan 2026
Spoke with
subject
New adverse event?
No
Change in medicines?
No
Details in progress notes.
Completed by (initials / date)
AJB   15 Jan 2026

--- page 5 of 96 ---
Week 12 visit worksheet
Site 01, Erie, PA    Study LRS-2041    WS-03 rev B
Subject no.
01-006
LRS-2041 QC source packets, page 5
Certified copy from site file, received 28-JUL-2026
Week 12 visit
Visit date
10 Feb 2026
Weight
68.9 kg
Systolic BP
117 mmHg
Diastolic BP
62 mmHg
Heart rate
75 /min
SpO2, resting
92 %
Arterial blood gas (copied from analyzer printout)
Time drawn
11:34 am
pH
7.395
PaCO2
50.9 mmHg
HCO3-
30.8 mmol/L
PaO2
73.6 mmHg
O2 flow at draw
2 L/min
Spirometry and walk test
FEV1
0.55 L
FVC
1.26 L
FEV1 % predicted
37 %
6-minute walk
294 m
Device download
Download date
10 Feb 2026
Days used since Week 4
52
Average hours per night
8.1 h
Mask leak, median
26 L/min
End of study
Status
Completed
Date
10 Feb 2026
Completed by (initials / date)
AJB   10 Feb 2026

--- page 6 of 96 ---
Adverse event and medication logs
Site 01, Erie, PA    Study LRS-2041    AE-LOG v1.0
Subject no.
01-006
LRS-2041 QC source packets, page 6
Certified copy from site file, received 28-JUL-2026
Adverse events
Severity: Mild / Moderate / Severe.   Relationship to device: Not / Possibly / Probably / Definitely related.
#
Event
Start
Stop
Severity
Serious
Relationship
PI initials / date
1
Common cold
26 Nov 2025
06 Dec 2025
Mild
No
Not
RTM 18DEC25
2
Nasal bridge pressure sore
23 Nov 2025
09 Dec 2025
Mild
No
Possibly related
RTM 23DEC25
Respiratory medicines, systemic corticosteroids and antibiotics
#
Medicine
Dose
Start
Stop
1
Tiotropium
18 mcg
30 May 2025
continuing
Completed by (initials / date)
AJB   10 Feb 2026

--- page 7 of 96 ---
Progress notes
Site 01, Erie, PA    Study LRS-2041    PN
Subject no.
01-006
LRS-2041 QC source packets, page 7
Certified copy from site file, received 28-JUL-2026
19 Nov 2025
Pt in for baseline. Consent on file. Device fitted by unblinded RT, mask size M. Walk test done
without stopping. Instructions given, no questions.
-- AJB
17 Dec 2025
Nose mark from mask seen on bridge, healed now. Had a cold from the day before
Thanksgiving, gone after ten days. Using device most nights.
-- AJB
15 Jan 2026
Phone visit. No new complaints. Device ok.
-- AJB
10 Feb 2026
Final visit. ABG left radial, one stick. Device returned to RT.
-- AJB

--- page 8 of 96 ---
Screening and baseline worksheet
Site 01, Erie, PA    Study LRS-2041    WS-01 rev B
Subject no.
01-017
LRS-2041 QC source packets, page 8
Certified copy from site file, received 28-JUL-2026
Consent and demographics
ICF signed
25 Feb 2026
Year of birth
1971
Sex
Female
Ethnicity
Not Hispanic
Race
Black or African American
Respiratory history
Smoking status
Former
Pack-years
41
GOLD grade
4
Home oxygen
0 L/min
Exacerbations, past 12 mo
2
Baseline visit
Visit date
03 Mar 2026
Height
171 cm
Weight
110.1 kg
Systolic BP
147 mmHg
Diastolic BP
83 mmHg
Heart rate
74 /min
SpO2, resting
88 %
Arterial blood gas (copied from analyzer printout)
Time drawn
9:43 am
pH
7.348
PaCO2
58.9 mmHg
HCO3-
32.0 mmol/L
PaO2
64.3 mmHg
O2 flow at draw
0 L/min
Spirometry and walk test
FEV1
0.60 L
FVC
1.63 L
FEV1 % predicted
32 %
6-minute walk
191 m
Completed by (initials / date)
AJB   03 Mar 2026

--- page 9 of 96 ---
Blood gas printouts
Site 01, Erie, PA    Study LRS-2041    mounted originals
Subject no.
01-017
LRS-2041 QC source packets, page 9
Certified copy from site file, received 28-JUL-2026
BGA STATION 3
ARTERIAL SAMPLE
Patient ID   01-017
Sample no.   8776
Drawn   03-MAR-2026 09:43
Printed 03-MAR-2026 09:49
Temp         37.0 C
MEASURED AT 37.0 C
pH           7.348
pCO2         58.9  mmHg
pO2          64.3  mmHg
CALCULATED
HCO3-(act)   32.0  mmol/L
sO2          90    %
Operator     RT44
QC status    PASS
Baseline   AJB 03MAR26
BGA STATION 3
ARTERIAL SAMPLE
Patient ID   01-017
Sample no.   2936
Drawn   26-MAY-2026 11:25
Printed 26-MAY-2026 11:33
Temp         37.0 C
MEASURED AT 37.0 C
pH           7.360
pCO2         52.8  mmHg
pO2          76.6  mmHg
CALCULATED
HCO3-(act)   29.5  mmol/L
sO2          96    %
Operator     RT12
QC status    PASS
Week 12   AJB 26MAY26

--- page 10 of 96 ---
Week 4 visit and Week 8 call
Site 01, Erie, PA    Study LRS-2041    WS-02 rev A
Subject no.
01-017
LRS-2041 QC source packets, page 10
Certified copy from site file, received 28-JUL-2026
Week 4 visit
Visit date
03 Apr 2026
Weight
109.8 kg
Systolic BP
132 mmHg
Diastolic BP
78 mmHg
Heart rate
67 /min
SpO2, resting
88 %
Device download
Download date
03 Apr 2026
Days used since fitting
22
Average hours per night
4.6 h
Mask leak, median
16 L/min
Completed by (initials / date)
AJB   03 Apr 2026
Week 8 telephone contact
Date of call
28 Apr 2026
Spoke with
subject
New adverse event?
Yes
Change in medicines?
No
Details in progress notes.
Completed by (initials / date)
AJB   28 Apr 2026

--- page 11 of 96 ---
Week 12 visit worksheet
Site 01, Erie, PA    Study LRS-2041    WS-03 rev B
Subject no.
01-017
LRS-2041 QC source packets, page 11
Certified copy from site file, received 28-JUL-2026
Week 12 visit
Visit date
26 May 2026
Weight
112.0 kg
Systolic BP
138 mmHg
Diastolic BP
61 mmHg
Heart rate
84 /min
SpO2, resting
95 %
Arterial blood gas (copied from analyzer printout)
Time drawn
11:25 am
pH
7.360
PaCO2
52.8 mmHg
HCO3-
29.5 mmol/L
PaO2
76.6 mmHg
O2 flow at draw
0 L/min
Spirometry and walk test
FEV1
0.61 L
FVC
1.58 L
FEV1 % predicted
33 %
6-minute walk
245 m
Device download
Download date
26 May 2026
Days used since Week 4
44
Average hours per night
7.8 h
Mask leak, median
36 L/min
End of study
Status
Completed
Date
26 May 2026
Completed by (initials / date)
AJB   26 May 2026

--- page 12 of 96 ---
Adverse event and medication logs
Site 01, Erie, PA    Study LRS-2041    AE-LOG v2.0
Subject no.
01-017
LRS-2041 QC source packets, page 12
Certified copy from site file, received 28-JUL-2026
Adverse events
Severity: Mild / Moderate / Severe.   Relationship to device: Not / Unlikely / Possibly / Probably / Definitely related.
#
Event
Start
Stop
Severity
Serious
Relationship
PI initials / date
1
Dry mouth
20 Apr 2026
10 May 2026
Mild
No
Possibly related
RTM 29APR26
Respiratory medicines, systemic corticosteroids and antibiotics
#
Medicine
Dose
Start
Stop
1
Ipratropium/albuterol neb
3 mL
18 Jun 2024
continuing
2
Albuterol HFA
90 mcg
08 Sep 2024
continuing
Completed by (initials / date)
AJB   08 Jun 2026

--- page 13 of 96 ---
Progress notes
Site 01, Erie, PA    Study LRS-2041    PN
Subject no.
01-017
LRS-2041 QC source packets, page 13
Certified copy from site file, received 28-JUL-2026
03 Mar 2026
Baseline done in one visit. Husband present for device teaching.
-- AJB
03 Apr 2026
BP taken after 5 min rest, right arm. Doing well with nasal pillows.
-- AJB
28 Apr 2026
Phone visit. C/o dry mouth since about a week ago, wakes to drink water. Humidifier turned up.
-- AJB
26 May 2026
Final visit. Dry mouth gone since 10 May.
-- AJB

--- page 14 of 96 ---
LRS-2041  Screening and baseline worksheet
Louisville, KY / site 02 / WS-01 rev B
ID
02-011
LRS-2041 QC source packets, page 14
Certified copy from site file, received 28-JUL-2026
Consent and demographics
ICF signed
12 Jan 2026
Year of birth
1951
Sex
Female
Ethnicity
Not Hispanic
Race
White
Respiratory history
Smoking status
Current
Pack-years
61
GOLD grade
4
Home oxygen
3 L/min
Exacerbations, past 12 mo
3
Baseline visit
Visit date
16 Jan 2026
Height
67 in
Weight
179
149
DWS 16JAN26
Systolic BP
121 mmHg
Diastolic BP
66 mmHg
Heart rate
97 /min
SpO2, resting
90 %
Arterial blood gas (copied from analyzer printout)
Time drawn
12:07
pH
7.357
PaCO2
55.3 mmHg
HCO3-
30.7 mmol/L
PaO2
69.4 mmHg
O2 flow at draw
3 L/min
Spirometry and walk test
FEV1
0.96 L
FVC
2.26 L
FEV1 % predicted
44 %
6-minute walk
386 m
Completed by (initials / date)
DWS   16 Jan 2026

--- page 15 of 96 ---
LRS-2041  Blood gas printouts
Louisville, KY / site 02 / mounted originals
ID
02-011
LRS-2041 QC source packets, page 15
Certified copy from site file, received 28-JUL-2026
ABL-STAT
ARTERIAL SAMPLE
Patient ID   02-011
Sample no.   9047
Drawn   16-JAN-2026 12:07
Printed 16-JAN-2026 12:16
Temp         37.0 C
MEASURED AT 37.0 C
pH           7.357
pCO2         55.3  mmHg
pO2          69.4  mmHg
CALCULATED
HCO3-(act)   30.7  mmol/L
sO2          93    %
Operator     RT16
QC status    PASS
Baseline   DWS 16JAN26
ABL-STAT
ARTERIAL SAMPLE
Patient ID   02-011
Sample no.   1826
Drawn   13-APR-2026 11:30
Printed 13-APR-2026 11:34
Temp         37.0 C
MEASURED AT 37.0 C
pH           7.381
pCO2         48.8  mmHg
pO2          55.3  mmHg
CALCULATED
HCO3-(act)   28.6  mmol/L
sO2          86    %
Operator     RT42
QC status    PASS
Week 12   DWS 13APR26

--- page 16 of 96 ---
LRS-2041  Week 4 visit and Week 8 call
Louisville, KY / site 02 / WS-02 rev A
ID
02-011
LRS-2041 QC source packets, page 16
Certified copy from site file, received 28-JUL-2026
Week 4 visit
Visit date
16 Feb 2026
Weight
151 lb
Systolic BP
150 mmHg
Diastolic BP
81 mmHg
Heart rate
85 /min
SpO2, resting
95 %
Device download
Download date
16 Feb 2026
Days used since fitting
27
Average hours per night
7.9 h
Mask leak, median
18 L/min
Completed by (initials / date)
DWS   16 Feb 2026
Week 8 telephone contact
Date of call
16 Mar 2026
Spoke with
subject
New adverse event?
No
Change in medicines?
No
Details in progress notes.
Completed by (initials / date)
DWS   16 Mar 2026

--- page 17 of 96 ---
LRS-2041  Week 12 visit worksheet
Louisville, KY / site 02 / WS-03 rev B
ID
02-011
LRS-2041 QC source packets, page 17
Certified copy from site file, received 28-JUL-2026
Week 12 visit
Visit date
13 Apr 2026
Weight
152 lb
Systolic BP
109 mmHg
Diastolic BP
88 mmHg
Heart rate
95 /min
SpO2, resting
91 %
Arterial blood gas (copied from analyzer printout)
Time drawn
11:30
pH
7.381
PaCO2
48.8 mmHg
HCO3-
28.6 mmol/L
PaO2
55.3 mmHg
O2 flow at draw
3 L/min
Spirometry and walk test
FEV1
0.96 L
FVC
2.22 L
FEV1 % predicted
44 %
6-minute walk
362 m
Device download
Download date
13 Apr 2026
Days used since Week 4
56
Average hours per night
8.0 h
Mask leak, median
34 L/min
End of study
Status
Completed
Date
13 Apr 2026
Completed by (initials / date)
DWS   13 Apr 2026

--- page 18 of 96 ---
LRS-2041  Adverse event and medication logs
Louisville, KY / site 02 / AE-LOG v1.0
ID
02-011
LRS-2041 QC source packets, page 18
Certified copy from site file, received 28-JUL-2026
Adverse events
Severity: Mild / Moderate / Severe.   Relationship to device: Not / Possibly / Probably / Definitely related.
#
Event
Start
Stop
Severity
Serious
Relationship
PI initials / date
1
Headache
30 Jan 2026
16 Feb 2026
Moderate
No
Not
KLP 20FEB26
Respiratory medicines, systemic corticosteroids and antibiotics
#
Medicine
Dose
Start
Stop
1
Ipratropium/albuterol neb
3 mL
07 Dec 2023
continuing
Completed by (initials / date)
DWS   13 Apr 2026

--- page 19 of 96 ---
LRS-2041  Progress notes
Louisville, KY / site 02 / PN
ID
02-011
LRS-2041 QC source packets, page 19
Certified copy from site file, received 28-JUL-2026
16 Jan 2026
Baseline visit. Wt on clinic scale (lb), shoes off.
-- DWS
16 Feb 2026
Headaches on and off first half of Feb, took acetaminophen. Last one this morning, very mild.
-- DWS
25 Mar 2026
Signed updated consent form (ICF v3.0, Amendment 3) at clinic today. Copy given.
-- DWS
13 Apr 2026
Final visit. No complaints. Continues home nebs.
-- DWS

--- page 20 of 96 ---
Screening and baseline worksheet
Site 03, Rochester, NY    Study LRS-2041    WS-01 rev B
Subject no.
03-009
LRS-2041 QC source packets, page 20
Certified copy from site file, received 28-JUL-2026
Consent and demographics
ICF signed
29 Dec 2025
Year of birth
1944
Sex
Male
Ethnicity
Not Hispanic
Race
White
Respiratory history
Smoking status
Former
Pack-years
39
GOLD grade
4
Home oxygen
2 L/min
Exacerbations, past 12 mo
4
Baseline visit
Visit date
06 Jan 2026
Height
167 cm
Weight
89.5 kg
Systolic BP
147 mmHg
Diastolic BP
62 mmHg
Heart rate
72 /min
SpO2, resting
94 %
Arterial blood gas (copied from analyzer printout)
Time drawn
12:08
pH
7.350
PaCO2
54.8
56.3
CMV 07MAY26
HCO3-
30.7 mmol/L
PaO2
73.1 mmHg
O2 flow at draw
2 L/min
Spirometry and walk test
FEV1
0.69 L
FVC
1.78 L
FEV1 % predicted
44 %
6-minute walk
313 m
Completed by (initials / date)
CMV   06 Jan 2026

--- page 21 of 96 ---
Blood gas printouts
Site 03, Rochester, NY    Study LRS-2041    mounted originals
Subject no.
03-009
LRS-2041 QC source packets, page 21
Certified copy from site file, received 28-JUL-2026
RAPIDGAS 1240
ARTERIAL SAMPLE
Patient ID   03-009
Sample no.   9656
Drawn   06-JAN-2026 12:08
Printed 06-JAN-2026 12:16
Temp         36.4 C
MEASURED AT 37.0 C
pH           7.350
pCO2         56.3  mmHg
pO2          73.1  mmHg
CALCULATED
HCO3-(act)   30.7  mmol/L
sO2          94    %
TEMP CORRECTED 36.4 C
pH(T)        7.359
pCO2(T)      54.8  mmHg
Operator     RT24
QC status    PASS
Baseline   CMV 06JAN26
RAPIDGAS 1240
ARTERIAL SAMPLE
Patient ID   03-009
Sample no.   6311
Drawn   31-MAR-2026 11:33
Printed 31-MAR-2026 11:39
Temp         36.2 C
MEASURED AT 37.0 C
pH           7.363
pCO2         51.9  mmHg
pO2          59.9  mmHg
CALCULATED
HCO3-(act)   29.2  mmol/L
sO2          88    %
TEMP CORRECTED 36.2 C
pH(T)        7.375
pCO2(T)      50.1  mmHg
Operator     RT17
QC status    PASS
Week 12   CMV 31MAR26

--- page 22 of 96 ---
Week 4 visit and Week 8 call
Site 03, Rochester, NY    Study LRS-2041    WS-02 rev A
Subject no.
03-009
LRS-2041 QC source packets, page 22
Certified copy from site file, received 28-JUL-2026
Week 4 visit
Visit date
02 Feb 2026
Weight
91.2 kg
Systolic BP
139 mmHg
Diastolic BP
92 mmHg
Heart rate
62 /min
SpO2, resting
90 %
Device download
Download date
02 Feb 2026
Days used since fitting
24
Average hours per night
4.7 h
Mask leak, median
29 L/min
Completed by (initials / date)
CMV   02 Feb 2026
Week 8 telephone contact
Date of call
03 Mar 2026
Spoke with
subject
New adverse event?
Yes
Change in medicines?
No
Details in progress notes.
Completed by (initials / date)
CMV   03 Mar 2026

--- page 23 of 96 ---
Week 12 visit worksheet
Site 03, Rochester, NY    Study LRS-2041    WS-03 rev B
Subject no.
03-009
LRS-2041 QC source packets, page 23
Certified copy from site file, received 28-JUL-2026
Week 12 visit
Visit date
31 Mar 2026
Weight
90.0 kg
Systolic BP
141 mmHg
Diastolic BP
82 mmHg
Heart rate
62 /min
SpO2, resting
88 %
Arterial blood gas (copied from analyzer printout)
Time drawn
11:33
pH
7.363
PaCO2
50.1 mmHg
HCO3-
29.2 mmol/L
PaO2
59.9 mmHg
O2 flow at draw
3 L/min
Spirometry and walk test
FEV1
0.68 L
FVC
1.80 L
FEV1 % predicted
43 %
6-minute walk
313 m
Device download
Download date
31 Mar 2026
Days used since Week 4
50
Average hours per night
7.0 h
Mask leak, median
25 L/min
End of study
Status
Completed
Date
31 Mar 2026
Completed by (initials / date)
CMV   31 Mar 2026

--- page 24 of 96 ---
Adverse event and medication logs
Site 03, Rochester, NY    Study LRS-2041    AE-LOG v1.0
Subject no.
03-009
LRS-2041 QC source packets, page 24
Certified copy from site file, received 28-JUL-2026
Adverse events
Severity: Mild / Moderate / Severe.   Relationship to device: Not / Possibly / Probably / Definitely related.
#
Event
Start
Stop
Severity
Serious
Relationship
PI initials / date
1
Sore throat
14 Feb 2026
03 Mar 2026
Mild
No
Not
JHN 04MAR26
Respiratory medicines, systemic corticosteroids and antibiotics
#
Medicine
Dose
Start
Stop
1
Roflumilast
500 mcg
23 Mar 2024
continuing
2
Albuterol HFA
90 mcg
18 Oct 2025
continuing
Completed by (initials / date)
CMV   31 Mar 2026

--- page 25 of 96 ---
Progress notes
Site 03, Rochester, NY    Study LRS-2041    PN
Subject no.
03-009
LRS-2041 QC source packets, page 25
Certified copy from site file, received 28-JUL-2026
06 Jan 2026
Baseline visit. Temp 36.4 at time of ABG. Pt asks about travel with device, letter provided.
-- CMV
02 Feb 2026
Doing well. No new meds.
-- CMV
03 Mar 2026
Phone visit. Sore throat two weeks, gone today.
-- CMV
31 Mar 2026
Final visit. Temp 36.2 at ABG. Walk test one rest stop.
-- CMV
07 May 2026
PaCO2 values corrected to 37 C line per NTF-03-02.
-- CMV

--- page 26 of 96 ---
LRS-2041  Screening and baseline worksheet
Des Moines, IA / site 04 / WS-01 rev B
ID
04-003
LRS-2041 QC source packets, page 26
Certified copy from site file, received 28-JUL-2026
Consent and demographics
ICF signed
14 Oct 2025
Year of birth
1952
Sex
Male
Ethnicity
Not Hispanic
Race
White
Respiratory history
Smoking status
Current
Pack-years
34
GOLD grade
3
Home oxygen
2 L/min
Exacerbations, past 12 mo
3
Baseline visit
Visit date
20 Oct 2025
Height
174 cm
Weight
60.1 kg
Systolic BP
108 mmHg
Diastolic BP
78 mmHg
Heart rate
63 /min
SpO2, resting
91 %
Arterial blood gas (copied from analyzer printout)
Time drawn
14:58
pH
7.382
PaCO2
60.2 mmHg
HCO3-
35.4 mmol/L
PaO2
66.6 mmHg
O2 flow at draw
2 L/min
Spirometry and walk test
FEV1
0.74 L
FVC
1.88 L
FEV1 % predicted
29 %
6-minute walk
258 m
Completed by (initials / date)
SGR   20 Oct 2025

--- page 27 of 96 ---

… (the rest is in the original file)
```

## LRS-2041\_access\_and\_delegation.xlsx

[Open the file](inputs/LRS-2041_access_and_delegation.xlsx) · Excel workbook, 13 KB

**Sheet: EDC accounts**

| User ID | User | Job | EDC role | Site | Account status | Created | Deactivated | Last login (UTC) | Last password reset (UTC) | Reset via | Ticket |
|---|---|---|---|---|---|---|---|---|---|---|---|
| u0101 | RTM | Principal Investigator | Investigator | 01 | Active | 01-SEP-2025 |   | 2026-07-30T19:27:18Z | 2026-04-17T17:20:12Z | Help desk | HD-46844 |
| u0102 | AJB | Study Coordinator | Site data entry | 01 | Active | 02-SEP-2025 |   | 2026-07-30T14:24:22Z | 2026-06-19T20:35:39Z | Help desk | HD-47827 |
| u0201 | KLP | Principal Investigator | Investigator | 02 | Active | 27-AUG-2025 |   | 2026-07-31T15:49:25Z | 2026-05-08T21:00:54Z | Self-service |   |
| u0202 | DWS | Study Coordinator | Site data entry | 02 | Active | 28-AUG-2025 |   | 2026-07-27T17:48:46Z | 2026-04-10T20:11:50Z | Self-service |   |
| u0301 | JHN | Principal Investigator | Investigator | 03 | Active | 25-AUG-2025 |   | 2026-07-31T19:22:41Z | 2026-05-26T19:11:21Z | Self-service |   |
| u0302 | CMV | Study Coordinator | Site data entry | 03 | Active | 26-AUG-2025 |   | 2026-07-22T13:12:58Z | 2026-07-09T21:49:16Z | Self-service |   |
| u0303 | PDC | Study Coordinator | Site data entry | 03 | Active | 08-OCT-2025 |   | 2026-07-27T14:13:58Z | 2026-06-29T16:12:04Z | Help desk | HD-47977 |
| u0401 | PEO | Principal Investigator | Investigator | 04 | Active | 25-AUG-2025 |   | 2026-07-30T20:37:36Z | 2026-04-30T21:57:28Z | Self-service |   |
| u0402 | SGR | Study Coordinator | Site data entry | 04 | Active | 26-AUG-2025 |   | 2026-07-24T18:41:23Z | 2026-05-15T14:06:53Z | Self-service |   |
| u0403 | LHA | Study Coordinator | Site data entry | 04 | Active | 28-AUG-2025 |   | 2026-04-29T18:54:10Z | 2026-03-09T16:47:21Z | Self-service |   |
| u0501 | LTB | Principal Investigator | Investigator | 05 | Active | 20-AUG-2025 |   | 2026-07-30T17:38:53Z | 2026-07-16T20:52:05Z | Self-service |   |
| u0502 | BRH | Study Coordinator | Site data entry | 05 | Active | 21-AUG-2025 |   | 2026-07-28T12:57:42Z | 2026-04-17T21:06:17Z | Self-service |   |
| u0601 | NAF | Principal Investigator | Investigator | 06 | Active | 28-AUG-2025 |   | 2026-07-31T18:08:00Z | 2026-04-21T21:07:22Z | Self-service |   |
| u0602 | MCD | Study Coordinator | Site data entry | 06 | Active | 29-AUG-2025 |   | 2026-07-27T19:10:51Z | 2026-07-17T19:48:37Z | Self-service |   |
| u0701 | EJW | Principal Investigator | Investigator | 07 | Active | 01-SEP-2025 |   | 2026-07-10T17:54:28Z | 2026-05-01T16:14:36Z | Self-service |   |
| u0702 | TKS | Study Coordinator | Site data entry | 07 | Active | 02-SEP-2025 |   | 2026-06-29T15:38:05Z | 2026-03-25T15:49:51Z | Self-service |   |
| u0703 | CWG | Study Coordinator | Site data entry | 07 | Active | 29-AUG-2025 |   | 2026-07-15T22:54:46Z | 2026-07-13T20:16:40Z | Help desk | HD-48213 |
| u0704 | BTR | Study Coordinator | Site data entry | 07 | Active | 17-JUN-2026 |   | 2026-07-02T14:47:28Z | 2026-06-26T13:31:40Z | Help desk | HD-47933 |
| u0801 | GLO | Principal Investigator | Investigator | 08 | Active | 04-SEP-2025 |   | 2026-07-31T18:42:25Z | 2026-04-23T19:07:16Z | Self-service |   |
| u0802 | HPR | Study Coordinator | Site data entry | 08 | Active | 05-SEP-2025 |   | 2026-07-24T19:08:43Z | 2026-05-11T20:03:41Z | Self-service |   |
| u0803 | MEP | Study Coordinator | Site data entry | 08 | Active | 04-SEP-2025 |   | 2026-05-14T17:34:19Z | 2026-02-24T14:09:19Z | Self-service |   |
| u0901 | DVB | Principal Investigator | Investigator | 09 | Active | 01-SEP-2025 |   | 2026-07-31T18:36:06Z | 2026-07-27T20:58:22Z | Self-service |   |
| u0902 | WNC | Study Coordinator | Site data entry | 09 | Active | 02-SEP-2025 |   | 2026-07-16T18:09:34Z | 2026-04-09T19:36:00Z | Help desk | HD-46726 |
| u0903 | OJF | Study Coordinator | Site data entry | 09 | Active | 09-FEB-2026 |   | 2026-06-19T23:24:31Z | 2026-05-29T13:44:00Z | Help desk | HD-47501 |
| u1001 | AFS | Principal Investigator | Investigator | 10 | Active | 08-SEP-2025 |   | 2026-07-29T18:05:19Z | 2026-07-13T19:30:06Z | Self-service |   |
| u1002 | ROM | Study Coordinator | Site data entry | 10 | Active | 09-SEP-2025 |   | 2026-07-17T17:10:34Z | 2026-06-26T16:16:13Z | Self-service |   |
| u1101 | KJD | Principal Investigator | Investigator | 11 | Deactivated | 01-SEP-2025 | 13-JUL-2026 | 2026-07-08T18:53:50Z | 2026-06-25T15:10:09Z | Help desk | HD-47915 |
| u1102 | ELT | Study Coordinator | Site data entry | 11 | Deactivated | 02-SEP-2025 | 02-JUN-2026 | 2026-05-30T01:09:00Z | 2026-03-04T21:49:24Z | Self-service |   |
| u1103 | VRL | Study Coordinator | Site data entry | 11 | Active | 20-MAY-2026 |   | 2026-07-27T16:04:41Z | 2026-05-21T19:31:32Z | Self-service |   |
| u1104 | TAN | Principal Investigator | Investigator | 11 | Active | 01-JUL-2026 |   | 2026-07-29T18:28:26Z | 2026-07-03T14:30:39Z | Self-service |   |
| u1201 | JMB | Principal Investigator | Investigator | 12 | Active | 03-SEP-2025 |   | 2026-07-30T17:28:36Z | 2026-05-20T17:18:29Z | Self-service |   |
| u1202 | SKY | Study Coordinator | Site data entry | 12 | Active | 04-SEP-2025 |   | 2026-07-24T20:05:12Z | 2026-07-20T20:04:02Z | Help desk | HD-48302 |
| u9001 | Victoria King | Associate Director, Clinical Data Management | Read only | Sponsor | Active | 11-AUG-2025 |   | 2026-07-20T16:54:00Z | 2026-07-17T14:42:56Z | Help desk | HD-48256 |
| u9004 | Logan Wright | EDC System Administrator | System administrator | Sponsor | Active | 11-AUG-2025 |   | 2026-08-05T11:56:17Z | 2026-05-08T14:49:27Z | Help desk | HD-47174 |
| u9005 | Thuy Tidwell | Clinical Data Manager | Data manager | Sponsor | Active | 11-AUG-2025 |   | 2026-08-04T13:00:58Z | 2026-06-26T20:56:31Z | Self-service |   |
| u9006 | Kwame Myers | Lead Data Manager, LRS-2041 | Data manager | Sponsor | Active | 11-AUG-2025 |   | 2026-08-06T15:53:04Z | 2026-04-21T19:12:56Z | Self-service |   |
| u9007 | Svetlana Nunez | Medical Coding Specialist | Coder | Sponsor | Active | 11-AUG-2025 |   | 2026-08-04T14:08:45Z | 2026-06-09T17:18:55Z | Self-service |   |
| u9008 | Samir Wheeler | Manager, Device Safety | Read only | Sponsor | Active | 11-AUG-2025 |   | 2026-08-06T18:25:20Z | 2026-07-23T21:20:20Z | Self-service |   |
| u9010 | Jack Cole | Clinical Operations Lead, LRS-2041 | Read only | Sponsor | Active | 11-AUG-2025 |   | 2026-08-06T14:27:08Z | 2026-04-24T17:23:48Z | Self-service |   |
| u9011 | Field monitor, sites 01-04 (contract) | Site Monitor | Monitor | Sponsor | Active | 11-AUG-2025 |   | 2026-08-06T15:55:52Z | 2026-05-08T20:47:49Z | Self-service |   |
| u9012 | Field monitor, sites 05-08 (contract) | Site Monitor | Monitor | Sponsor | Active | 11-AUG-2025 |   | 2026-08-06T14:43:39Z | 2026-05-28T19:32:34Z | Self-service |   |
| u9013 | Field monitor, sites 09-12 (contract) | Site Monitor | Monitor | Sponsor | Active | 11-AUG-2025 |   | 2026-08-05T16:33:00Z | 2026-07-02T19:47:56Z | Self-service |   |

**Sheet: Delegation and training**

| Site | Initials | User ID | Study role | Delegated tasks | Delegation start | Delegation end | EDC training completed |
|---|---|---|---|---|---|---|---|
| 01 | RTM | u0101 | Principal Investigator | Oversight; eligibility; AE causality; casebook signature | 25-AUG-2025 |   | 01-SEP-2025 |
| 01 | AJB | u0102 | Study Coordinator | Consent; visits; source; EDC entry; queries | 25-AUG-2025 |   | 02-SEP-2025 |
| 02 | KLP | u0201 | Principal Investigator | Oversight; eligibility; AE causality; casebook signature | 21-AUG-2025 |   | 27-AUG-2025 |
| 02 | DWS | u0202 | Study Coordinator | Consent; visits; source; EDC entry; queries | 21-AUG-2025 |   | 28-AUG-2025 |
| 03 | JHN | u0301 | Principal Investigator | Oversight; eligibility; AE causality; casebook signature | 19-AUG-2025 |   | 25-AUG-2025 |
| 03 | CMV | u0302 | Study Coordinator | Consent; visits; source; EDC entry; queries | 19-AUG-2025 |   | 26-AUG-2025 |
| 03 | PDC | u0303 | Study Coordinator | Consent; visits; source; EDC entry; queries | 06-OCT-2025 |   | 08-OCT-2025 |
| 04 | PEO | u0401 | Principal Investigator | Oversight; eligibility; AE causality; casebook signature | 20-AUG-2025 |   | 25-AUG-2025 |
| 04 | SGR | u0402 | Study Coordinator | Consent; visits; source; EDC entry; queries | 20-AUG-2025 |   | 26-AUG-2025 |
| 04 | LHA | u0403 | Study Coordinator | Consent; visits; source; EDC entry; queries | 25-AUG-2025 | 30-APR-2026 | 28-AUG-2025 |
| 05 | LTB | u0501 | Principal Investigator | Oversight; eligibility; AE causality; casebook signature | 18-AUG-2025 |   | 20-AUG-2025 |
| 05 | BRH | u0502 | Study Coordinator | Consent; visits; source; EDC entry; queries | 18-AUG-2025 |   | 21-AUG-2025 |
| 06 | NAF | u0601 | Principal Investigator | Oversight; eligibility; AE causality; casebook signature | 21-AUG-2025 |   | 28-AUG-2025 |
| 06 | MCD | u0602 | Study Coordinator | Consent; visits; source; EDC entry; queries | 21-AUG-2025 |   | 29-AUG-2025 |
| 07 | EJW | u0701 | Principal Investigator | Oversight; eligibility; AE causality; casebook signature | 25-AUG-2025 |   | 01-SEP-2025 |
| 07 | TKS | u0702 | Study Coordinator | Consent; visits; source; EDC entry; queries | 25-AUG-2025 |   | 02-SEP-2025 |
| 07 | CWG | u0703 | Study Coordinator | Consent; visits; source; EDC entry; queries | 25-AUG-2025 | 19-JUN-2026 | 29-AUG-2025 |
| 07 | BTR | u0704 | Study Coordinator | Consent; visits; source; EDC entry; queries | 15-JUN-2026 |   | 17-JUN-2026 |
| 08 | GLO | u0801 | Principal Investigator | Oversight; eligibility; AE causality; casebook signature | 01-SEP-2025 |   | 04-SEP-2025 |
| 08 | HPR | u0802 | Study Coordinator | Consent; visits; source; EDC entry; queries | 01-SEP-2025 |   | 05-SEP-2025 |
| 08 | MEP | u0803 | Study Coordinator | Consent; visits; source; EDC entry; queries | 02-SEP-2025 | 15-MAY-2026 | 04-SEP-2025 |
| 09 | DVB | u0901 | Principal Investigator | Oversight; eligibility; AE causality; casebook signature | 26-AUG-2025 |   | 01-SEP-2025 |
| 09 | WNC | u0902 | Study Coordinator | Consent; visits; source; EDC entry; queries | 26-AUG-2025 |   | 02-SEP-2025 |
| 09 | OJF | u0903 | Study Coordinator | Consent; visits; source; EDC entry; queries | 09-FEB-2026 |   | 11-FEB-2026 |
| 10 | AFS | u1001 | Principal Investigator | Oversight; eligibility; AE causality; casebook signature | 01-SEP-2025 |   | 08-SEP-2025 |
| 10 | ROM | u1002 | Study Coordinator | Consent; visits; source; EDC entry; queries | 01-SEP-2025 |   | 09-SEP-2025 |
| 11 | KJD | u1101 | Principal Investigator | Oversight; eligibility; AE causality; casebook signature | 26-AUG-2025 | 30-JUN-2026 | 01-SEP-2025 |
| 11 | ELT | u1102 | Study Coordinator | Consent; visits; source; EDC entry; queries | 26-AUG-2025 | 29-MAY-2026 | 02-SEP-2025 |
| 11 | VRL | u1103 | Study Coordinator | Consent; visits; source; EDC entry; queries | 18-MAY-2026 |   | 20-MAY-2026 |
| 11 | TAN | u1104 | Principal Investigator | Oversight; eligibility; AE causality; casebook signature | 01-JUL-2026 |   | 25-JUN-2026 |
| 12 | JMB | u1201 | Principal Investigator | Oversight; eligibility; AE causality; casebook signature | 27-AUG-2025 |   | 03-SEP-2025 |
| 12 | SKY | u1202 | Study Coordinator | Consent; visits; source; EDC entry; queries | 27-AUG-2025 |   | 04-SEP-2025 |

**Sheet: Sites**

| Site | Location | Time zone | Subjects enrolled |
|---|---|---|---|
| 01 | Erie, PA | America/New\_York | 22 |
| 02 | Louisville, KY | America/New\_York | 19 |
| 03 | Rochester, NY | America/New\_York | 18 |
| 04 | Des Moines, IA | America/Chicago | 17 |
| 05 | Knoxville, TN | America/New\_York | 20 |
| 06 | Tulsa, OK | America/Chicago | 16 |
| 07 | Dayton, OH | America/New\_York | 19 |
| 08 | Richmond, VA | America/New\_York | 18 |
| 09 | Spokane, WA | America/Los\_Angeles | 17 |
| 10 | Omaha, NE | America/Chicago | 15 |
| 11 | Boise, ID | America/Denver | 16 |
| 12 | Green Bay, WI | America/Chicago | 17 |

**Sheet: Notes**

- Note
- Accounts listed from the EDC admin console on 07-AUG-2026. Site staff are shown by initials only.
- Delegation and training dates are transcribed from the site delegation logs and training certificates held in the eTMF; they are local calendar dates at the site.
- Logs and console times are UTC.
- Employees and contract monitors reach EDC through the company VPN (single outbound address). Sites connect directly.

## LRS-2041\_audit\_trail\_2026-08-07.csv

[Open the file](inputs/LRS-2041_audit_trail_2026-08-07.csv) · CSV table, 1.6 MB

| AUDIT\_ID | SITE | SUBJID | FORM | VISIT | REC | FIELD | ACTION | OLD\_VALUE | NEW\_VALUE | REASON | USER\_ID | SESSION\_ID | TS\_UTC | FORM\_VER |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 700001 | 02 | 02-001 | DM | BL | 1 | CONSDT | I |   | 17-SEP-2025 |   | u0202 | S40211 | 2025-09-23T18:52:41Z | 2.0 |
| 700002 | 02 | 02-001 | DM | BL | 1 | BRTHYR | I |   | 1944 |   | u0202 | S40211 | 2025-09-23T18:52:41Z | 2.0 |
| 700003 | 02 | 02-001 | DM | BL | 1 | SEX | I |   | 1 |   | u0202 | S40211 | 2025-09-23T18:52:41Z | 2.0 |
| 700004 | 02 | 02-001 | DM | BL | 1 | ETHNIC | I |   | 2 |   | u0202 | S40211 | 2025-09-23T18:52:41Z | 2.0 |
| 700005 | 02 | 02-001 | DM | BL | 1 | RACE | I |   | 1 |   | u0202 | S40211 | 2025-09-23T18:52:41Z | 2.0 |
| 700006 | 02 | 02-001 | MH | BL | 1 | SMOKE | I |   | 1 |   | u0202 | S40211 | 2025-09-23T18:55:13Z | 2.0 |
| 700007 | 02 | 02-001 | MH | BL | 1 | PACKYR | I |   | 79 |   | u0202 | S40211 | 2025-09-23T18:55:13Z | 2.0 |
| 700008 | 02 | 02-001 | MH | BL | 1 | GOLD | I |   | 3 |   | u0202 | S40211 | 2025-09-23T18:55:13Z | 2.0 |
| 700009 | 02 | 02-001 | MH | BL | 1 | HOMEO2 | I |   | 2 |   | u0202 | S40211 | 2025-09-23T18:55:13Z | 2.0 |
| 700010 | 02 | 02-001 | MH | BL | 1 | EXACPY | I |   | 3 |   | u0202 | S40211 | 2025-09-23T18:55:13Z | 2.0 |
| 700011 | 02 | 02-001 | VS | BL | 1 | VSDT | I |   | 22-SEP-2025 |   | u0202 | S40211 | 2025-09-23T18:56:42Z | 2.0 |
| 700012 | 02 | 02-001 | VS | BL | 1 | HEIGHT | I |   | 165.1 |   | u0202 | S40211 | 2025-09-23T18:56:42Z | 2.0 |
| 700013 | 02 | 02-001 | VS | BL | 1 | WEIGHT | I |   | 75.7 |   | u0202 | S40211 | 2025-09-23T18:56:42Z | 2.0 |
| 700014 | 02 | 02-001 | VS | BL | 1 | SBP | I |   | 139 |   | u0202 | S40211 | 2025-09-23T18:56:42Z | 2.0 |
| 700015 | 02 | 02-001 | VS | BL | 1 | DBP | I |   | 86 |   | u0202 | S40211 | 2025-09-23T18:56:42Z | 2.0 |
| 700016 | 02 | 02-001 | VS | BL | 1 | HR | I |   | 63 |   | u0202 | S40211 | 2025-09-23T18:56:42Z | 2.0 |
| 700017 | 02 | 02-001 | VS | BL | 1 | SPO2 | I |   | 89 |   | u0202 | S40211 | 2025-09-23T18:56:42Z | 2.0 |
| 700018 | 02 | 02-001 | ABG | BL | 1 | ABGDT | I |   | 22-SEP-2025 |   | u0202 | S40211 | 2025-09-23T18:57:37Z | 2.0 |
| 700019 | 02 | 02-001 | ABG | BL | 1 | ABGTM | I |   | 12:27 |   | u0202 | S40211 | 2025-09-23T18:57:37Z | 2.0 |
| 700020 | 02 | 02-001 | ABG | BL | 1 | PH | I |   | 7.373 |   | u0202 | S40211 | 2025-09-23T18:57:37Z | 2.0 |
| 700021 | 02 | 02-001 | ABG | BL | 1 | PACO2 | I |   | 61.8 |   | u0202 | S40211 | 2025-09-23T18:57:37Z | 2.0 |
| 700022 | 02 | 02-001 | ABG | BL | 1 | HCO3 | I |   | 35.6 |   | u0202 | S40211 | 2025-09-23T18:57:37Z | 2.0 |
| 700023 | 02 | 02-001 | ABG | BL | 1 | PAO2 | I |   | 65.7 |   | u0202 | S40211 | 2025-09-23T18:57:37Z | 2.0 |
| 700024 | 02 | 02-001 | ABG | BL | 1 | O2FLOW | I |   | 2 |   | u0202 | S40211 | 2025-09-23T18:57:37Z | 2.0 |
| 700025 | 02 | 02-001 | SPIRO | BL | 1 | SPDT | I |   | 22-SEP-2025 |   | u0202 | S40211 | 2025-09-23T18:59:20Z | 2.0 |
| 700026 | 02 | 02-001 | SPIRO | BL | 1 | FEV1 | I |   | 1.09 |   | u0202 | S40211 | 2025-09-23T18:59:20Z | 2.0 |
| 700027 | 02 | 02-001 | SPIRO | BL | 1 | FVC | I |   | 2.44 |   | u0202 | S40211 | 2025-09-23T18:59:20Z | 2.0 |
| 700028 | 02 | 02-001 | SPIRO | BL | 1 | FEV1PP | I |   | 28 |   | u0202 | S40211 | 2025-09-23T18:59:20Z | 2.0 |
| 700029 | 02 | 02-001 | SIXMWT | BL | 1 | WKDT | I |   | 22-SEP-2025 |   | u0202 | S40211 | 2025-09-23T19:00:04Z | 2.0 |
| 700030 | 02 | 02-001 | SIXMWT | BL | 1 | DIST | I |   | 339 |   | u0202 | S40211 | 2025-09-23T19:00:04Z | 2.0 |
| 700031 | 02 | 02-001 | CM | LOG | 1 | CMTRT | I |   | Tiotropium |   | u0202 | S40211 | 2025-09-23T19:01:36Z | 2.0 |
| 700032 | 02 | 02-001 | CM | LOG | 1 | CMDOSE | I |   | 18 mcg |   | u0202 | S40211 | 2025-09-23T19:01:36Z | 2.0 |
| 700033 | 02 | 02-001 | CM | LOG | 1 | CMSTDT | I |   | 30-JUN-2023 |   | u0202 | S40211 | 2025-09-23T19:01:36Z | 2.0 |
| 700034 | 02 | 02-001 | CM | LOG | 1 | CMENDT | I |   |   |   | u0202 | S40211 | 2025-09-23T19:01:36Z | 2.0 |
| 700035 | 02 | 02-001 | CM | LOG | 2 | CMTRT | I |   | Albuterol HFA |   | u0202 | S40211 | 2025-09-23T19:02:11Z | 2.0 |
| 700036 | 02 | 02-001 | CM | LOG | 2 | CMDOSE | I |   | 90 mcg |   | u0202 | S40211 | 2025-09-23T19:02:11Z | 2.0 |
| 700037 | 02 | 02-001 | CM | LOG | 2 | CMSTDT | I |   | 01-JUL-2025 |   | u0202 | S40211 | 2025-09-23T19:02:11Z | 2.0 |
| 700038 | 02 | 02-001 | CM | LOG | 2 | CMENDT | I |   |   |   | u0202 | S40211 | 2025-09-23T19:02:11Z | 2.0 |
| 700039 | 12 | 12-001 | DM | BL | 1 | CONSDT | I |   | 18-SEP-2025 |   | u1202 | S40212 | 2025-09-23T19:23:53Z | 2.0 |
| 700040 | 12 | 12-001 | DM | BL | 1 | BRTHYR | I |   | 1947 |   | u1202 | S40212 | 2025-09-23T19:23:53Z | 2.0 |
| 700041 | 12 | 12-001 | DM | BL | 1 | SEX | I |   | 2 |   | u1202 | S40212 | 2025-09-23T19:23:53Z | 2.0 |
| 700042 | 12 | 12-001 | DM | BL | 1 | ETHNIC | I |   | 2 |   | u1202 | S40212 | 2025-09-23T19:23:53Z | 2.0 |
| 700043 | 12 | 12-001 | DM | BL | 1 | RACE | I |   | 1 |   | u1202 | S40212 | 2025-09-23T19:23:53Z | 2.0 |
| 700044 | 12 | 12-001 | MH | BL | 1 | SMOKE | I |   | 2 |   | u1202 | S40212 | 2025-09-23T19:26:17Z | 2.0 |
| 700045 | 12 | 12-001 | MH | BL | 1 | PACKYR | I |   | 71 |   | u1202 | S40212 | 2025-09-23T19:26:17Z | 2.0 |
| 700046 | 12 | 12-001 | MH | BL | 1 | GOLD | I |   | 3 |   | u1202 | S40212 | 2025-09-23T19:26:17Z | 2.0 |
| 700047 | 12 | 12-001 | MH | BL | 1 | HOMEO2 | I |   | 4 |   | u1202 | S40212 | 2025-09-23T19:26:17Z | 2.0 |
| 700048 | 12 | 12-001 | MH | BL | 1 | EXACPY | I |   | 1 |   | u1202 | S40212 | 2025-09-23T19:26:17Z | 2.0 |
| 700049 | 12 | 12-001 | VS | BL | 1 | VSDT | I |   | 22-SEP-2025 |   | u1202 | S40212 | 2025-09-23T19:29:06Z | 2.0 |
| 700050 | 12 | 12-001 | VS | BL | 1 | HEIGHT | I |   | 154.0 |   | u1202 | S40212 | 2025-09-23T19:29:06Z | 2.0 |
| 700051 | 12 | 12-001 | VS | BL | 1 | WEIGHT | I |   | 84.1 |   | u1202 | S40212 | 2025-09-23T19:29:06Z | 2.0 |
| 700052 | 12 | 12-001 | VS | BL | 1 | SBP | I |   | 157 |   | u1202 | S40212 | 2025-09-23T19:29:06Z | 2.0 |
| 700053 | 12 | 12-001 | VS | BL | 1 | DBP | I |   | 82 |   | u1202 | S40212 | 2025-09-23T19:29:06Z | 2.0 |
| 700054 | 12 | 12-001 | VS | BL | 1 | HR | I |   | 72 |   | u1202 | S40212 | 2025-09-23T19:29:06Z | 2.0 |
| 700055 | 12 | 12-001 | VS | BL | 1 | SPO2 | I |   | 89 |   | u1202 | S40212 | 2025-09-23T19:29:06Z | 2.0 |
| 700056 | 12 | 12-001 | ABG | BL | 1 | ABGDT | I |   | 22-SEP-2025 |   | u1202 | S40212 | 2025-09-23T19:30:27Z | 2.0 |
| 700057 | 12 | 12-001 | ABG | BL | 1 | ABGTM | I |   | 09:02 |   | u1202 | S40212 | 2025-09-23T19:30:27Z | 2.0 |
| 700058 | 12 | 12-001 | ABG | BL | 1 | PH | I |   | 7.380 |   | u1202 | S40212 | 2025-09-23T19:30:27Z | 2.0 |
| 700059 | 12 | 12-001 | ABG | BL | 1 | PACO2 | I |   | 55.0 |   | u1202 | S40212 | 2025-09-23T19:30:27Z | 2.0 |

… (19,836 more rows in the original file)

## LRS-2041\_notes\_to\_file.pdf

[Open the file](inputs/LRS-2041_notes_to_file.pdf) · PDF, 3 KB

```
LRS-2041 eTMF 05.04, notes to file
Page 1
LRS-2041 notes to file
Extract from the eTMF, section 05.04, notes affecting clinical data. Printed 07-AUG-2026.
NTF-06-01: Walk test course length
Site 06, Tulsa, 03-OCT-2025
The corridor at site 06 allows a 25 m course, not 30 m. Distance is full laps times 25 plus the part lap. Accepted by the
sponsor for all subjects at the site.
Signed: NAF (PI)
NTF-02-01: Height and weight units
Sites 02 and 08, 14-OCT-2025
Clinic scales at both sites read in pounds and wall measures in inches. Sites write what they read on the worksheet and
the coordinator converts at entry. Rounded to one decimal.
Signed: KLP (PI, 02), GLO (PI, 08)
NTF-03-02: PaCO2 entered from the wrong line of the analyzer printout
Site 03, Rochester, 06-MAY-2026
At the visit of 30-APR-2026 the monitor saw that site 03 had been entering pCO2(T), the value corrected to the patient's
temperature. The protocol asks for the value at 37 °C. The analyzer prints both. pH and HCO3- were taken from the 37
°C block and are not affected. All gases drawn at site 03 before 04-MAY-2026 (28 gases, 18 subjects) are to be
re-entered from the 37 °C line, with the worksheet corrected, dated and initialed. Reason for change in EDC:
"NTF-03-02: 37C value". Coordinators retrained 04-MAY-2026.
Update 08-MAY-2026: re-entry done 07-MAY-2026 by CMV. Closed, K. Myers.
Signed: JHN (PI)
NTF-07-01: Change of coordinator
Site 07, Dayton, 22-JUN-2026
Coordinator CWG left the practice on 19-JUN-2026. BTR took over the remaining data entry and queries after a
handover week. Site asked the sponsor by email on 19-JUN-2026 to close the EDC account of CWG. All Week 12 visits
at the site were complete by this date.
Signed: EJW (PI)
NTF-11-01: Change of principal investigator
Site 11, Boise, 01-JUL-2026
KJD retired from the practice on 30-JUN-2026. TAN is principal investigator from 01-JUL-2026. IRB approval
24-JUN-2026. Investigator agreement and financial disclosure signed 25-JUN-2026. TAN has taken over all investigator
duties for the study, including oversight of data for subjects who have finished.
Signed: TAN (PI)
```

## LRS-2041\_safety\_db\_SAE\_listing\_2026-08-07.xlsx

[Open the file](inputs/LRS-2041_safety_db_SAE_listing_2026-08-07.xlsx) · Excel workbook, 9 KB

**Sheet: SAE cases**

| Case no. | Follow-up no. | Subject | Event as reported | Preferred term | Onset | End | Seriousness criterion | Investigator causality | Sponsor causality | Outcome | Version received |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LRS-MDV-25-0119 | 0 | 11-003 | COPD flare - admitted | Chronic obstructive pulmonary disease | 23-OCT-2025 |   | Hospitalization | Not related | Not related | Not recovered | 23-OCT-2025 |
| LRS-MDV-25-0119 | 1 | 11-003 | COPD flare - admitted | Chronic obstructive pulmonary disease | 23-OCT-2025 | 27-OCT-2025 | Hospitalization | Not related | Not related | Recovered | 03-NOV-2025 |
| LRS-MDV-25-0120 | 0 | 09-003 | Hypercapnic respiratory failure | Hypercapnia | 29-OCT-2025 |   | Hospitalization | Possible | Possible | Not recovered | 30-OCT-2025 |
| LRS-MDV-25-0120 | 1 | 09-003 | Hypercapnic respiratory failure | Hypercapnia | 29-OCT-2025 | 01-NOV-2025 | Hospitalization | Possible | Possible | Recovered | 09-NOV-2025 |
| LRS-MDV-25-0121 | 0 | 08-002 | Facial pressure ulcer with cellulitis | Cellulitis | 03-NOV-2025 |   | Hospitalization | Probable | Probable | Not recovered | 04-NOV-2025 |
| LRS-MDV-25-0121 | 1 | 08-002 | Facial pressure ulcer with cellulitis | Cellulitis | 03-NOV-2025 | 04-NOV-2025 | Hospitalization | Probable | Probable | Recovered | 06-NOV-2025 |
| LRS-MDV-25-0124 | 0 | 02-005 | Aspiration pneumonia | Pneumonia aspiration | 20-NOV-2025 |   | Hospitalization | Possible | Possible | Not recovered | 20-NOV-2025 |
| LRS-MDV-25-0124 | 1 | 02-005 | Aspiration pneumonia | Pneumonia aspiration | 20-NOV-2025 | 29-NOV-2025 | Hospitalization | Possible | Possible | Recovered | 01-DEC-2025 |
| LRS-MDV-25-0127 | 0 | 10-004 | Emesis with aspiration | Pneumonia aspiration | 21-NOV-2025 |   | Hospitalization | Possible | Possible | Not recovered | 21-NOV-2025 |
| LRS-MDV-25-0127 | 1 | 10-004 | Emesis with aspiration | Pneumonia aspiration | 21-NOV-2025 | 25-NOV-2025 | Hospitalization | Possible | Possible | Recovered | 27-NOV-2025 |
| LRS-MDV-25-0129 | 0 | 06-004 | Pneumothorax, right | Pneumothorax | 23-NOV-2025 |   | Hospitalization; medically important | Possible | Possible | Not recovered | 23-NOV-2025 |
| LRS-MDV-25-0129 | 1 | 06-004 | Pneumothorax, right | Pneumothorax | 23-NOV-2025 | 24-NOV-2025 | Hospitalization; medically important | Possible | Possible | Recovered | 01-DEC-2025 |
| LRS-MDV-25-0132 | 0 | 12-002 | Chest pain | Chest pain | 22-NOV-2025 |   | Hospitalization | Not related | Not related | Not recovered | 23-NOV-2025 |
| LRS-MDV-25-0132 | 1 | 12-002 | Chest pain | Chest pain | 22-NOV-2025 | 03-DEC-2025 | Hospitalization | Not related | Not related | Recovered | 05-DEC-2025 |
| LRS-MDV-25-0134 | 0 | 03-004 | New onset AF | Atrial fibrillation | 12-DEC-2025 |   | Hospitalization | Not related | Not related | Not recovered | 13-DEC-2025 |
| LRS-MDV-25-0134 | 1 | 03-004 | New onset AF | Atrial fibrillation | 12-DEC-2025 | 20-DEC-2025 | Hospitalization | Not related | Not related | Recovered | 25-DEC-2025 |
| LRS-MDV-25-0136 | 0 | 01-003 | COPD flare - admitted | Chronic obstructive pulmonary disease | 13-DEC-2025 |   | Hospitalization | Possible | Possible | Not recovered | 14-DEC-2025 |
| LRS-MDV-25-0136 | 1 | 01-003 | COPD flare - admitted | Chronic obstructive pulmonary disease | 13-DEC-2025 | 14-DEC-2025 | Hospitalization | Possible | Possible | Recovered | 22-DEC-2025 |
| LRS-MDV-25-0137 | 0 | 07-002 | Hip fracture | Hip fracture | 17-DEC-2025 |   | Hospitalization | Not related | Not related | Not recovered | 18-DEC-2025 |
| LRS-MDV-25-0137 | 1 | 07-002 | Hip fracture | Hip fracture | 17-DEC-2025 | 25-DEC-2025 | Hospitalization | Not related | Not related | Recovered | 27-DEC-2025 |
| LRS-MDV-25-0138 | 0 | 04-003 | Acute respiratory failure | Acute respiratory failure | 19-DEC-2025 |   | Hospitalization | Possible | Unlikely | Not recovered | 19-DEC-2025 |
| LRS-MDV-25-0138 | 1 | 04-003 | Acute respiratory failure | Acute respiratory failure | 19-DEC-2025 | 21-DEC-2025 | Hospitalization | Possible | Unlikely | Recovered | 26-DEC-2025 |
| LRS-MDV-25-0139 | 0 | 05-003 | AECOPD | Chronic obstructive pulmonary disease | 22-DEC-2025 |   | Hospitalization | Not related | Not related | Not recovered | 23-DEC-2025 |
| LRS-MDV-25-0139 | 1 | 05-003 | AECOPD | Chronic obstructive pulmonary disease | 22-DEC-2025 | 03-JAN-2026 | Hospitalization | Not related | Not related | Recovered | 11-JAN-2026 |
| LRS-MDV-26-0142 | 0 | 01-009 | Pneumonia RLL | Pneumonia | 20-JAN-2026 |   | Hospitalization | Not related | Not related | Not recovered | 21-JAN-2026 |
| LRS-MDV-26-0142 | 1 | 01-009 | Pneumonia RLL | Pneumonia | 20-JAN-2026 | 25-JAN-2026 | Hospitalization | Not related | Not related | Recovered | 02-FEB-2026 |
| LRS-MDV-26-0145 | 0 | 06-012 | Pneumonia RLL | Pneumonia | 07-MAR-2026 |   | Hospitalization | Not related | Not related | Not recovered | 07-MAR-2026 |
| LRS-MDV-26-0145 | 1 | 06-012 | Pneumonia RLL | Pneumonia | 07-MAR-2026 | 30-MAR-2026 | Hospitalization | Not related | Not related | Recovered | 06-APR-2026 |
| LRS-MDV-26-0146 | 0 | 05-012 | Pneumonia | Pneumonia | 03-APR-2026 |   | Hospitalization | Not related | Not related | Not recovered | 04-APR-2026 |
| LRS-MDV-26-0146 | 1 | 05-012 | Pneumonia | Pneumonia | 03-APR-2026 | 10-APR-2026 | Hospitalization | Not related | Not related | Recovered | 17-APR-2026 |
| LRS-MDV-26-0147 | 0 | 09-015 | Aspiration pneumonia | Pneumonia aspiration | 14-APR-2026 |   | Hospitalization | Probable | Probable | Not recovered | 15-APR-2026 |
| LRS-MDV-26-0147 | 1 | 09-015 | Aspiration pneumonia | Pneumonia aspiration | 14-APR-2026 | 25-APR-2026 | Hospitalization | Probable | Probable | Recovered | 27-APR-2026 |
| LRS-MDV-26-0150 | 0 | 03-014 | Upper GI bleed | Gastrointestinal haemorrhage | 19-APR-2026 |   | Hospitalization | Not related | Not related | Not recovered | 19-APR-2026 |
| LRS-MDV-26-0150 | 1 | 03-014 | Upper GI bleed | Gastrointestinal haemorrhage | 19-APR-2026 | 29-APR-2026 | Hospitalization | Not related | Not related | Recovered | 05-MAY-2026 |
| LRS-MDV-26-0153 | 0 | 10-013 | New onset AF | Atrial fibrillation | 27-APR-2026 |   | Hospitalization | Not related | Not related | Not recovered | 28-APR-2026 |
| LRS-MDV-26-0153 | 1 | 10-013 | New onset AF | Atrial fibrillation | 27-APR-2026 | 08-MAY-2026 | Hospitalization | Not related | Not related | Recovered | 11-MAY-2026 |
| LRS-MDV-26-0156 | 0 | 01-018 | Exacerbation of COPD | Chronic obstructive pulmonary disease | 01-MAY-2026 |   | Hospitalization | Unlikely | Not related | Not recovered | 02-MAY-2026 |
| LRS-MDV-26-0156 | 1 | 01-018 | Exacerbation of COPD | Chronic obstructive pulmonary disease | 01-MAY-2026 | 07-MAY-2026 | Hospitalization | Unlikely | Not related | Recovered | 10-MAY-2026 |
| LRS-MDV-26-0159 | 0 | 11-013 | COPD flare - admitted | Chronic obstructive pulmonary disease | 04-MAY-2026 |   | Hospitalization | Not related | Not related | Not recovered | 05-MAY-2026 |
| LRS-MDV-26-0159 | 1 | 11-013 | COPD flare - admitted | Chronic obstructive pulmonary disease | 04-MAY-2026 | 08-MAY-2026 | Hospitalization | Not related | Not related | Recovered | 16-MAY-2026 |
| LRS-MDV-26-0162 | 0 | 04-016 | Exacerbation of COPD | Chronic obstructive pulmonary disease | 08-MAY-2026 |   | Hospitalization | Not related | Not related | Not recovered | 08-MAY-2026 |
| LRS-MDV-26-0162 | 1 | 04-016 | Exacerbation of COPD | Chronic obstructive pulmonary disease | 08-MAY-2026 | 11-MAY-2026 | Hospitalization | Not related | Not related | Recovered | 15-MAY-2026 |
| LRS-MDV-26-0164 | 0 | 06-013 | AECOPD | Chronic obstructive pulmonary disease | 08-MAY-2026 |   | Hospitalization | Possible | Possible | Not recovered | 09-MAY-2026 |
| LRS-MDV-26-0164 | 1 | 06-013 | AECOPD | Chronic obstructive pulmonary disease | 08-MAY-2026 | 15-MAY-2026 | Hospitalization | Possible | Possible | Recovered | 18-MAY-2026 |
| LRS-MDV-26-0166 | 0 | 02-015 | Hypercapnic respiratory failure | Hypercapnia | 11-MAY-2026 |   | Hospitalization | Unlikely | Unlikely | Not recovered | 12-MAY-2026 |
| LRS-MDV-26-0166 | 1 | 02-015 | Hypercapnic respiratory failure | Hypercapnia | 11-MAY-2026 | 19-MAY-2026 | Hospitalization | Possible | Possible | Recovered | 25-MAY-2026 |
| LRS-MDV-26-0168 | 0 | 08-014 | Pneumonia | Pneumonia | 26-MAY-2026 |   | Hospitalization | Unlikely | Unlikely | Not recovered | 27-MAY-2026 |
| LRS-MDV-26-0168 | 1 | 08-014 | Pneumonia | Pneumonia | 26-MAY-2026 | 06-JUN-2026 | Hospitalization | Unlikely | Unlikely | Recovered | 13-JUN-2026 |

**Sheet: About**

| Item | Detail |
|---|---|
| Source | Device Safety database, LRS-2041, all cases received through 07-AUG-2026 |
| Prepared by | Samir Wheeler, Device Safety |
| Versions | One row per version received. Follow-up 0 is the initial report; the highest number is current. |
| Causality | Investigator causality is keyed from the paper SAE report form signed at the site. Terms: Not related / Unlikely / Possible / Probable / Definite. |
| Cases | 24 |

## LRS-2041\_session\_log\_2026-08-07.csv

[Open the file](inputs/LRS-2041_session_log_2026-08-07.csv) · CSV table, 150 KB

| SESSION\_ID | USER\_ID | LOGIN\_UTC | LOGOUT\_UTC | SOURCE\_IP | SAVES |
|---|---|---|---|---|---|
| S40211 | u0202 | 2025-09-23T18:50:06Z | 2025-09-23T19:11:10Z | 198.51.100.37 | 8 |
| S40212 | u1202 | 2025-09-23T19:20:08Z | 2025-09-23T19:42:42Z | 198.51.100.230 | 9 |
| S40213 | u0902 | 2025-09-25T20:11:41Z | 2025-09-25T20:36:36Z | 198.51.100.177 | 9 |
| S40214 | u0402 | 2025-09-26T20:33:08Z | 2025-09-26T20:56:26Z | 198.51.100.71 | 7 |
| S40215 | u0703 | 2025-09-29T13:10:19Z | 2025-09-29T13:30:41Z | 198.51.100.138 | 7 |
| S40216 | u1102 | 2025-09-29T16:11:59Z | 2025-09-29T16:33:04Z | 198.51.100.211 | 7 |
| S40217 | u0602 | 2025-09-29T16:22:04Z | 2025-09-29T16:47:01Z | 198.51.100.113 | 9 |
| S40218 | u1002 | 2025-09-29T20:16:56Z | 2025-09-29T20:35:55Z | 198.51.100.196 | 7 |
| S40219 | u9012 | 2025-10-01T15:36:27Z | 2025-10-01T15:49:10Z | 192.0.2.40 | 0 |
| S40220 | u9006 | 2025-10-01T17:17:41Z | 2025-10-01T17:31:37Z | 192.0.2.40 | 0 |
| S40221 | u0302 | 2025-10-01T17:56:44Z | 2025-10-01T18:18:36Z | 198.51.100.52 | 9 |
| S40222 | u0502 | 2025-10-01T17:57:13Z | 2025-10-01T18:25:23Z | 198.51.100.90 | 7 |
| S40223 | u9008 | 2025-10-01T22:09:50Z | 2025-10-01T23:11:10Z | 192.0.2.40 | 0 |
| S40224 | u9006 | 2025-10-02T13:23:29Z | 2025-10-02T14:50:19Z | 192.0.2.40 | 0 |
| S40225 | u9008 | 2025-10-03T15:25:42Z | 2025-10-03T16:16:31Z | 192.0.2.40 | 0 |
| S40226 | u9006 | 2025-10-03T15:33:14Z | 2025-10-03T17:09:29Z | 192.0.2.40 | 0 |
| S40227 | u0802 | 2025-10-06T15:12:26Z | 2025-10-06T15:32:53Z | 198.51.100.150 | 9 |
| S40228 | u0702 | 2025-10-06T15:27:00Z | 2025-10-06T15:51:57Z | 198.51.100.138 | 8 |
| S40229 | u9010 | 2025-10-06T16:42:52Z | 2025-10-06T17:17:14Z | 192.0.2.40 | 0 |
| S40230 | u9006 | 2025-10-06T17:18:14Z | 2025-10-06T18:22:38Z | 192.0.2.40 | 0 |
| S40231 | u0902 | 2025-10-06T20:05:38Z | 2025-10-06T20:11:55Z | 198.51.100.177 | 1 |
| S40232 | u9010 | 2025-10-07T12:06:37Z | 2025-10-07T13:34:52Z | 192.0.2.40 | 0 |
| S40233 | u9013 | 2025-10-07T15:00:19Z | 2025-10-07T15:47:34Z | 192.0.2.40 | 0 |
| S40234 | u0202 | 2025-10-08T13:04:25Z | 2025-10-08T13:19:07Z | 198.51.100.37 | 9 |
| S40235 | u0403 | 2025-10-08T16:07:37Z | 2025-10-08T16:34:01Z | 198.51.100.71 | 8 |
| S40236 | u0502 | 2025-10-08T16:28:39Z | 2025-10-08T16:45:56Z | 198.51.100.90 | 8 |
| S40237 | u0102 | 2025-10-08T19:35:22Z | 2025-10-08T20:01:26Z | 198.51.100.14 | 9 |
| S40238 | u0402 | 2025-10-08T19:35:41Z | 2025-10-08T19:43:03Z | 198.51.100.71 | 1 |
| S40239 | u9006 | 2025-10-08T21:45:08Z | 2025-10-08T22:55:01Z | 192.0.2.40 | 0 |
| S40240 | u1202 | 2025-10-09T17:08:31Z | 2025-10-09T17:28:39Z | 198.51.100.230 | 8 |
| S40241 | u9005 | 2025-10-09T18:53:11Z | 2025-10-09T19:58:42Z | 192.0.2.40 | 0 |
| S40242 | u0902 | 2025-10-09T23:17:24Z | 2025-10-09T23:36:49Z | 198.51.100.177 | 7 |
| S40243 | u9008 | 2025-10-10T12:27:37Z | 2025-10-10T13:19:20Z | 192.0.2.40 | 0 |
| S40244 | u0602 | 2025-10-10T16:58:24Z | 2025-10-10T17:18:30Z | 198.51.100.113 | 9 |
| S40245 | u9006 | 2025-10-10T18:24:38Z | 2025-10-10T19:07:03Z | 192.0.2.40 | 0 |
| S40246 | u9005 | 2025-10-10T18:32:42Z | 2025-10-10T19:37:32Z | 192.0.2.40 | 0 |
| S40247 | u9010 | 2025-10-10T22:00:35Z | 2025-10-10T22:33:54Z | 192.0.2.40 | 0 |
| S40248 | u1102 | 2025-10-10T22:41:28Z | 2025-10-10T23:07:04Z | 198.51.100.211 | 9 |
| S40249 | u9006 | 2025-10-13T12:05:08Z | 2025-10-13T13:02:41Z | 192.0.2.40 | 0 |
| S40250 | u9012 | 2025-10-13T12:37:55Z | 2025-10-13T14:12:16Z | 192.0.2.40 | 0 |
| S40251 | u0102 | 2025-10-13T12:41:09Z | 2025-10-13T13:04:26Z | 198.51.100.14 | 7 |
| S40252 | u0502 | 2025-10-13T18:02:24Z | 2025-10-13T18:06:53Z | 198.51.100.90 | 1 |
| S40253 | u9010 | 2025-10-14T15:34:30Z | 2025-10-14T16:39:20Z | 192.0.2.40 | 0 |
| S40254 | u9008 | 2025-10-14T16:23:55Z | 2025-10-14T17:54:07Z | 192.0.2.40 | 0 |
| S40255 | u9005 | 2025-10-14T16:24:01Z | 2025-10-14T16:56:21Z | 192.0.2.40 | 0 |
| S40256 | u9006 | 2025-10-14T19:26:35Z | 2025-10-14T20:58:38Z | 192.0.2.40 | 0 |
| S40257 | u1102 | 2025-10-14T21:57:36Z | 2025-10-14T22:09:11Z | 198.51.100.211 | 1 |
| S40258 | u1002 | 2025-10-15T16:36:34Z | 2025-10-15T17:01:31Z | 198.51.100.196 | 9 |
| S40259 | u9005 | 2025-10-15T16:37:04Z | 2025-10-15T17:18:56Z | 192.0.2.40 | 0 |
| S40260 | u9006 | 2025-10-15T17:15:42Z | 2025-10-15T18:24:22Z | 192.0.2.40 | 0 |
| S40261 | u9004 | 2025-10-15T19:25:18Z | 2025-10-15T20:22:17Z | 192.0.2.40 | 0 |
| S40262 | u9005 | 2025-10-16T16:56:53Z | 2025-10-16T17:25:55Z | 192.0.2.40 | 0 |
| S40263 | u9008 | 2025-10-16T18:12:24Z | 2025-10-16T18:24:33Z | 192.0.2.40 | 0 |
| S40264 | u9010 | 2025-10-16T20:34:10Z | 2025-10-16T21:43:46Z | 192.0.2.40 | 0 |
| S40265 | u0303 | 2025-10-17T12:55:50Z | 2025-10-17T13:22:43Z | 198.51.100.52 | 9 |
| S40266 | u9005 | 2025-10-17T17:41:04Z | 2025-10-17T19:10:35Z | 192.0.2.40 | 0 |
| S40267 | u9008 | 2025-10-20T13:05:01Z | 2025-10-20T14:00:02Z | 192.0.2.40 | 0 |
| S40268 | u0202 | 2025-10-20T14:17:27Z | 2025-10-20T14:26:45Z | 198.51.100.37 | 1 |
| S40269 | u9012 | 2025-10-20T14:59:36Z | 2025-10-20T15:10:33Z | 192.0.2.40 | 4 |

… (2,100 more rows in the original file)

## LRS-2041\_signature\_status\_2026-08-07.csv

[Open the file](inputs/LRS-2041_signature_status_2026-08-07.csv) · CSV table, 10 KB

| SITE | SUBJID | CASEBOOK\_STATUS | LAST\_SIGNED\_UTC | SIGNED\_BY | SIGNATURE\_COUNT |
|---|---|---|---|---|---|
| 01 | 01-001 | Signed | 2026-06-23T18:59:14Z | u0101 | 1 |
| 01 | 01-002 | Signed | 2026-06-23T18:59:44Z | u0101 | 1 |
| 01 | 01-003 | Signed | 2026-06-23T19:00:19Z | u0101 | 1 |
| 01 | 01-004 | Signed | 2026-06-23T19:00:27Z | u0101 | 1 |
| 01 | 01-005 | Signed | 2026-06-23T19:01:02Z | u0101 | 1 |
| 01 | 01-006 | Signed | 2026-06-23T19:01:42Z | u0101 | 1 |
| 01 | 01-007 | Signed | 2026-07-29T14:30:31Z | u0101 | 2 |
| 01 | 01-008 | Signed | 2026-06-23T19:02:48Z | u0101 | 1 |
| 01 | 01-009 | Signed | 2026-06-23T19:03:09Z | u0101 | 1 |
| 01 | 01-010 | Signed | 2026-06-23T19:03:45Z | u0101 | 1 |
| 01 | 01-011 | Signed | 2026-06-23T19:04:00Z | u0101 | 1 |
| 01 | 01-012 | Signed | 2026-06-23T19:04:37Z | u0101 | 1 |
| 01 | 01-013 | Signed | 2026-06-23T19:05:09Z | u0101 | 1 |
| 01 | 01-014 | Signed | 2026-06-23T19:05:31Z | u0101 | 1 |
| 01 | 01-015 | Signed | 2026-06-23T19:05:59Z | u0101 | 1 |
| 01 | 01-016 | Signed | 2026-06-23T19:06:39Z | u0101 | 1 |
| 01 | 01-017 | Signed | 2026-06-23T19:07:00Z | u0101 | 1 |
| 01 | 01-018 | Signed | 2026-07-09T17:52:52Z | u0101 | 1 |
| 01 | 01-019 | Signed | 2026-07-09T17:53:04Z | u0101 | 1 |
| 01 | 01-020 | Signed | 2026-07-09T17:53:12Z | u0101 | 1 |
| 01 | 01-021 | Signed | 2026-07-30T19:30:06Z | u0101 | 1 |
| 01 | 01-022 | Not signed |   |   | 0 |
| 02 | 02-001 | Signed | 2026-06-22T17:03:37Z | u0201 | 1 |
| 02 | 02-002 | Signed | 2026-06-22T17:04:07Z | u0201 | 1 |
| 02 | 02-003 | Signed | 2026-06-22T17:04:25Z | u0201 | 1 |
| 02 | 02-004 | Signed | 2026-07-30T18:52:37Z | u0201 | 2 |
| 02 | 02-005 | Signed | 2026-06-22T17:05:03Z | u0201 | 1 |
| 02 | 02-006 | Signed | 2026-06-22T17:05:23Z | u0201 | 1 |
| 02 | 02-007 | Signed | 2026-06-22T17:05:35Z | u0201 | 1 |
| 02 | 02-008 | Signed | 2026-06-22T17:05:56Z | u0201 | 1 |
| 02 | 02-009 | Signed | 2026-06-22T17:06:09Z | u0201 | 1 |
| 02 | 02-010 | Signed | 2026-06-22T17:06:21Z | u0201 | 1 |
| 02 | 02-011 | Signed | 2026-06-22T17:06:31Z | u0201 | 1 |
| 02 | 02-012 | Signed | 2026-06-22T17:06:58Z | u0201 | 1 |
| 02 | 02-013 | Signed | 2026-06-22T17:07:26Z | u0201 | 1 |
| 02 | 02-014 | Signed | 2026-06-22T17:08:04Z | u0201 | 1 |
| 02 | 02-015 | Signed | 2026-06-22T17:08:34Z | u0201 | 1 |
| 02 | 02-016 | Signed | 2026-06-22T17:09:05Z | u0201 | 1 |
| 02 | 02-017 | Signed | 2026-07-31T15:50:45Z | u0201 | 1 |
| 02 | 02-018 | Signed | 2026-07-31T15:51:00Z | u0201 | 1 |
| 02 | 02-019 | Signed | 2026-07-31T15:51:23Z | u0201 | 1 |
| 03 | 03-001 | Signed | 2026-06-23T18:18:23Z | u0301 | 1 |
| 03 | 03-002 | Signed | 2026-06-23T18:18:40Z | u0301 | 1 |
| 03 | 03-003 | Signed | 2026-06-23T18:19:15Z | u0301 | 1 |
| 03 | 03-004 | Signed | 2026-06-23T18:19:40Z | u0301 | 1 |
| 03 | 03-005 | Signed | 2026-06-23T18:19:48Z | u0301 | 1 |
| 03 | 03-006 | Signed | 2026-06-23T18:20:02Z | u0301 | 1 |
| 03 | 03-007 | Signed | 2026-06-23T18:20:18Z | u0301 | 1 |
| 03 | 03-008 | Signed | 2026-06-23T18:20:33Z | u0301 | 1 |
| 03 | 03-009 | Signed | 2026-06-23T18:20:41Z | u0301 | 1 |
| 03 | 03-010 | Signed | 2026-06-23T18:20:51Z | u0301 | 1 |
| 03 | 03-011 | Signed | 2026-06-23T18:21:02Z | u0301 | 1 |
| 03 | 03-012 | Signed | 2026-06-23T18:21:15Z | u0301 | 1 |
| 03 | 03-013 | Signed | 2026-06-23T18:21:55Z | u0301 | 1 |
| 03 | 03-014 | Signed | 2026-06-23T18:22:20Z | u0301 | 1 |
| 03 | 03-015 | Signed | 2026-06-23T18:22:38Z | u0301 | 1 |
| 03 | 03-016 | Signed | 2026-07-31T19:26:16Z | u0301 | 1 |
| 03 | 03-017 | Signed | 2026-07-09T15:56:11Z | u0301 | 1 |
| 03 | 03-018 | Signed | 2026-07-31T19:26:54Z | u0301 | 1 |

… (155 more rows in the original file)

## SOP-CDM-014\_v6\_Prelock\_QC\_Audit.docx

[Open the file](inputs/SOP-CDM-014_v6_Prelock_QC_Audit.docx) · Word document, 40 KB

| **Document**     | **Owner**                         | **Approved** | **Replaces**      |
|------------------|-----------------------------------|--------------|-------------------|
| SOP-CDM-014 v6.0 | V. King, Clinical Data Management | 20-FEB-2026  | v5.1, 11-JUN-2024 |

#### 1. Purpose and scope

This SOP describes the quality control (QC) audit carried out on a clinical study database before lock. It applies to all pivotal and post-approval studies run in the company EDC system. The audit has two parts: a comparison of the database with source for a sample of subjects, and a review of how the system was used across the whole study.

#### 2. Definitions

| **Term**       | **Meaning**                                                                                                                                           |
|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| Source         | The original record, or a certified copy, on which an observation was first recorded.                                                                 |
| Field          | One data item on one form for one visit or log line, for one subject.                                                                                 |
| Critical field | A field that feeds a primary or key safety endpoint, consent, or subject disposition. Listed in the study QC plan.                                    |
| Error          | A field in the database extract that does not agree with source and is not explained by a convention in the QC plan or by a documented clarification. |
| Missing record | A log line (adverse event or medication) supported by source and absent from the database.                                                            |
| Error rate     | Errors divided by fields compared, given as a percentage to two decimals.                                                                             |

#### 3. Responsibilities

The QC auditor is a data manager who has not entered, coded, cleaned or programmed data for the study. The auditor has read-only access and changes nothing in the database. The study lead data manager answers questions of fact. The Associate Director, Clinical Data Management, accepts the report and signs the lock authorization.

#### 4. Database-to-source comparison

4.1 Sample size is the square root of the number of subjects enrolled, rounded up, plus one. Subjects are drawn at random from the enrollment list.

4.2 Every field expected for a sampled subject is compared, including fields that are correctly blank (for example, the stop date of a continuing medicine). Derived, coded and key fields marked E in the QC plan are left out of both errors and fields compared. Forms not expected because the subject stopped early are left out.

4.3 Each field in disagreement counts as one error whatever the cause. Where several errors share one cause, count each of them and describe the cause once.

4.4 A missing record counts as one critical error if the form carries any critical field, and otherwise as one non-critical error. Fields of the missing record are not added to fields compared.

4.5 Report critical and non-critical error rates separately. Errors are counted as found in the extract under audit; later correction does not change the rate.

#### 5. Acceptance limits

| **Class**           | **Limit**                           |
|---------------------|-------------------------------------|
| Critical fields     | not more than 0.10% (10 per 10,000) |
| Non-critical fields | not more than 0.50% (50 per 10,000) |

If either limit is exceeded, the sample is extended by an equal number of newly drawn subjects and the rates are recalculated.

#### 6. System review

The system review covers every site and subject and uses exports taken at the same data cut as the extract. It looks at:

6.1 User access: accounts and roles against delegation and training records. Site accounts are opened after EDC training is complete and deactivated within 5 business days of the end of delegation.

6.2 Audit trail: who changed what, when and why, with attention to critical fields.

6.3 Investigator signatures on casebooks.

6.4 Serious adverse events (SAEs): clinical database against the Device Safety database, event by event.

#### 7. Conditions for lock

The database can be locked when both error rates are within limits, SAE reconciliation is complete with every difference resolved or explained, every casebook carries a valid investigator signature, and open findings from the system review have been closed or accepted in writing by the Associate Director.

#### 8. Records

The audit report and workbook are filed in the eTMF, section 10.03. The report states the result against each condition in section 7.

#### 9. Related documents

- SOP-CDM-009, EDC User Administration

- SOP-CDM-017, Database Lock and Unlock

- SOP-DS-003, Device Safety Reporting and Reconciliation

- SOP-QA-006, Suspected Noncompliance and Data Integrity Concerns (owner: C. Simpson, Clinical Quality Assurance)

- SOP-BIO-011, Release of Treatment Assignments
