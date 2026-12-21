# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2025\_console\_workload\_assessment.pdf

[Open the file](inputs/2025_console_workload_assessment.pdf) · PDF, 3 KB

```
2025 Console Workload Assessment, Desks 1-5
CRM-WLA-2025  |  22 August 2025  |  Prepared by W. Li, SCADA Analysis  |  Reviewed by K. Turner
1. Result
All five desks met the workload tests in CRM-PLN-006 Rev 3. No change to the desk assignments was
recommended. The tests at Rev 3 applied to the two shifts together.
2. Method
Alarms from 2 June to 27 July 2025 were grouped into upsets and combined with the operations log. For
each segment and each task type we took the average number of arrivals in each hour of the day. The
model then draws arrivals at random at those average rates (a Poisson process for each segment), gives
every task its standard time and runs one controller per desk. Each desk was run for 365 simulated days
after a one-day warm-up.
Standard times were the 2023 values: P1 upset 9.0 min, P2 upset 5.5, P3 upset 2.5, batch change 7.5,
pump change 4.5, call 3.0. They were timed on day shift.
3. Results
Desk
Segments
Average busy
Test A, hours over 42 min
Test B, P1 started in 3 min
1
OC-01, OC-02, OC-03
31%
0.9%
98.4%
2
OC-04, OC-05, OC-06
30%
0.8%
98.1%
3
OC-07, OC-08, OC-09
27%
0.4%
98.8%
4
OC-10, OC-11, OC-12
27%
0.3%
98.6%
5
OC-13, OC-14, OC-15
29%
0.5%
98.3%
4. Check against the floor
Shift supervisors reviewed the averages and found them in line with experience. Six shifts were watched in
July, all of them days; average busy was within two points of the model on five of them.
5. Notes for next time
The standard times are due to be refreshed in 2026. The next assessment is due by the end of October
2026, or before any change in desk assignments. The model ran in a licensed package that we are giving
up at year end, so it will have to be rebuilt.
```

## CRM\_Plan\_Section6\_Workload\_Rev4.docx

[Open the file](inputs/CRM_Plan_Section6_Workload_Rev4.docx) · Word document, 40 KB

#### Control Room Management Plan

##### Section 6. Controller workload

###### 6.1 Purpose

This section carries out the workload-monitoring part of the federal control room management rule for our hazardous liquid pipelines. It applies to every console desk in the San Antonio control center and is worked through at least once each calendar year, and before any change to which segments a desk controls.

###### 6.2 Terms

> **Desk.** One console, staffed by one controller at a time, around the clock.
>
> **Shift.** Day is 06:00 to 18:00 and night is 18:00 to 06:00, San Antonio time.
>
> **Upset.** A run of alarms on one segment. It ends when that segment has been quiet for five minutes. An upset takes the priority of the highest-priority alarm in it, and its clock starts at its first alarm. The controller works the upset as one task.
>
> **Busy.** The controller is working a task: an upset, a batch change (BATCH), a pump change (PUMP), a call (CALL), a round or a handover. Shift notes (NOTE) are written between tasks and are not counted.
>
> **Started.** The controller has begun working the upset. Acknowledging the alarm silences it and is not a start.

###### 6.3 How a desk works

- One controller does one thing at a time.

- A P1 upset interrupts whatever is in hand, unless that is another P1 upset, in which case it waits its turn. The interrupted task is picked up where it was left.

- After P1 upsets come P2 upsets, then batch changes, pump changes and calls in the order they arise, then P3 upsets, then rounds. Nothing is dropped; work that cannot be done in one hour is done in the next.

- Two segments in upset at the same time are two upsets, each worked in full, even if one cause lies behind both. They have separate line-ups, separate field contacts and separate log entries.

- Rounds: the controller reviews each segment on the desk once an hour, on the hour. A round takes 2 minutes per segment.

- Handover takes 15 minutes, starting at 05:45 and 17:45, and is charged to the outgoing controller.

- Meal and rest breaks are covered by a qualified shift supervisor and do not enter the calculation.

- Alarms raised while a segment is in maintenance mode go to the technician, not to the controller.

###### 6.4 Workload tests

Both tests are applied to each desk and to each shift on its own. Results are not averaged across desks or between day and night.

Table 6-1. Workload tests

| Test                 | Measure                                                                                   | Limit                            |
|----------------------|-------------------------------------------------------------------------------------------|----------------------------------|
| A. Sustained load    | Share of clock hours in which the desk is busy for more than 42 minutes (70% of the hour) | Not more than 7.0% of hours      |
| B. Critical response | Share of P1 upsets started within 3 minutes                                               | Not less than 95.0% of P1 upsets |

The assessment uses at least eight weeks of logged work.

###### 6.5 Putting segments on desks

- A segment belongs to one desk, day and night.

- Segments that share a leak-detection (CPM) model stay on the same desk.

- Segments carrying highly volatile liquids (HVL) go only to a desk whose crew is HVL endorsed.

- No desk holds more than five segments. That is the limit of the display wall.

- A crew takes control of a segment only after every controller on the desk has finished the training set for it.

###### 6.6 Alarm rates

Tests A and B count upsets. The alarms themselves are also counted. For each desk, report the alarm rate reaching the controller against the current industry benchmarks for alarm system performance (ISA-18.2 and API RP 1167): average rate, and share of 10-minute periods in flood.

###### 6.7 Alarm priority

Priority follows the alarm type, as set out in Table 6-2. Nueces Bend alarms take these priorities in our system from cutover. The alarm points and settings themselves come across unchanged; alarm rationalization of Nueces Bend is on the 2027 plan.

Table 6-2. Alarm type and priority

| Priority | Our alarm code | Nueces Bend alarm type | Meaning                                   |
|----------|----------------|------------------------|-------------------------------------------|
| P1       | STA-ESD        | EMERG_SD               | Station shutdown, including loss of power |
| P1       | PRESS-HIHI     | HH_PRESS               | Discharge pressure very high              |
| P1       | CPM-LEAK       | LEAK_CALC              | Leak model warning                        |
| P2       | PUMP-TRIP      | PMP_TRIP               | Mainline unit trip                        |
| P2       | SUCT-LOLO      | LL_SUCT                | Suction pressure very low                 |
| P2       | TANK-HI        | TK_HH                  | Tank level high                           |
| P3       | RTU-COMM       | RTU_FAIL               | Loss of communication with site           |
| P3       | FLOW-DEV       | FLOW_DV                | Flow deviation                            |
| P3       | TEMP-DEV       | TEMP_HI                | Temperature deviation                     |

###### 6.8 Records

The assessment, the model and its inputs are kept for at least the current and previous calendar year and are open to inspection.

###### Revision history

| Rev | Date     | Change                                                                |
|-----|----------|-----------------------------------------------------------------------|
| 2   | Mar 2023 | Test B added                                                          |
| 3   | Aug 2024 | Upset definition moved from ten quiet minutes to five                 |
| 4   | Jan 2026 | Tests applied to day and night separately; alarm-rate reporting added |

## Data\_notes\_Li.txt

[Open the file](inputs/Data_notes_Li.txt) · text, 1 KB

