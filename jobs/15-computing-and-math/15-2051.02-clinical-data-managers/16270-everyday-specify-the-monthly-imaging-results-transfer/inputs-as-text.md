# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-05-07\_Berry\_OE\_transfer\_questions.eml

[Open the file](inputs/2026-05-07_Berry_OE_transfer_questions.eml) · email, 3 KB

```
From: Fatima Berry <fberry@tidemarkclinresearch.com>
To: Cheyenne Bell <cbell@coralwayreading.com>
Cc: Maxine Mendoza <mmendoza@coralwayreading.com>
Date: Thu, 07 May 2026 15:22:08 -0400
Subject: RE: HVO-214-201 OE transfer, questions on DTS v1.0

Hi Cheyenne,

Answers below under each question. We treat this email as an addition to DTS v1.0. I will fold it into v1.1 later, nothing here changes the layout.

Fatima

Fatima Berry
Senior Clinical Data Manager
Tidemark Clinical Research


> 1. Unscheduled visits. How do you want n.01, n.02 worked out?

n is the VISITNUM of the latest scheduled visit that took place on or before the unscheduled date, going by image dates. If OCT and photos for a scheduled visit were taken on different days, use the earlier one. Then number the unscheduled dates after that visit 01, 02 and so on in date order. Everything taken on one date shares one number, both eyes, OCT and photos.

Please number from every image set you have on file for the subject, whether or not grading is finished. Leave out only sets you cancelled as logged in error. That way a visit does not change from 3.02 to 3.01 because an earlier one is still being graded. If images turn up late and the numbers do have to shift, that is fine.

> 2. When a site resubmits images, do you want the old result until the new one is graded?

No. Once a set is superseded we do not want it, even if it was final and even if we have had it before. Send the replacement when it is final. Until then nothing for that eye and visit.

> 3. Screen failures?

Yes, send them. STUDYEYE is empty for them.

> 4. Is the cutoff on image date or grading date?

Grading. A set goes in if it became final on or before the cutoff date, end of day your time, and is still final when you run the program.

> 5. Our reasons for an ungradable set do not match your list word for word. OK to map as follows?
>    Patient motion or poor fixation = PATIENT MOTION
>    Scan or photo off center = DECENTERED
>    Wrong scan or photo protocol = INCORRECT IMAGING PROTOCOL
>    Image file damaged = IMAGE FILE ERROR
>    Media opacity and Other as they are

Yes, all fine.

> 6. The file is cumulative. Do you need to know what changed since last month?

Yes please. With each production file after the first, list in your delivery email any record that is gone or has a different result, reason or VISITNUM compared with the last production file. New records do not need to be listed. The list does not have to be in a set format.

> 7. Test file with real data or dummy data?

Real data, cutoff 30 April, all sites.
```

## 2026-05-11\_Jensen\_what\_I\_need\_in\_the\_spec.eml

[Open the file](inputs/2026-05-11_Jensen_what_I_need_in_the_spec.eml) · email, 2 KB

```
From: Andre Jensen <ajensen@coralwayreading.com>
To: Cheyenne Bell <cbell@coralwayreading.com>
Cc: Maxine Mendoza <mmendoza@coralwayreading.com>
Date: Mon, 11 May 2026 09:06:41 -0400
Subject: Halvorsen transfer program, what I need in the spec

Cheyenne,

Maxine has me down for the Halvorsen transfer program from Monday the 18th. I have three days for it. I will work from your spec only. I won't be reading the charter or the sponsor's documents, so any rule or code list I need has to be in there.

How it will run, for your run section:

- Python 3.12 on CWR-APP1, started by hand from the command line by you or Cynthia. Not scheduled.
- Reads GradeTrack through the gt_read login. Read only. I can't add tables or columns for this.
- Writes to \\cwr-fs1\transfers\HVO201\out. Logs go to \\cwr-fs1\transfers\HVO201\log.
- After you upload, you move the files to \\cwr-fs1\transfers\HVO201\sent, same as for the other studies. If the program has to look at last month's file, that is where it is.

Questions the spec should settle:

1. What do I ask for at the command line?
2. Which image sets and which reads do I pick up, and which do I leave?
3. Where does every output column come from, and what goes in it when the source is null?
4. What do I do if something is wrong with one set? Skip it, or stop?
5. What numbers should I get? I can run against the live database with a cutoff of 30 April, but it moves every day, so I will load Cynthia's 8 May extract into a test schema and check against that. Give me the total, the count per test, and some single sets with the answer, including the awkward ones.

On the last study I had to come back to you about rounding. Python rounds 412.5 down to 412 unless I tell it otherwise, so please write down what you want.

Andre
```

## CWR-FRM-012\_Program\_Specification\_template.docx

[Open the file](inputs/CWR-FRM-012_Program_Specification_template.docx) · Word document, 38 KB

| **Spec number**      |     |
|----------------------|-----|
| **Program name**     |     |
| **Study or project** |     |
| **Written by**       |     |
| **Programmer**       |     |
| **Version and date** |     |

##### Revision history

| **Version** | **Date** | **Author** | **Change** |
|-------------|----------|------------|------------|
|             |          |            |            |
|             |          |            |            |

##### Approval

| **Role**                         | **Name** | **Signature** | **Date** |
|----------------------------------|----------|---------------|----------|
| Director of Operations           |          |               |          |
| Medical Director (grading rules) |          |               |          |

#### 1. Purpose

*\[What the program does and who uses the output.\]*

#### 2. Reference documents

*\[Title, version, date.\]*

#### 3. How the program runs

*\[Where, by whom, inputs at start, folders.\]*

#### 4. Source data

*\[Tables and columns used, and how they join.\]*

#### 5. Record selection

*\[What goes in and what stays out.\]*

#### 6. Processing rules

*\[Number each rule so test cases can point to it.\]*

#### 7. Output layout and field mapping

*\[One row per output column: source, rule, value when empty.\]*

#### 8. Code lists

*\[Source code to output value.\]*

#### 9. Output files

*\[Names, format, order.\]*

#### 10. Checks, errors and log

*\[What the program checks and what it does when a check fails.\]*

#### 11. Test cases and expected results

*\[Data used, expected numbers, rule tested.\]*

#### 12. Open items

*\[Question, owner, date needed. Write "None" if there are none.\]*

## GradeTrack\_Data\_Dictionary\_v3.4.xlsx

[Open the file](inputs/GradeTrack_Data_Dictionary_v3.4.xlsx) · Excel workbook, 12 KB

**Sheet: Tables**

