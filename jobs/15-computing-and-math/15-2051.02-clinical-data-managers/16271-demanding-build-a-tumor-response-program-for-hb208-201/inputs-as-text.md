# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-08-10\_Davis\_central\_read\_numbers.eml

[Open the file](inputs/2026-08-10_Davis_central_read_numbers.eml) · email, 2 KB

```
From: Charlotte Davis <cdavis@hollanderbio.com>
To: Andrew Harvey <aharvey@brushcreekimaging.com>
Cc: Peter Mensah <pmensah@hollanderbio.com>
Date: Mon, 10 Aug 2026 16:42:18 -0500
Subject: HB208-201: central read numbers for the August 25 committee

Hi Andrew,

Following up on our call. The Safety and Efficacy Review Committee meets Tuesday, August 25, and Stage 1 is the main item. I have to send my slides to the committee secretary by end of day Thursday, August 20.

What I need from Brush Creek is the central number for Stage 1 as of the July 31 cutoff, and the list of participants behind it. The sites have reported 15 responders so far, which would put us comfortably past 5, and our CEO has heard that figure. I'd like to be able to say central review agrees. If it doesn't, I need to be able to explain it participant by participant, because Dr. Butler (Nicholas, our committee chair) will ask.

Peter also asked for the iRECIST results from the same program. Several participants were treated past progression and he wants to see how they did. He mentioned that iRECIST may be the fairer way to look at this drug, so if it changes the picture please say so.

I'm not a programmer, so a short memo I can read on the train is perfect. Peter will want the workbook.

Thanks so much,
Charlotte

Charlotte Davis
Clinical Lead, HB208-201
Hollander Biosciences, Inc.
```

## BC-DD-0147\_Data\_Dictionary.xlsx

[Open the file](inputs/BC-DD-0147_Data_Dictionary.xlsx) · Excel workbook, 10 KB

**Sheet: About**

| Item | Detail |
|---|---|
| Document | BC-DD-0147, data dictionary for HB208-201 central read exports |
| Version | 2.3, 07 August 2026 |
| Data cut in this folder | Cutoff 31 July 2026; exported 07 August 2026 |
| Dates | ISO 8601 (YYYY-MM-DD). A partial date is given as YYYY-MM |
| Blank | An empty field means no value was entered |

**Sheet: Exports**

| File | Field | Type | Description | Values |
|---|---|---|---|---|
| subjects.csv | SUBJID | Text | Participant number, site-sequence |   |
| subjects.csv | SITE | Text | Site number |   |
| subjects.csv | SEX | Text |   | M, F |
| subjects.csv | AGE | Number | Age at enrollment, years |   |
| subjects.csv | ENROLL\_DATE | Date | Enrollment |   |
| subjects.csv | C1D1\_DATE | Date | First dose of HB-208; blank if never dosed |   |
| subjects.csv | TRT\_STATUS | Text | Treatment status at cutoff | ONGOING, DISCONTINUED, NOT TREATED |
| subjects.csv | LAST\_DOSE\_DATE | Date | End-of-treatment date |   |
| subjects.csv | DISC\_REASON | Text | Main reason for discontinuation |   |
| subjects.csv | DEATH\_DATE | Date | Death |   |
| scans.csv | SUBJID | Text | Participant number, site-sequence |   |
| scans.csv | VISIT | Text | Visit label; links to scans.csv | SCR, SCR-R, W06, W12, W18, W24, W33, W42 ..., UNS1, UNS2 ... |
| scans.csv | MODALITY | Text |   | CT, MRI |
| scans.csv | REGION | Text | Region covered |   |
| scans.csv | SCAN\_DATE | Date | Acquisition date. One visit can have more than one |   |
| scans.csv | QUALITY | Text | Charter Section 3 |   |
| target\_lesions.csv | SUBJID | Text | Participant number, site-sequence |   |
| target\_lesions.csv | VISIT | Text | Visit label; links to scans.csv | SCR, SCR-R, W06, W12, W18, W24, W33, W42 ..., UNS1, UNS2 ... |
| target\_lesions.csv | LESION\_ID | Text | T01-T05; a letter is added for fragments |   |
| target\_lesions.csv | LOC\_CODE | Text | Location code |   |
| target\_lesions.csv | LOCATION | Text | Location in words |   |
| target\_lesions.csv | DIAM\_TYPE | Text |   | LD, SAX |
| target\_lesions.csv | STATUS | Text | Charter Section 6.1 | MEASURED, TSTM, ABSENT, MERGED, NE |
| target\_lesions.csv | DIAM\_MM | Number | Diameter, mm |   |
| target\_lesions.csv | READER\_COMMENT | Text | Free text |   |
| target\_lesions.csv | READER | Text | Reader who signed the read |   |
| target\_lesions.csv | READ\_VERSION | Number | 1 for the first read; goes up by 1 with each re-read |   |
| target\_lesions.csv | READ\_STATUS | Text |   | LOCKED, SUPERSEDED |
| target\_lesions.csv | READ\_DATE | Date | Date signed |   |
| nontarget\_lesions.csv | SUBJID | Text | Participant number, site-sequence |   |
| nontarget\_lesions.csv | VISIT | Text | Visit label; links to scans.csv | SCR, SCR-R, W06, W12, W18, W24, W33, W42 ..., UNS1, UNS2 ... |
| nontarget\_lesions.csv | LESION\_ID | Text | N01-N10 |   |
| nontarget\_lesions.csv | LOC\_CODE | Text | Location code; lymph nodes start with LN- |   |
| nontarget\_lesions.csv | LOCATION | Text |   |   |
| nontarget\_lesions.csv | STATUS | Text | Charter Section 6.2 | PRESENT, ABSENT, UNEQUIVOCAL PROGRESSION, NE |
| nontarget\_lesions.csv | SHORT\_AXIS\_MM | Number | Lymph nodes only |   |
| nontarget\_lesions.csv | CHANGE\_FROM\_PRIOR | Text | Blank at baseline and when NE | INCREASED, NO CHANGE, DECREASED |
| nontarget\_lesions.csv | READER | Text | Reader who signed the read |   |
| nontarget\_lesions.csv | READ\_VERSION | Number | 1 for the first read; goes up by 1 with each re-read |   |
| nontarget\_lesions.csv | READ\_STATUS | Text |   | LOCKED, SUPERSEDED |
| nontarget\_lesions.csv | READ\_DATE | Date | Date signed |   |
| new\_lesions.csv | SUBJID | Text | Participant number, site-sequence |   |
| new\_lesions.csv | VISIT | Text | Visit label; links to scans.csv | SCR, SCR-R, W06, W12, W18, W24, W33, W42 ..., UNS1, UNS2 ... |
| new\_lesions.csv | LESION\_ID | Text | NL1, NL2 ... |   |
| new\_lesions.csv | LOC\_CODE | Text | Location code |   |
| new\_lesions.csv | LOCATION | Text |   |   |
| new\_lesions.csv | STATUS | Text | Charter Section 6.3 | EQUIVOCAL, UNEQUIVOCAL, RESOLVED |
| new\_lesions.csv | NL\_TYPE | Text |   | TARGET, NON-TARGET |
| new\_lesions.csv | DIAM\_MM | Number | TARGET new lesions only |   |
| new\_lesions.csv | CHANGE\_FROM\_PRIOR | Text |   | NEW, INCREASED, NO CHANGE, DECREASED, ABSENT |
| new\_lesions.csv | READER\_COMMENT | Text |   |   |
| new\_lesions.csv | READER | Text | Reader who signed the read |   |
| new\_lesions.csv | READ\_VERSION | Number | 1 for the first read; goes up by 1 with each re-read |   |
| new\_lesions.csv | READ\_STATUS | Text |   | LOCKED, SUPERSEDED |
| new\_lesions.csv | READ\_DATE | Date | Date signed |   |
| other\_therapy.csv | SUBJID | Text | Participant number, site-sequence |   |
| other\_therapy.csv | THERAPY\_TYPE | Text | From the site EDC | SYSTEMIC, RADIATION |
| other\_therapy.csv | DESCRIPTION | Text |   |   |
| other\_therapy.csv | LOC\_CODE | Text | Site treated (RADIATION); same codes as the lesion files |   |

… (6 more rows in the original file)

**Sheet: Output layout**