```
DATA NOTES - log extracts for the desk workload run
Wayne Li, SCADA Analysis, 8 June 2026

All four extracts run from 06:00 on Monday 16 February to 06:00 on Monday 27 April 2026, San Antonio time. Ten weeks.

1. OCP_alarm_log_16Feb-27Apr2026.csv
   Our alarm server, one row per alarm. alarm_time is the wall clock here.
   pri   1, 2, 3 = P1, P2, P3
   mode  N normal, M maintenance
   ack_s seconds to acknowledgment
   The alarm server was down for a failed patch from the early hours of 24 March to the evening of 25 March.
   The desks ran off the backup, which does not keep history.

2. OCP_operations_log.csv
   One row per entry. BATCH, PUMP and CALL are tasks. CALL comes from the desk phone recorder,
   tagged to the segment the call was about. NOTE is a shift note.

3. NuecesBend_alarm_journal.csv
   Straight from the seller's historian, not touched by me. LINE is the segment.
   SEV is the seller's own severity. STATE is ALM or MAINT.

4. NuecesBend_operator_journal.csv
   What their controllers key in, same period. Same codes as ours where they have them.
   Telephone calls are not keyed in there; their phones are on a separate system that we did not get.
   Donna asked them and was told call traffic is "about like anybody's".

Nothing here has been filtered or corrected. Any trouble opening the files, shout.
WL
```

## Handling\_time\_study\_May2026.xlsx

[Open the file](inputs/Handling_time_study_May2026.xlsx) · Excel workbook, 39 KB

**Sheet: Summary**

| Controller handling-time study, May 2026 |   |   |   |   |
|---|---|---|---|---|
| Observers: B. Palmer, J. Morgan, W. Li. Desks 1-5, 4-28 May 2026. 880 tasks timed at the console. |   |   |   |   |
| One observation is one task. For alarms the task is the whole upset: from the controller turning to it until the disposition is logged, however many alarms came in. |   |   |   |   |
| Net time = elapsed less any time the controller was pulled away (column G on the Observations tab). |   |   |   |   |
| Task | Observations | Standard time, min (mean net) | Std dev, min | Longest, min |
| P1 upset | 110 | 9.25 | 4.25 | 25.5 |
| P2 upset | 142 | 5.44 | 2.5 | 15.5 |
| P3 upset | 190 | 2.88 | 1.34 | 8.9 |
| BATCH | 142 | 7.86 | 3.59 | 21.9 |
| PUMP | 128 | 4.36 | 2 | 12.2 |
| CALL | 168 | 3.16 | 1.45 | 9.6 |
| Shift check: mean net time 5.32 min on days (n=500), 4.95 min on nights (n=380). Nights are no slower, so one standard time is used for both shifts. |   |   |   |   |

**Sheet: Observations**

| Obs | Start | Shift | Segment | Task | Elapsed, min | Interrupted, min | Observer |
|---|---|---|---|---|---|---|---|
| 1 | 2026-05-04 06:32 | Day | OC-12 | BATCH | 3.9 |   | BP |
| 2 | 2026-05-04 07:09 | Day | OC-08 | BATCH | 2.6 |   | JM |
| 3 | 2026-05-04 07:23 | Day | OC-09 | P3 upset | 6.3 |   | BP |
| 4 | 2026-05-04 08:10 | Day | OC-10 | CALL | 1.5 |   | WL |
| 5 | 2026-05-04 08:10 | Day | OC-09 | BATCH | 8.4 |   | JM |
| 6 | 2026-05-04 08:47 | Day | OC-09 | P2 upset | 8.8 |   | JM |
| 7 | 2026-05-04 09:40 | Day | OC-08 | CALL | 2.2 |   | BP |
| 8 | 2026-05-04 09:45 | Day | OC-08 | PUMP | 2.8 |   | BP |
| 9 | 2026-05-04 10:36 | Day | OC-02 | P1 upset | 3.5 |   | BP |
| 10 | 2026-05-04 11:10 | Day | OC-06 | BATCH | 7.9 | 0.9 | BP |
| 11 | 2026-05-04 11:16 | Day | OC-06 | CALL | 3.9 |   | JM |
| 12 | 2026-05-04 11:23 | Day | OC-09 | P1 upset | 11.3 |   | WL |
| 13 | 2026-05-04 11:37 | Day | OC-09 | P3 upset | 1.1 |   | JM |
| 14 | 2026-05-04 12:22 | Day | OC-08 | BATCH | 7.3 |   | BP |
| 15 | 2026-05-04 12:24 | Day | OC-04 | P3 upset | 7.6 | 4.8 | BP |
| 16 | 2026-05-04 12:57 | Day | OC-02 | BATCH | 6.3 |   | WL |
| 17 | 2026-05-04 13:00 | Day | OC-09 | P1 upset | 6.4 |   | WL |
| 18 | 2026-05-04 13:11 | Day | OC-08 | P3 upset | 2.7 |   | JM |
| 19 | 2026-05-04 13:27 | Day | OC-12 | BATCH | 14.2 | 4 | JM |
| 20 | 2026-05-04 13:36 | Day | OC-13 | PUMP | 3.7 |   | BP |
| 21 | 2026-05-04 13:58 | Day | OC-12 | BATCH | 8.1 |   | BP |
| 22 | 2026-05-04 14:50 | Day | OC-02 | CALL | 3.5 |   | JM |
| 23 | 2026-05-04 15:06 | Day | OC-03 | P1 upset | 6.9 |   | BP |
| 24 | 2026-05-04 15:17 | Day | OC-02 | BATCH | 2.2 |   | BP |
| 25 | 2026-05-04 15:19 | Day | OC-03 | BATCH | 7.1 |   | WL |
| 26 | 2026-05-04 15:36 | Day | OC-01 | BATCH | 12.6 | 4.5 | JM |
| 27 | 2026-05-04 15:55 | Day | OC-09 | P2 upset | 8.2 | 4.7 | JM |
| 28 | 2026-05-04 16:23 | Day | OC-07 | P2 upset | 3.7 |   | BP |
| 29 | 2026-05-04 16:54 | Day | OC-11 | P1 upset | 16.2 |   | BP |
| 30 | 2026-05-04 17:05 | Day | OC-09 | PUMP | 6.9 | 1.5 | JM |
| 31 | 2026-05-04 17:12 | Day | OC-04 | BATCH | 9.2 |   | JM |
| 32 | 2026-05-04 18:49 | Night | OC-15 | CALL | 5.5 |   | WL |
| 33 | 2026-05-04 19:10 | Night | OC-14 | P3 upset | 2.1 |   | WL |
| 34 | 2026-05-04 20:39 | Night | OC-09 | CALL | 4.3 | 2.5 | JM |
| 35 | 2026-05-04 21:40 | Night | OC-01 | CALL | 1.4 |   | BP |
| 36 | 2026-05-04 21:57 | Night | OC-11 | P3 upset | 2.8 |   | WL |
| 37 | 2026-05-04 22:00 | Night | OC-04 | P3 upset | 3.8 |   | JM |
| 38 | 2026-05-04 22:17 | Night | OC-02 | BATCH | 16.1 | 3.1 | WL |
| 39 | 2026-05-04 23:00 | Night | OC-10 | P3 upset | 1.9 |   | JM |
| 40 | 2026-05-04 23:15 | Night | OC-04 | P3 upset | 2.6 |   | WL |
| 41 | 2026-05-05 00:13 | Night | OC-06 | P3 upset | 2.5 |   | BP |
| 42 | 2026-05-05 00:18 | Night | OC-04 | P3 upset | 1.6 |   | BP |
| 43 | 2026-05-05 00:29 | Night | OC-09 | CALL | 2 |   | BP |
| 44 | 2026-05-05 01:15 | Night | OC-11 | P3 upset | 8 | 1.5 | JM |
| 45 | 2026-05-05 01:24 | Night | OC-15 | P2 upset | 2.2 |   | JM |
| 46 | 2026-05-05 01:25 | Night | OC-09 | P2 upset | 5.2 |   | BP |
| 47 | 2026-05-05 03:40 | Night | OC-07 | CALL | 2.1 |   | WL |
| 48 | 2026-05-05 03:53 | Night | OC-03 | P3 upset | 4.9 | 3.5 | JM |
| 49 | 2026-05-05 04:14 | Night | OC-01 | P1 upset | 8.7 |   | BP |
| 50 | 2026-05-05 04:23 | Night | OC-15 | CALL | 3.8 | 0.8 | JM |
| 51 | 2026-05-05 05:08 | Night | OC-10 | CALL | 9.6 |   | WL |
| 52 | 2026-05-05 05:12 | Night | OC-09 | CALL | 2.5 |   | WL |
| 53 | 2026-05-05 05:22 | Night | OC-14 | P3 upset | 6.2 |   | JM |
| 54 | 2026-05-05 06:25 | Day | OC-02 | P2 upset | 8.5 | 3.1 | WL |
| 55 | 2026-05-05 06:54 | Day | OC-06 | P3 upset | 5.1 | 3.9 | BP |
| 56 | 2026-05-05 07:37 | Day | OC-15 | CALL | 1.4 |   | JM |
| 57 | 2026-05-05 07:42 | Day | OC-06 | P2 upset | 4.1 |   | JM |
| 58 | 2026-05-05 08:18 | Day | OC-07 | P2 upset | 5.7 |   | WL |
| 59 | 2026-05-05 08:42 | Day | OC-15 | P1 upset | 12.6 |   | JM |

