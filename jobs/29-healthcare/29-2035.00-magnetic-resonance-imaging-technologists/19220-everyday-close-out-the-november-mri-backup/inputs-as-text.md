# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IMG-MR-014\_MR\_Image\_Backup.pdf

[Open the file](inputs/IMG-MR-014_MR_Image_Backup.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Quinsigamond Veterinary Specialty Center  |  Imaging Services  |  IMG-MR-014 rev 3
Page 1
MR Image Backup and Console Disk Clearance
Document
Revision
Effective
Owner
IMG-MR-014
3
01/05/2026
N. Romero, Imaging Services Manager
1. Monthly cycle
Backup run to Drive A, then Drive B: weekend of the first Saturday of the month, covering all exams dated in the
previous month. Log completed and signed off: second Friday. Clearance day: the Monday after. Drive A stays
in the Imaging safe. Drive B goes to the Shrewsbury clinic once its re-copies are done.
2. Copies required
What
PACS
Drive A
Drive B
Patient exams: localizers, all acquired series including repeats,
and all console-made series (ADC, MPR, subtraction)
Yes
Yes
Yes
Patient exams: calibration series
No. Blocked at the
PACS router.
Yes
Yes
Phantom QC and service exams (case nos. QC-, SVC-)
No
Yes
Yes
3. Checking
3.1 The console list is the reference. Compare PACS to it series by series, by image count. Compare each drive
to it by exam, on series and image count and the CRC result. The Arch and Net flags on the console only show
that a job was started. They are not proof of a copy.
3.2 Objects that did not come from the console (presentation states, key images, scanned documents, MPRs
made on a PACS workstation as series 9001 and up) are not counted.
3.3 Split exams stay as two exams on the console and drives. If PACS has merged them, count each console
exam against its own series in the merged study.
3.4 Case numbers in the log are the corrected ones. Note the number as scanned in Remarks, since the drives
keep the original header.
3.5 Exams from earlier months with nothing in Cleared are carried to the top of the new sheet and checked
again. Their drive results stand unless they were re-copied.
4. Filling in the log
One row per console exam. Series, Images and MB are console totals. PACS due is the number of images that
should be on PACS; PACS found is how many of those are there. Drive A and Drive B are images written.
Under A verified and B verified enter the run date when the count matches the console and the CRC is OK;
otherwise enter FAIL. Report is the PACS report status (n/a for QC and service). In Remarks, say exactly what
is short and where.
5. Codes
Each exam gets one code, the first that applies:
Code
Meaning
When
Clear on/after
RT
Re-transfer
Any required copy is missing, short or failed. If the exam is also on
hold, say so in Remarks.
Blank
HD
Hold
Copies complete, but the exam has an open entry on the Holds tab
or its report is still PRELIM.
Blank

--- page 2 of 2 ---
Quinsigamond Veterinary Specialty Center  |  Imaging Services  |  IMG-MR-014 rev 3
Page 2
Code
Meaning
When
Clear on/after
AG
Aging
Copies complete, no hold, exam less than 21 days old on
clearance day.
Exam date + 21 days
CL
Clear
Copies complete, no hold, 21 days or older on clearance day.
Clearance day
A CANCELLED report status counts as final. QC and service exams need no report and age like any other.
6. Re-transfers
To PACS: re-send the affected series only, complete. To a drive: re-copy the whole exam. The utility overwrites
the exam folder, so partial re-copies are not possible. Re-transfers are run on clearance day before anything is
cleared, and the technologist at the console writes the new count and result in the log. An exam coded RT is not
cleared until its re-transfer has been checked.
7. Clearing
Only exams on the signed console sheet are removed from the image disk, by exam number. The technologist
initials each one as it is removed. Nothing is cleared by date range.
```

## MR1\_console\_list\_20261211.csv

[Open the file](inputs/MR1_console_list_20261211.csv) · CSV table, 73 KB

| Exam | ExamDate | Accession | CaseNo | Patient | Sp | ExamDesc | Series | SeriesDesc | SeriesTime | Matrix | Images | MB | Arch | Net |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8086 | 2026-10-14 | QV26-04276 | 26-11854 | Wally | K9 | MR C-SPINE | 1 | 3-Plane Loc | 2026-10-14 13:05:00 | 256 | 18 | 2.4 | A | N |
| 8086 | 2026-10-14 | QV26-04276 | 26-11854 | Wally | K9 | MR C-SPINE | 2 | ASSET Calibration | 2026-10-14 13:06:55 | 256 | 32 | 4.3 | A |   |
| 8086 | 2026-10-14 | QV26-04276 | 26-11854 | Wally | K9 | MR C-SPINE | 3 | Sag T2 FSE | 2026-10-14 13:08:49 | 512 | 14 | 7.4 | A | N |
| 8086 | 2026-10-14 | QV26-04276 | 26-11854 | Wally | K9 | MR C-SPINE | 4 | Sag STIR | 2026-10-14 13:15:35 | 512 | 14 | 7.4 | A | N |
| 8086 | 2026-10-14 | QV26-04276 | 26-11854 | Wally | K9 | MR C-SPINE | 5 | Sag T1 FSE | 2026-10-14 13:20:26 | 512 | 14 | 7.4 | A | N |
| 8086 | 2026-10-14 | QV26-04276 | 26-11854 | Wally | K9 | MR C-SPINE | 6 | Tra T2 FSE | 2026-10-14 13:26:19 | 512 | 27 | 14.3 | A | N |
| 8086 | 2026-10-14 | QV26-04276 | 26-11854 | Wally | K9 | MR C-SPINE | 7 | Tra T2\* GRE | 2026-10-14 13:30:34 | 256 | 27 | 3.6 | A | N |
| 8086 | 2026-10-14 | QV26-04276 | 26-11854 | Wally | K9 | MR C-SPINE | 8 | Dors STIR | 2026-10-14 13:36:13 | 512 | 24 | 12.7 | A | N |
| 8102 | 2026-10-23 | QV26-04310 | 26-11984 | Boomer | K9 | MR BRAIN W/WO | 1 | 3-Plane Loc | 2026-10-23 08:35:00 | 256 | 15 | 2.0 | A | N |
| 8102 | 2026-10-23 | QV26-04310 | 26-11984 | Boomer | K9 | MR BRAIN W/WO | 2 | ASSET Calibration | 2026-10-23 08:36:29 | 256 | 48 | 6.4 | A |   |
| 8102 | 2026-10-23 | QV26-04310 | 26-11984 | Boomer | K9 | MR BRAIN W/WO | 3 | Sag T2 FSE | 2026-10-23 08:38:24 | 512 | 15 | 7.9 | A | N |
| 8102 | 2026-10-23 | QV26-04310 | 26-11984 | Boomer | K9 | MR BRAIN W/WO | 4 | Tra T2 FSE | 2026-10-23 08:42:08 | 512 | 24 | 12.7 | A | N |
| 8102 | 2026-10-23 | QV26-04310 | 26-11984 | Boomer | K9 | MR BRAIN W/WO | 5 | Tra T2 FLAIR | 2026-10-23 08:47:21 | 512 | 24 | 12.7 | A | N |
| 8102 | 2026-10-23 | QV26-04310 | 26-11984 | Boomer | K9 | MR BRAIN W/WO | 6 | Tra T1 SE | 2026-10-23 08:51:38 | 512 | 24 | 12.7 | A | N |
| 8102 | 2026-10-23 | QV26-04310 | 26-11984 | Boomer | K9 | MR BRAIN W/WO | 7 | Tra T2\* GRE | 2026-10-23 08:56:49 | 256 | 24 | 3.2 | A | N |
| 8102 | 2026-10-23 | QV26-04310 | 26-11984 | Boomer | K9 | MR BRAIN W/WO | 8 | Tra DWI b0/b1000 | 2026-10-23 09:00:56 | 256 | 48 | 6.4 | A | N |
| 8102 | 2026-10-23 | QV26-04310 | 26-11984 | Boomer | K9 | MR BRAIN W/WO | 9 | Tra T1 SE +C | 2026-10-23 09:06:10 | 512 | 24 | 12.7 | A | N |
| 8102 | 2026-10-23 | QV26-04310 | 26-11984 | Boomer | K9 | MR BRAIN W/WO | 10 | Sag T1 SE +C | 2026-10-23 09:12:20 | 512 | 15 | 7.9 | A | N |
| 8102 | 2026-10-23 | QV26-04310 | 26-11984 | Boomer | K9 | MR BRAIN W/WO | 11 | Dors T1 SE +C | 2026-10-23 09:18:29 | 512 | 20 | 10.6 | A | N |
| 8102 | 2026-10-23 | QV26-04310 | 26-11984 | Boomer | K9 | MR BRAIN W/WO | 800 | ADC (10^-6 mm2/s) | 2026-10-23 09:04:56 | 256 | 24 | 3.2 | A | N |
| 8117 | 2026-10-30 | QV26-04344 | 26-12107 | Thor | K9 | MR L-S SPINE | 1 | 3-Plane Loc | 2026-10-30 10:40:00 | 256 | 21 | 2.8 | A | N |
| 8117 | 2026-10-30 | QV26-04344 | 26-12107 | Thor | K9 | MR L-S SPINE | 2 | ASSET Calibration | 2026-10-30 10:41:18 | 256 | 32 | 4.3 | A |   |
| 8117 | 2026-10-30 | QV26-04344 | 26-12107 | Thor | K9 | MR L-S SPINE | 3 | Sag T2 FSE | 2026-10-30 10:42:51 | 512 | 13 | 6.9 | A | N |
| 8117 | 2026-10-30 | QV26-04344 | 26-12107 | Thor | K9 | MR L-S SPINE | 4 | Sag STIR | 2026-10-30 10:49:07 | 512 | 13 | 6.9 | A | N |
| 8117 | 2026-10-30 | QV26-04344 | 26-12107 | Thor | K9 | MR L-S SPINE | 5 | Sag T1 FSE | 2026-10-30 10:55:17 | 512 | 13 | 6.9 | A | N |
| 8117 | 2026-10-30 | QV26-04344 | 26-12107 | Thor | K9 | MR L-S SPINE | 6 | Tra T2 FSE | 2026-10-30 11:01:44 | 512 | 29 | 15.3 | A | N |
| 8117 | 2026-10-30 | QV26-04344 | 26-12107 | Thor | K9 | MR L-S SPINE | 7 | Tra T1 FSE | 2026-10-30 11:08:00 | 512 | 29 | 15.3 | A | N |
| 8117 | 2026-10-30 | QV26-04344 | 26-12107 | Thor | K9 | MR L-S SPINE | 8 | Dors STIR | 2026-10-30 11:13:19 | 512 | 24 | 12.7 | A | N |
| 8118 | 2026-11-02 |   | QC-2641 | PHANTOM | - | QC PHANTOM WEEKLY | 1 | QC Sag Loc | 2026-11-02 07:20:00 | 256 | 1 | 0.2 | A |   |
| 8118 | 2026-11-02 |   | QC-2641 | PHANTOM | - | QC PHANTOM WEEKLY | 2 | QC Ax T1 SE | 2026-11-02 07:26:21 | 256 | 11 | 1.5 | A |   |
| 8118 | 2026-11-02 |   | QC-2641 | PHANTOM | - | QC PHANTOM WEEKLY | 3 | QC Ax T2 SE dual | 2026-11-02 07:29:47 | 256 | 22 | 3.0 | A |   |
| 8118 | 2026-11-02 |   | QC-2641 | PHANTOM | - | QC PHANTOM WEEKLY | 4 | QC Site T1 | 2026-11-02 07:34:56 | 256 | 11 | 1.5 | A |   |
| 8118 | 2026-11-02 |   | QC-2641 | PHANTOM | - | QC PHANTOM WEEKLY | 5 | QC Site T2 | 2026-11-02 07:39:30 | 256 | 11 | 1.5 | A |   |
| 8119 | 2026-11-02 | QV26-04346 | 26-12121 | Toby | K9 | MR BRAIN W/WO | 1 | 3-Plane Loc | 2026-11-02 08:35:00 | 256 | 21 | 2.8 | A | N |
| 8119 | 2026-11-02 | QV26-04346 | 26-12121 | Toby | K9 | MR BRAIN W/WO | 2 | ASSET Calibration | 2026-11-02 08:36:42 | 256 | 48 | 6.4 | A |   |
| 8119 | 2026-11-02 | QV26-04346 | 26-12121 | Toby | K9 | MR BRAIN W/WO | 3 | Sag T2 FSE | 2026-11-02 08:37:47 | 512 | 20 | 10.6 | A | N |
| 8119 | 2026-11-02 | QV26-04346 | 26-12121 | Toby | K9 | MR BRAIN W/WO | 4 | Tra T2 FSE | 2026-11-02 08:44:07 | 512 | 21 | 11.1 | A | N |
| 8119 | 2026-11-02 | QV26-04346 | 26-12121 | Toby | K9 | MR BRAIN W/WO | 5 | Tra T2 FLAIR | 2026-11-02 08:50:53 | 512 | 21 | 11.1 | A | N |
| 8119 | 2026-11-02 | QV26-04346 | 26-12121 | Toby | K9 | MR BRAIN W/WO | 6 | Tra T1 SE | 2026-11-02 08:56:34 | 512 | 21 | 11.1 | A | N |
| 8119 | 2026-11-02 | QV26-04346 | 26-12121 | Toby | K9 | MR BRAIN W/WO | 7 | Tra T2\* GRE | 2026-11-02 09:00:39 | 256 | 21 | 2.8 | A | N |
| 8119 | 2026-11-02 | QV26-04346 | 26-12121 | Toby | K9 | MR BRAIN W/WO | 8 | Tra DWI b0/b1000 | 2026-11-02 09:06:12 | 256 | 42 | 5.6 | A | N |
| 8119 | 2026-11-02 | QV26-04346 | 26-12121 | Toby | K9 | MR BRAIN W/WO | 9 | Tra T1 SE +C | 2026-11-02 09:11:06 | 512 | 21 | 11.1 | A | N |
| 8119 | 2026-11-02 | QV26-04346 | 26-12121 | Toby | K9 | MR BRAIN W/WO | 10 | Sag T1 SE +C | 2026-11-02 09:17:35 | 512 | 20 | 10.6 | A | N |
| 8119 | 2026-11-02 | QV26-04346 | 26-12121 | Toby | K9 | MR BRAIN W/WO | 11 | Dors T1 SE +C | 2026-11-02 09:21:08 | 512 | 16 | 8.5 | A | N |
| 8119 | 2026-11-02 | QV26-04346 | 26-12121 | Toby | K9 | MR BRAIN W/WO | 12 | 3D T1 SPGR +C | 2026-11-02 09:24:18 | 256 | 152 | 20.3 | A | N |
| 8119 | 2026-11-02 | QV26-04346 | 26-12121 | Toby | K9 | MR BRAIN W/WO | 800 | ADC (10^-6 mm2/s) | 2026-11-02 09:10:12 | 256 | 21 | 2.8 | A | N |
| 8120 | 2026-11-02 | QV26-04350 | 26-12136 | Midnight | FEL | MR BRAIN W/WO | 1 | 3-Plane Loc | 2026-11-02 10:40:00 | 256 | 15 | 2.0 | A | N |
| 8120 | 2026-11-02 | QV26-04350 | 26-12136 | Midnight | FEL | MR BRAIN W/WO | 2 | ASSET Calibration | 2026-11-02 10:41:11 | 256 | 32 | 4.3 | A |   |
| 8120 | 2026-11-02 | QV26-04350 | 26-12136 | Midnight | FEL | MR BRAIN W/WO | 3 | Sag T2 FSE | 2026-11-02 10:42:57 | 512 | 20 | 10.6 | A | N |
| 8120 | 2026-11-02 | QV26-04350 | 26-12136 | Midnight | FEL | MR BRAIN W/WO | 4 | Tra T2 FSE | 2026-11-02 10:49:45 | 512 | 22 | 11.6 | A | N |
| 8120 | 2026-11-02 | QV26-04350 | 26-12136 | Midnight | FEL | MR BRAIN W/WO | 5 | Tra T2 FLAIR | 2026-11-02 10:54:00 | 512 | 22 | 11.6 | A | N |
| 8120 | 2026-11-02 | QV26-04350 | 26-12136 | Midnight | FEL | MR BRAIN W/WO | 6 | Tra T1 SE | 2026-11-02 10:57:40 | 512 | 22 | 11.6 | A | N |
| 8120 | 2026-11-02 | QV26-04350 | 26-12136 | Midnight | FEL | MR BRAIN W/WO | 7 | Tra T2\* GRE | 2026-11-02 11:01:57 | 256 | 22 | 3.0 | A | N |
| 8120 | 2026-11-02 | QV26-04350 | 26-12136 | Midnight | FEL | MR BRAIN W/WO | 8 | Tra DWI b0/b1000 | 2026-11-02 11:05:40 | 256 | 44 | 5.9 | A | N |
| 8120 | 2026-11-02 | QV26-04350 | 26-12136 | Midnight | FEL | MR BRAIN W/WO | 9 | Tra T1 SE +C | 2026-11-02 11:11:32 | 512 | 22 | 11.6 | A | N |
| 8120 | 2026-11-02 | QV26-04350 | 26-12136 | Midnight | FEL | MR BRAIN W/WO | 10 | Sag T1 SE +C | 2026-11-02 11:18:21 | 512 | 20 | 10.6 | A | N |
| 8120 | 2026-11-02 | QV26-04350 | 26-12136 | Midnight | FEL | MR BRAIN W/WO | 11 | Dors T1 SE +C | 2026-11-02 11:24:13 | 512 | 21 | 11.1 | A | N |
| 8120 | 2026-11-02 | QV26-04350 | 26-12136 | Midnight | FEL | MR BRAIN W/WO | 12 | 3D T1 SPGR +C | 2026-11-02 11:28:58 | 256 | 128 | 17.1 | A | N |
| 8120 | 2026-11-02 | QV26-04350 | 26-12136 | Midnight | FEL | MR BRAIN W/WO | 800 | ADC (10^-6 mm2/s) | 2026-11-02 11:09:40 | 256 | 22 | 3.0 | A | N |

… (616 more rows in the original file)

## MRBK\_verify\_log\_Nov2026.txt

[Open the file](inputs/MRBK_verify_log_Nov2026.txt) · text, 8 KB

```
======================================================================================
MRBK Copy/Verify 4.2      source MR1 image disk      target MRBK-2026A (Drive A)
filter: exam date 2026-11-01 to 2026-11-30      mode: copy + read-back CRC
start 2026-12-05 18:30:04
--------------------------------------------------------------------------------------
18:30:22  E8118  QC-2641   ser  5/5   img  56/56      7.7 MB  OK
18:33:33  E8119  26-12121  ser 13/13  img 445/445   114.8 MB  OK
18:36:45  E8120  26-12136  ser 13/13  img 412/412   114.0 MB  OK
18:38:53  E8121  26-12142  ser  8/8   img 195/195    75.7 MB  OK
18:39:13  E8122  26-12147  ser  2/2   img  63/63      8.4 MB  OK
18:41:50  E8123  26-12160  ser  8/8   img 209/209    90.8 MB  OK
18:44:55  E8124  26-12171  ser 13/13  img 412/412   107.1 MB  OK
18:47:13  E8125  26-12184  ser  8/8   img 199/199    77.9 MB  CRC FAIL
          ^ series 7 "Tra T2 FSE" image 28: read-back CRC mismatch
18:49:14  E8126  26-12198  ser  8/8   img 176/176    72.1 MB  OK
18:51:02  E8127  26-12213  ser  8/8   img 196/196    64.2 MB  OK
18:53:42  E8128  26-12230  ser  8/8   img 223/223    92.8 MB  OK
18:55:49  E8129  26-12247  ser  8/8   img 184/184    71.2 MB  OK
18:57:48  E8130  26-12254  ser  8/8   img 169/169    69.7 MB  OK
19:00:25  E8131  26-12265  ser  9/9   img 218/218    90.3 MB  OK
19:00:48  E8132  QC-2642   ser  5/5   img  56/56      7.7 MB  OK
19:02:48  E8133  26-12280  ser  7/7   img 231/231    66.3 MB  OK
19:04:34  E8134  26-12290  ser  8/8   img 191/191    63.1 MB  OK
19:06:42  E8135  26-12294  ser  8/8   img 179/179    73.7 MB  OK
19:08:20  E8136  26-12298  ser  8/8   img 179/179    58.0 MB  OK
19:11:07  E8137  26-12315  ser 12/12  img 298/298   101.2 MB  OK
19:13:06  E8138  26-12318  ser  8/8   img 177/177    67.5 MB  OK
19:15:01  E8139  26-12325  ser  8/8   img 162/162    67.3 MB  OK
19:17:55  E8140  26-12333  ser 12/12  img 303/303   102.2 MB  OK
19:20:03  E8141  26-12342  ser  7/7   img 244/244    72.5 MB  OK
19:20:53  E8142  26-12345  ser  4/4   img 101/101    26.2 MB  OK
19:23:15  E8143  26-12345  ser  8/8   img 213/213    85.3 MB  OK
19:25:11  E8144  26-12360  ser  8/8   img 201/201    67.5 MB  OK
19:27:35  E8145  26-12377  ser 10/10  img 222/222    85.9 MB  OK
19:29:20  E8146  26-12389  ser  8/8   img 154/154    61.6 MB  OK
19:29:42  E8147  QC-2643   ser  5/5   img  56/56      7.7 MB  OK
19:32:38  E8148  26-12397  ser 13/13  img 314/314   102.6 MB  OK
19:34:53  E8149  26-12404  ser  7/7   img 275/275    80.1 MB  OK
19:35:06  E8150  SVC-1117  ser  3/3   img  23/23      3.2 MB  OK
19:37:12  E8151  26-12416  ser  8/8   img 183/183    70.8 MB  OK
19:39:54  E8152  26-12421  ser 12/12  img 292/292    94.0 MB  OK
19:41:51  E8153  26-12424  ser  8/8   img 160/160    66.2 MB  OK
19:44:02  E8154  26-12435  ser  8/8   img 192/192    74.1 MB  OK
19:45:47  E8155  26-12443  ser  8/8   img 190/190    62.3 MB  OK
19:48:01  E8156  26-12460  ser  7/7   img 261/261    75.2 MB  OK
19:49:55  E8157  26-12469  ser  8/8   img 192/192    63.5 MB  OK
19:52:48  E8158  26-12480  ser 12/12  img 301/301   100.3 MB  OK
19:54:37  E8159  26-12492  ser  8/8   img 149/149    60.2 MB  OK
19:55:03  E8160  QC-2644   ser  5/5   img  56/56      7.7 MB  OK
19:56:50  E8161  26-12499  ser  8/8   img 161/161    60.3 MB  OK
19:59:46  E8162  26-12510  ser 12/12  img 304/304   102.8 MB  OK
20:02:21  E8163  26-12514  ser 12/12  img 285/285    91.0 MB  OK
20:04:49  E8164  26-12522  ser 12/12  img 267/267    84.2 MB  OK
20:08:00  E8165  26-12527  ser  8/8   img 254/254   113.0 MB  OK
20:10:11  E8166  26-12533  ser  8/8   img 191/191    73.6 MB  OK
20:13:21  E8167  26-12545  ser 13/13  img 435/435   112.4 MB  OK
20:16:04  E8168  26-12562  ser 12/12  img 302/302    97.6 MB  OK
20:18:08  E8169  26-12571  ser  8/8   img 173/173    70.7 MB  OK
20:18:28  E8170  QC-2645   ser  5/5   img  56/56      7.7 MB  OK
20:21:29  E8171  26-12588  ser 13/13  img 417/417   109.3 MB  OK
--------------------------------------------------------------------------------------
end 2026-12-05 20:21:38      exams selected 54   OK 53   failed 1   skipped 0   images written 11557   3853.2 MB

======================================================================================
MRBK Copy/Verify 4.2      source MR1 image disk      target MRBK-2026B (Drive B)
filter: exam date 2026-11-01 to 2026-11-30      mode: copy + read-back CRC
start 2026-12-06 09:12:41
--------------------------------------------------------------------------------------
09:13:03  E8118  QC-2641   ser  5/5   img  56/56      7.7 MB  OK
09:16:19  E8119  26-12121  ser 13/13  img 445/445   114.8 MB  OK
09:19:34  E8120  26-12136  ser 13/13  img 412/412   114.0 MB  OK
09:21:45  E8121  26-12142  ser  8/8   img 195/195    75.7 MB  OK
09:22:05  E8122  26-12147  ser  2/2   img  63/63      8.4 MB  OK
09:24:36  E8123  26-12160  ser  8/8   img 209/209    90.8 MB  OK
09:27:39  E8124  26-12171  ser 13/13  img 412/412   107.1 MB  OK
09:29:51  E8125  26-12184  ser  8/8   img 199/199    77.9 MB  OK
09:31:55  E8126  26-12198  ser  8/8   img 176/176    72.1 MB  OK
09:33:44  E8127  26-12213  ser  8/8   img 196/196    64.2 MB  OK
09:36:25  E8128  26-12230  ser  8/8   img 223/223    92.8 MB  OK
09:38:30  E8129  26-12247  ser  8/8   img 184/184    71.2 MB  OK
09:40:32  E8130  26-12254  ser  8/8   img 169/169    69.7 MB  OK
09:43:09  E8131  26-12265  ser  9/9   img 218/218    90.3 MB  OK
09:43:27  E8132  QC-2642   ser  5/5   img  56/56      7.7 MB  OK
09:45:24  E8133  26-12280  ser  7/7   img 231/231    66.3 MB  OK
09:47:10  E8134  26-12290  ser  8/8   img 191/191    63.1 MB  OK
09:49:20  E8135  26-12294  ser  8/8   img 179/179    73.7 MB  OK
09:51:04  E8136  26-12298  ser  8/8   img 179/179    58.0 MB  OK
09:53:54  E8137  26-12315  ser 12/12  img 298/298   101.2 MB  OK
09:55:49  E8138  26-12318  ser  8/8   img 177/177    67.5 MB  OK
09:57:48  E8139  26-12325  ser  8/8   img 162/162    67.3 MB  OK
10:00:42  E8140  26-12333  ser 12/12  img 303/303   102.2 MB  OK
10:02:44  E8141  26-12342  ser  7/7   img 244/244    72.5 MB  OK
10:03:37  E8142  26-12345  ser  4/4   img 101/101    26.2 MB  OK
10:06:05  E8143  26-12345  ser  8/8   img 213/213    85.3 MB  OK
10:08:03  E8144  26-12360  ser  8/8   img 201/201    67.5 MB  OK
10:10:32  E8145  26-12377  ser 10/10  img 222/222    85.9 MB  OK
10:12:20  E8146  26-12389  ser  8/8   img 154/154    61.6 MB  OK
10:12:39  E8147  QC-2643   ser  5/5   img  56/56      7.7 MB  OK
10:15:30  E8148  26-12397  ser 13/13  img 314/314   102.6 MB  OK
10:17:49  E8149  26-12404  ser  7/7   img 275/275    80.1 MB  OK
10:18:08  E8150  SVC-1117  ser  3/3   img  23/23      3.2 MB  OK
10:20:14  E8151  26-12416  ser  8/8   img 183/183    70.8 MB  OK
10:22:57  E8152  26-12421  ser 12/12  img 292/292    94.0 MB  OK
10:24:48  E8153  26-12424  ser  8/8   img 160/160    66.2 MB  OK
10:26:56  E8154  26-12435  ser  8/8   img 192/192    74.1 MB  OK
10:28:41  E8155  26-12443  ser  8/8   img 190/190    62.3 MB  OK
10:30:47  E8156  26-12460  ser  7/7   img 261/261    75.2 MB  OK
10:32:34  E8157  26-12469  ser  8/8   img 192/192    63.5 MB  OK
10:35:27  E8158  26-12480  ser 12/12  img 301/301   100.3 MB  OK
10:37:12  E8159  26-12492  ser  8/8   img 149/149    60.2 MB  OK
10:37:33  E8160  QC-2644   ser  5/5   img  56/56      7.7 MB  OK
10:39:18  E8161  26-12499  ser  4/8   img  96/161    25.9 MB  WRITE ERROR
          ^ device not ready (I/O timeout), retry 3 of 3 failed
10:42:16  E8162  26-12510  ser  0/12  img   0/304     0.0 MB  SKIPPED device not ready
10:44:48  E8163  26-12514  ser  0/12  img   0/285     0.0 MB  SKIPPED device not ready
10:46:48  -- device MRBK-2026B back online, continuing with next exam --
10:49:11  E8164  26-12522  ser 12/12  img 267/267    84.2 MB  OK
10:52:18  E8165  26-12527  ser  8/8   img 254/254   113.0 MB  OK
10:54:27  E8166  26-12533  ser  8/8   img 191/191    73.6 MB  OK
10:57:37  E8167  26-12545  ser 13/13  img 435/435   112.4 MB  OK
11:00:22  E8168  26-12562  ser 12/12  img 302/302    97.6 MB  OK
11:02:21  E8169  26-12571  ser  8/8   img 173/173    70.7 MB  OK
11:02:39  E8170  QC-2645   ser  5/5   img  56/56      7.7 MB  OK
11:05:43  E8171  26-12588  ser 13/13  img 417/417   109.3 MB  OK
--------------------------------------------------------------------------------------
end 2026-12-06 11:05:52      exams selected 54   OK 51   failed 1   skipped 2   images written 10903   3625.0 MB
```

## MR\_Backup\_Log\_2026.xlsx

[Open the file](inputs/MR_Backup_Log_2026.xlsx) · Excel workbook, 22 KB

**Sheet: Sep 2026**

| MR IMAGE BACKUP LOG - SEPTEMBER 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Console list 10/09/2026   \|   PACS export 10/09/2026   \|   Clearance day 10/12/2026   \|   Prepared by E. Guerrero |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drive A = MRBK-2026A, run 10/03/2026   \|   Drive B = MRBK-2026B, run 10/04/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Exam | Study date | Case no. | Patient | Sp | Study | Series | Images | MB | PACS due | PACS found | Drive A | A verified | Drive B | B verified | Report |
| Carried from August: none |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| September exams |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 8014 | 2026-09-01 | 26-11210 | Gunner | K9 | MR T-L SPINE W/WO | 10 | 217 | 96.1 | 185 | 185 | 217 | 2026-10-03 | 217 | 2026-10-04 | FINAL |
| 8015 | 2026-09-01 | 26-11224 | Louie | K9 | MR C-SPINE W/WO | 10 | 261 | 97.1 | 213 | 213 | 261 | 2026-10-03 | 261 | 2026-10-04 | FINAL |
| 8016 | 2026-09-01 | 26-11239 | Ranger | K9 | MR BRAIN W/WO | 12 | 302 | 102.1 | 270 | 270 | 302 | 2026-10-03 | 302 | 2026-10-04 | FINAL |
| 8017 | 2026-09-02 | 26-11245 | Maple | K9 | MR L-S SPINE | 8 | 168 | 68 | 136 | 136 | 168 | 2026-10-03 | 168 | 2026-10-04 | FINAL |
| 8018 | 2026-09-03 | 26-11261 | Ace | K9 | MR BRAIN W/WO | 13 | 421 | 110.2 | 373 | 373 | 421 | 2026-10-03 | 421 | 2026-10-04 | FINAL |
| 8019 | 2026-09-03 | 26-11266 | Waffles | K9 | MR BRAIN W/WO | 12 | 301 | 100.4 | 269 | 269 | 301 | 2026-10-03 | 301 | 2026-10-04 | FINAL |
| 8020 | 2026-09-03 | 26-11274 | Fern | K9 | MR L-S SPINE | 8 | 191 | 73.7 | 143 | 143 | 191 | 2026-10-03 | 191 | 2026-10-04 | FINAL |
| 8021 | 2026-09-04 | 26-11281 | Rocco | K9 | MR T-L SPINE | 8 | 180 | 74.3 | 148 | 148 | 180 | 2026-10-03 | 180 | 2026-10-04 | FINAL |
| 8022 | 2026-09-04 | 26-11284 | Sadie | K9 | MR T-L SPINE | 8 | 181 | 69.6 | 133 | 133 | 181 | 2026-10-03 | 181 | 2026-10-04 | FINAL |
| 8023 | 2026-09-08 | 26-11295 | Tilly | K9 | MR T-L SPINE | 8 | 173 | 65.3 | 125 | 125 | 173 | 2026-10-03 | 173 | 2026-10-04 | FINAL |
| 8024 | 2026-09-08 | 26-11303 | Harley | K9 | MR BRAIN W/WO | 12 | 310 | 101.1 | 262 | 262 | 310 | 2026-10-03 | 310 | 2026-10-04 | FINAL |
| 8025 | 2026-09-09 | 26-11320 | Baxter | K9 | MR C-SPINE | 8 | 195 | 69.2 | 163 | 163 | 195 | 2026-10-03 | 195 | 2026-10-04 | FINAL |
| 8026 | 2026-09-09 | 26-11329 | Freya | K9 | MR BRAIN W/WO | 13 | 416 | 108.6 | 368 | 368 | 416 | 2026-10-03 | 416 | 2026-10-04 | FINAL |
| 8027 | 2026-09-09 | 26-11332 | Bruno | K9 | MR C-SPINE | 8 | 195 | 65.1 | 147 | 147 | 195 | 2026-10-03 | 195 | 2026-10-04 | FINAL |
| 8028 | 2026-09-10 | 26-11337 | Misty | FEL | MR T-L SPINE W/WO | 10 | 190 | 80.8 | 158 | 145 | 190 | 2026-10-03 | 190 | 2026-10-04 | FINAL |
| 8029 | 2026-09-10 | 26-11350 | Bear | K9 | MR STIFLE L | 7 | 272 | 78.6 | 240 | 240 | 272 | 2026-10-03 | 272 | 2026-10-04 | FINAL |
| 8030 | 2026-09-10 | 26-11359 | Nova | K9 | MR T-L SPINE | 8 | 166 | 69.2 | 134 | 134 | 166 | 2026-10-03 | 166 | 2026-10-04 | FINAL |
| 8031 | 2026-09-11 | 26-11373 | Hank | K9 | MR T-L SPINE | 8 | 164 | 65.8 | 132 | 132 | 164 | 2026-10-03 | 164 | 2026-10-04 | FINAL |
| 8032 | 2026-09-13 | 26-11384 | Simba | FEL | MR T-L SPINE | 8 | 189 | 73.6 | 141 | 141 | 189 | 2026-10-03 | 189 | 2026-10-04 | FINAL |
| 8033 | 2026-09-14 | QC-2634 | PHANTOM | - | QC PHANTOM WEEKLY | 5 | 56 | 7.7 | n/a | n/a | 56 | 2026-10-03 | 56 | 2026-10-04 | n/a |
| 8034 | 2026-09-14 | 26-11394 | Winnie | K9 | MR BRACH PLEXUS W/WO | 8 | 248 | 112.5 | 216 | 216 | 248 | 2026-10-03 | 248 | 2026-10-04 | FINAL |
| 8035 | 2026-09-14 | 26-11397 | Bella | K9 | MR BRAIN W/WO | 13 | 420 | 111 | 388 | 388 | 420 | 2026-10-03 | 420 | 2026-10-04 | FINAL |
| 8036 | 2026-09-14 | 26-11407 | Olive | K9 | MR L-S SPINE | 8 | 185 | 70.5 | 137 | 137 | 185 | 2026-10-03 | 185 | 2026-10-04 | FINAL |
| 8037 | 2026-09-15 | 26-11422 | Hazel | K9 | MR T-L SPINE W/WO | 10 | 195 | 77.2 | 147 | 147 | 195 | 2026-10-03 | 195 | 2026-10-04 | FINAL |
| 8038 | 2026-09-16 | 26-11429 | Willow | K9 | MR C-SPINE W/WO | 10 | 241 | 92.1 | 209 | 209 | 241 | 2026-10-03 | 241 | 2026-10-04 | FINAL |
| 8039 | 2026-09-16 | 26-11443 | Pickles | K9 | MR BRAIN W/WO | 13 | 458 | 116.9 | 410 | 410 | 458 | 2026-10-03 | 458 | 2026-10-04 | FINAL |
| 8040 | 2026-09-17 | 26-11455 | Jasper | K9 | MR T-L SPINE | 8 | 158 | 57.5 | 110 | 110 | 158 | 2026-10-03 | 158 | 2026-10-04 | FINAL |
| 8041 | 2026-09-18 | 26-11468 | Cricket | K9 | MR C-SPINE | 8 | 221 | 75 | 173 | 173 | 221 | 2026-10-03 | 221 | 2026-10-04 | FINAL |
| 8042 | 2026-09-21 | QC-2635 | PHANTOM | - | QC PHANTOM WEEKLY | 5 | 56 | 7.7 | n/a | n/a | 56 | 2026-10-03 | 56 | 2026-10-04 | n/a |
| 8043 | 2026-09-21 | 26-11480 | Buddy | K9 | MR T-L SPINE | 8 | 174 | 65.9 | 126 | 126 | 174 | 2026-10-03 | 174 | 2026-10-04 | FINAL |
| 8044 | 2026-09-21 | 26-11496 | Chester | K9 | MR BRAIN W/WO | 13 | 478 | 124.4 | 430 | 430 | 478 | 2026-10-03 | 478 | 2026-10-04 | FINAL |
| 8045 | 2026-09-21 | 26-11508 | Finn | K9 | MR C-SPINE | 8 | 181 | 60.6 | 133 | 133 | 181 | 2026-10-03 | 181 | 2026-10-04 | FINAL |
| 8046 | 2026-09-22 | 26-11512 | Dolly | K9 | MR BRACH PLEXUS W/WO | 8 | 227 | 101.4 | 195 | 195 | 227 | 2026-10-03 | 227 | 2026-10-04 | FINAL |
| 8047 | 2026-09-22 | 26-11524 | Ollie | K9 | MR T-L SPINE W/WO | 10 | 224 | 98.4 | 192 | 192 | 224 | 2026-10-03 | 224 | 2026-10-04 | FINAL |
| 8048 | 2026-09-23 | 26-11528 | Piper | K9 | MR T-L SPINE W/WO | 10 | 204 | 83 | 156 | 156 | 204 | 2026-10-03 | 204 | 2026-10-04 | FINAL |
| 8049 | 2026-09-24 | 26-11543 | Lulu | K9 | MR STIFLE R | 7 | 276 | 76.6 | 228 | 228 | 276 | 2026-10-03 | 276 | 2026-10-04 | FINAL |
| 8050 | 2026-09-24 | 26-11556 | Murphy | K9 | MR STIFLE L | 7 | 226 | 66.1 | 194 | 194 | 226 | 2026-10-03 | 226 | 2026-10-04 | FINAL |
| 8051 | 2026-09-25 | 26-11562 | Dash | K9 | MR BRAIN W/WO | 13 | 424 | 113.9 | 392 | 392 | 424 | 2026-10-03 | 424 | 2026-10-04 | FINAL |
| 8052 | 2026-09-25 | 26-11578 | Rocky | K9 | MR BRAIN W/WO | 12 | 318 | 107.3 | 286 | 286 | 318 | 2026-10-03 | 318 | 2026-10-04 | FINAL |
| 8053 | 2026-09-26 | 26-11591 | Oreo | FEL | MR T-L SPINE | 8 | 152 | 59.3 | 120 | 120 | 152 | 2026-10-03 | 152 | 2026-10-04 | FINAL |
| 8054 | 2026-09-28 | QC-2636 | PHANTOM | - | QC PHANTOM WEEKLY | 5 | 56 | 7.7 | n/a | n/a | 56 | 2026-10-03 | 56 | 2026-10-04 | n/a |
| 8055 | 2026-09-28 | 26-11604 | Sasha | K9 | MR BRAIN W/WO | 13 | 445 | 115.7 | 397 | 397 | 445 | 2026-10-03 | 445 | 2026-10-04 | FINAL |
| 8056 | 2026-09-28 | 26-11618 | Moose | K9 | MR C-SPINE | 8 | 171 | 60.5 | 139 | 139 | 171 | 2026-10-03 | 171 | 2026-10-04 | FINAL |
| 8057 | 2026-09-28 | 26-11626 | Felix | FEL | MR NASAL/SINUS W/WO | 8 | 201 | 85.4 | 169 | 169 | 201 | 2026-10-03 | 201 | 2026-10-04 | FINAL |
| 8058 | 2026-09-29 | 26-11634 | Cooper | K9 | MR T-L SPINE | 8 | 162 | 65.8 | 130 | 130 | 162 | 2026-10-03 | 162 | 2026-10-04 | FINAL |
| 8059 | 2026-09-29 | 26-11640 | Dixie | K9 | MR BRAIN W/WO | 13 | 428 | 112.9 | 380 | 380 | 428 | 2026-10-03 | 428 | 2026-10-04 | FINAL |
| 8060 | 2026-09-30 | 26-11649 | Tucker | K9 | MR BRACH PLEXUS W/WO | 8 | 261 | 113.1 | 213 | 213 | 261 | 2026-10-03 | 261 | 2026-10-04 | FINAL |
| 8061 | 2026-09-30 | 26-11653 | Birdie | K9 | MR BRAIN W/WO | 12 | 287 | 97.1 | 255 | 255 | 287 | 2026-10-03 | 287 | 2026-10-04 | FINAL |
| Totals at sign-off |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code |   | Exams | MB |   |   |   |   |   |   |   |   |   |   |   |   |
| RT | Re-transfer | 1 | 80.8 |   |   |   |   |   |   |   |   |   |   |   |   |
| HD | Hold | 1 | 116.9 |   |   |   |   |   |   |   |   |   |   |   |   |
| AG | Aging | 16 | 1364.2 |   |   |   |   |   |   |   |   |   |   |   |   |
| CL | Clear | 30 | 2350.1 |   |   |   |   |   |   |   |   |   |   |   |   |

… (1 more rows and more columns in the original file)

**Sheet: Oct 2026**

| MR IMAGE BACKUP LOG - OCTOBER 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Console list 11/13/2026   \|   PACS export 11/13/2026   \|   Clearance day 11/16/2026   \|   Prepared by E. Guerrero |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drive A = MRBK-2026A, run 11/07/2026   \|   Drive B = MRBK-2026B, run 11/08/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Exam | Study date | Case no. | Patient | Sp | Study | Series | Images | MB | PACS due | PACS found | Drive A | A verified | Drive B | B verified | Report |
| Carried from September |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 8039 | 2026-09-16 | 26-11443 | Pickles | K9 | MR BRAIN W/WO | 13 | 458 | 116.9 | 410 | 410 | 458 | 2026-10-03 | 458 | 2026-10-04 | FINAL |
| October exams |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 8062 | 2026-10-01 | 26-11658 | Smokey | FEL | MR T-L SPINE | 8 | 188 | 74.5 | 140 | 140 | 188 | 2026-11-07 | 188 | 2026-11-08 | FINAL |
| 8063 | 2026-10-01 | 26-11662 | Millie | K9 | MR C-SPINE W/WO | 10 | 250 | 96.7 | 218 | 218 | 250 | 2026-11-07 | 250 | 2026-11-08 | FINAL |
| 8064 | 2026-10-01 | 26-11675 | Apollo | K9 | MR BRAIN W/WO | 13 | 417 | 114.3 | 385 | 385 | 417 | 2026-11-07 | 359 | FAIL | FINAL |
| 8065 | 2026-10-02 | 26-11689 | Socks | FEL | MR T-L SPINE | 8 | 159 | 63 | 127 | 127 | 159 | 2026-11-07 | 159 | 2026-11-08 | FINAL |
| 8066 | 2026-10-02 | 26-11696 | Archie | K9 | MR BRAIN W/WO | 13 | 446 | 114.5 | 398 | 398 | 446 | 2026-11-07 | 446 | 2026-11-08 | FINAL |
| 8067 | 2026-10-04 | 26-11704 | Gus | K9 | MR BRAIN W/WO | 12 | 294 | 97.8 | 262 | 262 | 294 | 2026-11-07 | 294 | 2026-11-08 | FINAL |
| 8068 | 2026-10-05 | QC-2637 | PHANTOM | - | QC PHANTOM WEEKLY | 5 | 56 | 7.7 | n/a | n/a | 56 | 2026-11-07 | 56 | 2026-11-08 | n/a |
| 8069 | 2026-10-05 | 26-11718 | Chewy | K9 | MR BRAIN W/WO | 12 | 298 | 96.7 | 250 | 250 | 298 | 2026-11-07 | 298 | 2026-11-08 | FINAL |
| 8070 | 2026-10-05 | 26-11728 | Tank | K9 | MR BRAIN W/WO | 13 | 439 | 120.4 | 407 | 407 | 439 | 2026-11-07 | 439 | 2026-11-08 | FINAL |
| 8071 | 2026-10-06 | 26-11738 | Penny | K9 | MR T-L SPINE W/WO | 10 | 199 | 80.3 | 151 | 151 | 199 | 2026-11-07 | 199 | 2026-11-08 | FINAL |
| 8072 | 2026-10-06 | 26-11743 | Stella | K9 | MR BRAIN W/WO | 13 | 467 | 122.7 | 435 | 435 | 467 | 2026-11-07 | 467 | 2026-11-08 | FINAL |
| 8073 | 2026-10-06 | 26-11758 | Axel | K9 | MR BRACH PLEXUS W/WO | 8 | 266 | 119.6 | 234 | 234 | 266 | 2026-11-07 | 266 | 2026-11-08 | FINAL |
| 8074 | 2026-10-07 | 26-11771 | Suki | K9 | MR BRAIN W/WO | 13 | 378 | 99.8 | 346 | 346 | 378 | 2026-11-07 | 378 | 2026-11-08 | FINAL |
| 8075 | 2026-10-07 | 26-11784 | Marley | K9 | MR T-L SPINE | 8 | 162 | 60.9 | 114 | 114 | 162 | 2026-11-07 | 162 | 2026-11-08 | FINAL |
| 8076 | 2026-10-07 | 26-11789 | Luna | K9 | MR STIFLE R | 7 | 263 | 73.7 | 215 | 215 | 263 | 2026-11-07 | 263 | 2026-11-08 | FINAL |
| 8077 | 2026-10-08 | 26-11798 | Milo | K9 | MR BRAIN W/WO | 12 | 282 | 91.6 | 234 | 234 | 282 | 2026-11-07 | 282 | 2026-11-08 | FINAL |
| 8078 | 2026-10-08 | 26-11812 | Cleo | FEL | MR BRAIN W/WO | 12 | 295 | 96.7 | 247 | 247 | 295 | 2026-11-07 | 295 | 2026-11-08 | FINAL |
| 8079 | 2026-10-09 | 26-11821 | Rosie | K9 | MR STIFLE L | 7 | 283 | 78.1 | 235 | 235 | 283 | 2026-11-07 | 283 | 2026-11-08 | FINAL |
| 8080 | 2026-10-12 | QC-2638 | PHANTOM | - | QC PHANTOM WEEKLY | 5 | 56 | 7.7 | n/a | n/a | 56 | 2026-11-07 | 56 | 2026-11-08 | n/a |
| 8081 | 2026-10-12 | 26-11831 | Pixie | FEL | MR BRAIN W/WO | 12 | 288 | 91.9 | 240 | 240 | 288 | 2026-11-07 | 288 | 2026-11-08 | FINAL |
| 8082 | 2026-10-12 | 26-11834 | Trixie | K9 | MR T-L SPINE W/WO | 10 | 212 | 86.1 | 164 | 164 | 212 | 2026-11-07 | 212 | 2026-11-08 | FINAL |
| 8083 | 2026-10-13 | 26-11842 | Pepper | K9 | MR L-S SPINE | 8 | 175 | 67.5 | 127 | 127 | 175 | 2026-11-07 | 175 | 2026-11-08 | FINAL |
| 8084 | 2026-10-14 | 26-11845 | Coco | K9 | MR T-L SPINE | 8 | 171 | 69.5 | 139 | 139 | 171 | 2026-11-07 | 171 | 2026-11-08 | FINAL |
| 8085 | 2026-10-14 | 26-11849 | Poppy | K9 | MR L-S SPINE | 8 | 188 | 72.2 | 140 | 140 | 188 | 2026-11-07 | 188 | 2026-11-08 | FINAL |
| 8086 | 2026-10-14 | 26-11854 | Wally | K9 | MR C-SPINE | 8 | 170 | 59.5 | 138 | 111 | 170 | 2026-11-07 | 170 | 2026-11-08 | FINAL |
| 8087 | 2026-10-15 | 26-11868 | Ginger | K9 | MR T-L SPINE | 8 | 178 | 74.2 | 146 | 146 | 178 | 2026-11-07 | 178 | 2026-11-08 | FINAL |
| 8088 | 2026-10-15 | 26-11876 | Biscuit | K9 | MR BRACH PLEXUS W/WO | 8 | 270 | 116.5 | 222 | 222 | 270 | 2026-11-07 | 270 | 2026-11-08 | FINAL |
| 8089 | 2026-10-15 | 26-11882 | Phoebe | K9 | MR T-L SPINE | 8 | 167 | 69.6 | 135 | 135 | 167 | 2026-11-07 | 167 | 2026-11-08 | FINAL |
| 8090 | 2026-10-16 | 26-11885 | Benny | K9 | MR NASAL/SINUS W/WO | 8 | 218 | 87.9 | 170 | 170 | 218 | 2026-11-07 | 218 | 2026-11-08 | FINAL |
| 8091 | 2026-10-16 | 26-11897 | Shadow | K9 | MR C-SPINE W/WO | 10 | 236 | 87.6 | 188 | 188 | 236 | 2026-11-07 | 236 | 2026-11-08 | FINAL |
| 8092 | 2026-10-16 | 26-11907 | Athena | K9 | MR BRACH PLEXUS W/WO | 8 | 263 | 120.3 | 231 | 231 | 263 | 2026-11-07 | 263 | 2026-11-08 | FINAL |
| 8093 | 2026-10-18 | 26-11920 | Daisy | K9 | MR BRAIN W/WO | 12 | 329 | 105.6 | 281 | 281 | 329 | 2026-11-07 | 329 | 2026-11-08 | FINAL |
| 8094 | 2026-10-19 | QC-2639 | PHANTOM | - | QC PHANTOM WEEKLY | 5 | 56 | 7.7 | n/a | n/a | 56 | 2026-11-07 | 56 | 2026-11-08 | n/a |
| 8095 | 2026-10-19 | 26-11932 | Huck | K9 | MR C-SPINE | 8 | 183 | 64.4 | 151 | 151 | 183 | 2026-11-07 | 183 | 2026-11-08 | FINAL |
| 8096 | 2026-10-19 | 26-11941 | Mochi | K9 | MR C-SPINE | 8 | 194 | 68.3 | 162 | 162 | 194 | 2026-11-07 | 194 | 2026-11-08 | FINAL |
| 8097 | 2026-10-19 | 26-11946 | Banjo | K9 | MR C-SPINE | 8 | 189 | 66.9 | 157 | 157 | 189 | 2026-11-07 | 189 | 2026-11-08 | FINAL |
| 8098 | 2026-10-20 | 26-11953 | Bandit | K9 | MR T-L SPINE W/WO | 10 | 216 | 95.7 | 184 | 184 | 216 | 2026-11-07 | 216 | 2026-11-08 | FINAL |
| 8099 | 2026-10-21 | 26-11956 | Mittens | FEL | MR BRAIN W/WO | 13 | 415 | 114.3 | 383 | 383 | 415 | 2026-11-07 | 415 | 2026-11-08 | FINAL |
| 8100 | 2026-10-21 | 26-11964 | Scout | K9 | MR T-L SPINE | 8 | 166 | 62.8 | 118 | 118 | 166 | 2026-11-07 | 166 | 2026-11-08 | FINAL |
| 8101 | 2026-10-22 | 26-11975 | Remy | K9 | MR BRACH PLEXUS W/WO | 8 | 239 | 107.7 | 207 | 207 | 239 | 2026-11-07 | 239 | 2026-11-08 | FINAL |
| 8102 | 2026-10-23 | 26-11984 | Boomer | K9 | MR BRAIN W/WO | 12 | 305 | 98.4 | 257 | 257 | 305 | 2026-11-07 | 305 | 2026-11-08 | FINAL |
| 8103 | 2026-10-23 | 26-11993 | Opal | K9 | MR BRAIN W/WO | 12 | 295 | 95.6 | 247 | 247 | 295 | 2026-11-07 | 295 | 2026-11-08 | FINAL |
| 8104 | 2026-10-23 | 26-12004 | Koda | K9 | MR BRAIN W/WO | 13 | 432 | 109.3 | 384 | 384 | 432 | 2026-11-07 | 432 | 2026-11-08 | FINAL |
| 8105 | 2026-10-26 | QC-2640 | PHANTOM | - | QC PHANTOM WEEKLY | 5 | 56 | 7.7 | n/a | n/a | 56 | 2026-11-07 | 56 | 2026-11-08 | n/a |
| 8106 | 2026-10-26 | 26-12020 | Duke | K9 | MR BRAIN W/WO | 12 | 269 | 90.6 | 237 | 237 | 269 | 2026-11-07 | 269 | 2026-11-08 | FINAL |
| 8107 | 2026-10-26 | 26-12035 | Ruby | K9 | MR BRAIN W/WO | 12 | 273 | 87.3 | 225 | 225 | 273 | 2026-11-07 | 273 | 2026-11-08 | FINAL |
| 8108 | 2026-10-27 | 26-12042 | Diesel | K9 | MR L-S SPINE | 8 | 187 | 71.6 | 139 | 139 | 187 | 2026-11-07 | 187 | 2026-11-08 | FINAL |
| 8109 | 2026-10-27 | 26-12045 | Brady | K9 | MR L-S SPINE | 8 | 175 | 67.7 | 127 | 127 | 175 | 2026-11-07 | 175 | 2026-11-08 | FINAL |
| 8110 | 2026-10-27 | 26-12051 | Minnie | K9 | MR C-SPINE | 8 | 187 | 65.2 | 155 | 155 | 187 | 2026-11-07 | 187 | 2026-11-08 | FINAL |
| 8111 | 2026-10-28 | 26-12057 | Peaches | K9 | MR STIFLE R | 7 | 253 | 72.8 | 205 | 205 | 253 | 2026-11-07 | 253 | 2026-11-08 | FINAL |
| 8112 | 2026-10-28 | 26-12068 | Barley | K9 | MR L-S SPINE | 8 | 171 | 64.5 | 123 | 123 | 171 | 2026-11-07 | 171 | 2026-11-08 | FINAL |
| 8113 | 2026-10-29 | 26-12074 | Porter | K9 | MR L-S SPINE | 8 | 190 | 75.6 | 142 | 142 | 190 | 2026-11-07 | 190 | 2026-11-08 | FINAL |
| 8114 | 2026-10-29 | 26-12079 | Zelda | K9 | MR T-L SPINE | 8 | 157 | 62 | 125 | 125 | 157 | 2026-11-07 | 157 | 2026-11-08 | FINAL |

… (10 more rows and more columns in the original file)

**Sheet: Holds**

| CONSOLE HOLDS - do not clear while Released is blank |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Exam | Case no. | Patient | Placed | Placed by | Reason / release when | Released |
| 8039 | 26-11443 | Pickles | 2026-09-16 | O. Jordan | MUO trial. Release when core lab accepts the images. | 2026-10-30 |
| 8102 | 26-11984 | Boomer | 2026-10-23 | O. Jordan | MUO trial. Release when core lab accepts the images. |   |
| 8119 | 26-12121 | Toby | 2026-11-02 | O. Jordan | MUO trial. Release when core lab accepts the images. | 2026-11-24 |
| 8128 | 26-12230 | Kona | 2026-11-06 | Dr. Elliott | Radiation planning reformats on console. Keep through 12/18/2026. |   |
| 8137 | 26-12315 | Juniper | 2026-11-10 | O. Jordan | MUO trial. Release when core lab accepts the images. |   |
| 8162 | 26-12510 | Bear | 2026-11-23 | O. Jordan | MUO trial. Release when core lab accepts the images. |   |

## MR\_Daily\_Log\_Nov2026.xlsx

[Open the file](inputs/MR_Daily_Log_Nov2026.xlsx) · Excel workbook, 10 KB

**Sheet: Nov 2026**

| QVSC MRI - DAILY LOG - NOVEMBER 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Date | Time | Exam | Case no. | Patient | Sp | Breed | Sex | Wt kg | Study | Ordering | Gad mL | Tech | Remarks |
| 2026-11-02 | 07:20 | 8118 | QC-2641 | PHANTOM | - |   |   |   | QC PHANTOM WEEKLY |   |   | TR | Passed. |
| 2026-11-02 | 08:35 | 8119 | 26-12121 | Toby | K9 | French Bulldog | MN | 11.4 | MR BRAIN W/WO | Elliott | 2.3 | IC | MUO trial pt, trial protocol. |
| 2026-11-02 | 10:40 | 8120 | 26-12136 | Midnight | FEL | DLH | F | 5.6 | MR BRAIN W/WO | Elliott | 1.1 | IC | Temp 97.1 F on recovery, warmed. |
| 2026-11-02 | 13:05 | 8121 | 26-12142 | Rufus | K9 | Labrador Ret | MN | 32.8 | MR L-S SPINE | Elliott |   | EG | Microchip artifact, no effect on ROI. |
| 2026-11-03 | 08:35 | 8122 | 26-12147 | Mabel | K9 | Labrador Ret | M | 38.7 | MR STIFLE L | Gutierrez |   | EG | Loc only. Large susceptibility void over L stifle, TPLO plate on board. Dr. Gutierrez cancelled, going to CT. |
| 2026-11-03 | 10:40 | 8123 | 26-12160 | Roxy | K9 | Shetland Shpdg | MN | 9.6 | MR NASAL/SINUS W/WO | Elliott | 1.9 | IC | Catheter blew on first attempt, replaced before contrast. |
| 2026-11-03 | 13:05 | 8124 | 26-12171 | Teddy | K9 | Boxer | FS | 28.2 | MR BRAIN W/WO | Elliott | 5.6 | TR |   |
| 2026-11-04 | 08:35 | 8125 | 26-12184 | Xena | K9 | Cocker Spaniel | MN | 12.4 | MR T-L SPINE | Elliott |   | EG |   |
| 2026-11-04 | 10:40 | 8126 | 26-12198 | Nala | K9 | Labrador Ret | FS | 36.9 | MR L-S SPINE | Elliott |   | EG |   |
| 2026-11-05 | 08:35 | 8127 | 26-12213 | Bonnie | K9 | Beagle | MN | 11.3 | MR C-SPINE | Elliott |   | EG |   |
| 2026-11-05 | 10:40 | 8128 | 26-12230 | Kona | K9 | Shetland Shpdg | M | 10.2 | MR NASAL/SINUS W/WO | Elliott | 2 | EG | Dr. Elliott planning radiation from console reformats, hold placed. |
| 2026-11-06 | 08:35 | 8129 | 26-12247 | Otis | K9 | Mix | FS | 29.8 | MR L-S SPINE | Elliott |   | IC |   |
| 2026-11-06 | 10:40 | 8130 | 26-12254 | Peanut | K9 | Belg Malinois | FS | 28.9 | MR L-S SPINE | Elliott |   | IC |   |
| 2026-11-08 | 19:20 | 8131 | 26-12265 | Duncan | K9 | French Bulldog | MN | 12.2 | MR T-L SPINE | Elliott |   | IC | Tra T2 FSE repeated for motion, both kept. |
| 2026-11-09 | 07:20 | 8132 | QC-2642 | PHANTOM | - |   |   |   | QC PHANTOM WEEKLY |   |   | EG | Passed. |
| 2026-11-09 | 08:35 | 8133 | 26-12280 | Copper | K9 | Staff Terrier | FS | 24.5 | MR STIFLE R | Gutierrez |   | IC |   |
| 2026-11-09 | 10:40 | 8134 | 26-12290 | Honey | K9 | Great Dane | FS | 61.9 | MR C-SPINE | Elliott |   | TR | Outside MRI disc given to radiology for comparison. |
| 2026-11-09 | 13:05 | 8135 | 26-12294 | Greta | K9 | Belg Malinois | MN | 29.6 | MR L-S SPINE | Elliott |   | EG |   |
| 2026-11-10 | 08:35 | 8136 | 26-12298 | Cocoa | K9 | Doberman | M | 37.9 | MR C-SPINE | Elliott |   | EG |   |
| 2026-11-10 | 10:40 | 8137 | 26-12315 | Juniper | K9 | Boxer | MN | 26.3 | MR BRAIN W/WO | Elliott | 5.3 | EG | MUO trial pt, trial protocol. |
| 2026-11-11 | 08:35 | 8138 | 26-12318 | Samson | K9 | Labrador Ret | MN | 37.3 | MR L-S SPINE | Elliott |   | IC |   |
| 2026-11-11 | 10:40 | 8139 | 26-12325 | Tofu | FEL | DLH | M | 4.9 | MR T-L SPINE | Elliott |   | EG |   |
| 2026-11-11 | 13:05 | 8140 | 26-12333 | Ziggy | K9 | Mix | F | 20 | MR BRAIN W/WO | Elliott | 4 | TR |   |
| 2026-11-12 | 08:35 | 8141 | 26-12342 | Beau | K9 | Mix | M | 30.3 | MR STIFLE R | Gutierrez |   | TR |   |
| 2026-11-12 | 10:40 | 8142 | 26-12345 | Gunner | K9 | French Bulldog | MN | 13.2 | MR T-L SPINE W/WO | Elliott |   | EG | Stopped after Sag STIR, desat under GA, pt off table and stabilized. Finished as exam 8143. |
| 2026-11-12 | 11:28 | 8143 | 26-12345 | Gunner | K9 | French Bulldog | MN | 13.2 | MR T-L SPINE W/WO | Elliott | 2.6 | EG | Remainder of exam 8142. A. Tran merged both under 8142 in PACS 11/13, this exam's series renumbered +50 (3 = 53 etc). |
| 2026-11-12 | 13:05 | 8144 | 26-12360 | Louie | K9 | CKCS | MN | 8.4 | MR C-SPINE | Elliott |   | EG |   |
| 2026-11-13 | 08:35 | 8145 | 26-12377 | Ranger | K9 | CKCS | M | 8.9 | MR C-SPINE W/WO | Elliott | 1.8 | IC |   |
| 2026-11-13 | 10:40 | 8146 | 26-12389 | Maple | K9 | Dachshund | MN | 7.9 | MR T-L SPINE | Elliott |   | TR |   |
| 2026-11-16 | 07:20 | 8147 | QC-2643 | PHANTOM | - |   |   |   | QC PHANTOM WEEKLY |   |   | IC | Passed. |
| 2026-11-16 | 08:35 | 8148 | 26-12397 | Ace | K9 | Boxer | M | 28.4 | MR BRAIN W/WO | Elliott | 5.7 | EG | Sag T2 FSE repeated for motion, both kept. |
| 2026-11-16 | 10:40 | 8149 | 26-12440 | Waffles | K9 | Labrador Ret | FS | 37.3 | MR STIFLE L | Gutierrez |   | TR | Case no. typed wrong at console (26-12404). Correct is 26-12440, fixed in PACS 11/16. |
| 2026-11-17 | 07:20 | 8150 | SVC-1117 | PHANTOM | - |   |   |   | SERVICE FLEX COIL SNR |   |   | IC | Large flex coil connector replaced. SNR check passed, coil back in use. |
| 2026-11-17 | 08:35 | 8151 | 26-12416 | Fern | K9 | Cocker Spaniel | MN | 12.9 | MR T-L SPINE | Elliott |   | IC |   |
| 2026-11-17 | 10:40 | 8152 | 26-12421 | Rocco | K9 | French Bulldog | MN | 12 | MR BRAIN W/WO | Elliott | 2.4 | EG |   |
| 2026-11-18 | 08:35 | 8153 | 26-12424 | Sadie | K9 | Cocker Spaniel | M | 12.9 | MR T-L SPINE | Elliott |   | EG |   |
| 2026-11-19 | 08:35 | 8154 | 26-12435 | Tilly | K9 | Belg Malinois | M | 28.7 | MR L-S SPINE | Elliott |   | IC |   |
| 2026-11-19 | 10:40 | 8155 | 26-12443 | Harley | K9 | Chihuahua | FS | 3 | MR C-SPINE | Elliott |   | EG |   |
| 2026-11-20 | 08:35 | 8156 | 26-12460 | Baxter | K9 | Staff Terrier | FS | 27 | MR STIFLE L | Gutierrez |   | TR |   |
| 2026-11-20 | 10:40 | 8157 | 26-12469 | Freya | K9 | CKCS | FS | 9.6 | MR C-SPINE | Elliott |   | EG |   |
| 2026-11-20 | 13:05 | 8158 | 26-12480 | Whiskers | FEL | DSH | M | 5.8 | MR BRAIN W/WO | Elliott | 1.2 | IC |   |
| 2026-11-21 | 19:20 | 8159 | 26-12492 | Binx | FEL | DSH | MN | 5.9 | MR T-L SPINE | Elliott |   | IC |   |
| 2026-11-23 | 07:20 | 8160 | QC-2644 | PHANTOM | - |   |   |   | QC PHANTOM WEEKLY |   |   | EG | Passed. |
| 2026-11-23 | 08:35 | 8161 | 26-12499 | Bruno | K9 | Cocker Spaniel | MN | 12.1 | MR T-L SPINE | Elliott |   | EG |   |
| 2026-11-23 | 10:40 | 8162 | 26-12510 | Bear | K9 | Boxer | M | 28.7 | MR BRAIN W/WO | Elliott | 5.7 | IC | MUO trial pt, trial protocol. |
| 2026-11-24 | 08:35 | 8163 | 26-12514 | Salem | FEL | DSH | FS | 6 | MR BRAIN W/WO | Elliott | 1.2 | EG |   |
| 2026-11-24 | 10:40 | 8164 | 26-12522 | Pearl | FEL | DSH | FS | 5.3 | MR BRAIN W/WO | Elliott | 1.1 | EG |   |
| 2026-11-25 | 08:35 | 8165 | 26-12527 | Nova | K9 | Mix | M | 27.5 | MR BRACH PLEXUS W/WO | Elliott | 5.5 | TR |   |
| 2026-11-25 | 10:40 | 8166 | 26-12533 | Hank | K9 | French Bulldog | M | 13.4 | MR T-L SPINE | Elliott |   | EG |   |
| 2026-11-25 | 13:05 | 8167 | 26-12545 | Winnie | K9 | Yorkshire Terrier | FS | 3.3 | MR BRAIN W/WO | Elliott | 0.7 | EG |   |
| 2026-11-27 | 08:35 | 8168 | 26-12562 | Bella | K9 | Beagle | M | 12.7 | MR BRAIN W/WO | Elliott | 2.5 | EG |   |
| 2026-11-28 | 19:20 | 8169 | 26-12571 | Pumpkin | FEL | DLH | F | 4 | MR T-L SPINE | Elliott |   | EG |   |
| 2026-11-30 | 07:20 | 8170 | QC-2645 | PHANTOM | - |   |   |   | QC PHANTOM WEEKLY |   |   | TR | Passed. |
| 2026-11-30 | 08:35 | 8171 | 26-12588 | Olive | K9 | Golden Ret | FS | 29.5 | MR BRAIN W/WO | Elliott | 5.9 | TR |   |

## PACS\_series\_export\_20261211.csv

[Open the file](inputs/PACS_series_export_20261211.csv) · CSV table, 42 KB

| StudyID | Accession | CaseNo | Patient | StudyDate | StudyDesc | Modality | SeriesNo | SeriesDesc | Instances | LastReceived | ReportStatus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 8086 | QV26-04276 | 26-11854 | Wally | 2026-10-14 | MR C-SPINE | MR | 1 | 3-Plane Loc | 18 | 2026-10-14 13:10 | FINAL |
| 8086 | QV26-04276 | 26-11854 | Wally | 2026-10-14 | MR C-SPINE | MR | 3 | Sag T2 FSE | 14 | 2026-10-14 13:17 | FINAL |
| 8086 | QV26-04276 | 26-11854 | Wally | 2026-10-14 | MR C-SPINE | MR | 4 | Sag STIR | 14 | 2026-10-14 13:21 | FINAL |
| 8086 | QV26-04276 | 26-11854 | Wally | 2026-10-14 | MR C-SPINE | MR | 5 | Sag T1 FSE | 14 | 2026-10-14 13:25 | FINAL |
| 8086 | QV26-04276 | 26-11854 | Wally | 2026-10-14 | MR C-SPINE | MR | 6 | Tra T2 FSE | 27 | 2026-11-17 13:22 | FINAL |
| 8086 | QV26-04276 | 26-11854 | Wally | 2026-10-14 | MR C-SPINE | MR | 7 | Tra T2\* GRE | 27 | 2026-10-14 13:36 | FINAL |
| 8086 | QV26-04276 | 26-11854 | Wally | 2026-10-14 | MR C-SPINE | MR | 8 | Dors STIR | 24 | 2026-10-14 13:42 | FINAL |
| 8102 | QV26-04310 | 26-11984 | Boomer | 2026-10-23 | MR BRAIN W/WO | MR | 1 | 3-Plane Loc | 15 | 2026-10-23 08:44 | FINAL |
| 8102 | QV26-04310 | 26-11984 | Boomer | 2026-10-23 | MR BRAIN W/WO | MR | 3 | Sag T2 FSE | 15 | 2026-10-23 08:45 | FINAL |
| 8102 | QV26-04310 | 26-11984 | Boomer | 2026-10-23 | MR BRAIN W/WO | MR | 4 | Tra T2 FSE | 24 | 2026-10-23 08:45 | FINAL |
| 8102 | QV26-04310 | 26-11984 | Boomer | 2026-10-23 | MR BRAIN W/WO | MR | 5 | Tra T2 FLAIR | 24 | 2026-10-23 08:51 | FINAL |
| 8102 | QV26-04310 | 26-11984 | Boomer | 2026-10-23 | MR BRAIN W/WO | MR | 6 | Tra T1 SE | 24 | 2026-10-23 08:53 | FINAL |
| 8102 | QV26-04310 | 26-11984 | Boomer | 2026-10-23 | MR BRAIN W/WO | MR | 7 | Tra T2\* GRE | 24 | 2026-10-23 08:58 | FINAL |
| 8102 | QV26-04310 | 26-11984 | Boomer | 2026-10-23 | MR BRAIN W/WO | MR | 8 | Tra DWI b0/b1000 | 48 | 2026-10-23 09:08 | FINAL |
| 8102 | QV26-04310 | 26-11984 | Boomer | 2026-10-23 | MR BRAIN W/WO | MR | 9 | Tra T1 SE +C | 24 | 2026-10-23 09:09 | FINAL |
| 8102 | QV26-04310 | 26-11984 | Boomer | 2026-10-23 | MR BRAIN W/WO | MR | 10 | Sag T1 SE +C | 15 | 2026-10-23 09:18 | FINAL |
| 8102 | QV26-04310 | 26-11984 | Boomer | 2026-10-23 | MR BRAIN W/WO | MR | 11 | Dors T1 SE +C | 20 | 2026-10-23 09:23 | FINAL |
| 8102 | QV26-04310 | 26-11984 | Boomer | 2026-10-23 | MR BRAIN W/WO | MR | 800 | ADC (10^-6 mm2/s) | 24 | 2026-10-23 09:10 | FINAL |
| 8117 | QV26-04344 | 26-12107 | Thor | 2026-10-30 | MR L-S SPINE | MR | 1 | 3-Plane Loc | 21 | 2026-10-30 10:48 | FINAL |
| 8117 | QV26-04344 | 26-12107 | Thor | 2026-10-30 | MR L-S SPINE | MR | 3 | Sag T2 FSE | 13 | 2026-10-30 10:47 | FINAL |
| 8117 | QV26-04344 | 26-12107 | Thor | 2026-10-30 | MR L-S SPINE | MR | 4 | Sag STIR | 13 | 2026-10-30 10:56 | FINAL |
| 8117 | QV26-04344 | 26-12107 | Thor | 2026-10-30 | MR L-S SPINE | MR | 5 | Sag T1 FSE | 13 | 2026-10-30 11:02 | FINAL |
| 8117 | QV26-04344 | 26-12107 | Thor | 2026-10-30 | MR L-S SPINE | MR | 6 | Tra T2 FSE | 29 | 2026-10-30 11:04 | FINAL |
| 8117 | QV26-04344 | 26-12107 | Thor | 2026-10-30 | MR L-S SPINE | MR | 7 | Tra T1 FSE | 29 | 2026-10-30 11:12 | FINAL |
| 8117 | QV26-04344 | 26-12107 | Thor | 2026-10-30 | MR L-S SPINE | MR | 8 | Dors STIR | 24 | 2026-10-30 11:20 | FINAL |
| 8119 | QV26-04346 | 26-12121 | Toby | 2026-11-02 | MR BRAIN W/WO | MR | 1 | 3-Plane Loc | 21 | 2026-11-02 08:39 | FINAL |
| 8119 | QV26-04346 | 26-12121 | Toby | 2026-11-02 | MR BRAIN W/WO | MR | 3 | Sag T2 FSE | 20 | 2026-11-02 08:44 | FINAL |
| 8119 | QV26-04346 | 26-12121 | Toby | 2026-11-02 | MR BRAIN W/WO | MR | 4 | Tra T2 FSE | 21 | 2026-11-02 08:52 | FINAL |
| 8119 | QV26-04346 | 26-12121 | Toby | 2026-11-02 | MR BRAIN W/WO | MR | 5 | Tra T2 FLAIR | 21 | 2026-11-02 08:53 | FINAL |
| 8119 | QV26-04346 | 26-12121 | Toby | 2026-11-02 | MR BRAIN W/WO | MR | 6 | Tra T1 SE | 21 | 2026-11-02 08:59 | FINAL |
| 8119 | QV26-04346 | 26-12121 | Toby | 2026-11-02 | MR BRAIN W/WO | MR | 7 | Tra T2\* GRE | 21 | 2026-11-02 09:08 | FINAL |
| 8119 | QV26-04346 | 26-12121 | Toby | 2026-11-02 | MR BRAIN W/WO | MR | 8 | Tra DWI b0/b1000 | 42 | 2026-11-02 09:09 | FINAL |
| 8119 | QV26-04346 | 26-12121 | Toby | 2026-11-02 | MR BRAIN W/WO | MR | 9 | Tra T1 SE +C | 21 | 2026-11-02 09:20 | FINAL |
| 8119 | QV26-04346 | 26-12121 | Toby | 2026-11-02 | MR BRAIN W/WO | MR | 10 | Sag T1 SE +C | 20 | 2026-11-02 09:19 | FINAL |
| 8119 | QV26-04346 | 26-12121 | Toby | 2026-11-02 | MR BRAIN W/WO | MR | 11 | Dors T1 SE +C | 16 | 2026-11-02 09:24 | FINAL |
| 8119 | QV26-04346 | 26-12121 | Toby | 2026-11-02 | MR BRAIN W/WO | MR | 12 | 3D T1 SPGR +C | 152 | 2026-11-02 09:33 | FINAL |
| 8119 | QV26-04346 | 26-12121 | Toby | 2026-11-02 | MR BRAIN W/WO | MR | 800 | ADC (10^-6 mm2/s) | 21 | 2026-11-02 09:15 | FINAL |
| 8120 | QV26-04350 | 26-12136 | Midnight | 2026-11-02 | MR BRAIN W/WO | MR | 1 | 3-Plane Loc | 15 | 2026-11-02 10:48 | FINAL |
| 8120 | QV26-04350 | 26-12136 | Midnight | 2026-11-02 | MR BRAIN W/WO | MR | 3 | Sag T2 FSE | 20 | 2026-11-02 10:50 | FINAL |
| 8120 | QV26-04350 | 26-12136 | Midnight | 2026-11-02 | MR BRAIN W/WO | MR | 4 | Tra T2 FSE | 22 | 2026-11-02 10:57 | FINAL |
| 8120 | QV26-04350 | 26-12136 | Midnight | 2026-11-02 | MR BRAIN W/WO | MR | 5 | Tra T2 FLAIR | 22 | 2026-11-02 10:59 | FINAL |
| 8120 | QV26-04350 | 26-12136 | Midnight | 2026-11-02 | MR BRAIN W/WO | MR | 6 | Tra T1 SE | 22 | 2026-11-02 11:03 | FINAL |
| 8120 | QV26-04350 | 26-12136 | Midnight | 2026-11-02 | MR BRAIN W/WO | MR | 7 | Tra T2\* GRE | 22 | 2026-11-02 11:07 | FINAL |
| 8120 | QV26-04350 | 26-12136 | Midnight | 2026-11-02 | MR BRAIN W/WO | MR | 8 | Tra DWI b0/b1000 | 44 | 2026-11-02 11:10 | FINAL |
| 8120 | QV26-04350 | 26-12136 | Midnight | 2026-11-02 | MR BRAIN W/WO | MR | 9 | Tra T1 SE +C | 22 | 2026-11-02 11:17 | FINAL |
| 8120 | QV26-04350 | 26-12136 | Midnight | 2026-11-02 | MR BRAIN W/WO | MR | 10 | Sag T1 SE +C | 20 | 2026-11-02 11:22 | FINAL |
| 8120 | QV26-04350 | 26-12136 | Midnight | 2026-11-02 | MR BRAIN W/WO | MR | 11 | Dors T1 SE +C | 21 | 2026-11-02 11:30 | FINAL |
| 8120 | QV26-04350 | 26-12136 | Midnight | 2026-11-02 | MR BRAIN W/WO | MR | 12 | 3D T1 SPGR +C | 128 | 2026-11-02 11:31 | FINAL |
| 8120 | QV26-04350 | 26-12136 | Midnight | 2026-11-02 | MR BRAIN W/WO | MR | 800 | ADC (10^-6 mm2/s) | 22 | 2026-11-02 11:14 | FINAL |
| 8121 | QV26-04353 | 26-12142 | Rufus | 2026-11-02 | MR L-S SPINE | MR | 1 | 3-Plane Loc | 21 | 2026-11-02 13:13 | FINAL |
| 8121 | QV26-04353 | 26-12142 | Rufus | 2026-11-02 | MR L-S SPINE | MR | 3 | Sag T2 FSE | 15 | 2026-11-02 13:11 | FINAL |
| 8121 | QV26-04353 | 26-12142 | Rufus | 2026-11-02 | MR L-S SPINE | MR | 4 | Sag STIR | 15 | 2026-11-02 13:17 | FINAL |
| 8121 | QV26-04353 | 26-12142 | Rufus | 2026-11-02 | MR L-S SPINE | MR | 5 | Sag T1 FSE | 15 | 2026-11-02 13:25 | FINAL |
| 8121 | QV26-04353 | 26-12142 | Rufus | 2026-11-02 | MR L-S SPINE | MR | 6 | Tra T2 FSE | 29 | 2026-11-02 13:32 | FINAL |
| 8121 | QV26-04353 | 26-12142 | Rufus | 2026-11-02 | MR L-S SPINE | MR | 7 | Tra T1 FSE | 29 | 2026-11-02 13:32 | FINAL |
| 8121 | QV26-04353 | 26-12142 | Rufus | 2026-11-02 | MR L-S SPINE | MR | 8 | Dors STIR | 23 | 2026-11-02 13:42 | FINAL |
| 8121 | QV26-04353 | 26-12142 | Rufus | 2026-11-02 | MR L-S SPINE | MR | 9001 | PACS WS MPR | 40 | 2026-11-03 11:27 | FINAL |
| 8122 | QV26-04357 | 26-12147 | Mabel | 2026-11-03 | MR STIFLE L | MR | 1 | 3-Plane Loc | 15 | 2026-11-03 08:40 | CANCELLED |
| 8123 | QV26-04358 | 26-12160 | Roxy | 2026-11-03 | MR NASAL/SINUS W/WO | MR | 1 | 3-Plane Loc | 18 | 2026-11-03 10:42 | FINAL |

… (369 more rows in the original file)