| Sheet | Column | Description |
|---|---|---|
| TIMEPOINT | SUBJID | One row per participant per post-baseline time point, in date order |
| TIMEPOINT | VISIT |   |
| TIMEPOINT | FIRST\_SCAN\_DATE | Earliest scan of the time point |
| TIMEPOINT | LAST\_SCAN\_DATE | Latest scan of the time point |
| TIMEPOINT | SUM\_MM | Sum of target lesion diameters; blank if not calculable |
| TIMEPOINT | PCT\_FROM\_BASELINE | Percent change, 1 decimal |
| TIMEPOINT | PCT\_FROM\_NADIR | Percent change, 1 decimal |
| TIMEPOINT | TL\_RESP | Target lesion response |
| TIMEPOINT | NTL\_RESP | Non-target lesion response; NA if none at baseline |
| TIMEPOINT | NEW\_LESION | Y, N or EQUIVOCAL |
| TIMEPOINT | RECIST\_RESP | CR, PR, SD, NON-CR/NON-PD, PD, NE |
| TIMEPOINT | IRECIST\_RESP | iCR, iPR, iSD, NON-iCR/NON-iUPD, iUPD, iCPD, NE |
| TIMEPOINT | NOTE | Anything the reviewer should know about the row |
| SUBJECT | SUBJID | One row per treated participant |
| SUBJECT | C1D1\_DATE |   |
| SUBJECT | EVALUABLE | Y or N, response-evaluable set |
| SUBJECT | EVAL\_ORDER | Position in the response-evaluable set; blank if N |
| SUBJECT | BOR | Best overall response, RECIST 1.1 |
| SUBJECT | RESPONSE\_DATE | RECIST 1.1 date of response |
| SUBJECT | PD\_DATE | RECIST 1.1 date of progression |
| SUBJECT | IBOR | Best overall response, iRECIST |
| SUBJECT | IRESPONSE\_DATE | iRECIST date of response |
| SUBJECT | IPD\_DATE | iRECIST date of progression |
| SUBJECT | IPD\_STATUS | CONFIRMED or UNCONFIRMED; blank if no iRECIST progression |
| SUBJECT | NOTE |   |
| STAGE1 | (free layout) | Protocol Section 3.2 count and the participants behind it |
| ISSUES | (free layout) | Anything in the data that needs a person to look at it |

## BC-IC-0147\_Imaging\_Charter\_v2.1.docx

[Open the file](inputs/BC-IC-0147_Imaging_Charter_v2.1.docx) · Word document, 41 KB

**Independent Imaging Review Charter**

Protocol HB208-201 (Hollander Biosciences, Inc.)

| **Item**                  | **Detail**                          |
|---------------------------|-------------------------------------|
| Charter number            | BC-IC-0147, Version 2.1             |
| Effective                 | 02 December 2025                    |
| Medical Director, Imaging | Thuy Bergstrom, MD                  |
| Readers                   | Thuy Bergstrom, MD; Otis Murray, MD |
| Study coordinator         | Ethan Tucker                        |
| Quality                   | Wayne Bennett                       |
| Operations                | Andrew Harvey                       |

##### Revision history

| **Version** | **Date**    | **Change**                                                                                                                                |
|-------------|-------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| 1.0         | 30 Jul 2025 | First issue                                                                                                                               |
| 2.0         | 21 Nov 2025 | Aligned to Protocol Version 3.0. New-lesion form extended for iRECIST. Reads already locked were brought onto the new form by 28 Nov 2025 |
| 2.1         | 02 Dec 2025 | Section 8 (dates) clarified; Section 7.4 added                                                                                            |

#### 1. Purpose and scope

This charter describes how Brush Creek Imaging Core (BCIC) receives, reads and reports tumor imaging for HB208-201. Central review supplies the primary endpoint, so the central result stands whatever the investigator recorded. There is one reader per participant, and that reader reads every time point for the participant.

Response is assessed per RECIST 1.1 (Eisenhauer et al., Eur J Cancer 2009;45:228-247) and iRECIST (Seymour et al., Lancet Oncol 2017;18:e143-e152). The published criteria apply except where this charter or the protocol sets a study-specific rule. They are not reproduced here. Where this charter and the protocol differ, the protocol governs.

#### 2. Roles

| **Role**                  | **Responsibility**                                                                                                          |
|---------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| Reader                    | Selects baseline lesions; measures and describes lesions at each time point. Does not assign time-point or overall response |
| Study coordinator         | Image receipt and tracking; opens re-read requests                                                                          |
| Data manager / programmer | Derives time-point responses, best overall response and dates from locked reads, by program                                 |
| Quality                   | Reviews the program and its test evidence before results leave the building                                                 |
| Medical Director          | Decides imaging questions the charter does not settle; reviews listings before release                                      |

#### 3. Image receipt and quality

Sites upload de-identified DICOM within 5 business days of the scan. The coordinator checks identity, completeness, slice thickness (5 mm or less) and contrast phase. Scans graded ADEQUATE go to read. A scan may be adequate overall while one lesion on it cannot be evaluated; the reader records that at lesion level.

| **Grade**  | **Meaning**                    | **Action**        |
|------------|--------------------------------|-------------------|
| ADEQUATE   | Meets acquisition requirements | Read              |
| LIMITED    | Usable with stated limits      | Read with comment |
| INADEQUATE | Not usable                     | Request repeat    |

Scans for one visit may be done on different days, usually chest first and abdomen/pelvis a few days later. They are read together as one time point.

#### 4. Blinding

Readers are blinded to investigator assessment, clinical status, reason for discontinuation, and all other treatment, including local therapy to a lesion. They see scan dates and prior central reads only. Readers therefore go on measuring lesions without knowing that anything was done to them.

#### 5. Baseline read

- Baseline is the last complete set of scans obtained on or before C1D1 and within 28 days of it. Where screening imaging was repeated, both sets are read and both remain in the export.

- Up to 5 target lesions, no more than 2 per organ. Non-nodal lesions are measured by longest diameter (LD) and lymph nodes by short axis (SAX).

- Up to 10 non-target lesions. Where a non-target lesion is a lymph node, its short axis is recorded.

- A participant in whom the reader finds no measurable disease is still read, using non-target lesions only. This can happen although the site enrolled the participant with measurable disease.

- All diameters are recorded in millimeters.

#### 6. Follow-up reads

##### 6.1 Target lesions

Every baseline target lesion is reported at each later time point with one status:

| **Status** | **Use**                                                                                                                   | **Diameter field** |
|------------|---------------------------------------------------------------------------------------------------------------------------|--------------------|
| MEASURED   | A diameter was obtained, whatever its size                                                                                | Filled             |
| TSTM       | Lesion is present but too small to measure reliably                                                                       | Blank              |
| ABSENT     | Lesion is no longer seen                                                                                                  | Blank              |
| MERGED     | Lesion has become confluent with another target lesion. The surviving lesion carries the measurement of the combined mass | Blank              |
| NE         | Lesion cannot be evaluated (not covered, motion, artifact)                                                                | Blank              |

If a lesion splits, each fragment is reported on its own row with a letter after the original number (T02a, T02b).

##### 6.2 Non-target lesions

Each is reported as PRESENT, ABSENT, UNEQUIVOCAL PROGRESSION or NE, with the change from the prior time point (INCREASED, NO CHANGE, DECREASED). Unequivocal progression is a judgment about the overall non-target burden, made by the reader. It is not withdrawn at later time points unless the disease regresses. INCREASED alone is a description, not a call of progression.

##### 6.3 New lesions

A new lesion gets the next NL number and keeps it for the rest of the study. The form records:

- Status: EQUIVOCAL, UNEQUIVOCAL or RESOLVED. A lesion entered as EQUIVOCAL is looked at again at the next time point and its status updated there.

- Type for iRECIST: TARGET (meets measurable size; up to 5, no more than 2 per organ) or NON-TARGET. Diameters are recorded for TARGET new lesions. New-lesion diameters are kept separate from the baseline target lesions.

- Change from the prior time point, as the reader sees it.

#### 7. Study-specific response rules

##### 7.1 Reporting after progression

RECIST 1.1 time-point responses are reported up to and including first PD and left blank after that. iRECIST time-point responses continue through iCPD, if reached, and are left blank after that.

##### 7.2 Participants without measurable disease

Time-point response is CR, NON-CR/NON-PD, PD or NE, with the equivalent iRECIST terms. These participants are derived and listed like all others. Their place in the analysis sets is set by the protocol.

##### 7.3 Confirmation and minimum duration

See Protocol Sections 10.4 and 10.5.

##### 7.4 Local therapy to a target lesion

A target lesion that receives local therapy after baseline (radiation, ablation, embolization or resection) is not evaluable from the first time point after the therapy starts, and for the rest of the study. The reader's measurements stay in the export. Local therapy to any other site has no effect on the response derivation.

#### 8. Dates

- If the scans of a time point fall on different days, progression (PD, iUPD, iCPD) is dated to the earliest scan of the time point.

- Every other response is dated to the latest scan of the time point.

- Intervals for confirmation and for minimum duration are calculated from these dates.

#### 9. Locked reads and corrections

A read is locked when the reader signs it. After that only the reader may change it, through a re-read. A re-read adds a new version and marks the earlier one SUPERSEDED; both stay in the export. Re-read requests go to Ethan Tucker and are normally returned in 3 business days.

