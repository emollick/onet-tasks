# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PS-031\_v1.0\_HVO-214-201\_OE\_Transfer\_Program\_Specification.docx

[Open the file](output/PS-031_v1.0_HVO-214-201_OE_Transfer_Program_Specification.docx) · Word document, 67 KB

| **Spec number**      | PS-031                                                                                                  |
|----------------------|---------------------------------------------------------------------------------------------------------|
| **Program name**     | hvo201_oe_transfer.py                                                                                   |
| **Study or project** | Halvorsen HVO-214-201, monthly OCT and fundus photo results transfer (OE) to Tidemark Clinical Research |
| **Written by**       | Cheyenne Bell                                                                                           |
| **Programmer**       | Andre Jensen                                                                                            |
| **Version and date** | 1.0, 14 May 2026                                                                                        |

##### Revision history

| **Version** | **Date**    | **Author**    | **Change**  |
|-------------|-------------|---------------|-------------|
| 1.0         | 14 May 2026 | Cheyenne Bell | First issue |
|             |             |               |             |

##### Approval

| **Role**                         | **Name** | **Signature** | **Date** |
|----------------------------------|----------|---------------|----------|
| Director of Operations           |          |               |          |
| Medical Director (grading rules) |          |               |          |

#### 1. Purpose

The program reads final OCT and fundus photo results for study HVO-214-201 from GradeTrack and writes the files for the monthly transfer to the sponsor’s data management group, Tidemark Clinical Research. Each run makes:

- one data file holding every final result to date (it fully replaces the one before), and its control file. Tidemark uses both;

- for each production run after the first, a list of records that are gone or changed since the last production file. Cheyenne Bell puts this list in her delivery email to Tidemark;

- a log, kept in house.

The program ends there. It does not upload, send email or move files. Cheyenne checks the files and uploads them.

**No partial files.** If any check fails, the program writes no transfer file and reports every problem it found (section 10).

#### 2. Reference documents

Listed for traceability only. All the rules and code lists needed to build the program are in this specification. “Code” is how the rule tables in sections 5 and 6 show where a rule comes from.

| **Code** | **Document**                                                                                           | **Version** | **Date**    |
|----------|--------------------------------------------------------------------------------------------------------|-------------|-------------|
| DTS      | Tidemark External Data Transfer Specification, HVO-214-201-DTS-OE                                      | 1.0         | 24 Apr 2026 |
| FB       | Email from Fatima Berry (Tidemark), answers on DTS v1.0. Tidemark treats it as an addition to DTS v1.0 | \-          | 7 May 2026  |
| CH       | Imaging Charter HVO-214-201, section 7, Grading and Adjudication                                       | 2.0         | 3 Oct 2025  |
| DD       | GradeTrack Data Dictionary                                                                             | 3.4         | 20 Feb 2026 |
| AJ       | Email from Andre Jensen, how the program will run                                                      | \-          | 11 May 2026 |
| PS       | Decided in this specification because no other document covers it. Approved with it                    | 1.0         | 14 May 2026 |
| \-       | GradeTrack extract for HVO201, used for the tests in section 11                                        | \-          | 8 May 2026  |

#### 3. How the program runs

| **Item**                | **Detail**                                                                                                                                                                                                                               |
|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Where**               | Python 3.12 on CWR-APP1, started by hand from the command line. Not scheduled.                                                                                                                                                           |
| **By whom**             | Cheyenne Bell or Cynthia                                                                                                                                                                                                                 |
| **Source**              | GradeTrack: PostgreSQL 14, server cwr-db1, database gradetrack, schema gt. Login gt_read, read only. The program creates nothing in the database.                                                                                        |
| **Output folder (out)** | \\cwr-fs1\transfers\HVO201\out data file, control file, change list                                                                                                                                                                      |
| **Log folder (log)**    | \\cwr-fs1\transfers\HVO201\log one log per run                                                                                                                                                                                           |
| **Sent folder (sent)**  | \\cwr-fs1\transfers\HVO201\sent read only for the program. Cheyenne moves all files of a delivery here after upload. Last month’s file is read from here.                                                                                |
| **Settings file**       | Server, database, schema and the three folders are read from a settings file, not written in the code, so that tests can use a test schema and test folders. The gt_read password must not be in the code, the settings file or the log. |

