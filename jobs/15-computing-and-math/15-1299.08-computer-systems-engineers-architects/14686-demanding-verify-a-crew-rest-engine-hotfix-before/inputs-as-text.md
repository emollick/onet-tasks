# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CMS\_tickets\_HF3.xlsx

[Open the file](inputs/CMS_tickets_HF3.xlsx) · Excel workbook, 7 KB

**Sheet: Export**

| Ticket | Opened | Priority | Raised by | Summary | Detail | Example tour | Status | Switch |
|---|---|---|---|---|---|---|---|---|
| CMS-4388 | 2026-10-30 | 2 High | Crew desk | Interim release counted as off duty when it should not be | Local held at Kewanee under four hours. Engine takes the interim out of time on duty. E209212 TRN BLU 10-28 05:30 to KEW 10-28 09:54; INT KEW 10-28 09:54 to KEW 10-28 13:29; TRN KEW 10-28 13:29 to BLU 10-28 17:50. Engine shows TOD 8:45. | T26417839 | Fix in HF3 | HF3\_INTERIM |
| CMS-4402 | 2026-10-28 | 2 High | Crew desk | No extra rest after a long tour with a van ride | Rest only grows when time on duty passes 12 hours. Waiting and van time after the tour is left out. E210577 TRN BLU 10-25 02:40 to PTG 10-25 14:36; WTG PTG 10-25 14:36 to PTG 10-25 16:07; DHR PTG 10-25 16:07 to TOL 10-25 18:36. Engine gave 10:00 rest, available 10-26 04:36. | T26417250 | Fix in HF3 | HF3\_LIMBO\_REST |
| CMS-4415 | 2026-10-30 | 2 High | Operating Practices | Calls to crews on rest are not picked up | Timekeeping rang E213881 on rest at 10-25 18:52 to 19:00. Engine left availability at 10-25 22:24. Contact rows are in the feed and the engine skips them. | T26417208 | Fix in HF3 | HF3\_CONTACT |
| CMS-4430 | 2026-11-09 | 2 High | Operating Practices | Seventh day gets 48 hours, not 72 | Crew worked day six away from home and came back on day seven. E210763 DHT BUF 11-03 19:24 to BUF 11-03 20:08; TRN BUF 11-03 20:08 to TOL 11-04 02:53. Engine shows day 7, rest 48:00. | T26419053 | Fix in HF3 | HF3\_CONSEC7 |
| CMS-4459 | 2026-11-02 | 3 Medium | Crew Systems | Month-end tour all lands in the old month | Tours on duty at midnight 31 October put every minute in October. E204825 TRN GAL 10-31 19:47 to BLU 11-01 04:05. | T26418507 | Fix in HF3 | HF3\_MONTH\_SPLIT |
| CMS-4466 | 2026-11-05 | 1 Urgent | Crew desk | One bad record stops the whole batch | 5 Nov: segment for E217650 came twice, batch aborted every run from 11:45 until we took the second copy out at 13:20. 13 Nov: same thing, E206566, 18:00 to 19:10. 23 Nov: E204825, T26422650, TRN ends 08:54 but WTG starts 08:16. Not sorted yet: waiting on the conductor's time slip. Took the tour out … | T26422650 | Fix in HF3 | HF3\_TOLERANT |
| CMS-4471 | 2026-11-02 | 1 Urgent | Crew desk | Hours wrong over the clock change, and for crews that cross the time line | Engine takes one wall clock from the other. E215008 TRN BLU 10-31 22:44 to GAL 11-01 08:36: engine TOD 9:52. Added 12 Nov: not just the clock change. E208835 TRN FTW 11-10 13:10 to BLU 11-11 00:26: engine TOD 11:16, and that was over twelve. | T26418552, T26420344 | Fix in HF3 | HF3\_UTC |

## FS-CREW-014\_HOS\_engine\_RevF.docx

[Open the file](inputs/FS-CREW-014_HOS_engine_RevF.docx) · Word document, 41 KB

**Hours of Service Rules Engine**

Functional specification FS-CREW-014, revision F

| **Owner**                    | **Approved**                                     | **Applies to**                                  |
|------------------------------|--------------------------------------------------|-------------------------------------------------|
| Crew Systems (R. Montgomery) | Operating Practices (E. Woods), 24 February 2026 | Freight train and engine employees in class FRT |

#### 1 Purpose

This document says what the hours of service (HOS) engine must work out for each train employee and what it must publish to crew calling. It puts 49 U.S.C. 21103 and the railway's own readings of it into terms that can be programmed and tested. Where this document and a build of the engine disagree, this document is right.

Questions about what the law means go to Operating Practices. The readings below are settled for system purposes.

#### 2 How the engine runs

The duty feed is a rolling 30-day file. Tours are added when the crew ties up. Contacts are added when they are logged. The batch runs every 15 minutes, works out every tour in the feed again, and replaces the availability shown on the call board.

Time on duty for the month is held in a counters file. Each tour is added to the counters once, in the first batch after it is released. The counters file is the only place the running month total is kept.

Crew calling reads the published availability by column name and will let an employee be put on duty at or after that time. No later check is made. Pool crews pick up their next report time themselves on the voice line, so a call for duty is not a carrier contact and does not appear in the feed.

#### 3 Time

##### 3.1 Recorded times

Each time in the feed is wall time at the terminal named beside it. The indicator beside it is D for daylight time or S for standard time, set by the tie-up terminal from its own clock. The time and the indicator together fix the moment.

##### 3.2 Elapsed time

All durations are real elapsed minutes between two moments, whatever the clocks did in between and whichever side of the time line the employee was on.

##### 3.3 Precision

Times are worked out and published to the minute. Availability is not rounded.

##### 3.4 Calendar days and months

A calendar day or month is midnight to midnight by the clock at the terminal where the tour reported for duty.

#### 4 Activities

| **Code** | **Meaning**                                                     | **Counts as**                                                            |
|----------|-----------------------------------------------------------------|--------------------------------------------------------------------------|
| TRN      | Train service                                                   | On duty                                                                  |
| YRD      | Yard service                                                    | On duty                                                                  |
| DHT      | Deadhead to a duty assignment                                   | On duty                                                                  |
| OTH      | Other service for the railway, such as rules class or paperwork | On duty when the tour also has TRN, YRD or DHT. See 5.3 when it does not |
| INT      | Interim release                                                 | See 5.2                                                                  |
| WTG      | Waiting for deadhead transportation after duty                  | Limbo: neither on duty nor off duty                                      |
| DHR      | Deadhead from duty to final release                             | Limbo                                                                    |
| CNT      | Contact with an employee who is off duty                        | See 7.3 and 5.2                                                          |

#### 5 Tours and time on duty

5.1 A tour runs from the first segment's start to the last segment's end, which is the final release. Time on duty is the sum of on-duty segments in the tour. Time on duty over 12 hours is reported with status EXCESS.

5.2 An interim release is off duty, and is left out of every total, only when it is at a designated terminal (section 11) and the employee has at least 4 hours in it clear of any carrier contact. The 4 hours must be in one piece. Otherwise the whole interim is time on duty. A carrier contact here means the same as in 7.3.

5.3 A tour made up only of OTH has no time on duty and does not count as a day started under 7.4. Its minutes do count toward the month, and the employee needs 10 hours off after it.

#### 6 Total time

Total time for a tour is time on duty plus limbo time.

#### 7 Rest

7.1 After every tour the employee needs 10 consecutive hours off duty.

7.2 When total time is over 12 hours, the rest in 7.1 is made longer by the amount over 12 hours.

7.3 The rest in 7.1 and 7.2 must be undisturbed. If the railway contacts the employee before it is complete, it starts again from the end of the contact and the employee needs all of it, including any extra under 7.2. This applies to each contact in turn. Contacts started by the employee (init_by E) and emergency contacts (emerg Y) do not count.

7.4 When an employee has started an on-duty period on six or more consecutive calendar days:

- if the tour on the sixth day is released at the home terminal, the employee needs 48 hours off duty there;

- if it is released anywhere else, the employee may work a seventh day, and needs 72 hours off duty at the home terminal after it.

Two starts on one calendar day count as one day. A calendar day with no start sets the count back, and the next start is day one. The 48 and 72 hours run from final release and are not restarted by a contact.

7.5 Availability is the moment when every rest the employee needs is complete. A tour on the seventh day that is released away from home is put on hold by the crew desk and is outside the engine.

#### 8 Month

8.1 On-duty time, limbo time and OTH-only time all count toward the 276 hours an employee may work in a calendar month.

8.2 A tour that runs over the end of a month is split at midnight, and each part counts in its own month.

8.3 Once the total for the month of release reaches 276 hours, status is STOP and the employee is not available before 00:00 on the first of the next month. The check is made at each release.

8.4 The separate limit on limbo time in a month is watched by report HOS-LMB and is not part of this engine.

#### 9 Bad records

9.1 A record that repeats an earlier one in every field except rec_id is a resend. The later copy is ignored.

9.2 Segments in a tour that overlap, or that end at or before they start, cannot be settled by the engine. The employee is on HOLD from that tour on. No availability may be shown for an employee on HOLD, including one left over from an earlier tour, until the record is corrected.

#### 10 Published columns