… (821 more rows in the original file)

**Sheet: Shift observations**

| Whole-shift observation, Desks 1-5. Busy minutes of the 720 in the shift, rounds and handover included. |   |   |   |
|---|---|---|---|
| Shift start | Shift | Desk | Busy, min |
| 2026-02-24 06:00 | Day | 1 | 223 |
| 2026-02-24 18:00 | Night | 1 | 213 |
| 2026-02-26 06:00 | Day | 2 | 241 |
| 2026-02-26 18:00 | Night | 2 | 184 |
| 2026-03-03 06:00 | Day | 3 | 214 |
| 2026-03-03 18:00 | Night | 3 | 209 |
| 2026-03-05 06:00 | Day | 4 | 167 |
| 2026-03-05 18:00 | Night | 4 | 216 |
| 2026-03-10 06:00 | Day | 5 | 209 |
| 2026-03-10 18:00 | Night | 5 | 192 |
| 2026-03-12 06:00 | Day | 1 | 251 |
| 2026-03-12 18:00 | Night | 1 | 247 |
| 2026-03-17 06:00 | Day | 2 | 255 |
| 2026-03-17 18:00 | Night | 2 | 168 |
| 2026-03-19 06:00 | Day | 3 | 217 |
| 2026-03-19 18:00 | Night | 3 | 173 |
| 2026-03-22 06:00 | Day | 4 | 210 |
| 2026-03-22 18:00 | Night | 4 | 261 |
| 2026-03-27 06:00 | Day | 5 | 185 |
| 2026-03-27 18:00 | Night | 5 | 254 |
| 2026-03-31 06:00 | Day | 1 | 243 |
| 2026-03-31 18:00 | Night | 1 | 199 |
| 2026-04-02 06:00 | Day | 2 | 193 |
| 2026-04-02 18:00 | Night | 2 | 178 |
| 2026-04-04 06:00 | Day | 3 | 198 |
| 2026-04-04 18:00 | Night | 3 | 228 |
| 2026-04-07 06:00 | Day | 4 | 283 |
| 2026-04-07 18:00 | Night | 4 | 213 |
| 2026-04-09 06:00 | Day | 5 | 158 |
| 2026-04-09 18:00 | Night | 5 | 210 |
| 2026-04-14 06:00 | Day | 1 | 277 |
| 2026-04-14 18:00 | Night | 1 | 207 |
| 2026-04-16 06:00 | Day | 2 | 219 |
| 2026-04-16 18:00 | Night | 2 | 259 |
| 2026-04-18 06:00 | Day | 3 | 218 |
| 2026-04-18 18:00 | Night | 3 | 229 |
| 2026-04-21 06:00 | Day | 4 | 209 |
| 2026-04-21 18:00 | Night | 4 | 206 |
| 2026-04-23 06:00 | Day | 5 | 250 |
| 2026-04-23 18:00 | Night | 5 | 223 |

## NuecesBend\_alarm\_journal.csv

[Open the file](inputs/NuecesBend_alarm_journal.csv) · CSV table, 1.6 MB

