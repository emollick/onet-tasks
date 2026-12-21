# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Minh\_Graham\_questions\_and\_hours.eml

[Open the file](inputs/Minh_Graham_questions_and_hours.eml) · email, 8 KB

```
From: Minh Graham <minh.graham@rimrockmedicalfoods.com>
To: Data Management <dm@rimrockmedicalfoods.com>
Cc: Lorraine Cook <lorraine.cook@rimrockmedicalfoods.com>
Date: Mon, 20 Apr 2026 17:48:09 -0700
Subject: RMF-204 sensor job: my questions and hours

Hi,

Lorraine says the spec comes from you, so here is where I am. For background, I do inventory and web shop systems. I have not worked on a clinical trial before, so please spell things out. I'm on Python 3.12 and the company's PostgreSQL 16 server.

How I was going to do it, and what I need from you:

1. Chidi gave me the pilot script (attached). I was going to keep load() and count_events() as they are and wrap them in a job that writes to the database. It ran fine for the pilot. Any reason not to?

2. Norvane times are UTC. I'll turn them into local time using the state in the SITES tab. Ostrel times are already local, so I'll leave those alone.

3. Each night I'll pick up only the rows that are newer than the last run and add them to the tables. The file only ever gets bigger and I don't want to chew through all of it every time. OK?

4. I'll copy the files into tables exactly as they come, all columns, so we never lose anything. While I'm building I'll work on my own laptop and my own cloud database. Chidi has already sent me the two sensor files from the 20th for that.

5. Patrick asked me to show which bar each person was on next to each night. I can join that in an hour if somebody sends me the randomization file. Who has it?

6. Sometimes there are two sensors on one person at the same moment. Average them?

7. What do you want to see when a night, or a whole period, doesn't have enough data? Zero, blank, or no row?

8. How will we know it's right? I can eyeball a few people, but I don't know what normal looks like.

Hours. I can give this 18 a week for the three weeks from Monday 27 April, so 54 before the freeze on 14 May. That is a hard stop, I have another client after hours. I'm free again from 1 June. My estimates:

  A  Read both sensor files and the EDC extract into Postgres,
     wiping and reloading everything each night ................. 10
  B  Versions, withdrawn rows, repeats, two sensors at once ......  7
  C  Local time for both sensors, incl. reader clock changes ..... 12
  D  Nights table and periods table ..............................  9
  E  Level 2 events ..............................................  9
  F  Run log, keep a copy of past runs, refuse a bad file ........  5
  G  Run against your expected answers, fix what's off ...........  8
  H  On top of A: load only new rows instead of everything .......  8
  I  Fetch the Norvane file from SFTP by itself (I can copy it
     over by hand until then, it's five minutes) .................  6
  J  Dashboard for Patrick ....................................... 14
  K  Email to the site when someone reads under 54 ...............  5
  L  Second set of numbers in mmol/L .............................  3
                                                                   --
                                                                   96

So not all of it. If it helps, C could shrink to 4 hours if I just do what I wrote in point 2, and G could slide to June, because the numbers will look the same either way. That would leave room for events and most of the dashboard.

Minh

--
Minh Graham
Contract developer for Rimrock Medical Foods

[Attachments: rmf201_nightly.py]
```

## Norvane\_Partner\_Export\_v2.4.pdf