| **Column**                  | **Content**                                                   |
|-----------------------------|---------------------------------------------------------------|
| tour_id, emp_id             | Keys from the feed                                            |
| report_local, report_term   | First segment start                                           |
| release_local, release_term | Final release                                                 |
| tod_min, limbo_min          | Time on duty and limbo time in minutes                        |
| day_no                      | Consecutive day count under 7.4                               |
| rest_req_min                | Rest needed from final release before any contact, in minutes |
| avail_local                 | Availability, wall time at the release terminal               |
| mtd_min                     | Month total for the month of release, in minutes              |
| status                      | OK, EXCESS or STOP                                            |

#### 11 Terminals

| **Code** | **Terminal**    | **Time zone**                | **Designated** |
|----------|-----------------|------------------------------|----------------|
| BLU      | Blue Island, IL | America/Chicago              | Yes            |
| GAL      | Galesburg, IL   | America/Chicago              | Yes            |
| CHM      | Champaign, IL   | America/Chicago              | Yes            |
| MKE      | Milwaukee, WI   | America/Chicago              | Yes            |
| KEW      | Kewanee, IL     | America/Chicago              | No             |
| PTG      | Portage, IN     | America/Chicago              | No             |
| JOL      | Joliet, IL      | America/Chicago              | No             |
| MDT      | Mendota, IL     | America/Chicago              | No             |
| TOL      | Toledo, OH      | America/New_York             | Yes            |
| BUF      | Buffalo, NY     | America/New_York             | Yes            |
| FTW      | Fort Wayne, IN  | America/Indiana/Indianapolis | Yes            |
| WAU      | Wauseon, OH     | America/New_York             | No             |
| GSH      | Goshen, IN      | America/Indiana/Indianapolis | No             |
| ERI      | Erie, PA        | America/New_York             | No             |

#### 12 Worked examples

| **Case** | **Tour**                                                                | **Result**                                                                         |
|----------|-------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| A        | YRD at BLU, 07:00 to 15:30. No contact.                                 | Time on duty 8:30. Available 01:30 next day.                                       |
| B        | TRN GAL 06:00 to KEW 16:30, WTG to 17:20, DHR to BLU 20:00.             | Time on duty 10:30, limbo 3:30, total 14:00. Rest 12:00. Available 08:00 next day. |
| C        | TRN BLU 08:00 to TOL 18:30, both S.                                     | Elapsed 9:30. Available 04:30 at TOL next day.                                     |
| D        | TRN BLU 05:30 to CHM 09:30, INT 4:20 with no contact, TRN to BLU 18:00. | Time on duty 8:10. Available 04:00 next day.                                       |

#### Revision history

| **Rev** | **Date**       | **Change**                                                                  |
|---------|----------------|-----------------------------------------------------------------------------|
| D       | 15 May 2023    | Section 8.4 moved to report HOS-LMB                                         |
| E       | 9 October 2024 | Section 2: batch interval from 60 to 15 minutes                             |
| F       | 1 March 2026   | Sections 5.2, 7.3 and 9.2 reworded after audit. Mendota added to section 11 |

## KRS-RN-742-3\_HF3\_release\_notes.pdf