| TS\_UTC | LINE | TAG | ALM\_TYPE | SEV | STATE |
|---|---|---|---|---|---|
| 2026-02-16T13:10:13Z | NB-3 | NB3.CHR.166 | RTU\_FAIL | HIGH | ALM |
| 2026-02-16T13:10:58Z | NB-3 | NB3.CHR.166 | RTU\_FAIL | HIGH | ALM |
| 2026-02-16T13:11:42Z | NB-3 | NB3.CHR.166 | RTU\_FAIL | HIGH | ALM |
| 2026-02-16T13:11:55Z | NB-3 | NB3.CHR.166 | RTU\_FAIL | HIGH | ALM |
| 2026-02-16T13:12:02Z | NB-3 | NB3.CHR.166 | RTU\_FAIL | HIGH | ALM |
| 2026-02-16T13:12:19Z | NB-3 | NB3.CHR.166 | RTU\_FAIL | HIGH | ALM |
| 2026-02-16T13:20:38Z | NB-1 | NB1.GDN.133 | PMP\_TRIP | HIGH | ALM |
| 2026-02-16T13:21:03Z | NB-1 | NB1.GDN.166 | RTU\_FAIL | HIGH | ALM |
| 2026-02-16T13:21:06Z | NB-1 | NB1.GDN.133 | PMP\_TRIP | HIGH | ALM |
| 2026-02-16T13:21:08Z | NB-1 | NB1.GDN.133 | PMP\_TRIP | HIGH | ALM |
| 2026-02-16T13:21:14Z | NB-1 | NB1.GDN.177 | FLOW\_DV | LOW | ALM |
| 2026-02-16T13:21:28Z | NB-1 | NB1.GDN.133 | PMP\_TRIP | HIGH | ALM |
| 2026-02-16T13:22:02Z | NB-1 | NB1.GDN.133 | PMP\_TRIP | HIGH | ALM |
| 2026-02-16T13:22:28Z | NB-1 | NB1.GDN.133 | PMP\_TRIP | HIGH | ALM |
| 2026-02-16T13:23:05Z | NB-1 | NB1.GDN.188 | TEMP\_HI | LOW | ALM |
| 2026-02-16T13:23:14Z | NB-1 | NB1.GDN.188 | TEMP\_HI | LOW | ALM |
| 2026-02-16T13:23:45Z | NB-1 | NB1.GDN.188 | TEMP\_HI | LOW | ALM |
| 2026-02-16T13:24:47Z | NB-1 | NB1.GDN.188 | TEMP\_HI | LOW | ALM |
| 2026-02-16T13:24:49Z | NB-1 | NB1.GDN.188 | TEMP\_HI | LOW | ALM |
| 2026-02-16T13:25:00Z | NB-1 | NB1.GDN.177 | FLOW\_DV | LOW | ALM |
| 2026-02-16T13:25:47Z | NB-1 | NB1.GDN.177 | FLOW\_DV | LOW | ALM |
| 2026-02-16T13:25:50Z | NB-1 | NB1.GDN.133 | PMP\_TRIP | HIGH | ALM |
| 2026-02-16T13:25:55Z | NB-4 | NB4.FSH.133 | PMP\_TRIP | HIGH | ALM |
| 2026-02-16T13:26:01Z | NB-1 | NB1.GDN.188 | TEMP\_HI | LOW | ALM |
| 2026-02-16T13:26:09Z | NB-4 | NB4.FSH.177 | FLOW\_DV | LOW | ALM |
| 2026-02-16T13:26:18Z | NB-4 | NB4.FSH.166 | RTU\_FAIL | HIGH | ALM |
| 2026-02-16T13:26:45Z | NB-4 | NB4.FSH.133 | PMP\_TRIP | HIGH | ALM |
| 2026-02-16T13:27:42Z | NB-4 | NB4.FSH.166 | RTU\_FAIL | HIGH | ALM |
| 2026-02-16T13:27:55Z | NB-4 | NB4.FSH.177 | FLOW\_DV | LOW | ALM |
| 2026-02-16T13:28:04Z | NB-4 | NB4.FSH.133 | PMP\_TRIP | HIGH | ALM |
| 2026-02-16T13:28:54Z | NB-4 | NB4.FSH.133 | PMP\_TRIP | HIGH | ALM |
| 2026-02-16T13:29:05Z | NB-4 | NB4.FSH.133 | PMP\_TRIP | HIGH | ALM |
| 2026-02-16T13:29:42Z | NB-4 | NB4.FSH.133 | PMP\_TRIP | HIGH | ALM |
| 2026-02-16T13:29:52Z | NB-4 | NB4.FSH.177 | FLOW\_DV | LOW | ALM |
| 2026-02-16T13:30:07Z | NB-4 | NB4.FSH.188 | TEMP\_HI | LOW | ALM |
| 2026-02-16T13:30:17Z | NB-4 | NB4.FSH.166 | RTU\_FAIL | HIGH | ALM |
| 2026-02-16T13:39:57Z | NB-3 | NB3.CHR.177 | FLOW\_DV | LOW | ALM |
| 2026-02-16T13:40:10Z | NB-3 | NB3.CHR.177 | FLOW\_DV | LOW | ALM |
| 2026-02-16T13:57:56Z | NB-1 | NB1.GDN.166 | RTU\_FAIL | HIGH | ALM |
| 2026-02-16T13:58:07Z | NB-1 | NB1.GDN.166 | RTU\_FAIL | HIGH | ALM |
| 2026-02-16T13:58:13Z | NB-1 | NB1.GDN.166 | RTU\_FAIL | HIGH | ALM |
| 2026-02-16T14:50:57Z | NB-2 | NB2.TIL.177 | FLOW\_DV | LOW | ALM |
| 2026-02-16T14:51:07Z | NB-2 | NB2.TIL.177 | FLOW\_DV | LOW | ALM |
| 2026-02-16T14:51:31Z | NB-2 | NB2.TIL.177 | FLOW\_DV | LOW | ALM |
| 2026-02-16T14:51:48Z | NB-2 | NB2.TIL.177 | FLOW\_DV | LOW | ALM |
| 2026-02-16T14:52:05Z | NB-2 | NB2.TIL.177 | FLOW\_DV | LOW | ALM |
| 2026-02-16T14:53:04Z | NB-4 | NB4.FSH.100 | EMERG\_SD | HIGH | ALM |
| 2026-02-16T14:53:48Z | NB-4 | NB4.FSH.177 | FLOW\_DV | LOW | ALM |
| 2026-02-16T14:53:51Z | NB-4 | NB4.FSH.177 | FLOW\_DV | LOW | ALM |
| 2026-02-16T14:54:02Z | NB-4 | NB4.FSH.166 | RTU\_FAIL | HIGH | ALM |
| 2026-02-16T14:54:24Z | NB-4 | NB4.FSH.155 | TK\_HH | HIGH | ALM |
| 2026-02-16T14:54:30Z | NB-4 | NB4.FSH.166 | RTU\_FAIL | HIGH | ALM |
| 2026-02-16T14:54:47Z | NB-4 | NB4.FSH.177 | FLOW\_DV | LOW | ALM |
| 2026-02-16T14:54:59Z | NB-4 | NB4.FSH.177 | FLOW\_DV | LOW | ALM |
| 2026-02-16T14:55:03Z | NB-4 | NB4.FSH.155 | TK\_HH | HIGH | ALM |
| 2026-02-16T14:55:07Z | NB-4 | NB4.FSH.133 | PMP\_TRIP | HIGH | ALM |
| 2026-02-16T14:55:08Z | NB-4 | NB4.FSH.177 | FLOW\_DV | LOW | ALM |
| 2026-02-16T14:55:18Z | NB-4 | NB4.FSH.144 | LL\_SUCT | MED | ALM |
| 2026-02-16T14:55:45Z | NB-4 | NB4.FSH.100 | EMERG\_SD | HIGH | ALM |

… (29,740 more rows in the original file)

## NuecesBend\_operator\_journal.csv

[Open the file](inputs/NuecesBend_operator_journal.csv) · CSV table, 109 KB