##### 3.1 Start inputs

python hvo201_oe_transfer.py --type TEST\|PROD --cutoff YYYY-MM-DD \[--first-production\] \[--settings FILE\]

| **Input**              | **Needed**               | **Meaning**                                                                                                                                                 |
|------------------------|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **--type**             | Yes                      | TEST or PROD. Sets the file name, and whether a change list is made (PROD only).                                                                            |
| **--cutoff**           | Yes                      | Data cutoff date. Must be the last day of a calendar month and earlier than today.                                                                          |
| **--first-production** | First PROD delivery only | Says that no production file has been sent yet, so no change list is due. Without it, a PROD run that finds no earlier production file in sent fails (C04). |
| **--settings**         | No                       | Another settings file, for tests. The default is the live one.                                                                                              |

If an input is missing or wrong the program says which one and stops. It does not ask questions while running.

##### 3.2 Order of work

1.  Take the date and time once, at the start. Use it for TRFDTC, the file name and CREATED, so they agree even if the run passes midnight.

2.  Run the start-up checks (C01 to C05).

3.  Read SUBJECT, IMAGE_SET and GRADE in one read-only transaction at isolation level REPEATABLE READ, so that grading going on at the same time cannot give a mixed picture.

4.  Select (section 5), apply the rules (section 6) and build all records in memory. For PROD, build the change list too.

5.  Run the source and output checks (C06 to C23) on everything, collecting every problem.

6.  If nothing failed, write the files under temporary names, run C24 on them, then rename them. Otherwise write none.

7.  Write the log, and show on screen SUCCESS or FAILED, the number of errors and warnings, and the path of the log. Exit code 0 for success, 1 for failure.

##### 3.3 First deliveries

| **Delivery**           | **Command**                                        | **Due at Tidemark**            |
|------------------------|----------------------------------------------------|--------------------------------|
| Test file              | --type TEST --cutoff 2026-04-30                    | 29 May 2026                    |
| First production file  | --type PROD --cutoff 2026-05-31 --first-production | 12 Jun 2026                    |
| Every month after that | --type PROD --cutoff last day of the month before  | 10th business day of the month |

#### 4. Source data

| **Table** | **One row per**                                                                                                              | **Key**  | **Join**            |
|-----------|------------------------------------------------------------------------------------------------------------------------------|----------|---------------------|
| SUBJECT   | Subject in a study. Holds all studies.                                                                                       | subj_key | \-                  |
| IMAGE_SET | Submission of images: one subject, visit, modality and eye. A resubmission is a new row; the old row stays and points to it. | set_id   | subj_key to SUBJECT |
| GRADE     | Read of one image set by one reader. OCT and photo reads share the table; columns of the other modality are null.            | grade_id | set_id to IMAGE_SET |

##### 4.1 Columns used