| Table | One row per | Primary key | Joins to | Notes |
|---|---|---|---|---|
| SUBJECT | Subject in a study | subj\_key | - | Holds every study we read. Filter on study\_cd. Halvorsen HVO-214-201 is study\_cd HVO201. |
| IMAGE\_SET | Submission of images: one subject, visit, modality and eye | set\_id | SUBJECT on subj\_key | A site resubmission is a new IMAGE\_SET row. The old row is kept and points to the new one in superseded\_by. |
| GRADE | Read of an image set by one reader | grade\_id | IMAGE\_SET on set\_id | OCT and fundus photo reads share this table. Columns for the other modality are null. |
| Server | cwr-db1, PostgreSQL 14, database gradetrack, schema gt |   |   |   |
| Read-only login | gt\_read (password held by Andre Jensen) |   |   |   |
| Time stamps | timestamp without time zone, Miami local time |   |   |   |
| Deletes | Rows are never deleted. Use the status columns. |   |   |   |
| Dictionary version | 3.4, 20 Feb 2026 |   |   |   |

**Sheet: Columns**

| Table | Column | Type | Null allowed | Description |
|---|---|---|---|---|
| SUBJECT | subj\_key | integer | N | Internal key. Not a subject number and never sent out. |
| SUBJECT | study\_cd | varchar(8) | N | Study code, see Codes |
| SUBJECT | site\_no | smallint | N | Site number as an integer, no leading zeros. 999 is our training site. |
| SUBJECT | subj\_no | smallint | N | Subject number within site, as an integer, no leading zeros |
| SUBJECT | study\_eye | char(2) | Y | OD or OS. Null until the study eye is assigned; stays null for screen failures. |
| SUBJECT | subj\_status | varchar(10) | N | See Codes |
| SUBJECT | is\_test | char(1) | N | Y = training or demo subject, not a real person. N = real subject. |
| SUBJECT | enrolled\_dt | date | Y | Date of the baseline visit |
| IMAGE\_SET | set\_id | char(8) | N | Accession number, A + 7 digits. Assigned at intake across all studies, so there are gaps within a study. |
| IMAGE\_SET | subj\_key | integer | N | To SUBJECT |
| IMAGE\_SET | visit\_cd | varchar(4) | N | See Codes |
| IMAGE\_SET | modality | varchar(4) | N | OCT or CFP |
| IMAGE\_SET | eye | char(2) | N | OD = right eye, OS = left eye |
| IMAGE\_SET | acq\_dt | date | N | Date the images were taken at the site. OCT and CFP for one visit may be taken on different days. |
| IMAGE\_SET | recv\_dt | date | N | Date received at intake |
| IMAGE\_SET | device\_cd | varchar(6) | N | See Codes |
| IMAGE\_SET | set\_status | varchar(12) | N | See Codes |
| IMAGE\_SET | final\_ts | timestamp | Y | Set by the system when the last required read is locked. Kept if the set is later superseded. Cleared if a final set is reopened. |
| IMAGE\_SET | superseded\_by | char(8) | Y | set\_id of the replacement. Filled only when set\_status = SUPERSEDED. |
| IMAGE\_SET | qc\_comment | varchar(250) | Y | Intake free text. Internal. |
| GRADE | grade\_id | integer | N | Assigned when the read is saved |
| GRADE | set\_id | char(8) | N | To IMAGE\_SET |
| GRADE | reader\_init | char(2) | N | Reader initials. Internal. |
| GRADE | grade\_role | varchar(3) | N | See Codes |
| GRADE | grade\_status | varchar(6) | N | See Codes |
| GRADE | locked\_ts | timestamp | Y | When the reader locked the read. Null for a draft. |
| GRADE | gradable\_yn | char(1) | N | N = reader could not grade the set at all; all result columns are then null |
| GRADE | ungr\_reason\_cd | smallint | Y | Filled only when gradable\_yn = N. See Codes. |
| GRADE | cst\_um | smallint | Y | OCT. Central subfield thickness, micrometers. -1 = set is gradable but this could not be measured. |
| GRADE | tmv\_mm3 | numeric(5,2) | Y | OCT. Total macular volume, cubic mm. -1.00 = set is gradable but this could not be measured. |
| GRADE | irf\_cd | smallint | Y | OCT. Intraretinal fluid. See Codes. |
| GRADE | srf\_cd | smallint | Y | OCT. Subretinal fluid. See Codes. |
| GRADE | ez\_cd | smallint | Y | OCT. Ellipsoid zone in the central subfield. See Codes. |
| GRADE | drss\_cd | smallint | Y | CFP. Diabetic retinopathy severity level. See Codes. |
| GRADE | comment\_txt | varchar(250) | Y | Reader free text. Internal. |

**Sheet: Codes**