| TS\_UTC | LINE | ENTRY\_TYPE | TEXT |
|---|---|---|---|
| 2026-02-16T12:15Z | NB-5 | PUMP | Unit 1 start, rate change |
| 2026-02-16T12:21Z | NB-2 | PUMP | Unit 3 start |
| 2026-02-16T12:37Z | NB-3 | PUMP | Unit 1 stop |
| 2026-02-16T12:39Z | NB-5 | BATCH | Batch change, tk 200 |
| 2026-02-16T12:45Z | NB-5 | BATCH | Swing to delivery, tk 778 |
| 2026-02-16T12:49Z | NB-4 | PUMP | Unit 4 stop |
| 2026-02-16T18:03Z | NB-4 | NOTE | Log corrected |
| 2026-02-16T19:43Z | NB-1 | PUMP | Unit 4 stop |
| 2026-02-16T21:25Z | NB-5 | PUMP | Unit 4 start |
| 2026-02-16T21:38Z | NB-1 | BATCH | Swing to delivery, tk 347 |
| 2026-02-16T22:56Z | NB-1 | NOTE | Weather check, no action |
| 2026-02-17T00:19Z | NB-1 | PUMP | Unit 4 start, rate change |
| 2026-02-17T00:24Z | NB-3 | NOTE | Weather check, no action |
| 2026-02-17T00:37Z | NB-5 | BATCH | Swing to delivery, tk 904 |
| 2026-02-17T00:39Z | NB-2 | BATCH | Swing to delivery, tk 880 |
| 2026-02-17T01:13Z | NB-3 | PUMP | Unit 3 start |
| 2026-02-17T02:09Z | NB-2 | BATCH | Swing to delivery, tk 933 |
| 2026-02-17T02:11Z | NB-5 | BATCH | Swing to delivery, tk 370 |
| 2026-02-17T02:26Z | NB-5 | BATCH | Swing to delivery, tk 767 |
| 2026-02-17T02:38Z | NB-3 | BATCH | Swing to delivery, tk 516 |
| 2026-02-17T03:07Z | NB-2 | BATCH | Batch change, tk 116 |
| 2026-02-17T03:19Z | NB-4 | PUMP | Unit 4 start |
| 2026-02-17T03:20Z | NB-3 | BATCH | Batch cut to tank 967 |
| 2026-02-17T03:22Z | NB-2 | PUMP | Unit 1 stop |
| 2026-02-17T03:25Z | NB-5 | BATCH | Batch change, tk 912 |
| 2026-02-17T04:01Z | NB-5 | PUMP | Unit 4 start |
| 2026-02-17T05:18Z | NB-3 | PUMP | Unit 2 start, rate change |
| 2026-02-17T06:30Z | NB-4 | PUMP | Unit 1 stop |
| 2026-02-17T06:30Z | NB-2 | PUMP | Unit 3 start |
| 2026-02-17T06:39Z | NB-5 | BATCH | Swing to delivery, tk 780 |
| 2026-02-17T06:44Z | NB-4 | PUMP | Unit 3 stop |
| 2026-02-17T06:55Z | NB-1 | BATCH | Batch change, tk 871 |
| 2026-02-17T07:08Z | NB-1 | PUMP | Unit 4 stop |
| 2026-02-17T07:11Z | NB-5 | PUMP | Unit 3 start, rate change |
| 2026-02-17T07:12Z | NB-1 | BATCH | Batch change, tk 162 |
| 2026-02-17T07:16Z | NB-4 | PUMP | Unit 4 start |
| 2026-02-17T07:23Z | NB-2 | PUMP | Unit 3 stop |
| 2026-02-17T07:24Z | NB-3 | PUMP | Unit 2 start, rate change |
| 2026-02-17T07:53Z | NB-5 | PUMP | Unit 2 stop |
| 2026-02-17T07:58Z | NB-1 | NOTE | Rate sheet updated |
| 2026-02-17T09:54Z | NB-4 | PUMP | Unit 1 start, rate change |
| 2026-02-17T10:04Z | NB-4 | PUMP | Unit 4 stop |
| 2026-02-17T11:08Z | NB-1 | NOTE | Rate sheet updated |
| 2026-02-17T11:15Z | NB-3 | PUMP | Unit 2 start |
| 2026-02-17T12:37Z | NB-2 | BATCH | Swing to delivery, tk 172 |
| 2026-02-17T12:50Z | NB-5 | PUMP | Unit 3 start, rate change |
| 2026-02-17T13:50Z | NB-5 | PUMP | Unit 1 stop |
| 2026-02-17T14:06Z | NB-5 | BATCH | Batch cut to tank 211 |
| 2026-02-17T14:31Z | NB-1 | PUMP | Unit 2 stop |
| 2026-02-17T15:33Z | NB-5 | PUMP | Unit 3 start, rate change |
| 2026-02-17T16:19Z | NB-2 | PUMP | Unit 4 start |
| 2026-02-17T16:39Z | NB-1 | PUMP | Unit 4 start |
| 2026-02-17T16:55Z | NB-2 | PUMP | Unit 2 stop |
| 2026-02-17T17:34Z | NB-1 | NOTE | Nominations rec'd |
| 2026-02-17T19:02Z | NB-2 | BATCH | Batch cut to tank 534 |
| 2026-02-17T19:20Z | NB-2 | BATCH | Batch cut to tank 528 |
| 2026-02-17T20:05Z | NB-5 | BATCH | Batch change, tk 771 |
| 2026-02-17T20:08Z | NB-4 | BATCH | Batch cut to tank 725 |
| 2026-02-17T20:14Z | NB-5 | PUMP | Unit 1 start, rate change |

… (2,170 more rows in the original file)

## Nueces\_Bend\_transition\_Peters\_5Jun.eml

[Open the file](inputs/Nueces_Bend_transition_Peters_5Jun.eml) · email, 2 KB

```
From: Nicholas Peters <npeters@olmoscreekpipeline.com>
To: Stephanie Reid <sreid@olmoscreekpipeline.com>
Cc: Rebecca Wong <rwong@olmoscreekpipeline.com>, Donna Petrov <dpetrov@olmoscreekpipeline.com>
Date: Fri, 05 Jun 2026 09:47:00 -0500
Subject: RE: Nueces Bend - what we agreed on transition

Stephanie, Rebecca,

Short version of the transition terms, since people keep asking me.

- Close is 31 July. Control moves to San Antonio at 06:00 on Tuesday 1 September.
- The five Nueces Bend controllers join us at close and staff Desk 6. They cover the old Corpus Christi room until cutover.
- Transition services (Schedule C of the purchase agreement). The seller will go on controlling any segment we name from its Houston room after 1 September, with its own people, up to 30 November at the latest. The charge is $38,500 per segment for each calendar month or part of one. NB-2 and NB-3 have one leak model and can only be held together. Written notice is due by Friday 31 July, and after that we take everything on the first. There is no extension past 30 November.
- Schedule C covers Nueces Bend segments only, so it does nothing for our own lines.
- Desk 7: not in the 2026 budget. If Rebecca approved it in July we would be hiring and qualifying five controllers from scratch. HR and Karen both say second quarter of 2027 at the earliest.

Donna, the alarm list you wanted from the seller is in the data room. Same points, same settings, nothing cleaned up.

Nick

Nicholas Peters
Integration Manager
Olmos Creek Pipeline Partners, L.P.
```

## OCP\_alarm\_log\_16Feb-27Apr2026.csv

[Open the file](inputs/OCP_alarm_log_16Feb-27Apr2026.csv) · CSV table, 1.4 MB