| **Table** | **Column**            | **Type**     | **Null** | **What it holds**                                                                                               |
|-----------|-----------------------|--------------|----------|-----------------------------------------------------------------------------------------------------------------|
| SUBJECT   | study_cd              | varchar(8)   | N        | Study code. This study is HVO201.                                                                               |
| SUBJECT   | site_no               | smallint     | N        | Site number, no leading zeros. 999 is the training site.                                                        |
| SUBJECT   | subj_no               | smallint     | N        | Subject number within the site, no leading zeros                                                                |
| SUBJECT   | study_eye             | char(2)      | Y        | OD or OS. Null until assigned; stays null for screen failures.                                                  |
| SUBJECT   | is_test               | char(1)      | N        | Y = training or demo subject, N = real subject                                                                  |
| IMAGE_SET | set_id                | char(8)      | N        | Accession number, A + 7 digits                                                                                  |
| IMAGE_SET | visit_cd              | varchar(4)   | N        | Visit code (8.1). All unscheduled visits are UNS; only acq_dt tells them apart.                                 |
| IMAGE_SET | modality              | varchar(4)   | N        | OCT or CFP (fundus photos)                                                                                      |
| IMAGE_SET | eye                   | char(2)      | N        | OD = right, OS = left                                                                                           |
| IMAGE_SET | acq_dt                | date         | N        | Date the images were taken                                                                                      |
| IMAGE_SET | device_cd             | varchar(6)   | N        | Instrument (8.7)                                                                                                |
| IMAGE_SET | set_status            | varchar(12)  | N        | See S3                                                                                                          |
| IMAGE_SET | final_ts              | timestamp    | Y        | Set when the last required read is locked. Kept if the set is superseded later. Cleared if the set is reopened. |
| IMAGE_SET | superseded_by         | char(8)      | Y        | set_id of the replacement. Filled only when set_status = SUPERSEDED.                                            |
| GRADE     | grade_role            | varchar(3)   | N        | R1 = Reader 1, R2 = Reader 2, ADJ = adjudicator, RPT = masked repeat read                                       |
| GRADE     | grade_status          | varchar(6)   | N        | DRAFT, LOCKED or VOID                                                                                           |
| GRADE     | gradable_yn           | char(1)      | N        | N = the reader could not grade the set at all; every result column is then null                                 |
| GRADE     | ungr_reason_cd        | smallint     | Y        | Reason (8.6). Filled only when gradable_yn = N.                                                                 |
| GRADE     | cst_um                | smallint     | Y        | OCT. Central subfield thickness, um. **-1 = could not be measured.**                                            |
| GRADE     | tmv_mm3               | numeric(5,2) | Y        | OCT. Total macular volume, mm3. **-1.00 = could not be measured.**                                              |
| GRADE     | irf_cd, srf_cd, ez_cd | smallint     | Y        | OCT. Intraretinal fluid, subretinal fluid, ellipsoid zone (8.4). **8 = cannot grade.**                          |
| GRADE     | drss_cd               | smallint     | Y        | CFP. Diabetic retinopathy severity (DRSS) level (8.5). **90 = cannot grade.**                                   |

- Time stamps have no time zone and are Miami local time, which is the time the cutoff is stated in.

- Read tmv_mm3 as Decimal. Never turn it into a float.

- The ADJ read holds only the items sent to adjudication; its other items are null. It holds every item when the two readers split on gradability.

- Reader initials (reader_init), reader comments (comment_txt) and intake comments (qc_comment) are never read into any output, log or message.

#### 5. Record selection

Pick up an image set when S1 to S4 are all true. Then pick up its reads by S6.

| **No.** | **Rule**                                                                                                                                                                                                                                                                                          | **From** | **Tested by**      |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|--------------------|
| **S1**  | **Study.** SUBJECT.study_cd = HVO201.                                                                                                                                                                                                                                                             | DD       | M16                |
| **S2**  | **Real subjects.** SUBJECT.is_test = N. Take every value of subj_status: subjects in screening, screen failures, withdrawn and completed subjects all go in.                                                                                                                                      | DD, FB   | T12, T15, T30      |
| **S3**  | **Final now.** IMAGE_SET.set_status = FINAL when the program runs. Leave out RECEIVED (not yet assigned), QC_HOLD (intake problem), IN_GRADING, PEND_ADJ (waiting for the adjudicator), SUPERSEDED and CANCELLED (logged in error). This is normal, not an error; the log gives the counts.       | FB, DD   | T23 to T25, T28    |
| **S4**  | **Cutoff.** The set became final on or before the cutoff date, end of day: final_ts \< cutoff + 1 day. The test is on final_ts, never on the image date, the received date or the date a read was locked. A set that was final, was reopened and became final again after the cutoff is left out. | FB, DD   | T20, T21, M07, M08 |
| **S5**  | **Resubmissions.** A superseded set is never sent, even if it was final or was in an earlier file. Its replacement is sent once it meets S3 and S4 itself. Until then there is nothing for that eye and visit.                                                                                    | FB       | T22, T23           |
| **S6**  | **Reads.** Use only rows with grade_status = LOCKED and grade_role = R1, R2 or ADJ. Never use VOID or DRAFT rows, or RPT rows (a reader consistency check, often locked after the set became final). Do not pick a read by highest grade_id or latest locked_ts.                                  | DD, CH   | T18, T19           |
| **S7**  | **Images never submitted.** No row in IMAGE_SET means no record and no error.                                                                                                                                                                                                                     | DTS      | T29                |