| Column | Code | Meaning | Notes |
|---|---|---|---|
| study\_cd | HVO201 | Halvorsen HVO-214-201 |   |
| study\_cd | (others) | Other studies, not listed here |   |
| subj\_status | SCREENING | In screening |   |
| subj\_status | ACTIVE | On study |   |
| subj\_status | SCRNFAIL | Screen failure |   |
| subj\_status | WITHDRAWN | Left the study early |   |
| subj\_status | COMPLETED | Completed the study |   |
| visit\_cd | SCR | Screening |   |
| visit\_cd | BL | Baseline (Day 1) |   |
| visit\_cd | W04 | Week 4 |   |
| visit\_cd | W08 | Week 8 |   |
| visit\_cd | W12 | Week 12 |   |
| visit\_cd | W24 | Week 24 |   |
| visit\_cd | ET | Early termination |   |
| visit\_cd | UNS | Unscheduled | Every unscheduled visit gets this one code. Tell them apart by acq\_dt. |
| modality | OCT | Spectral-domain OCT macular volume |   |
| modality | CFP | Color fundus photographs, 7-field or wide-field |   |
| device\_cd | SPEC | Heidelberg Spectralis | OCT |
| device\_cd | CIR5 | Zeiss Cirrus HD-OCT 5000 | OCT |
| device\_cd | CIR6 | Zeiss Cirrus HD-OCT 6000 | OCT |
| device\_cd | TRC50 | Topcon TRC-50DX | CFP |
| device\_cd | FF450 | Zeiss FF 450plus | CFP |
| device\_cd | CLAR | Zeiss Clarus 500 | CFP |
| device\_cd | STRAT | Zeiss Stratus | Retired 2019, old studies only |
| set\_status | RECEIVED | Logged at intake, not yet assigned |   |
| set\_status | QC\_HOLD | Intake problem, waiting on site |   |
| set\_status | IN\_GRADING | Assigned, first or second read not locked |   |
| set\_status | PEND\_ADJ | Both reads locked, waiting for the adjudicator |   |
| set\_status | FINAL | All required reads locked | Only one FINAL set is allowed per subject, visit date, modality and eye |
| set\_status | SUPERSEDED | Replaced by a resubmission | Reads stay in GRADE |
| set\_status | CANCELLED | Logged in error | Never graded |
| grade\_role | R1 | Reader 1 |   |
| grade\_role | R2 | Reader 2 |   |
| grade\_role | ADJ | Adjudicator | Holds only the items sent to adjudication, other items null. Holds every item when the readers split on gradability. |
| grade\_role | RPT | Masked repeat read | Added v3.2. Reader consistency check only, never a study result. |
| grade\_status | DRAFT | Saved, not locked |   |
| grade\_status | LOCKED | Locked by the reader | At most one LOCKED row per set for each of R1, R2 and ADJ |
| grade\_status | VOID | Unlocked and replaced by a new row | Old values kept for the audit trail |
| ungr\_reason\_cd | 1 | Media opacity |   |
| ungr\_reason\_cd | 2 | Patient motion or poor fixation |   |
| ungr\_reason\_cd | 3 | Scan or photo off center |   |
| ungr\_reason\_cd | 4 | Wrong scan or photo protocol |   |
| ungr\_reason\_cd | 5 | Image file damaged |   |
| ungr\_reason\_cd | 9 | Other |   |
| irf\_cd | 0 | Absent |   |
| irf\_cd | 1 | Questionable |   |
| irf\_cd | 2 | Present |   |
| irf\_cd | 8 | Cannot grade |   |
| srf\_cd | 0 | Absent |   |
| srf\_cd | 1 | Questionable |   |
| srf\_cd | 2 | Present |   |
| srf\_cd | 8 | Cannot grade |   |
| ez\_cd | 0 | Intact |   |
| ez\_cd | 1 | Disrupted |   |
| ez\_cd | 2 | Absent |   |
| ez\_cd | 8 | Cannot grade |   |
| drss\_cd | 10 | No retinopathy |   |
| drss\_cd | 20 | Microaneurysms only |   |
| drss\_cd | 35 | Mild NPDR |   |

… (10 more rows in the original file)

**Sheet: Changes**

| Version | Date | Who | Change |
|---|---|---|---|
| 3.4 | 2026-02-20 | A. Jensen | Added device CLAR. Corrected the note on final\_ts. |
| 3.3 | 2025-09-29 | A. Jensen | Added study HVO201. ez\_cd added to GRADE. |
| 3.2 | 2024-11-06 | A. Jensen | Added grade\_role RPT. Status ARCHIVED dropped, no rows use it. |
| 3.1 | 2023-05-15 | A. Jensen | superseded\_by added. Before this, resubmissions were noted in qc\_comment. |
| 3.0 | 2022-08-01 | M. Mendoza | Moved from Access to PostgreSQL. |

## GradeTrack\_extract\_HVO201\_2026-05-08.xlsx

[Open the file](inputs/GradeTrack_extract_HVO201_2026-05-08.xlsx) · Excel workbook, 40 KB

**Sheet: SUBJECT**

| subj\_key | study\_cd | site\_no | subj\_no | study\_eye | subj\_status | is\_test | enrolled\_dt |
|---|---|---|---|---|---|---|---|
| 2301 | HVO201 | 4 | 2 | OD | COMPLETED | N | 2025-11-05 |
| 2305 | HVO201 | 4 | 5 | OS | ACTIVE | N | 2026-01-07 |
| 2307 | HVO201 | 4 | 9 | OS | ACTIVE | N | 2026-03-30 |
| 2311 | HVO201 | 11 | 1 | OD | ACTIVE | N | 2025-12-02 |
| 2313 | HVO201 | 11 | 3 |   | SCRNFAIL | N |   |
| 2317 | HVO201 | 11 | 7 | OS | ACTIVE | N | 2026-01-14 |
| 2319 | HVO201 | 12 | 2 | OD | WITHDRAWN | N | 2026-01-20 |
| 2323 | HVO201 | 12 | 4 | OD | ACTIVE | N | 2026-01-28 |
| 2325 | HVO201 | 12 | 6 | OS | ACTIVE | N | 2026-02-11 |
| 2329 | HVO201 | 17 | 1 | OS | ACTIVE | N | 2025-12-09 |
| 2331 | HVO201 | 17 | 3 | OD | ACTIVE | N | 2026-02-03 |
| 2335 | HVO201 | 17 | 8 |   | SCRNFAIL | N |   |
| 2337 | HVO201 | 23 | 1 | OD | ACTIVE | N | 2026-02-18 |
| 2341 | HVO201 | 23 | 2 | OS | ACTIVE | N | 2026-03-04 |
| 2343 | HVO201 | 23 | 5 | OD | ACTIVE | N | 2026-04-15 |
| 2347 | HVO201 | 999 | 1 | OD | ACTIVE | Y | 2025-11-12 |

**Sheet: IMAGE\_SET**