[Open the file](inputs/KRS-RN-742-3_HF3_release_notes.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
KRS-RN-742-3   Kestner Rail Software, Inc.   Confidential to licensee
Page 1
CrewDesk HOS Rules Engine 7.4.2 HF3
Hotfix release notes. Document KRS-RN-742-3. 13 November 2026
Prepared for: Great Lakes Midland Railway (licence GLMR-0417). Prepared by: Andrew Foster, Product Support,
Kestner Rail Software
1. About this hotfix
HF3 replaces HF1 and HF2, which were not released to your site. It applies to build 7.4.2 only. It corrects seven
reported problems. Each correction is under its own switch, so a site can take them all at once or bring them in
one at a time.
2. What is corrected
Ticket
Switch
Correction
CMS-4471
HF3_UTC
Feed times are converted to UTC using the time zone of the terminal. Durations
are right over clock changes and between time zones. Availability is turned back
to wall time at the release terminal.
CMS-4388
HF3_INTERIM
An interim release counts as time on duty unless it is at a designated terminal
and at least 4 hours long.
CMS-4402
HF3_LIMBO_REST
Additional rest is based on time on duty plus limbo time.
CMS-4415
HF3_CONTACT
CNT rows are read. A carrier contact during rest restarts the rest. Repeat
contacts are followed. Employee and emergency contacts are ignored.
CMS-4459
HF3_MONTH_SPLIT
Tours over a month end are divided between the two months.
CMS-4430
HF3_CONSEC7
Seventh consecutive day carries 72 hours at home. The day count has been
moved to the same time line as the rest calculation.
CMS-4466
HF3_TOLERANT
A record that fails checking no longer stops the batch. It is set aside and the
batch goes on.
3. Files
File
Size
Action
hos_engine_742_hf3.py
14 KB
Replaces hos_engine_742.py. Change the file name in the scheduler
entry
hos_config.json
site
Add the switches section if you want any switch at N (section 4)
4. Switches
Switches go in the site config file. A switch that is missing is taken as Y, so a site that wants every correction does
not need to edit the file.
"switches": {
  "HF3_UTC": "Y",
  "HF3_INTERIM": "Y",
  ...
}
Kestner recommends all seven at Y. The switches do not depend on each other.

--- page 2 of 2 ---
KRS-RN-742-3   Kestner Rail Software, Inc.   Confidential to licensee
Page 2
5. Installing
1. Stop the HOS batch in the scheduler.
2. Copy hos_engine_742_hf3.py to the engine directory.
3. Edit the config file if needed.
4. Point the scheduler entry at the new file.
5. Start the batch and check the log for the build name and the line "batch complete".
The install takes about 10 minutes. The existing counters file is read as it stands and there is nothing to convert.
6. Backing out
Stop the batch, point the scheduler entry back to hos_engine_742.py and start the batch. There are no database
changes in this hotfix.
7. Interface changes
The results file has one new column, avail_ind (D or S), after avail_local. Programs that read the file by column
name are not affected.
8. Testing at Kestner
Unit suite: 212 cases, 212 passed. Each correction was tested against the example on its ticket. Python 3.9 to
3.13.
9. Known problems
None open at release.
10. Support
support@kestnerrail.com, reference KRS-742-3. The next planned hotfix for 7.4.2 is HF4, January 2027.
```

## RE\_CHG-26-1147\_HF3\_window\_and\_settings.eml

[Open the file](inputs/RE_CHG-26-1147_HF3_window_and_settings.eml) · email, 2 KB

```
From: Miguel Harvey <miguel.harvey@greatlakesmidland.com>
To: Rosemary Montgomery <rosemary.montgomery@greatlakesmidland.com>
Cc: Jeremy Diaz <jeremy.diaz@greatlakesmidland.com>
Date: Mon, 23 Nov 2026 17:22:08 -0600
Subject: RE: RE: CHG-26-1147 HF3 - window and settings

Rosemary,

Window details below. Evelyn and Andrew's notes are underneath.

- Wednesday 25 November, 22:00 to 23:30 Central. HOS batch is stopped for the
  whole window. Crew calling runs off the last board until it comes back.
- Config edits and data files can go in with the change as long as they are
  on the ticket by noon Wednesday.
- Holiday freeze starts 00:01 Thursday 26 November and lifts Tuesday
  8 December. Next window is Wednesday 9 December, same hours.
- During the freeze I can back a change out. I can't put a new one in.

Miguel Harvey
Release Management, Great Lakes Midland Railway


-----Original Message-----
From: Evelyn Padilla
Sent: Monday, November 23, 2026 4:10 PM
To: Miguel Harvey; Rosemary Montgomery
Subject: RE: CHG-26-1147 HF3 - window and settings

The one I want is 4466. The batch fell over again today with E204825 and we
were on paper for two and a half hours. If HF3 did nothing else I'd take it.

You asked what the desk can carry by hand. Working out one employee's rest on
paper is 15 to 20 minutes. Across the three shifts call it five a day on top
of normal work. More than that over Thanksgiving and I'm pulling callers off
the phones. I need the rule written down in a line or two that a caller can
follow, not a judgment call.

Evelyn Padilla
Director, Crew Management


-----Original Message-----
From: Andrew Foster <andrew.foster@kestnerrail.com>
Sent: Friday, November 20, 2026 11:35 AM
To: Miguel Harvey
Subject: RE: CHG-26-1147 HF3 - window and settings

Hi Miguel,

Answers to your three:

1. Settings. Leave the switches section out and you get all seven, which is
   what we recommend and what we expect sites to run. They are independent of
   each other, so nothing needs to be tested in pairs.
2. Back-out. Point the scheduler at the old file. No database changes.
3. Another build before your freeze? No. Next one is HF4 in January. If you
   find something, send it over with a way to reproduce it and we'll look at
   it for HF4.

Happy Thanksgiving when you get there,

Andrew Foster
Product Support, Kestner Rail Software
```

## UAT\_log\_CHG-26-1147.xlsx

[Open the file](inputs/UAT_log_CHG-26-1147.xlsx) · Excel workbook, 10 KB

**Sheet: Summary**

| Change | CHG-26-1147  CrewDesk HOS engine 7.4.2 HF3 |
|---|---|
| System | CrewDesk HOS rules engine, UAT (crewcall-u1) |
| Tester | Jeremy Diaz, Crew Systems |
| Tested | 16 to 19 November 2026 |
| UAT feed | Sanitised copy of production, releases 14 to 27 September 2026, 121 employees |
| Method | Each switch tested on its own against its ticket, the others at N, so a failure points at one fix |
| Cases run | 31 |
| Passed | 31 |
| Failed | 0 |
| Recommendation | Ready for production |
| Sign-off | J. Diaz 2026-11-19 |

**Sheet: Cases**

| Case | Ticket | What | Switches | Input | Expected | Actual | Result | By | Date |
|---|---|---|---|---|---|---|---|---|---|
| TC-01 | CMS-4471 | Tour over the November change | HF3\_UTC=Y, rest N | TRN BLU 10/31 22:00 to GAL 11/01 08:00 | TOD 11:00, avail 11-01 18:00 GAL | TOD 11:00, avail 11-01 18:00 GAL | PASS | J. Diaz | 2026-11-16 |
| TC-02 | CMS-4471 | Rest over the November change | HF3\_UTC=Y, rest N | YRD BLU 10/31 13:00 to 21:30 | TOD 8:30, avail 11-01 06:30 BLU | TOD 8:30, avail 11-01 06:30 BLU | PASS | J. Diaz | 2026-11-16 |
| TC-03 | CMS-4471 | Westbound across the line | HF3\_UTC=Y, rest N | TRN TOL 09/15 06:00 to BLU 14:10 | TOD 9:10, avail 09-16 00:10 BLU | TOD 9:10, avail 09-16 00:10 BLU | PASS | J. Diaz | 2026-11-16 |
| TC-04 | CMS-4471 | Eastbound across the line | HF3\_UTC=Y, rest N | TRN BLU 09/16 06:00 to TOL 16:10 | TOD 9:10, avail 09-17 02:10 TOL | TOD 9:10, avail 09-17 02:10 TOL | PASS | J. Diaz | 2026-11-16 |
| TC-05 | CMS-4471 | Tour over the March change | HF3\_UTC=Y, rest N | TRN BLU 03/13/27 22:00 to GAL 03/14/27 08:00 | TOD 9:00, avail 03-14 18:00 GAL | TOD 9:00, avail 03-14 18:00 GAL | PASS | J. Diaz | 2026-11-16 |
| TC-06 | CMS-4388 | Interim 3:10, not designated | HF3\_INTERIM=Y, rest N | TRN 4:00, INT 3:10 at KEW, TRN 4:00 | TOD 11:10, avail 09-18 03:10 BLU | TOD 11:10, avail 09-18 03:10 BLU | PASS | J. Diaz | 2026-11-16 |
| TC-07 | CMS-4388 | Interim 4:30, designated | HF3\_INTERIM=Y, rest N | TRN 4:00, INT 4:30 at CHM, TRN 4:00 | TOD 8:00, avail 09-18 04:30 BLU | TOD 8:00, avail 09-18 04:30 BLU | PASS | J. Diaz | 2026-11-16 |
| TC-08 | CMS-4388 | Interim 3:59, designated | HF3\_INTERIM=Y, rest N | TRN 4:00, INT 3:59 at CHM, TRN 4:00 | TOD 11:59, avail 09-18 03:59 BLU | TOD 11:59, avail 09-18 03:59 BLU | PASS | J. Diaz | 2026-11-16 |
| TC-09 | CMS-4388 | Interim 4:00, designated | HF3\_INTERIM=Y, rest N | TRN 4:00, INT 4:00 at CHM, TRN 4:00 | TOD 8:00, avail 09-18 04:00 BLU | TOD 8:00, avail 09-18 04:00 BLU | PASS | J. Diaz | 2026-11-16 |
| TC-10 | CMS-4402 | 11:00 duty + 2:30 limbo | HF3\_LIMBO\_REST=Y, rest N | TRN 11:00, WTG 1:00, DHR 1:30 | rest 11:30, avail 09-19 07:00 | rest 11:30, avail 09-19 07:00 | PASS | J. Diaz | 2026-11-17 |
| TC-11 | CMS-4402 | 12:00 on the nose, no limbo | HF3\_LIMBO\_REST=Y, rest N | TRN 12:00, WTG 0:00, DHR 0:00 | rest 10:00, avail 09-19 04:00 | rest 10:00, avail 09-19 04:00 | PASS | J. Diaz | 2026-11-17 |
| TC-12 | CMS-4402 | 9:00 duty + 2:00 limbo | HF3\_LIMBO\_REST=Y, rest N | TRN 9:00, WTG 0:30, DHR 1:30 | rest 10:00, avail 09-19 03:00 | rest 10:00, avail 09-19 03:00 | PASS | J. Diaz | 2026-11-17 |
| TC-13 | CMS-4402 | 12:20 duty + 1:40 limbo | HF3\_LIMBO\_REST=Y, rest N | TRN 12:20, WTG 0:00, DHR 1:40 | rest 12:00, avail 09-19 08:00 | rest 12:00, avail 09-19 08:00 | PASS | J. Diaz | 2026-11-17 |
| TC-14 | CMS-4415 | Carrier call 3 h into rest | HF3\_CONTACT=Y, rest N | YRD 07:00 to 16:00, call 19:00 to 19:05 | avail 09-22 05:05 | avail 09-22 05:05 | PASS | J. Diaz | 2026-11-17 |
| TC-15 | CMS-4415 | Two carrier calls | HF3\_CONTACT=Y, rest N | as TC-14 plus call 23:10 to 23:14 | avail 09-22 09:14 | avail 09-22 09:14 | PASS | J. Diaz | 2026-11-17 |
| TC-16 | CMS-4415 | Employee rings in | HF3\_CONTACT=Y, rest N | as TC-14, started by employee | avail 09-22 02:00 | avail 09-22 02:00 | PASS | J. Diaz | 2026-11-17 |
| TC-17 | CMS-4415 | Emergency call | HF3\_CONTACT=Y, rest N | as TC-14, emergency = Y | avail 09-22 02:00 | avail 09-22 02:00 | PASS | J. Diaz | 2026-11-17 |
| TC-18 | CMS-4415 | Carrier call after rest is up | HF3\_CONTACT=Y, rest N | call 09/22 02:30 to 02:33 | avail 09-22 02:00 | avail 09-22 02:00 | PASS | J. Diaz | 2026-11-17 |
| TC-19 | CMS-4459 | Tour over midnight at month end | HF3\_MONTH\_SPLIT=Y, rest N | YRD BLU 09/30 20:00 to 10/01 05:00 | 2026-09 4:00, 2026-10 5:00 | 2026-09 4:00, 2026-10 5:00 | PASS | J. Diaz | 2026-11-18 |
| TC-20 | CMS-4459 | Tour ends on midnight | HF3\_MONTH\_SPLIT=Y, rest N | YRD BLU 09/30 15:00 to 10/01 00:00 | 2026-09 9:00 | 2026-09 9:00 | PASS | J. Diaz | 2026-11-18 |
| TC-21 | CMS-4459 | Tour inside the month | HF3\_MONTH\_SPLIT=Y, rest N | YRD BLU 09/22 07:00 to 15:30 | 2026-09 8:30 | 2026-09 8:30 | PASS | J. Diaz | 2026-11-18 |
| TC-22 | CMS-4430 | Sixth day, home | HF3\_CONSEC7=Y, rest N | six 08:00 starts 09/08 to 09/13, ends BLU | day 6, rest 48:00 | day 6, rest 48:00 | PASS | J. Diaz | 2026-11-18 |
| TC-23 | CMS-4430 | Sixth day, away | HF3\_CONSEC7=Y, rest N | as above, ends GAL | day 6, rest 10:00 | day 6, rest 10:00 | PASS | J. Diaz | 2026-11-18 |
| TC-24 | CMS-4430 | Seventh day, home | HF3\_CONSEC7=Y, rest N | day 6 ends GAL, day 7 back to BLU | day 7, rest 72:00 | day 7, rest 72:00 | PASS | J. Diaz | 2026-11-18 |
| TC-25 | CMS-4430 | Day off breaks the count | HF3\_CONSEC7=Y, rest N | six starts, 09/11 off | day 3, rest 10:00 | day 3, rest 10:00 | PASS | J. Diaz | 2026-11-18 |
| TC-26 | CMS-4466 | Resent segment in feed | HF3\_TOLERANT=Y, rest N | UAT feed plus one segment sent twice | batch completes, no ERROR line in log | batch completes, no ERROR line in log | PASS | J. Diaz | 2026-11-19 |
| TC-27 | CMS-4466 | Overlapping segments in feed | HF3\_TOLERANT=Y, rest N | UAT feed plus one tour with WTG starting before TRN ends | batch completes, no ERROR line in log | batch completes, no ERROR line in log | PASS | J. Diaz | 2026-11-19 |
| TC-28 | CMS-4466 | Clean feed | HF3\_TOLERANT=Y, rest N | UAT feed as is | batch completes, no ERROR line in log | batch completes, no ERROR line in log | PASS | J. Diaz | 2026-11-19 |
| TC-29 | General | Volume run, everything on | all seven Y | UAT feed 09/14 to 09/27 (two resent segments left in) | batch completes inside 60 s, no ERROR line in log | batch completes inside 60 s, no ERROR line in log | PASS | J. Diaz | 2026-11-19 |
| TC-30 | General | Reads the 7.4.2 counters file | all seven N | UAT counters from 7.4.2, E204553 | MTD 96:24 before and after | MTD 96:24 before and after | PASS | J. Diaz | 2026-11-17 |
| TC-31 | General | Back-out | n/a | put hos\_engine\_742.py back, restart | starts, log shows build 7.4.2 | starts, log shows build 7.4.2 | PASS | J. Diaz | 2026-11-16 |

**Sheet: Run log**

| Time | Line | Case |
|---|---|---|
| 2026-11-16 09:12:40 | HOS engine 7.4.2-HF3 site GLMR-UAT | TC-01 |
| 2026-11-16 14:51:07 | HOS engine 7.4.2 site GLMR-UAT | TC-31 back-out |
| 2026-11-16 14:58:33 | HOS engine 7.4.2-HF3 site GLMR-UAT | HF3 put back |
| 2026-11-17 10:20:11 | HOS engine 7.4.2-HF3 site GLMR-UAT | TC-30 |
| 2026-11-17 10:20:13 | batch complete: 1872 tours read, 1872 results written | TC-30 |
| 2026-11-19 09:40:02 | HOS engine 7.4.2-HF3 site GLMR-UAT | TC-26 |
| 2026-11-19 09:40:04 | batch complete: 1872 tours read, 1871 results written | TC-26 |
| 2026-11-19 09:47:55 | HOS engine 7.4.2-HF3 site GLMR-UAT | TC-27 |
| 2026-11-19 09:47:57 | batch complete: 1873 tours read, 1872 results written | TC-27 |
| 2026-11-19 09:55:30 | HOS engine 7.4.2-HF3 site GLMR-UAT | TC-28 |
| 2026-11-19 09:55:32 | batch complete: 1872 tours read, 1872 results written | TC-28 |
| 2026-11-19 10:31:18 | HOS engine 7.4.2-HF3 site GLMR-UAT | TC-29 |
| 2026-11-19 10:31:21 | batch complete: 1872 tours read, 1870 results written | TC-29 |

## counters\_2026-11-23.csv

[Open the file](inputs/counters_2026-11-23.csv) · CSV table, 6 KB

| emp\_id | period | mtd\_hours |
|---|---|---|
| E204102 | 2026-11 | 183.68 |
| E204178 | 2026-11 | 135.73 |
| E204246 | 2026-11 | 161.78 |
| E204281 | 2026-11 | 178.67 |
| E204303 | 2026-11 | 159.98 |
| E204322 | 2026-11 | 172.40 |
| E204324 | 2026-11 | 172.82 |
| E204382 | 2026-11 | 161.28 |
| E204414 | 2026-11 | 167.80 |
| E204417 | 2026-11 | 200.75 |
| E204469 | 2026-11 | 149.93 |
| E204553 | 2026-11 | 131.78 |
| E204567 | 2026-11 | 193.35 |
| E204593 | 2026-11 | 180.12 |
| E204776 | 2026-11 | 167.13 |
| E204813 | 2026-11 | 149.40 |
| E204825 | 2026-11 | 157.10 |
| E204946 | 2026-11 | 147.57 |
| E205031 | 2026-11 | 179.27 |
| E205041 | 2026-11 | 158.73 |
| E205055 | 2026-11 | 195.22 |
| E205229 | 2026-11 | 184.12 |
| E205457 | 2026-11 | 135.73 |
| E205492 | 2026-11 | 134.28 |
| E205501 | 2026-11 | 141.30 |
| E205615 | 2026-11 | 114.13 |
| E205723 | 2026-11 | 176.67 |
| E205786 | 2026-11 | 141.33 |
| E205789 | 2026-11 | 188.00 |
| E205927 | 2026-11 | 166.58 |
| E205975 | 2026-11 | 155.63 |
| E206003 | 2026-11 | 202.83 |
| E206018 | 2026-11 | 139.78 |
| E206157 | 2026-11 | 180.80 |
| E206159 | 2026-11 | 174.62 |
| E206176 | 2026-11 | 170.20 |
| E206179 | 2026-11 | 140.78 |
| E206185 | 2026-11 | 160.28 |
| E206253 | 2026-11 | 178.47 |
| E206566 | 2026-11 | 193.77 |
| E206686 | 2026-11 | 179.73 |
| E206704 | 2026-11 | 182.48 |
| E206773 | 2026-11 | 158.45 |
| E206787 | 2026-11 | 144.10 |
| E206801 | 2026-11 | 150.83 |
| E206868 | 2026-11 | 181.03 |
| E206900 | 2026-11 | 143.90 |
| E206904 | 2026-11 | 144.22 |
| E206967 | 2026-11 | 167.98 |
| E206976 | 2026-11 | 179.20 |
| E207050 | 2026-11 | 124.40 |
| E207067 | 2026-11 | 179.40 |
| E207200 | 2026-11 | 169.18 |
| E207402 | 2026-11 | 181.08 |
| E207425 | 2026-11 | 136.67 |
| E207480 | 2026-11 | 201.28 |
| E207538 | 2026-11 | 175.83 |
| E207560 | 2026-11 | 153.67 |
| E207591 | 2026-11 | 168.72 |

… (197 more rows in the original file)

## crew\_roster.csv

[Open the file](inputs/crew_roster.csv) · CSV table, 6 KB

| emp\_id | craft | home\_term | pool | hos\_class |
|---|---|---|---|---|
| E204102 | CON | BLU | BT | FRT |
| E204178 | SWM | GAL | Y-GAL | FRT |
| E204246 | ENG | TOL | TB | FRT |
| E204281 | CON | TOL | TB | FRT |
| E204303 | ENG | GAL | GB | FRT |
| E204322 | ENG | BLU | BT | FRT |
| E204324 | ENG | GAL | GB | FRT |
| E204382 | ENG | BLU | BF | FRT |
| E204414 | ENG | TOL | TB | FRT |
| E204417 | ENG | GAL | GB | FRT |
| E204469 | CON | BLU | BF | FRT |
| E204553 | SWM | TOL | Y-TOL | FRT |
| E204567 | CON | BLU | BT | FRT |
| E204593 | ENG | BLU | BT | FRT |
| E204776 | CON | TOL | L-WAU | FRT |
| E204813 | SWM | BLU | Y-BLU | FRT |
| E204825 | ENG | GAL | GB | FRT |
| E204946 | FOR | GAL | Y-GAL | FRT |
| E205031 | CON | TOL | TB | FRT |
| E205041 | CON | TOL | TU | FRT |
| E205055 | CON | GAL | GB | FRT |
| E205229 | CON | TOL | TB | FRT |
| E205457 | FOR | BLU | Y-BLU | FRT |
| E205492 | FOR | BLU | Y-BLU | FRT |
| E205501 | CON | GAL | GB | FRT |
| E205615 | ENG | BLU | L-KEW | FRT |
| E205723 | CON | GAL | GB | FRT |
| E205786 | CON | TOL | TU | FRT |
| E205789 | ENG | TOL | TB | FRT |
| E205927 | ENG | TOL | L-WAU | FRT |
| E205975 | ENG | TOL | TU | FRT |
| E206003 | ENG | BLU | BT | FRT |
| E206018 | FOR | BLU | Y-BLU | FRT |
| E206157 | CON | GAL | GB | FRT |
| E206159 | CON | BLU | BT | FRT |
| E206176 | CON | BLU | BF | FRT |
| E206179 | SWM | BLU | Y-BLU | FRT |
| E206185 | CON | BLU | BF | FRT |
| E206253 | CON | GAL | GB | FRT |
| E206566 | CON | TOL | TU | FRT |
| E206686 | CON | TOL | TU | FRT |
| E206704 | ENG | GAL | GB | FRT |
| E206773 | CON | TOL | TU | FRT |
| E206787 | CON | BLU | L-KEW | FRT |
| E206801 | FOR | TOL | Y-TOL | FRT |
| E206868 | ENG | BLU | BT | FRT |
| E206900 | CON | BLU | BF | FRT |
| E206904 | SWM | GAL | Y-GAL | FRT |
| E206967 | ENG | BLU | BF | FRT |
| E206976 | ENG | GAL | GB | FRT |
| E207050 | SWM | TOL | Y-TOL | FRT |
| E207067 | CON | BLU | BT | FRT |
| E207200 | CON | BLU | BT | FRT |
| E207402 | ENG | TOL | TU | FRT |
| E207425 | CON | GAL | L-CHM | FRT |
| E207480 | CON | BLU | BT | FRT |
| E207538 | CON | BLU | BF | FRT |
| E207560 | SWM | BLU | Y-BLU | FRT |
| E207591 | ENG | BLU | BF | FRT |

… (197 more rows in the original file)

## duty\_feed\_2026-10-25\_2026-11-23.csv

[Open the file](inputs/duty_feed_2026-10-25_2026-11-23.csv) · CSV table, 897 KB

| rec\_id | emp\_id | tour\_id | seq | act | start\_local | start\_ind | start\_term | end\_local | end\_ind | end\_term | job\_symbol | init\_by | emerg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 88214505 | E208395 | T26417203 | 1 | TRN | 2026-10-25 02:13 | D | TOL | 2026-10-25 08:27 | D | BLU | Q378 |   |   |
| 88214506 | E217683 | T26417204 | 1 | TRN | 2026-10-25 00:30 | D | BLU | 2026-10-25 04:02 | D | KEW | L-311 |   |   |
| 88214507 | E217683 | T26417204 | 2 | INT | 2026-10-25 04:02 | D | KEW | 2026-10-25 05:46 | D | KEW | L-311 |   |   |
| 88214508 | E217683 | T26417204 | 3 | TRN | 2026-10-25 05:46 | D | KEW | 2026-10-25 09:13 | D | BLU | L-311 |   |   |
| 88214509 | E206157 | T26417205 | 1 | TRN | 2026-10-25 00:28 | D | GAL | 2026-10-25 09:29 | D | KEW | Q239 |   |   |
| 88214510 | E206157 | T26417205 | 2 | WTG | 2026-10-25 09:29 | D | KEW | 2026-10-25 09:41 | D | KEW | Q239 |   |   |
| 88214517 | E206157 | T26417205 | 3 | DHR | 2026-10-25 09:41 | D | KEW | 2026-10-25 10:55 | D | BLU | Q239 |   |   |
| 88214518 | E206900 | T26417206 | 1 | TRN | 2026-10-25 01:44 | D | BLU | 2026-10-25 11:58 | D | FTW | K149 |   |   |
| 88214519 | E217572 | T26417207 | 1 | TRN | 2026-10-25 05:00 | D | BLU | 2026-10-25 12:10 | D | FTW | K162 |   |   |
| 88214520 | E213881 | T26417208 | 1 | TRN | 2026-10-25 02:28 | D | TOL | 2026-10-25 12:24 | D | BUF | X134 |   |   |
| 88214521 | E219057 | T26417209 | 1 | TRN | 2026-10-25 01:51 | D | TOL | 2026-10-25 11:26 | D | BLU | Q140 |   |   |
| 88214522 | E216156 | T26417210 | 1 | TRN | 2026-10-25 01:21 | D | BLU | 2026-10-25 12:28 | D | FTW | K294 |   |   |
| 88214529 | E210422 | T26417211 | 1 | TRN | 2026-10-25 01:30 | D | GAL | 2026-10-25 12:04 | D | BLU | Q189 |   |   |
| 88214530 | E219656 | T26417212 | 1 | TRN | 2026-10-25 03:37 | D | BLU | 2026-10-25 13:16 | D | TOL | M246 |   |   |
| 88214531 | E205927 | T26417213 | 1 | TRN | 2026-10-25 01:19 | D | TOL | 2026-10-25 05:34 | D | WAU | L-722 |   |   |
| 88214534 | E205927 | T26417213 | 2 | INT | 2026-10-25 05:34 | D | WAU | 2026-10-25 09:23 | D | WAU | L-722 |   |   |
| 88214535 | E205927 | T26417213 | 3 | TRN | 2026-10-25 09:23 | D | WAU | 2026-10-25 13:20 | D | TOL | L-722 |   |   |
| 88214537 | E215647 | T26417214 | 1 | TRN | 2026-10-25 03:12 | D | TOL | 2026-10-25 12:06 | D | ERI | X250 |   |   |
| 88214539 | E215647 | T26417214 | 2 | DHR | 2026-10-25 12:06 | D | ERI | 2026-10-25 13:24 | D | BUF | X250 |   |   |
| 88214540 | E208835 | T26417215 | 1 | TRN | 2026-10-25 02:41 | D | BLU | 2026-10-25 14:04 | D | FTW | K315 |   |   |
| 88214541 | E216815 | T26417216 | 1 | TRN | 2026-10-25 04:25 | D | GAL | 2026-10-25 13:19 | D | BLU | Q378 |   |   |
| 88214542 | E219274 | T26417217 | 1 | TRN | 2026-10-25 07:01 | D | TOL | 2026-10-25 13:57 | D | BLU | Q169 |   |   |
| 88214549 | E210145 | T26417218 | 1 | YRD | 2026-10-25 06:59 | D | TOL | 2026-10-25 15:00 | D | TOL | TOLY05 |   |   |
| 88214550 | E206566 | T26417219 | 1 | TRN | 2026-10-25 03:52 | D | TOL | 2026-10-25 13:40 | D | ERI | X130 |   |   |
| 88214551 | E206566 | T26417219 | 2 | DHR | 2026-10-25 13:40 | D | ERI | 2026-10-25 15:01 | D | BUF | X130 |   |   |
| 88214552 | E209154 | T26417220 | 1 | TRN | 2026-10-25 05:54 | D | BLU | 2026-10-25 15:17 | D | TOL | M161 |   |   |
| 88214553 | E214139 | T26417221 | 1 | YRD | 2026-10-25 07:00 | D | TOL | 2026-10-25 15:28 | D | TOL | TOLY03 |   |   |
| 88214554 | E216545 | T26417222 | 1 | TRN | 2026-10-25 05:54 | D | TOL | 2026-10-25 09:18 | D | WAU | L-723 |   |   |
| 88214555 | E216545 | T26417222 | 2 | INT | 2026-10-25 09:18 | D | WAU | 2026-10-25 12:14 | D | WAU | L-723 |   |   |
| 88214562 | E216545 | T26417222 | 3 | TRN | 2026-10-25 12:14 | D | WAU | 2026-10-25 15:34 | D | TOL | L-723 |   |   |
| 88214563 | E210654 | T26417223 | 1 | TRN | 2026-10-25 06:37 | D | TOL | 2026-10-25 15:42 | D | BUF | X206 |   |   |
| 88214564 | E210755 | T26417224 | 1 | TRN | 2026-10-25 01:16 | D | TOL | 2026-10-25 12:23 | D | ERI | X139 |   |   |
| 88214565 | E210755 | T26417224 | 2 | WTG | 2026-10-25 12:23 | D | ERI | 2026-10-25 13:09 | D | ERI | X139 |   |   |
| 88214567 | E210755 | T26417224 | 3 | DHR | 2026-10-25 13:09 | D | ERI | 2026-10-25 15:45 | D | BUF | X139 |   |   |
| 88214568 | E205786 | T26417225 | 1 | TRN | 2026-10-25 05:45 | D | TOL | 2026-10-25 15:55 | D | BUF | X304 |   |   |
| 88214569 | E206787 | T26417226 | 1 | TRN | 2026-10-25 01:29 | D | BLU | 2026-10-25 05:40 | D | KEW | L-311 |   |   |
| 88214576 | E206787 | T26417226 | 2 | INT | 2026-10-25 05:40 | D | KEW | 2026-10-25 08:54 | D | KEW | L-311 |   |   |
| 88214577 | E206787 | T26417226 | 3 | TRN | 2026-10-25 08:54 | D | KEW | 2026-10-25 12:41 | D | KEW | L-311 |   |   |
| 88214578 | E206787 | T26417226 | 4 | WTG | 2026-10-25 12:41 | D | KEW | 2026-10-25 13:17 | D | KEW | L-311 |   |   |
| 88214579 | E206787 | T26417226 | 5 | DHR | 2026-10-25 13:17 | D | KEW | 2026-10-25 14:58 | D | BLU | L-311 |   |   |
| 88214586 | E218786 | T26417227 | 1 | TRN | 2026-10-25 07:14 | D | TOL | 2026-10-25 10:47 | D | WAU | L-723 |   |   |
| 88214587 | E218786 | T26417227 | 2 | INT | 2026-10-25 10:47 | D | WAU | 2026-10-25 12:27 | D | WAU | L-723 |   |   |
| 88214589 | E218786 | T26417227 | 3 | TRN | 2026-10-25 12:27 | D | WAU | 2026-10-25 15:58 | D | TOL | L-723 |   |   |
| 88214590 | E214910 | T26417228 | 1 | TRN | 2026-10-25 03:16 | D | BLU | 2026-10-25 12:07 | D | PTG | M363 |   |   |
| 88214593 | E214910 | T26417228 | 2 | WTG | 2026-10-25 12:07 | D | PTG | 2026-10-25 13:25 | D | PTG | M363 |   |   |
| 88214594 | E214910 | T26417228 | 3 | DHR | 2026-10-25 13:25 | D | PTG | 2026-10-25 16:05 | D | TOL | M363 |   |   |
| 88214595 | E207850 | T26417229 | 1 | TRN | 2026-10-25 03:06 | D | BLU | 2026-10-25 12:57 | D | GSH | M171 |   |   |
| 88214602 | E207850 | T26417229 | 2 | WTG | 2026-10-25 12:57 | D | GSH | 2026-10-25 14:14 | D | GSH | M171 |   |   |
| 88214605 | E207850 | T26417229 | 3 | DHR | 2026-10-25 14:14 | D | GSH | 2026-10-25 16:08 | D | TOL | M171 |   |   |
| 88214606 | E211199 | T26417230 | 1 | YRD | 2026-10-25 06:59 | D | BLU | 2026-10-25 15:23 | D | BLU | BLUY06 |   |   |
| 88214609 | E206904 | T26417231 | 1 | YRD | 2026-10-25 07:30 | D | GAL | 2026-10-25 15:24 | D | GAL | GALY04 |   |   |
| 88214610 | E208070 | T26417232 | 1 | TRN | 2026-10-25 01:45 | D | BLU | 2026-10-25 14:14 | D | PTG | M142 |   |   |
| 88214611 | E208070 | T26417232 | 2 | DHR | 2026-10-25 14:14 | D | PTG | 2026-10-25 16:35 | D | TOL | M142 |   |   |
| 88214612 | E217792 | T26417233 | 1 | TRN | 2026-10-25 02:10 | D | BLU | 2026-10-25 13:04 | D | PTG | K313 |   |   |
| 88214619 | E217792 | T26417233 | 2 | DHR | 2026-10-25 13:04 | D | PTG | 2026-10-25 16:35 | D | FTW | K313 |   |   |
| 88214620 | E212834 | T26417234 | 1 | YRD | 2026-10-25 07:00 | D | TOL | 2026-10-25 16:09 | D | TOL | TOLY03 |   |   |
| 88214622 | E212834 | T26417234 | 2 | OTH | 2026-10-25 16:09 | D | TOL | 2026-10-25 16:56 | D | TOL | TOLY03 |   |   |
| 88214625 | E213683 | T26417235 | 1 | YRD | 2026-10-25 07:00 | D | BLU | 2026-10-25 15:57 | D | BLU | BLUY06 |   |   |
| 88214626 | E214293 | T26417236 | 1 | TRN | 2026-10-25 06:12 | D | BLU | 2026-10-25 16:57 | D | FTW | K166 |   |   |

… (10,474 more rows in the original file)

## hos\_config\_prod.json

[Open the file](inputs/hos_config_prod.json) · JSON data, 1 KB

```
{
 "site": "GLMR-PROD",
 "updated": "2026-06-11",
 "terminals": {
  "BLU": {
   "name": "Blue Island, IL",
   "tz": "America/Chicago",
   "designated": true
  },
  "GAL": {
   "name": "Galesburg, IL",
   "tz": "America/Chicago",
   "designated": true
  },
  "CHM": {
   "name": "Champaign, IL",
   "tz": "America/Chicago",
   "designated": true
  },
  "MKE": {
   "name": "Milwaukee, WI",
   "tz": "America/Chicago",
   "designated": true
  },
  "KEW": {
   "name": "Kewanee, IL",
   "tz": "America/Chicago",
   "designated": false
  },
  "PTG": {
   "name": "Portage, IN",
   "tz": "America/Chicago",
   "designated": false
  },
  "JOL": {
   "name": "Joliet, IL",
   "tz": "America/Chicago",
   "designated": false
  },
  "MDT": {
   "name": "Mendota, IL",
   "tz": "America/Chicago",
   "designated": false
  },
  "TOL": {
   "name": "Toledo, OH",
   "tz": "America/New_York",
   "designated": true
  },
  "BUF": {
   "name": "Buffalo, NY",
   "tz": "America/New_York",
   "designated": true
  },
  "FTW": {
   "name": "Fort Wayne, IN",
   "tz": "America/Indiana/Indianapolis",
   "designated": true
  },
  "WAU": {
   "name": "Wauseon, OH",
   "tz": "America/New_York",
   "designated": false
  },
  "GSH": {
   "name": "Goshen, IN",
   "tz": "America/Indiana/Indianapolis",
   "designated": false
  },
  "ERI": {
   "name": "Erie, PA",
   "tz": "America/New_York",
   "designated": false
  }
 },
 "call_board": {
  "host": "crewcall-p1",
  "drop_dir": "/crewdesk/out",
  "poll_sec": 60
 }
}
```

## hos\_config\_uat.json

[Open the file](inputs/hos_config_uat.json) · JSON data, 2 KB

```
{
 "site": "GLMR-UAT",
 "updated": "2026-11-19",
 "terminals": {
  "BLU": {
   "name": "Blue Island, IL",
   "tz": "America/Chicago",
   "designated": true
  },
  "GAL": {
   "name": "Galesburg, IL",
   "tz": "America/Chicago",
   "designated": true
  },
  "CHM": {
   "name": "Champaign, IL",
   "tz": "America/Chicago",
   "designated": true
  },
  "MKE": {
   "name": "Milwaukee, WI",
   "tz": "America/Chicago",
   "designated": true
  },
  "KEW": {
   "name": "Kewanee, IL",
   "tz": "America/Chicago",
   "designated": false
  },
  "PTG": {
   "name": "Portage, IN",
   "tz": "America/Chicago",
   "designated": false
  },
  "JOL": {
   "name": "Joliet, IL",
   "tz": "America/Chicago",
   "designated": false
  },
  "MDT": {
   "name": "Mendota, IL",
   "tz": "America/Chicago",
   "designated": false
  },
  "TOL": {
   "name": "Toledo, OH",
   "tz": "America/New_York",
   "designated": true
  },
  "BUF": {
   "name": "Buffalo, NY",
   "tz": "America/New_York",
   "designated": true
  },
  "FTW": {
   "name": "Fort Wayne, IN",
   "tz": "America/Indiana/Indianapolis",
   "designated": true
  },
  "WAU": {
   "name": "Wauseon, OH",
   "tz": "America/New_York",
   "designated": false
  },
  "GSH": {
   "name": "Goshen, IN",
   "tz": "America/Indiana/Indianapolis",
   "designated": false
  },
  "ERI": {
   "name": "Erie, PA",
   "tz": "America/New_York",
   "designated": false
  }
 },
 "call_board": {
  "host": "crewcall-u1",
  "drop_dir": "/crewdesk_uat/out",
  "poll_sec": 60
 },
 "avail_snap_min": 1,
 "switches": {
  "HF3_UTC": "N",
  "HF3_INTERIM": "N",
  "HF3_LIMBO_REST": "N",
  "HF3_CONTACT": "N",
  "HF3_MONTH_SPLIT": "N",
  "HF3_CONSEC7": "N",
  "HF3_TOLERANT": "Y"
 }
}
```

## hos\_engine\_742.py

[Open the file](inputs/hos_engine_742.py) · Python code, 9 KB

```
#!/usr/bin/env python3
"""
CrewDesk HOS rules engine                              build 7.4.2
Kestner Rail Software, Inc.        Licensed to Great Lakes Midland Railway
Rule source is supplied readable under section 9 of the licence (audit).

Reads the duty feed, works out time on duty, limbo time, the rest each
employee needs after every tour, and the earliest time the employee may be
put back on duty.  Crew calling reads "avail_local" and nothing else.

    python hos_engine_742.py --config hos_config.json --roster crew_roster.csv
        --events duty_feed.csv --counters counters.csv
        [--since "2026-11-24 00:00"] --out results.csv

--since   only tours released at or after this time are added to the month
          counters.  Every tour in the feed is worked out again and reported
          on every run.  Leave it off and every tour is added.
--counters is read at start and rewritten at the end of a good run.
"""
import argparse
import csv
import json
import logging
import os
import sys
from datetime import datetime, timedelta

BUILD = "7.4.2"
log = logging.getLogger("hos")

REST_BASE = 600          # 10 h
DUTY_LIMIT = 720         # 12 h
REST_SIXTH = 2880        # 48 h
MONTH_CAP = 276 * 60

COVERED = ("TRN", "YRD", "DHT")
LIMBO = ("WTG", "DHR")
FMT = "%Y-%m-%d %H:%M"

RESULT_COLS = ["tour_id", "emp_id", "report_local", "report_term",
               "release_local", "release_term", "tod_min", "limbo_min",
               "day_no", "rest_req_min", "avail_local", "mtd_min", "status"]


class HOSDataError(Exception):
    pass


def minutes(a, b):
    return int((b - a).total_seconds() // 60)


def first_of_next_month(d):
    return datetime(d.year + (d.month == 12), d.month % 12 + 1, 1)


class Seg:
    def __init__(self, row):
        self.rec_id = row["rec_id"]
        self.seq = int(row["seq"])
        self.act = row["act"]
        self.start_term = row["start_term"]
        self.end_term = row["end_term"]
        self.start_local = datetime.strptime(row["start_local"], FMT)
        self.end_local = datetime.strptime(row["end_local"], FMT)
        self.start = self.start_local
        self.end = self.end_local


class Tour:
    def __init__(self, emp_id, tour_id, segs):
        self.emp_id = emp_id
        self.tour_id = tour_id
        self.segs = sorted(segs, key=lambda s: (s.seq, s.rec_id))
        first, last = self.segs[0], self.segs[-1]
        self.start, self.end = first.start, last.end
        self.report_local, self.report_term = first.start_local, first.start_term
        self.release_local, self.release_term = last.end_local, last.end_term
        self.covered = any(s.act in COVERED for s in self.segs)

    def check(self):
        prev = None
        for s in self.segs:
            if s.end <= s.start:
                raise HOSDataError("tour %s rec %s: end not after start"
                                   % (self.tour_id, s.rec_id))
            if prev is not None and s.start < prev.end:
                raise HOSDataError("tour %s rec %s: overlaps rec %s"
                                   % (self.tour_id, s.rec_id, prev.rec_id))
            prev = s


class Engine:
    def __init__(self, cfg, roster, counters):
        self.cfg = cfg
        self.terms = cfg["terminals"]
        self.roster = roster
        self.mtd = counters            # {(emp_id, "YYYY-MM"): minutes}
        self.read = 0

    # ---- input ---------------------------------------------------------
    def build(self, rows):
        groups = {}
        for r in rows:
            if r["act"] == "CNT":      # contact rows: not used by this build
                continue
            groups.setdefault((r["emp_id"], r["tour_id"]), []).append(Seg(r))
        by_emp = {}
        for (emp, tid), segs in groups.items():
            by_emp.setdefault(emp, []).append(Tour(emp, tid, segs))
            self.read += 1
        for tours in by_emp.values():
            tours.sort(key=lambda t: t.start)
        return by_emp

    # ---- rules ---------------------------------------------------------
    def duty_minutes(self, tour):
        tod = limbo = other = 0
        for s in tour.segs:
            m = minutes(s.start, s.end)
            if s.act in COVERED:
                tod += m
            elif s.act in LIMBO:
                limbo += m
            elif s.act == "OTH":
                if tour.covered:
                    tod += m
                else:
                    other += m
            elif s.act == "INT":
                pass                   # interim release: off duty
            else:
                raise HOSDataError("tour %s rec %s: activity %s"
                                   % (tour.tour_id, s.rec_id, s.act))
        return tod, limbo, other

    def day_number(self, tour, st):
        """consecutive days on which an on-duty period was started"""
        if not tour.covered:
            return st.get("day_no", 0)
        d = tour.report_local.date()
        last = st.get("day")
        if last is None or (d - last).days > 1:
            st["day_no"] = 1
        elif (d - last).days == 1:
            st["day_no"] += 1
        st["day"] = d
        return st["day_no"]

    def rest_required(self, tour, tod, limbo, day_no):
        rest = REST_BASE + max(0, tod - DUTY_LIMIT)
        at_home = tour.release_term == self.roster[tour.emp_id]["home_term"]
        if tour.covered and day_no >= 6 and at_home:
            rest = max(rest, REST_SIXTH)
        return rest

    def post_month(self, tour, tod, limbo, other):
        key = (tour.emp_id, tour.report_local.strftime("%Y-%m"))
        self.mtd[key] = self.mtd.get(key, 0) + tod + limbo + other

    def evaluate(self, tour, st, post=True):
        tour.check()
        tod, limbo, other = self.duty_minutes(tour)
        day_no = self.day_number(tour, st)
        rest = self.rest_required(tour, tod, limbo, day_no)
        avail = tour.end + timedelta(minutes=rest)
        if post:
            self.post_month(tour, tod, limbo, other)
        mtd = self.mtd.get((tour.emp_id, tour.release_local.strftime("%Y-%m")), 0)
        status = "OK"
        if tod > DUTY_LIMIT:
            status = "EXCESS"
        if mtd >= MONTH_CAP:
            status = "STOP"
            avail = max(avail, first_of_next_month(tour.release_local))
        return {"tour_id": tour.tour_id, "emp_id": tour.emp_id,
                "report_local": tour.report_local.strftime(FMT),
                "report_term": tour.report_term,
                "release_local": tour.release_local.strftime(FMT),
                "release_term": tour.release_term,
                "tod_min": tod, "limbo_min": limbo, "day_no": day_no,
                "rest_req_min": rest, "avail_local": avail.strftime(FMT),
                "mtd_min": mtd, "status": status}

    # ---- batch ---------------------------------------------------------
    def run(self, rows, since=None):
        out = []
        for emp, tours in sorted(self.build(rows).items()):
            st = {}
            for t in tours:
                post = since is None or t.release_local >= since
                res = self.evaluate(t, st, post)
                out.append(res)
        log.info("batch complete: %d tours read, %d results written",
                 self.read, len(out))
        return out


# ---- files ---------------------------------------------------------------
def load_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_roster(path):
    return {r["emp_id"]: r for r in load_rows(path)}


def load_counters(path):
    """emp_id, period, hours"""
    out = {}
    if path and os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as f:
            rd = csv.reader(f)
            next(rd, None)
            for r in rd:
                if r:
                    out[(r[0], r[1])] = int(round(float(r[2]) * 60))
    return out


def save_counters(path, mtd):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["emp_id", "period", "mtd_hours"])
        for (emp, per), m in sorted(mtd.items()):
            w.writerow([emp, per, "%.2f" % (m / 60.0)])


def main(argv=None):
    ap = argparse.ArgumentParser(description="HOS engine " + BUILD)
    ap.add_argument("--config", required=True)
    ap.add_argument("--roster", required=True)
    ap.add_argument("--events", required=True)
    ap.add_argument("--counters")
    ap.add_argument("--since")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, stream=sys.stderr,
                        format="%(asctime)s %(levelname)s %(message)s")
    with open(a.config, encoding="utf-8") as f:
        cfg = json.load(f)
    log.info("HOS engine %s site %s", BUILD, cfg.get("site"))
    eng = Engine(cfg, load_roster(a.roster), load_counters(a.counters))
    since = datetime.strptime(a.since, FMT) if a.since else None
    try:
        res = eng.run(load_rows(a.events), since)
    except HOSDataError as e:
        log.error("BATCH ABORTED %s", e)
        return 2
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, RESULT_COLS)
        w.writeheader()
        w.writerows(res)
    if a.counters:
        save_counters(a.counters, eng.mtd)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## hos\_engine\_742\_hf3.py