Visit numbering (R1 to R5) looks at more sets than this: all sets of the subject except cancelled ones. Do not apply S3 or S4 there.

#### 6. Processing rules

##### 6.1 Visits

| **No.** | **Rule**                                                                                                                                                                                                                                                                                                                                          | **From**    | **Tested by**          |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|------------------------|
| **R1**  | **Scheduled visits.** VISITNUM and VISIT come from visit_cd by list 8.1. ET is a scheduled visit, number 90.                                                                                                                                                                                                                                      | DTS         | T26, T27               |
| **R2**  | **Date of a scheduled visit.** The earliest acq_dt of all the subject’s sets with that visit_cd, both eyes, OCT and CFP together.                                                                                                                                                                                                                 | FB          | M09                    |
| **R3**  | **Unscheduled visits, whole part n.** For each date with UNS sets, find the subject’s scheduled visits dated on or before it (R2). n is the VISITNUM of the one with the latest date. If two have the same date, take the higher VISITNUM. If there is none, C13 fails.                                                                           | FB; tie: PS | T24 to T26, M09 to M11 |
| **R4**  | **Unscheduled visits, decimals.** For each n, number the subject’s different UNS dates 01, 02, 03 ... in date order. All sets taken on one date share one number: both eyes, OCT and CFP. VISITNUM is n.01, n.02 ... n.10 as text, always two decimals. VISIT is UNSCHEDULED.                                                                     | FB, DTS     | T24 to T26, M13        |
| **R5**  | **Sets that count for R2 to R4.** Every set on file for the subject except CANCELLED: graded or not, superseded or not, final before or after the cutoff, images taken before or after the cutoff. A visit can so take a number that does not appear in the file. Numbers may shift from month to month when images arrive late; that is allowed. | FB          | T25, M12, M14          |

##### 6.2 Can the set be graded?

Compare gradable_yn of the locked R1 and R2 reads.

[TABLE]

##### 6.3 Value of each item

[TABLE]

##### 6.4 Other columns

| **No.** | **Rule**                                                                                                            | **From** | **Tested by**  |
|---------|---------------------------------------------------------------------------------------------------------------------|----------|----------------|
| **R18** | **STUDYEYE** is Y when IMAGE_SET.eye = SUBJECT.study_eye, N when it is the other eye, empty when study_eye is null. | DTS, FB  | T12, T15; 11.3 |
| **R19** | **GRADEDTC** is the date part of IMAGE_SET.final_ts, not of any locked_ts.                                          | DTS, DD  | T19, T20       |
| **R20** | **OEDTC** is acq_dt of the set itself. OCT and CFP of one visit can have different dates.                           | DTS      | T27            |

##### 6.5 Change list (PROD only)