| set\_id | subj\_key | visit\_cd | modality | eye | acq\_dt | recv\_dt | device\_cd | set\_status | final\_ts | superseded\_by | qc\_comment |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A0048123 | 2301 | SCR | OCT | OS | 2025-10-27 | 2025-10-28 | SPEC | FINAL | 2025-11-12 14:03 |   |   |
| A0048127 | 2301 | SCR | CFP | OD | 2025-10-27 | 2025-10-30 | TRC50 | FINAL | 2025-11-06 13:06 |   |   |
| A0048136 | 2301 | SCR | CFP | OS | 2025-10-27 | 2025-10-30 | TRC50 | FINAL | 2025-11-12 12:37 |   |   |
| A0048143 | 2301 | SCR | OCT | OD | 2025-10-27 | 2025-10-30 | SPEC | FINAL | 2025-11-05 14:35 |   |   |
| A0048144 | 2347 | SCR | CFP | OS | 2025-10-31 | 2025-11-03 | CLAR | FINAL | 2025-11-11 12:13 |   |   |
| A0048151 | 2347 | SCR | OCT | OD | 2025-10-31 | 2025-11-03 | SPEC | FINAL | 2025-11-11 11:30 |   |   |
| A0048160 | 2347 | SCR | OCT | OS | 2025-10-31 | 2025-11-03 | SPEC | FINAL | 2025-11-18 10:27 |   |   |
| A0048167 | 2347 | SCR | CFP | OD | 2025-10-31 | 2025-11-05 | CLAR | FINAL | 2025-11-24 15:24 |   |   |
| A0048168 | 2301 | BL | OCT | OS | 2025-11-05 | 2025-11-06 | SPEC | FINAL | 2025-11-13 08:11 |   |   |
| A0048170 | 2301 | BL | OCT | OD | 2025-11-05 | 2025-11-10 | SPEC | FINAL | 2025-11-18 11:43 |   |   |
| A0048175 | 2347 | BL | OCT | OD | 2025-11-12 | 2025-11-14 | SPEC | FINAL | 2025-12-02 12:16 |   |   |
| A0048178 | 2347 | BL | OCT | OS | 2025-11-12 | 2025-11-17 | SPEC | FINAL | 2025-12-01 11:24 |   |   |
| A0048180 | 2311 | SCR | OCT | OD | 2025-11-18 | 2025-11-19 | CIR5 | FINAL | 2025-11-26 16:48 |   |   |
| A0048185 | 2311 | SCR | CFP | OS | 2025-11-18 | 2025-11-20 | FF450 | FINAL | 2025-12-02 09:05 |   |   |
| A0048193 | 2311 | SCR | OCT | OS | 2025-11-18 | 2025-11-20 | CIR5 | FINAL | 2025-12-04 13:01 |   |   |
| A0048194 | 2311 | SCR | CFP | OD | 2025-11-18 | 2025-11-21 | FF450 | FINAL | 2025-12-05 16:05 |   |   |
| A0048196 | 2329 | SCR | CFP | OS | 2025-12-01 | 2025-12-02 | CLAR | FINAL | 2025-12-15 11:18 |   |   |
| A0048198 | 2329 | SCR | OCT | OD | 2025-12-01 | 2025-12-02 | SPEC | FINAL | 2025-12-08 11:21 |   |   |
| A0048207 | 2311 | BL | OCT | OD | 2025-12-02 | 2025-12-03 | CIR5 | FINAL | 2025-12-11 12:19 |   |   |
| A0048213 | 2329 | SCR | CFP | OD | 2025-12-01 | 2025-12-03 | CLAR | FINAL | 2025-12-12 16:57 |   |   |
| A0048216 | 2329 | SCR | OCT | OS | 2025-12-01 | 2025-12-03 | SPEC | FINAL | 2025-12-15 16:19 |   |   |
| A0048223 | 2311 | BL | OCT | OS | 2025-12-02 | 2025-12-04 | CIR5 | FINAL | 2025-12-11 09:01 |   |   |
| A0048232 | 2301 | W04 | OCT | OD | 2025-12-04 | 2025-12-09 | SPEC | FINAL | 2025-12-17 12:15 |   |   |
| A0048235 | 2301 | W04 | OCT | OS | 2025-12-04 | 2025-12-09 | SPEC | FINAL | 2025-12-29 08:35 |   |   |
| A0048239 | 2329 | BL | OCT | OD | 2025-12-09 | 2025-12-12 | SPEC | FINAL | 2025-12-22 10:53 |   |   |
| A0048248 | 2329 | BL | OCT | OS | 2025-12-09 | 2025-12-12 | SPEC | FINAL | 2025-12-22 13:24 |   |   |
| A0048249 | 2311 | UNS | CFP | OD | 2025-12-15 | 2025-12-17 | FF450 | FINAL | 2025-12-23 16:30 |   |   |
| A0048256 | 2311 | UNS | OCT | OD | 2025-12-15 | 2025-12-18 | CIR5 | FINAL | 2025-12-29 16:12 |   |   |
| A0048259 | 2305 | SCR | CFP | OD | 2025-12-22 | 2025-12-23 | TRC50 | FINAL | 2026-01-05 14:46 |   |   |
| A0048260 | 2305 | SCR | OCT | OD | 2025-12-22 | 2025-12-23 | SPEC | FINAL | 2026-01-05 16:30 |   |   |
| A0048269 | 2305 | SCR | OCT | OS | 2025-12-22 | 2025-12-23 | SPEC | FINAL | 2026-01-05 11:21 |   |   |
| A0048272 | 2305 | SCR | CFP | OS | 2025-12-22 | 2025-12-24 | TRC50 | FINAL | 2026-01-15 11:09 |   |   |
| A0048275 | 2317 | SCR | OCT | OS | 2025-12-29 | 2025-12-30 | CIR5 | FINAL | 2026-01-09 15:06 |   |   |
| A0048277 | 2301 | W08 | OCT | OD | 2025-12-30 | 2025-12-31 | SPEC | FINAL | 2026-01-14 10:52 |   |   |
| A0048283 | 2317 | SCR | CFP | OS | 2025-12-29 | 2025-12-31 | FF450 | FINAL | 2026-01-09 13:20 |   |   |
| A0048290 | 2301 | W08 | OCT | OS | 2025-12-30 | 2026-01-02 | SPEC | FINAL | 2026-01-14 16:28 |   |   |
| A0048291 | 2311 | W04 | OCT | OD | 2025-12-29 | 2026-01-02 | CIR5 | FINAL | 2026-01-13 11:05 |   |   |
| A0048294 | 2311 | W04 | OCT | OS | 2025-12-29 | 2026-01-02 | CIR5 | FINAL | 2026-01-07 14:28 |   |   |
| A0048298 | 2313 | SCR | CFP | OD | 2025-12-31 | 2026-01-02 | FF450 | FINAL | 2026-01-12 09:22 |   |   |
| A0048302 | 2317 | SCR | CFP | OD | 2025-12-29 | 2026-01-02 | FF450 | FINAL | 2026-01-09 14:28 |   |   |
| A0048305 | 2317 | SCR | OCT | OD | 2025-12-29 | 2026-01-02 | CIR5 | FINAL | 2026-01-14 12:37 |   |   |
| A0048311 | 2313 | SCR | CFP | OS | 2025-12-31 | 2026-01-06 | FF450 | FINAL | 2026-01-14 08:47 |   |   |
| A0048315 | 2313 | SCR | OCT | OD | 2025-12-31 | 2026-01-06 | CIR5 | FINAL | 2026-01-15 15:40 |   |   |
| A0048316 | 2313 | SCR | OCT | OS | 2025-12-31 | 2026-01-06 | CIR5 | FINAL | 2026-01-21 13:58 |   |   |
| A0048318 | 2319 | SCR | OCT | OD | 2026-01-05 | 2026-01-06 | CIR6 | FINAL | 2026-01-08 13:06 |   |   |
| A0048323 | 2319 | SCR | OCT | OS | 2026-01-05 | 2026-01-06 | CIR6 | FINAL | 2026-01-16 08:05 |   |   |
| A0048326 | 2319 | SCR | CFP | OS | 2026-01-05 | 2026-01-07 | CLAR | FINAL | 2026-01-26 08:55 |   |   |
| A0048334 | 2319 | SCR | CFP | OD | 2026-01-05 | 2026-01-08 | CLAR | FINAL | 2026-01-16 09:34 |   |   |
| A0048341 | 2305 | BL | OCT | OD | 2026-01-07 | 2026-01-12 | SPEC | FINAL | 2026-01-21 14:21 |   |   |
| A0048348 | 2305 | BL | OCT | OS | 2026-01-07 | 2026-01-12 | SPEC | FINAL | 2026-01-23 09:11 |   |   |
| A0048350 | 2329 | W04 | OCT | OD | 2026-01-08 | 2026-01-12 | SPEC | FINAL | 2026-01-21 14:05 |   |   |
| A0048359 | 2329 | W04 | OCT | OS | 2026-01-08 | 2026-01-13 | SPEC | FINAL | 2026-01-21 14:12 |   |   |
| A0048365 | 2317 | BL | OCT | OD | 2026-01-14 | 2026-01-16 | CIR5 | FINAL | 2026-01-23 14:53 |   |   |
| A0048368 | 2317 | BL | OCT | OS | 2026-01-14 | 2026-01-16 | CIR5 | FINAL | 2026-01-29 11:00 |   |   |
| A0048372 | 2323 | SCR | CFP | OS | 2026-01-16 | 2026-01-21 | CLAR | FINAL | 2026-01-27 14:24 |   |   |
| A0048374 | 2323 | SCR | OCT | OD | 2026-01-16 | 2026-01-21 | CIR6 | FINAL | 2026-01-29 10:25 |   |   |
| A0048377 | 2323 | SCR | OCT | OS | 2026-01-16 | 2026-01-21 | CIR6 | FINAL | 2026-01-26 12:08 |   |   |
| A0048384 | 2319 | BL | OCT | OD | 2026-01-20 | 2026-01-22 | CIR6 | FINAL | 2026-02-02 12:02 |   |   |
| A0048392 | 2323 | SCR | CFP | OD | 2026-01-16 | 2026-01-22 | CLAR | FINAL | 2026-02-02 15:56 |   |   |

