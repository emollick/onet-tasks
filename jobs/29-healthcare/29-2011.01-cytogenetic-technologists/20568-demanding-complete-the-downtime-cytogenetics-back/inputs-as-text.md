# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Back\_entry\_template\_CYG-F-031.xlsx

[Open the file](inputs/Back_entry_template_CYG-F-031.xlsx) · Excel workbook, 9 KB

**Sheet: PROC\_EVENT**

| Accession | Culture | Event\_Code | Performed\_DTTM | Performed\_By | Equip\_ID | Lot\_No | Arrest\_Min | Hypo\_Min | Slides\_Made | Met\_Per\_Slide | Comment | Source\_Ref | Late\_Entry | Entered\_By | Entered\_DTTM |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: CELL\_LOG**

| Accession | Cell\_No | Culture | Slide | Colony | Scope | X\_Read | Y\_Read | X\_BF1 | Y\_BF1 | Chrom\_Count | Sex\_Chrom | Level | Finding | Analyst | Cell\_Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: ANALYSIS**

| Accession | Cells\_Scored | Cells\_Counted | Cells\_Analyzed | Cells\_Karyotyped | Colonies\_Counted | Cultures\_Examined | Indep\_Cultures | Band\_Level | Abn\_Noted | Abn\_Cells | Abn\_Confirmed | Analyst\_1 | Analyst\_2 | Analysis\_Start | Analysis\_End |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: TECH\_ISSUE**

| Issue\_No | Category | Occurred\_From | Occurred\_To | Description | Cases\_Cultures\_Affected | Evidence | Cause | Cause\_Status | Effect\_On\_Study | Action\_Documented | Follow\_Up\_Needed | Source\_Ref | Entered\_By | Entered\_DTTM |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: CODES**

| List | Code | Meaning |
|---|---|---|
| Event\_Code | SETUP | Culture established |
| Event\_Code | FEED | Medium change |
| Event\_Code | SUBC | Subculture |
| Event\_Code | MOVE | Culture moved between incubators |
| Event\_Code | HARV | Harvest |
| Event\_Code | SLIDE | Slides or coverslips prepared |
| Event\_Code | BAND | Banded and stained |
| Event\_Code | TERM | Culture closed without harvest |
| Level | C | Counted |
| Level | A | Counted and analyzed band by band |
| Level | K | Counted, analyzed and karyotyped |
| Cell\_Status | ACCEPT | Goes into the counts on ANALYSIS |
| Cell\_Status | EXCLUDE | Stays in the log, left out of the counts. Reason in Comment |
| Record\_Status | COMPLETE | Record closed, no limitation |
| Record\_Status | LIMITED | Record closed with a limitation stated in Comment |
| Record\_Status | HOLD | Not to be relied on until the question in Comment is settled |
| Record\_Status | NOSTUDY | No metaphases obtained |
| Category | EQUIP | Equipment |
| Category | REAGENT | Reagent or medium |
| Category | SPECIMEN | Specimen condition |
| Category | IDENTITY | Identification or labeling |
| Category | PROCEDURE | Departure from procedure |
| Category | CONTAM | Contamination |
| Category | SCORING | Microscopy or scoring |
| Category | RECORD | Documentation |
| Cause\_Status | CONFIRMED | Shown directly by a record or a test |
| Cause\_Status | PROBABLE | Best supported by the records, not tested |
| Cause\_Status | UNKNOWN | Not determined |
| Any field | NR | Not recorded |
| Any field | NA | Does not apply |

## CYG-ADM-014\_Back-entry\_after\_downtime.pdf