| event\_no | alarm\_time | segment | alarm\_code | description | pri | mode | ack\_s |
|---|---|---|---|---|---|---|---|
| 4118209 | 2026-02-16 06:10:13 | OC-09 | PUMP-TRIP | Mainline unit trip | 2 | N | 6 |
| 4118211 | 2026-02-16 06:10:38 | OC-09 | PUMP-TRIP | Mainline unit trip | 2 | N | 11 |
| 4118212 | 2026-02-16 06:11:58 | OC-09 | PUMP-TRIP | Mainline unit trip | 2 | N | 20 |
| 4118215 | 2026-02-16 06:39:42 | OC-05 | RTU-COMM | RTU comm loss | 3 | N | 41 |
| 4118217 | 2026-02-16 06:40:14 | OC-11 | TANK-HI | Tank level HI | 2 | N | 21 |
| 4118220 | 2026-02-16 06:40:20 | OC-11 | TANK-HI | Tank level HI | 2 | N | 13 |
| 4118223 | 2026-02-16 06:40:28 | OC-11 | TANK-HI | Tank level HI | 2 | N | 18 |
| 4118225 | 2026-02-16 06:40:43 | OC-11 | TANK-HI | Tank level HI | 2 | N | 22 |
| 4118226 | 2026-02-16 06:41:35 | OC-15 | PUMP-TRIP | Mainline unit trip | 2 | N | 31 |
| 4118229 | 2026-02-16 06:41:48 | OC-03 | FLOW-DEV | Flow deviation | 3 | N | 21 |
| 4118231 | 2026-02-16 06:42:29 | OC-03 | FLOW-DEV | Flow deviation | 3 | N | 13 |
| 4118234 | 2026-02-16 06:43:14 | OC-15 | PUMP-TRIP | Mainline unit trip | 2 | N | 26 |
| 4118236 | 2026-02-16 06:59:50 | OC-07 | SUCT-LOLO | Suction press LOLO | 2 | N | 9 |
| 4118239 | 2026-02-16 06:59:57 | OC-07 | SUCT-LOLO | Suction press LOLO | 2 | N | 36 |
| 4118241 | 2026-02-16 07:12:37 | OC-09 | TEMP-DEV | Temp deviation | 3 | N | 16 |
| 4118244 | 2026-02-16 07:19:31 | OC-03 | RTU-COMM | RTU comm loss | 3 | N | 18 |
| 4118247 | 2026-02-16 07:19:49 | OC-03 | RTU-COMM | RTU comm loss | 3 | N | 55 |
| 4118250 | 2026-02-16 07:27:44 | OC-06 | TEMP-DEV | Temp deviation | 3 | N | 25 |
| 4118252 | 2026-02-16 07:27:48 | OC-06 | TEMP-DEV | Temp deviation | 3 | N | 14 |
| 4118254 | 2026-02-16 07:33:29 | OC-09 | STA-ESD | Station shutdown | 1 | N | 20 |
| 4118256 | 2026-02-16 07:33:43 | OC-09 | TEMP-DEV | Temp deviation | 3 | N | 30 |
| 4118258 | 2026-02-16 07:33:47 | OC-09 | TANK-HI | Tank level HI | 2 | N | 22 |
| 4118259 | 2026-02-16 07:36:31 | OC-09 | TEMP-DEV | Temp deviation | 3 | N | 24 |
| 4118261 | 2026-02-16 07:36:36 | OC-09 | PUMP-TRIP | Mainline unit trip | 2 | N | 22 |
| 4118262 | 2026-02-16 07:37:07 | OC-09 | STA-ESD | Station shutdown | 1 | N | 31 |
| 4118265 | 2026-02-16 07:43:44 | OC-03 | FLOW-DEV | Flow deviation | 3 | N | 12 |
| 4118266 | 2026-02-16 07:51:53 | OC-04 | SUCT-LOLO | Suction press LOLO | 2 | N | 4 |
| 4118269 | 2026-02-16 07:51:58 | OC-04 | SUCT-LOLO | Suction press LOLO | 2 | N | 25 |
| 4118271 | 2026-02-16 07:52:24 | OC-04 | SUCT-LOLO | Suction press LOLO | 2 | N | 18 |
| 4118274 | 2026-02-16 07:52:26 | OC-04 | TEMP-DEV | Temp deviation | 3 | N | 24 |
| 4118276 | 2026-02-16 07:52:39 | OC-04 | SUCT-LOLO | Suction press LOLO | 2 | N | 26 |
| 4118277 | 2026-02-16 07:53:30 | OC-08 | RTU-COMM | RTU comm loss | 3 | N | 18 |
| 4118280 | 2026-02-16 07:53:56 | OC-06 | TEMP-DEV | Temp deviation | 3 | N | 4 |
| 4118282 | 2026-02-16 07:56:54 | OC-14 | RTU-COMM | RTU comm loss | 3 | N | 9 |
| 4118285 | 2026-02-16 07:57:26 | OC-06 | TANK-HI | Tank level HI | 2 | N | 48 |
| 4118286 | 2026-02-16 07:59:04 | OC-10 | RTU-COMM | RTU comm loss | 3 | N | 30 |
| 4118287 | 2026-02-16 07:59:09 | OC-10 | RTU-COMM | RTU comm loss | 3 | N | 40 |
| 4118288 | 2026-02-16 07:59:12 | OC-12 | SUCT-LOLO | Suction press LOLO | 2 | N | 51 |
| 4118289 | 2026-02-16 07:59:23 | OC-12 | SUCT-LOLO | Suction press LOLO | 2 | N | 25 |
| 4118292 | 2026-02-16 07:59:36 | OC-10 | RTU-COMM | RTU comm loss | 3 | N | 12 |
| 4118295 | 2026-02-16 07:59:44 | OC-12 | TEMP-DEV | Temp deviation | 3 | N | 9 |
| 4118296 | 2026-02-16 07:59:58 | OC-12 | TEMP-DEV | Temp deviation | 3 | N | 13 |
| 4118297 | 2026-02-16 08:01:48 | OC-14 | RTU-COMM | RTU comm loss | 3 | N | 21 |
| 4118299 | 2026-02-16 08:07:48 | OC-12 | SUCT-LOLO | Suction press LOLO | 2 | N | 10 |
| 4118301 | 2026-02-16 08:07:49 | OC-12 | SUCT-LOLO | Suction press LOLO | 2 | N | 22 |
| 4118302 | 2026-02-16 08:11:17 | OC-12 | PUMP-TRIP | Mainline unit trip | 2 | N | 37 |
| 4118304 | 2026-02-16 08:33:05 | OC-09 | PUMP-TRIP | Mainline unit trip | 2 | N | 23 |
| 4118307 | 2026-02-16 08:33:09 | OC-09 | FLOW-DEV | Flow deviation | 3 | N | 51 |
| 4118310 | 2026-02-16 08:33:12 | OC-09 | TEMP-DEV | Temp deviation | 3 | N | 52 |
| 4118311 | 2026-02-16 08:33:16 | OC-09 | FLOW-DEV | Flow deviation | 3 | N | 40 |
| 4118314 | 2026-02-16 08:41:19 | OC-09 | PUMP-TRIP | Mainline unit trip | 2 | N | 67 |
| 4118316 | 2026-02-16 08:41:37 | OC-09 | PUMP-TRIP | Mainline unit trip | 2 | N | 63 |
| 4118319 | 2026-02-16 08:41:43 | OC-09 | PUMP-TRIP | Mainline unit trip | 2 | N | 4 |
| 4118321 | 2026-02-16 08:46:57 | OC-08 | PRESS-HIHI | Discharge press HIHI | 1 | N | 15 |
| 4118324 | 2026-02-16 08:47:12 | OC-08 | SUCT-LOLO | Suction press LOLO | 2 | N | 15 |
| 4118327 | 2026-02-16 08:47:18 | OC-08 | TEMP-DEV | Temp deviation | 3 | N | 27 |
| 4118328 | 2026-02-16 08:53:00 | OC-10 | PRESS-HIHI | Discharge press HIHI | 1 | N | 15 |
| 4118330 | 2026-02-16 08:53:37 | OC-10 | TEMP-DEV | Temp deviation | 3 | N | 11 |
| 4118331 | 2026-02-16 08:55:06 | OC-10 | TEMP-DEV | Temp deviation | 3 | N | 6 |