… (121 more rows in the original file)

**Sheet: GRADE**

| grade\_id | set\_id | reader\_init | grade\_role | grade\_status | locked\_ts | gradable\_yn | ungr\_reason\_cd | cst\_um | tmv\_mm3 | irf\_cd | srf\_cd | ez\_cd | drss\_cd | comment\_txt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 151234 | A0048123 | JK | R1 | LOCKED | 2025-11-03 16:24 | Y |   | 261 | 7.98 | 2 | 0 | 0 |   |   |
| 151244 | A0048143 | TG | R2 | LOCKED | 2025-11-04 09:23 | Y |   | 434 | 10.08 | 2 | 0 | 1 |   |   |
| 151249 | A0048143 | OM | R1 | LOCKED | 2025-11-05 14:35 | Y |   | 441 | 10.13 | 2 | 0 | 1 |   |   |
| 151259 | A0048123 | OM | R2 | LOCKED | 2025-11-05 16:48 | Y |   | 254 | 7.91 | 2 | 1 | 0 |   |   |
| 151269 | A0048127 | TG | R1 | LOCKED | 2025-11-06 09:47 | Y |   |   |   |   |   |   | 61 |   |
| 151271 | A0048136 | JK | R1 | LOCKED | 2025-11-06 10:08 | Y |   |   |   |   |   |   | 53 |   |
| 151280 | A0048127 | JK | R2 | LOCKED | 2025-11-06 13:05 | Y |   |   |   |   |   |   | 61 |   |
| 151282 | A0048136 | TG | R2 | LOCKED | 2025-11-07 08:58 | Y |   |   |   |   |   |   | 47 |   |
| 151283 | A0048167 | TG | R1 | LOCKED | 2025-11-07 12:39 | Y |   |   |   |   |   |   | 47 |   |
| 151292 | A0048144 | JK | R2 | LOCKED | 2025-11-10 12:15 | Y |   |   |   |   |   |   | 47 |   |
| 151295 | A0048151 | JK | R2 | LOCKED | 2025-11-11 10:12 | Y |   | 445 | 10.17 | 2 | 0 | 1 |   |   |
| 151309 | A0048151 | OM | R1 | LOCKED | 2025-11-11 11:30 | Y |   | 444 | 10.14 | 2 | 0 | 1 |   |   |
| 151310 | A0048144 | TG | R1 | LOCKED | 2025-11-11 12:13 | Y |   |   |   |   |   |   | 47 |   |
| 151323 | A0048160 | JK | R1 | LOCKED | 2025-11-11 14:03 | Y |   | 297 | 8.41 | 2 | 0 | 0 |   |   |
| 151327 | A0048136 | JW | ADJ | LOCKED | 2025-11-12 12:37 | Y |   |   |   |   |   |   | 53 |   |
| 151332 | A0048168 | OM | R1 | LOCKED | 2025-11-12 13:07 | Y |   | 256 | 8 | 2 | 0 | 0 |   |   |
| 151339 | A0048123 | JW | ADJ | LOCKED | 2025-11-12 14:03 | Y |   |   |   |   | 1 |   |   |   |
| 151352 | A0048168 | TG | R2 | LOCKED | 2025-11-13 08:11 | Y |   | 266 | 8.09 | 2 | 0 | 0 |   |   |
| 151360 | A0048160 | TG | R2 | LOCKED | 2025-11-13 16:18 | Y |   | 267 | 8.03 | 2 | 0 | 0 |   |   |
| 151374 | A0048170 | JK | R2 | LOCKED | 2025-11-14 11:43 | Y |   | 457 | 10.18 | 2 | 0 | 1 |   |   |
| 151377 | A0048167 | JK | R2 | LOCKED | 2025-11-14 13:48 | Y |   |   |   |   |   |   | 43 |   |
| 151386 | A0048160 | JW | ADJ | LOCKED | 2025-11-18 10:27 | Y |   | 265 | 8.35 |   |   |   |   |   |
| 151388 | A0048170 | OM | R1 | LOCKED | 2025-11-18 11:43 | Y |   | 437 | 10.13 | 2 | 0 | 1 |   |   |
| 151390 | A0048175 | JK | R1 | LOCKED | 2025-11-20 14:42 | Y |   | 444 | 10.15 | 2 | 2 | 0 |   |   |
| 151401 | A0048178 | JK | R2 | LOCKED | 2025-11-21 11:07 | Y |   | 304 | 8.94 | 0 | 0 | 0 |   |   |
| 151415 | A0048178 | TG | R1 | LOCKED | 2025-11-21 13:33 | Y |   | 301 | 8.48 | 0 | 0 | 0 |   |   |
| 151419 | A0048167 | JW | ADJ | LOCKED | 2025-11-24 15:23 | Y |   |   |   |   |   |   | 43 |   |
| 151427 | A0048194 | JK | R1 | LOCKED | 2025-11-25 12:49 | Y |   |   |   |   |   |   | 61 |   |
| 151434 | A0048175 | TG | R2 | LOCKED | 2025-11-26 08:30 | Y |   | 467 | 10.45 | 2 | 2 | 0 |   |   |
| 151442 | A0048193 | OM | R1 | LOCKED | 2025-11-26 10:40 | Y |   | 306 | 8.5 | 0 | 0 | 0 |   |   |
| 151452 | A0048180 | TG | R1 | LOCKED | 2025-11-26 13:06 | Y |   | 543 | 11.36 | 2 | 0 | 1 |   |   |
| 151453 | A0048185 | OM | R1 | LOCKED | 2025-11-26 16:24 | Y |   |   |   |   |   |   | 43 |   |
| 151455 | A0048180 | OM | R2 | LOCKED | 2025-11-26 16:48 | Y |   | 537 | 11.2 | 2 | 0 | 1 |   |   |
| 151459 | A0048178 | JW | ADJ | LOCKED | 2025-12-01 11:24 | Y |   |   | 8.88 |   |   |   |   |   |
| 151470 | A0048185 | TG | R2 | LOCKED | 2025-12-02 09:04 | Y |   |   |   |   |   |   | 43 |   |
| 151483 | A0048175 | JW | ADJ | LOCKED | 2025-12-02 12:16 | Y |   | 470 |   |   |   |   |   |   |
| 151490 | A0048193 | TG | R2 | LOCKED | 2025-12-04 13:01 | Y |   | 308 | 8.55 | 0 | 0 | 0 |   |   |
| 151498 | A0048196 | JK | R2 | LOCKED | 2025-12-05 11:46 | Y |   |   |   |   |   |   | 43 |   |
| 151511 | A0048198 | OM | R2 | LOCKED | 2025-12-05 13:44 | Y |   | 285 | 8.31 | 0 | 0 | 0 |   |   |
| 151523 | A0048194 | TG | R2 | LOCKED | 2025-12-05 16:05 | Y |   |   |   |   |   |   | 61 |   |
| 151527 | A0048198 | TG | R1 | LOCKED | 2025-12-08 11:21 | Y |   | 282 | 8.25 | 0 | 0 | 0 |   |   |
| 151540 | A0048196 | OM | R1 | LOCKED | 2025-12-08 11:48 | Y |   |   |   |   |   |   | 47 |   |
| 151550 | A0048216 | TG | R1 | LOCKED | 2025-12-08 12:36 | Y |   | 405 | 9.72 | 2 | 2 | 0 |   |   |
| 151557 | A0048207 | JK | R2 | LOCKED | 2025-12-09 13:50 | Y |   | 534 | 10.42 | 2 | 0 | 1 |   |   |
| 151563 | A0048223 | TG | R1 | LOCKED | 2025-12-10 14:34 | Y |   | 310 | 8.63 | 0 | 0 | 0 |   |   |
| 151568 | A0048223 | OM | R2 | LOCKED | 2025-12-11 09:01 | Y |   | 315 | 8.6 | 0 | 0 | 0 |   |   |
| 151572 | A0048216 | JK | R2 | LOCKED | 2025-12-11 11:11 | Y |   | 409 | 9.8 | 1 | 2 | 0 |   |   |
| 151577 | A0048207 | OM | R1 | LOCKED | 2025-12-11 12:19 | Y |   | 531 | 10.12 | 2 | 0 | 1 |   |   |
| 151586 | A0048213 | JK | R1 | LOCKED | 2025-12-11 14:02 | Y |   |   |   |   |   |   | 61 |   |
| 151590 | A0048213 | OM | R2 | LOCKED | 2025-12-12 16:57 | Y |   |   |   |   |   |   | 61 |   |
| 151604 | A0048196 | JW | ADJ | LOCKED | 2025-12-15 11:18 | Y |   |   |   |   |   |   | 43 |   |
| 151607 | A0048216 | JW | ADJ | LOCKED | 2025-12-15 16:19 | Y |   |   |   | 1 |   |   |   |   |
| 151621 | A0048235 | TG | R1 | LOCKED | 2025-12-17 10:52 | Y |   | 265 | 8.05 | 0 | 0 | 0 |   |   |
| 151626 | A0048232 | OM | R2 | LOCKED | 2025-12-17 11:59 | Y |   | 404 | 9.63 | 2 | 0 | 0 |   |   |
| 151636 | A0048232 | TG | R1 | LOCKED | 2025-12-17 12:15 | Y |   | 404 | 9.71 | 2 | 0 | 0 |   |   |
| 151644 | A0048248 | TG | R1 | LOCKED | 2025-12-17 15:51 | Y |   | 408 | 9.79 | 2 | 2 | 1 |   |   |
| 151645 | A0048235 | OM | R2 | LOCKED | 2025-12-19 08:18 | Y |   | 267 | 8.09 | 0 | 0 | 1 |   |   |
| 151658 | A0048239 | TG | R1 | LOCKED | 2025-12-19 10:09 | Y |   | 287 | 8.34 | 0 | 0 | 8 |   |   |
| 151668 | A0048249 | JK | R1 | LOCKED | 2025-12-19 13:47 | Y |   |   |   |   |   |   | 61 |   |

