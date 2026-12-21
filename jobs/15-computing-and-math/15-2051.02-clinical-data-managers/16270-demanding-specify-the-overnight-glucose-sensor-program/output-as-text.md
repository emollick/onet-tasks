# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RMF-204\_Reply\_to\_Minh\_Graham.docx

[Open the file](output/RMF-204_Reply_to_Minh_Graham.docx) · Word document, 39 KB

**To:** Minh Graham **Cc:** Lorraine Cook, Patrick Crabtree, Chidi Meyer **From:** Data Management **Date:** 21 April 2026

**RMF-204 sensor job: your questions, and what is in and out for 14 May**

Minh, good questions. The spec and a workbook with the right answers come with this note. **By the freeze, build A, B, C, D, F and G: 51 of your 54 hours.** Level 2 events come in June. C stays at 12 hours and G stays in May.

**Please do this today.** The two files Chidi sent you are real trial records, and the Norvane file has people's names in the phone column. Do not put them on your laptop or your cloud database. If they are there already, delete them, and the message they came in. Then write to Lorraine where the copies were and that they are gone. Work on the company PostgreSQL server, and use made-up rows until you have access.

##### In and out

| **Item**                                    | **Hours** | **When**          | **Why**                                                                     |
|---------------------------------------------|-----------|-------------------|-----------------------------------------------------------------------------|
| A Load and reload everything                | 10        | **14 May**        | Everything else needs it                                                    |
| B Versions, withdrawn, repeats, two sensors | 7         | **14 May**        | Changes the main number                                                     |
| C Local time and reader clocks              | 12        | **14 May**        | With your 4-hour version, 4 of the 12 test periods come out wrong           |
| D Nights and periods tables                 | 9         | **14 May**        | This is what William uses                                                   |
| F Run log, past runs, refuse bad files      | 5         | **14 May**        | The frozen copy must be kept and repeatable                                 |
| G Run against the expected answers          | 8         | **14 May**        | Errors here do not look like errors. It is the only way we would know       |
| E Level 2 events                            | 9         | **June, first**   | The May check uses only time below 70                                       |
| I Fetch the Norvane file by itself          | 6         | **June**          | Five minutes by hand. A skipped day loses nothing: each file has everything |
| J Dashboard                                 | 14        | **After E and I** | No hours before the board on 20 May. We agree what it may show first        |
| H Load only new rows                        | 8         | **Dropped**       | Old readings change. A full reload takes seconds                            |
| K Email sites under 54                      | 5         | **Dropped**       | Protocol 8.3: our sensor data is not used to direct care                    |
| L mmol/L                                    | 3         | **Dropped**       | Not in the analysis plan                                                    |

**Order.** Week of 27 April: A, B. Week of 4 May: C, start D. From 11 May: finish D, then F and G, done by Wednesday 13 May. The freeze is at noon Pacific on Thursday 14 May, so your third week's hours must fall before then. Tell me this week if they cannot. The 3 spare hours are for changes from William Larson, our statistician, who is back on 4 May. If you run late, tell me by 8 May. Do not shorten C or G.

##### Your questions

1.  **Pilot script:** do not reuse it. It has a different night, one time zone, and drops the lowest readings. It gives 12.90 for 01-007 period 1. The right answer is 11.24.

2.  **Local time:** not by state. Idaho has two time zones, and Ontario, Oregon is on Boise time. People also travel. Ostrel times are **not** local: the reader ignores summer time and people set it wrong. Your way gives 11.37 for 03-002 period 1. The right answer is 13.33. See spec steps 4 and 6.

3.  **Only new rows:** no. Norvane changes readings for up to 30 days and sends some late. Reload everything each night. For Ostrel, read every file ever received.

4.  **All columns:** no. Load only those in the spec, and never SourceDevice. The files themselves stay in a locked folder on the server.