[Open the file](inputs/hos_engine_742_hf3.py) · Python code, 14 KB

```
#!/usr/bin/env python3
"""
CrewDesk HOS rules engine                              build 7.4.2 HF3
Kestner Rail Software, Inc.        Licensed to Great Lakes Midland Railway
Rule source is supplied readable under section 9 of the licence (audit).

Reads the duty feed, works out time on duty, limbo time, the rest each
employee needs after every tour, and the earliest time the employee may be
put back on duty.  Crew calling reads "avail_local" and nothing else.

    python hos_engine_742_hf3.py --config hos_config.json --roster crew_roster.csv
        --events duty_feed.csv --counters counters.csv
        [--since "2026-11-24 00:00"] --out results.csv

--since   only tours released at or after this time are added to the month
          counters.  Every tour in the feed is worked out again and reported
          on every run.  Leave it off and every tour is added.
--counters is read at start and rewritten at the end of a good run.

HF3 corrections are each under a switch in the "switches" section of the
config file, Y or N.  A switch that is not present is taken as Y.
"""
import argparse
import csv
import json
import logging
import os
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

BUILD = "7.4.2-HF3"
log = logging.getLogger("hos")

REST_BASE = 600          # 10 h
DUTY_LIMIT = 720         # 12 h
REST_SIXTH = 2880        # 48 h
REST_SEVENTH = 4320      # 72 h
INTERIM_MIN = 240        # 4 h
MONTH_CAP = 276 * 60

COVERED = ("TRN", "YRD", "DHT")
LIMBO = ("WTG", "DHR")
FMT = "%Y-%m-%d %H:%M"
SWITCHES = ("HF3_UTC", "HF3_INTERIM", "HF3_LIMBO_REST", "HF3_CONTACT",
            "HF3_MONTH_SPLIT", "HF3_CONSEC7", "HF3_TOLERANT")

RESULT_COLS = ["tour_id", "emp_id", "report_local", "report_term",
               "release_local", "release_term", "tod_min", "limbo_min",
               "day_no", "rest_req_min", "avail_local", "avail_ind",
               "mtd_min", "status"]


class HOSDataError(Exception):
    pass


def minutes(a, b):
    return int((b - a).total_seconds() // 60)


def first_of_next_month(d):
    return datetime(d.year + (d.month == 12), d.month % 12 + 1, 1)


class Clock:
    """Turns feed times into one time line and back again.
    HF3_UTC = Y: everything is carried in UTC.  N: wall time, as 7.4.2."""
    def __init__(self, terms, utc):
        self.utc = utc
        self.zone = {c: ZoneInfo(t["tz"]) for c, t in terms.items()}

    def to_line(self, wall, term):
        if not self.utc:
            return wall
        z = wall.replace(tzinfo=self.zone[term])
        return z.astimezone(timezone.utc).replace(tzinfo=None)

    def to_wall(self, t, term):
        if not self.utc:
            return t
        z = t.replace(tzinfo=timezone.utc).astimezone(self.zone[term])
        return z.replace(tzinfo=None)

    def ind(self, t, term):
        if not self.utc:
            return ""
        z = t.replace(tzinfo=timezone.utc).astimezone(self.zone[term])
        return "D" if z.dst() else "S"


class Seg:
    def __init__(self, row, clock):
        self.rec_id = row["rec_id"]
        self.seq = int(row["seq"])
        self.act = row["act"]
        self.start_term = row["start_term"]
        self.end_term = row["end_term"]
        self.start_local = datetime.strptime(row["start_local"], FMT)
        self.end_local = datetime.strptime(row["end_local"], FMT)
        self.start = clock.to_line(self.start_local, self.start_term)
        self.end = clock.to_line(self.end_local, self.end_term)


class Contact:
    def __init__(self, row, clock):
        self.start = clock.to_line(datetime.strptime(row["start_local"], FMT),
                                   row["start_term"])
        self.end = clock.to_line(datetime.strptime(row["end_local"], FMT),
                                 row["end_term"])
        self.disturbs = row["init_by"] == "C" and row["emerg"] != "Y"


class Tour:
    def __init__(self, emp_id, tour_id, segs):
        self.emp_id = emp_id
        self.tour_id = tour_id
        self.segs = sorted(segs, key=lambda s: (s.seq, s.rec_id))
        first, last = self.segs[0], self.segs[-1]
        self.start, self.end = first.start, last.end
        self.report_local, self.report_term = first.start_local, first.start_term
        self.release_local, self.release_term = last.end_local, last.end_term
        self.covered = any(s.act in COVERED for s in self.segs)

    def check(self):
        prev = None
        for s in self.segs:
            if s.end <= s.start:
                raise HOSDataError("tour %s rec %s: end not after start"
                                   % (self.tour_id, s.rec_id))
            if prev is not None and s.start < prev.end:
                raise HOSDataError("tour %s rec %s: overlaps rec %s"
                                   % (self.tour_id, s.rec_id, prev.rec_id))
            prev = s


class Engine:
    def __init__(self, cfg, roster, counters):
        self.cfg = cfg
        self.terms = cfg["terminals"]
        self.roster = roster
        self.mtd = counters            # {(emp_id, "YYYY-MM"): minutes}
        self.read = 0
        sw = cfg.get("switches", {})
        self.sw = {k: sw.get(k, "Y") == "Y" for k in SWITCHES}
        self.clock = Clock(self.terms, self.sw["HF3_UTC"])
        self.contacts = {}             # {emp_id: [Contact, ...]}

    # ---- input ---------------------------------------------------------
    def build(self, rows):
        groups = {}
        for r in rows:
            if r["act"] == "CNT":
                c = Contact(r, self.clock)
                if c.disturbs:
                    self.contacts.setdefault(r["emp_id"], []).append(c)
                continue
            groups.setdefault((r["emp_id"], r["tour_id"]), []).append(
                Seg(r, self.clock))
        by_emp = {}
        for (emp, tid), segs in groups.items():
            by_emp.setdefault(emp, []).append(Tour(emp, tid, segs))
            self.read += 1
        for tours in by_emp.values():
            tours.sort(key=lambda t: t.start)
        for cl in self.contacts.values():
            cl.sort(key=lambda c: c.start)
        return by_emp

    # ---- rules ---------------------------------------------------------
    def duty_minutes(self, tour):
        tod = limbo = other = 0
        for s in tour.segs:
            m = minutes(s.start, s.end)
            if s.act in COVERED:
                tod += m
            elif s.act in LIMBO:
                limbo += m
            elif s.act == "OTH":
                if tour.covered:
                    tod += m
                else:
                    other += m
            elif s.act == "INT":
                # interim release is off duty only at a designated terminal
                # and only when it is long enough                  CMS-4388
                if self.sw["HF3_INTERIM"] and not (
                        m >= INTERIM_MIN
                        and self.terms[s.start_term]["designated"]):
                    tod += m
            else:
                raise HOSDataError("tour %s rec %s: activity %s"
                                   % (tour.tour_id, s.rec_id, s.act))
        return tod, limbo, other

    def day_number(self, tour, st):
        """consecutive days on which an on-duty period was started"""
        if not tour.covered:
            return st.get("day_no", 0)
        d = tour.report_local.date()
        if self.sw["HF3_CONSEC7"]:     # same time line as the rest clock
            d = tour.start.date()
        last = st.get("day")
        if last is None or (d - last).days > 1:
            st["day_no"] = 1
        elif (d - last).days == 1:
            st["day_no"] += 1
        st["day"] = d
        return st["day_no"]

    def rest_required(self, tour, tod, limbo, day_no):
        total = tod + limbo if self.sw["HF3_LIMBO_REST"] else tod
        rest = REST_BASE + max(0, total - DUTY_LIMIT)             # CMS-4402
        at_home = tour.release_term == self.roster[tour.emp_id]["home_term"]
        if tour.covered and day_no >= 6 and at_home:
            if day_no >= 7 and self.sw["HF3_CONSEC7"]:            # CMS-4430
                rest = max(rest, REST_SEVENTH)
            rest = max(rest, REST_SIXTH)
        return rest

    def rest_restart(self, tour):
        """end of the last carrier contact that broke the rest period, or None.
        Looks again after each restart, so repeat contacts are caught."""
        begin, hit = tour.end, None
        for c in self.contacts.get(tour.emp_id, ()):
            if begin <= c.start < begin + timedelta(minutes=REST_BASE):
                begin = hit = c.end
        return hit

    def snap(self, t):
        """whole steps for the call board"""
        step = int(self.cfg.get("avail_snap_min", 15))
        if step <= 1:
            return t
        base = t.replace(hour=0, minute=0)
        return base + timedelta(
            minutes=(minutes(base, t) + step // 2) // step * step)

    def post_month(self, tour, tod, limbo, other):
        if not self.sw["HF3_MONTH_SPLIT"]:
            key = (tour.emp_id, tour.report_local.strftime("%Y-%m"))
            self.mtd[key] = self.mtd.get(key, 0) + tod + limbo + other
            return
        for s in tour.segs:                                       # CMS-4459
            if s.act == "INT" and not (self.sw["HF3_INTERIM"] and not (
                    minutes(s.start, s.end) >= INTERIM_MIN
                    and self.terms[s.start_term]["designated"])):
                continue
            a = s.start
            while a < s.end:
                b = min(s.end, first_of_next_month(a))
                key = (tour.emp_id, a.strftime("%Y-%m"))
                self.mtd[key] = self.mtd.get(key, 0) + minutes(a, b)
                a = b

    def evaluate(self, tour, st, post=True):
        tour.check()
        tod, limbo, other = self.duty_minutes(tour)
        day_no = self.day_number(tour, st)
        rest = self.rest_required(tour, tod, limbo, day_no)
        avail = tour.end + timedelta(minutes=rest)
        if self.sw["HF3_CONTACT"]:                                # CMS-4415
            again = self.rest_restart(tour)
            if again is not None:
                avail = max(avail, again + timedelta(minutes=REST_BASE))
        if post:
            self.post_month(tour, tod, limbo, other)
        mtd = self.mtd.get((tour.emp_id, tour.release_local.strftime("%Y-%m")), 0)
        status = "OK"
        if tod > DUTY_LIMIT:
            status = "EXCESS"
        if mtd >= MONTH_CAP:
            status = "STOP"
            avail = max(avail, self.clock.to_line(
                first_of_next_month(tour.release_local), tour.release_term))
        avail = self.snap(avail)
        return {"tour_id": tour.tour_id, "emp_id": tour.emp_id,
                "report_local": tour.report_local.strftime(FMT),
                "report_term": tour.report_term,
                "release_local": tour.release_local.strftime(FMT),
                "release_term": tour.release_term,
                "tod_min": tod, "limbo_min": limbo, "day_no": day_no,
                "rest_req_min": rest,
                "avail_local": self.clock.to_wall(
                    avail, tour.release_term).strftime(FMT),
                "avail_ind": self.clock.ind(avail, tour.release_term),
                "mtd_min": mtd, "status": status}

    # ---- batch ---------------------------------------------------------
    def run(self, rows, since=None):
        out = []
        for emp, tours in sorted(self.build(rows).items()):
            st = {}
            for t in tours:
                post = since is None or t.release_local >= since
                try:
                    res = self.evaluate(t, st, post)
                except HOSDataError as e:
                    if not self.sw["HF3_TOLERANT"]:
                        raise
                    log.debug("record set aside: %s", e)          # CMS-4466
                    continue
                out.append(res)
        log.info("batch complete: %d tours read, %d results written",
                 self.read, len(out))
        return out


# ---- files ---------------------------------------------------------------
def load_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_roster(path):
    return {r["emp_id"]: r for r in load_rows(path)}


def load_counters(path):
    """emp_id, period, time.  Takes the 7.4.2 file (hours) or ours (minutes)"""
    out = {}
    if path and os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as f:
            rd = csv.reader(f)
            head = next(rd, None) or []
            unit = 60 if "mtd_hours" in head else 1
            for r in rd:
                if r:
                    out[(r[0], r[1])] = int(round(float(r[2]) * unit))
    return out


def save_counters(path, mtd):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["emp_id", "period", "mtd_min"])
        for (emp, per), m in sorted(mtd.items()):
            w.writerow([emp, per, m])


def main(argv=None):
    ap = argparse.ArgumentParser(description="HOS engine " + BUILD)
    ap.add_argument("--config", required=True)
    ap.add_argument("--roster", required=True)
    ap.add_argument("--events", required=True)
    ap.add_argument("--counters")
    ap.add_argument("--since")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, stream=sys.stderr,
                        format="%(asctime)s %(levelname)s %(message)s")
    with open(a.config, encoding="utf-8") as f:
        cfg = json.load(f)
    log.info("HOS engine %s site %s", BUILD, cfg.get("site"))
    eng = Engine(cfg, load_roster(a.roster), load_counters(a.counters))
    since = datetime.strptime(a.since, FMT) if a.since else None
    try:
        res = eng.run(load_rows(a.events), since)
    except HOSDataError as e:
        log.error("BATCH ABORTED %s", e)
        return 2
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, RESULT_COLS)
        w.writeheader()
        w.writerows(res)
    if a.counters:
        save_counters(a.counters, eng.mtd)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```