… (342 more rows in the original file)

## HVO-214-201\_DTS\_OE\_v1.0.pdf

[Open the file](inputs/HVO-214-201_DTS_OE_v1.0.pdf) · PDF, 44 KB

```
--- page 1 of 4 ---
HVO-214-201-DTS-OE v1.0   24 Apr 2026   Tidemark Clinical Research   Confidential
Page 1
External Data Transfer Specification
Ophthalmic imaging results (OE), central reading center to Tidemark
Sponsor
Halvorsen Eye Therapeutics, Inc.
Protocol
HVO-214-201, Phase 2, diabetic macular edema
Receiving party
Tidemark Clinical Research, Data Management
Sending party (vendor)
Coral Way Retina Reading Center, LLC (vendor code CWRC)
Document
HVO-214-201-DTS-OE, version 1.0, 24 Apr 2026
Tidemark contact
Fatima Berry, Senior Clinical Data Manager
Version
Date
Change
0.1
02 Mar 2026
First draft
0.2
30 Mar 2026
DRSS step (DRSSTP) added. OEEVALID added.
1.0
24 Apr 2026
Final. Agreed by F. Berry (Tidemark) and M. Mendoza (CWRC).
1. Scope
The vendor sends final central reading results for spectral-domain OCT and color fundus photographs, both eyes, all
visits. Single reader values, reader names and free-text comments are not transferred. Images that a site never
submitted are not reported in this transfer; Tidemark tracks those separately.
2. Schedule and delivery
Item
Requirement
Type
Cumulative. Each file holds every final result to date and fully replaces the last one.
Frequency
Monthly
Data cutoff
Last calendar day of the month before delivery, end of day, vendor local time
Due
10th business day of the month
Test transfer
Due 29 May 2026, data cutoff 30 Apr 2026
First production transfer
Due 12 Jun 2026, data cutoff 31 May 2026
Delivery
Tidemark SFTP, folder /HVO214201/vendor/CWRC/incoming. Data file and control file together.
Vendor emails Tidemark Data Management after upload.
3. File format
Item
Requirement
Data file name
HVO214201_CWRC_OE_<type>_<YYYYMMDD>.txt, where type is TEST or PROD and the date is the
date the file was created. A second file on the same date adds _R2 before .txt, a third _R3, and so on.
Encoding
UTF-8, no byte order mark
Delimiter
Pipe ( | ). No text qualifiers. Values must not contain a pipe or a line break.
Line end
CR LF, including after the last record
Header
First line holds the variable names in the order of section 4
Empty values
Nothing between the delimiters. Do not send NULL, NA, a period or a space.
Case
All text values in upper case, except the units in section 6
Sort order
SUBJID, VISITNUM, OELAT, OETESTCD, ascending
Unique key
SUBJID, VISITNUM, OELAT, OETESTCD

--- page 2 of 4 ---
HVO-214-201-DTS-OE v1.0   24 Apr 2026   Tidemark Clinical Research   Confidential
Page 2
4. Record layout
One record per subject, visit, eye and test. Names follow the SDTM OE domain where one exists. Tidemark derives
USUBJID and OESEQ.
#
Variable
Type
Req.
Content
1
STUDYID
Char 11
Y
Protocol number: HVO-214-201
2
DOMAIN
Char 2
Y
OE
3
SITEID
Char 3
Y
Site number, three digits with leading zeros
4
SUBJID
Char 7
Y
SITEID, hyphen, three-digit subject number with leading zeros, e.g. 099-001
5
VISITNUM
Num
Y
See section 5. Whole number for scheduled visits; two decimals for unscheduled
visits.
6
VISIT
Char 20
Y
See section 5
7
OEDTC
Char 10
Y
Date the images were taken, YYYY-MM-DD
8
OELAT
Char 5
Y
RIGHT or LEFT
9
STUDYEYE
Char 1
N
Y if OELAT is the study eye, N if it is the fellow eye. Empty if no study eye has been
assigned.
10
OECAT
Char 20
Y
OCT or FUNDUS PHOTOGRAPHY
11
OETESTCD
Char 8
Y
See section 6
12
OETEST
Char 40
Y
See section 6
13
OEORRES
Char 20
Cond.
Final result. Empty when OESTAT is NOT DONE.
14
OEORRESU
Char 3
Cond.
Unit, see section 6. Empty when there is no unit or OESTAT is NOT DONE.
15
OESTAT
Char 8
Cond.
NOT DONE when there is no result, otherwise empty
16
OEREASND
Char 40
Cond.
Reason for no result, see section 7. Empty when there is a result.
17
OEMETHOD
Char 30
Y
SD-OCT or COLOR FUNDUS PHOTOGRAPHY
18
OEEVAL
Char 20
Y
INDEPENDENT ASSESSOR
19
OEEVALID
Char 11
Y
CONSENSUS when the record comes from the two readers, ADJUDICATOR when it
comes from the adjudicator. Set record by record.
20
DEVICE
Char 30
Y
See section 8
21
OEREFID
Char 8
Y
Vendor accession number of the image set
22
GRADEDTC
Char 10
Y
Date grading of the image set became final, YYYY-MM-DD
23
TRFDTC
Char 10
Y
Date the file was created, YYYY-MM-DD
5. Visits
VISITNUM
VISIT
1
SCREENING
2
BASELINE
3
WEEK 4
4
WEEK 8
5
WEEK 12
6
WEEK 24
90
EARLY TERMINATION
n.01, n.02 ...
UNSCHEDULED, where n is the VISITNUM of the scheduled visit it follows

--- page 3 of 4 ---
HVO-214-201-DTS-OE v1.0   24 Apr 2026   Tidemark Clinical Research   Confidential
Page 3
6. Tests
OETESTCD
OETEST
Unit
Result format
CST
CENTRAL SUBFIELD THICKNESS
um
Whole number
TMV
TOTAL MACULAR VOLUME
mm3
Two decimals, always shown (9.60)
IRF
INTRARETINAL FLUID
ABSENT, QUESTIONABLE, PRESENT
SRF
SUBRETINAL FLUID
ABSENT, QUESTIONABLE, PRESENT
EZINT
ELLIPSOID ZONE INTEGRITY
INTACT, DISRUPTED, ABSENT
OCTALL
ALL OCT ASSESSMENTS
None, used only for an ungradable set
DRSSLV
DRSS LEVEL
Level number, e.g. 47
DRSSTP
DRSS STEP
Whole number 1 to 12, from the table below
CFPALL
ALL FUNDUS PHOTOGRAPHY ASSESSMENTS
None, used only for an ungradable set
DRSS step from DRSS level:
Level
10
20
35
43
47
53
61
65
71
75
81
85
Step
1
2
3
4
5
6
7
8
9
10
11
12
7. Results that are missing
Whole image set ungradable. Send one record for the set, with OETESTCD OCTALL or CFPALL, OESTAT = NOT DONE and
OEREASND from this list: MEDIA OPACITY, PATIENT MOTION, DECENTERED, INCORRECT IMAGING PROTOCOL, IMAGE
FILE ERROR, OTHER. Do not send records for the single tests.
Set gradable, one test could not be graded or measured. Send the record for that test with OESTAT = NOT DONE and
OEREASND = CANNOT GRADE. If DRSSLV cannot be graded, send DRSSLV and DRSSTP both this way.
A gradable OCT set therefore always has five records and a gradable fundus photo set always has two.
8. Devices
OECAT
DEVICE
OCT
HEIDELBERG SPECTRALIS
OCT
ZEISS CIRRUS 5000
OCT
ZEISS CIRRUS 6000
FUNDUS PHOTOGRAPHY
TOPCON TRC-50DX
FUNDUS PHOTOGRAPHY
ZEISS FF450 PLUS
FUNDUS PHOTOGRAPHY
ZEISS CLARUS 500

--- page 4 of 4 ---
HVO-214-201-DTS-OE v1.0   24 Apr 2026   Tidemark Clinical Research   Confidential
Page 4
9. Control file
Same name as the data file with extension .ctl. UTF-8, CR LF, six lines in this order:
Line
Content
FILE=
Data file name with extension
RECORDS=
Number of data records, header not counted
SUBJECTS=
Number of different SUBJID values
CUTOFF=
Data cutoff date, YYYY-MM-DD
CREATED=
Creation date and time, YYYY-MM-DDTHH:MM:SS
SHA256=
SHA-256 of the data file, lower-case hexadecimal
10. Vendor checks before sending
A file that fails any of these must not be sent. Correct the cause and create a new file.
No.
Check
1
Every required variable is filled on every record
2
The unique key is unique
3
Every coded value is on the list given in this document
4
Exactly one of OEORRES and OESTAT is filled on every record
5
OEDTC is not after GRADEDTC, and GRADEDTC is not after the data cutoff
6
CST is between 100 and 1200 um; TMV is between 4.00 and 20.00 mm3
7
RECORDS and SUBJECTS in the control file agree with the data file
11. Example records
Made-up subject, for layout only.
STUDYID|DOMAIN|SITEID|SUBJID|VISITNUM|VISIT|OEDTC|OELAT|STUDYEYE|OECAT|OETESTCD|OETEST|OEORRES|OEORRESU|OESTAT|OEREASND|
OEMETHOD|OEEVAL|OEEVALID|DEVICE|OEREFID|GRADEDTC|TRFDTC
 
HVO-214-201|OE|099|099-001|2|BASELINE|2026-03-10|RIGHT|Y|OCT|CST|CENTRAL SUBFIELD THICKNESS|431|um|||SD-OCT|INDEPENDENT
ASSESSOR|CONSENSUS|HEIDELBERG SPECTRALIS|A0099001|2026-03-20|2026-04-14
 
HVO-214-201|OE|099|099-001|2.01|UNSCHEDULED|2026-03-24|LEFT|N|OCT|OCTALL|ALL OCT ASSESSMENTS|||NOT DONE|MEDIA
OPACITY|SD-OCT|INDEPENDENT ASSESSOR|CONSENSUS|HEIDELBERG SPECTRALIS|A0099017|2026-04-02|2026-04-14
```