| **No.** | **Rule**                                                                                                                                                                                                                                                    | **From** | **Tested by** |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|---------------|
| **R21** | **When.** With every production file except the first. TEST runs never make one.                                                                                                                                                                            | FB       | 11.7, N3      |
| **R22** | **Last production file.** In sent, look at names that match HVO214201_CWRC_OE_PROD\_\<YYYYMMDD\>\[\_Rn\].txt in full. Take the latest date; on that date the highest n (no suffix = 1; compare n as a number). TEST files and change lists are ignored.     | FB, PS   | 11.7          |
| **R23** | **Match every record of the last file to the new one.** VISITNUM can change, so do not match on it. Take the old OEREFID. While that set is SUPERSEDED, move on to its superseded_by. Then look for the new record with that OEREFID and the same OETESTCD. | PS       | 11.7          |
| **R24** | **GONE:** there is no such new record, or it has a different SUBJID or OELAT. **CHANGED:** there is one, and VISITNUM, OEORRES or OEREASND is different (compare as text; empty against filled is a difference).                                            | FB, PS   | 11.7          |
| **R25** | **Not listed:** new records, and records where only other columns differ (TRFDTC, GRADEDTC, STUDYEYE, OEREFID and so on).                                                                                                                                   | FB, PS   | 11.7          |

#### 7. Output layout and field mapping

One record per subject, visit, eye and test, 23 columns in this order. Req.: Y = always filled, C = depends on the result, N = may be empty. An empty value is nothing at all between the delimiters.

[TABLE]

#### 8. Code lists

These lists are complete. A code in GradeTrack that is not here fails C07; do not pass it through or guess. In the output, all text is upper case except the units um and mm3.

##### 8.1 Visits

| **visit_cd** | **VISITNUM**            | **VISIT**         |
|--------------|-------------------------|-------------------|
| SCR          | 1                       | SCREENING         |
| BL           | 2                       | BASELINE          |
| W04          | 3                       | WEEK 4            |
| W08          | 4                       | WEEK 8            |
| W12          | 5                       | WEEK 12           |
| W24          | 6                       | WEEK 24           |
| ET           | 90                      | EARLY TERMINATION |
| UNS          | n.01, n.02 ... (R3, R4) | UNSCHEDULED       |

##### 8.2 Eye and modality

| **Column** | **Code** | **Output**                                                      |
|------------|----------|-----------------------------------------------------------------|
| eye        | OD       | OELAT = RIGHT                                                   |
| eye        | OS       | OELAT = LEFT                                                    |
| modality   | OCT      | OECAT = OCT; OEMETHOD = SD-OCT                                  |
| modality   | CFP      | OECAT = FUNDUS PHOTOGRAPHY; OEMETHOD = COLOR FUNDUS PHOTOGRAPHY |

##### 8.3 Tests

| **Source**             | **OETESTCD** | **OETEST**                         | **OEORRESU** | **OEORRES**                 |
|------------------------|--------------|------------------------------------|--------------|-----------------------------|
| cst_um                 | CST          | CENTRAL SUBFIELD THICKNESS         | um           | Whole number, 100 to 1200   |
| tmv_mm3                | TMV          | TOTAL MACULAR VOLUME               | mm3          | Two decimals, 4.00 to 20.00 |
| irf_cd                 | IRF          | INTRARETINAL FLUID                 | empty        | List 8.4                    |
| srf_cd                 | SRF          | SUBRETINAL FLUID                   | empty        | List 8.4                    |
| ez_cd                  | EZINT        | ELLIPSOID ZONE INTEGRITY           | empty        | List 8.4                    |
| OCT set ungradable     | OCTALL       | ALL OCT ASSESSMENTS                | empty        | No result                   |
| drss_cd                | DRSSLV       | DRSS LEVEL                         | empty        | Level number                |
| final DRSSLV, list 8.5 | DRSSTP       | DRSS STEP                          | empty        | Whole number 1 to 12        |
| CFP set ungradable     | CFPALL       | ALL FUNDUS PHOTOGRAPHY ASSESSMENTS | empty        | No result                   |

##### 8.4 Fluid and ellipsoid zone

The same code means different things in the two lists.

| **Code** | **irf_cd and srf_cd (IRF, SRF)** | **ez_cd (EZINT)** |
|----------|----------------------------------|-------------------|
| 0        | ABSENT                           | INTACT            |
| 1        | QUESTIONABLE                     | DISRUPTED         |
| 2        | PRESENT                          | ABSENT            |
| 8        | Cannot grade: R13                | Cannot grade: R13 |

##### 8.5 DRSS level and step