5.  **Which bar (Patrick's first request):** no. Nobody at Rimrock may know before the database is locked, and that includes you, Patrick and me. Do not ask anyone for the randomization file. If it reaches you, do not open it. Call Lorraine.

6.  **Two sensors:** do not average. Use the one started first until its last reading, then the other.

7.  **Not enough data:** always a row. The minutes stay, and the results are blank. Never zero.

8.  **Is it right?** The workbook has all 12 periods and 168 nights. Every field must match exactly. It also lists common wrong answers and their causes.

**Patrick's second request, level 3 lows:** the sensors cannot show them. Level 3 means someone else had to help, at any glucose value. Clinics record that on the HYPO form in the EDC. Do not build a level 3 flag. Level 2 is in: you get a count per night in June, and minutes below 54 in May.

A few rules are waiting for William's yes (spec section 10). Build them as written. If anything is unclear, ask before you choose.

## RMF-204\_Sensor\_Job\_Field\_Sources\_and\_Expected\_Answers.xlsx

[Open the file](output/RMF-204_Sensor_Job_Field_Sources_and_Expected_Answers.xlsx) · Excel workbook, 64 KB

**Sheet: README**

| RMF-204 sensor job: field sources and expected answers | 21 April 2026 |
|---|---|
| What this is | Two things for the RMF-204 nightly sensor job: where every output field comes from, and the answers the program must give for the 6 finished participants. The rules themselves are in RMF-204\_Sensor\_Job\_Spec.docx. Step, C- and D- numbers here match the spec and the decision log. |
| Input files behind the answers | norvane\_export\_20260420.csv, ostrel\_download\_20260420.csv, RMF-204\_EDC\_extract\_20260420.xlsx. Run with cut time 2026-04-20T12:00:00-07:00. |
| Field\_sources | One row per output field of NIGHTS and PERIODS: source, how it is worked out, when it is blank, when it is due. |
| Input\_columns | Every column in the input files and whether to load it. |
| Lookups | The small tables the program needs that are not in the input files. |
| Expected\_PERIODS | 12 rows. Same field names and order as the output table, without RUN\_ID. |
| Expected\_NIGHTS | 168 rows. Same field names and order as the output table, without RUN\_ID. |
| Expected\_EVENTS | Every level 2 event found, counted or not, and why. Not an output table. Use it when an event count is off. |
| Checkpoints | Row counts and clock offsets after each step, to find the step where a difference starts. |
| If\_it\_differs | Wrong answers you get from common mistakes, worked out on these files. Look up your wrong number. |
| Extra\_cases | Made-up cases for things the 6 do not show: autumn clock change, Ontario, missed first bar and others. |
| Period\_check | Formulas that rebuild the period results from Expected\_NIGHTS. |
| How to compare | Match on SUBJID, PERIOD and NIGHT. Every field must be equal, with no tolerance. Empty cell = NULL in the database, never 0. A 0 is a real zero. UTC times are text in the form 2026-03-03T08:00:00Z. Dates are Excel dates. |
| Before June | L2EV\_N, L2EVN and L2RATE are built in June. Until then the program leaves them NULL: skip those three when comparing. All other fields must match by 13 May. |
| How the answers were checked | Calculated twice by separate programs, one in Python and one in PostgreSQL 16. All 168 nights and 12 periods agreed on every sum, flag, event count and result. The sums and counts in Extra\_cases were checked the same way where the case has sensor rows. |
| What could still change | William Larson has not yet confirmed rules C-01 to C-11 (spec section 10). On these 6 participants, C-01, C-06, C-07 and C-10 would change answers. If he changes one, this workbook is reissued with a new date. |
| Blinding and privacy | No treatment information is in here or behind it. Participant numbers only. |

**Sheet: Field\_sources**

| Table | No. | Field | Type | What it is | Comes from | How it is worked out | Step | Rule it follows | Blank (NULL) when | Due |
|---|---|---|---|---|---|---|---|---|---|---|
| NIGHTS | 1 | SUBJID | text(6) | Participant number, like 03-002 | EDC SUBJECTS.SUBJID | Copy. One set of 14 rows for each participant and period that has at least one bar with BAR\_EATEN = Y. | 6 | Protocol 3.1 | Never | 14 May |
| NIGHTS | 2 | SITEID | text(2) | Clinic number | EDC SUBJECTS.SITEID | Copy. | 6 |   | Never | 14 May |
| NIGHTS | 3 | PERIOD | integer | 1 or 2 | EDC BAR\_DIARY.PERIOD | Copy. | 6 | Protocol 3.1 | Never | 14 May |
| NIGHTS | 4 | NIGHT | integer | 1 to 14 within the period | Counted by the program | 1 for Night 1, then up by 1 per date. Always 14 rows, with or without bars or readings. | 6 | SAP 6.1, D-06 | Never | 14 May |
| NIGHTS | 5 | NIGHTDT | date | The calendar date on which 06:00 of this night falls | EDC BAR\_DIARY.BAR\_NO, BAR\_EATEN, BAR\_DTM | Take the lowest BAR\_NO with BAR\_EATEN = Y. Its night date is the date of BAR\_DTM, plus 1 day if the hour is 12 or later. Night 1 = that date minus (BAR\_NO - 1) days. Night n = Night 1 + (n - 1) days. | 6 | SAP 6.1, C-02 | Never | 14 May |
| NIGHTS | 6 | TZ | text | Time zone where the participant slept, as an IANA name | EDC TRAVEL; tables SITE\_TZ and DEST\_TZ | Bed date = NIGHTDT - 1. If the bed date is inside a TRAVEL row (first and last date both included), use DEST\_TZ for its DESTINATION. Otherwise use SITE\_TZ for SITEID. Never use the state. | 6 | SAP 6.1 | Destination is not in DEST\_TZ | 14 May |
| NIGHTS | 7 | NSTART\_UTC | timestamptz | Start of the night in UTC | NIGHTDT, TZ | NIGHTDT 00:00 in TZ, converted to UTC. | 6 | SAP 6.1, D-01 | TZ is blank | 14 May |
| NIGHTS | 8 | NEND\_UTC | timestamptz | End of the night in UTC. Not part of the night | NIGHTDT, TZ | NIGHTDT 06:00 in TZ, converted to UTC. | 6 | SAP 6.1 | TZ is blank | 14 May |
| NIGHTS | 9 | NIGHTMIN | integer | Real length of the night in minutes | NSTART\_UTC, NEND\_UTC | NEND\_UTC - NSTART\_UTC. 360 on a normal night, 300 when clocks go forward, 420 when they go back. | 6 | SAP 6.4, C-01 | TZ is blank | 14 May |
| NIGHTS | 10 | NSTAT | text(7) | DONE or WAITING | PERSTAT, readings kept after step 5, TZ | DONE if the period is COMPLETE. Also DONE if both hold: every sensor of this period that started before NEND\_UTC has data in the files, and there is a kept reading from this period at or after NEND\_UTC. Otherwise, or if TZ is blank, WAITING. | 7 | C-03 | Never | 14 May |
| NIGHTS | 11 | SENSORS | text | Serials whose readings are used in this night, in order of use, joined with ; | Norvane SensorSerial; EDC DEVICE\_LOG.SENSOR\_SERIAL for Link 16 | List the sensors of the readings kept after step 5 that fall in the night. | 7 | D-04, D-05 | No reading, or WAITING | 14 May |
| NIGHTS | 12 | READMIN | integer | Minutes with a reading | Readings kept after step 5 | Sum of IVL (Halden 5 = 5, Link 16 = 15) over readings with NSTART\_UTC &lt;= RTIME\_UTC &lt; NEND\_UTC. 0 if there are none. | 7 | SAP 6.2 | WAITING | 14 May |
| NIGHTS | 13 | COVPCT | numeric, 2 dp | Percent of the night with a reading | READMIN, NIGHTMIN | 100 x READMIN / NIGHTMIN, rounded half up. Never use the rounded figure to decide VALIDFL. | 7 | SAP 6.4, 6.6 | WAITING | 14 May |
| NIGHTS | 14 | VALIDFL | text(1) | Y or N: valid night | READMIN, NIGHTMIN | Y if 10 x READMIN &gt;= 7 x NIGHTMIN, otherwise N. | 7 | SAP 6.4 | WAITING | 14 May |
| NIGHTS | 15 | MIN70 | integer | Minutes below 70 mg/dL | Readings kept after step 5 | Sum of IVL over readings in the night with GL &lt; 70. | 7 | SAP 6.2, 9.1 | WAITING | 14 May |
| NIGHTS | 16 | MIN54 | integer | Minutes below 54 mg/dL | Readings kept after step 5 | Sum of IVL over readings in the night with GL &lt; 54. | 7 | SAP 6.2, 9.3 | WAITING | 14 May |
| NIGHTS | 17 | GLSUM | bigint | Glucose times minutes. Needed for the mean | Readings kept after step 5 | Sum of GL x IVL over readings in the night. | 7 | SAP 9.3 | WAITING | 14 May |
| NIGHTS | 18 | TBR70\_N | numeric, 2 dp | Percent of this night below 70. For looking at only | MIN70, READMIN | 100 x MIN70 / READMIN, rounded half up. Do not average this to get TBR70. | 7 | SAP 9.1 | VALIDFL is N, or WAITING | 14 May |
| NIGHTS | 19 | TBR54\_N | numeric, 2 dp | Percent of this night below 54. For looking at only | MIN54, READMIN | 100 x MIN54 / READMIN, rounded half up. | 7 | SAP 9.3 | VALIDFL is N, or WAITING | 14 May |
| NIGHTS | 20 | MEANGL\_N | numeric, 1 dp | Mean glucose of this night, mg/dL | GLSUM, READMIN | GLSUM / READMIN, rounded half up. | 7 | SAP 9.3 | VALIDFL is N, or WAITING | 14 May |
| NIGHTS | 21 | L2EV\_N | integer | Level 2 events that start in this night | Event starts from step 9 | Count of events with NSTART\_UTC &lt;= EVSTART\_UTC &lt; NEND\_UTC. 0 if there are none. | 9 | SAP 9.4 | VALIDFL is N, or WAITING. All rows until step 9 is built | June |
| NIGHTS | 22 | RUN\_ID | text | The run that wrote the row | Run log | Copy. Not compared in the test. | 10 | SAP 10 | Never | 14 May |
| PERIODS | 1 | SUBJID | text(6) | Participant number | EDC SUBJECTS.SUBJID | Copy. One row for each participant and period that has rows in NIGHTS. | 8 |   | Never | 14 May |
| PERIODS | 2 | SITEID | text(2) | Clinic number | EDC SUBJECTS.SITEID | Copy. | 8 |   | Never | 14 May |
| PERIODS | 3 | PERIOD | integer | 1 or 2. This is the order in time. It does not say which bar | EDC BAR\_DIARY.PERIOD | Copy. | 8 | Protocol 3.1 | Never | 14 May |
| PERIODS | 4 | N1DT | date | Date of Night 1 | NIGHTS.NIGHTDT | NIGHTDT where NIGHT = 1. | 8 | SAP 6.1 | Never | 14 May |
| PERIODS | 5 | N14DT | date | Date of Night 14 | NIGHTS.NIGHTDT | NIGHTDT where NIGHT = 14. | 8 | SAP 6.1 | Never | 14 May |
| PERIODS | 6 | PERSTAT | text(8) | COMPLETE or OPEN | EDC SUBJECTS.V3\_P1\_END or V5\_P2\_END; DEVICE\_LOG; NIGHTS; the cut time | COMPLETE if all four hold: end visit date is filled and not after the cut date; Night 14 NEND\_UTC is not after the cut; TZ is filled on all 14 nights; every sensor in DEVICE\_LOG for the period has at least one reading in the sensor files or is in NO\_DATA. Otherwise OPEN. | 8 | SAP 10, C-03, C-04 | Never | 14 May |
| PERIODS | 7 | NVALID | integer | Number of valid nights | NIGHTS.VALIDFL | Count of nights with VALIDFL = Y. | 8 | SAP 6.5 | OPEN | 14 May |
| PERIODS | 8 | EVALFL | text(1) | Y or N: evaluable period | NVALID | Y if NVALID &gt;= 10, otherwise N. | 8 | SAP 6.5 | OPEN | 14 May |
| PERIODS | 9 | READMIN | integer | Minutes with a reading in valid nights | NIGHTS.READMIN | Sum over nights with VALIDFL = Y. | 8 | SAP 9.1 | OPEN | 14 May |
| PERIODS | 10 | MIN70 | integer | Minutes below 70 in valid nights | NIGHTS.MIN70 | Sum over nights with VALIDFL = Y. | 8 | SAP 9.1 | OPEN | 14 May |
| PERIODS | 11 | MIN54 | integer | Minutes below 54 in valid nights | NIGHTS.MIN54 | Sum over nights with VALIDFL = Y. | 8 | SAP 9.3 | OPEN | 14 May |
| PERIODS | 12 | GLSUM | bigint | Glucose times minutes in valid nights | NIGHTS.GLSUM | Sum over nights with VALIDFL = Y. | 8 | SAP 9.3 | OPEN | 14 May |
| PERIODS | 13 | TBR70 | numeric, 2 dp | PRIMARY ENDPOINT. Percent of overnight time below 70 | MIN70, READMIN of this row | 100 x MIN70 / READMIN, rounded half up once, at the end. | 8 | SAP 9.1, 6.5, 6.6 | OPEN, or EVALFL is N | 14 May |
| PERIODS | 14 | TBR54 | numeric, 2 dp | Percent of overnight time below 54 | MIN54, READMIN of this row | 100 x MIN54 / READMIN, rounded half up. | 8 | SAP 9.3 | OPEN, or EVALFL is N | 14 May |
| PERIODS | 15 | MEANGL | numeric, 1 dp | Mean overnight glucose, mg/dL, weighted by time | GLSUM, READMIN of this row | GLSUM / READMIN, rounded half up. | 8 | SAP 9.3, 6.6 | OPEN, or EVALFL is N | 14 May |
| PERIODS | 16 | L2EVN | integer | Number of level 2 overnight events | NIGHTS.L2EV\_N | Sum over nights with VALIDFL = Y. | 9 | SAP 9.3, 9.4 | OPEN, or EVALFL is N. All rows until step 9 is built | June |
| PERIODS | 17 | L2RATE | numeric, 3 dp | Level 2 events per valid night | L2EVN, NVALID | L2EVN / NVALID, rounded half up. | 9 | SAP 9.3, 6.6 | As L2EVN | June |
| PERIODS | 18 | SSRFL | text(1) | Y or N: participant counts for the 14 May sample size check | PERSTAT, EVALFL of both periods | Y if the participant has both periods, both COMPLETE and both EVALFL = Y. Otherwise N. Same value on both rows. | 8 | SAP 10 | Never | 14 May |
| PERIODS | 19 | RUN\_ID | text | The run that wrote the row | Run log | Copy. Not compared in the test. | 10 | SAP 10 | Never | 14 May |

**Sheet: Input\_columns**

| File or sheet | Column | Load? | Use |
|---|---|---|---|
| Norvane export | SubjectRef | Yes | Participant number. Matches SUBJID |
| Norvane export | SensorSerial | Yes | Which sensor. Links to DEVICE\_LOG.SENSOR\_SERIAL |
| Norvane export | SystemTimeUTC | Yes | Time of the reading, already UTC |
| Norvane export | RecordType | Yes | Keep EGV. Drop CAL (fingersticks) |
| Norvane export | GlucoseValue | Yes | Number, or Low = 39, High = 401 |
| Norvane export | RecordVersion | Yes | Highest one stands |
| Norvane export | Status | Yes | W = withdrawn: no reading |
| Norvane export | UploadedUTC | Yes | Picks between exact repeats; check against the cut time |
| Norvane export | SourceDevice | NO | Phone name. Contains people's names. Drop it while reading the file. Never store, log or print it |
| Ostrel download | ReaderSerial | Yes | Which reader. Part of the record key |
| Ostrel download | SubjectRef | Yes | Participant number, typed in by hand at the clinic |
| Ostrel download | RecNo | Yes | True order of records. Part of the record key |
| Ostrel download | RecType | Yes | 0 = reading, keep. 1 = scan, drop. 6 = clock change, use in step 4 |
| Ostrel download | ReaderTime | Yes | Reader's own clock. Not local time, not UTC, until step 4 |
| Ostrel download | Glucose | Yes | Number. Blank for StatusCode 3, 4 and 7 |
| Ostrel download | StatusCode | Yes | 0 = number, 3 = 39, 4 = 501, 7 = no reading |
| Ostrel download | OldTime | Yes | Type 6 only |
| Ostrel download | NewTime | Yes | Type 6 only |
| EDC SITES | SITEID | Yes | Check that each site is in SITE\_TZ |
| EDC SITES | SITE\_NAME, CITY, STATE, ACTIVATED, ENROLLED | No | Not needed. STATE must not be used for time zones |
| EDC SUBJECTS | SUBJID, SITEID | Yes | List of participants and their clinic |
| EDC SUBJECTS | V2\_P1\_START, V4\_P2\_START | Yes | Check only: Night 1 should be the day after |
| EDC SUBJECTS | V3\_P1\_END, V5\_P2\_END | Yes | End visit, for PERSTAT |
| EDC SUBJECTS | AGE, SEX, V1\_SCREEN, STATUS | No | Not needed |
| EDC BAR\_DIARY | SUBJID, PERIOD, BAR\_NO, BAR\_EATEN, BAR\_DTM | Yes | Fix the date of Night 1 |
| EDC BAR\_DIARY | ENTRY\_DTM | No | When the entry was typed, not when the bar was eaten |
| EDC DEVICE\_LOG | SUBJID, PERIOD, SENSOR\_SERIAL, READER\_SERIAL | Yes | Which sensors and reader in which period |
| EDC DEVICE\_LOG | SENSOR\_TYPE | Yes | Norvane Halden 5 or Ostrel Link 16 |
| EDC DEVICE\_LOG | START\_DTM | Yes | Which sensor started first; first setting of the reader clock |
| EDC DEVICE\_LOG | END\_DTM | No | Rounded by hand. Use the last reading instead |
| EDC DEVICE\_LOG | COMMENT | No | Free text |
| EDC TRAVEL | SUBJID, FIRST\_BED\_DATE\_AWAY, LAST\_BED\_DATE\_AWAY, DESTINATION | Yes | Time zone of nights away |
| EDC TRAVEL | NOTE | No | Free text |
| EDC FIELD\_NOTES | all | No | For people to read |

**Sheet: Lookups**

| Table | Key | Value | Note |
|---|---|---|---|
| SITE\_TZ | 01 | America/Los\_Angeles | South Hill, Spokane, WA. Pacific |
| SITE\_TZ | 02 | America/Los\_Angeles | Lakeshore, Coeur d'Alene, ID. Pacific. North Idaho is not on Boise time |
| SITE\_TZ | 03 | America/Denver | Clark Fork, Missoula, MT. Mountain |
| SITE\_TZ | 04 | America/Boise | Treasure Valley, Boise, ID. Mountain |
| SITE\_TZ | 05 | America/Boise | Snake River, Ontario, OR. Mountain. This corner of Oregon is on Boise time. Opens 18 May |
| DEST\_TZ | Seattle, WA | America/Los\_Angeles | Pacific |
| DEST\_TZ | Phoenix, AZ | America/Phoenix | Mountain standard all year. Arizona does not change its clocks |
| NO\_DATA | (empty today) |   | Serials of sensors that never gave a reading, so the period can still be COMPLETE |
| SENSOR | Norvane Halden 5 | interval 5; Low = 39; High = 401 | Norvane guide 4 and 5; SAP 6.3 |
| SENSOR | Ostrel Link 16 | interval 15; status 3 = 39; status 4 = 501 | Ostrel guide; SAP 6.3 |
| SETTING | NIGHT\_START, NIGHT\_END | 00:00, 06:00 | SAP 6.1, D-01 |
| SETTING | NIGHTS\_PER\_PERIOD | 14 | SAP 6.1 |
| SETTING | MIN\_COVER | 0.70 of NIGHTMIN | SAP 6.4 |
| SETTING | MIN\_VALID\_NIGHTS | 10 | SAP 6.5 |
| SETTING | LIMIT\_1, LIMIT\_2 | 70, 54 | SAP 9.1, 9.3 |
| SETTING | EVENT\_MINUTES | 15 | SAP 9.4 |
| SETTING | GAP\_FACTOR | 1.5 | C-08 |

**Sheet: Expected\_PERIODS**

| SUBJID | SITEID | PERIOD | N1DT | N14DT | PERSTAT | NVALID | EVALFL | READMIN | MIN70 | MIN54 | GLSUM | TBR70 | TBR54 | MEANGL | L2EVN |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01-007 | 01 | 1 | 2026-03-03 | 2026-03-16 | COMPLETE | 14 | Y | 4980 | 560 | 165 | 653065 | 11.24 | 3.31 | 131.1 | 4 |
| 01-007 | 01 | 2 | 2026-03-31 | 2026-04-13 | COMPLETE | 13 | Y | 4680 | 255 | 80 | 642160 | 5.45 | 1.71 | 137.2 | 2 |
| 01-011 | 01 | 1 | 2026-03-03 | 2026-03-16 | COMPLETE | 13 | Y | 4575 | 585 | 255 | 573855 | 12.79 | 5.57 | 125.4 | 6 |
| 01-011 | 01 | 2 | 2026-03-31 | 2026-04-13 | COMPLETE | 9 | N | 3240 | 195 | 90 | 440760 |   |   |   |   |
| 02-004 | 02 | 1 | 2026-03-03 | 2026-03-16 | COMPLETE | 13 | Y | 4470 | 335 | 185 | 586125 | 7.49 | 4.14 | 131.1 | 3 |
| 02-004 | 02 | 2 | 2026-03-31 | 2026-04-13 | COMPLETE | 13 | Y | 4680 | 410 | 185 | 659180 | 8.76 | 3.95 | 140.9 | 4 |
| 03-002 | 03 | 1 | 2026-03-04 | 2026-03-17 | COMPLETE | 13 | Y | 4575 | 610 | 370 | 648445 | 13.33 | 8.09 | 141.7 | 6 |
| 03-002 | 03 | 2 | 2026-04-01 | 2026-04-14 | COMPLETE | 13 | Y | 4590 | 390 | 185 | 730570 | 8.5 | 4.03 | 159.2 | 4 |
| 03-006 | 03 | 1 | 2026-03-06 | 2026-03-19 | COMPLETE | 13 | Y | 4620 | 725 | 420 | 582615 | 15.69 | 9.09 | 126.1 | 6 |
| 03-006 | 03 | 2 | 2026-04-03 | 2026-04-16 | COMPLETE | 13 | Y | 4605 | 270 | 135 | 635085 | 5.86 | 2.93 | 137.9 | 2 |
| 04-003 | 04 | 1 | 2026-03-03 | 2026-03-16 | COMPLETE | 10 | Y | 3465 | 420 | 180 | 439470 | 12.12 | 5.19 | 126.8 | 4 |
| 04-003 | 04 | 2 | 2026-03-31 | 2026-04-13 | COMPLETE | 13 | Y | 4620 | 285 | 120 | 642300 | 6.17 | 2.6 | 139 | 3 |

… (more columns in the original file)

**Sheet: Expected\_NIGHTS**

| SUBJID | SITEID | PERIOD | NIGHT | NIGHTDT | TZ | NSTART\_UTC | NEND\_UTC | NIGHTMIN | NSTAT | SENSORS | READMIN | COVPCT | VALIDFL | MIN70 | MIN54 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01-007 | 01 | 1 | 1 | 2026-03-03 | America/Los\_Angeles | 2026-03-03T08:00:00Z | 2026-03-03T14:00:00Z | 360 | DONE | NV5-40718550 | 360 | 100 | Y | 85 | 0 |
| 01-007 | 01 | 1 | 2 | 2026-03-04 | America/Los\_Angeles | 2026-03-04T08:00:00Z | 2026-03-04T14:00:00Z | 360 | DONE | NV5-40718550 | 360 | 100 | Y | 45 | 30 |
| 01-007 | 01 | 1 | 3 | 2026-03-05 | America/Los\_Angeles | 2026-03-05T08:00:00Z | 2026-03-05T14:00:00Z | 360 | DONE | NV5-40718550 | 360 | 100 | Y | 70 | 40 |
| 01-007 | 01 | 1 | 4 | 2026-03-06 | America/Los\_Angeles | 2026-03-06T08:00:00Z | 2026-03-06T14:00:00Z | 360 | DONE | NV5-40718550 | 360 | 100 | Y | 0 | 0 |
| 01-007 | 01 | 1 | 5 | 2026-03-07 | America/Los\_Angeles | 2026-03-07T08:00:00Z | 2026-03-07T14:00:00Z | 360 | DONE | NV5-40718550 | 360 | 100 | Y | 0 | 0 |
| 01-007 | 01 | 1 | 6 | 2026-03-08 | America/Los\_Angeles | 2026-03-08T08:00:00Z | 2026-03-08T13:00:00Z | 300 | DONE | NV5-40718550 | 300 | 100 | Y | 65 | 50 |
| 01-007 | 01 | 1 | 7 | 2026-03-09 | America/Los\_Angeles | 2026-03-09T07:00:00Z | 2026-03-09T13:00:00Z | 360 | DONE | NV5-40718550 | 360 | 100 | Y | 0 | 0 |
| 01-007 | 01 | 1 | 8 | 2026-03-10 | America/Los\_Angeles | 2026-03-10T07:00:00Z | 2026-03-10T13:00:00Z | 360 | DONE | NV5-40718550;NV5-40718566 | 360 | 100 | Y | 0 | 0 |
| 01-007 | 01 | 1 | 9 | 2026-03-11 | America/Los\_Angeles | 2026-03-11T07:00:00Z | 2026-03-11T13:00:00Z | 360 | DONE | NV5-40718566 | 360 | 100 | Y | 0 | 0 |
| 01-007 | 01 | 1 | 10 | 2026-03-12 | America/Los\_Angeles | 2026-03-12T07:00:00Z | 2026-03-12T13:00:00Z | 360 | DONE | NV5-40718566 | 360 | 100 | Y | 90 | 0 |
| 01-007 | 01 | 1 | 11 | 2026-03-13 | America/Los\_Angeles | 2026-03-13T07:00:00Z | 2026-03-13T13:00:00Z | 360 | DONE | NV5-40718566 | 360 | 100 | Y | 45 | 0 |
| 01-007 | 01 | 1 | 12 | 2026-03-14 | America/Los\_Angeles | 2026-03-14T07:00:00Z | 2026-03-14T13:00:00Z | 360 | DONE | NV5-40718566 | 360 | 100 | Y | 0 | 0 |
| 01-007 | 01 | 1 | 13 | 2026-03-15 | America/Los\_Angeles | 2026-03-15T07:00:00Z | 2026-03-15T13:00:00Z | 360 | DONE | NV5-40718566 | 360 | 100 | Y | 85 | 45 |
| 01-007 | 01 | 1 | 14 | 2026-03-16 | America/Los\_Angeles | 2026-03-16T07:00:00Z | 2026-03-16T13:00:00Z | 360 | DONE | NV5-40718566 | 360 | 100 | Y | 75 | 0 |
| 01-007 | 01 | 2 | 1 | 2026-03-31 | America/Los\_Angeles | 2026-03-31T07:00:00Z | 2026-03-31T13:00:00Z | 360 | DONE | NV5-40722806 | 360 | 100 | Y | 0 | 0 |
| 01-007 | 01 | 2 | 2 | 2026-04-01 | America/Los\_Angeles | 2026-04-01T07:00:00Z | 2026-04-01T13:00:00Z | 360 | DONE | NV5-40722806 | 360 | 100 | Y | 0 | 0 |
| 01-007 | 01 | 2 | 3 | 2026-04-02 | America/Los\_Angeles | 2026-04-02T07:00:00Z | 2026-04-02T13:00:00Z | 360 | DONE | NV5-40722806 | 360 | 100 | Y | 0 | 0 |
| 01-007 | 01 | 2 | 4 | 2026-04-03 | America/Los\_Angeles | 2026-04-03T07:00:00Z | 2026-04-03T13:00:00Z | 360 | DONE | NV5-40722806 | 360 | 100 | Y | 60 | 35 |
| 01-007 | 01 | 2 | 5 | 2026-04-04 | America/Los\_Angeles | 2026-04-04T07:00:00Z | 2026-04-04T13:00:00Z | 360 | DONE | NV5-40722806 | 360 | 100 | Y | 100 | 45 |
| 01-007 | 01 | 2 | 6 | 2026-04-05 | America/Los\_Angeles | 2026-04-05T07:00:00Z | 2026-04-05T13:00:00Z | 360 | DONE | NV5-40722806 | 200 | 55.56 | N | 80 | 55 |
| 01-007 | 01 | 2 | 7 | 2026-04-06 | America/Los\_Angeles | 2026-04-06T07:00:00Z | 2026-04-06T13:00:00Z | 360 | DONE | NV5-40722806 | 360 | 100 | Y | 0 | 0 |
| 01-007 | 01 | 2 | 8 | 2026-04-07 | America/Los\_Angeles | 2026-04-07T07:00:00Z | 2026-04-07T13:00:00Z | 360 | DONE | NV5-40722806 | 360 | 100 | Y | 0 | 0 |
| 01-007 | 01 | 2 | 9 | 2026-04-08 | America/Los\_Angeles | 2026-04-08T07:00:00Z | 2026-04-08T13:00:00Z | 360 | DONE | NV5-40722806 | 360 | 100 | Y | 55 | 0 |
| 01-007 | 01 | 2 | 10 | 2026-04-09 | America/Los\_Angeles | 2026-04-09T07:00:00Z | 2026-04-09T13:00:00Z | 360 | DONE | NV5-40722806 | 360 | 100 | Y | 0 | 0 |
| 01-007 | 01 | 2 | 11 | 2026-04-10 | America/Los\_Angeles | 2026-04-10T07:00:00Z | 2026-04-10T13:00:00Z | 360 | DONE | NV5-40722811 | 360 | 100 | Y | 40 | 0 |
| 01-007 | 01 | 2 | 12 | 2026-04-11 | America/Los\_Angeles | 2026-04-11T07:00:00Z | 2026-04-11T13:00:00Z | 360 | DONE | NV5-40722811 | 360 | 100 | Y | 0 | 0 |
| 01-007 | 01 | 2 | 13 | 2026-04-12 | America/Los\_Angeles | 2026-04-12T07:00:00Z | 2026-04-12T13:00:00Z | 360 | DONE | NV5-40722811 | 360 | 100 | Y | 0 | 0 |
| 01-007 | 01 | 2 | 14 | 2026-04-13 | America/Los\_Angeles | 2026-04-13T07:00:00Z | 2026-04-13T13:00:00Z | 360 | DONE | NV5-40722811 | 360 | 100 | Y | 0 | 0 |
| 01-011 | 01 | 1 | 1 | 2026-03-03 | America/Los\_Angeles | 2026-03-03T08:00:00Z | 2026-03-03T14:00:00Z | 360 | DONE | OL16-0093402 | 360 | 100 | Y | 120 | 90 |
| 01-011 | 01 | 1 | 2 | 2026-03-04 | America/Los\_Angeles | 2026-03-04T08:00:00Z | 2026-03-04T14:00:00Z | 360 | DONE | OL16-0093402 | 360 | 100 | Y | 0 | 0 |
| 01-011 | 01 | 1 | 3 | 2026-03-05 | America/Los\_Angeles | 2026-03-05T08:00:00Z | 2026-03-05T14:00:00Z | 360 | DONE | OL16-0093402 | 315 | 87.5 | Y | 105 | 0 |
| 01-011 | 01 | 1 | 4 | 2026-03-06 | America/Los\_Angeles | 2026-03-06T08:00:00Z | 2026-03-06T14:00:00Z | 360 | DONE | OL16-0093402 | 360 | 100 | Y | 45 | 0 |
| 01-011 | 01 | 1 | 5 | 2026-03-07 | America/Los\_Angeles | 2026-03-07T08:00:00Z | 2026-03-07T14:00:00Z | 360 | DONE | OL16-0093402 | 360 | 100 | Y | 0 | 0 |
| 01-011 | 01 | 1 | 6 | 2026-03-08 | America/Los\_Angeles | 2026-03-08T08:00:00Z | 2026-03-08T13:00:00Z | 300 | DONE | OL16-0093402 | 300 | 100 | Y | 0 | 0 |
| 01-011 | 01 | 1 | 7 | 2026-03-09 | America/Los\_Angeles | 2026-03-09T07:00:00Z | 2026-03-09T13:00:00Z | 360 | DONE | OL16-0093402 | 360 | 100 | Y | 45 | 30 |
| 01-011 | 01 | 1 | 8 | 2026-03-10 | America/Los\_Angeles | 2026-03-10T07:00:00Z | 2026-03-10T13:00:00Z | 360 | DONE | OL16-0093402 | 360 | 100 | Y | 45 | 30 |
| 01-011 | 01 | 1 | 9 | 2026-03-11 | America/Los\_Angeles | 2026-03-11T07:00:00Z | 2026-03-11T13:00:00Z | 360 | DONE | OL16-0093402 | 360 | 100 | Y | 45 | 30 |
| 01-011 | 01 | 1 | 10 | 2026-03-12 | America/Los\_Angeles | 2026-03-12T07:00:00Z | 2026-03-12T13:00:00Z | 360 | DONE | OL16-0093402 | 360 | 100 | Y | 0 | 0 |
| 01-011 | 01 | 1 | 11 | 2026-03-13 | America/Los\_Angeles | 2026-03-13T07:00:00Z | 2026-03-13T13:00:00Z | 360 | DONE | OL16-0093402 | 360 | 100 | Y | 90 | 30 |
| 01-011 | 01 | 1 | 12 | 2026-03-14 | America/Los\_Angeles | 2026-03-14T07:00:00Z | 2026-03-14T13:00:00Z | 360 | DONE | OL16-0093402 | 225 | 62.5 | N | 0 | 0 |
| 01-011 | 01 | 1 | 13 | 2026-03-15 | America/Los\_Angeles | 2026-03-15T07:00:00Z | 2026-03-15T13:00:00Z | 360 | DONE | OL16-0093402 | 360 | 100 | Y | 60 | 45 |
| 01-011 | 01 | 1 | 14 | 2026-03-16 | America/Los\_Angeles | 2026-03-16T07:00:00Z | 2026-03-16T13:00:00Z | 360 | DONE | OL16-0093402 | 360 | 100 | Y | 30 | 0 |
| 01-011 | 01 | 2 | 1 | 2026-03-31 | America/Los\_Angeles | 2026-03-31T07:00:00Z | 2026-03-31T13:00:00Z | 360 | DONE | OL16-0094020 | 360 | 100 | Y | 0 | 0 |
| 01-011 | 01 | 2 | 2 | 2026-04-01 | America/Los\_Angeles | 2026-04-01T07:00:00Z | 2026-04-01T13:00:00Z | 360 | DONE | OL16-0094020 | 180 | 50 | N | 0 | 0 |
| 01-011 | 01 | 2 | 3 | 2026-04-02 | America/Los\_Angeles | 2026-04-02T07:00:00Z | 2026-04-02T13:00:00Z | 360 | DONE | OL16-0094020 | 360 | 100 | Y | 75 | 45 |
| 01-011 | 01 | 2 | 4 | 2026-04-03 | America/Los\_Angeles | 2026-04-03T07:00:00Z | 2026-04-03T13:00:00Z | 360 | DONE | OL16-0094020 | 360 | 100 | Y | 0 | 0 |
| 01-011 | 01 | 2 | 5 | 2026-04-04 | America/Los\_Angeles | 2026-04-04T07:00:00Z | 2026-04-04T13:00:00Z | 360 | DONE | OL16-0094020 | 90 | 25 | N | 0 | 0 |
| 01-011 | 01 | 2 | 6 | 2026-04-05 | America/Los\_Angeles | 2026-04-05T07:00:00Z | 2026-04-05T13:00:00Z | 360 | DONE | OL16-0094020 | 360 | 100 | Y | 0 | 0 |
| 01-011 | 01 | 2 | 7 | 2026-04-06 | America/Los\_Angeles | 2026-04-06T07:00:00Z | 2026-04-06T13:00:00Z | 360 | DONE | OL16-0094020 | 360 | 100 | Y | 45 | 0 |
| 01-011 | 01 | 2 | 8 | 2026-04-07 | America/Los\_Angeles | 2026-04-07T07:00:00Z | 2026-04-07T13:00:00Z | 360 | DONE | OL16-0094020 | 180 | 50 | N | 0 | 0 |
| 01-011 | 01 | 2 | 9 | 2026-04-08 | America/Los\_Angeles | 2026-04-08T07:00:00Z | 2026-04-08T13:00:00Z | 360 | DONE | OL16-0094020 | 360 | 100 | Y | 0 | 0 |
| 01-011 | 01 | 2 | 10 | 2026-04-09 | America/Los\_Angeles | 2026-04-09T07:00:00Z | 2026-04-09T13:00:00Z | 360 | DONE | OL16-0094020 | 240 | 66.67 | N | 0 | 0 |
| 01-011 | 01 | 2 | 11 | 2026-04-10 | America/Los\_Angeles | 2026-04-10T07:00:00Z | 2026-04-10T13:00:00Z | 360 | DONE | OL16-0094020 | 360 | 100 | Y | 0 | 0 |
| 01-011 | 01 | 2 | 12 | 2026-04-11 | America/Los\_Angeles | 2026-04-11T07:00:00Z | 2026-04-11T13:00:00Z | 360 | DONE |   | 0 | 0 | N | 0 | 0 |
| 01-011 | 01 | 2 | 13 | 2026-04-12 | America/Los\_Angeles | 2026-04-12T07:00:00Z | 2026-04-12T13:00:00Z | 360 | DONE | OL16-0094020 | 360 | 100 | Y | 75 | 45 |
| 01-011 | 01 | 2 | 14 | 2026-04-13 | America/Los\_Angeles | 2026-04-13T07:00:00Z | 2026-04-13T13:00:00Z | 360 | DONE | OL16-0094020 | 360 | 100 | Y | 0 | 0 |
| 02-004 | 02 | 1 | 1 | 2026-03-03 | America/Los\_Angeles | 2026-03-03T08:00:00Z | 2026-03-03T14:00:00Z | 360 | DONE | NV5-40718263 | 360 | 100 | Y | 40 | 0 |
| 02-004 | 02 | 1 | 2 | 2026-03-04 | America/Los\_Angeles | 2026-03-04T08:00:00Z | 2026-03-04T14:00:00Z | 360 | DONE | NV5-40718263 | 360 | 100 | Y | 50 | 35 |
| 02-004 | 02 | 1 | 3 | 2026-03-05 | America/Los\_Angeles | 2026-03-05T08:00:00Z | 2026-03-05T14:00:00Z | 360 | DONE | NV5-40718263 | 360 | 100 | Y | 0 | 0 |

… (109 more rows and more columns in the original file)

**Sheet: Expected\_EVENTS**

| SUBJID | PERIOD | Nearest NIGHT | NIGHTDT | EVSTART\_UTC | Start, local | First reading of the 15 min at 70+, UTC | Same, local | Lowest glucose | Counted? | Why |
|---|---|---|---|---|---|---|---|---|---|---|
| 01-007 | 1 | 2 | 2026-03-04 | 2026-03-04T11:04:44Z | 2026-03-04 03:04 | 2026-03-04T11:44:44Z | 2026-03-04 03:44 | 45 | Y | Starts in a valid night |
| 01-007 | 1 | 3 | 2026-03-05 | 2026-03-05T10:49:44Z | 2026-03-05 02:49 | 2026-03-05T11:39:44Z | 2026-03-05 03:39 | 47 | Y | Starts in a valid night |
| 01-007 | 1 | 6 | 2026-03-08 | 2026-03-08T07:59:44Z | 2026-03-07 23:59 | 2026-03-08T09:09:44Z | 2026-03-08 01:09 | 45 | N | Starts before 00:00 of this night |
| 01-007 | 1 | 13 | 2026-03-15 | 2026-03-15T08:33:46Z | 2026-03-15 01:33 | 2026-03-15T09:03:46Z | 2026-03-15 02:03 | 50 | Y | Starts in a valid night |
| 01-007 | 1 | 13 | 2026-03-15 | 2026-03-15T09:58:46Z | 2026-03-15 02:58 | 2026-03-15T10:33:46Z | 2026-03-15 03:33 | 49 | Y | Starts in a valid night |
| 01-007 | 2 | 4 | 2026-04-03 | 2026-04-03T08:28:34Z | 2026-04-03 01:28 | 2026-04-03T09:18:34Z | 2026-04-03 02:18 | 48 | Y | Starts in a valid night |
| 01-007 | 2 | 5 | 2026-04-04 | 2026-04-04T09:48:34Z | 2026-04-04 02:48 | 2026-04-04T10:53:34Z | 2026-04-04 03:53 | 50 | Y | Starts in a valid night |
| 01-007 | 2 | 6 | 2026-04-05 | 2026-04-05T08:58:34Z | 2026-04-05 01:58 | 2026-04-05T10:03:34Z | 2026-04-05 03:03 | 44 | N | Starts in a night that is not valid |
| 01-011 | 1 | 1 | 2026-03-03 | 2026-03-03T10:26:00Z | 2026-03-03 02:26 | 2026-03-03T12:11:00Z | 2026-03-03 04:11 | 43 | Y | Starts in a valid night |
| 01-011 | 1 | 7 | 2026-03-09 | 2026-03-09T12:26:00Z | 2026-03-09 05:26 | 2026-03-09T12:56:00Z | 2026-03-09 05:56 | 47 | Y | Starts in a valid night |
| 01-011 | 1 | 8 | 2026-03-10 | 2026-03-10T07:26:00Z | 2026-03-10 00:26 | 2026-03-10T07:56:00Z | 2026-03-10 00:56 | 47 | Y | Starts in a valid night |
| 01-011 | 1 | 9 | 2026-03-11 | 2026-03-11T11:26:00Z | 2026-03-11 04:26 | 2026-03-11T12:11:00Z | 2026-03-11 05:11 | 49 | Y | Starts in a valid night |
| 01-011 | 1 | 10 | 2026-03-12 | 2026-03-12T05:41:00Z | 2026-03-11 22:41 | 2026-03-12T06:56:00Z | 2026-03-11 23:56 | 45 | N | Starts before 00:00 of this night |
| 01-011 | 1 | 11 | 2026-03-13 | 2026-03-13T11:56:00Z | 2026-03-13 04:56 | 2026-03-13T12:56:00Z | 2026-03-13 05:56 | 51 | Y | Starts in a valid night |
| 01-011 | 1 | 13 | 2026-03-15 | 2026-03-15T09:56:00Z | 2026-03-15 02:56 | 2026-03-15T10:41:00Z | 2026-03-15 03:41 | 45 | Y | Starts in a valid night |
| 01-011 | 2 | 3 | 2026-04-02 | 2026-04-02T09:26:00Z | 2026-04-02 02:26 | 2026-04-02T10:26:00Z | 2026-04-02 03:26 | 44 | Y | Starts in a valid night |
| 01-011 | 2 | 13 | 2026-04-12 | 2026-04-12T08:41:00Z | 2026-04-12 01:41 | 2026-04-12T09:41:00Z | 2026-04-12 02:41 | 48 | Y | Starts in a valid night |
| 01-011 | 2 | 14 | 2026-04-13 | 2026-04-14T10:56:00Z | 2026-04-14 03:56 | 2026-04-14T12:26:00Z | 2026-04-14 05:26 | 42 | N | Starts after the last night of the period |
| 02-004 | 1 | 2 | 2026-03-04 | 2026-03-04T13:21:41Z | 2026-03-04 05:21 | 2026-03-04T14:01:41Z | 2026-03-04 06:01 | 45 | Y | Starts in a valid night |
| 02-004 | 1 | 6 | 2026-03-08 | 2026-03-08T10:31:41Z | 2026-03-08 03:31 | 2026-03-08T13:21:41Z | 2026-03-08 06:21 | 44 | Y | Starts in a valid night |
| 02-004 | 1 | 8 | 2026-03-10 | 2026-03-10T06:16:41Z | 2026-03-09 23:16 | 2026-03-10T06:51:41Z | 2026-03-09 23:51 | 47 | N | Starts before 00:00 of this night |
| 02-004 | 1 | 12 | 2026-03-14 | 2026-03-14T06:47:11Z | 2026-03-13 23:47 | 2026-03-14T08:12:11Z | 2026-03-14 01:12 | 42 | N | Starts before 00:00 of this night |
| 02-004 | 1 | 12 | 2026-03-14 | 2026-03-14T12:07:11Z | 2026-03-14 05:07 | 2026-03-14T12:52:11Z | 2026-03-14 05:52 | 50 | Y | Starts in a valid night |
| 02-004 | 1 | 14 | 2026-03-16 | 2026-03-17T11:12:11Z | 2026-03-17 04:12 | 2026-03-17T12:32:11Z | 2026-03-17 05:32 | 43 | N | Starts after the last night of the period |
| 02-004 | 2 | 2 | 2026-04-01 | 2026-04-01T11:19:40Z | 2026-04-01 04:19 | 2026-04-01T12:24:40Z | 2026-04-01 05:24 | 50 | Y | Starts in a valid night |
| 02-004 | 2 | 3 | 2026-04-02 | 2026-04-02T06:54:40Z | 2026-04-01 23:54 | 2026-04-02T08:09:40Z | 2026-04-02 01:09 | 43 | N | Starts before 00:00 of this night |
| 02-004 | 2 | 5 | 2026-04-04 | 2026-04-04T12:19:40Z | 2026-04-04 05:19 | 2026-04-04T12:59:40Z | 2026-04-04 05:59 | 49 | Y | Starts in a valid night |
| 02-004 | 2 | 8 | 2026-04-07 | 2026-04-07T06:14:40Z | 2026-04-06 23:14 | 2026-04-07T06:49:40Z | 2026-04-06 23:49 | 45 | N | Starts before 00:00 of this night |
| 02-004 | 2 | 10 | 2026-04-09 | 2026-04-09T08:34:40Z | 2026-04-09 01:34 | 2026-04-09T09:04:40Z | 2026-04-09 02:04 | 52 | Y | Starts in a valid night |
| 02-004 | 2 | 10 | 2026-04-09 | 2026-04-09T10:49:40Z | 2026-04-09 03:49 | 2026-04-09T11:39:40Z | 2026-04-09 04:39 | 46 | Y | Starts in a valid night |
| 03-002 | 1 | 3 | 2026-03-06 | 2026-03-06T08:41:07Z | 2026-03-06 01:41 | 2026-03-06T10:46:07Z | 2026-03-06 03:46 | 39 | Y | Starts in a valid night |
| 03-002 | 1 | 5 | 2026-03-08 | 2026-03-08T08:56:07Z | 2026-03-08 01:56 | 2026-03-08T10:21:07Z | 2026-03-08 04:21 | 49 | Y | Starts in a valid night |
| 03-002 | 1 | 6 | 2026-03-09 | 2026-03-09T08:51:07Z | 2026-03-09 02:51 | 2026-03-09T09:46:07Z | 2026-03-09 03:46 | 48 | Y | Starts in a valid night |
| 03-002 | 1 | 9 | 2026-03-12 | 2026-03-12T05:56:07Z | 2026-03-11 23:56 | 2026-03-12T07:21:07Z | 2026-03-12 01:21 | 46 | N | Starts before 00:00 of this night |
| 03-002 | 1 | 10 | 2026-03-13 | 2026-03-13T12:26:07Z | 2026-03-13 05:26 | 2026-03-13T12:56:07Z | 2026-03-13 05:56 | 46 | Y | Starts in a valid night |
| 03-002 | 1 | 11 | 2026-03-14 | 2026-03-14T12:17:47Z | 2026-03-14 05:17 | 2026-03-14T12:57:47Z | 2026-03-14 05:57 | 46 | Y | Starts in a valid night |
| 03-002 | 1 | 12 | 2026-03-15 | 2026-03-15T06:17:47Z | 2026-03-14 23:17 | 2026-03-15T06:52:47Z | 2026-03-14 23:52 | 47 | N | Starts before 00:00 of this night |
| 03-002 | 1 | 14 | 2026-03-17 | 2026-03-17T10:47:47Z | 2026-03-17 04:47 | 2026-03-17T11:52:47Z | 2026-03-17 05:52 | 50 | Y | Starts in a valid night |
| 03-002 | 1 | 14 | 2026-03-17 | 2026-03-18T08:47:47Z | 2026-03-18 02:47 | 2026-03-18T09:37:47Z | 2026-03-18 03:37 | 49 | N | Starts after the last night of the period |
| 03-002 | 2 | 1 | 2026-04-01 | 2026-04-01T10:20:48Z | 2026-04-01 04:20 | 2026-04-01T11:00:48Z | 2026-04-01 05:00 | 49 | Y | Starts in a valid night |
| 03-002 | 2 | 3 | 2026-04-03 | 2026-04-03T08:25:48Z | 2026-04-03 02:25 | 2026-04-03T09:40:48Z | 2026-04-03 03:40 | 39 | Y | Starts in a valid night |
| 03-002 | 2 | 9 | 2026-04-09 | 2026-04-09T10:00:48Z | 2026-04-09 04:00 | 2026-04-09T10:45:48Z | 2026-04-09 04:45 | 48 | Y | Starts in a valid night |
| 03-002 | 2 | 10 | 2026-04-10 | 2026-04-10T06:45:48Z | 2026-04-10 00:45 | 2026-04-10T08:15:48Z | 2026-04-10 02:15 | 46 | Y | Starts in a valid night |
| 03-002 | 2 | 13 | 2026-04-13 | 2026-04-13T05:23:26Z | 2026-04-12 23:23 | 2026-04-13T06:08:26Z | 2026-04-13 00:08 | 43 | N | Starts before 00:00 of this night |
| 03-006 | 1 | 2 | 2026-03-07 | 2026-03-07T08:33:00Z | 2026-03-07 01:33 | 2026-03-07T10:43:00Z | 2026-03-07 03:43 | 43 | Y | Starts in a valid night |
| 03-006 | 1 | 4 | 2026-03-09 | 2026-03-09T08:53:00Z | 2026-03-09 02:53 | 2026-03-09T10:18:00Z | 2026-03-09 04:18 | 51 | Y | Starts in a valid night |
| 03-006 | 1 | 5 | 2026-03-10 | 2026-03-10T07:08:00Z | 2026-03-10 01:08 | 2026-03-10T08:33:00Z | 2026-03-10 02:33 | 45 | Y | Starts in a valid night |
| 03-006 | 1 | 7 | 2026-03-12 | 2026-03-12T09:03:00Z | 2026-03-12 03:03 | 2026-03-12T10:58:00Z | 2026-03-12 04:58 | 48 | Y | Starts in a valid night |
| 03-006 | 1 | 9 | 2026-03-14 | 2026-03-14T06:53:00Z | 2026-03-14 00:53 | 2026-03-14T08:50:00Z | 2026-03-14 02:50 | 48 | Y | Starts in a valid night |
| 03-006 | 1 | 12 | 2026-03-17 | 2026-03-17T08:20:00Z | 2026-03-17 02:20 | 2026-03-17T09:05:00Z | 2026-03-17 03:05 | 50 | Y | Starts in a valid night |
| 03-006 | 1 | 14 | 2026-03-19 | 2026-03-20T05:35:00Z | 2026-03-19 23:35 | 2026-03-20T06:20:00Z | 2026-03-20 00:20 | 49 | N | Starts after the last night of the period |
| 03-006 | 2 | 3 | 2026-04-05 | 2026-04-05T07:50:00Z | 2026-04-05 01:50 | 2026-04-05T09:05:00Z | 2026-04-05 03:05 | 44 | Y | Starts in a valid night |
| 03-006 | 2 | 7 | 2026-04-09 | 2026-04-09T05:50:00Z | 2026-04-08 23:50 | 2026-04-09T06:50:00Z | 2026-04-09 00:50 | 46 | N | Starts before 00:00 of this night |
| 03-006 | 2 | 11 | 2026-04-13 | 2026-04-13T11:05:00Z | 2026-04-13 05:05 | 2026-04-13T11:50:00Z | 2026-04-13 05:50 | 39 | Y | Starts in a valid night |
| 04-003 | 1 | 2 | 2026-03-04 | 2026-03-04T09:37:00Z | 2026-03-04 02:37 | 2026-03-04T10:37:00Z | 2026-03-04 03:37 | 48 | Y | Starts in a valid night |
| 04-003 | 1 | 6 | 2026-03-08 | 2026-03-08T09:52:00Z | 2026-03-08 03:52 | 2026-03-08T12:07:00Z | 2026-03-08 06:07 | 49 | Y | Starts in a valid night |
| 04-003 | 1 | 8 | 2026-03-10 | 2026-03-10T05:22:00Z | 2026-03-09 23:22 | 2026-03-10T05:52:00Z | 2026-03-09 23:52 | 45 | N | Starts before 00:00 of this night |
| 04-003 | 1 | 8 | 2026-03-10 | 2026-03-10T11:22:00Z | 2026-03-10 05:22 | 2026-03-10T12:07:00Z | 2026-03-10 06:07 | 47 | Y | Starts in a valid night |
| 04-003 | 1 | 12 | 2026-03-14 | 2026-03-14T06:07:00Z | 2026-03-14 00:07 | 2026-03-14T07:37:00Z | 2026-03-14 01:37 | 45 | Y | Starts in a valid night |

… (5 more rows in the original file)

**Sheet: Checkpoints**

| Step | What to count | Value | Note |
|---|---|---|---|
| 3 Norvane | Data rows in the file | 28628 |   |
| 3 Norvane | CAL rows dropped | 48 | All from 01-007 |
| 3 Norvane | Rows dropped: exact repeats of the same version | 412 | 01-007, sensor NV5-40722806, after a new phone |
| 3 Norvane | Rows dropped: replaced by a higher version | 39 |   |
| 3 Norvane | Records dropped: highest version is W | 30 | 02-004, 12 March, 02:01 to 04:26 local |
| 3 Norvane | Readings that stand | 28099 |   |
| 4 Ostrel | Data rows in the file | 8598 |   |
| 4 Ostrel | Scans (type 1) dropped | 929 |   |
| 4 Ostrel | Clock changes (type 6) | 3 | See the offsets below |
| 4 Ostrel | Status 7 dropped | 34 |   |
| 4 Ostrel | Readings that stand | 7632 |   |
| 4 Clock | OLR-88-20388 (01-011): offset from first record | UTC-8 | Set at clinic 2 March, before clocks went forward |
| 4 Clock | OLR-88-20388: offset after RecNo 668 | UTC-9 | 8 March. Moved back 1 hour instead of forward, so 2 hours slow |
| 4 Clock | OLR-88-20388: offset after RecNo 1253 | UTC-7 | 13 March. Moved forward 2 hours. Right again, and stays so in period 2 |
| 4 Clock | OLR-88-20388 RecNo 670, reader 03-08-2026 08:26 | 2026-03-08T17:26:00Z | Reader time plus 9 hours |
| 4 Clock | OLR-88-20417 (04-003): offset from first record | UTC-7 | Set at clinic 2 March |
| 4 Clock | OLR-88-20417: offset after RecNo 1044 | UTC-6 | 11 March. Three nights before this were 1 hour slow. Not changed for the Seattle trip in April |
| 4 Clock | OLR-88-20417 RecNo 1045, reader 03-11-2026 19:52 | 2026-03-12T01:52:00Z | Reader time plus 6 hours |
| 4 Clock | OLR-88-20495 (03-006): offset, all records | UTC-6 | Issued 13 March, after clocks went forward |
| 5 One sensor | NV5-40718566 (01-007): readings dropped | 118 | All up to 2026-03-10T12:19:44Z, the last reading of NV5-40718550 |
| 5 One sensor | OL16-0093811 (03-006): readings dropped | 38 | All up to 2026-03-14T07:58:00Z, the last reading of NV5-40719630 |
| 5 One sensor | Readings kept, all participants | 35575 |   |
| 6-7 Nights | Night rows | 168 |   |
| 6-7 Nights | Readings inside the 168 nights | 7995 |   |
| 6-7 Nights | Valid nights | 150 | Of 168 |
| 8 Periods | Period rows | 12 |   |
| 8 Periods | Evaluable periods | 11 | All but 01-011 period 2 |
| 8 Periods | Participants with SSRFL = Y | 5 | All but 01-011 |
| 9 Events | Events found / counted | 64 / 46 | In PERIODS the 2 events of 01-011 period 2 are blank, so L2EVN adds up to 44 |

**Sheet: If\_it\_differs**

| Mistake | Where it shows | Field | Right answer | You would get | Rule |
|---|---|---|---|---|---|
| Night starts at 23:00 (pilot) | 01-011 P2 | NVALID | 9 | 10 | SAP 6.1, D-01 |
| Night length always 360 | 04-003 P1 | NVALID | 10 | 9 | C-01 |
| Night length always 360 | 02-004 P1 | TBR70 | 7.49 | 6.01 | C-01 |
| Night 1 = date of the first bar + 1, even for a bar after midnight | 01-011 P1 | TBR70 | 12.79 | 10.16 | SAP 6.1 |
| Travel ignored | 04-003 P2 | TBR70 | 6.17 | 4.87 | SAP 6.1 |
| Phoenix treated as ordinary Mountain time | 03-002 P1 | TBR70 | 13.33 | 11.37 | DEST\_TZ |
| All Idaho on Pacific time | 04-003 P2 | TBR70 | 6.17 | 4.87 | SITE\_TZ. Same number as "travel ignored": check the TZ column |
| All Idaho on Mountain time | 02-004 P1 | TBR70 | 7.49 | 5.85 | SITE\_TZ |
| Everyone on Pacific time (pilot) | 03-006 P1 | TBR70 | 15.69 | 16.02 | SITE\_TZ |
| Ostrel times taken as local time | 01-011 P1 | TBR70 | 12.79 | 11.65 | Step 4 |
| Ostrel clock changes ignored, first offset kept | 01-011 P1 | TBR70 | 12.79 | 11.15 | Step 4 |
| Ostrel clock changes ignored, first offset kept | 01-011 P2 | MEANGL before blanking | 136 | 138.3 | Step 4 |
| Withdrawn readings kept (pilot) | 02-004 P1 | TBR70 | 7.49 | 10.04 | Step 3 |
| First version used instead of the highest | 02-004 P1 | TBR70 | 7.49 | 10.87 | Step 3 |
| Low and High dropped as "not a number" (pilot) | 03-002 P1 | TBR70 | 13.33 | 11.69 | SAP 6.3 |
| Low and High dropped (pilot) | 03-002 P2 | MEANGL | 159.2 | 155.1 | SAP 6.3 |
| Fingersticks (CAL) counted as readings | 01-007 P1 | TBR70 | 11.24 | 11.17 | SAP 6.2 |
| Ostrel scans counted as readings | 04-003 P1 | TBR70 | 12.12 | 15.57 | SAP 6.2 |
| Ostrel scans counted as readings | 01-011 P2 | NVALID | 9 | 10 | SAP 6.2 |
| Both sensors used at the same time | 01-007 P1 | TBR70 | 11.24 | 14.62 | D-04 |
| Newer sensor wins instead of the older | 01-007 P1 | TBR70 | 11.24 | 15.56 | D-04 |
| Every reading counts the same, not by its minutes | 03-006 P1 | TBR70 | 15.69 | 20.09 | SAP 6.2 |
| All nights used, not only valid ones | 01-007 P2 | TBR70 | 5.45 | 6.86 | SAP 9.1 |
| Mean of the nightly percentages | 04-003 P1 | TBR70 | 12.12 | 12.92 | SAP 9.1 |
| 70 counted as below 70 | 04-003 P1 | TBR70 | 12.12 | 12.99 | SAP 9.1 |
| Not blanked when not evaluable | 01-011 P2 | TBR70 | blank | 6.02 | SAP 6.5 |
| Three readings needed on both sensors (pilot) | 01-011 P1 | L2EVN | 6 | 2 | C-07 |
| Search for events starts at midnight (pilot) | 01-007 P1 | L2EVN | 4 | 5 | SAP 9.4 |
| Search for events starts again at a new sensor | 03-006 P1 | L2EVN | 6 | 7 | C-10 |
| Event ends at 54 instead of 70 | 03-002 P2 | L2EVN | 4 | 5 | SAP 9.4 |

**Sheet: Extra\_cases**

| No. | Case | Made-up input | Expected | Rule |
|---|---|---|---|---|
| X-01 | Autumn clock change, Halden 5 | Site 01, night of 2026-11-01, 59 readings in the night | NSTART\_UTC 2026-11-01T07:00:00Z, NEND\_UTC 2026-11-01T14:00:00Z, NIGHTMIN 420, READMIN 295, COVPCT 70.24, VALIDFL Y. With 58 readings: READMIN 290, COVPCT 69.05, VALIDFL N | C-01 |
| X-02 | Autumn clock change, Link 16 | Site 05. Reader issued 2026-10-20 10:10, no clock record after. Reader shows 11-01-2026 06:26, glucose 60 | Time is 2026-11-01T12:26:00Z, which is 05:26 in Ontario. Inside the night. All readings present: NIGHTMIN 420, READMIN 420, MIN70 15 | Step 4 |
| X-03 | Ontario, OR is on Mountain time | Site 05, night of 2026-06-10 | TZ America/Boise, NSTART\_UTC 2026-06-10T06:00:00Z, NEND\_UTC 2026-06-10T12:00:00Z | SITE\_TZ |
| X-04 | First bar not eaten | BAR\_NO 1 = N. BAR\_NO 2 = Y, 2026-10-21 22:40 | Night 1 NIGHTDT = 2026-10-21. Night 14 = 2026-11-03 | C-02 |
| X-05 | First bar after midnight | BAR\_NO 1 = Y, 2026-10-21 00:55 | Night 1 NIGHTDT = 2026-10-21 | SAP 6.1 |
| X-06 | Coverage just under and over 70% | Halden 5, normal night, 50 readings; then 51 | 50: READMIN 250, COVPCT 69.44, N. 51: READMIN 255, COVPCT 70.83, Y | SAP 6.4 |
| X-07 | Coverage exactly 70% | Halden 5, night of 2026-03-08, 42 readings | READMIN 210, NIGHTMIN 300, COVPCT 70.00, VALIDFL Y | SAP 6.4, C-01 |
| X-08 | Over the range | Halden 5 High; Link 16 status 4 | 401; 501 | SAP 6.3 |
| X-09 | No reading | Link 16 status 7, rest of the night complete | READMIN 345 | SAP 6.2 |
| X-10 | One low reading on Link 16 | 02:11 = 50 (or status 3), next reading 100 | 1 event | C-07 |
| X-11 | Gap before 15 minutes are reached | Halden 5: 02:00 = 50, 02:05 = 50, 02:10 missing, 02:15 = 50, 02:20 = 100 | No event. MIN54 is 15 | C-08 |
| X-12 | Gap inside an event | Halden 5: 02:00, 02:05, 02:10 = 50, nothing until 02:55, then 50, 50, 50, then 100 | 1 event | C-09 |
| X-13 | Low starts before midnight | Halden 5: 23:55, 00:00, 00:05 = 50, then 100 | No event in this night. MIN54 is 10 | SAP 9.4 |
| X-14 | Low starts just before 06:00 | Halden 5: 05:50, 05:55, 06:00 = 50, then 100 | 1 event, in this night. MIN54 is 10 | SAP 9.4 |
| X-15 | Withdrawn, then reissued | Versions 1 A = 60, 2 W = 60, 3 A = 65 | One reading, 65 | Step 3 |
| X-16 | Same Link 16 records in two downloads | Second file repeats RecNo 1 to 900 and adds 901 to 1800 | 1800 records. No doubles | Step 4 |
| X-17 | Rounding | MIN70 = 5, READMIN = 4000 | TBR70 = 0.13 (0.125 rounded half up). Python's round() gives 0.12 | SAP 6.6 |
| X-18 | Period still running | Night 14 is after the cut time, or the end visit date is empty | PERIODS row is there. PERSTAT OPEN. NVALID, EVALFL, sums and endpoints NULL. SSRFL N | C-03 |
| X-19 | Link 16 period, not downloaded yet | Nights are past, no rows from that sensor in any download | NSTAT WAITING, READMIN NULL (not 0). PERSTAT OPEN | C-03 |
| X-20 | Stopped early, end visit recorded | Halden 5. 11 full nights, then the sensor came off. End visit date filled. Cut is after Night 14 | Nights 12 to 14: NSTAT DONE, READMIN 0, VALIDFL N. PERSTAT COMPLETE, NVALID 11, EVALFL Y | C-04 |
| X-21 | Unknown travel destination | DESTINATION = "Calgary, AB", not in DEST\_TZ | TZ NULL, NSTAT WAITING, PERSTAT OPEN, one line in CHECKS | Step 6 |

**Sheet: Period\_check**

| SUBJID | PERIOD | NVALID | READMIN | MIN70 | MIN54 | GLSUM | Events | TBR70 | TBR54 | MEANGL | L2RATE | Agrees with Expected\_PERIODS? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01-007 | 1 | 14 | 4980 | 560 | 165 | 653065 | 4 | 11.24 | 3.31 | 131.1 | 0.286 | Yes |
| 01-007 | 2 | 13 | 4680 | 255 | 80 | 642160 | 2 | 5.45 | 1.71 | 137.2 | 0.154 | Yes |
| 01-011 | 1 | 13 | 4575 | 585 | 255 | 573855 | 6 | 12.79 | 5.57 | 125.4 | 0.462 | Yes |
| 01-011 | 2 | 9 | 3240 | 195 | 90 | 440760 | 2 | 6.02 | 2.78 | 136 | 0.222 | Yes |
| 02-004 | 1 | 13 | 4470 | 335 | 185 | 586125 | 3 | 7.49 | 4.14 | 131.1 | 0.231 | Yes |
| 02-004 | 2 | 13 | 4680 | 410 | 185 | 659180 | 4 | 8.76 | 3.95 | 140.9 | 0.308 | Yes |
| 03-002 | 1 | 13 | 4575 | 610 | 370 | 648445 | 6 | 13.33 | 8.09 | 141.7 | 0.462 | Yes |
| 03-002 | 2 | 13 | 4590 | 390 | 185 | 730570 | 4 | 8.5 | 4.03 | 159.2 | 0.308 | Yes |
| 03-006 | 1 | 13 | 4620 | 725 | 420 | 582615 | 6 | 15.69 | 9.09 | 126.1 | 0.462 | Yes |
| 03-006 | 2 | 13 | 4605 | 270 | 135 | 635085 | 2 | 5.86 | 2.93 | 137.9 | 0.154 | Yes |
| 04-003 | 1 | 10 | 3465 | 420 | 180 | 439470 | 4 | 12.12 | 5.19 | 126.8 | 0.4 | Yes |
| 04-003 | 2 | 13 | 4620 | 285 | 120 | 642300 | 3 | 6.17 | 2.6 | 139 | 0.231 | Yes |
| Results are shown here for 01-011 period 2 so the sums can be seen. In PERIODS its endpoints must be blank, because it has 9 valid nights and is not evaluable. |   |   |   |   |   |   |   |   |   |   |   |   |

## RMF-204\_Sensor\_Job\_Spec.docx

[Open the file](output/RMF-204_Sensor_Job_Spec.docx) · Word document, 51 KB

Version 1.0, 21 April 2026. Written for Minh Graham, who builds it. Covers the whole trial, through the last participant in February 2027.

| **Role**                                     | **Name**                   | **Sign-off and date** |
|----------------------------------------------|----------------------------|-----------------------|
| Prepared by                                  |                            |                       |
| Sponsor approval                             | Lorraine Cook              |                       |
| Statistics: confirms the rules in section 10 | William Larson, back 4 May |                       |

#### 1 What the job does

Each night the job reads the sensor readings of everyone in the trial and makes two tables:

- **NIGHTS**: one row per participant, period and night. Always 14 rows per period.

- **PERIODS**: one row per participant and period, with the endpoints the trial is judged on.

Build exactly what is written here. If something is missing or looks wrong, ask Data Management before you pick an answer. The workbook RMF-204_Sensor_Job_Field_Sources_and_Expected_Answers.xlsx goes with this document. It has the source of every field and the answers to test against.

##### The trial in short

Adults with type 1 diabetes eat a bar at bedtime to prevent low glucose overnight. Each person does two periods of 14 evenings, one with the test bar and one with a matching control bar, with at least 12 days between. They wear a glucose sensor in both periods. The question is whether they spend less of the night below 70 mg/dL with the test bar. Up to 60 people at five clinics take part.

| **Word**         | **Meaning**                                                                                                                                |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| SAP              | Statistical analysis plan. It fixes how every number is worked out. If the protocol differs on a calculation, the SAP wins.                |
| EDC              | The trial database the clinics type into. We get an Excel extract.                                                                         |
| Halden 5         | Norvane sensor. One reading every 5 minutes, sent by phone. Times are UTC.                                                                 |
| Link 16          | Ostrel sensor. One reading every 15 minutes, stored in a hand-held reader. Times are whatever the reader's clock said.                     |
| Night            | 00:00 up to, not including, 06:00, local time where the person slept. Named by the date of that 06:00.                                     |
| Valid night      | Readings cover at least 70% of the night.                                                                                                  |
| Evaluable period | At least 10 of the 14 nights are valid.                                                                                                    |
| TBR70            | Percent of overnight time below 70 mg/dL. The primary endpoint.                                                                            |
| Level 2 event    | Below 54 mg/dL for 15 minutes or more.                                                                                                     |
| Blinded          | Nobody at Rimrock may know which bar a person had in which period until the database is locked.                                            |
| Freeze           | The copy of the data fixed at noon Pacific on Thursday 14 May 2026. William Larson uses it to check the sample size. It must never change. |

#### 2 Rules with no exceptions

- **No treatment information.** No field, file, table name or comment may say or hint which bar someone was on. Do not ask for the randomization file, and if anyone sends it, do not open it. Tell Lorraine Cook at once (protocol 5.2).

- **No names.** The Norvane column SourceDevice holds phone names, and these contain people's names. Drop it while reading the file. Do not store, log or print it (protocol 10.2). Load only the columns in section 3.

- **Company systems only.** Trial files stay on the company server: no laptops, no personal cloud, no email. Until you have access there, build with made-up rows.

- **Not for care.** Nothing from this job goes to clinics or participants as a warning (protocol 8.3).

- **Never edit a reading by hand**, however odd it looks (D-03).

#### 3 What goes in

[TABLE]

Empty your working tables and load everything again on every run. Never add only the new rows. A full load and calculation of the 6 participants in PostgreSQL took about 2 seconds.

##### Small tables you keep by hand

Data Management tells you what to add. The job must not guess.

| **Table** | **Key**                         | **Value**                                                                      |
|-----------|---------------------------------|--------------------------------------------------------------------------------|
| SITE_TZ   | 01 South Hill, Spokane, WA      | America/Los_Angeles Pacific                                                    |
| SITE_TZ   | 02 Lakeshore, Coeur d'Alene, ID | America/Los_Angeles Pacific. North Idaho is not on Boise time                  |
| SITE_TZ   | 03 Clark Fork, Missoula, MT     | America/Denver Mountain                                                        |
| SITE_TZ   | 04 Treasure Valley, Boise, ID   | America/Boise Mountain                                                         |
| SITE_TZ   | 05 Snake River, Ontario, OR     | America/Boise Mountain. This corner of Oregon is on Boise time. Opens 18 May   |
| DEST_TZ   | Seattle, WA                     | America/Los_Angeles Pacific                                                    |
| DEST_TZ   | Phoenix, AZ                     | America/Phoenix Mountain standard all year. Arizona does not change its clocks |
| NO_DATA   | Sensor serial                   | Sensors that never gave a reading. Empty today.                                |

Do not work out the time zone from the state. Idaho has two, and Ontario is in Oregon but on Boise time.

| **Sensor**       | **Minutes per reading (IVL)** | **Below range**   | **Above range**    |
|------------------|-------------------------------|-------------------|--------------------|
| Norvane Halden 5 | 5                             | Low = 39          | High = 401         |
| Ostrel Link 16   | 15                            | StatusCode 3 = 39 | StatusCode 4 = 501 |

Keep these and the other limits (00:00, 06:00, 14 nights, 70%, 10 nights, 70 and 54 mg/dL, 15 minutes, 1.5 intervals) in one settings file, so a change to a rule in section 10 is a change in one place.

#### 4 The steps

##### Step 1 Check the files

Run the checks in section 6 before anything else. If one says STOP, leave yesterday's tables as they are.

##### Step 2 Load

Load the columns in section 3 as text, then convert. Glucose becomes a whole number called GL. Keep all sums as whole minutes, so nothing is lost to rounding.

##### Step 3 Norvane readings

1.  Ignore rows with UploadedUTC after the cut time (section 5).

2.  Keep RecordType EGV. Drop CAL: those are fingersticks.

3.  A record is SensorSerial + SystemTimeUTC. Keep the row with the highest RecordVersion. If that version is there more than once, keep the latest UploadedUTC.

4.  **Then** drop the record if the row you kept has Status W. Do not fall back to the earlier version.

5.  Low = 39, High = 401. They count as time like any other reading.

6.  RTIME_UTC = SystemTimeUTC. IVL = 5.

##### Step 4 Ostrel readings and the reader's clock

The reader's clock is set by hand and does not follow summer time or travel. Turn its times into UTC first. Local time comes later, in step 6.

1.  Put all Ostrel files together. A record is ReaderSerial + RecNo. Keep each once.

2.  Take one reader and one participant at a time, in order of **RecNo**, never in order of time.

3.  Start with the clinic's UTC offset (from SITE_TZ) at the START_DTM of the first sensor in DEVICE_LOG with that READER_SERIAL. The clinic sets the clock that day (protocol 7.2).

4.  At each type 6 record, add NewTime minus OldTime to the offset. The new offset holds for all later records, including the next period.

5.  RTIME_UTC = ReaderTime minus the offset. Do this by subtraction. A time zone library goes wrong in the hour when clocks change.

6.  Keep RecType 0. Drop type 1 (scans: extra looks, not automatic readings). Drop StatusCode 7.

7.  StatusCode 3 = 39, 4 = 501. IVL = 15.

8.  The file has no sensor serial. Give each reading the Link 16 sensor of that reader with the latest START_DTM (clinic time zone) not after RTIME_UTC.

Real example, reader OLR-88-20388 of participant 01-011 in Spokane. The participant moved the clock the wrong way when summer time began.

| **Records**                | **What happened**                           | **Offset** | **True local offset**                   |
|----------------------------|---------------------------------------------|------------|-----------------------------------------|
| From RecNo 42, 2 March     | Set at the clinic, winter time              | UTC-8      | UTC-8, then UTC-7 from 02:00 on 8 March |
| After RecNo 668, 8 March   | Clock moved 09:12 to 08:12, so minus 1 hour | UTC-9      | UTC-7. Reader is 2 hours slow           |
| After RecNo 1253, 13 March | Clock moved 16:05 to 18:05, so plus 2 hours | UTC-7      | UTC-7. Right again                      |

##### Step 5 One sensor at a time

People sometimes wear two sensors for a few hours. The older one counts until its last reading, then the newer one (D-04, D-05). Do not average, and do not use the newer one to fill holes in the older one.

1.  Order each participant's sensors by START_DTM in DEVICE_LOG. If two are equal, the one with the earlier first reading comes first.

2.  For each sensor, find its last reading that is left after steps 3 and 4.

3.  Drop a reading if any sensor of the same participant that started earlier has its last reading at or after that time.

4.  What is left are the **kept readings**. A kept reading belongs to the period its sensor has in DEVICE_LOG. Do not use END_DTM: it is rounded by hand.

##### Step 6 The 14 nights

1.  Find the lowest BAR_NO in the period with BAR_EATEN = Y. Its night is the date of BAR_DTM, plus one day if the hour is 12 or later. A bar at 22:31 on 2 March and a bar at 00:25 on 3 March both give the night of 3 March.

2.  Night 1 = that night minus (BAR_NO - 1) days. Nights 2 to 14 are the next 13 dates. A missed bar changes nothing (D-06).

3.  Bed date = NIGHTDT - 1. If a TRAVEL row covers the bed date, first and last date included, use DEST_TZ. Otherwise use SITE_TZ.

4.  Work out 00:00 and 06:00 of NIGHTDT in that time zone and convert both to UTC. Compare readings with those two UTC times only.

| **Night**                                 | **Time zone** | **Starts (UTC)** | **Ends (UTC)**   | **NIGHTMIN** |
|-------------------------------------------|---------------|------------------|------------------|--------------|
| 3 March 2026, Spokane                     | Los_Angeles   | 2026-03-03 08:00 | 2026-03-03 14:00 | 360          |
| 8 March 2026, Spokane. Clocks go forward  | Los_Angeles   | 2026-03-08 08:00 | 2026-03-08 13:00 | **300**      |
| 14 March 2026, Missoula person in Phoenix | Phoenix       | 2026-03-14 07:00 | 2026-03-14 13:00 | 360          |
| 1 November 2026, Spokane. Clocks go back  | Los_Angeles   | 2026-11-01 07:00 | 2026-11-01 14:00 | **420**      |

##### Step 7 Add up each night

A reading is in the night if NSTART_UTC \<= RTIME_UTC \< NEND_UTC, and then it counts with its full IVL. Add up READMIN, MIN70 (GL \< 70), MIN54 (GL \< 54) and GLSUM (GL x IVL). Exactly 70 is not below 70. The night is valid if 10 x READMIN \>= 7 x NIGHTMIN.

##### Step 8 Period results

Add up the minutes of the **valid nights**, then divide once: TBR70 = 100 x MIN70 / READMIN. It is not the average of the nightly percentages. TBR54 and MEANGL work the same way. If NVALID is under 10, all endpoints are blank.

Round once, at the end, half up: 0.125 becomes 0.13. PostgreSQL round() on NUMERIC does this. Python's round() does not.

##### Step 9 Level 2 events (June)

Go through the kept readings of one period in time order, over all hours, not night by night. Use readings from 12 hours before NSTART_UTC of Night 1 to 6 hours after NEND_UTC of Night 14. An event that begins at 23:50 must be seen as beginning at 23:50.

- **Not in an event.** Add up IVL over readings below 54 in a row. At 15 minutes an event exists. That is 3 readings on Halden 5 and 1 on Link 16. EVSTART_UTC is the time of the first of them. A reading of 54 or more sets the count to 0.

- **In an event.** Add up IVL over readings of 70 or more in a row. At 15 minutes the event is over. A reading under 70 sets this count to 0. New readings below 54 before that belong to the same event.

- **Gaps.** If the next reading comes more than 1.5 x IVL of the earlier reading later, set the running count to 0. An event under way stays under way.

- **Change of sensor.** Carry on as if it were one sensor, using each reading's own IVL.

- The event belongs to the night that holds EVSTART_UTC. If that is before 00:00 it belongs to no night, even if it lasts past midnight. Events in nights that are not valid are not counted.

##### Step 10 Write

Replace NIGHTS and PERIODS in one database transaction, so nobody sees half a run. Then write the log and the history (section 6).

#### 5 What comes out

The exact rule for each field is in the workbook, sheet Field_sources. "Blank" is NULL, never 0. A 0 means zero was measured. Fields marked June stay blank until step 9 is built.

##### NIGHTS: key SUBJID, PERIOD, NIGHT

| **Field**      | **Type**      | **What it is**                                                                | **Blank when**                                           |
|----------------|---------------|-------------------------------------------------------------------------------|----------------------------------------------------------|
| **SUBJID**     | text(6)       | Participant number, like 03-002                                               | Never                                                    |
| **SITEID**     | text(2)       | Clinic number                                                                 | Never                                                    |
| **PERIOD**     | integer       | 1 or 2                                                                        | Never                                                    |
| **NIGHT**      | integer       | 1 to 14 within the period                                                     | Never                                                    |
| **NIGHTDT**    | date          | The calendar date on which 06:00 of this night falls                          | Never                                                    |
| **TZ**         | text          | Time zone where the participant slept, as an IANA name                        | Destination is not in DEST_TZ                            |
| **NSTART_UTC** | timestamptz   | Start of the night in UTC                                                     | TZ is blank                                              |
| **NEND_UTC**   | timestamptz   | End of the night in UTC. Not part of the night                                | TZ is blank                                              |
| **NIGHTMIN**   | integer       | Real length of the night in minutes                                           | TZ is blank                                              |
| **NSTAT**      | text(7)       | DONE or WAITING                                                               | Never                                                    |
| **SENSORS**    | text          | Serials whose readings are used in this night, in order of use, joined with ; | No reading, or WAITING                                   |
| **READMIN**    | integer       | Minutes with a reading                                                        | WAITING                                                  |
| **COVPCT**     | numeric, 2 dp | Percent of the night with a reading                                           | WAITING                                                  |
| **VALIDFL**    | text(1)       | Y or N: valid night                                                           | WAITING                                                  |
| **MIN70**      | integer       | Minutes below 70 mg/dL                                                        | WAITING                                                  |
| **MIN54**      | integer       | Minutes below 54 mg/dL                                                        | WAITING                                                  |
| **GLSUM**      | bigint        | Glucose times minutes. Needed for the mean                                    | WAITING                                                  |
| **TBR70_N**    | numeric, 2 dp | Percent of this night below 70. For looking at only                           | VALIDFL is N, or WAITING                                 |
| **TBR54_N**    | numeric, 2 dp | Percent of this night below 54. For looking at only                           | VALIDFL is N, or WAITING                                 |
| **MEANGL_N**   | numeric, 1 dp | Mean glucose of this night, mg/dL                                             | VALIDFL is N, or WAITING                                 |
| **L2EV_N**     | integer       | Level 2 events that start in this night. **June**                             | VALIDFL is N, or WAITING. All rows until step 9 is built |
| **RUN_ID**     | text          | The run that wrote the row                                                    | Never                                                    |

##### PERIODS: key SUBJID, PERIOD

| **Field**   | **Type**      | **What it is**                                               | **Blank when**                                       |
|-------------|---------------|--------------------------------------------------------------|------------------------------------------------------|
| **SUBJID**  | text(6)       | Participant number                                           | Never                                                |
| **SITEID**  | text(2)       | Clinic number                                                | Never                                                |
| **PERIOD**  | integer       | 1 or 2. This is the order in time. It does not say which bar | Never                                                |
| **N1DT**    | date          | Date of Night 1                                              | Never                                                |
| **N14DT**   | date          | Date of Night 14                                             | Never                                                |
| **PERSTAT** | text(8)       | COMPLETE or OPEN                                             | Never                                                |
| **NVALID**  | integer       | Number of valid nights                                       | OPEN                                                 |
| **EVALFL**  | text(1)       | Y or N: evaluable period                                     | OPEN                                                 |
| **READMIN** | integer       | Minutes with a reading in valid nights                       | OPEN                                                 |
| **MIN70**   | integer       | Minutes below 70 in valid nights                             | OPEN                                                 |
| **MIN54**   | integer       | Minutes below 54 in valid nights                             | OPEN                                                 |
| **GLSUM**   | bigint        | Glucose times minutes in valid nights                        | OPEN                                                 |
| **TBR70**   | numeric, 2 dp | PRIMARY ENDPOINT. Percent of overnight time below 70         | OPEN, or EVALFL is N                                 |
| **TBR54**   | numeric, 2 dp | Percent of overnight time below 54                           | OPEN, or EVALFL is N                                 |
| **MEANGL**  | numeric, 1 dp | Mean overnight glucose, mg/dL, weighted by time              | OPEN, or EVALFL is N                                 |
| **L2EVN**   | integer       | Number of level 2 overnight events. **June**                 | OPEN, or EVALFL is N. All rows until step 9 is built |
| **L2RATE**  | numeric, 3 dp | Level 2 events per valid night. **June**                     | As L2EVN                                             |
| **SSRFL**   | text(1)       | Y or N: participant counts for the 14 May sample size check  | Never                                                |
| **RUN_ID**  | text          | The run that wrote the row                                   | Never                                                |

##### Rows and people who are not finished

- A participant and period has rows as soon as one bar is logged as eaten: 14 in NIGHTS and 1 in PERIODS. No bar yet, no rows.

- **PERSTAT is COMPLETE** when all four hold: the end visit date (V3_P1_END or V5_P2_END) is filled and not after the cut date; Night 14 is over at the cut time; the time zone is known for all 14 nights; and every sensor in DEVICE_LOG for the period has data, or is in NO_DATA. Otherwise it is **OPEN**, and NVALID, EVALFL, the sums and all endpoints are blank.

- **NSTAT is DONE** for every night of a COMPLETE period. In an OPEN period a night is DONE once every sensor that started before its end has data and there is a kept reading from that period at or after its end. Otherwise it is **WAITING**. Link 16 nights wait until the reader is downloaded at V3 or V5.

- **SSRFL is Y** when both periods of the participant are COMPLETE and evaluable.

The cut time is given when the job starts. On a normal night it is now. Ignore Norvane rows with UploadedUTC after the cut.

#### 6 Running it safely

STOP means: change no tables, write the reason in the log, end. CHECK means: carry on, and write a line in a table called CHECKS with the participant, sensor and reason. Data Management works through that list.

| **What to test**                                                                                                                                                                                | **If it fails**                                               |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|
| Columns and their order match the two file guides and the EDC list above. Every row has all columns                                                                                             | STOP                                                          |
| Codes are known: RecordType EGV or CAL; Status A or W; GlucoseValue a whole number, Low or High; RecType 0, 1 or 6; StatusCode 0, 3, 4 or 7 (blank on type 6)                                   | STOP                                                          |
| All times can be read. Every type 6 record has OldTime and NewTime                                                                                                                              | STOP                                                          |
| The Norvane file has at least as many rows as the last one used                                                                                                                                 | STOP                                                          |
| The same Ostrel record in two files is identical                                                                                                                                                | STOP                                                          |
| Every site in SITES is in SITE_TZ                                                                                                                                                               | STOP                                                          |
| Every SubjectRef is in SUBJECTS, and each serial belongs to the same participant in DEVICE_LOG                                                                                                  | CHECK. Leave those rows out                                   |
| Every Norvane serial is in DEVICE_LOG                                                                                                                                                           | CHECK. Leave those rows out                                   |
| First reading of a sensor is from 15 minutes before to 90 minutes after its START_DTM (clinic time zone). Link 16 starts about an hour late. This is the best test that a reader clock is right | CHECK                                                         |
| Night 1 is the day after V2_P1_START or V4_P2_START                                                                                                                                             | CHECK                                                         |
| A reader clock change is a whole number of hours                                                                                                                                                | CHECK. Use the exact change                                   |
| Every TRAVEL destination is in DEST_TZ, both dates are filled, and rows do not overlap                                                                                                          | CHECK. TZ is blank for those nights                           |
| End visit is more than 7 days ago and the period is still OPEN                                                                                                                                  | CHECK                                                         |
| No new Norvane file since the last run                                                                                                                                                          | Log it and end. Nothing is lost: the next file has everything |

- **RUNLOG**: one row per run with RUN_ID, start and end time, cut time, program version, file names with SHA-256 checksum and row count, rows left after each step, and result.

- **History**: add each run's NIGHTS and PERIODS rows, with RUN_ID, to NIGHTS_HIST and PERIODS_HIST. Never change those rows. NIGHTS and PERIODS themselves hold only the latest run.

- **Input files**: keep every file as received in a read-only folder on the company server that only the job and Data Management can open. They still contain the phone names.

##### The freeze, Thursday 14 May 2026, 12:00 Pacific

1.  Use the Norvane file of 14 May (it arrives about 01:30), and all Ostrel downloads and the EDC extract received before 12:00.

2.  CHECKS must be empty, or each line signed off by Data Management.

3.  Run with the cut time 2026-05-14T12:00:00-07:00.

4.  Copy the input files, the settings and small tables, the program version, RUNLOG, NIGHTS and PERIODS to a folder and a database schema called freeze_20260514. Make both read-only. The job must refuse to write there a second time.

5.  Run again from the frozen files and compare. Every value must be equal.

6.  Give William one file from it: SUBJID, PERIOD, NVALID, EVALFL and TBR70, for rows with SSRFL = Y. The SAP allows no other endpoint to be looked at (SAP 10).

The job carries on afterwards with new data in the normal tables. The frozen copy stays as it is (D-07).

#### 7 When it is right

- Run on the three files of 20 April 2026 with cut time 2026-04-20T12:00:00-07:00. All 168 rows of NIGHTS and 12 rows of PERIODS must equal the workbook in every field, with no tolerance. Leave out RUN_ID, and until June the three event fields.

- Run it twice. The second run must give the same tables, with no extra rows.

- The made-up cases in sheet Extra_cases must pass. The 6 finished people show nothing about autumn, Ontario or a missed first bar.

- If a number is off, look it up in sheet If_it_differs, then compare sheet Checkpoints step by step.

What normal looks like: most nights have 360 minutes of readings. Here 150 of 168 nights are valid, 11 of 12 periods are evaluable, and TBR70 runs from 5.45 to 15.69.

##### Do not reuse the pilot script

rmf201_nightly.py breaks the rules above in ways that do not show as errors. It starts the night at 23:00, puts everyone on Pacific time, drops Low and High, keeps withdrawn and replaced readings, needs three readings for an event on any sensor, starts looking for events at the start of each night, cannot read Ostrel files, and adds to its output on every run. On these files it gives 12.90 for 01-007 period 1. The right answer is 11.24.

#### 8 What the job does not do

| **Asked for**                                        | **Answer**                                                                                                                                                                                                                                                                                                                                      |
|------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Show which bar each person was on (Patrick Crabtree) | **No, not before database lock.** Patrick, Minh and every Rimrock employee and contractor are blinded (protocol 5.2). The list is held by the unblinded statistician at Columbia Basin Biometrics, who adds the treatment codes after lock (SAP 9.2). One look would damage the trial and cannot be undone.                                     |
| Flag level 3 lows (Patrick Crabtree)                 | **No. A sensor cannot show level 3.** Level 3 means the person needed help from someone else. It is not a glucose value. Clinics record it on the HYPO form in the EDC (protocol 8.2), which is not in our extract. Very low readings are already in MIN54, TBR54 and, from June, the level 2 count. Do not make a "level 3" from a low number. |
| Email a clinic when someone is below 54              | **No.** Sensor data held by Rimrock is not used to direct care (protocol 8.3).                                                                                                                                                                                                                                                                  |
| Bars eaten                                           | Not here. William summarizes them separately (D-06).                                                                                                                                                                                                                                                                                            |
| mmol/L, dashboard                                    | Not in this specification.                                                                                                                                                                                                                                                                                                                      |

#### 9 What is due when

| **By**                         | **What**                                                                      |
|--------------------------------|-------------------------------------------------------------------------------|
| Wednesday 13 May 2026          | Steps 1 to 8 and 10, and section 6. All answers match except the event fields |
| Thursday 14 May, 12:00 Pacific | The freeze                                                                    |
| June 2026, from Monday 1 June  | Step 9 and the event fields, tested against the same workbook                 |

#### 10 Rules for William Larson to confirm

The SAP or decision log leaves these open, so a rule was picked. **Build them as written.** William is back on Monday 4 May. C-01 to C-06 affect the freeze and need his yes by Friday 8 May. C-05 settles a detail of a decision by Glenda Holmes, so she should see it too. "Effect on the 6" is what the rule does to the 6 finished participants.

| **No.**  | **SAP or log** | **What is open**                                               | **Rule used**                                                                                                                                                                                | **Effect on the 6**                                                                                                                                                                               | **Needed** |
|----------|----------------|----------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| **C-01** | 6.4            | What is the "length" of a night when the clocks change?        | The real length: 300 minutes on 8 March 2026, 420 on 1 November 2026.                                                                                                                        | Matters now. With a flat 360, two 8 March nights turn invalid: 02-004 period 1 goes from 7.49 to 6.01, and 04-003 period 1 drops to 9 valid nights and leaves the sample size check.              | 14 May     |
| **C-02** | 6.1            | Which night is Night 1 if bar 1 was not eaten?                 | The night bar 1 was planned for: the night of the first bar eaten, minus (its number - 1). A missed bar does not move or lengthen the period (protocol 6.2, D-06).                           | None. All 12 first bars were eaten.                                                                                                                                                               | 14 May     |
| **C-03** | 10, 6.5        | When is a period complete, and what shows before that?         | Complete = end visit (V3 or V5) recorded, Night 14 over, and data in for every sensor logged. Until then NVALID, EVALFL and all endpoints are blank, so nobody reads a half-finished period. | None. All 12 are complete.                                                                                                                                                                        | 14 May     |
| **C-04** | 10             | Does someone who stopped early count in the sample size check? | Yes, if both periods have 10 valid nights and C-03 is met. Nights after they stopped count as not valid.                                                                                     | None. Nobody stopped early.                                                                                                                                                                       | 14 May     |
| **C-05** | D-04           | "Started first, up to its last reading": by what?              | Start = START_DTM in the device log. Last reading = last one that still stands, so a withdrawn reading does not count.                                                                       | None on either night with two sensors.                                                                                                                                                            | 14 May     |
| **C-06** | 6.1            | A Link 16 clock was wrong for some nights. Keep them?          | Yes. Times are put right from the reader's own clock records. Nothing is thrown out for a wrong clock.                                                                                       | Matters now. 01-011 and 04-003 in period 1. Ignoring the records gives 11.15 instead of 12.79 for 01-011.                                                                                         | 14 May     |
| **C-07** | 9.4, 6.2       | What is "15 consecutive minutes" in readings?                  | Add up the intervals: 3 readings on Halden 5, 1 on Link 16. Same for the 15 minutes at 70 or higher that end an event. So one Link 16 reading can start or end an event.                     | Matters for events. If both sensors needed 3 readings, 01-011 period 1 would have 2 events, not 6, and 3 other periods would lose events. If Link 16 needed 2 lows to start, nothing changes yet. | June       |
| **C-08** | 9.4            | What breaks "consecutive"?                                     | The next reading coming more than 1.5 intervals later (7.5 minutes on Halden 5, 22.5 on Link 16). The 15-minute count then starts again.                                                     | None. Same counts if gaps are ignored.                                                                                                                                                            | June       |
| **C-09** | 9.4            | Does missing data end an event that is under way?              | No. Only 15 minutes at 70 or higher ends it. Each period starts fresh.                                                                                                                       | None.                                                                                                                                                                                             | June       |
| **C-10** | 9.4, D-05      | An event runs over a change of sensor. One or two?             | One. The kept readings are treated as one line of readings.                                                                                                                                  | Matters for events. 03-006 period 1, night 9: 6 events in the period, not 7.                                                                                                                      | June       |
| **C-11** | 6.4            | What do we show for a night that is not valid?                 | The row and its minutes stay. The percentages, mean and event count of that night are blank.                                                                                                 | None on endpoints.                                                                                                                                                                                | June       |

One thing for William to think about with C-07: a single Link 16 reading can make an event, where Halden 5 needs three in a row. Event counts may differ between sensors for that reason alone.