[Open the file](inputs/CYG-ADM-014_Back-entry_after_downtime.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Deseret Peak Cooperative Laboratory
CYG-ADM-014 Back-entry after LIS downtime, rev 3, effective 2 March 2026. Approved: H. Robertson, PhD, Laboratory
Director
1. Window
Back-entry covers work done while the LIS was down. Work already in the LIS at the start, and work entered live once it
returned, is not entered again. For the July 2026 conversion the LIS was down from 05:30 Wednesday 8 July to 17:00
Wednesday 15 July.
2. The workbook
One workbook per client account, on form CYG-F-031. One row per culture per event on PROC_EVENT, in time order within
each accession. One row per score sheet line on CELL_LOG. One row per accession on ANALYSIS. One row per incident on
TECH_ISSUE, however many cultures it touched. Keep the column order. Times are Salt Lake City local time, YYYY-MM-DD
HH:MM. People are entered by user ID. Christian Berry loads the workbook, and ANALYSIS rows are visible in the client portal
from then on.
3. PROC_EVENT
Field
Entry
Performed_DTTM
When the work was done. For HARV, when the arresting agent was added
Performed_By
Who did the work
Equip_ID
Incubator for SETUP, FEED, SUBC, TERM; destination incubator for MOVE; HX-2 or MANUAL for HARV;
otherwise NA
Lot_No
Every lot used at the step, separated by semicolons. KCl and fixative lots are held in the reagent log and
are not entered
Arrest_Min, Hypo_Min
Elapsed whole minutes, arresting agent to hypotonic, and hypotonic to first fix. HARV only
Slides_Made, Met_Per_Slide
SLIDE only
Source_Ref
The record the row came from, with date or run number
Late_Entry
Y on every back-entered row
Entered_By, Entered_DTTM
The person making the back-entry, and when it is made
4. CELL_LOG
Field
Entry
Slide
As labeled
X_Read, Y_Read
Vernier reading on the scope used
X_BF1, Y_BF1
The same position on the BF-1 scale
Cell_Status
ACCEPT or EXCLUDE
5. ANALYSIS
Field
Entry
Cells_Scored
Lines on the score sheet
Cells_Counted, Cells_Analyzed,
Cells_Karyotyped
Metaphases behind the study at each level. Analyzed includes karyotyped; counted includes both
Colonies_Counted
In situ cultures only
Cultures_Examined
Culture letters as labeled
Indep_Cultures
Number of independent cultures behind the accepted cells
Abn_Noted, Abn_Cells
Abnormality as the analyst wrote it, and the number of metaphases showing it. Single-cell random
loss and normal variants are not entered here
Abn_Confirmed
Y, N or NA. For marrow, whether the finding is a clone. For prenatal samples, whether it is confirmed
across cultures

--- page 2 of 2 ---
Field
Entry
Study_Min_Met
Y, N or NA, against the accepted professional minimum for that specimen type, culture method and
study
Record_Status
As proposed by the person entering. The director closes the record
6. TECH_ISSUE
Give the cases and cultures touched, what shows it, the cause and how firmly it is known, what it did to the study, what was
done at the time, and what still has to be done. An incubator incident is CO2 below 4.5% or temperature outside 36.0 to 38.0 C
for more than 30 minutes together.
7. Staff
Initials
User ID
Role
JC
JCASTILLO
Cytogenetics supervisor
KP
KPERRY
Technologist
DB
DBEGAY
Technologist
MR
MROBERTS
Technologist
LG
LGUERRERO
Technologist
OK
OKHOURY
Technologist, data entry
HR
HROBERTSON
Laboratory director
CB
CBERRY
LIS analyst
```

## Downtime\_bench\_sheets\_08-15Jul2026.pdf

[Open the file](inputs/Downtime_bench_sheets_08-15Jul2026.pdf) · PDF, 34 KB

```
--- page 1 of 8 ---
CYG-F-022 rev 5
Sheet page 1
Deseret Peak Cooperative Laboratory, Cytogenetics    CYG-F-022 Downtime bench sheet    Wed 8 July 2026
LIS unavailable. Case numbers are DP26-. Wall clock times. Initial every line.
A. Culture set-up and care
Time
Case, culture
Done
Hood
INC
Medium / other lot
Mitogen lot
Init
Remarks
08:20
04688 B,C
Fed
2
AM2231
LG
08:26
04691 A,B,C
Fed
1
AM2231
LG
08:31
04697 A,B,C
Fed
2
AM2231
LG
08:38
04694 A,B,C
Fed
2
AM2231
LG
08:44
04690 B,C
Fed
2
AM2231
LG
08:55
04701 A,B
Fed
2
AM2231
LG
Day 6. No attachment, pieces still floating, tissue breaking up
10:15
04731 A,B
Set up
2
2
RP4410
PH6142
KP
10:40
04734 A,B
Set up
2
1
RP4410
PH6142
KP
11:05
04729 A,B
Set up
2
3
RP4410
PH6142
KP
11:30
04733 A,B
Set up
1
1
RP4410
none
DB
A 24h, B 48h
12:10
04736 A,B
Set up
1
1
RP4410
none
DB
A 24h, B 48h
13:30
04741 A,B
Set up
1
2
RP4410
PH6117
DB
15:10
04738 A
Set up
1
3
RP4410
PH6117
DB
15:40
04738 B
Set up
2
3
RP4410
PH6142
KP
First B tube dropped, reset by KP
16:00
04740 A,B
Set up
1
3
RP4410
none
DB
A 24h, B 48h
16:10
04685 B
Closed
3
LG
Cloudy, budding yeast at 20x. Bleached and binned
16:30
04685 A
Subbed
3
TR0931, AM2231
LG
A confluent. Split 1:2, second flask labelled B
C. Harvester load, HX-2 run 0708-01, dish tray, loaded 09:02, loaded by: KP
Pos
Case, culture
Arrest min
Hypo min
1
04688 A
20
25
2
04690 A
20
25

--- page 2 of 8 ---
CYG-F-022 rev 5
Sheet page 2
Deseret Peak Cooperative Laboratory, Cytogenetics    CYG-F-022 Downtime bench sheet    Thu 9 July 2026
LIS unavailable. Case numbers are DP26-. Wall clock times. Initial every line.
A. Culture set-up and care
Time
Case, culture
Done
Hood
INC
Medium / other lot
Mitogen lot
Init
Remarks
10:00
04742 A,B
Set up
1
2
RP4410
none
DB
A 24h, B 48h
10:30
04743 A,B
Set up
1
1
RP4410
none
DB
A 24h, B 48h
B. Manual harvest
Case, culture
Colcemid on
Hypotonic on
First fix on
Colcemid lot
Init
Remarks
04733 A
11:20
11:45
12:05
KC0511
MR
04736 A
12:00
12:25
12:45
KC0511
MR
04740 A
15:30
15:55
16:15
KC0511
MR
Small pellet
C. Harvester load, HX-2 run 0709-01, dish tray, loaded 09:05, loaded by: KP
Pos
Case, culture
Arrest min
Hypo min
1
04691 A
20
25
2
04694 A
20
25
D. Slides and banding
Slides at
Case, culture
Slides
Mets / slide
Init
Banded at
Trypsin lot
Giemsa lot
Init
Remarks
13:10
04688 A
1
LG
15:30
TR0931
GS2207
LG
13:20
04690 A
1
LG
15:30
TR0931
GS2207
LG

--- page 3 of 8 ---
CYG-F-022 rev 5
Sheet page 3
Deseret Peak Cooperative Laboratory, Cytogenetics    CYG-F-022 Downtime bench sheet    Fri 10 July 2026
LIS unavailable. Case numbers are DP26-. Wall clock times. Initial every line.
A. Culture set-up and care
Time
Case, culture
Done
Hood
INC
Medium / other lot
Mitogen lot
Init
Remarks
09:30
04745 A,B
Set up
1
2
RP4410
PH6117
DB
10:05
04747 A
Set up
1
3
RP4410
none
DB
A 24h
10:05
04747 B
Set up
1
3
RP4410
PH6117
DB
B 72h
10:45
04688 C
Fed
2
AM2231
LG
10:47
04691 C
Fed
1
AM2231
LG
10:50
04697 A,B,C
Fed
2
AM2231
LG
Medium deep pink before feed, colony edges pulling in
10:55
04694 C
Fed
2
AM2231
LG
10:57
04690 C
Fed
2
AM2231
LG
11:05
04701 A,B
Fed
2
AM2231
LG
Day 8. Still nothing attached
13:20
04749 A,B
Set up
1
3
RP4410
PH6117
DB
B. Manual harvest
Case, culture
Colcemid on
Hypotonic on
First fix on
Colcemid lot
Init
Remarks
04742 A
09:45
10:10
10:30
KC0511
MR
04743 A
10:15
10:40
11:00
KC0511
MR
04733 B
11:25
11:50
12:12
MR
04736 B
12:05
12:30
12:50
KC0522
MR
04740 B
15:50
16:20
16:12
KC0522
MR
C. Harvester load, HX-2 run 0710-01, dish tray, loaded 09:12, loaded by: KP
Pos
Case, culture
Arrest min
Hypo min
1
04694 B
20
25
2
04690 B
20
25
5
04688 B
20
25
6
04691 B
20
25
C. Harvester load, HX-2 run 0710-02, tube rack, loaded 14:00, loaded by: DB
Pos
Case, culture
Arrest min
Hypo min
1
04719 A
20
20
2
04719 B
20
20
D. Slides and banding
Slides at
Case, culture
Slides
Mets / slide
Init
Banded at
Trypsin lot
Giemsa lot
Init
Remarks
13:05
04691 A
1
LG
15:45
TR0931
GS2207
LG
13:10
04694 A
1
LG
15:45
TR0931
GS2207
LG
14:10
04733 A
2
25
KP
16:20
TR0931
GS2207
LG
14:25
04736 A
2
30
KP
16:20
TR0931
GS2207
LG
14:40
04740 A
2
15
KP
16:20
TR0931
GS2207
LG

--- page 4 of 8 ---
CYG-F-022 rev 5
Sheet page 4
Deseret Peak Cooperative Laboratory, Cytogenetics    CYG-F-022 Downtime bench sheet    Sat 11 July 2026
LIS unavailable. Case numbers are DP26-. Wall clock times. Initial every line.
B. Manual harvest
Case, culture
Colcemid on
Hypotonic on
First fix on
Colcemid lot
Init
Remarks
04747 A
10:00
10:25
10:45
KC0522
KP
Small pellet
04742 B
10:20
10:47
11:07
KC0522
KP
04743 B
10:40
11:05
11:25
KC0522
KP
C. Harvester load, HX-2 run 0711-01, tube rack, loaded 10:22, loaded by: ______
Pos
Case, culture
Arrest min
Hypo min
1
04731 A
20
20
2
04731 B
20
20
3
04734 A
20
20
4
04734 B
20
20
5
04738 A
20
20
6
04738 B
20
20
7
04729 A
20
20
8
04729 B
20
20
9
04741 A
20
20
10
04741 B
20
20
D. Slides and banding
Slides at
Case, culture
Slides
Mets / slide
Init
Banded at
Trypsin lot
Giemsa lot
Init
Remarks
12:40
04694 B
1
MR
15:00
TR0931
GS2207
MR
12:45
04690 B
1
MR
15:00
TR0931
GS2207
MR
12:50
04688 B
1
MR
15:00
TR0931
GS2207
MR
12:55
04691 B
1
MR
15:00
TR0931
GS2207
MR
13:15
04719 A
2
85
MR
15:20
TR0931
GS2207
MR
13:20
04719 B
2
70
MR
15:20
TR0931
GS2207
MR
13:35
04733 B
2
35
MR
15:40
TR0931
GS2207
MR
13:45
04736 B
2
40
MR
15:40
TR0931
GS2207
13:55
04740 B
2
20
MR
15:40
TR0931
GS2207
MR
14:05
04742 A
2
30
MR
15:40
TR0931
GS2207
MR

--- page 5 of 8 ---
CYG-F-022 rev 5
Sheet page 5
Deseret Peak Cooperative Laboratory, Cytogenetics    CYG-F-022 Downtime bench sheet    Mon 13 July 2026
LIS unavailable. Case numbers are DP26-. Wall clock times. Initial every line.
A. Culture set-up and care
Time
Case, culture
Done
Hood
INC
Medium / other lot
Mitogen lot
Init
Remarks
10:05
04688 C
Fed
2
AM2236
LG
Good colonies
10:08
04691 C
Fed
1
AM2236
LG
Good colonies
10:12
04697 C
Fed
2
AM2236
LG
Colonies spreading again, approx 9
10:15
04694 C
Fed
2
AM2236
LG
10:18
04690 C
Fed
2
AM2236
LG
15:20
04701 A,B
Closed
2
LG
Day 11. No growth, closed
B. Manual harvest
Case, culture
Colcemid on
Hypotonic on
First fix on
Colcemid lot
Init
Remarks
04685 A
11:10
11:40
12:00
KC0522
KP
Trypsin TR0931
04685 B
11:10
11:40
12:00
KC0522
KP
Trypsin TR0931
C. Harvester load, HX-2 run 0713-01, dish tray, loaded 08:40, loaded by: KP
Pos
Case, culture
Arrest min
Hypo min
1
04697 A
20
25
2
04697 B
20
25
C. Harvester load, HX-2 run 0713-02, tube rack, loaded 13:30, loaded by: DB
Pos
Case, culture
Arrest min
Hypo min
1
04745 A
20
20
2
04745 B
20
20
3
04749 A
20
20
4
04749 B
20
20
5
04747 B
20
20
D. Slides and banding
Slides at
Case, culture
Slides
Mets / slide
Init
Banded at
Trypsin lot
Giemsa lot
Init
Remarks
13:00
04731 A
3
2
LG
15:10
TR0931
GS2207
LG
13:05
04731 B
3
2
LG
15:10
TR0931
GS2207
LG
13:15
04734 A
2
3
LG
15:10
TR0931
GS2207
LG
13:20
04734 B
2
2
LG
15:10
TR0931
GS2207
LG
13:30
04738 A
2
90
LG
15:10
TR0931
GS2207
LG
13:35
04738 B
2
3
LG
15:10
TR0931
GS2207
LG
13:45
04729 A
3
2
LG
15:10
TR0931
GS2207
LG
13:50
04729 B
3
3
LG
15:10
TR0931
GS2207
LG
14:00
04741 A
2
80
LG
15:10
TR0931
GS2207
LG
14:05
04741 B
2
95
LG
15:10
TR0931
GS2207
LG
14:15
04747 A
2
6
LG
16:00
TR0931
GS2207
LG

--- page 6 of 8 ---
CYG-F-022 rev 5
Sheet page 6
Slides at
Case, culture
Slides
Mets / slide
Init
Banded at
Trypsin lot
Giemsa lot
Init
Remarks
14:25
04742 B
2
35
LG
16:00
TR0931
GS2207
LG
14:35
04743 A
2
30
LG
16:00
TR0931
GS2207
LG
14:40
04743 B
2
30
LG
16:00
TR0931
GS2207
LG

--- page 7 of 8 ---
CYG-F-022 rev 5
Sheet page 7
Deseret Peak Cooperative Laboratory, Cytogenetics    CYG-F-022 Downtime bench sheet    Tue 14 July 2026
LIS unavailable. Case numbers are DP26-. Wall clock times. Initial every line.
A. Culture set-up and care
Time
Case, culture
Done
Hood
INC
Medium / other lot
Mitogen lot
Init
Remarks
14:00
04694 C
Closed
2
LG
Reserve not needed
14:00
04690 C
Closed
2
LG
Reserve not needed
D. Slides and banding
Slides at
Case, culture
Slides
Mets / slide
Init
Banded at
Trypsin lot
Giemsa lot
Init
Remarks
09:10
04697 A
1
MR
11:20
TR0931
GS2207
MR
09:15
04697 B
1
MR
11:20
TR0931
GS2207
MR
09:30
04685 A
2
45
MR
11:20
TR0931
GS2207
MR
09:35
04685 B
2
50
MR
11:20
TR0931
GS2207
MR
10:00
04745 A
2
80
KP
13:00
TR0931
GS2207
KP
10:05
04745 B
2
75
KP
13:00
TR0931
GS2207
KP
10:15
04749 A
2
95
KP
13:00
TR0931
GS2207
KP
10:20
04749 B
2
85
KP
13:00
TR0931
GS2207
KP
10:30
04747 B
2
110
KP
13:00
TR0931
GS2207
KP

--- page 8 of 8 ---
CYG-F-022 rev 5
Sheet page 8
Deseret Peak Cooperative Laboratory, Cytogenetics    CYG-F-022 Downtime bench sheet    Wed 15 July 2026
LIS unavailable. Case numbers are DP26-. Wall clock times. Initial every line.
A. Culture set-up and care
Time
Case, culture
Done
Hood
INC
Medium / other lot
Mitogen lot
Init
Remarks
17:35
04688 C
Fed
2
AM2236
LG
LIS back up, entered live
17:35
04691 C
Fed
1
AM2236
LG
LIS back up, entered live
17:40
04697 C
Fed
2
AM2236
LG
LIS back up, entered live
D. Slides and banding
Slides at
Case, culture
Slides
Mets / slide
Init
Banded at
Trypsin lot
Giemsa lot
Init
Remarks
08:30
04734 A
2
3
KP
10:15
TR0931
GS2207
KP
Extra slides, rest of pellet
08:35
04734 B
2
2
KP
10:15
TR0931
GS2207
KP
Extra slides, rest of pellet
```

## HX2\_event\_log\_08-15Jul2026.txt

[Open the file](inputs/HX2_event_log_08-15Jul2026.txt) · text, 7 KB

```
HX-2 ROBOTIC HARVESTER  S/N HX2-20417  FW 3.8.1
EVENT LOG EXPORT  08-JUL-2026 TO 15-JUL-2026
CONTROLLER CLOCK: MST (UTC-07:00)  DST ADJUST: OFF
================================================================
2026-07-08 06:31:50  POWER ON. SELF TEST OK
2026-07-08 06:34:50  PRIME LINES 1-4 OK  COLCEMID KC0518  KCL HY3307  FIX 3:1 FRESH
2026-07-08 08:05:08  LOGIN KPERRY
2026-07-08 08:05:42  RUN 0708-01 OPEN  CARRIER DISH TRAY
2026-07-08 08:06:18  POS 01 BARCODE OK 04688-A
2026-07-08 08:06:26  POS 02 BARCODE OK 04690-A
2026-07-08 08:13:50  METHOD INSITU-AF v4  ARREST 20 MIN  HYPO 25 MIN  FIX X3
2026-07-08 08:14:10  STEP 1 ARREST DISPENSE  ALL POS
2026-07-08 08:34:32  STEP 2 HYPOTONIC DISPENSE  ALL POS
2026-07-08 08:59:46  STEP 3 FIX 1 DISPENSE
2026-07-08 09:11:46  STEP 4 FIX 2 DISPENSE
2026-07-08 09:23:46  STEP 5 FIX 3 DISPENSE
2026-07-08 09:36:54  RUN 0708-01 COMPLETE  2 POS
2026-07-08 09:36:58  LABEL PRINTED  POS 01  04688-A
2026-07-08 09:37:02  LABEL PRINTED  POS 02  04690-A
2026-07-08 09:39:02  RINSE CYCLE OK
2026-07-08 09:39:42  LOGOUT
2026-07-09 06:31:35  POWER ON. SELF TEST OK
2026-07-09 06:34:35  PRIME LINES 1-4 OK  COLCEMID KC0518  KCL HY3307  FIX 3:1 FRESH
2026-07-09 08:07:09  LOGIN KPERRY
2026-07-09 08:07:43  RUN 0709-01 OPEN  CARRIER DISH TRAY
2026-07-09 08:08:19  POS 01 BARCODE OK 04691-A
2026-07-09 08:08:27  POS 02 BARCODE OK 04694-A
2026-07-09 08:16:21  METHOD INSITU-AF v4  ARREST 20 MIN  HYPO 25 MIN  FIX X3
2026-07-09 08:16:41  STEP 1 ARREST DISPENSE  ALL POS
2026-07-09 08:36:59  STEP 2 HYPOTONIC DISPENSE  ALL POS
2026-07-09 09:02:08  STEP 3 FIX 1 DISPENSE
2026-07-09 09:14:08  STEP 4 FIX 2 DISPENSE
2026-07-09 09:26:08  STEP 5 FIX 3 DISPENSE
2026-07-09 09:39:16  RUN 0709-01 COMPLETE  2 POS
2026-07-09 09:39:20  LABEL PRINTED  POS 01  04691-A
2026-07-09 09:39:24  LABEL PRINTED  POS 02  04694-A
2026-07-09 09:41:24  RINSE CYCLE OK
2026-07-09 09:42:04  LOGOUT
2026-07-10 06:31:55  POWER ON. SELF TEST OK
2026-07-10 06:34:55  PRIME LINES 1-4 OK  COLCEMID KC0518  KCL HY3307  FIX 3:1 FRESH
2026-07-10 08:17:04  LOGIN MROBERTS
2026-07-10 08:17:38  RUN 0710-01 OPEN  CARRIER DISH TRAY
2026-07-10 08:18:14  POS 01 BARCODE OK 04694-B
2026-07-10 08:18:23  POS 02 BARCODE OK 04690-B
2026-07-10 08:18:31  POS 05 BARCODE NO READ
2026-07-10 08:18:58  POS 05 ID KEYED 04691-B
2026-07-10 08:19:06  POS 06 BARCODE NO READ
2026-07-10 08:19:36  POS 06 ID KEYED 04688-B
2026-07-10 08:25:45  METHOD INSITU-AF v4  ARREST 20 MIN  HYPO 25 MIN  FIX X3
2026-07-10 08:26:05  STEP 1 ARREST DISPENSE  ALL POS
2026-07-10 08:46:30  STEP 2 HYPOTONIC DISPENSE  ALL POS
2026-07-10 09:11:41  STEP 3 FIX 1 DISPENSE
2026-07-10 09:23:41  STEP 4 FIX 2 DISPENSE
2026-07-10 09:35:41  STEP 5 FIX 3 DISPENSE
2026-07-10 09:48:49  RUN 0710-01 COMPLETE  4 POS
2026-07-10 09:48:53  LABEL PRINTED  POS 01  04694-B
2026-07-10 09:48:57  LABEL PRINTED  POS 02  04690-B
2026-07-10 09:49:01  LABEL PRINTED  POS 05  04691-B
2026-07-10 09:49:05  LABEL PRINTED  POS 06  04688-B
2026-07-10 09:51:05  RINSE CYCLE OK
2026-07-10 09:51:45  LOGOUT
2026-07-10 13:02:02  LOGIN DBEGAY
2026-07-10 13:02:36  RUN 0710-02 OPEN  CARRIER TUBE RACK
2026-07-10 13:03:12  POS 01 BARCODE OK 04719-A
2026-07-10 13:03:19  POS 02 BARCODE OK 04719-B
2026-07-10 13:11:10  METHOD SUSP-72 v6  ARREST 20 MIN  HYPO 20 MIN  FIX X3
2026-07-10 13:11:30  STEP 1 ARREST DISPENSE  ALL POS
2026-07-10 13:31:45  STEP 2 HYPOTONIC DISPENSE  ALL POS
2026-07-10 13:51:53  STEP 3 FIX 1 DISPENSE
2026-07-10 14:03:53  STEP 4 FIX 2 DISPENSE
2026-07-10 14:15:53  STEP 5 FIX 3 DISPENSE
2026-07-10 14:29:01  RUN 0710-02 COMPLETE  2 POS
2026-07-10 14:29:05  LABEL PRINTED  POS 01  04719-A
2026-07-10 14:29:09  LABEL PRINTED  POS 02  04719-B
2026-07-10 14:31:09  RINSE CYCLE OK
2026-07-10 14:31:49  LOGOUT
2026-07-11 06:31:59  POWER ON. SELF TEST OK
2026-07-11 06:34:59  PRIME LINES 1-4 OK  COLCEMID KC0518  KCL HY3307  FIX 3:1 FRESH
2026-07-11 09:24:45  LOGIN DBEGAY
2026-07-11 09:25:19  RUN 0711-01 OPEN  CARRIER TUBE RACK
2026-07-11 09:25:55  POS 01 BARCODE OK 04731-A
2026-07-11 09:26:04  POS 02 BARCODE OK 04731-B
2026-07-11 09:26:13  POS 03 BARCODE OK 04734-A
2026-07-11 09:26:19  POS 04 BARCODE OK 04734-B
2026-07-11 09:26:25  POS 05 BARCODE OK 04738-A
2026-07-11 09:26:34  POS 06 BARCODE OK 04738-B
2026-07-11 09:26:40  POS 07 BARCODE OK 04729-A
2026-07-11 09:26:46  POS 08 BARCODE OK 04729-B
2026-07-11 09:26:53  POS 09 BARCODE OK 04741-A
2026-07-11 09:27:01  POS 10 BARCODE OK 04741-B
2026-07-11 09:33:48  METHOD SUSP-72 v6  ARREST 20 MIN  HYPO 20 MIN  FIX X3
2026-07-11 09:34:08  STEP 1 ARREST DISPENSE  ALL POS
2026-07-11 09:51:20  ALARM W14 WASTE BOTTLE FULL. RUN PAUSED AT STEP 1
2026-07-11 10:38:11  ALARM W14 CLEARED DBEGAY. RUN RESUMED
2026-07-11 10:41:14  STEP 2 HYPOTONIC DISPENSE  ALL POS
2026-07-11 11:01:31  STEP 3 FIX 1 DISPENSE
2026-07-11 11:13:31  STEP 4 FIX 2 DISPENSE
2026-07-11 11:25:31  STEP 5 FIX 3 DISPENSE
2026-07-11 11:38:39  RUN 0711-01 COMPLETE  10 POS
2026-07-11 11:38:43  LABEL PRINTED  POS 01  04731-A
2026-07-11 11:38:47  LABEL PRINTED  POS 02  04731-B
2026-07-11 11:38:51  LABEL PRINTED  POS 03  04734-A
2026-07-11 11:38:55  LABEL PRINTED  POS 04  04734-B
2026-07-11 11:38:59  LABEL PRINTED  POS 05  04738-A
2026-07-11 11:39:03  LABEL PRINTED  POS 06  04738-B
2026-07-11 11:39:07  LABEL PRINTED  POS 07  04729-A
2026-07-11 11:39:11  LABEL PRINTED  POS 08  04729-B
2026-07-11 11:39:15  LABEL PRINTED  POS 09  04741-A
2026-07-11 11:39:19  LABEL PRINTED  POS 10  04741-B
2026-07-11 11:41:19  RINSE CYCLE OK
2026-07-11 11:41:59  LOGOUT
2026-07-13 06:31:03  POWER ON. SELF TEST OK
2026-07-13 06:34:03  PRIME LINES 1-4 OK  COLCEMID KC0518  KCL HY3307  FIX 3:1 FRESH
2026-07-13 07:42:53  LOGIN KPERRY
2026-07-13 07:43:27  RUN 0713-01 OPEN  CARRIER DISH TRAY
2026-07-13 07:44:03  POS 01 BARCODE OK 04697-A
2026-07-13 07:44:10  POS 02 BARCODE OK 04697-B
2026-07-13 07:52:00  METHOD INSITU-AF v4  ARREST 20 MIN  HYPO 25 MIN  FIX X3
2026-07-13 07:52:20  STEP 1 ARREST DISPENSE  ALL POS
2026-07-13 08:12:40  STEP 2 HYPOTONIC DISPENSE  ALL POS
2026-07-13 08:37:52  STEP 3 FIX 1 DISPENSE
2026-07-13 08:49:52  STEP 4 FIX 2 DISPENSE
2026-07-13 09:01:52  STEP 5 FIX 3 DISPENSE
2026-07-13 09:15:00  RUN 0713-01 COMPLETE  2 POS
2026-07-13 09:15:04  LABEL PRINTED  POS 01  04697-A
2026-07-13 09:15:08  LABEL PRINTED  POS 02  04697-B
2026-07-13 09:17:08  RINSE CYCLE OK
2026-07-13 09:17:48  LOGOUT
2026-07-13 12:32:28  LOGIN DBEGAY
2026-07-13 12:33:02  RUN 0713-02 OPEN  CARRIER TUBE RACK
2026-07-13 12:33:38  POS 01 BARCODE OK 04745-A
2026-07-13 12:33:46  POS 02 BARCODE OK 04745-B
2026-07-13 12:33:52  POS 03 BARCODE NO READ
2026-07-13 12:34:14  POS 03 ID KEYED 04749-A
2026-07-13 12:34:21  POS 04 BARCODE OK 04749-B
2026-07-13 12:34:30  POS 05 BARCODE OK 04747-B
2026-07-13 12:41:35  METHOD SUSP-72 v6  ARREST 20 MIN  HYPO 20 MIN  FIX X3
2026-07-13 12:41:55  STEP 1 ARREST DISPENSE  ALL POS
2026-07-13 13:02:14  STEP 2 HYPOTONIC DISPENSE  ALL POS
2026-07-13 13:22:24  STEP 3 FIX 1 DISPENSE
2026-07-13 13:34:24  STEP 4 FIX 2 DISPENSE
2026-07-13 13:46:24  STEP 5 FIX 3 DISPENSE
2026-07-13 13:59:32  RUN 0713-02 COMPLETE  5 POS
2026-07-13 13:59:36  LABEL PRINTED  POS 01  04745-A
2026-07-13 13:59:40  LABEL PRINTED  POS 02  04745-B
2026-07-13 13:59:44  LABEL PRINTED  POS 03  04749-A
2026-07-13 13:59:48  LABEL PRINTED  POS 04  04749-B
2026-07-13 13:59:52  LABEL PRINTED  POS 05  04747-B
2026-07-13 14:01:52  RINSE CYCLE OK
2026-07-13 14:02:32  LOGOUT
```

## Incubator\_monitor\_08-15Jul2026.csv

[Open the file](inputs/Incubator_monitor_08-15Jul2026.csv) · CSV table, 83 KB

| timestamp\_utc | unit | temp\_c | co2\_pct | rh\_pct | alarm |
|---|---|---|---|---|---|
| 2026-07-08T06:00Z | INC-1 | 37.0 | 5.0 | 94 |   |
| 2026-07-08T06:00Z | INC-2 | 37.0 | 5.0 | 93 |   |
| 2026-07-08T06:00Z | INC-3 | 36.9 | 5.1 | 92 |   |
| 2026-07-08T06:15Z | INC-1 | 37.0 | 4.9 | 94 |   |
| 2026-07-08T06:15Z | INC-2 | 37.0 | 5.0 | 95 |   |
| 2026-07-08T06:15Z | INC-3 | 37.0 | 4.9 | 95 |   |
| 2026-07-08T06:30Z | INC-1 | 37.1 | 5.1 | 94 |   |
| 2026-07-08T06:30Z | INC-2 | 37.0 | 5.1 | 94 |   |
| 2026-07-08T06:30Z | INC-3 | 37.0 | 4.9 | 93 |   |
| 2026-07-08T06:45Z | INC-1 | 37.0 | 5.0 | 94 |   |
| 2026-07-08T06:45Z | INC-2 | 37.1 | 5.0 | 92 |   |
| 2026-07-08T06:45Z | INC-3 | 37.0 | 4.8 | 93 |   |
| 2026-07-08T07:00Z | INC-1 | 37.0 | 5.0 | 94 |   |
| 2026-07-08T07:00Z | INC-2 | 37.0 | 5.0 | 93 |   |
| 2026-07-08T07:00Z | INC-3 | 37.1 | 5.0 | 94 |   |
| 2026-07-08T07:15Z | INC-1 | 37.0 | 5.1 | 94 |   |
| 2026-07-08T07:15Z | INC-2 | 37.0 | 5.0 | 94 |   |
| 2026-07-08T07:15Z | INC-3 | 37.0 | 5.0 | 94 |   |
| 2026-07-08T07:30Z | INC-1 | 37.0 | 5.1 | 94 |   |
| 2026-07-08T07:30Z | INC-2 | 37.1 | 5.0 | 94 |   |
| 2026-07-08T07:30Z | INC-3 | 37.0 | 5.1 | 94 |   |
| 2026-07-08T07:45Z | INC-1 | 36.9 | 4.9 | 92 |   |
| 2026-07-08T07:45Z | INC-2 | 37.1 | 5.1 | 93 |   |
| 2026-07-08T07:45Z | INC-3 | 36.9 | 4.9 | 93 |   |
| 2026-07-08T08:00Z | INC-1 | 37.0 | 5.0 | 94 |   |
| 2026-07-08T08:00Z | INC-2 | 37.0 | 5.0 | 94 |   |
| 2026-07-08T08:00Z | INC-3 | 36.9 | 5.0 | 94 |   |
| 2026-07-08T08:15Z | INC-1 | 36.9 | 5.1 | 95 |   |
| 2026-07-08T08:15Z | INC-2 | 37.0 | 5.0 | 94 |   |
| 2026-07-08T08:15Z | INC-3 | 37.1 | 5.0 | 94 |   |
| 2026-07-08T08:30Z | INC-1 | 36.9 | 5.1 | 93 |   |
| 2026-07-08T08:30Z | INC-2 | 37.0 | 5.0 | 94 |   |
| 2026-07-08T08:30Z | INC-3 | 37.1 | 4.9 | 94 |   |
| 2026-07-08T08:45Z | INC-1 | 36.9 | 4.9 | 94 |   |
| 2026-07-08T08:45Z | INC-2 | 37.0 | 4.9 | 93 |   |
| 2026-07-08T08:45Z | INC-3 | 37.1 | 5.0 | 93 |   |
| 2026-07-08T09:00Z | INC-1 | 37.0 | 4.9 | 94 |   |
| 2026-07-08T09:00Z | INC-2 | 37.1 | 5.0 | 94 |   |
| 2026-07-08T09:00Z | INC-3 | 36.9 | 5.1 | 94 |   |
| 2026-07-08T09:15Z | INC-1 | 37.1 | 5.1 | 93 |   |
| 2026-07-08T09:15Z | INC-2 | 37.0 | 4.9 | 95 |   |
| 2026-07-08T09:15Z | INC-3 | 37.0 | 5.1 | 93 |   |
| 2026-07-08T09:30Z | INC-1 | 37.0 | 4.9 | 94 |   |
| 2026-07-08T09:30Z | INC-2 | 37.1 | 4.8 | 93 |   |
| 2026-07-08T09:30Z | INC-3 | 37.0 | 4.9 | 93 |   |
| 2026-07-08T09:45Z | INC-1 | 37.1 | 4.9 | 95 |   |
| 2026-07-08T09:45Z | INC-2 | 36.9 | 4.8 | 94 |   |
| 2026-07-08T09:45Z | INC-3 | 37.1 | 5.0 | 95 |   |
| 2026-07-08T10:00Z | INC-1 | 36.9 | 4.9 | 94 |   |
| 2026-07-08T10:00Z | INC-2 | 37.0 | 5.0 | 93 |   |
| 2026-07-08T10:00Z | INC-3 | 37.0 | 5.0 | 94 |   |
| 2026-07-08T10:15Z | INC-1 | 37.0 | 5.0 | 95 |   |
| 2026-07-08T10:15Z | INC-2 | 37.0 | 5.0 | 94 |   |
| 2026-07-08T10:15Z | INC-3 | 36.9 | 5.0 | 95 |   |
| 2026-07-08T10:30Z | INC-1 | 37.0 | 4.9 | 93 |   |
| 2026-07-08T10:30Z | INC-2 | 37.0 | 4.9 | 93 |   |
| 2026-07-08T10:30Z | INC-3 | 37.0 | 5.0 | 94 |   |
| 2026-07-08T10:45Z | INC-1 | 37.0 | 5.0 | 95 |   |
| 2026-07-08T10:45Z | INC-2 | 37.1 | 5.0 | 93 |   |

… (2,173 more rows in the original file)

## LIS\_snapshot\_08Jul2026\_0530.xlsx

[Open the file](inputs/LIS_snapshot_08Jul2026_0530.xlsx) · Excel workbook, 9 KB

**Sheet: Accessions**

| Accession | Account | Account\_Name | Specimen\_Type | Culture\_Method | Study\_Ordered | Sex | Age\_or\_GA | Indication | Received | Prior\_Results\_In\_LIS |
|---|---|---|---|---|---|---|---|---|---|---|
| DP26-04685 | UGR01 | Upper Green Regional Health | Amniotic fluid | Flask, trypsinized | G-banded karyotype | F | GA 16w4d | Abnormal NIPS, increased risk rare autosomal trisomy | 2026-06-26 14:10 | AF-FISH 29Jun: 13,18,21 x2; X2 Y0; 50 nuc |
| DP26-04688 | UGR01 | Upper Green Regional Health | Amniotic fluid | In situ coverslip | G-banded karyotype | U | GA 17w2d | Advanced maternal age, increased NT | 2026-06-29 11:25 | AF-FISH 01Jul: 13,18,21 x2; X1 Y1; 50 nuc |
| DP26-04690 | CFW03 | Cache Front Women's and Cancer Clinics | Amniotic fluid | In situ coverslip | G-banded karyotype | U | GA 16w0d | Family history of translocation | 2026-06-29 15:40 | AF-FISH 01Jul: 13,18,21 x2; X2 Y0; 50 nuc |
| DP26-04691 | UGR01 | Upper Green Regional Health | Amniotic fluid | In situ coverslip | G-banded karyotype | U | GA 16w6d | Echogenic bowel on ultrasound | 2026-06-30 10:05 | AF-FISH 02Jul: 13,18,21 x2; X2 Y0; 50 nuc |
| DP26-04694 | UGR01 | Upper Green Regional Health | Amniotic fluid | In situ coverslip | G-banded karyotype | U | GA 18w1d | Advanced maternal age | 2026-06-30 13:50 | AF-FISH 02Jul: 13,18,21 x2; X1 Y1; 50 nuc |
| DP26-04697 | UGR01 | Upper Green Regional Health | Amniotic fluid | In situ coverslip | G-banded karyotype | U | GA 17w5d | Fetal cardiac defect | 2026-07-01 12:30 | AF-FISH 03Jul: 13,18,21 x2; X2 Y0; 50 nuc |
| DP26-04701 | UGR01 | Upper Green Regional Health | Products of conception | Flask, explant | G-banded karyotype | U | GA 9w | Second pregnancy loss | 2026-07-02 09:15 | None |
| DP26-04719 | UGR01 | Upper Green Regional Health | Peripheral blood | Suspension | G-banded karyotype | F | 34 y | Recurrent pregnancy loss | 2026-07-07 11:20 | None |
| DP26-04729 | TVP07 | Tooele Valley Pediatrics | Peripheral blood | Suspension | G-banded karyotype | M | 6 y | Autism spectrum disorder | 2026-07-08 09:05 | None |
| DP26-04731 | UGR01 | Upper Green Regional Health | Peripheral blood | Suspension | G-banded karyotype | M | 3 y | Global developmental delay | 2026-07-08 09:20 | None |
| DP26-04733 | UGR01 | Upper Green Regional Health | Bone marrow | Suspension | G-banded karyotype | M | 71 y | Macrocytic anemia, r/o MDS | 2026-07-08 09:20 | None |
| DP26-04734 | UGR01 | Upper Green Regional Health | Peripheral blood | Suspension | G-banded karyotype | M | 36 y | Primary infertility | 2026-07-08 09:20 | None |
| DP26-04736 | UGR01 | Upper Green Regional Health | Bone marrow | Suspension | G-banded karyotype | F | 58 y | Thrombocytosis, r/o MPN | 2026-07-08 09:20 | None |
| DP26-04738 | UGR01 | Upper Green Regional Health | Peripheral blood | Suspension | G-banded karyotype | F | 14 m | Dysmorphic features, VSD | 2026-07-08 13:45 | None |
| DP26-04740 | UGR01 | Upper Green Regional Health | Bone marrow | Suspension | G-banded karyotype | F | 64 y | AML, post-induction day 35 | 2026-07-08 13:45 | None |
| DP26-04741 | TVP07 | Tooele Valley Pediatrics | Peripheral blood | Suspension | G-banded karyotype | F | 29 y | Parent of child with deletion | 2026-07-08 12:10 | None |
| DP26-04742 | UGR01 | Upper Green Regional Health | Bone marrow | Suspension | G-banded karyotype | F | 77 y | Anemia with thrombocytosis, r/o MDS | 2026-07-09 09:10 | None |
| DP26-04743 | CFW03 | Cache Front Women's and Cancer Clinics | Bone marrow | Suspension | G-banded karyotype | M | 69 y | Pancytopenia | 2026-07-09 09:40 | None |
| DP26-04745 | UGR01 | Upper Green Regional Health | Peripheral blood | Suspension | G-banded karyotype | M | 31 y | Partner of 04719, recurrent loss | 2026-07-10 08:40 | None |
| DP26-04747 | UGR01 | Upper Green Regional Health | Bone marrow | Suspension | G-banded karyotype | F | 66 y | Neutropenia, r/o MDS | 2026-07-10 08:40 | None |
| DP26-04749 | UGR01 | Upper Green Regional Health | Peripheral blood | Suspension | G-banded karyotype | F | 27 y | Unexplained infertility | 2026-07-10 11:55 | None |

**Sheet: Cultures**

| Accession | Culture | Setup | Setup\_By | Incubator | Medium\_Lot | Mitogen\_Lot | Remark | Status\_at\_0530\_08Jul |
|---|---|---|---|---|---|---|---|---|
| DP26-04685 | A | 2026-06-26 15:30 | MR | INC-3 | AM2231 | none | Primary flask. Scant pellet, two flasks only | In culture |
| DP26-04685 | B | 2026-06-26 15:30 | MR | INC-3 | AM2231 | none | Primary flask | In culture |
| DP26-04688 | A | 2026-06-29 13:40 | LG | INC-2 | AM2231 | none | Primary dish | In culture |
| DP26-04688 | B | 2026-06-29 13:40 | LG | INC-2 | AM2231 | none | Primary dish | In culture |
| DP26-04688 | C | 2026-06-29 13:40 | LG | INC-2 | AM2231 | none | Primary dish, reserve | In culture |
| DP26-04690 | A | 2026-06-29 16:30 | LG | INC-2 | AM2231 | none | Primary dish | In culture |
| DP26-04690 | B | 2026-06-29 16:30 | LG | INC-2 | AM2231 | none | Primary dish | In culture |
| DP26-04690 | C | 2026-06-29 16:30 | LG | INC-2 | AM2231 | none | Primary dish, reserve | In culture |
| DP26-04691 | A | 2026-06-30 11:30 | LG | INC-1 | AM2231 | none | Primary dish | In culture |
| DP26-04691 | B | 2026-06-30 11:30 | LG | INC-1 | AM2231 | none | Primary dish | In culture |
| DP26-04691 | C | 2026-06-30 11:30 | LG | INC-1 | AM2231 | none | Primary dish, reserve | In culture |
| DP26-04694 | A | 2026-06-30 15:10 | MR | INC-2 | AM2231 | none | Primary dish | In culture |
| DP26-04694 | B | 2026-06-30 15:10 | MR | INC-2 | AM2231 | none | Primary dish | In culture |
| DP26-04694 | C | 2026-06-30 15:10 | MR | INC-2 | AM2231 | none | Primary dish, reserve | In culture |
| DP26-04697 | A | 2026-07-01 14:20 | LG | INC-2 | AM2231 | none | Primary dish | In culture |
| DP26-04697 | B | 2026-07-01 14:20 | LG | INC-2 | AM2231 | none | Primary dish | In culture |
| DP26-04697 | C | 2026-07-01 14:20 | LG | INC-2 | AM2231 | none | Primary dish, reserve | In culture |
| DP26-04701 | A | 2026-07-02 10:50 | LG | INC-2 | AM2231 | none | Macerated, no villi identified. Membrane/decidua only, set at request | In culture |
| DP26-04701 | B | 2026-07-02 10:50 | LG | INC-2 | AM2231 | none | Macerated, no villi identified. Membrane/decidua only, set at request | In culture |
| DP26-04719 | A | 2026-07-07 14:00 | DB | INC-2 | RP4410 | PH6117 |   | In culture |
| DP26-04719 | B | 2026-07-07 14:00 | DB | INC-2 | RP4410 | PH6117 |   | In culture |

## Metaphase\_score\_sheets\_Jul2026.xlsx

[Open the file](inputs/Metaphase_score_sheets_Jul2026.xlsx) · Excel workbook, 36 KB

**Sheet: 04685**

| CYG-F-027 Metaphase score sheet |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Accession | DP26-04685 |   | Specimen | Amniotic fluid |   |   |   |   |   |   |
| Band level | 475 |   |   |   |   |   |   |   |   |   |
| Analyst 1 | L. Guerrero |   | 14 Jul 2026 | 14:30 | 16:10 |   |   |   |   |   |
| Analyst 2 | K. Perry |   | 15 Jul 2026 | 11:00 | 12:30 |   |   |   |   |   |
| Cell | Slide | Colony | Scope | X | Y | Count | Sex ch. | Level | Remarks | Init |
| 1 | 04685-A-01 |   | BF-1 | 124 | 20.8 | 46 | XX | C |   | LG |
| 2 | 04685-A-01 |   | BF-1 | 140.6 | 18.7 | 46 | XX | K |   | LG |
| 3 | 04685-A-01 |   | BF-1 | 122.1 | 8.9 | 47 | XX | K | +20 | LG |
| 4 | 04685-A-01 |   | BF-1 | 134.4 | 9 | 46 | XX | C |   | LG |
| 5 | 04685-A-01 |   | BF-1 | 133 | 17.9 | 46 | XX | C |   | LG |
| 6 | 04685-A-01 |   | BF-1 | 130.9 | 13 | 45 | XX | C | -19 | LG |
| 7 | 04685-A-02 |   | BF-1 | 144.5 | 15.9 | 46 | XX | C |   | LG |
| 8 | 04685-A-02 |   | BF-1 | 130.7 | 14.9 | 47 | XX | A | +20 | LG |
| 9 | 04685-A-02 |   | BF-1 | 143.2 | 13.5 | 46 | XX | C |   | LG |
| 10 | 04685-A-02 |   | BF-1 | 140.3 | 16.3 | 46 | XX | C |   | LG |
| 11 | 04685-B-01 |   | BF-3 | 140 | 11.8 | 46 | XX | C |   | KP |
| 12 | 04685-B-01 |   | BF-3 | 121.9 | 16.2 | 47 | XX | A | +20 | KP |
| 13 | 04685-B-01 |   | BF-3 | 131.9 | 13.8 | 46 | XX | C |   | KP |
| 14 | 04685-B-01 |   | BF-3 | 118.8 | 11.4 | 46 | XX | C |   | KP |
| 15 | 04685-B-01 |   | BF-3 | 124.6 | 8.1 | 47 | XX | K | +20 | KP |
| 16 | 04685-B-01 |   | BF-3 | 138.5 | 18.2 | 46 | XX | C |   | KP |
| 17 | 04685-B-02 |   | BF-3 | 137.7 | 11.8 | 46 | XX | C |   | KP |
| 18 | 04685-B-02 |   | BF-3 | 128.2 | 11.6 | 46 | XX | C |   | KP |
| 19 | 04685-B-02 |   | BF-3 | 117.8 | 17.9 | 46 | XX | C |   | KP |
| 20 | 04685-B-02 |   | BF-3 | 140.4 | 11.7 | 46 | XX | C |   | KP |
| Tally | 20 cells / 5 anal / 3 kary. 2 flasks. +20 seen in both flasks. KP |   |   |   |   |   |   |   |   |   |

**Sheet: 04688**

| CYG-F-027 Metaphase score sheet |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Accession | DP26-04688 |   | Specimen | Amniotic fluid |   |   |   |   |   |   |
| Band level | 450 |   |   |   |   |   |   |   |   |   |
| Analyst 1 | D. Begay |   | 10 Jul 2026 | 15:05 | 16:20 |   |   |   |   |   |
| Analyst 2 | M. Roberts |   | 13 Jul 2026 | 09:40 | 10:50 |   |   |   |   |   |
| Cell | Slide | Colony | Scope | X | Y | Count | Sex ch. | Level | Remarks | Init |
| 1 | 04688-A-01 | A1 | BF-1 | 111.3 | 14.1 | 46 | XY | K |   | DB |
| 2 | 04688-A-01 | A2 | BF-1 | 127.5 | 18.9 | 46 | XY | C |   | DB |
| 3 | 04688-A-01 | A3 | BF-1 | 142 | 16.5 | 45 | XY | C | -22 | DB |
| 4 | 04688-A-01 | A4 | BF-1 | 136.2 | 11.6 | 46 | XY | A |   | DB |
| 5 | 04688-A-01 | A5 | BF-1 | 122.7 | 16.8 | 46 | XY | C |   | DB |
| 6 | 04688-A-01 | A6 | BF-1 | 133.4 | 8 | 46 | XY | A |   | DB |
| 7 | 04688-A-01 | A7 | BF-1 | 114.9 | 18.5 | 46 | XY | C |   | DB |
| 8 | 04688-A-01 | A8 | BF-1 | 143.6 | 10.8 | 46 | XY | C |   | DB |
| 9 | 04688-A-01 | A9 | BF-1 | 111.9 | 9.1 | 46 | XY | C |   | DB |
| 10 | 04688-A-01 | A10 | BF-1 | 118.4 | 12.3 | 46 | XY | C |   | DB |
| 11 | 04688-B-01 | B1 | BF-2 | 147.4 | 10.2 | 46 | XX | C |   | MR |
| 12 | 04688-B-01 | B2 | BF-2 | 119.7 | 10.7 | 46 | XX | K | inv9 variant, one homolog | MR |
| 13 | 04688-B-01 | B3 | BF-2 | 130 | 14.1 | 46 | XX | C |   | MR |
| 14 | 04688-B-01 | B4 | BF-2 | 139 | 13.3 | 46 | XX | C |   | MR |
| 15 | 04688-B-01 | B5 | BF-2 | 121.6 | 15.5 | 46 | XX | A | inv9 variant, one homolog | MR |
| 16 | 04688-B-01 | B6 | BF-2 | 124.4 | 18.7 | 46 | XX | C |   | MR |
| 17 | 04688-B-01 | B7 | BF-2 | 147.8 | 16.9 | 46 | XX | C |   | MR |
| 18 | 04688-B-01 | B8 | BF-2 | 141.3 | 6 | 46 | XX | C |   | MR |
| Tally | 18 cells / 5 anal / 2 kary. 18 colonies, 2 dishes. Dish A male, dish B all female: prob. maternal cell contamination. Told JC. MR |   |   |   |   |   |   |   |   |   |

**Sheet: 04691**

| CYG-F-027 Metaphase score sheet |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Accession | DP26-04691 |   | Specimen | Amniotic fluid |   |   |   |   |   |   |
| Band level | 450 |   |   |   |   |   |   |   |   |   |
| Analyst 1 | L. Guerrero |   | 13 Jul 2026 | 08:40 | 09:50 |   |   |   |   |   |
| Analyst 2 | K. Perry |   | 14 Jul 2026 | 14:10 | 15:20 |   |   |   |   |   |
| Cell | Slide | Colony | Scope | X | Y | Count | Sex ch. | Level | Remarks | Init |
| 1 | 04691-A-01 | A1 | BF-3 | 135.1 | 7.3 | 46 | XX | C |   | LG |
| 2 | 04691-A-01 | A2 | BF-3 | 117 | 8 | 46 | XX | K | inv9 variant, one homolog | LG |
| 3 | 04691-A-01 | A3 | BF-3 | 126.2 | 14.5 | 46 | XX | C |   | LG |
| 4 | 04691-A-01 | A4 | BF-3 | 142.9 | 20 | 46 | XX | C |   | LG |
| 5 | 04691-A-01 | A5 | BF-3 | 107.5 | 7.5 | 46 | XX | A | inv9 variant, one homolog | LG |
| 6 | 04691-A-01 | A6 | BF-3 | 116.7 | 12.7 | 46 | XX | C |   | LG |
| 7 | 04691-A-01 | A7 | BF-3 | 128.4 | 18.5 | 46 | XX | A | inv9 variant, one homolog | LG |
| 8 | 04691-A-01 | A8 | BF-3 | 134.1 | 16.2 | 46 | XX | C |   | LG |
| 9 | 04691-A-01 | A9 | BF-3 | 107.6 | 12.2 | 46 | XX | C |   | LG |
| 10 | 04691-B-01 | B1 | BF-1 | 127.4 | 11.8 | 46 | XY | K |   | KP |
| 11 | 04691-B-01 | B2 | BF-1 | 140.4 | 9.1 | 46 | XY | C |   | KP |
| 12 | 04691-B-01 | B3 | BF-1 | 132.5 | 11.3 | 46 | XY | C |   | KP |
| 13 | 04691-B-01 | B4 | BF-1 | 118.8 | 8.3 | 46 | XY | C |   | KP |
| 14 | 04691-B-01 | B5 | BF-1 | 136.3 | 19.4 | 46 | XY | A |   | KP |
| 15 | 04691-B-01 | B6 | BF-1 | 142.6 | 13 | 46 | XY | C |   | KP |
| 16 | 04691-B-01 | B7 | BF-1 | 139.1 | 15.4 | 46 | XY | C |   | KP |
| 17 | 04691-B-01 | B8 | BF-1 | 126.3 | 7.5 | 46 | XY | C |   | KP |
| 18 | 04691-B-01 | B9 | BF-1 | 107.3 | 20.2 | 46 | XY | C |   | KP |
| Tally | 18 cells / 5 anal / 2 kary. 18 colonies, 2 dishes. KP |   |   |   |   |   |   |   |   |   |

**Sheet: 04694**

| CYG-F-027 Metaphase score sheet |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Accession | DP26-04694 |   | Specimen | Amniotic fluid |   |   |   |   |   |   |
| Band level | 475 |   |   |   |   |   |   |   |   |   |
| Analyst 1 | L. Guerrero |   | 15 Jul 2026 | 09:00 | 11:10 |   |   |   |   |   |
| Cell | Slide | Colony | Scope | X | Y | Count | Sex ch. | Level | Remarks | Init |
| 1 | 04694-A-01 | A1 | BF-3 | 132.3 | 10.6 | 46 | XY | K |   | LG |
| 2 | 04694-A-01 | A2 | BF-3 | 126.7 | 7.4 | 46 | XY | C |   | LG |
| 3 | 04694-A-01 | A3 | BF-3 | 113.8 | 19.2 | 46 | XY | C |   | LG |
| 4 | 04694-A-01 | A4 | BF-3 | 116.3 | 9.9 | 45 | XY | C | -21 | LG |
| 5 | 04694-A-01 | A5 | BF-3 | 128.7 | 17.1 | 46 | XY | C |   | LG |
| 6 | 04694-A-01 | A6 | BF-3 | 136 | 15.6 | 46 | XY | A |   | LG |
| 7 | 04694-A-01 | A7 | BF-3 | 123.9 | 16 | 46 | XY | C |   | LG |
| 8 | 04694-A-01 | A8 | BF-3 | 142.4 | 9.6 | 46 | XY | A |   | LG |
| 9 | 04694-A-01 | A9 | BF-3 | 141.4 | 14.1 | 46 | XY | C |   | LG |
| 10 | 04694-B-01 | B1 | BF-3 | 139.4 | 15 | 46 | XY | C |   | LG |
| 11 | 04694-B-01 | B2 | BF-3 | 120.2 | 7.9 | 46 | XY | K |   | LG |
| 12 | 04694-B-01 | B3 | BF-3 | 129.1 | 11.2 | 46 | XY | C |   | LG |
| 13 | 04694-B-01 | B4 | BF-3 | 128.7 | 17.6 | 46 | XY | C |   | LG |
| 14 | 04694-B-01 | B5 | BF-3 | 109.7 | 11.1 | 46 | XY | C |   | LG |
| 15 | 04694-B-01 | B5 | BF-3 | 110.6 | 11.7 | 46 | XY | A |   | LG |
| 16 | 04694-B-01 | B6 | BF-3 | 132.1 | 7.6 | 46 | XY | C |   | LG |
| 17 | 04694-B-01 | B7 | BF-3 | 107.7 | 15.6 | 46 | XY | C |   | LG |
| 18 | 04694-B-01 | B8 | BF-3 | 144 | 13.8 | 46 | XY | C |   | LG |
| Tally | 18 cells / 5 anal / 2 kary. 2 dishes. LG |   |   |   |   |   |   |   |   |   |

**Sheet: 04697**

| CYG-F-027 Metaphase score sheet |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Accession | DP26-04697 |   | Specimen | Amniotic fluid |   |   |   |   |   |   |
| Band level | 450 |   |   |   |   |   |   |   |   |   |
| Analyst 1 | D. Begay |   | 14 Jul 2026 | 13:15 | 15:30 |   |   |   |   |   |
| Cell | Slide | Colony | Scope | X | Y | Count | Sex ch. | Level | Remarks | Init |
| 1 | 04697-A-01 | A1 | BF-1 | 130.2 | 18.2 | 46 | XX | K |   | DB |
| 2 | 04697-A-01 | A1 | BF-1 | 131.6 | 16.9 | 46 | XX | C |   | DB |
| 3 | 04697-A-01 | A1 | BF-1 | 130.4 | 17.1 | 46 | XX | C |   | DB |
| 4 | 04697-A-01 | A2 | BF-1 | 125.4 | 17.8 | 46 | XX | C |   | DB |
| 5 | 04697-A-01 | A2 | BF-1 | 124.4 | 16.8 | 46 | XX | A |   | DB |
| 6 | 04697-A-01 | A3 | BF-1 | 133.7 | 12.4 | 46 | XX | C |   | DB |
| 7 | 04697-A-01 | A3 | BF-1 | 132.5 | 12.4 | 45 | XX | C | -17 | DB |
| 8 | 04697-A-01 | A3 | BF-1 | 132.6 | 11.5 | 46 | XX | C |   | DB |
| 9 | 04697-A-01 | A4 | BF-1 | 142.3 | 13.4 | 46 | XX | A |   | DB |
| 10 | 04697-A-01 | A4 | BF-1 | 141.2 | 12.4 | 46 | XX | C |   | DB |
| 11 | 04697-A-01 | A5 | BF-1 | 114.9 | 11 | 46 | XX | C |   | DB |
| 12 | 04697-A-01 | A5 | BF-1 | 115.9 | 11.4 | 46 | XX | C |   | DB |
| 13 | 04697-B-01 | B1 | BF-1 | 143.8 | 19 | 46 | XX | K |   | DB |
| 14 | 04697-B-01 | B1 | BF-1 | 143 | 20.2 | 46 | XX | C |   | DB |
| 15 | 04697-B-01 | B1 | BF-1 | 144.9 | 19.9 | 46 | XX | C |   | DB |
| 16 | 04697-B-01 | B2 | BF-1 | 140.6 | 9.3 | 46 | XX | A |   | DB |
| 17 | 04697-B-01 | B2 | BF-1 | 140.7 | 8.4 | 46 | XX | C |   | DB |
| 18 | 04697-B-01 | B2 | BF-1 | 139.7 | 8.4 | 46 | XX | C |   | DB |
| 19 | 04697-B-01 | B3 | BF-1 | 123.5 | 15.4 | 46 | XX | C |   | DB |
| 20 | 04697-B-01 | B3 | BF-1 | 122.2 | 15.1 | 46 | XX | C |   | DB |
| Tally | 20 cells / 5 anal / 2 kary. 2 dishes. Count complete. DB |   |   |   |   |   |   |   |   |   |

**Sheet: 04719**

| CYG-F-027 Metaphase score sheet |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Accession | DP26-04719 |   | Specimen | Peripheral blood |   |   |   |   |   |   |
| Band level | 550 |   |   |   |   |   |   |   |   |   |
| Analyst 1 | D. Begay |   | 13 Jul 2026 | 08:10 | 09:15 |   |   |   |   |   |
| Analyst 2 | M. Roberts |   | 13 Jul 2026 | 11:00 | 12:15 |   |   |   |   |   |
| Cell | Slide | Colony | Scope | X | Y | Count | Sex ch. | Level | Remarks | Init |
| 1 | 04719-A-01 |   | BF-2 | 111.3 | 17.8 | 46 | XX | C |   | DB |
| 2 | 04719-A-01 |   | BF-2 | 122.5 | 8.2 | 46 | XX | K |   | DB |
| 3 | 04719-A-01 |   | BF-2 | 130.8 | 16.7 | 46 | XX | C |   | DB |
| 4 | 04719-A-01 |   | BF-2 | 127 | 5.8 | 46 | XX | A |   | DB |
| 5 | 04719-A-01 |   | BF-2 | 143.6 | 15 | 46 | XX | C |   | DB |
| 6 | 04719-A-01 |   | BF-2 | 124.4 | 18.1 | 46 | XX | C |   | DB |
| 7 | 04719-B-01 |   | BF-2 | 114.6 | 13.1 | 46 | XX | C |   | DB |
| 8 | 04719-B-01 |   | BF-2 | 115.4 | 7.5 | 46 | XX | A |   | DB |
| 9 | 04719-B-01 |   | BF-2 | 144.9 | 18.4 | 45 | XX | C | -22 | DB |
| 10 | 04719-B-01 |   | BF-2 | 119.3 | 17.5 | 46 | XX | C |   | DB |
| 11 | 04719-A-01 |   | BF-2 | 112.2 | 11 | 46 | XX | C |   | MR |
| 12 | 04719-A-01 |   | BF-2 | 134.2 | 10.3 | 46 | XX | K |   | MR |
| 13 | 04719-A-01 |   | BF-2 | 126.9 | 5.9 | 46 | XX | C |   | MR |
| 14 | 04719-A-01 |   | BF-2 | 113.9 | 15.5 | 46 | XX | C |   | MR |
| 15 | 04719-A-01 |   | BF-2 | 137.2 | 18.3 | 46 | XX | C |   | MR |
| 16 | 04719-A-01 |   | BF-2 | 132.4 | 11.1 | 46 | XX | C |   | MR |
| 17 | 04719-A-01 |   | BF-2 | 138.4 | 10.2 | 46 | XX | C |   | MR |
| 18 | 04719-A-01 |   | BF-2 | 120.7 | 19.1 | 46 | XX | C |   | MR |
| 19 | 04719-B-01 |   | BF-2 | 129.3 | 14.7 | 46 | XX | A |   | MR |
| 20 | 04719-B-01 |   | BF-2 | 143.8 | 16.4 | 46 | XX | C |   | MR |
| 21 | 04719-B-01 |   | BF-2 | 118.2 | 11.9 | 46 | XX | C |   | MR |
| Tally | 21 cells / 5 anal / 2 kary. MR |   |   |   |   |   |   |   |   |   |

**Sheet: 04731**

| CYG-F-027 Metaphase score sheet |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Accession | DP26-04731 |   | Specimen | Peripheral blood |   |   |   |   |   |   |
| Band level | 400 |   |   |   |   |   |   |   |   |   |
| Analyst 1 | D. Begay |   | 14 Jul 2026 | 08:20 | 09:35 |   |   |   |   |   |
| Analyst 2 | K. Perry |   | 14 Jul 2026 | 15:30 | 16:40 |   |   |   |   |   |
| Cell | Slide | Colony | Scope | X | Y | Count | Sex ch. | Level | Remarks | Init |
| 1 | 04731-A-01 |   | BF-1 | 113.7 | 20.8 | 46 | XY | K |   | DB |
| 2 | 04731-A-01 |   | BF-1 | 132.5 | 12.7 | 46 | XY | C |   | DB |
| 3 | 04731-A-02 |   | BF-1 | 144.7 | 16.1 | 46 | XY | A |   | DB |
| 4 | 04731-A-02 |   | BF-1 | 114.4 | 11.3 | 46 | XY | C |   | DB |
| 5 | 04731-A-03 |   | BF-1 | 122.8 | 15.3 | 46 | XY | A |   | DB |
| 6 | 04731-B-01 |   | BF-2 | 118.7 | 15.5 | 45 | XY | C | -20 | KP |
| 7 | 04731-B-01 |   | BF-2 | 111.1 | 12.1 | 46 | XY | K |   | KP |
| 8 | 04731-B-02 |   | BF-2 | 140.7 | 16.7 | 46 | XY | C |   | KP |
| 9 | 04731-B-02 |   | BF-2 | 133.8 | 8 | 46 | XY | A |   | KP |
| 10 | 04731-B-03 |   | BF-2 | 117.7 | 16.2 | 46 | XY | C |   | KP |
| 11 | 04731-B-03 |   | BF-2 | 134.9 | 7.8 | 46 | XY | C |   | KP |
| Tally | 11 cells / 5 anal / 2 kary. All slides exhausted, no pellet left. KP |   |   |   |   |   |   |   |   |   |

**Sheet: 04733**

| CYG-F-027 Metaphase score sheet |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Accession | DP26-04733 |   | Specimen | Bone marrow |   |   |   |   |   |   |
| Band level | 400 |   |   |   |   |   |   |   |   |   |
| Analyst 1 | D. Begay |   | 13 Jul 2026 | 09:20 | 11:10 |   |   |   |   |   |
| Analyst 2 | L. Guerrero |   | 14 Jul 2026 | 08:15 | 10:05 |   |   |   |   |   |
| Cell | Slide | Colony | Scope | X | Y | Count | Sex ch. | Level | Remarks | Init |
| 1 | 04733-A-01 |   | BF-1 | 114.5 | 9.5 | 46 | XY | A |   | DB |
| 2 | 04733-A-01 |   | BF-1 | 141.9 | 15.2 | 46 | XY | A |   | DB |
| 3 | 04733-A-01 |   | BF-1 | 111.9 | 9.5 | 46 | XY | K |   | DB |
| 4 | 04733-A-01 |   | BF-1 | 131.4 | 8.2 | 46 | XY | A |   | DB |
| 5 | 04733-A-01 |   | BF-1 | 125.1 | 20.8 | 46 | XY | A |   | DB |
| 6 | 04733-B-01 |   | BF-1 | 108.8 | 18.1 | 46 | XY | A |   | DB |
| 7 | 04733-B-01 |   | BF-1 | 111.8 | 16 | 47 | XY | K | +8 | DB |
| 8 | 04733-B-01 |   | BF-1 | 110.9 | 20.4 | 46 | XY | A |   | DB |
| 9 | 04733-B-01 |   | BF-1 | 120.4 | 7.5 | 46 | XY | A |   | DB |
| 10 | 04733-B-01 |   | BF-1 | 139.9 | 20.9 | 46 | XY | A |   | DB |
| 11 | 04733-A-01 |   | BF-3 | 134.6 | 7.3 | 46 | XY | A |   | LG |
| 12 | 04733-A-01 |   | BF-3 | 128.5 | 18.2 | 45 | XY | A | -20 | LG |
| 13 | 04733-A-01 |   | BF-3 | 106.8 | 14.7 | 46 | XY | A |   | LG |
| 14 | 04733-A-01 |   | BF-3 | 120.4 | 9.6 | 46 | XY | A |   | LG |
| 15 | 04733-B-01 |   | BF-3 | 143.9 | 15.7 | 46 | XY | A |   | LG |
| 16 | 04733-B-01 |   | BF-3 | 139.4 | 15 | 47 | XY | A | +8 | LG |
| 17 | 04733-B-01 |   | BF-3 | 121.3 | 18.8 | 46 | XY | A |   | LG |
| 18 | 04733-B-01 |   | BF-3 | 114.1 | 14.1 | 46 | XY | A |   | LG |
| 19 | 04733-B-01 |   | BF-3 | 137.7 | 13 | 46 | XY | A |   | LG |
| 20 | 04733-B-01 |   | BF-3 | 140 | 16.8 | 46 | XY | A |   | LG |
| Tally | 20 cells / 20 anal / 2 kary. +8 x2, clone. LG |   |   |   |   |   |   |   |   |   |

**Sheet: 04734**

| CYG-F-027 Metaphase score sheet |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Accession | DP26-04734 |   | Specimen | Peripheral blood |   |   |   |   |   |   |
| Band level | 425 |   |   |   |   |   |   |   |   |   |
| Analyst 1 | D. Begay |   | 14 Jul 2026 | 09:40 | 11:00 |   |   |   |   |   |
| Analyst 2 | M. Roberts |   | 15 Jul 2026 | 13:00 | 14:25 |   |   |   |   |   |
| Cell | Slide | Colony | Scope | X | Y | Count | Sex ch. | Level | Remarks | Init |
| 1 | 04734-A-01 |   | BF-1 | 127.9 | 14.6 | 46 | XY | K |   | DB |
| 2 | 04734-A-01 |   | BF-1 | 122.6 | 20.6 | 46 | XY | C |   | DB |
| 3 | 04734-A-01 |   | BF-1 | 123.7 | 10.3 | 46 | XY | C |   | DB |
| 4 | 04734-A-02 |   | BF-1 | 135.4 | 15.8 | 46 | XY | A |   | DB |
| 5 | 04734-A-02 |   | BF-1 | 127.7 | 20.2 | 46 | XY | C |   | DB |
| 6 | 04734-A-02 |   | BF-1 | 120.4 | 7.7 | 46 | XY | C |   | DB |
| 7 | 04734-B-01 |   | BF-1 | 136.5 | 14.4 | 46 | XY | C |   | DB |
| 8 | 04734-B-01 |   | BF-1 | 106.6 | 16.4 | 46 | XY | A |   | DB |
| 9 | 04734-B-02 |   | BF-1 | 121 | 19 | 46 | XY | C |   | DB |
| 10 | 04734-B-02 |   | BF-1 | 108.9 | 10.4 | 46 | XY | C |   | DB |
| 11 | 04734-A-03 |   | BF-3 | 136.9 | 6.9 | 46 | XY | K |   | MR |
| 12 | 04734-A-03 |   | BF-3 | 130.4 | 14.2 | 46 | XY | C |   | MR |
| 13 | 04734-A-03 |   | BF-3 | 116.7 | 19.1 | 45 | XY | C | -18 | MR |
| 14 | 04734-A-04 |   | BF-3 | 128.4 | 9.1 | 46 | XY | C |   | MR |
| 15 | 04734-A-04 |   | BF-3 | 115.9 | 15.9 | 46 | XY | C |   | MR |
| 16 | 04734-A-04 |   | BF-3 | 131.5 | 10.5 | 46 | XY | C |   | MR |
| 17 | 04734-B-03 |   | BF-3 | 132.1 | 15.4 | 46 | XY | A |   | MR |
| 18 | 04734-B-03 |   | BF-3 | 114.9 | 12.8 | 46 | XY | C |   | MR |
| 19 | 04734-B-04 |   | BF-3 | 122.5 | 9.8 | 46 | XY | C |   | MR |
| 20 | 04734-B-04 |   | BF-3 | 143.1 | 19.4 | 46 | XY | C |   | MR |
| Tally | 20 cells / 5 anal / 2 kary. All 8 slides screened. MR |   |   |   |   |   |   |   |   |   |

**Sheet: 04736**

| CYG-F-027 Metaphase score sheet |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Accession | DP26-04736 |   | Specimen | Bone marrow |   |   |   |   |   |   |
| Band level | 400 |   |   |   |   |   |   |   |   |   |
| Analyst 1 | D. Begay |   | 15 Jul 2026 | 10:10 | 12:00 |   |   |   |   |   |
| Analyst 2 | M. Roberts |   | 15 Jul 2026 | 14:30 | 16:15 |   |   |   |   |   |
| Cell | Slide | Colony | Scope | X | Y | Count | Sex ch. | Level | Remarks | Init |
| 1 | 04736-A-01 |   | BF-1 | 129 | 19.4 | 46 | XX | A |   | DB |
| 2 | 04736-A-01 |   | BF-1 | 135.8 | 9.9 | 46 | XX | A |   | DB |
| 3 | 04736-A-01 |   | BF-1 | 116 | 11.7 | 46 | XX | K |   | DB |
| 4 | 04736-A-01 |   | BF-1 | 142 | 10.2 | 46 | XX | A |   | DB |
| 5 | 04736-A-01 |   | BF-1 | 126.3 | 17.8 | 46 | XX | A |   | DB |
| 6 | 04736-A-01 |   | BF-1 | 134.1 | 11.6 | 45 | XX | A | -18 | DB |
| 7 | 04736-B-01 |   | BF-1 | 111.3 | 13.2 | 46 | XX | A |   | DB |
| 8 | 04736-B-01 |   | BF-1 | 110.1 | 7.8 | 46 | XX | A |   | DB |
| 9 | 04736-B-01 |   | BF-1 | 129.1 | 20.7 | 46 | XX | A |   | DB |
| 10 | 04736-B-01 |   | BF-1 | 115.7 | 19.2 | 46 | XX | A |   | DB |
| 11 | 04736-B-01 |   | BF-1 | 130.9 | 8.7 | 46 | XX | A |   | DB |
| 12 | 04736-A-01 |   | BF-3 | 119.5 | 6.9 | 46 | XX | A |   | MR |
| 13 | 04736-A-01 |   | BF-3 | 128 | 12.3 | 46 | XX | A |   | MR |
| 14 | 04736-A-01 |   | BF-3 | 131.4 | 12.3 | 46 | XX | K |   | MR |
| 15 | 04736-A-01 |   | BF-3 | 111.1 | 13.4 | 46 | XX | A |   | MR |
| 16 | 04736-B-01 |   | BF-3 | 124.7 | 12.6 | 46 | XX | A |   | MR |
| 17 | 04736-B-01 |   | BF-3 | 109.7 | 9.1 | 46 | XX | A |   | MR |
| 18 | 04736-B-01 |   | BF-3 | 122.1 | 19.9 | 46 | XX | A |   | MR |
| 19 | 04736-B-01 |   | BF-3 | 110.2 | 15.1 | 46 | XX | A |   | MR |
| 20 | 04736-B-01 |   | BF-3 | 118.3 | 15.8 | 46 | XX | A |   | MR |
| 21 | 04736-B-01 |   | BF-3 | 131.7 | 16.6 | 46 | XX | A |   | MR |
| Tally | 21 cells / 21 anal / 2 kary. All normal. MR |   |   |   |   |   |   |   |   |   |

**Sheet: 04738**

| CYG-F-027 Metaphase score sheet |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Accession | DP26-04738 |   | Specimen | Peripheral blood |   |   |   |   |   |   |
| Band level | 425 |   |   |   |   |   |   |   |   |   |
| Analyst 1 | L. Guerrero |   | 15 Jul 2026 | 11:20 | 12:40 |   |   |   |   |   |
| Analyst 2 | K. Perry |   | 15 Jul 2026 | 13:10 | 14:30 |   |   |   |   |   |
| Cell | Slide | Colony | Scope | X | Y | Count | Sex ch. | Level | Remarks | Init |
| 1 | 04738-A-01 |   | BF-1 | 110.2 | 20 | 46 | XX | K |   | LG |
| 2 | 04738-A-01 |   | BF-1 | 138.8 | 10.9 | 46 | XX | C |   | LG |
| 3 | 04738-A-01 |   | BF-1 | 111 | 17.8 | 46 | XX | C |   | LG |
| 4 | 04738-A-01 |   | BF-1 | 134.9 | 15.2 | 46 | XX | C |   | LG |
| 5 | 04738-A-01 |   | BF-1 | 133.2 | 16.2 | 46 | XX | A |   | LG |
| 6 | 04738-A-01 |   | BF-1 | 135.1 | 17 | 46 | XX | C |   | LG |
| 7 | 04738-A-01 |   | BF-1 | 112.4 | 18.7 | 45 | XX | C | -16 | LG |
| 8 | 04738-A-01 |   | BF-1 | 128.5 | 11.4 | 46 | XX | C |   | LG |
| 9 | 04738-A-01 |   | BF-1 | 128.2 | 20.3 | 46 | XX | A |   | LG |
| 10 | 04738-A-01 |   | BF-1 | 119.5 | 20.7 | 46 | XX | C |   | LG |
| 11 | 04738-A-02 |   | BF-3 | 120.4 | 14.6 | 46 | XX | C |   | KP |
| 12 | 04738-A-02 |   | BF-3 | 112.2 | 17 | 46 | XX | K |   | KP |
| 13 | 04738-A-02 |   | BF-3 | 131.8 | 18.7 | 46 | XX | C |   | KP |
| 14 | 04738-A-02 |   | BF-3 | 143.5 | 8 | 46 | XX | C |   | KP |
| 15 | 04738-A-02 |   | BF-3 | 143 | 10.5 | 46 | XX | C |   | KP |
| 16 | 04738-A-02 |   | BF-3 | 114.8 | 19.1 | 46 | XX | A |   | KP |
| 17 | 04738-A-02 |   | BF-3 | 126.3 | 12.3 | 46 | XX | C |   | KP |
| 18 | 04738-A-02 |   | BF-3 | 134.1 | 12.6 | 46 | XX | C |   | KP |
| 19 | 04738-B-01 |   | BF-3 | 127.9 | 9 | 46 | XX | C |   | KP |
| 20 | 04738-B-01 |   | BF-3 | 118.2 | 15.9 | 46 | XX | C |   | KP |
| Tally | 20 cells / 5 anal / 2 kary. Chromosomes short. KP |   |   |   |   |   |   |   |   |   |

**Sheet: 04740**

| CYG-F-027 Metaphase score sheet |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Accession | DP26-04740 |   | Specimen | Bone marrow |   |   |   |   |   |   |
| Band level | 375 |   |   |   |   |   |   |   |   |   |
| Analyst 1 | D. Begay |   | 13 Jul 2026 | 14:40 | 16:30 |   |   |   |   |   |
| Analyst 2 | K. Perry |   | 14 Jul 2026 | 08:05 | 09:50 |   |   |   |   |   |
| Cell | Slide | Colony | Scope | X | Y | Count | Sex ch. | Level | Remarks | Init |
| 1 | 04740-A-01 |   | BF-1 | 125.5 | 8.1 | 46 | XX | A |   | DB |
| 2 | 04740-A-01 |   | BF-1 | 111.1 | 19.8 | 46 | XX | K |   | DB |
| 3 | 04740-A-01 |   | BF-1 | 143.7 | 11.6 | 46 | XX | A |   | DB |
| 4 | 04740-A-01 |   | BF-1 | 122.2 | 16.2 | 46 | XX | A |   | DB |
| 5 | 04740-A-01 |   | BF-1 | 109.2 | 9.9 | 45 | XX | K | -7 | DB |
| 6 | 04740-A-01 |   | BF-1 | 128.2 | 19.5 | 46 | XX | A |   | DB |
| 7 | 04740-A-02 |   | BF-1 | 144.3 | 20.2 | 46 | XX | A |   | DB |
| 8 | 04740-A-02 |   | BF-1 | 113.8 | 17.2 | 46 | XX | A |   | DB |
| 9 | 04740-A-02 |   | BF-1 | 113.5 | 19.9 | 45 | XX | A | -21 | DB |
| 10 | 04740-A-02 |   | BF-1 | 121.4 | 16.1 | 46 | XX | A |   | DB |
| 11 | 04740-B-01 |   | BF-2 | 115.4 | 11.9 | 46 | XX | A |   | KP |
| 12 | 04740-B-01 |   | BF-2 | 131 | 17.6 | 46 | XX | A |   | KP |
| 13 | 04740-B-01 |   | BF-2 | 110.7 | 16.3 | 46 | XX | A |   | KP |
| 14 | 04740-B-01 |   | BF-2 | 141.5 | 9.1 | 45 | XX | A | -7 | KP |
| 15 | 04740-B-01 |   | BF-2 | 133.7 | 6.8 | 46 | XX | A |   | KP |
| 16 | 04740-B-01 |   | BF-2 | 109.8 | 11.7 | 46 | XX | A |   | KP |
| 17 | 04740-B-01 |   | BF-2 | 146.1 | 9.3 | 46 | XX | A |   | KP |
| 18 | 04740-B-01 |   | BF-2 | 117.1 | 17.9 | 45 | XX | A | -17 | KP |
| 19 | 04740-B-01 |   | BF-2 | 132 | 19.2 | 46 | XX | A |   | KP |
| 20 | 04740-B-01 |   | BF-2 | 136.2 | 10.5 | 46 | XX | A |   | KP |
| Tally | 20 cells / 20 anal / 2 kary. -7 x2. KP |   |   |   |   |   |   |   |   |   |

… (4 more sheets in the original file: 04742, 04745, 04747, 04749)

## Reagent\_equipment\_register\_Jul2026.xlsx

[Open the file](inputs/Reagent_equipment_register_Jul2026.xlsx) · Excel workbook, 8 KB

**Sheet: Reagents**

| Reagent | Lot | Received | Opened | Expires | New-lot check vs old lot | Checked by | Location / note |
|---|---|---|---|---|---|---|---|
| PHA-M | PH6117 | 14 Apr 2026 | 02 Jun 2026 | 30 Nov 2026 | Pass 04 Jun 2026 | MR | Hood 1 |
| PHA-M | PH6142 | 29 Jun 2026 | 08 Jul 2026 | 31 Jan 2027 |   |   | Hood 2 |
| RPMI 1640 complete, 20% FBS | RP4410 | 22 Jun 2026 | 06 Jul 2026 | 28 Aug 2026 | Pass 06 Jul 2026 | DB | Walk-in cold room |
| Amniocyte medium, complete | AM2231 | 08 Jun 2026 | 22 Jun 2026 | 31 Jul 2026 | Pass 23 Jun 2026 | LG |   |
| Amniocyte medium, complete | AM2236 | 06 Jul 2026 | 13 Jul 2026 | 31 Aug 2026 | Pass 10 Jul 2026 | LG |   |
| Colcemid 10 ug/mL | KC0511 | 11 May 2026 | 15 Jun 2026 | 30 Sep 2026 | Pass 15 Jun 2026 | MR | Bench, manual harvest. Finished 10 Jul |
| Colcemid 10 ug/mL | KC0522 | 15 Jun 2026 | 10 Jul 2026 | 31 Dec 2026 | Pass 18 Jun 2026 | MR | Bench, manual harvest |
| Colcemid 10 ug/mL | KC0518 | 15 Jun 2026 | 01 Jul 2026 | 31 Dec 2026 | Pass 18 Jun 2026 | DB | HX-2 reservoir |
| KCl hypotonic 0.075 M | HY3307 | 22 Jun 2026 | 29 Jun 2026 | 30 Dec 2026 | Pass 29 Jun 2026 | KP | Bench and HX-2 |
| Trypsin-EDTA | TR0931 | 01 Jun 2026 | 15 Jun 2026 | 31 Oct 2026 | Pass 15 Jun 2026 | LG | Subculture, and diluted for banding |
| Giemsa | GS2207 | 18 May 2026 | 01 Jun 2026 | 31 May 2027 | Pass 01 Jun 2026 | LG |   |

**Sheet: Equipment**

| ID | Item | Last service | Next due | Note |
|---|---|---|---|---|
| INC-1 | CO2 incubator, 37 C, 5.0% CO2 | 12 Mar 2026 | Sep 2026 |   |
| INC-2 | CO2 incubator, 37 C, 5.0% CO2 | 12 Mar 2026 | Sep 2026 | Single cylinder, no automatic changeover |
| INC-3 | CO2 incubator, 37 C, 5.0% CO2 | 13 Mar 2026 | Sep 2026 |   |
| HX-2 | Robotic harvester, dish tray (12) or tube rack (12) | 20 May 2026 | Nov 2026 | Prints slide labels from its position list at end of run. Waste bottle 2 L |
| BF-1 | Brightfield microscope, 100x oil | 02 Feb 2026 | Feb 2027 | Reference stage |
| BF-2 | Brightfield microscope, 100x oil | 02 Feb 2026 | Feb 2027 | Lamp replaced 09 Jul |
| BF-3 | Brightfield microscope, 100x oil | 03 Feb 2026 | Feb 2027 | Slide sits label end right |

**Sheet: Stage xref**

| Stage cross-reference, vernier mm. Checked 03 Feb 2026 with finder slide, LG |   |   |   |
|---|---|---|---|
| Read on | X on BF-1 | Y on BF-1 | Note |
| BF-1 | X | Y | LIS stores coordinates on this scale |
| BF-2 | X - 3.4 | Y + 1.7 |   |
| BF-3 | 251.3 - X | Y + 0.9 | X runs the other way on this stage |
| Relocation repeats within 0.3 mm on each axis. One 100x field is about 0.2 mm across. |   |   |   |

## Shift\_handover\_08-15Jul2026.docx

[Open the file](inputs/Shift_handover_08-15Jul2026.docx) · Word document, 37 KB

#### Cytogenetics shift handover, 8 to 15 July 2026

Kept as a shared document while the LIS is down. Newest at the bottom. Sign your note.

##### Wed 8 July

**LG:** 04685: flask B has yeast, binned. A is healthy and confluent so I split it and we still have two flasks to work with. Both in INC-3.

**KP:** Opened the new PHA for Hood 2, Hood 1 still on the old bottle. Dropped one of the 04738 tubes, remade it from what was left of the sodium heparin tube.

**CB:** LIS conversion is running behind. Assume paper through the weekend.

##### Thu 9 July

**KP:** BF-2 lamp went at lunch, replaced, stage not touched.

**KP:** 17:45. INC-2 door gasket feels loose at the bottom. Moved the bottom shelf over to INC-1: 04688 B and C, 04694 B and C, 04690 B and C. No room for the rest, upper shelves stay where they are. LG please move back tomorrow if the door is holding.

**MR:** 04740 24 h pellet is small. 48 h to come.

##### Fri 10 July

**JC:** In early. INC-2 was in alarm, cylinder empty. Changed it and it came back within minutes. Nobody was paged, the dial-out number still goes to the old desk. Ticket in with facilities.

**LG:** 07:30. Gasket reseated. 04688 C, 04694 C and 04690 C back to INC-2. The three B dishes stay in INC-1 until they go on the harvester this morning.

**MR:** Took over the dish run from KP, who had loaded the tray. Reader was fussy about a couple of wet barcodes.

**DB:** Set 04747 along with the two bloods, all at Hood 1.

##### Sat 11 July

**DB:** Waste bottle filled during the tube run and I was in the dark room. Emptied it and it finished fine.

**KP:** Last marrow harvests done. Pellets all in the minus 20 in fix.

##### Mon 13 July

**LG:** Saturday bloods are very thin. 04731, 04734 and 04729 have next to nothing on the slides. 04738 A is nice, B is poor. 04741 is good.

**JC:** Bloods: that will be INC-2 losing its gas on Thursday night. Log it that way when we catch up.

**MR:** 04688 dish B is all female and A is male. Looks like maternal cells took over dish B. JC agrees.

**LG:** 04701 closed, never grew.

##### Tue 14 July

**LG:** Closed the spare dishes for 04694 and 04690. 04688 C, 04691 C and 04697 C are still going. I will clear all the remaining reserve dishes on the morning of Wed 22 July unless someone tells me otherwise.

**KP:** 04734: making the last of the pellet into slides tomorrow so MR can finish the count.

##### Wed 15 July

**KP:** 04731: nothing left to make slides from. All other fixed pellets are kept.

**CB:** LIS is back as of 17:00. Anything from here on goes in live.

**JC:** Olivia has the back-entry when she returns from leave on Monday. Upper Green first, they are asking.