| **drss_cd = DRSSLV** | **10** | **20** | **35** | **43** | **47** | **53** | **61** | **65** | **71** | **75** | **81** | **85** | **90** |
|----------------------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|
| **DRSSTP**           | 1      | 2      | 3      | 4      | 5      | 6      | 7      | 8      | 9      | 10     | 11     | 12     | R13    |

90 is GradeTrack’s code for cannot grade. It is not a level and is never sent.

##### 8.6 Reason a whole set is ungradable

| **ungr_reason_cd** | **In GradeTrack**               | **OEREASND**               |
|--------------------|---------------------------------|----------------------------|
| 1                  | Media opacity                   | MEDIA OPACITY              |
| 2                  | Patient motion or poor fixation | PATIENT MOTION             |
| 3                  | Scan or photo off center        | DECENTERED                 |
| 4                  | Wrong scan or photo protocol    | INCORRECT IMAGING PROTOCOL |
| 5                  | Image file damaged              | IMAGE FILE ERROR           |
| 9                  | Other                           | OTHER                      |

OEREASND has one more value, CANNOT GRADE, used only for a single test (R13).

##### 8.7 Devices

| **modality** | **device_cd** | **DEVICE**            |
|--------------|---------------|-----------------------|
| OCT          | SPEC          | HEIDELBERG SPECTRALIS |
| OCT          | CIR5          | ZEISS CIRRUS 5000     |
| OCT          | CIR6          | ZEISS CIRRUS 6000     |
| CFP          | TRC50         | TOPCON TRC-50DX       |
| CFP          | FF450         | ZEISS FF450 PLUS      |
| CFP          | CLAR          | ZEISS CLARUS 500      |

A device code under the wrong modality also fails. So does STRAT (Zeiss Stratus, retired in 2019), which is still in GradeTrack for old studies.

#### 9. Output files

##### 9.1 Data file

| **Item**                    | **Requirement**                                                                                                                                                                                                        |
|-----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Name**                    | HVO214201_CWRC_OE\_\<type\>\_\<YYYYMMDD\>.txt type = TEST or PROD, date = date the run started                                                                                                                         |
| **Second file on one date** | Add \_R2 before .txt, then \_R3, and so on. Look in both out and sent for names of the same type and date, take the highest number (no suffix = 1) and add 1. Never overwrite a file. A run that fails uses no number. |
| **Encoding**                | UTF-8, no byte order mark                                                                                                                                                                                              |
| **Delimiter**               | Pipe (\|), 22 on every line. No quotes around values. No value may contain a pipe or a line break.                                                                                                                     |
| **Line end**                | CR LF on every line, including the last                                                                                                                                                                                |
| **First line**              | The 23 variable names in the order of section 7                                                                                                                                                                        |
| **Empty values**            | Nothing between the pipes. Never NULL, NA, None, a period or a space.                                                                                                                                                  |
| **Sort**                    | SUBJID, VISITNUM, OELAT, OETESTCD, all ascending. VISITNUM sorts as a number, the others as text.                                                                                                                      |
| **Unique key**              | The same four columns                                                                                                                                                                                                  |

##### 9.2 Control file

Same name as the data file with extension .ctl. UTF-8 without byte order mark, CR LF, exactly six lines in this order. No spaces around the equals sign.

| **Line**      | **Content**                                                           |
|---------------|-----------------------------------------------------------------------|
| **FILE=**     | Data file name with extension                                         |
| **RECORDS=**  | Number of data records, header not counted                            |
| **SUBJECTS=** | Number of different SUBJID values                                     |
| **CUTOFF=**   | The --cutoff date, YYYY-MM-DD                                         |
| **CREATED=**  | Date and time the run started, YYYY-MM-DDTHH:MM:SS                    |
| **SHA256=**   | SHA-256 of the finished data file (its bytes), lower-case hexadecimal |

##### 9.3 Change list