… (22,386 more rows in the original file)

## OCP\_operations\_log.csv

[Open the file](inputs/OCP_operations_log.csv) · CSV table, 577 KB

| entry | time | segment | code | remark |
|---|---|---|---|---|
| 90312 | 2026-02-16 06:02 | OC-02 | CALL | Field tech, stn 143 |
| 90313 | 2026-02-16 06:03 | OC-04 | PUMP | Unit 2 start, rate change |
| 90314 | 2026-02-16 06:11 | OC-02 | CALL | Field tech, stn 937 |
| 90315 | 2026-02-16 06:12 | OC-05 | NOTE | Weather check, no action |
| 90316 | 2026-02-16 06:13 | OC-10 | CALL | Measurement query 893 |
| 90317 | 2026-02-16 06:18 | OC-07 | CALL | Measurement query 981 |
| 90318 | 2026-02-16 06:20 | OC-13 | BATCH | Swing to delivery, tk 807 |
| 90319 | 2026-02-16 06:23 | OC-10 | PUMP | Unit 2 start, rate change |
| 90320 | 2026-02-16 06:29 | OC-06 | CALL | Measurement query 967 |
| 90321 | 2026-02-16 06:29 | OC-03 | CALL | Measurement query 655 |
| 90322 | 2026-02-16 06:30 | OC-13 | CALL | Measurement query 641 |
| 90323 | 2026-02-16 06:39 | OC-14 | PUMP | Unit 2 start |
| 90324 | 2026-02-16 06:42 | OC-09 | CALL | One-call ticket 640 |
| 90325 | 2026-02-16 06:49 | OC-12 | CALL | Measurement query 273 |
| 90326 | 2026-02-16 06:55 | OC-04 | CALL | Measurement query 429 |
| 90327 | 2026-02-16 06:56 | OC-02 | PUMP | Unit 4 stop |
| 90328 | 2026-02-16 07:03 | OC-01 | CALL | Shipper sched call 654 |
| 90329 | 2026-02-16 07:08 | OC-04 | CALL | Shipper sched call 599 |
| 90330 | 2026-02-16 07:12 | OC-03 | BATCH | Batch cut to tank 911 |
| 90331 | 2026-02-16 07:13 | OC-06 | PUMP | Unit 1 stop |
| 90332 | 2026-02-16 07:18 | OC-04 | BATCH | Swing to delivery, tk 558 |
| 90333 | 2026-02-16 07:18 | OC-06 | BATCH | Batch cut to tank 887 |
| 90334 | 2026-02-16 07:19 | OC-06 | CALL | One-call ticket 154 |
| 90335 | 2026-02-16 07:24 | OC-15 | CALL | One-call ticket 736 |
| 90336 | 2026-02-16 07:34 | OC-01 | CALL | Measurement query 802 |
| 90337 | 2026-02-16 07:52 | OC-06 | CALL | Shipper sched call 710 |
| 90338 | 2026-02-16 07:54 | OC-13 | PUMP | Unit 4 start |
| 90339 | 2026-02-16 07:57 | OC-03 | PUMP | Unit 1 start, rate change |
| 90340 | 2026-02-16 08:09 | OC-03 | PUMP | Unit 3 start |
| 90341 | 2026-02-16 08:10 | OC-12 | BATCH | Batch change, tk 776 |
| 90342 | 2026-02-16 08:15 | OC-13 | BATCH | Batch change, tk 872 |
| 90343 | 2026-02-16 08:19 | OC-13 | CALL | Measurement query 631 |
| 90344 | 2026-02-16 08:43 | OC-03 | CALL | Field tech, stn 747 |
| 90345 | 2026-02-16 08:46 | OC-08 | CALL | One-call ticket 651 |
| 90346 | 2026-02-16 08:46 | OC-14 | CALL | Field tech, stn 985 |
| 90347 | 2026-02-16 08:48 | OC-06 | CALL | Shipper sched call 443 |
| 90348 | 2026-02-16 08:57 | OC-12 | BATCH | Batch cut to tank 623 |
| 90349 | 2026-02-16 08:59 | OC-10 | CALL | Measurement query 926 |
| 90350 | 2026-02-16 09:00 | OC-02 | CALL | One-call ticket 516 |
| 90351 | 2026-02-16 09:03 | OC-13 | PUMP | Unit 1 start |
| 90352 | 2026-02-16 09:08 | OC-15 | BATCH | Batch change, tk 543 |
| 90353 | 2026-02-16 09:09 | OC-08 | CALL | One-call ticket 184 |
| 90354 | 2026-02-16 09:14 | OC-03 | PUMP | Unit 1 stop |
| 90355 | 2026-02-16 09:26 | OC-13 | CALL | Shipper sched call 772 |
| 90356 | 2026-02-16 09:40 | OC-01 | BATCH | Batch cut to tank 440 |
| 90357 | 2026-02-16 09:42 | OC-06 | CALL | Shipper sched call 478 |
| 90358 | 2026-02-16 09:43 | OC-13 | CALL | Field tech, stn 205 |
| 90359 | 2026-02-16 09:54 | OC-05 | CALL | Measurement query 723 |
| 90360 | 2026-02-16 10:01 | OC-15 | PUMP | Unit 2 start |
| 90361 | 2026-02-16 10:09 | OC-12 | CALL | Measurement query 941 |
| 90362 | 2026-02-16 10:10 | OC-02 | CALL | Shipper sched call 595 |
| 90363 | 2026-02-16 10:19 | OC-07 | CALL | Field tech, stn 194 |
| 90364 | 2026-02-16 10:29 | OC-05 | BATCH | Batch change, tk 322 |
| 90365 | 2026-02-16 10:31 | OC-05 | PUMP | Unit 3 stop |
| 90366 | 2026-02-16 10:37 | OC-06 | CALL | Measurement query 317 |
| 90367 | 2026-02-16 10:41 | OC-06 | CALL | Field tech, stn 496 |
| 90368 | 2026-02-16 10:44 | OC-06 | CALL | One-call ticket 628 |
| 90369 | 2026-02-16 11:04 | OC-03 | BATCH | Batch change, tk 687 |
| 90370 | 2026-02-16 11:05 | OC-04 | BATCH | Batch change, tk 941 |

… (10,425 more rows in the original file)

## Segments\_and\_desks.xlsx

[Open the file](inputs/Segments_and_desks.xlsx) · Excel workbook, 9 KB

**Sheet: Segments**