[Open the file](inputs/Norvane_Partner_Export_v2.4.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Norvane Biosensors. Partner Export interface description 2.4. Issued November 2025.
1
Partner Export
Interface description 2.4 for Halden 5. Issued November 2025.
1 What you receive
Norvane places one CSV file per study on your SFTP folder each night at about 01:30 US Pacific time. The
file name carries the date: norvane_export_YYYYMMDD.csv. The file is a full history: it holds every record
for every study participant since the study was set up, not just the last day.
Phones upload when they have a connection. A phone that has been offline can deliver readings that are
days old.
2 File format
• Comma separated, UTF-8, CRLF line ends, one header row
• Rows are in order of upload, then participant, then time
• Text is quoted only when it contains a comma
3 Fields
Field
Type
Description
SubjectRef
text 20
The study's own participant number
SensorSerial
text 12
Serial of the sensor. A new sensor has a new serial
SystemTimeUTC
timestamp
Time of the reading from the sensor's own clock, UTC, ISO 8601 with a Z
RecordType
text 3
EGV or CAL. See Section 4
GlucoseValue
text 4
Whole number in mg/dL, or the word Low or High. See Section 5
RecordVersion
integer
1 when first issued. Goes up by 1 each time Norvane reissues the record
Status
text 1
A = active, W = withdrawn. See Section 6
UploadedUTC
timestamp
When the row reached Norvane or was reissued
SourceDevice
text 60
Name of the phone that sent the row, as set by its owner
4 Record types
Code
Meaning
EGV
Automatic glucose value from the sensor, one every 5 minutes
CAL
Fingerstick value typed in by the user to calibrate the sensor. GlucoseValue holds the fingerstick result
5 Measuring range
Halden 5 measures from 40 to 400 mg/dL. Below 40 the file shows Low. Above 400 it shows High.

--- page 2 of 2 ---
Norvane Biosensors. Partner Export interface description 2.4. Issued November 2025.
2
6 Versions, withdrawals and repeats
A record is identified by SensorSerial, SystemTimeUTC and RecordType. Norvane may reissue a record
for up to 30 days, for example when late readings let the algorithm correct an earlier one. The new row has
the next RecordVersion. The earlier row stays in the file. The row with the highest RecordVersion is the
one that stands.
When the algorithm finds that a reading was not reliable, for example because of pressure on the sensor,
the record is reissued with Status W. GlucoseValue is repeated from the earlier version for reference. A
withdrawn record has no valid reading.
A phone that is replaced or has the app reinstalled may send readings a second time. These rows have
the same RecordVersion and differ only in UploadedUTC.
7 Sample
SubjectRef,SensorSerial,SystemTimeUTC,RecordType,GlucoseValue,RecordVersion,Status,UploadedUTC,SourceDevice
X-100,NV5-00000001,2025-10-04T08:15:22Z,EGV,71,1,A,2025-10-04T08:31:07Z,Galaxy S22
X-100,NV5-00000001,2025-10-04T08:20:22Z,EGV,Low,1,A,2025-10-04T08:31:07Z,Galaxy S22
X-100,NV5-00000001,2025-10-04T08:15:22Z,EGV,74,2,A,2025-10-05T02:10:00Z,Galaxy S22
8 Changes
Version
Date
Change
2.4
Nov 2025
Reissue window extended from 14 to 30 days
2.3
Jun 2025
SourceDevice added
2.2
Jan 2025
Status added; withdrawn rows were deleted before this
```

## Ostrel\_Link16\_Download\_File\_Guide\_r7.pdf

[Open the file](inputs/Ostrel_Link16_Download_File_Guide_r7.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Ostrel Diagnostics, Inc. Link 16 download file guide, revision 7, August 2025
1
Link 16 reader: download file guide
Revision 7, August 2025. For clinics and research users of Ostrel Desk.
Making a download
Plug the reader in and choose Export, then All records. Ostrel Desk writes every record in the reader's
memory, about 120 days. If the same reader is exported again later, the new file contains the earlier
records again. Several readers can be exported to one file.
The reader's clock
The Link 16 reader is a stand-alone device. It has no phone or network connection. The date and time are
set by hand at first start and can be changed in Settings. The reader does not change its clock for daylight
saving or when it is taken to another time zone. All times in the file are the reader's own clock at the
moment the record was made.
Each time the clock is changed the reader writes a clock record (type 6). Records made before the change
are not altered.
Columns
Column
Contents
ReaderSerial
Serial number of the reader
SubjectRef
Participant number typed in when the reader was set up
RecNo
Record number. Goes up by one with each record and is never reused. It shows the true
order of records
RecType
0, 1 or 6. See below
ReaderTime
MM-DD-YYYY HH:MM, 24-hour, reader clock
Glucose
mg/dL, whole number. Blank when there is no number to show. See StatusCode
StatusCode
0, 3, 4 or 7. See below. Blank on type 6
OldTime, NewTime
Type 6 only. Reader clock just before and just after the change
Record types
RecType
Meaning
0
Automatic reading. The sensor stores one every 15 minutes and passes them to the reader when the
two are brought together
1
Scan. The glucose shown when the user held the reader to the sensor. Scans are extra to the automatic
readings
6
Clock change

--- page 2 of 2 ---
Ostrel Diagnostics, Inc. Link 16 download file guide, revision 7, August 2025
2
Status codes
StatusCode
Meaning
Glucose
0
Reading in range
Number
3
Below measuring range (under 40 mg/dL)
Blank
4
Above measuring range (over 500 mg/dL)
Blank
7
Sensor could not give a reading
Blank
Gaps
The sensor holds 8 hours of readings. If it is not scanned for longer than that, the oldest are lost and do not
appear in the file at all.
Sample
ReaderSerial,SubjectRef,RecNo,RecType,ReaderTime,Glucose,StatusCode,OldTime,NewTime
OLR-00-00001,TEST1,118,0,06-14-2025 22:41,88,0,,
OLR-00-00001,TEST1,119,1,06-14-2025 22:50,83,0,,
OLR-00-00001,TEST1,120,0,06-14-2025 22:56,,3,,
OLR-00-00001,TEST1,121,6,06-14-2025 19:58,,,06-14-2025 22:58,06-14-2025 19:58
OLR-00-00001,TEST1,122,0,06-14-2025 20:11,74,0,,
```

## RMF-204\_Decision\_Log.docx

[Open the file](inputs/RMF-204_Decision_Log.docx) · Word document, 39 KB

#### RMF-204 decision log: sensors and sensor data

Decisions taken after the SAP was signed, or that the SAP leaves to the medical monitor. Copied to the trial master file monthly. Last update Friday 17 April 2026.

| **No.** | **Date**    | **Question**                                                                               | **Decision**                                                                                                                                                                                                      | **By**               |
|---------|-------------|--------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|
| D-01    | 29 Jan 2026 | Pilot used 23:00 to 06:00 as night. Keep it?                                               | No. RMF-204 uses 00:00 to 06:00, as in SAP 6.1. Published consensus reports use midnight to 06:00 and we want to be comparable.                                                                                   | W. Larson, G. Holmes |
| D-02    | 11 Feb 2026 | Halden 5 supply is short at Missoula and Boise until summer.                               | Use Link 16 for new participants there when needed. If a Halden 5 fails and there is no spare, switch that participant mid-period and carry on. Do not restart the period.                                        | G. Holmes            |
| D-03    | 25 Feb 2026 | Participant slept on the sensor and it read low for an hour. Can we strike those readings? | No. We do not remove lows by eye. If Norvane withdraws a reading in its own export it is gone. Otherwise it counts.                                                                                               | G. Holmes            |
| D-04    | 12 Mar 2026 | Two sensors on at once for part of a night (01-007). Which one do we use?                  | The one that was started first, up to its last reading. After that, the other one. Do not average them and do not use the second to fill holes in the first. New sensors are least reliable in their first hours. | G. Holmes            |
| D-05    | 16 Mar 2026 | Same question where the two sensors are different makes (03-006).                          | Same answer as D-04.                                                                                                                                                                                              | G. Holmes            |
| D-06    | 31 Mar 2026 | Participant missed a bar. Does that night still count?                                     | Yes. All 14 nights count as planned. Bars eaten are summarized separately by William.                                                                                                                             | W. Larson            |
| D-07    | 9 Apr 2026  | When exactly is the May freeze?                                                            | Noon Pacific on Thursday 14 May. William works from that copy for the sample size check and it must not move afterwards. Data keeps coming in after that for the final analysis.                                  | L. Cook, W. Larson   |
| D-08    | 17 Apr 2026 | Cover while William is on leave (20 April to 3 May).                                       | Nobody at Columbia Basin has the file open in that time. Write down anything that needs his yes and he will go through it on Monday 4 May.                                                                        | L. Cook              |

##### Open

- Ontario, OR: contract signed, activation planned 18 May. First participant likely early June. (C. Meyer)

- Link 16 stock: 14 sensors at Boise, 9 at Missoula as of 16 April. (C. Meyer)

- Norvane invoice for partner export, quarter 2. With Patrick. (L. Cook)

## RMF-204\_EDC\_extract\_20260420.xlsx

[Open the file](inputs/RMF-204_EDC_extract_20260420.xlsx) · Excel workbook, 16 KB

**Sheet: SITES**

| SITEID | SITE\_NAME | CITY | STATE | ACTIVATED | ENROLLED |
|---|---|---|---|---|---|
| 01 | South Hill Diabetes &amp; Endocrine | Spokane | WA | 2026-01-26 | 11 |
| 02 | Lakeshore Endocrinology | Coeur d'Alene | ID | 2026-02-02 | 5 |
| 03 | Clark Fork Diabetes Center | Missoula | MT | 2026-02-04 | 8 |
| 04 | Treasure Valley Metabolic Clinic | Boise | ID | 2026-02-11 | 6 |
| 05 | Snake River Family &amp; Diabetes Care | Ontario | OR | planned 18 May 2026 | 0 |

**Sheet: SUBJECTS**

| SUBJID | SITEID | AGE | SEX | V1\_SCREEN | V2\_P1\_START | V3\_P1\_END | V4\_P2\_START | V5\_P2\_END | STATUS |
|---|---|---|---|---|---|---|---|---|---|
| 01-007 | 01 | 34 | F | 2026-02-19 | 2026-03-02 | 2026-03-17 | 2026-03-30 | 2026-04-14 | Completed |
| 01-011 | 01 | 27 | M | 2026-02-20 | 2026-03-02 | 2026-03-17 | 2026-03-30 | 2026-04-14 | Completed |
| 02-004 | 02 | 51 | F | 2026-02-17 | 2026-03-02 | 2026-03-17 | 2026-03-30 | 2026-04-14 | Completed |
| 03-002 | 03 | 42 | M | 2026-02-18 | 2026-03-03 | 2026-03-18 | 2026-03-31 | 2026-04-15 | Completed |
| 03-006 | 03 | 38 | F | 2026-02-24 | 2026-03-05 | 2026-03-20 | 2026-04-02 | 2026-04-17 | Completed |
| 04-003 | 04 | 60 | M | 2026-02-19 | 2026-03-02 | 2026-03-17 | 2026-03-30 | 2026-04-14 | Completed |

**Sheet: BAR\_DIARY**

| SUBJID | PERIOD | BAR\_NO | BAR\_EATEN | BAR\_DTM | ENTRY\_DTM |
|---|---|---|---|---|---|
| 01-007 | 1 | 1 | Y | 2026-03-02 22:31 | 2026-03-02 22:34 |
| 01-007 | 1 | 2 | Y | 2026-03-03 22:22 | 2026-03-03 22:29 |
| 01-007 | 1 | 3 | Y | 2026-03-04 23:32 | 2026-03-04 23:34 |
| 01-007 | 1 | 4 | Y | 2026-03-05 22:25 | 2026-03-05 22:30 |
| 01-007 | 1 | 5 | Y | 2026-03-06 21:54 | 2026-03-06 21:58 |
| 01-007 | 1 | 6 | N |   | 2026-03-08 07:07 |
| 01-007 | 1 | 7 | Y | 2026-03-08 21:38 | 2026-03-08 21:40 |
| 01-007 | 1 | 8 | Y | 2026-03-09 21:49 | 2026-03-09 21:52 |
| 01-007 | 1 | 9 | Y | 2026-03-10 21:51 | 2026-03-10 21:53 |
| 01-007 | 1 | 10 | Y | 2026-03-11 21:40 | 2026-03-11 21:44 |
| 01-007 | 1 | 11 | Y | 2026-03-12 21:43 | 2026-03-12 21:48 |
| 01-007 | 1 | 12 | Y | 2026-03-13 22:29 | 2026-03-13 22:37 |
| 01-007 | 1 | 13 | Y | 2026-03-14 23:44 | 2026-03-14 23:47 |
| 01-007 | 1 | 14 | Y | 2026-03-15 22:45 | 2026-03-15 22:52 |
| 01-007 | 2 | 1 | Y | 2026-03-30 23:10 | 2026-03-30 23:16 |
| 01-007 | 2 | 2 | Y | 2026-03-31 23:40 | 2026-03-31 23:42 |
| 01-007 | 2 | 3 | Y | 2026-04-01 21:53 | 2026-04-01 21:54 |
| 01-007 | 2 | 4 | Y | 2026-04-02 22:59 | 2026-04-02 23:02 |
| 01-007 | 2 | 5 | Y | 2026-04-04 00:46 | 2026-04-04 00:49 |
| 01-007 | 2 | 6 | Y | 2026-04-04 23:39 | 2026-04-04 23:45 |
| 01-007 | 2 | 7 | Y | 2026-04-05 22:17 | 2026-04-05 22:21 |
| 01-007 | 2 | 8 | Y | 2026-04-06 21:48 | 2026-04-06 21:54 |
| 01-007 | 2 | 9 | Y | 2026-04-07 22:00 | 2026-04-07 22:07 |
| 01-007 | 2 | 10 | Y | 2026-04-08 21:46 | 2026-04-08 21:49 |
| 01-007 | 2 | 11 | Y | 2026-04-09 21:37 | 2026-04-09 21:39 |
| 01-007 | 2 | 12 | Y | 2026-04-10 23:29 | 2026-04-10 23:36 |
| 01-007 | 2 | 13 | Y | 2026-04-11 22:28 | 2026-04-11 22:36 |
| 01-007 | 2 | 14 | Y | 2026-04-12 22:45 | 2026-04-12 22:48 |
| 01-011 | 1 | 1 | Y | 2026-03-03 00:25 | 2026-03-03 00:31 |
| 01-011 | 1 | 2 | Y | 2026-03-03 23:40 | 2026-03-03 23:46 |
| 01-011 | 1 | 3 | Y | 2026-03-05 00:29 | 2026-03-05 00:31 |
| 01-011 | 1 | 4 | Y | 2026-03-06 00:47 | 2026-03-06 00:52 |
| 01-011 | 1 | 5 | Y | 2026-03-06 23:12 | 2026-03-06 23:20 |
| 01-011 | 1 | 6 | Y | 2026-03-07 23:12 | 2026-03-07 23:17 |
| 01-011 | 1 | 7 | Y | 2026-03-08 22:55 | 2026-03-08 22:58 |
| 01-011 | 1 | 8 | Y | 2026-03-09 22:01 | 2026-03-09 22:03 |
| 01-011 | 1 | 9 | Y | 2026-03-11 00:23 | 2026-03-11 00:27 |
| 01-011 | 1 | 10 | Y | 2026-03-11 21:44 | 2026-03-11 21:45 |
| 01-011 | 1 | 11 | Y | 2026-03-12 21:52 | 2026-03-12 21:59 |
| 01-011 | 1 | 12 | Y | 2026-03-14 00:33 | 2026-03-14 00:39 |
| 01-011 | 1 | 13 | Y | 2026-03-14 22:41 | 2026-03-14 22:48 |
| 01-011 | 1 | 14 | Y | 2026-03-15 21:35 | 2026-03-15 21:38 |
| 01-011 | 2 | 1 | Y | 2026-03-30 23:48 | 2026-03-30 23:54 |
| 01-011 | 2 | 2 | Y | 2026-04-01 00:40 | 2026-04-01 00:42 |
| 01-011 | 2 | 3 | Y | 2026-04-01 21:47 | 2026-04-01 21:55 |
| 01-011 | 2 | 4 | Y | 2026-04-02 23:12 | 2026-04-02 23:20 |
| 01-011 | 2 | 5 | Y | 2026-04-03 21:38 | 2026-04-03 21:41 |
| 01-011 | 2 | 6 | Y | 2026-04-04 21:57 | 2026-04-04 22:03 |
| 01-011 | 2 | 7 | Y | 2026-04-06 00:20 | 2026-04-06 00:26 |
| 01-011 | 2 | 8 | Y | 2026-04-06 22:08 | 2026-04-06 22:14 |
| 01-011 | 2 | 9 | Y | 2026-04-07 21:48 | 2026-04-07 21:55 |
| 01-011 | 2 | 10 | Y | 2026-04-09 00:33 | 2026-04-09 00:36 |
| 01-011 | 2 | 11 | Y | 2026-04-09 21:57 | 2026-04-09 21:59 |
| 01-011 | 2 | 12 | Y | 2026-04-10 22:41 | 2026-04-10 22:47 |
| 01-011 | 2 | 13 | Y | 2026-04-11 22:33 | 2026-04-11 22:41 |
| 01-011 | 2 | 14 | Y | 2026-04-12 22:18 | 2026-04-12 22:24 |
| 02-004 | 1 | 1 | Y | 2026-03-02 22:14 | 2026-03-02 22:20 |
| 02-004 | 1 | 2 | Y | 2026-03-03 22:08 | 2026-03-03 22:16 |
| 02-004 | 1 | 3 | Y | 2026-03-04 22:45 | 2026-03-04 22:51 |

… (109 more rows in the original file)

**Sheet: DEVICE\_LOG**

| SUBJID | PERIOD | SENSOR\_TYPE | SENSOR\_SERIAL | START\_DTM | END\_DTM | READER\_SERIAL | COMMENT |
|---|---|---|---|---|---|---|---|
| 01-007 | 1 | Norvane Halden 5 | NV5-40718550 | 2026-03-02 09:15 | 2026-03-10 05:20 |   | Signal dropping out daytime 9 Mar; taken off next morning |
| 01-007 | 1 | Norvane Halden 5 | NV5-40718566 | 2026-03-09 19:30 | 2026-03-17 10:00 |   | Put on before old one came off |
| 01-007 | 2 | Norvane Halden 5 | NV5-40722806 | 2026-03-30 09:40 | 2026-04-09 09:40 |   |   |
| 01-007 | 2 | Norvane Halden 5 | NV5-40722811 | 2026-04-09 10:20 | 2026-04-14 09:30 |   | New phone 5-6 Apr, app reinstalled; removed at visit 5 |
| 01-011 | 1 | Ostrel Link 16 | OL16-0093402 | 2026-03-02 11:10 | 2026-03-17 10:25 | OLR-88-20388 | Reader issued at visit 2. Clock put right by phone with coordinator 13 Mar |
| 01-011 | 2 | Ostrel Link 16 | OL16-0094020 | 2026-03-30 10:40 | 2026-04-14 10:10 | OLR-88-20388 | Same reader |
| 02-004 | 1 | Norvane Halden 5 | NV5-40718263 | 2026-03-02 11:20 | 2026-03-12 11:20 |   | Session ended, replaced at home |
| 02-004 | 1 | Norvane Halden 5 | NV5-40718901 | 2026-03-12 12:05 | 2026-03-17 09:40 |   | Removed at visit 3 |
| 02-004 | 2 | Norvane Halden 5 | NV5-40722417 | 2026-03-30 10:10 | 2026-04-09 10:10 |   |   |
| 02-004 | 2 | Norvane Halden 5 | NV5-40722533 | 2026-04-09 10:50 | 2026-04-14 10:05 |   | Removed at visit 5 |
| 03-002 | 1 | Norvane Halden 5 | NV5-40719044 | 2026-03-03 10:30 | 2026-03-13 10:30 |   | Replaced while travelling |
| 03-002 | 1 | Norvane Halden 5 | NV5-40719052 | 2026-03-13 11:10 | 2026-03-18 11:15 |   | Removed at visit 3 |
| 03-002 | 2 | Norvane Halden 5 | NV5-40723310 | 2026-03-31 10:00 | 2026-04-10 10:00 |   |   |
| 03-002 | 2 | Norvane Halden 5 | NV5-40723318 | 2026-04-10 10:45 | 2026-04-15 09:20 |   | Removed at visit 5 |
| 03-006 | 1 | Norvane Halden 5 | NV5-40719630 | 2026-03-05 10:40 | 2026-03-14 02:00 |   | Adhesive failing 13 Mar; no Halden 5 in stock at site, switched type |
| 03-006 | 1 | Ostrel Link 16 | OL16-0093811 | 2026-03-13 15:30 | 2026-03-20 09:30 | OLR-88-20495 | Reader issued. Old sensor left on until it gave out |
| 03-006 | 2 | Ostrel Link 16 | OL16-0094188 | 2026-04-02 09:20 | 2026-04-17 09:15 | OLR-88-20495 | Same reader |
| 04-003 | 1 | Ostrel Link 16 | OL16-0093377 | 2026-03-02 10:05 | 2026-03-17 09:05 | OLR-88-20417 | Reader issued at visit 2 |
| 04-003 | 2 | Ostrel Link 16 | OL16-0094012 | 2026-03-30 09:30 | 2026-04-14 09:50 | OLR-88-20417 | Same reader |

**Sheet: TRAVEL**

| SUBJID | FIRST\_BED\_DATE\_AWAY | LAST\_BED\_DATE\_AWAY | DESTINATION | NOTE |
|---|---|---|---|---|
| 01-007 | 2026-04-03 | 2026-04-04 | Seattle, WA |   |
| 03-002 | 2026-03-12 | 2026-03-15 | Phoenix, AZ | Spring training with family |
| 04-003 | 2026-04-06 | 2026-04-08 | Seattle, WA | Work, 3 nights |

**Sheet: FIELD\_NOTES**

| SHEET | FIELD | TYPE | NOTE |
|---|---|---|---|
| ALL | SUBJID | char(6) | Site number, dash, participant number. Matches SubjectRef in both sensor files. |
| SUBJECTS | V2\_P1\_START etc. | date | Visit dates. Sensor goes on at V2 and V4, comes off at V3 and V5. |
| BAR\_DIARY | BAR\_NO | num | 1 to 14 within the period. |
| BAR\_DIARY | BAR\_EATEN | Y/N | N = participant said the bar was not eaten. BAR\_DTM is then blank. |
| BAR\_DIARY | BAR\_DTM | datetime | When the bar was eaten. Local clock time where the participant was. |
| BAR\_DIARY | ENTRY\_DTM | datetime | When the diary entry was made. Local clock time. |
| DEVICE\_LOG | START\_DTM / END\_DTM | datetime | Sensor on and sensor off, written down by site or participant. Local clock time, to the nearest few minutes. |
| DEVICE\_LOG | READER\_SERIAL | char | Ostrel only. |
| TRAVEL | FIRST\_BED\_DATE\_AWAY | date | Date of the evening of the first night slept away from home. |
| TRAVEL | LAST\_BED\_DATE\_AWAY | date | Date of the evening of the last night slept away from home. |
| TRAVEL | DESTINATION | char(60) | Free text typed by the site. |

## RMF-204\_Protocol\_v3.0\_excerpt.docx

[Open the file](inputs/RMF-204_Protocol_v3.0_excerpt.docx) · Word document, 40 KB

#### Protocol RMF-204 (excerpt)

**A randomized, double-blind, placebo-controlled, two-period crossover trial of a slow-release starch bar eaten at bedtime to reduce overnight low glucose in adults with type 1 diabetes**

Sections 1, 2, 4, 9 and 11 to 14 are left out of this copy. Section numbers match the full protocol.

##### Synopsis

| **Item**         | **Detail**                                                                                                                                                               |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Sponsor          | Rimrock Medical Foods, Inc., 1420 N Ash Place, Spokane, WA                                                                                                               |
| Product          | RMF-20 bedtime bar, 38 g, with 25 g modified slow-release cornstarch                                                                                                     |
| Control          | Matching bar with rapidly digested starch, same energy, same wrapper                                                                                                     |
| Population       | Adults 18 to 70 with type 1 diabetes for at least 2 years, on injections or a pump without automated basal suspension, and at least 3 overnight lows in the last 4 weeks |
| Sample size      | 48 randomized, up to 60 after the blinded re-estimation (Section 10.4)                                                                                                   |
| Sites            | Five clinics in Washington, Idaho, Montana and Oregon                                                                                                                    |
| Enrollment       | February 2026 to 18 December 2026. Last participant out: February 2027                                                                                                   |
| Primary endpoint | Percentage of overnight time with sensor glucose below 70 mg/dL                                                                                                          |

#### 3 Trial design

##### 3.1 Periods

Each participant has two treatment periods of 14 bars, one bar at bedtime each evening. Participants are randomized 1:1 to RMF-20 first then control, or control first then RMF-20. There is a washout of at least 12 days between the last bar of Period 1 and the first bar of Period 2. No sensor is worn during washout.

##### 3.2 Visits

| **Visit** | **Timing**                    | **What happens**                                                   |
|-----------|-------------------------------|--------------------------------------------------------------------|
| V1        | Up to 21 days before V2       | Consent, screening, training                                       |
| V2        | Day 1 of Period 1             | Randomization, bars dispensed, sensor fitted. First bar that night |
| V3        | Morning of Day 16 of Period 1 | Sensor taken off, unused bars counted, reader download if used     |
| V4        | Day 1 of Period 2             | Bars dispensed, sensor fitted. First bar that night                |
| V5        | Morning of Day 16 of Period 2 | As V3. End of participation                                        |

Sensors therefore run from the daytime of Day 1 to the morning of Day 16, so there is usually some sensor data outside the nights that count.

#### 5 Treatment assignment and blinding

##### 5.1 Randomization

The schedule was produced by an unblinded statistician at Columbia Basin Biometrics, LLC who has no other part in the trial. It is kept on a restricted drive at Columbia Basin Biometrics. Bars are packed as numbered kits; wrapper, weight and taste are matched.

##### 5.2 Who is blinded

Participants, site staff, the medical monitor, the trial statistician and all Rimrock employees and contractors are blinded until the database is locked and the analysis populations are signed off. The one exception is the unblinded statistician named in 5.1.

Emergency unblinding of a single participant is done by telephone through the 24-hour line at Columbia Basin Biometrics and is recorded in the trial master file.

#### 6 Trial product

##### 6.1 Dose

One whole bar each evening for 14 evenings. No substitute snack is allowed if the bar is eaten.

##### 6.2 Time of the bar

The bar is eaten at bedtime, within 20 minutes of going to bed. Bedtime may be any time from 21:00 to 01:00. The participant logs each bar in the phone diary, which stamps the time.

A missed bar is recorded as not eaten and is not made up. The participant carries on with the next bar the following evening. A missed bar does not end the period and does not lengthen it.

##### 6.3 Glucose 70 mg/dL or lower at bedtime

The participant treats the low as usual with 15 g of fast carbohydrate, waits until glucose is above 70 mg/dL, and then eats the bar.

#### 7 Glucose sensors

##### 7.1 Sensors in use

The trial uses the Norvane Halden 5 for most participants. The Ostrel Link 16 is used where a participant has no suitable phone, or where the Halden 5 is out of stock. A participant should stay on one type, but may be switched when there is no other way to keep wearing a sensor. Both are used with their own alarms switched on. Participants and sites can see the readings.

|                            | **Norvane Halden 5**                        | **Ostrel Link 16**                                                            |
|----------------------------|---------------------------------------------|-------------------------------------------------------------------------------|
| Wear                       | Up to 10 days per sensor                    | Up to 16 days per sensor                                                      |
| How readings are collected | Participant's phone, then the Norvane cloud | Hand-held reader                                                              |
| How Rimrock gets them      | Partner export file, every night            | Reader plugged in at V3 and V5 and the download sent to Rimrock the same week |

##### 7.2 Ostrel readers

The coordinator sets the reader's date and time against the clinic's network clock when the reader is first issued. A participant keeps the same reader for both periods. Participants are asked to leave the clock alone, including when they travel. If a coordinator finds the clock is wrong, they help the participant set it to the right local time and note it in the device log.

##### 7.3 Replacing a sensor

A participant may put on a new sensor before taking off an old one that is running out or losing signal. Both go in the device log.

##### 7.4 Travel

Travel is allowed. Nights away from home are logged by the site at the next contact.

#### 8 Safety

##### 8.1 Adverse events

Adverse events are recorded from the first bar to V5. Serious adverse events are reported to the medical monitor within 24 hours of the site hearing of them.

##### 8.2 Hypoglycemia form

Every low the participant tells the site about goes on the HYPO form in the EDC: date and time, symptoms, fingerstick value if one was taken, what was done, and whether another person had to help. Sites ask about this at every contact.

##### 8.3 Response to lows during the trial

Participants act on the sensor's own alarms and their usual care plan. Sensor data collected by Rimrock is not used to direct anyone's care.

#### 10 Data handling and statistics

##### 10.1 Endpoints

Endpoints and data conventions are set out in the statistical analysis plan (SAP). If this protocol and the SAP differ on a calculation, the SAP is followed.

##### 10.2 Records

Trial data are identified by participant number only. Names, contact details and other direct identifiers stay at the site.

##### 10.4 Blinded sample size re-estimation

The variability of the primary endpoint is checked once, without treatment codes, using data frozen on 14 May 2026. The target may go up to 60.

## RMF-204\_SAP\_v1.1\_excerpt.pdf

[Open the file](inputs/RMF-204_SAP_v1.1_excerpt.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
RMF-204 SAP version 1.1, 13 February 2026. Columbia Basin Biometrics, LLC. Excerpt: Sections 6, 9 and 10.
1
Statistical Analysis Plan, RMF-204
Version 1.1, 13 February 2026. Author: William Larson, PhD, Columbia Basin Biometrics, LLC, Kennewick, WA.
Approved for the sponsor by Lorraine Cook and Glenda Holmes, MD. Excerpt for data handling: Sections 6, 9 and
10.
6 Data conventions for sensor glucose
6.1 Night
A night runs from 00:00 up to but not including 06:00, by local clock time at the place where the participant slept.
Night 1 of a period is the night on which the first bar of that period was eaten. Nights 2 to 14 follow on consecutive
dates. All 14 nights belong to the period whether or not the bar was eaten. Nights are labelled in listings by the
calendar date on which 06:00 falls.
6.2 Time from readings
Each automatic sensor reading stands for one nominal recording interval of the sensor that produced it. Time below,
within or above a limit is the sum of the intervals of the readings that meet the condition. The same convention is
used for coverage and for events. Readings are not interpolated and missing readings are not filled in.
6.3 Readings outside the measuring range
A reading reported as below the measuring range is given a value 1 mg/dL under the sensor's lower limit. A reading
reported as above the range is given a value 1 mg/dL over the upper limit. These readings count as time like any
other.
6.4 Valid night
A night is valid if sensor readings cover at least 70% of its length.
6.5 Evaluable period
A period is evaluable if at least 10 of its 14 nights are valid. For a period that is not evaluable, all endpoint values in
Section 9 are set to missing in the analysis dataset.
6.6 Rounding
All comparisons with a limit use unrounded values. Percentages are reported to 2 decimals, mean glucose to 1
decimal and event rates to 3 decimals, half rounded up.
9 Endpoints
9.1 Primary endpoint: TBR70
Percentage of overnight time with sensor glucose below 70 mg/dL, calculated once per participant per period over all
valid nights taken together:
TBR70 = 100 x (time below 70 mg/dL in valid nights) / (time with a reading in valid nights)
It is not the mean of nightly percentages. A value of exactly 70 mg/dL is not below 70.
9.2 Primary comparison
The within-participant difference in TBR70 between RMF-20 and control is analyzed with a linear mixed model with
fixed effects for treatment, period and sequence and a random effect for participant. Treatment codes are merged by
the unblinded statistician after database lock.

--- page 2 of 2 ---
RMF-204 SAP version 1.1, 13 February 2026. Columbia Basin Biometrics, LLC. Excerpt: Sections 6, 9 and 10.
2
9.3 Secondary endpoints
Code
Endpoint
Calculation
TBR54
Percentage of overnight time below 54 mg/dL
As TBR70, with 54 in place of 70
MEANGL
Mean overnight glucose, mg/dL
Mean over all time with a reading in valid nights taken
together
L2EVN
Number of level 2 overnight hypoglycemia events
Events (9.4) belonging to valid nights
L2RATE
Level 2 events per valid night
L2EVN divided by the number of valid nights
9.4 Level 2 hypoglycemia events
An event starts when sensor glucose has been below 54 mg/dL for at least 15 consecutive minutes. Its start time is the
time of the first of those readings. It ends when sensor glucose has been 70 mg/dL or higher for at least 15
consecutive minutes. Until it has ended, further readings below 54 mg/dL are part of the same event.
An event belongs to the night in which it starts. An event that starts before 00:00 is not an overnight event, even if it
carries on past midnight.
9.5 Multiplicity
Secondary endpoints are tested in the order TBR54, L2RATE, MEANGL at the 5% level, stopping at the first that is
not significant.
10 Blinded sample size re-estimation
One look is planned, on data frozen on 14 May 2026. It uses TBR70 only, from participants whose two periods are
both complete and evaluable at the freeze. The pooled within-participant standard deviation is estimated without
treatment codes. If it is larger than 6.5 percentage points the sample size is raised, to no more than 60 randomized.
No test of effect is made at this look and no other endpoint is examined. The frozen dataset, and the sensor and EDC
files it was made from, are kept so that the result can be reproduced.
```

## norvane\_export\_20260420.csv

[Open the file](inputs/norvane_export_20260420.csv) · CSV table, 2.6 MB

| SubjectRef | SensorSerial | SystemTimeUTC | RecordType | GlucoseValue | RecordVersion | Status | UploadedUTC | SourceDevice |
|---|---|---|---|---|---|---|---|---|
| 01-007 | NV5-40718550 | 2026-03-02T17:19:44Z | EGV | 183 | 1 | A | 2026-03-02T17:35:47Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T17:24:44Z | EGV | 183 | 1 | A | 2026-03-02T17:35:47Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T17:29:44Z | EGV | 181 | 1 | A | 2026-03-02T17:35:47Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T17:34:44Z | EGV | 179 | 1 | A | 2026-03-02T17:35:47Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T17:39:44Z | EGV | 176 | 1 | A | 2026-03-02T17:48:56Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T17:44:44Z | EGV | 174 | 1 | A | 2026-03-02T17:48:56Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T17:49:44Z | EGV | 176 | 1 | A | 2026-03-02T18:07:08Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T17:54:44Z | EGV | 174 | 1 | A | 2026-03-02T18:07:08Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T17:59:44Z | EGV | 173 | 1 | A | 2026-03-02T18:07:08Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T18:04:44Z | EGV | 170 | 1 | A | 2026-03-02T18:07:08Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T18:09:44Z | EGV | 161 | 1 | A | 2026-03-02T18:56:23Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T18:14:44Z | EGV | 158 | 1 | A | 2026-03-02T18:56:23Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T18:19:44Z | EGV | 160 | 1 | A | 2026-03-02T18:56:23Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T18:24:44Z | EGV | 163 | 1 | A | 2026-03-02T18:56:23Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T18:29:44Z | EGV | 158 | 1 | A | 2026-03-02T18:56:23Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T18:34:44Z | EGV | 156 | 1 | A | 2026-03-02T18:56:23Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T18:39:44Z | EGV | 152 | 1 | A | 2026-03-02T18:56:23Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T18:44:44Z | EGV | 149 | 1 | A | 2026-03-02T18:56:23Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T18:49:44Z | EGV | 148 | 1 | A | 2026-03-02T18:56:23Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T18:54:44Z | EGV | 152 | 1 | A | 2026-03-02T18:56:23Z | Shirley's iPhone |
| 02-004 | NV5-40718263 | 2026-03-02T19:21:41Z | EGV | 158 | 1 | A | 2026-03-02T19:23:58Z | Sharon's iPhone 13 |
| 02-004 | NV5-40718263 | 2026-03-02T19:26:41Z | EGV | 158 | 1 | A | 2026-03-02T19:30:24Z | Sharon's iPhone 13 |
| 01-007 | NV5-40718550 | 2026-03-02T18:59:44Z | EGV | 152 | 1 | A | 2026-03-02T19:48:16Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T19:04:44Z | EGV | 154 | 1 | A | 2026-03-02T19:48:16Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T19:09:44Z | EGV | 157 | 1 | A | 2026-03-02T19:48:16Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T19:14:44Z | EGV | 151 | 1 | A | 2026-03-02T19:48:16Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T19:19:44Z | EGV | 151 | 1 | A | 2026-03-02T19:48:16Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T19:24:44Z | EGV | 145 | 1 | A | 2026-03-02T19:48:16Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T19:29:44Z | EGV | 144 | 1 | A | 2026-03-02T19:48:16Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T19:34:44Z | EGV | 144 | 1 | A | 2026-03-02T19:48:16Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T19:39:44Z | EGV | 134 | 1 | A | 2026-03-02T19:48:16Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T19:44:44Z | EGV | 131 | 1 | A | 2026-03-02T19:48:16Z | Shirley's iPhone |
| 02-004 | NV5-40718263 | 2026-03-02T19:31:41Z | EGV | 157 | 1 | A | 2026-03-02T20:10:36Z | Sharon's iPhone 13 |
| 02-004 | NV5-40718263 | 2026-03-02T19:36:41Z | EGV | 156 | 1 | A | 2026-03-02T20:10:36Z | Sharon's iPhone 13 |
| 02-004 | NV5-40718263 | 2026-03-02T19:41:41Z | EGV | 153 | 1 | A | 2026-03-02T20:10:36Z | Sharon's iPhone 13 |
| 02-004 | NV5-40718263 | 2026-03-02T19:46:41Z | EGV | 147 | 1 | A | 2026-03-02T20:10:36Z | Sharon's iPhone 13 |
| 02-004 | NV5-40718263 | 2026-03-02T19:51:41Z | EGV | 148 | 1 | A | 2026-03-02T20:10:36Z | Sharon's iPhone 13 |
| 02-004 | NV5-40718263 | 2026-03-02T19:56:41Z | EGV | 150 | 1 | A | 2026-03-02T20:10:36Z | Sharon's iPhone 13 |
| 02-004 | NV5-40718263 | 2026-03-02T20:01:41Z | EGV | 156 | 1 | A | 2026-03-02T20:10:36Z | Sharon's iPhone 13 |
| 02-004 | NV5-40718263 | 2026-03-02T20:06:41Z | EGV | 162 | 1 | A | 2026-03-02T20:10:36Z | Sharon's iPhone 13 |
| 01-007 | NV5-40718550 | 2026-03-02T19:49:44Z | EGV | 129 | 1 | A | 2026-03-02T20:17:30Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T19:54:44Z | EGV | 123 | 1 | A | 2026-03-02T20:17:30Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T19:59:44Z | EGV | 124 | 1 | A | 2026-03-02T20:17:30Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T20:04:44Z | EGV | 122 | 1 | A | 2026-03-02T20:17:30Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T20:09:44Z | EGV | 126 | 1 | A | 2026-03-02T20:17:30Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T20:14:44Z | EGV | 130 | 1 | A | 2026-03-02T20:17:30Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T20:15:05Z | CAL | 123 | 1 | A | 2026-03-02T20:27:00Z | Shirley's iPhone |
| 02-004 | NV5-40718263 | 2026-03-02T20:11:41Z | EGV | 158 | 1 | A | 2026-03-02T20:28:39Z | Sharon's iPhone 13 |
| 02-004 | NV5-40718263 | 2026-03-02T20:16:41Z | EGV | 160 | 1 | A | 2026-03-02T20:28:39Z | Sharon's iPhone 13 |
| 02-004 | NV5-40718263 | 2026-03-02T20:21:41Z | EGV | 160 | 1 | A | 2026-03-02T20:28:39Z | Sharon's iPhone 13 |
| 02-004 | NV5-40718263 | 2026-03-02T20:26:41Z | EGV | 155 | 1 | A | 2026-03-02T20:28:39Z | Sharon's iPhone 13 |
| 01-007 | NV5-40718550 | 2026-03-02T20:19:44Z | EGV | 133 | 1 | A | 2026-03-02T20:47:08Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T20:24:44Z | EGV | 136 | 1 | A | 2026-03-02T20:47:08Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T20:29:44Z | EGV | 133 | 1 | A | 2026-03-02T20:47:08Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T20:34:44Z | EGV | 138 | 1 | A | 2026-03-02T20:47:08Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T20:39:44Z | EGV | 132 | 1 | A | 2026-03-02T20:47:08Z | Shirley's iPhone |
| 01-007 | NV5-40718550 | 2026-03-02T20:44:44Z | EGV | 129 | 1 | A | 2026-03-02T20:47:08Z | Shirley's iPhone |
| 02-004 | NV5-40718263 | 2026-03-02T20:31:41Z | EGV | 155 | 1 | A | 2026-03-02T20:55:52Z | Sharon's iPhone 13 |
| 02-004 | NV5-40718263 | 2026-03-02T20:36:41Z | EGV | 165 | 1 | A | 2026-03-02T20:55:52Z | Sharon's iPhone 13 |

… (28,569 more rows in the original file)

## ostrel\_download\_20260420.csv

[Open the file](inputs/ostrel_download_20260420.csv) · CSV table, 442 KB

| ReaderSerial | SubjectRef | RecNo | RecType | ReaderTime | Glucose | StatusCode | OldTime | NewTime |
|---|---|---|---|---|---|---|---|---|
| OLR-88-20388 | 01-011 | 42 | 0 | 03-02-2026 12:11 | 154 | 0 |   |   |
| OLR-88-20388 | 01-011 | 43 | 0 | 03-02-2026 12:26 | 152 | 0 |   |   |
| OLR-88-20388 | 01-011 | 44 | 0 | 03-02-2026 12:41 | 153 | 0 |   |   |
| OLR-88-20388 | 01-011 | 45 | 0 | 03-02-2026 12:56 | 168 | 0 |   |   |
| OLR-88-20388 | 01-011 | 46 | 0 | 03-02-2026 13:11 | 179 | 0 |   |   |
| OLR-88-20388 | 01-011 | 47 | 0 | 03-02-2026 13:26 | 203 | 0 |   |   |
| OLR-88-20388 | 01-011 | 48 | 0 | 03-02-2026 13:41 | 216 | 0 |   |   |
| OLR-88-20388 | 01-011 | 49 | 0 | 03-02-2026 13:56 | 206 | 0 |   |   |
| OLR-88-20388 | 01-011 | 50 | 0 | 03-02-2026 14:11 | 200 | 0 |   |   |
| OLR-88-20388 | 01-011 | 51 | 1 | 03-02-2026 14:17 | 199 | 0 |   |   |
| OLR-88-20388 | 01-011 | 52 | 0 | 03-02-2026 14:26 | 204 | 0 |   |   |
| OLR-88-20388 | 01-011 | 53 | 0 | 03-02-2026 14:41 | 200 | 0 |   |   |
| OLR-88-20388 | 01-011 | 54 | 0 | 03-02-2026 14:56 | 195 | 0 |   |   |
| OLR-88-20388 | 01-011 | 55 | 1 | 03-02-2026 14:58 | 201 | 0 |   |   |
| OLR-88-20388 | 01-011 | 56 | 0 | 03-02-2026 15:11 | 182 | 0 |   |   |
| OLR-88-20388 | 01-011 | 57 | 0 | 03-02-2026 15:26 | 177 | 0 |   |   |
| OLR-88-20388 | 01-011 | 58 | 0 | 03-02-2026 15:41 | 184 | 0 |   |   |
| OLR-88-20388 | 01-011 | 59 | 0 | 03-02-2026 15:56 | 182 | 0 |   |   |
| OLR-88-20388 | 01-011 | 60 | 0 | 03-02-2026 16:11 | 170 | 0 |   |   |
| OLR-88-20388 | 01-011 | 61 | 0 | 03-02-2026 16:26 | 175 | 0 |   |   |
| OLR-88-20388 | 01-011 | 62 | 0 | 03-02-2026 16:41 | 176 | 0 |   |   |
| OLR-88-20388 | 01-011 | 63 | 0 | 03-02-2026 16:56 | 169 | 0 |   |   |
| OLR-88-20388 | 01-011 | 64 | 0 | 03-02-2026 17:11 | 161 | 0 |   |   |
| OLR-88-20388 | 01-011 | 65 | 0 | 03-02-2026 17:26 | 152 | 0 |   |   |
| OLR-88-20388 | 01-011 | 66 | 0 | 03-02-2026 17:41 | 159 | 0 |   |   |
| OLR-88-20388 | 01-011 | 67 | 0 | 03-02-2026 17:56 | 176 | 0 |   |   |
| OLR-88-20388 | 01-011 | 68 | 0 | 03-02-2026 18:11 | 218 | 0 |   |   |
| OLR-88-20388 | 01-011 | 69 | 0 | 03-02-2026 18:26 | 244 | 0 |   |   |
| OLR-88-20388 | 01-011 | 70 | 0 | 03-02-2026 18:41 | 247 | 0 |   |   |
| OLR-88-20388 | 01-011 | 71 | 1 | 03-02-2026 18:46 | 242 | 0 |   |   |
| OLR-88-20388 | 01-011 | 72 | 0 | 03-02-2026 18:56 | 247 | 0 |   |   |
| OLR-88-20388 | 01-011 | 73 | 0 | 03-02-2026 19:11 | 248 | 0 |   |   |
| OLR-88-20388 | 01-011 | 74 | 0 | 03-02-2026 19:26 | 234 | 0 |   |   |
| OLR-88-20388 | 01-011 | 75 | 0 | 03-02-2026 19:41 | 224 | 0 |   |   |
| OLR-88-20388 | 01-011 | 76 | 0 | 03-02-2026 19:56 | 209 | 0 |   |   |
| OLR-88-20388 | 01-011 | 77 | 0 | 03-02-2026 20:11 | 206 | 0 |   |   |
| OLR-88-20388 | 01-011 | 78 | 0 | 03-02-2026 20:26 | 200 | 0 |   |   |
| OLR-88-20388 | 01-011 | 79 | 0 | 03-02-2026 20:41 | 183 | 0 |   |   |
| OLR-88-20388 | 01-011 | 80 | 1 | 03-02-2026 20:52 | 181 | 0 |   |   |
| OLR-88-20388 | 01-011 | 81 | 0 | 03-02-2026 20:56 | 181 | 0 |   |   |
| OLR-88-20388 | 01-011 | 82 | 0 | 03-02-2026 21:11 | 173 | 0 |   |   |
| OLR-88-20388 | 01-011 | 83 | 0 | 03-02-2026 21:26 | 166 | 0 |   |   |
| OLR-88-20388 | 01-011 | 84 | 0 | 03-02-2026 21:41 | 158 | 0 |   |   |
| OLR-88-20388 | 01-011 | 85 | 0 | 03-02-2026 21:56 | 165 | 0 |   |   |
| OLR-88-20388 | 01-011 | 86 | 0 | 03-02-2026 22:11 | 162 | 0 |   |   |
| OLR-88-20388 | 01-011 | 87 | 0 | 03-02-2026 22:26 | 152 | 0 |   |   |
| OLR-88-20388 | 01-011 | 88 | 0 | 03-02-2026 22:41 | 150 | 0 |   |   |
| OLR-88-20388 | 01-011 | 89 | 0 | 03-02-2026 22:56 | 148 | 0 |   |   |
| OLR-88-20388 | 01-011 | 90 | 0 | 03-02-2026 23:11 | 136 | 0 |   |   |
| OLR-88-20388 | 01-011 | 91 | 0 | 03-02-2026 23:26 | 141 | 0 |   |   |
| OLR-88-20388 | 01-011 | 92 | 0 | 03-02-2026 23:41 | 140 | 0 |   |   |
| OLR-88-20388 | 01-011 | 93 | 0 | 03-02-2026 23:56 | 135 | 0 |   |   |
| OLR-88-20388 | 01-011 | 94 | 0 | 03-03-2026 00:11 | 130 | 0 |   |   |
| OLR-88-20388 | 01-011 | 95 | 0 | 03-03-2026 00:26 | 133 | 0 |   |   |
| OLR-88-20388 | 01-011 | 96 | 0 | 03-03-2026 00:41 | 139 | 0 |   |   |
| OLR-88-20388 | 01-011 | 97 | 0 | 03-03-2026 00:56 | 131 | 0 |   |   |
| OLR-88-20388 | 01-011 | 98 | 0 | 03-03-2026 01:11 | 134 | 0 |   |   |
| OLR-88-20388 | 01-011 | 99 | 0 | 03-03-2026 01:26 | 122 | 0 |   |   |
| OLR-88-20388 | 01-011 | 100 | 0 | 03-03-2026 01:41 | 106 | 0 |   |   |

… (8,539 more rows in the original file)

## rmf201\_nightly.py

[Open the file](inputs/rmf201_nightly.py) · Python code, 3 KB

```
#!/usr/bin/env python3
# rmf201_nightly.py
# RMF-201 pilot (South Hill only, 12 people, Sep-Oct 2024). Norvane Halden 5 only.
# Reads the partner export and writes one row per person with overnight time below 70.
# Usage: python rmf201_nightly.py norvane_export_YYYYMMDD.csv starts.csv out.csv
# 2024-09-12  first version
# 2024-10-03  v2 drop fingersticks
# 2024-10-21  v3 append to out.csv so the sheet keeps its formatting; add events
import csv
import os
import sys

import pandas as pd

NIGHT_START = 23        # hour
NIGHT_END = 6
READINGS_PER_NIGHT = 84
NIGHTS = 14


def load(path):
    df = pd.read_csv(path)
    df = df[df["RecordType"] == "EGV"].copy()
    df["glucose"] = pd.to_numeric(df["GlucoseValue"], errors="coerce")
    df = df.dropna(subset=["glucose"])
    df = df.drop_duplicates(subset=["SubjectRef", "SystemTimeUTC", "glucose"])
    df["local"] = pd.to_datetime(df["SystemTimeUTC"]).dt.tz_convert("US/Pacific").dt.tz_localize(None)
    return df


def night_rows(df, first_bar):
    """Keep overnight readings and label each with the date the night began."""
    h = df["local"].dt.hour
    n = df[(h >= NIGHT_START) | (h < NIGHT_END)].copy()
    n["night"] = (n["local"] - pd.Timedelta(hours=NIGHT_END)).dt.normalize()
    first = pd.Timestamp(first_bar).normalize()
    last = first + pd.Timedelta(days=NIGHTS - 1)
    return n[(n["night"] >= first) & (n["night"] <= last)]


def count_events(n):
    """Three readings in a row under 54 starts one; three in a row at 70 or over ends it."""
    events = 0
    for _, g in n.sort_values("local").groupby("night"):
        low = high = 0
        inside = False
        for v in g["glucose"]:
            if not inside:
                low = low + 1 if v < 54 else 0
                if low == 3:
                    events += 1
                    inside = True
                    high = 0
            else:
                high = high + 1 if v >= 70 else 0
                if high == 3:
                    inside = False
                    low = 0
    return events


def main(export, starts, out):
    df = load(export)
    st = pd.read_csv(starts, dtype=str)      # SUBJID, FIRST_BAR
    rows = []
    for s in st.itertuples():
        n = night_rows(df[df["SubjectRef"] == s.SUBJID], s.FIRST_BAR)
        if n.empty:
            continue
        good = [k for k, g in n.groupby("night") if len(g) / READINGS_PER_NIGHT >= 0.70]
        n = n[n["night"].isin(good)]
        rows.append({
            "SUBJID": s.SUBJID,
            "NIGHTS": len(good),
            "TBR70": round(100 * (n["glucose"] < 70).mean(), 2),
            "MEAN": round(n["glucose"].mean(), 1),
            "EVENTS": count_events(n),
        })
    new = not os.path.exists(out)
    with open(out, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["SUBJID", "NIGHTS", "TBR70", "MEAN", "EVENTS"])
        if new:
            w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main(*sys.argv[1:4])
```