#### 10. Data transfer

The read system exports flat CSV files at each data cut. File and field descriptions are in the data dictionary (BC-DD-0147). Cuts are planned monthly while Stage 1 is open and quarterly after that. File names and columns do not change between cuts.

#### 11. Derivation program

- Python 3.10 or later, with pandas and openpyxl only.

- One command-line program that takes the input folder and the output file as arguments and needs no editing between cuts.

- Output follows the layout in the data dictionary.

- Test evidence is kept with the program. Quality (Wayne Bennett) reviews both before first use.

#### 12. Approval

| **Name**           | **Role**                  | **Signed**  |
|--------------------|---------------------------|-------------|
| Thuy Bergstrom, MD | Medical Director, Imaging | 02 Dec 2025 |
| Wayne Bennett      | Quality                   | 02 Dec 2025 |
| Charlotte Davis    | Sponsor clinical lead     | 03 Dec 2025 |

## HB208-201\_Protocol\_v3.0\_selected\_sections.pdf

[Open the file](inputs/HB208-201_Protocol_v3.0_selected_sections.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
Protocol HB208-201, Amendment 2 (Version 3.0), 14 November 2025 - selected sections
Page 1
Hollander Biosciences, Inc.
CONFIDENTIAL
Protocol HB208-201
A Phase 2, Open-Label, Single-Arm, Two-Stage Study of HB-208, an Anti-PD-1/LAG-3 Bispecific
Antibody, in Participants with Unresectable or Metastatic Urothelial Carcinoma after
Platinum-Based Chemotherapy
Sponsor
Hollander Biosciences, Inc.
Version
3.0 (Amendment 2), 14 November 2025
Sponsor clinical lead
Charlotte Davis
Sponsor statistician
Peter Mensah
Imaging core laboratory
Brush Creek Imaging Core, LLC, Kansas City, MO
Sections supplied
3.1-3.3, 6.4-6.6, 8.2, 8.6, 10.1-10.5 (released to the imaging core lab with Sponsor
approval)
Summary of changes, Version 2.0 to Version 3.0
Section
Change
Reason
6.5
Re-consent form for treatment beyond progression updated
Ethics committee request
8.2
Week 51 and later imaging moved to every 9 weeks (was every 12)
Regulatory feedback
10.5
Minimum interval for confirming iRECIST progression stated (28
days)
Clarification
3 Study design
3.1 Overview
This is a two-stage, single-arm study at five sites. Participants receive HB-208 600 mg IV every 3 weeks
until progression, unacceptable toxicity, withdrawal of consent, or 24 months. Up to 62 response-evaluable
participants will be enrolled.
3.2 Two-stage decision
Stage 1 comprises the first 24 response-evaluable participants (Section 10.2), taken in order of Cycle 1 Day
1 (C1D1) date. If 5 or more of the 24 have a confirmed objective response, the study continues to full
enrollment. If 4 or fewer do, the Safety and Efficacy Review Committee will be asked to recommend
stopping for futility. Enrollment is not paused while Stage 1 participants are being followed, so participants
beyond the 24th will have been treated by the time the Committee meets.
The Stage 1 decision is made once. The Committee meets when the 24th response-evaluable participant has
had at least two post-baseline imaging visits or has discontinued, and may set a later date for the decision
itself.

--- page 2 of 3 ---
Protocol HB208-201, Amendment 2 (Version 3.0), 14 November 2025 - selected sections
Page 2
Hollander Biosciences, Inc.
CONFIDENTIAL
3.3 Objectives and endpoints
Objective
Endpoint
Primary
Antitumor activity
Objective response rate (ORR): confirmed CR or PR per RECIST
1.1 by central imaging review
Secondary
Durability and disease control
Duration of response; progression-free survival; disease control rate,
all per RECIST 1.1 by central imaging review
Secondary
Concordance
ORR per RECIST 1.1 by investigator
Exploratory
Immune-pattern response
Best overall response and progression per iRECIST by central
imaging review
6 Study treatment (selected)
6.4 Concomitant and subsequent therapy
No other systemic anticancer therapy is permitted on study. A participant who starts new systemic
anticancer therapy is no longer assessed for response: tumor assessments on or after the start of that therapy
are not used for any RECIST 1.1 or iRECIST endpoint, although sites may continue to submit scans.
Palliative radiotherapy to a symptomatic lesion is allowed after the first post-baseline imaging visit and is
not considered systemic therapy. Its effect on the assessment of the treated lesion is addressed in the
Imaging Charter.
6.5 Treatment beyond progression
A participant with RECIST 1.1 progression may continue HB-208 if clinically stable and re-consented.
Imaging continues on the Section 8.2 schedule. Treatment stops when progression is confirmed under
iRECIST.
6.6 Discontinuation
The reason for discontinuation is recorded as progressive disease, clinical progression, adverse event,
physician decision, withdrawal of consent, or death. Clinical progression means symptomatic deterioration
without imaging evidence; it is not progression under RECIST 1.1 or iRECIST.
8 Assessments (selected)
8.2 Tumor imaging schedule
Visit
Timing from C1D1
Window
Imaging
SCR
Within 28 days before
C1D1
-
CT chest, abdomen and pelvis with contrast
(MRI if contrast contraindicated). Brain MRI
only if symptomatic
W06, W12, W18, W24
42, 84, 126, 168 days
+/- 7 days
As at screening
W33, W42, W51 and
every 9 weeks
231, 294, 357 days ...
+/- 7 days
As at screening
UNS
Unscheduled, as clinically
indicated
-
Region of concern, or full set at investigator
discretion
Visits stay on the C1D1 calendar whatever dose delays occur. A participant whose screening scan falls
outside 28 days because C1D1 slipped has the full set repeated, recorded as SCR-R.
Imaging continues until RECIST 1.1 progression (or iRECIST confirmed progression for participants
treated under Section 6.5), new systemic anticancer therapy, withdrawal of consent, or death.

--- page 3 of 3 ---
Protocol HB208-201, Amendment 2 (Version 3.0), 14 November 2025 - selected sections
Page 3
Hollander Biosciences, Inc.
CONFIDENTIAL
8.6 Investigator assessment
Investigators assess response locally and enter best response to date in the EDC. Local assessments guide
treatment. They are unconfirmed and are not used for the primary endpoint.
10 Statistical considerations (selected)
10.1 General
Elapsed days are calculated as event date minus C1D1. Months are 30.4375 days. A start date of subsequent
therapy with the day missing is taken as the first of the month; with month missing, the case is referred to the
Sponsor.
10.2 Analysis sets
Set
Definition
Treated
Received at least one dose of HB-208
Response-evaluable
Treated; has measurable disease at baseline by central review; and has either at least one
post-baseline scan, or died or discontinued for progression (including clinical progression)
before the first post-baseline scan. The latter count as non-responders
Safety
Same as Treated
10.3 Primary analysis
ORR is the number of response-evaluable participants with a best overall response of confirmed CR or
confirmed PR divided by the number of response-evaluable participants. ORR will be reported with an exact
(Clopper-Pearson) 95% confidence interval at the final analysis.
10.4 Best overall response
Best overall response is determined from C1D1 to the earliest of first RECIST 1.1 progression, new
systemic anticancer therapy, or data cutoff. The following are specific to this study; in all other respects the
published criteria apply.
(a) CR and PR must be confirmed by a second assessment at least 28 days after the criteria are first met. The
confirming assessment need not be the next one; an intervening NE does not prevent confirmation.
(b) The minimum duration for a best response of SD is 42 days from C1D1. The same minimum applies to
non-CR/non-PD in participants without measurable disease.
(c) The date of response is the date CR or PR criteria were first met, where the response was later confirmed.
10.5 iRECIST
Best overall response per iRECIST (iBOR) is determined from C1D1 to the earliest of confirmed
progression (iCPD), new systemic anticancer therapy, or data cutoff. The 28-day confirmation rule and the
42-day minimum in Section 10.4 apply equally to iCR, iPR and iSD. Progression is confirmed at an
assessment at least 28 days after iUPD. iRECIST results are exploratory and will be listed separately from
RECIST 1.1 results.
```

## new\_lesions.csv

[Open the file](inputs/new_lesions.csv) · CSV table, 2 KB

| SUBJID | VISIT | LESION\_ID | LOC\_CODE | LOCATION | STATUS | NL\_TYPE | DIAM\_MM | CHANGE\_FROM\_PRIOR | READER\_COMMENT | READER | READ\_VERSION | READ\_STATUS | READ\_DATE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 101-002 | W24 | NL1 | LIV2 | Liver, segment II | UNEQUIVOCAL | TARGET | 15 | NEW |   | O. Murray | 1 | LOCKED | 2026-02-25 |
| 102-001 | W06 | NL1 | LIV4 | Liver, segment IV | UNEQUIVOCAL | TARGET | 21 | NEW |   | O. Murray | 1 | LOCKED | 2025-10-15 |
| 102-004 | W18 | NL1 | BONE-T9 | Bone, T9 vertebra | UNEQUIVOCAL | NON-TARGET |   | NEW |   | O. Murray | 1 | LOCKED | 2026-04-02 |
| 102-006 | W06 | NL1 | LIV8 | Liver, segment VIII | UNEQUIVOCAL | TARGET | 12 | NEW |   | T. Bergstrom | 1 | LOCKED | 2026-03-07 |
| 102-006 | W12 | NL1 | LIV8 | Liver, segment VIII | UNEQUIVOCAL | TARGET | 12 | NO CHANGE |   | T. Bergstrom | 1 | LOCKED | 2026-04-14 |
| 102-006 | W18 | NL1 | LIV8 | Liver, segment VIII | RESOLVED | TARGET |   | ABSENT |   | T. Bergstrom | 1 | LOCKED | 2026-05-26 |
| 102-007 | W12 | NL1 | LUNG-RUL | Lung, right upper lobe | EQUIVOCAL | NON-TARGET |   | NEW | Subtle 4 mm nodule, ?infective. Follow. | T. Bergstrom | 1 | LOCKED | 2026-05-03 |
| 102-007 | W18 | NL1 | LUNG-RUL | Lung, right upper lobe | UNEQUIVOCAL | NON-TARGET |   | INCREASED | Same nodule, now clearly metastatic | T. Bergstrom | 1 | LOCKED | 2026-06-15 |
| 102-009 | W06 | NL1 | LUNG-LUL | Lung, left upper lobe | UNEQUIVOCAL | TARGET | 14 | NEW |   | T. Bergstrom | 1 | LOCKED | 2026-05-16 |
| 102-009 | W12 | NL1 | LUNG-LUL | Lung, left upper lobe | UNEQUIVOCAL | TARGET | 17 | INCREASED |   | T. Bergstrom | 1 | LOCKED | 2026-06-27 |
| 103-001 | W18 | NL1 | LUNG-LLL | Lung, left lower lobe | EQUIVOCAL | NON-TARGET |   | NEW | Ground-glass focus, favor inflammatory | O. Murray | 1 | LOCKED | 2025-12-26 |
| 103-001 | W24 | NL1 | LUNG-LLL | Lung, left lower lobe | RESOLVED | NON-TARGET |   | ABSENT | Cleared | O. Murray | 1 | LOCKED | 2026-02-04 |
| 103-008 | W12 | NL1 | LIV2 | Liver, segment II | UNEQUIVOCAL | TARGET | 14 | NEW |   | T. Bergstrom | 1 | LOCKED | 2026-05-20 |
| 103-008 | W18 | NL1 | LIV2 | Liver, segment II | UNEQUIVOCAL | TARGET | 21 | INCREASED |   | T. Bergstrom | 1 | LOCKED | 2026-07-01 |
| 105-001 | W18 | NL1 | LIV2 | Liver, segment II | UNEQUIVOCAL | TARGET | 18 | NEW |   | T. Bergstrom | 1 | LOCKED | 2026-02-13 |
| 105-003 | W18 | NL1 | PERIT | Peritoneum | UNEQUIVOCAL | NON-TARGET |   | NEW |   | T. Bergstrom | 1 | LOCKED | 2026-05-24 |
| 105-005 | UNS1 | NL1 | BRAIN | Brain | UNEQUIVOCAL | TARGET | 16 | NEW | No brain imaging at screening. Enhancing, with edema. | O. Murray | 1 | LOCKED | 2026-05-28 |
| 105-005 | W12 | NL1 | BRAIN | Brain | UNEQUIVOCAL | TARGET | 16 | NO CHANGE |   | O. Murray | 1 | LOCKED | 2026-06-15 |

## nontarget\_lesions.csv

[Open the file](inputs/nontarget_lesions.csv) · CSV table, 18 KB

| SUBJID | VISIT | LESION\_ID | LOC\_CODE | LOCATION | STATUS | SHORT\_AXIS\_MM | CHANGE\_FROM\_PRIOR | READER | READ\_VERSION | READ\_STATUS | READ\_DATE |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 101-001 | SCR | N01 | BONE-SAC | Bone, sacrum | PRESENT |   |   | T. Bergstrom | 1 | LOCKED | 2025-08-07 |
| 101-001 | W06 | N01 | BONE-SAC | Bone, sacrum | PRESENT |   | NO CHANGE | T. Bergstrom | 1 | LOCKED | 2025-10-05 |
| 101-001 | W12 | N01 | BONE-SAC | Bone, sacrum | PRESENT |   | NO CHANGE | T. Bergstrom | 1 | LOCKED | 2025-11-13 |
| 101-001 | W18 | N01 | BONE-SAC | Bone, sacrum | PRESENT |   | NO CHANGE | T. Bergstrom | 1 | LOCKED | 2025-12-24 |
| 101-001 | W24 | N01 | BONE-SAC | Bone, sacrum | PRESENT |   | NO CHANGE | T. Bergstrom | 1 | LOCKED | 2026-02-04 |
| 101-001 | W33 | N01 | BONE-SAC | Bone, sacrum | PRESENT |   | NO CHANGE | T. Bergstrom | 1 | LOCKED | 2026-04-07 |
| 101-002 | SCR | N01 | PLEU | Pleura | PRESENT |   |   | O. Murray | 1 | LOCKED | 2025-07-28 |
| 101-002 | SCR-R | N01 | PLEU | Pleura | PRESENT |   |   | O. Murray | 1 | LOCKED | 2025-08-30 |
| 101-002 | W06 | N01 | PLEU | Pleura | PRESENT |   | NO CHANGE | O. Murray | 1 | LOCKED | 2025-10-24 |
| 101-002 | W12 | N01 | PLEU | Pleura | PRESENT |   | NO CHANGE | O. Murray | 1 | LOCKED | 2025-11-27 |
| 101-002 | W18 | N01 | PLEU | Pleura | PRESENT |   | NO CHANGE | O. Murray | 1 | LOCKED | 2026-01-10 |
| 101-002 | W24 | N01 | PLEU | Pleura | PRESENT |   | NO CHANGE | O. Murray | 1 | LOCKED | 2026-02-25 |
| 101-003 | SCR | N01 | LN-RETRO | Lymph node, retroperitoneal | PRESENT | 13 |   | T. Bergstrom | 1 | LOCKED | 2025-09-18 |
| 101-003 | SCR | N02 | LUNG-LLL | Lung, left lower lobe | PRESENT |   |   | T. Bergstrom | 1 | LOCKED | 2025-09-18 |
| 101-003 | W06 | N01 | LN-RETRO | Lymph node, retroperitoneal | PRESENT | 11 | DECREASED | T. Bergstrom | 1 | LOCKED | 2025-11-09 |
| 101-003 | W06 | N02 | LUNG-LLL | Lung, left lower lobe | PRESENT |   | NO CHANGE | T. Bergstrom | 1 | LOCKED | 2025-11-09 |
| 101-003 | W12 | N01 | LN-RETRO | Lymph node, retroperitoneal | PRESENT | 8 | DECREASED | T. Bergstrom | 1 | LOCKED | 2025-12-21 |
| 101-003 | W12 | N02 | LUNG-LLL | Lung, left lower lobe | ABSENT |   | DECREASED | T. Bergstrom | 1 | LOCKED | 2025-12-21 |
| 101-003 | W18 | N01 | LN-RETRO | Lymph node, retroperitoneal | PRESENT | 7 | DECREASED | T. Bergstrom | 1 | LOCKED | 2026-02-05 |
| 101-003 | W18 | N02 | LUNG-LLL | Lung, left lower lobe | ABSENT |   | NO CHANGE | T. Bergstrom | 1 | LOCKED | 2026-02-05 |
| 101-003 | W24 | N01 | LN-RETRO | Lymph node, retroperitoneal | PRESENT | 7 | NO CHANGE | T. Bergstrom | 1 | LOCKED | 2026-03-17 |
| 101-003 | W24 | N02 | LUNG-LLL | Lung, left lower lobe | ABSENT |   | NO CHANGE | T. Bergstrom | 1 | LOCKED | 2026-03-17 |
| 101-003 | W33 | N01 | LN-RETRO | Lymph node, retroperitoneal | PRESENT | 7 | NO CHANGE | T. Bergstrom | 1 | LOCKED | 2026-05-17 |
| 101-003 | W33 | N02 | LUNG-LLL | Lung, left lower lobe | ABSENT |   | NO CHANGE | T. Bergstrom | 1 | LOCKED | 2026-05-17 |
| 101-003 | W42 | N01 | LN-RETRO | Lymph node, retroperitoneal | PRESENT | 7 | NO CHANGE | T. Bergstrom | 1 | LOCKED | 2026-07-19 |
| 101-003 | W42 | N02 | LUNG-LLL | Lung, left lower lobe | ABSENT |   | NO CHANGE | T. Bergstrom | 1 | LOCKED | 2026-07-19 |
| 101-004 | SCR | N01 | PERIT | Peritoneum | PRESENT |   |   | O. Murray | 1 | LOCKED | 2025-10-09 |
| 101-004 | SCR | N02 | BONE-T9 | Bone, T9 vertebra | PRESENT |   |   | O. Murray | 1 | LOCKED | 2025-10-09 |
| 101-005 | SCR | N01 | LUNG-LLL | Lung, left lower lobe | PRESENT |   |   | O. Murray | 1 | LOCKED | 2025-11-09 |
| 101-005 | W06 | N01 | LUNG-LLL | Lung, left lower lobe | PRESENT |   | NO CHANGE | O. Murray | 1 | LOCKED | 2026-01-02 |
| 101-005 | W12 | N01 | LUNG-LLL | Lung, left lower lobe | PRESENT |   | NO CHANGE | O. Murray | 1 | LOCKED | 2026-02-09 |
| 101-005 | W18 | N01 | LUNG-LLL | Lung, left lower lobe | PRESENT |   | NO CHANGE | O. Murray | 1 | LOCKED | 2026-03-26 |
| 101-005 | W24 | N01 | LUNG-LLL | Lung, left lower lobe | PRESENT |   | NO CHANGE | O. Murray | 1 | LOCKED | 2026-05-03 |
| 101-006 | SCR | N01 | LN-MED | Lymph node, mediastinal | PRESENT | 12 |   | O. Murray | 1 | LOCKED | 2025-12-04 |
| 101-006 | W06 | N01 | LN-MED | Lymph node, mediastinal | PRESENT | 12 | NO CHANGE | O. Murray | 1 | LOCKED | 2026-01-28 |
| 101-006 | W12 | N01 | LN-MED | Lymph node, mediastinal | PRESENT | 12 | NO CHANGE | O. Murray | 1 | LOCKED | 2026-03-11 |
| 101-006 | W18 | N01 | LN-MED | Lymph node, mediastinal | PRESENT | 12 | NO CHANGE | O. Murray | 1 | LOCKED | 2026-04-22 |
| 101-006 | W24 | N01 | LN-MED | Lymph node, mediastinal | PRESENT | 12 | NO CHANGE | O. Murray | 1 | LOCKED | 2026-06-01 |
| 101-006 | W33 | N01 | LN-MED | Lymph node, mediastinal | PRESENT | 12 | NO CHANGE | O. Murray | 1 | LOCKED | 2026-07-31 |
| 101-007 | SCR | N01 | BONE-ILI | Bone, left iliac | PRESENT |   |   | O. Murray | 1 | LOCKED | 2026-01-04 |
| 101-007 | W06 | N01 | BONE-ILI | Bone, left iliac | PRESENT |   | NO CHANGE | O. Murray | 1 | LOCKED | 2026-02-23 |
| 101-007 | W12 | N01 | BONE-ILI | Bone, left iliac | PRESENT |   | NO CHANGE | O. Murray | 1 | LOCKED | 2026-04-08 |
| 101-007 | W18 | N01 | BONE-ILI | Bone, left iliac | PRESENT |   | NO CHANGE | O. Murray | 1 | LOCKED | 2026-05-08 |
| 101-007 | W24 | N01 | BONE-ILI | Bone, left iliac | PRESENT |   | NO CHANGE | O. Murray | 1 | LOCKED | 2026-06-26 |
| 101-008 | SCR | N01 | LN-RETRO | Lymph node, retroperitoneal | PRESENT | 12 |   | O. Murray | 1 | LOCKED | 2026-01-08 |
| 101-008 | W06 | N01 | LN-RETRO | Lymph node, retroperitoneal | PRESENT | 12 | NO CHANGE | O. Murray | 1 | LOCKED | 2026-03-11 |
| 101-008 | W12 | N01 | LN-RETRO | Lymph node, retroperitoneal | PRESENT | 12 | NO CHANGE | O. Murray | 1 | LOCKED | 2026-04-24 |
| 101-008 | W18 | N01 | LN-RETRO | Lymph node, retroperitoneal | PRESENT | 12 | NO CHANGE | O. Murray | 1 | LOCKED | 2026-06-04 |
| 101-009 | SCR | N01 | PLEU | Pleura | PRESENT |   |   | T. Bergstrom | 1 | LOCKED | 2026-02-08 |
| 101-009 | W06 | N01 | PLEU | Pleura | PRESENT |   | NO CHANGE | T. Bergstrom | 1 | LOCKED | 2026-04-01 |
| 101-009 | W12 | N01 | PLEU | Pleura | PRESENT |   | NO CHANGE | T. Bergstrom | 1 | LOCKED | 2026-05-07 |
| 101-009 | W18 | N01 | PLEU | Pleura | PRESENT |   | NO CHANGE | T. Bergstrom | 1 | LOCKED | 2026-06-23 |
| 101-009 | W24 | N01 | PLEU | Pleura | PRESENT |   | NO CHANGE | T. Bergstrom | 1 | LOCKED | 2026-07-31 |
| 101-010 | SCR | N01 | PLEU | Pleura | PRESENT |   |   | O. Murray | 1 | LOCKED | 2026-02-22 |
| 101-010 | W06 | N01 | PLEU | Pleura | PRESENT |   | NO CHANGE | O. Murray | 1 | LOCKED | 2026-04-28 |
| 101-010 | W12 | N01 | PLEU | Pleura | NE |   |   | O. Murray | 1 | LOCKED | 2026-06-08 |
| 101-010 | W18 | N01 | PLEU | Pleura | PRESENT |   | NO CHANGE | O. Murray | 1 | LOCKED | 2026-07-16 |
| 101-011 | SCR | N01 | PLEU | Pleura | PRESENT |   |   | T. Bergstrom | 1 | LOCKED | 2026-03-21 |
| 101-011 | W06 | N01 | PLEU | Pleura | ABSENT |   | DECREASED | T. Bergstrom | 1 | LOCKED | 2026-05-17 |

… (134 more rows in the original file)

## other\_therapy.csv

[Open the file](inputs/other_therapy.csv) · CSV table, 1 KB

| SUBJID | THERAPY\_TYPE | DESCRIPTION | LOC\_CODE | START\_DATE | END\_DATE |
|---|---|---|---|---|---|
| 101-001 | SYSTEMIC | Docetaxel |   | 2026-04-25 |   |
| 101-005 | SYSTEMIC | Enfortumab vedotin |   | 2026-03 |   |
| 102-001 | SYSTEMIC | Enfortumab vedotin |   | 2025-11-03 |   |
| 103-003 | RADIATION | Palliative SBRT, 30 Gy / 5 fx | ADR-R | 2025-12-15 | 2025-12-23 |
| 103-007 | SYSTEMIC | Enfortumab vedotin |   | 2026-05 |   |
| 105-001 | SYSTEMIC | Sacituzumab govitecan |   | 2026-03-01 |   |
| 105-002 | SYSTEMIC | Paclitaxel |   | 2026-04-26 |   |
| 105-005 | RADIATION | Stereotactic radiosurgery, single fraction | BRAIN | 2026-06-20 | 2026-06-20 |

## scans.csv

[Open the file](inputs/scans.csv) · CSV table, 11 KB

| SUBJID | VISIT | MODALITY | REGION | SCAN\_DATE | QUALITY |
|---|---|---|---|---|---|
| 101-001 | SCR | CT | CHEST | 2025-07-28 | ADEQUATE |
| 101-001 | SCR | CT | ABDOMEN/PELVIS | 2025-08-02 | ADEQUATE |
| 101-001 | W06 | CT | CHEST | 2025-09-25 | ADEQUATE |
| 101-001 | W06 | CT | ABDOMEN/PELVIS | 2025-09-27 | ADEQUATE |
| 101-001 | W12 | CT | CHEST | 2025-11-01 | ADEQUATE |
| 101-001 | W12 | CT | ABDOMEN/PELVIS | 2025-11-04 | ADEQUATE |
| 101-001 | W18 | CT | CHEST/ABDOMEN/PELVIS | 2025-12-17 | ADEQUATE |
| 101-001 | W24 | CT | CHEST/ABDOMEN/PELVIS | 2026-01-31 | ADEQUATE |
| 101-001 | W33 | CT | CHEST/ABDOMEN/PELVIS | 2026-04-01 | ADEQUATE |
| 101-002 | SCR | CT | CHEST | 2025-07-20 | ADEQUATE |
| 101-002 | SCR | CT | ABDOMEN/PELVIS | 2025-07-25 | ADEQUATE |
| 101-002 | SCR-R | CT | CHEST | 2025-08-23 | ADEQUATE |
| 101-002 | SCR-R | CT | ABDOMEN/PELVIS | 2025-08-25 | ADEQUATE |
| 101-002 | W06 | CT | CHEST | 2025-10-15 | ADEQUATE |
| 101-002 | W06 | CT | ABDOMEN/PELVIS | 2025-10-18 | ADEQUATE |
| 101-002 | W12 | CT | CHEST/ABDOMEN/PELVIS | 2025-11-24 | ADEQUATE |
| 101-002 | W18 | CT | CHEST/ABDOMEN/PELVIS | 2026-01-06 | ADEQUATE |
| 101-002 | W24 | CT | CHEST | 2026-02-16 | ADEQUATE |
| 101-002 | W24 | CT | ABDOMEN/PELVIS | 2026-02-21 | ADEQUATE |
| 101-003 | SCR | CT | CHEST | 2025-09-07 | ADEQUATE |
| 101-003 | SCR | CT | ABDOMEN/PELVIS | 2025-09-09 | ADEQUATE |
| 101-003 | W06 | CT | CHEST/ABDOMEN/PELVIS | 2025-11-06 | ADEQUATE |
| 101-003 | W12 | CT | CHEST/ABDOMEN/PELVIS | 2025-12-18 | ADEQUATE |
| 101-003 | W18 | CT | CHEST/ABDOMEN/PELVIS | 2026-01-27 | ADEQUATE |
| 101-003 | W24 | CT | CHEST/ABDOMEN/PELVIS | 2026-03-13 | ADEQUATE |
| 101-003 | W33 | CT | CHEST/ABDOMEN/PELVIS | 2026-05-10 | ADEQUATE |
| 101-003 | W42 | CT | CHEST/ABDOMEN/PELVIS | 2026-07-13 | ADEQUATE |
| 101-004 | SCR | CT | CHEST | 2025-09-27 | ADEQUATE |
| 101-004 | SCR | CT | ABDOMEN/PELVIS | 2025-10-02 | ADEQUATE |
| 101-005 | SCR | CT | CHEST | 2025-10-30 | ADEQUATE |
| 101-005 | SCR | CT | ABDOMEN/PELVIS | 2025-11-02 | ADEQUATE |
| 101-005 | W06 | CT | CHEST | 2025-12-26 | ADEQUATE |
| 101-005 | W06 | CT | ABDOMEN/PELVIS | 2025-12-28 | ADEQUATE |
| 101-005 | W12 | CT | CHEST/ABDOMEN/PELVIS | 2026-02-01 | ADEQUATE |
| 101-005 | W18 | CT | CHEST/ABDOMEN/PELVIS | 2026-03-20 | ADEQUATE |
| 101-005 | W24 | CT | CHEST/ABDOMEN/PELVIS | 2026-04-28 | ADEQUATE |
| 101-006 | SCR | CT | CHEST/ABDOMEN/PELVIS | 2025-11-30 | ADEQUATE |
| 101-006 | W06 | CT | CHEST/ABDOMEN/PELVIS | 2026-01-21 | ADEQUATE |
| 101-006 | W12 | CT | CHEST/ABDOMEN/PELVIS | 2026-03-06 | ADEQUATE |
| 101-006 | W18 | CT | CHEST/ABDOMEN/PELVIS | 2026-04-16 | ADEQUATE |
| 101-006 | W24 | CT | CHEST | 2026-05-23 | ADEQUATE |
| 101-006 | W24 | CT | ABDOMEN/PELVIS | 2026-05-28 | ADEQUATE |
| 101-006 | W33 | CT | CHEST/ABDOMEN/PELVIS | 2026-07-28 | ADEQUATE |
| 101-007 | SCR | CT | CHEST/ABDOMEN/PELVIS | 2025-12-27 | ADEQUATE |
| 101-007 | W06 | CT | CHEST | 2026-02-15 | ADEQUATE |
| 101-007 | W06 | CT | ABDOMEN/PELVIS | 2026-02-17 | ADEQUATE |
| 101-007 | W12 | CT | CHEST | 2026-03-31 | ADEQUATE |
| 101-007 | W12 | CT | ABDOMEN/PELVIS | 2026-04-02 | ADEQUATE |
| 101-007 | W18 | CT | CHEST/ABDOMEN/PELVIS | 2026-05-05 | ADEQUATE |
| 101-007 | W24 | CT | CHEST/ABDOMEN/PELVIS | 2026-06-23 | ADEQUATE |
| 101-008 | SCR | CT | CHEST/ABDOMEN/PELVIS | 2026-01-04 | ADEQUATE |
| 101-008 | W06 | CT | CHEST/ABDOMEN/PELVIS | 2026-03-07 | ADEQUATE |
| 101-008 | W12 | CT | CHEST | 2026-04-15 | ADEQUATE |
| 101-008 | W12 | CT | ABDOMEN/PELVIS | 2026-04-20 | ADEQUATE |
| 101-008 | W18 | CT | CHEST/ABDOMEN/PELVIS | 2026-05-26 | ADEQUATE |
| 101-009 | SCR | CT | CHEST/ABDOMEN/PELVIS | 2026-02-01 | ADEQUATE |
| 101-009 | W06 | CT | CHEST/ABDOMEN/PELVIS | 2026-03-26 | ADEQUATE |
| 101-009 | W12 | CT | CHEST/ABDOMEN/PELVIS | 2026-05-01 | ADEQUATE |
| 101-009 | W18 | CT | CHEST/ABDOMEN/PELVIS | 2026-06-16 | ADEQUATE |

… (167 more rows in the original file)

## site\_response.csv

[Open the file](inputs/site_response.csv) · CSV table, 1 KB

| SUBJID | SITE | SITE\_BEST\_RESPONSE | SITE\_FIRST\_RESPONSE\_DATE |
|---|---|---|---|
| 101-001 | 101 | SD |   |
| 101-002 | 101 | PR | 2025-10-18 |
| 101-003 | 101 | PR | 2025-11-06 |
| 101-004 | 101 | NE |   |
| 101-005 | 101 | PR | 2026-03-20 |
| 101-006 | 101 | SD |   |
| 101-007 | 101 | PR | 2026-06-23 |
| 101-008 | 101 | SD |   |
| 101-009 | 101 | PR | 2026-05-01 |
| 101-010 | 101 | PR | 2026-04-23 |
| 101-011 | 101 | CR | 2026-05-08 |
| 101-012 | 101 | PD |   |
| 102-001 | 102 | PD |   |
| 102-002 | 102 | PD |   |
| 102-003 | 102 | PR | 2026-01-17 |
| 102-004 | 102 | SD |   |
| 102-005 | 102 | PR | 2026-02-12 |
| 102-006 | 102 | PD |   |
| 102-007 | 102 | SD |   |
| 102-008 | 102 | SD |   |
| 102-009 | 102 | PD |   |
| 103-001 | 103 | PR | 2025-11-14 |
| 103-002 | 103 | NE |   |
| 103-003 | 103 | PR | 2026-01-22 |
| 103-004 | 103 | SD |   |
| 103-005 | 103 |   |   |
| 103-006 | 103 | SD |   |
| 103-007 | 103 | PD |   |
| 103-008 | 103 | SD |   |
| 103-009 | 103 | SD |   |
| 103-010 | 103 | SD |   |
| 104-001 | 104 | PR | 2025-12-02 |
| 104-002 | 104 | PR | 2026-01-26 |
| 104-003 | 104 | CR | 2026-01-28 |
| 104-004 | 104 | SD |   |
| 104-005 | 104 | SD |   |
| 104-006 | 104 | PD |   |
| 105-001 | 105 | PR | 2025-11-19 |
| 105-002 | 105 | SD |   |
| 105-003 | 105 | SD |   |
| 105-004 | 105 | PD |   |
| 105-005 | 105 | SD |   |

## subjects.csv

[Open the file](inputs/subjects.csv) · CSV table, 3 KB

| SUBJID | SITE | SEX | AGE | ENROLL\_DATE | C1D1\_DATE | TRT\_STATUS | LAST\_DOSE\_DATE | DISC\_REASON | DEATH\_DATE |
|---|---|---|---|---|---|---|---|---|---|
| 101-001 | 101 | F | 65 | 2025-08-10 | 2025-08-12 | DISCONTINUED | 2026-04-09 | PROGRESSIVE DISEASE |   |
| 101-002 | 101 | F | 64 | 2025-08-30 | 2025-09-02 | DISCONTINUED | 2026-02-25 | PROGRESSIVE DISEASE |   |
| 101-003 | 101 | F | 69 | 2025-09-19 | 2025-09-23 | ONGOING |   |   |   |
| 101-004 | 101 | M | 50 | 2025-10-13 | 2025-10-14 | DISCONTINUED | 2025-11-04 | DEATH | 2025-11-12 |
| 101-005 | 101 | M | 64 | 2025-11-08 | 2025-11-10 | DISCONTINUED | 2026-02-17 | PHYSICIAN DECISION |   |
| 101-006 | 101 | F | 68 | 2025-12-07 | 2025-12-08 | ONGOING |   |   |   |
| 101-007 | 101 | F | 53 | 2026-01-01 | 2026-01-02 | ONGOING |   |   |   |
| 101-008 | 101 | M | 68 | 2026-01-18 | 2026-01-20 | DISCONTINUED | 2026-06-04 | PROGRESSIVE DISEASE |   |
| 101-009 | 101 | M | 62 | 2026-02-06 | 2026-02-09 | ONGOING |   |   |   |
| 101-010 | 101 | M | 74 | 2026-03-04 | 2026-03-06 | ONGOING |   |   |   |
| 101-011 | 101 | M | 58 | 2026-03-19 | 2026-03-23 | DISCONTINUED | 2026-06-25 | PROGRESSIVE DISEASE |   |
| 101-012 | 101 | M | 52 | 2026-04-13 | 2026-04-16 | DISCONTINUED | 2026-06-10 | PROGRESSIVE DISEASE |   |
| 102-001 | 102 | F | 51 | 2025-08-25 | 2025-08-26 | DISCONTINUED | 2025-10-13 | PROGRESSIVE DISEASE |   |
| 102-002 | 102 | M | 63 | 2025-09-27 | 2025-09-30 | DISCONTINUED | 2026-02-14 | PROGRESSIVE DISEASE |   |
| 102-003 | 102 | M | 75 | 2025-10-25 | 2025-10-28 | ONGOING |   |   |   |
| 102-004 | 102 | F | 55 | 2025-11-15 | 2025-11-17 | DISCONTINUED | 2026-04-03 | PROGRESSIVE DISEASE |   |
| 102-005 | 102 | F | 53 | 2025-12-25 | 2025-12-29 | DISCONTINUED | 2026-03-31 | ADVERSE EVENT |   |
| 102-006 | 102 | M | 81 | 2026-01-08 | 2026-01-12 | ONGOING |   |   |   |
| 102-007 | 102 | M | 56 | 2026-01-30 | 2026-02-03 | DISCONTINUED | 2026-06-22 | PROGRESSIVE DISEASE |   |
| 102-008 | 102 | M | 71 | 2026-03-01 | 2026-03-02 | DISCONTINUED | 2026-06-05 | PROGRESSIVE DISEASE |   |
| 102-009 | 102 | F | 74 | 2026-03-26 | 2026-03-27 | ONGOING |   |   |   |
| 103-001 | 103 | F | 71 | 2025-08-16 | 2025-08-19 | ONGOING |   |   |   |
| 103-002 | 103 | M | 76 | 2025-09-15 | 2025-09-17 | DISCONTINUED | 2025-10-08 | WITHDRAWAL OF CONSENT |   |
| 103-003 | 103 | F | 70 | 2025-10-20 | 2025-10-21 | DISCONTINUED | 2026-04-21 | ADVERSE EVENT |   |
| 103-004 | 103 | M | 59 | 2025-11-22 | 2025-11-24 | ONGOING |   |   |   |
| 103-005 | 103 | M | 66 | 2025-12-03 |   | NOT TREATED |   | DID NOT MEET ELIGIBILITY |   |
| 103-006 | 103 | M | 69 | 2025-12-20 | 2025-12-22 | DISCONTINUED | 2026-05-05 | PROGRESSIVE DISEASE |   |
| 103-007 | 103 | F | 54 | 2026-01-12 | 2026-01-15 | DISCONTINUED | 2026-04-20 | PROGRESSIVE DISEASE |   |
| 103-008 | 103 | M | 53 | 2026-02-16 | 2026-02-18 | DISCONTINUED | 2026-07-08 | PROGRESSIVE DISEASE |   |
| 103-009 | 103 | M | 58 | 2026-03-10 | 2026-03-11 | DISCONTINUED | 2026-04-30 | CLINICAL PROGRESSION |   |
| 103-010 | 103 | M | 50 | 2026-04-08 | 2026-04-09 | ONGOING |   |   |   |
| 104-001 | 104 | F | 65 | 2025-09-07 | 2025-09-09 | ONGOING |   |   |   |
| 104-002 | 104 | M | 62 | 2025-11-01 | 2025-11-03 | ONGOING |   |   |   |
| 104-003 | 104 | M | 55 | 2025-12-12 | 2025-12-15 | DISCONTINUED | 2026-03-19 | ADVERSE EVENT |   |
| 104-004 | 104 | M | 71 | 2026-01-23 | 2026-01-26 | ONGOING |   |   |   |
| 104-005 | 104 | M | 78 | 2026-02-23 | 2026-02-24 | DISCONTINUED | 2026-05-28 | PROGRESSIVE DISEASE |   |
| 104-006 | 104 | F | 59 | 2026-03-29 | 2026-04-02 | ONGOING |   |   |   |
| 105-001 | 105 | M | 61 | 2025-10-06 | 2025-10-07 | DISCONTINUED | 2026-02-14 | PROGRESSIVE DISEASE |   |
| 105-002 | 105 | M | 74 | 2025-12-01 | 2025-12-02 | DISCONTINUED | 2026-04-13 | PROGRESSIVE DISEASE |   |
| 105-003 | 105 | M | 52 | 2026-01-05 | 2026-01-07 | DISCONTINUED | 2026-05-28 | PROGRESSIVE DISEASE |   |
| 105-004 | 105 | F | 73 | 2026-02-10 | 2026-02-13 | DISCONTINUED | 2026-06-23 | PROGRESSIVE DISEASE |   |
| 105-005 | 105 | M | 63 | 2026-03-15 | 2026-03-17 | DISCONTINUED | 2026-06-19 | PROGRESSIVE DISEASE |   |

## target\_lesions.csv

[Open the file](inputs/target_lesions.csv) · CSV table, 32 KB

| SUBJID | VISIT | LESION\_ID | LOC\_CODE | LOCATION | DIAM\_TYPE | STATUS | DIAM\_MM | READER\_COMMENT | READER | READ\_VERSION | READ\_STATUS | READ\_DATE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 101-001 | SCR | T01 | LIV6 | Liver, segment VI | LD | MEASURED | 34 |   | T. Bergstrom | 1 | LOCKED | 2025-08-07 |
| 101-001 | SCR | T02 | LUNG-RLL | Lung, right lower lobe | LD | MEASURED | 28 |   | T. Bergstrom | 1 | LOCKED | 2025-08-07 |
| 101-001 | W06 | T01 | LIV6 | Liver, segment VI | LD | MEASURED | 28 |   | T. Bergstrom | 1 | LOCKED | 2025-10-05 |
| 101-001 | W06 | T02 | LUNG-RLL | Lung, right lower lobe | LD | MEASURED | 22 |   | T. Bergstrom | 1 | LOCKED | 2025-10-05 |
| 101-001 | W12 | T01 | LIV6 | Liver, segment VI | LD | MEASURED | 36 |   | T. Bergstrom | 1 | LOCKED | 2025-11-13 |
| 101-001 | W12 | T02 | LUNG-RLL | Lung, right lower lobe | LD | MEASURED | 27 |   | T. Bergstrom | 1 | LOCKED | 2025-11-13 |
| 101-001 | W18 | T01 | LIV6 | Liver, segment VI | LD | MEASURED | 31 |   | T. Bergstrom | 1 | LOCKED | 2025-12-24 |
| 101-001 | W18 | T02 | LUNG-RLL | Lung, right lower lobe | LD | MEASURED | 24 |   | T. Bergstrom | 1 | LOCKED | 2025-12-24 |
| 101-001 | W24 | T01 | LIV6 | Liver, segment VI | LD | MEASURED | 38 |   | T. Bergstrom | 1 | LOCKED | 2026-02-04 |
| 101-001 | W24 | T02 | LUNG-RLL | Lung, right lower lobe | LD | MEASURED | 28 |   | T. Bergstrom | 1 | LOCKED | 2026-02-04 |
| 101-001 | W33 | T01 | LIV6 | Liver, segment VI | LD | MEASURED | 43 |   | T. Bergstrom | 1 | LOCKED | 2026-04-07 |
| 101-001 | W33 | T02 | LUNG-RLL | Lung, right lower lobe | LD | MEASURED | 31 |   | T. Bergstrom | 1 | LOCKED | 2026-04-07 |
| 101-002 | SCR | T01 | LIV6 | Liver, segment VI | LD | MEASURED | 40 |   | O. Murray | 1 | LOCKED | 2025-07-28 |
| 101-002 | SCR | T02 | LUNG-LUL | Lung, left upper lobe | LD | MEASURED | 30 |   | O. Murray | 1 | LOCKED | 2025-07-28 |
| 101-002 | SCR-R | T01 | LIV6 | Liver, segment VI | LD | MEASURED | 33 |   | O. Murray | 1 | LOCKED | 2025-08-30 |
| 101-002 | SCR-R | T02 | LUNG-LUL | Lung, left upper lobe | LD | MEASURED | 25 |   | O. Murray | 1 | LOCKED | 2025-08-30 |
| 101-002 | W06 | T01 | LIV6 | Liver, segment VI | LD | MEASURED | 28 |   | O. Murray | 1 | LOCKED | 2025-10-24 |
| 101-002 | W06 | T02 | LUNG-LUL | Lung, left upper lobe | LD | MEASURED | 20 |   | O. Murray | 1 | LOCKED | 2025-10-24 |
| 101-002 | W12 | T01 | LIV6 | Liver, segment VI | LD | MEASURED | 27 |   | O. Murray | 1 | LOCKED | 2025-11-27 |
| 101-002 | W12 | T02 | LUNG-LUL | Lung, left upper lobe | LD | MEASURED | 20 |   | O. Murray | 1 | LOCKED | 2025-11-27 |
| 101-002 | W18 | T01 | LIV6 | Liver, segment VI | LD | MEASURED | 27 |   | O. Murray | 1 | LOCKED | 2026-01-10 |
| 101-002 | W18 | T02 | LUNG-LUL | Lung, left upper lobe | LD | MEASURED | 19 |   | O. Murray | 1 | LOCKED | 2026-01-10 |
| 101-002 | W24 | T01 | LIV6 | Liver, segment VI | LD | MEASURED | 28 |   | O. Murray | 1 | LOCKED | 2026-02-25 |
| 101-002 | W24 | T02 | LUNG-LUL | Lung, left upper lobe | LD | MEASURED | 20 |   | O. Murray | 1 | LOCKED | 2026-02-25 |
| 101-003 | SCR | T01 | LN-PELV-L | Lymph node, left pelvic | SAX | MEASURED | 22 |   | T. Bergstrom | 1 | LOCKED | 2025-09-18 |
| 101-003 | SCR | T02 | LUNG-RUL | Lung, right upper lobe | LD | MEASURED | 18 |   | T. Bergstrom | 1 | LOCKED | 2025-09-18 |
| 101-003 | W06 | T01 | LN-PELV-L | Lymph node, left pelvic | SAX | MEASURED | 14 |   | T. Bergstrom | 1 | LOCKED | 2025-11-09 |
| 101-003 | W06 | T02 | LUNG-RUL | Lung, right upper lobe | LD | MEASURED | 8 |   | T. Bergstrom | 1 | LOCKED | 2025-11-09 |
| 101-003 | W12 | T01 | LN-PELV-L | Lymph node, left pelvic | SAX | MEASURED | 9 |   | T. Bergstrom | 1 | LOCKED | 2025-12-21 |
| 101-003 | W12 | T02 | LUNG-RUL | Lung, right upper lobe | LD | ABSENT |   |   | T. Bergstrom | 1 | LOCKED | 2025-12-21 |
| 101-003 | W18 | T01 | LN-PELV-L | Lymph node, left pelvic | SAX | MEASURED | 8 |   | T. Bergstrom | 1 | LOCKED | 2026-02-05 |
| 101-003 | W18 | T02 | LUNG-RUL | Lung, right upper lobe | LD | ABSENT |   |   | T. Bergstrom | 1 | LOCKED | 2026-02-05 |
| 101-003 | W24 | T01 | LN-PELV-L | Lymph node, left pelvic | SAX | MEASURED | 8 |   | T. Bergstrom | 1 | LOCKED | 2026-03-17 |
| 101-003 | W24 | T02 | LUNG-RUL | Lung, right upper lobe | LD | ABSENT |   |   | T. Bergstrom | 1 | LOCKED | 2026-03-17 |
| 101-003 | W33 | T01 | LN-PELV-L | Lymph node, left pelvic | SAX | MEASURED | 8 |   | T. Bergstrom | 1 | LOCKED | 2026-05-17 |
| 101-003 | W33 | T02 | LUNG-RUL | Lung, right upper lobe | LD | ABSENT |   |   | T. Bergstrom | 1 | LOCKED | 2026-05-17 |
| 101-003 | W42 | T01 | LN-PELV-L | Lymph node, left pelvic | SAX | MEASURED | 7 |   | T. Bergstrom | 1 | LOCKED | 2026-07-19 |
| 101-003 | W42 | T02 | LUNG-RUL | Lung, right upper lobe | LD | ABSENT |   |   | T. Bergstrom | 1 | LOCKED | 2026-07-19 |
| 101-004 | SCR | T01 | LIV8 | Liver, segment VIII | LD | MEASURED | 57 |   | O. Murray | 1 | LOCKED | 2025-10-09 |
| 101-004 | SCR | T02 | LN-RETRO | Lymph node, retroperitoneal | SAX | MEASURED | 28 |   | O. Murray | 1 | LOCKED | 2025-10-09 |
| 101-005 | SCR | T01 | BLAD | Bladder bed | LD | MEASURED | 39 |   | O. Murray | 1 | LOCKED | 2025-11-09 |
| 101-005 | SCR | T02 | LN-PELV-R | Lymph node, right pelvic | SAX | MEASURED | 25 |   | O. Murray | 1 | LOCKED | 2025-11-09 |
| 101-005 | W06 | T01 | BLAD | Bladder bed | LD | MEASURED | 37 |   | O. Murray | 1 | LOCKED | 2026-01-02 |
| 101-005 | W06 | T02 | LN-PELV-R | Lymph node, right pelvic | SAX | MEASURED | 23 |   | O. Murray | 1 | LOCKED | 2026-01-02 |
| 101-005 | W12 | T01 | BLAD | Bladder bed | LD | MEASURED | 35 |   | O. Murray | 1 | LOCKED | 2026-02-09 |
| 101-005 | W12 | T02 | LN-PELV-R | Lymph node, right pelvic | SAX | MEASURED | 23 |   | O. Murray | 1 | LOCKED | 2026-02-09 |
| 101-005 | W18 | T01 | BLAD | Bladder bed | LD | MEASURED | 26 |   | O. Murray | 1 | LOCKED | 2026-03-26 |
| 101-005 | W18 | T02 | LN-PELV-R | Lymph node, right pelvic | SAX | MEASURED | 17 |   | O. Murray | 1 | LOCKED | 2026-03-26 |
| 101-005 | W24 | T01 | BLAD | Bladder bed | LD | MEASURED | 24 |   | O. Murray | 1 | LOCKED | 2026-05-03 |
| 101-005 | W24 | T02 | LN-PELV-R | Lymph node, right pelvic | SAX | MEASURED | 16 |   | O. Murray | 1 | LOCKED | 2026-05-03 |
| 101-006 | SCR | T01 | LUNG-RLL | Lung, right lower lobe | LD | MEASURED | 28 |   | O. Murray | 1 | LOCKED | 2025-12-04 |
| 101-006 | SCR | T02 | LUNG-LUL | Lung, left upper lobe | LD | MEASURED | 12 |   | O. Murray | 1 | LOCKED | 2025-12-04 |
| 101-006 | W06 | T01 | LUNG-RLL | Lung, right lower lobe | LD | MEASURED | 25 |   | O. Murray | 1 | LOCKED | 2026-01-28 |
| 101-006 | W06 | T02 | LUNG-LUL | Lung, left upper lobe | LD | MEASURED | 8 |   | O. Murray | 1 | LOCKED | 2026-01-28 |
| 101-006 | W12 | T01 | LUNG-RLL | Lung, right lower lobe | LD | MEASURED | 24 |   | O. Murray | 1 | LOCKED | 2026-03-11 |
| 101-006 | W12 | T02 | LUNG-LUL | Lung, left upper lobe | LD | TSTM |   | Seen, too small to measure reliably | O. Murray | 1 | LOCKED | 2026-03-11 |
| 101-006 | W18 | T01 | LUNG-RLL | Lung, right lower lobe | LD | MEASURED | 24 |   | O. Murray | 1 | LOCKED | 2026-04-22 |
| 101-006 | W18 | T02 | LUNG-LUL | Lung, left upper lobe | LD | TSTM |   | Seen, too small to measure reliably | O. Murray | 1 | LOCKED | 2026-04-22 |
| 101-006 | W24 | T01 | LUNG-RLL | Lung, right lower lobe | LD | MEASURED | 25 |   | O. Murray | 1 | LOCKED | 2026-06-01 |

… (284 more rows in the original file)