## HVO-214-201\_Imaging\_Charter\_v2.0\_Section\_7.pdf

[Open the file](inputs/HVO-214-201_Imaging_Charter_v2.0_Section_7.pdf) · PDF, 46 KB

```
--- page 1 of 2 ---
HVO-214-201 Imaging Charter v2.0   Section 7   Confidential
Page 1
Imaging Charter, Section 7: Grading and Adjudication
Protocol HVO-214-201. Charter version 2.0, 3 Oct 2025. Coral Way Retina Reading Center, LLC. Extract of
section 7 only.
7.1 Readers
Reads are done by certified readers of the Reading Center. The adjudicator is the Medical Director, Jonathan Ward,
MD. Readers and adjudicator are masked to treatment, to study eye and to each other.
7.2 Independent reads
Every image set that passes intake is read by two readers, Reader 1 and Reader 2, who work independently. An
image set is one modality of one eye at one visit. OCT sets are read for central subfield thickness (CST), total
macular volume (TMV), intraretinal fluid, subretinal fluid and the ellipsoid zone. Fundus photo sets are read for the
diabetic retinopathy severity (DRSS) level.
7.3 Gradability
Each reader first records whether the set can be graded.
Reader 1 and Reader 2
What happens
Final result
Both gradable
Items are compared under 7.4
See 7.4 and 7.5
Both ungradable
No adjudication
Set is ungradable. The reason given by Reader 1 is the reason
of record.
One gradable, one ungradable
The adjudicator reads the whole
set
The adjudicator's read is final for the whole set: either
ungradable with the adjudicator's reason, or every item as the
adjudicator graded it. Neither reader's values are used.
7.4 Agreement between readers
Each item is compared separately. Only items that do not agree go to the adjudicator.
Item
The readers agree when
CST
The two values differ by 20 um or less
TMV
The two values differ by 0.30 mm3 or less
Intraretinal fluid, subretinal fluid, ellipsoid zone
The two grades are the same
DRSS level
The two levels are the same
"Cannot grade" and "could not be measured" count as grades. Two readers who both say so agree. If only one says
so, the item goes to the adjudicator.
7.5 Final value
Item
Readers agree
Readers do not agree
CST
Mean of the two values, rounded to a whole um
Adjudicator's value
TMV
Mean of the two values, rounded to 0.01 mm3
Adjudicator's value
All other items
The grade both readers gave
Adjudicator's grade

--- page 2 of 2 ---
HVO-214-201 Imaging Charter v2.0   Section 7   Confidential
Page 2
Rounding is half up: a CST mean of 412.5 is reported as 413, and a TMV mean of 9.125 as 9.13. Differences are
taken on the values as recorded, before any rounding. If both readers could not measure an item, or the adjudicator
could not, the final value is "cannot grade".
7.6 Instruments
CST and TMV are reported as measured. No conversion is applied between instrument makes. Sites use the same
instrument for a subject throughout the study.
7.7 Repeat reads
About 5 percent of final OCT sets are read again by one of the original readers, masked to the first read, to measure
reader consistency. Repeat reads are kept for the annual reader report. They do not change the result of record.
7.8 Corrections
A locked read may be unlocked only with the approval of the Medical Director. The old read is kept and marked
void, and a new read is made. A final image set that has to be reopened loses its final status until grading is
complete again.
```