Same name as the data file with \_CHANGES before .txt, e.g. HVO214201_CWRC_OE_PROD_20260714_CHANGES.txt. Written to out with the other two. It goes in the delivery email, not to the Tidemark upload folder. Tidemark sets no format; use the encoding, delimiter and line end of the data file:

- line 1 NEW FILE= name, line 2 COMPARED WITH= name, line 3 RECORDS LISTED= number;

- line 4, the column names: CHANGE\|SUBJID\|OELAT\|OETESTCD\|OLD_VISITNUM\|NEW_VISITNUM\|OLD_OEORRES\|NEW_OEORRES\|OLD_OEREASND\|NEW_OEREASND\|OLD_OEREFID\|NEW_OEREFID;

- then one line per record. CHANGE is GONE or CHANGED; the NEW\_ columns are empty for GONE. Sort by SUBJID, OLD_VISITNUM (as a number), OELAT, OETESTCD.

If nothing changed, write the file with RECORDS LISTED=0 and no record lines.

#### 10. Checks, errors and log

##### 10.1 What happens when a check fails

- **Any failed check C01 to C25 means no transfer file:** no data file, no control file and no change list, not even for the sets that are right. Never skip a set to get a file out.

- **Keep going to the end.** Do not stop at the first problem, or at the first problem in a set. Run every check on every selected set and record as far as it can be built, then report everything at once. Only C01, C03 and a log folder that cannot be written stop the run straight away, because nothing more can be checked; even then, report all the start-up problems found.

- **Report each fault once.** If a failed source check leaves a column empty or a record missing, do not report it again under an output check.

- The correction is made in GradeTrack, or agreed with Tidemark, and the program is run again. The program has no switch to ignore an error.

##### 10.2 Checks

| **No.** | **Check**                                                                                                                                                                                                                           | **One line per**   |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| ** **   | **Start-up**                                                                                                                                                                                                                        |                    |
| **C01** | --type is TEST or PROD. --cutoff is a real date, the last day of a month and earlier than today. --first-production is used only with PROD.                                                                                         | Input              |
| **C02** | out and log exist and can be written to; sent exists and can be read.                                                                                                                                                               | Folder             |
| **C03** | The database opens and the three tables can be read.                                                                                                                                                                                | Run                |
| **C04** | PROD: there is a last production file in sent (R22), or --first-production was given. Both together also fail.                                                                                                                      | Run                |
| **C05** | PROD: the last production file opens, its first line is the header of section 7 and every line has 23 values.                                                                                                                       | File               |
| ** **   | **Source data**                                                                                                                                                                                                                     |                    |
| **C06** | No HVO201 subject at site 999 has is_test = N.                                                                                                                                                                                      | Subject            |
| **C07** | Every code used is in section 4, 5 or 8, and device_cd fits the modality. Check set_status, visit_cd, modality and eye on all sets of real HVO201 subjects; other codes on the selected sets and their LOCKED R1, R2 and ADJ reads. | Set and column     |
| **C08** | A FINAL set has a final_ts.                                                                                                                                                                                                         | Set                |
| **C09** | A selected set has exactly one LOCKED R1, exactly one LOCKED R2 and at most one LOCKED ADJ.                                                                                                                                         | Set and role       |
| **C10** | On the R1 and R2 reads: if gradable_yn = Y, every item of the modality has a value; if N, there is a reason code.                                                                                                                   | Set, role and item |
| **C11** | The ADJ read is there when R8 or R12 needs it and has a value (or, if it is ungradable, a reason) for every item needed.                                                                                                            | Set and item       |
| **C12** | The ADJ read is not gradable_yn = N when both readers have Y. No rule covers that case.                                                                                                                                             | Set                |
| **C13** | Every selected UNS set has a scheduled visit on or before its date (R3).                                                                                                                                                            | Set                |
| **C14** | PROD: following superseded_by (R23) always leads to a set that exists.                                                                                                                                                              | Set                |
| ** **   | **Output records.** C15 to C20 and C24 are Tidemark’s own checks; a file that fails one may not be sent                                                                                                                             |                    |

… (the rest is in the original file)