| Pipeline segments and console desks - working copy |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Status 1 June 2026. Desks 1-5 as staffed today. Nueces Bend segments shown against Desk 6, the incoming crew. |   |   |   |   |   |   |   |   |   |   |   |
| Segment | Name | From | To | Product | HVL | Miles | Pump stations | Electric supply to stations | CPM leak model | Desk today | Notes |
| OC-01 | Cotulla Mainline | Cotulla | Pearsall Terminal | Crude | N | 41.2 | 2 | MVEC - Millett sub | CPM-01 | 1 |   |
| OC-02 | Pearsall Lateral | Dilley | Pearsall Terminal | Crude | N | 23.8 | 1 | MVEC - Dilley Tap sub | CPM-02 | 1 |   |
| OC-03 | Pearsall-Elmendorf | Pearsall Terminal | Elmendorf Terminal | Crude | N | 52.6 | 2 | Nopal Flats 138 kV sub | CPM-03 | 1 | Line from Nopal Flats is the long radial |
| OC-04 | Yoakum NGL North | Yoakum | Luling Jct | Y-grade | Y | 38.4 | 2 | GVEC - Shiner sub | CPM-04 | 2 | Shares leak model with OC-05 |
| OC-05 | Yoakum NGL South | Luling Jct | Markham | Y-grade | Y | 74.9 | 3 | LCRA - Altair sub | CPM-04 | 2 | Shares leak model with OC-04 |
| OC-06 | San Marcos Products | Elmendorf Terminal | San Marcos Rack | Refined | N | 47 | 2 | BEC - Geronimo sub | CPM-05 | 2 |   |
| OC-07 | Kenedy Gathering Trunk | Kenedy | Karnes City Jct | Crude | N | 18.3 | 1 | On-site gas gensets | CPM-06 | 3 |   |
| OC-08 | Live Oak Mainline | Karnes City Jct | Three Rivers Terminal | Crude | N | 36.7 | 2 | Choke Canyon 69 kV sub | CPM-07 | 3 |   |
| OC-09 | Pettus Lateral | Pettus | Three Rivers Terminal | Condensate | N | 27.5 | 1 | AEP - Pettus sub | CPM-08 | 3 |   |
| OC-10 | Karnes Propane | Falls City | Fashing Jct | Propane | Y | 22.1 | 1 | Fashing Road 138 kV sub | CPM-09 | 4 |   |
| OC-11 | Victoria Trunk East | Cuero | Victoria Terminal | Refined | N | 29.9 | 1 | AEP - Cuero sub | CPM-10 | 4 | Shares leak model with OC-12 |
| OC-12 | Victoria Trunk West | Goliad | Victoria Terminal | Refined | N | 33.4 | 1 | AEP - Goliad sub | CPM-10 | 4 | Shares leak model with OC-11 |
| OC-13 | Laredo Products | Nopal Jct | Laredo Rack | Refined | N | 96 | 3 | Nopal Flats 138 kV sub | CPM-11 | 5 |   |
| OC-14 | Carrizo Crude | Carrizo Springs | Cotulla | Crude | N | 44.8 | 2 | RGEC - Asherton sub | CPM-12 | 5 |   |
| OC-15 | Elmendorf-Southside | Elmendorf Terminal | Southside Tank Farm | Crude | N | 14.6 | 1 | CPS Energy - Southton sub | CPM-13 | 5 |   |
| NB-1 | Gardendale Mainline | Gardendale | Simmons Jct | Crude | N | 58.2 | 2 | Choke Canyon 69 kV sub | NB-CPM-A | 6 | Acquired |
| NB-2 | Tilden Crude | Tilden | Nopal Flats | Crude | N | 31.5 | 2 | Nopal Flats 138 kV sub | NB-CPM-B | 6 | Acquired. Shares leak model with NB-3 |
| NB-3 | Christine Lateral | Christine | Tilden | Crude | N | 19.7 | 1 | STEC - Christine sub | NB-CPM-B | 6 | Acquired. Shares leak model with NB-2 |
| NB-4 | Fashing NGL | Fashing | Nueces Bend Plant | Y-grade | Y | 49.3 | 3 | Fashing Road 138 kV sub | NB-CPM-C | 6 | Acquired |
| NB-5 | Whitsett Condensate | Whitsett | Three Rivers Terminal | Condensate | N | 26.4 | 2 | Choke Canyon 69 kV sub | NB-CPM-D | 6 | Acquired |

**Sheet: Desk crews**

| Desk | Crew holds (segments) | HVL endorsement | Controllers | Remarks |
|---|---|---|---|---|
| 1 | OC-01, OC-02, OC-03 | No | 5 |   |
| 2 | OC-04, OC-05, OC-06 | Yes | 5 |   |
| 3 | OC-07, OC-08, OC-09 | No | 5 | One on light duty to 30 June |
| 4 | OC-10, OC-11, OC-12 | Yes | 5 |   |
| 5 | OC-13, OC-14, OC-15 | No | 5 |   |
| 6 | NB-1, NB-2, NB-3, NB-4, NB-5 | Yes | 5 | Transferring from Nueces Bend, Corpus Christi; on our payroll at close 31 July |

**Sheet: Draft split BP 1Jun**

| Draft six-desk split for 1 September - B. Palmer 1 June 2026 |   |   |   |
|---|---|---|---|
| Desk | Segments | New to crew | Average busy, % (day and night together) |
| 1 | OC-01, OC-02, OC-03 | - | 31.6 |
| 2 | OC-04, OC-05, OC-06 | - | 30.6 |
| 3 | OC-07, OC-08, OC-09, NB-5 | NB-5 | 38.5 |
| 4 | OC-10, OC-11, OC-12, NB-4 | NB-4 | 38.5 |
| 5 | OC-13, OC-14, OC-15 | - | 29 |
| 6 | NB-1, NB-2, NB-3 | - | 27.2 |
| NB-5 runs into Three Rivers alongside OC-08, and NB-4 is an HVL line out of Fashing like OC-10, so each goes to the desk that already knows the area. |   |   |   |
| Two training sets. Nobody above 40% busy. |   |   |   |
| Average busy = logged work 16 Feb - 27 Apr x standard time from the May study, plus rounds and handover. |   |   |   |

## Training\_sets\_Turner\_3Jun.eml

[Open the file](inputs/Training_sets_Turner_3Jun.eml) · email, 1 KB

```
From: Karen Turner <kturner@olmoscreekpipeline.com>
To: Stephanie Reid <sreid@olmoscreekpipeline.com>
Cc: Brittany Palmer <bpalmer@olmoscreekpipeline.com>
Date: Wed, 03 Jun 2026 14:22:00 -0500
Subject: Training sets before Nueces Bend

Stephanie,

You asked how much requalification we can get through before 1 September.

One training set is one segment taught to one desk's crew. It doesn't matter whether the segment is ours or Nueces Bend's: if the crew doesn't hold it today, it is a set. The five Nueces Bend controllers come to us already qualified on NB-1 to NB-5, so anything from that list that stays on Desk 6 needs nothing. If we gave Desk 6 one of our own segments, that would be a set like any other.

With one simulator and two instructors the sets run one after another. Three will be finished by Friday 28 August. A fourth would finish on Friday 9 October, because the simulator is down for its upgrade for most of September. I looked at weekends and at borrowing a simulator and neither gets us a fourth by the first. Order is up to you, and it can be set as late as 26 June.

HVL endorsement is separate. Desks 2, 4 and 6 have it. A new one takes about five months.

Karen

Karen Turner
Control Room Management Compliance
Olmos Creek Pipeline Partners, L.P., San Antonio
```
