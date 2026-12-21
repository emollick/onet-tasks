# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HOS\_Audit\_Functional\_Spec\_v3.2.docx

[Open the file](inputs/HOS_Audit_Functional_Spec_v3.2.docx) · Word document, 40 KB

Document DS-SPEC-0417, version 3.2, May 20, 2026. Owner: Driver Systems. Business owner: Safety and Compliance.

#### 1. Purpose

The HOS Audit module reads driver duty status events from RoadLedger and lists driving that is not allowed under the hours-of-service limits in 49 CFR Part 395 for property-carrying vehicles. The violation list holds regulatory violations only. Company policy alerts (early warnings, detention, dispatch fatigue score) come from Dispatch Alerts and are not part of this module.

The module runs every two weeks and on request. Safety and Compliance uses the list for coaching, discipline and the driver qualification file.

#### 2. Scope

**REQ-2.1** All drivers in the audit group run on the 70-hour / 8-day schedule.

**REQ-2.2** The company does not operate under the short-haul exceptions in 395.1(e) or the 16-hour exception in 395.1(o). Neither is evaluated.

**REQ-2.3** Canadian operation is audited by a separate module. Drivers who crossed the border in the period are left out of the audit group. Passenger-seat time and team driving are not used at the four terminals in the group.

#### 3. Source data

Events are held in the form the logging devices send them. Codes follow Appendix A to Subpart B of Part 395. Event times are stored in UTC. The first row for each driver carries in the status in effect when the extract begins. A duty status lasts until the next duty status event.

| Field              | Values                                                                                                                                                  |
|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| event_type         | 1 change in duty status; 3 personal conveyance / yard move indication; 4 driver certification of record. (Types 2, 5, 6 and 7 are not extracted.)       |
| event_code, type 1 | 1 off duty; 2 sleeper berth; 3 driving; 4 on duty not driving                                                                                           |
| event_code, type 3 | 0 indication cleared; 1 authorized personal use of CMV (PC); 2 yard move (YM)                                                                           |
| event_code, type 4 | 1 first certification of a daily record                                                                                                                 |
| record_status      | 1 active; 2 inactive, changed; 3 inactive, change requested; 4 inactive, change rejected                                                                |
| record_origin      | 1 recorded by the device; 2 edited or entered by the driver; 3 edit requested by another authenticated user; 4 assumed from unidentified driver profile |
| annotation         | Free text, as keyed                                                                                                                                     |

Office users (log clerks, Driver Payroll) can enter an edit to a driver's log. The edit goes to the driver's tablet, where the driver accepts or rejects it.

Driver remarks with a code are held in the log annotation table, with the time of entry in home terminal time. Code ADV is the adverse driving conditions claim. NOTE is a general remark.

#### 4. Audit rules

**REQ-4.1 Durations.** Durations are worked out in whole minutes from the event times. Durations are not rounded before they are compared to a limit.

**REQ-4.2 Log day.** A log day runs midnight to midnight, home terminal time. Home terminal time is held on the driver roster.

**REQ-4.3 Duty period, D11 and W14.** A duty period begins with the first on-duty or driving minute after the rest required by 395.3(a)(1) and ends when the next such rest begins. Rule D11 lists driving past the driving limit. Rule W14 lists driving past the end of the 14-hour period. There is no separate code for a short rest. When a rest falls short, the duty period carries on and the driving that results is listed under D11 and W14.

**REQ-4.4 B30.** Lists driving past 8 hours without the interruption required by 395.3(a)(3)(ii), as amended effective September 29, 2020.

**REQ-4.5 Sleeper berth.** Split rest is applied as set out in 395.1(g)(1)(ii), as amended effective September 29, 2020. Where two rest periods qualify as a pair, the D11 and W14 clocks are worked out again around them. Where they do not, the day is audited as an ordinary duty period.

**REQ-4.6a C70.** Lists driving after 70 hours on duty in the log day and the seven log days before it (395.3(b)(2)).

**REQ-4.6b Restart.** The 70-hour total returns to zero after a restart under 395.3(c). A restart is credited when the driver has been off duty for 34 or more consecutive hours that include at least two periods from 1:00 a.m. to 5:00 a.m., home terminal time.

**REQ-4.7 Adverse driving conditions.** 395.1(b)(1) is applied to the duty period in which the driver entered an ADV annotation. The module does not judge whether the reason given qualifies. Safety reviews ADV claims and may disallow them.

**REQ-4.8 Personal conveyance and yard moves.** PC time stays off duty. YM time stays on duty not driving.

#### 5. Violation list

One file per run, sorted by driver and start time.

| Column                 | Content                                                                                                                                                                   |
|------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| violation_id           | Run number and sequence                                                                                                                                                   |
| log_date               | Log day (REQ-4.2) on which the violation starts                                                                                                                           |
| rule_code              | D11, W14, B30 or C70                                                                                                                                                      |
| start_utc, start_local | First minute of driving past the limit, in UTC and in home terminal time                                                                                                  |
| over_min               | Minutes of driving past the limit. D11 and W14: all such driving to the end of the duty period. B30: to the next qualifying interruption. C70: to the end of the log day. |
| limit_min              | Limit applied, in minutes: driving minutes for D11 and B30, elapsed minutes for W14, on-duty minutes for C70                                                              |

**REQ-5.1** One row per driver, rule and duty period for D11 and W14. One row per occurrence for B30. One row per driver and log day for C70.

**REQ-5.2** The recap file gives one row per driver and log day: time in each status, the 70-hour total at the end of the day, hours available, whether a restart was credited that day, and the rest credited before the first duty period that starts that day. Hours are in decimal form.

#### 6. Screens

**REQ-6.1 Driver day view.** Shows the log grid for one log day, time in each status, the 70-hour total and hours available. Times are home terminal time. Hours are in decimal form to two places, the same as the recap file (seven hours thirty minutes is 7.50).

**REQ-6.2 Audit dashboard.** Counts all rows on the violation list with a log date in the period shown, first and last day included, by rule and by terminal.

#### 7. Driver letters

**REQ-7.1** A letter states the log date (home terminal time), start time, minutes over, the paragraph of Part 395 that was violated, and the rule in plain words. The wording must match the regulation in force on the date of the violation.

#### 8. Revision history

| Version | Date       | Change                                                                                        |
|---------|------------|-----------------------------------------------------------------------------------------------|
| 3.2     | 05/20/2026 | Sections 6 and 7 updated for new dashboard and letter merge                                   |
| 3.1     | 10/05/2020 | REQ-4.4, 4.5 and 4.7 revised for the final rule effective 09/29/2020                          |
| 3.0     | 11/20/2017 | Reissued for electronic logging devices. Section 3 rewritten. Section 4 carried over from 2.1 |
| 2.1     | 06/17/2013 | REQ-4.6b added for the final rule with compliance date 07/01/2013                             |
| 2.0     | 02/08/2012 | First version in this format                                                                  |

## RE\_run\_4471\_questions\_from\_Safety.eml

[Open the file](inputs/RE_run_4471_questions_from_Safety.eml) · email, 3 KB

```
From: Chidi Burton <chidi.burton@adkcontinental.com>
To: Kimberly Jordan <kimberly.jordan@adkcontinental.com>
Cc: Virginia Johnson <virginia.johnson@adkcontinental.com>, Anna Phillips <anna.phillips@adkcontinental.com>
Date: Mon, 15 Jun 2026 16:47:12 -0400
Subject: RE: Run 4471 - questions from Safety

Kimberly,

I went through these this afternoon. Most of it comes down to three things,
and I have them built as 6.4.3. It can go in Monday the 22nd.

1. Breaks. The module is still on the old break rule, where only off duty or
   sleeper counts. 6.4.3 will count on duty not driving as a break when the
   entry is 30 minutes or longer. That takes care of 2155 and the other B30s.

2. Joliet. 6.4.3 cuts the Joliet log day at midnight Central instead of
   midnight Eastern. That takes care of 3108.

3. Small overages. Anything less than 15 minutes over will be left off the
   list. Tablets drift a few minutes and those rows are noise. This should
   clear out a good share of what your drivers argue about.

On the others:

- 1205. The adverse exception is on. It gives the driver two more hours of
  driving, and he did not go over 13. The 14-hour row is a separate rule and
  it is right.
- 2409. He does not get the restart. I checked it against spec section 4.6
  and the module does exactly what it says. Not a defect.
- 1752 and 2033. I have not got to these. If the module is missing 14-hour
  violations that is probably the same as the Joliet problem.
- 1450. Looks like we are missing a driving event. I will ask the tablet
  vendor.

Once 6.4.3 is in I can rerun the period and you can send the letters.

Chidi Burton
Development Lead, Driver Systems


-----Original Message-----
From: Kimberly Jordan <kimberly.jordan@adkcontinental.com>
Sent: Monday, June 15, 2026 1:22 PM
To: Chidi Burton <chidi.burton@adkcontinental.com>
Cc: Virginia Johnson <virginia.johnson@adkcontinental.com>
Subject: Run 4471 - questions from Safety

Chidi,

I have the first twelve letters from run 4471 printed and was about to send
them. Terminal managers started calling after they saw the list. I am holding
the letters. These are the ones I was asked about.

1. 2155, June 2, B30. He was off duty 20 minutes and then fueled for 15 before
   he drove again. He says that is his break.
2. 1205, June 8, W14. Road was shut for hail at Central Square. He put in the
   adverse code.
3. 2409, June 8 and 9, C70. He got home about 1:15 Sunday morning and did not
   come back until noon Monday. He wants to know how he can be over 70.
4. 3108, June 8, C70. His own count for the day never reaches 70.
5. 1752, June 10. Came on duty at 5:00 in the morning and was still driving at
   2:45 the next morning. Nothing on the list for him. Why not?
6. 1450, June 9. He went off duty at 6:15 pm and the truck moved 21 miles after
   8:00 pm. Past his 14 hours. Not on the list.
7. 2033, June 4. On duty at 4:50 am and did not go off until 8:15 pm. Not on
   the list.

I attached the dashboard and two day views I had open when I was on the phone
with the terminals (1184 for June 3 and 3108 for June 8).

I need to know which letters I can stand behind. Two of these drivers are one
step from a suspension.

Kimberly Jordan
Director, Safety and Compliance
```

## RoadLedger\_6.4\_release\_notes.txt

[Open the file](inputs/RoadLedger_6.4_release_notes.txt) · text, 2 KB

```
ROADLEDGER RELEASE NOTES - 6.4 SERIES
Driver Systems, Adirondack Continental Freight System
=====================================================

6.4.2    June 1, 2026
---------------------
RL-2258  Driver letters now merge from inside RoadLedger. Wording and
         citations carried over from the Word letters Safety was using.
         Letter date fields fill from the violation record.
RL-2261  Audit dashboard: new from/through date picker.
RL-2263  Day view: totals under the grid rebuilt, hours and minutes
         come straight from the grid.
RL-2266  Roster import no longer fails on blank middle initial.

6.4.1    May 4, 2026
--------------------
RL-2231  Elapsed time routine in HOS Audit replaced with the shared
         library version already used by Driver Payroll.
RL-2236  Edits entered by office users show on the day view and recap
         right away. Users no longer have to wait for the overnight job.
RL-2240  Split rest: accepts 7 + 3. Was 8 + 2 only.
RL-2244  HOS Audit reads the ADV code from the log annotation table and
         raises the driving limit to 780 minutes.
RL-2249  Location text on the events export no longer cut at 20 characters.

6.4.0    April 13, 2026
-----------------------
RL-2203  Load step rewritten. Duty status is now stored one row per
         status per log day. Recap, day view and the B30 check read this
         table. Full run time down from 94 minutes to 6.
RL-2210  Joliet moved off the old Midwest server. All four terminals now
         run in one job on the Watertown server.
RL-2214  Violation list: limit_min column added.
RL-2219  Recap file: restart_credited and rest_credit_h columns added.

Known issues
------------
RL-2270  Day view prints in landscape only.
RL-2272  Safety reports "wrong violations" on run 4471. Under review.
         See mail thread 6/15.
```

## driver\_letters\_run4471\_batch1.pdf

[Open the file](inputs/driver_letters_run4471_batch1.pdf) · PDF, 17 KB

```
--- page 1 of 12 ---
Adirondack Continental Freight System
Safety and Compliance  |  Watertown, New York
June 15, 2026
Driver 1012
Watertown, NY terminal
Hours-of-service violation: 14-hour period
Reference
4471-001
Date of violation
June 4, 2026
Start of violation
20:20 home terminal time
Driving past the limit
1 hr 0 min
Regulation
49 CFR 395.3(a)(3)(i)
An audit of your record of duty status found driving past the limit shown above.
The rule: A driver may not drive after a period of 14 consecutive hours after coming on duty following
10 consecutive hours off duty.
Please meet with your terminal manager within seven days to go over this record. This letter will be
placed in your driver file. A second violation within 90 days may lead to suspension without pay.
If you believe the record is wrong, bring your log and any supporting documents to the meeting.
Kimberly Jordan
Director, Safety and Compliance
RoadLedger 6.4.2  |  Run 4471  |  Letter 1 of 12

--- page 2 of 12 ---
Adirondack Continental Freight System
Safety and Compliance  |  Watertown, New York
June 15, 2026
Driver 1093
Watertown, NY terminal
Hours-of-service violation: 70 hours in 8 days
Reference
4471-002
Date of violation
June 7, 2026
Start of violation
13:00 home terminal time
Driving past the limit
1 hr 0 min
Regulation
49 CFR 395.3(b)(2)
An audit of your record of duty status found driving past the limit shown above.
The rule: A driver may not drive after having been on duty 70 hours in any period of 8 consecutive
days.
Please meet with your terminal manager within seven days to go over this record. This letter will be
placed in your driver file. A second violation within 90 days may lead to suspension without pay.
If you believe the record is wrong, bring your log and any supporting documents to the meeting.
Kimberly Jordan
Director, Safety and Compliance
RoadLedger 6.4.2  |  Run 4471  |  Letter 2 of 12

--- page 3 of 12 ---
Adirondack Continental Freight System
Safety and Compliance  |  Watertown, New York
June 15, 2026
Driver 1184
Watertown, NY terminal
Hours-of-service violation: 11-hour driving limit
Reference
4471-003
Date of violation
June 3, 2026
Start of violation
17:10 home terminal time
Driving past the limit
22 min
Regulation
49 CFR 395.3(a)(2)
An audit of your record of duty status found driving past the limit shown above.
The rule: A driver may drive a total of 11 hours during the 14-hour period. Two more hours are
allowed in adverse driving conditions.
Please meet with your terminal manager within seven days to go over this record. This letter will be
placed in your driver file. A second violation within 90 days may lead to suspension without pay.
If you believe the record is wrong, bring your log and any supporting documents to the meeting.
Kimberly Jordan
Director, Safety and Compliance
RoadLedger 6.4.2  |  Run 4471  |  Letter 3 of 12

--- page 4 of 12 ---
Adirondack Continental Freight System
Safety and Compliance  |  Watertown, New York
June 15, 2026
Driver 1205
Watertown, NY terminal
Hours-of-service violation: 14-hour period
Reference
4471-004
Date of violation
June 8, 2026
Start of violation
19:20 home terminal time
Driving past the limit
1 hr 0 min
Regulation
49 CFR 395.3(a)(3)(i)
An audit of your record of duty status found driving past the limit shown above.
The rule: A driver may not drive after a period of 14 consecutive hours after coming on duty following
10 consecutive hours off duty.
Please meet with your terminal manager within seven days to go over this record. This letter will be
placed in your driver file. A second violation within 90 days may lead to suspension without pay.
If you believe the record is wrong, bring your log and any supporting documents to the meeting.
Kimberly Jordan
Director, Safety and Compliance
RoadLedger 6.4.2  |  Run 4471  |  Letter 4 of 12

--- page 5 of 12 ---
Adirondack Continental Freight System
Safety and Compliance  |  Watertown, New York
June 15, 2026
Driver 1342
Carlisle, PA terminal
Hours-of-service violation: 30-minute break
Reference
4471-007
Date of violation
June 4, 2026
Start of violation
13:52 home terminal time
Driving past the limit
18 min
Regulation
49 CFR 395.3(a)(3)(ii)
An audit of your record of duty status found driving past the limit shown above.
The rule: Driving is not permitted if more than 8 hours have passed since the end of the driver's last
off-duty or sleeper-berth period of at least 30 minutes.
Please meet with your terminal manager within seven days to go over this record. This letter will be
placed in your driver file. A second violation within 90 days may lead to suspension without pay.
If you believe the record is wrong, bring your log and any supporting documents to the meeting.
Kimberly Jordan
Director, Safety and Compliance
RoadLedger 6.4.2  |  Run 4471  |  Letter 5 of 12

--- page 6 of 12 ---
Adirondack Continental Freight System
Safety and Compliance  |  Watertown, New York
June 15, 2026
Driver 1733
Carlisle, PA terminal
Hours-of-service violation: 30-minute break
Reference
4471-021
Date of violation
June 12, 2026
Start of violation
13:28 home terminal time
Driving past the limit
2 hr 57 min
Regulation
49 CFR 395.3(a)(3)(ii)
An audit of your record of duty status found driving past the limit shown above.
The rule: Driving is not permitted if more than 8 hours have passed since the end of the driver's last
off-duty or sleeper-berth period of at least 30 minutes.
Please meet with your terminal manager within seven days to go over this record. This letter will be
placed in your driver file. A second violation within 90 days may lead to suspension without pay.
If you believe the record is wrong, bring your log and any supporting documents to the meeting.
Kimberly Jordan
Director, Safety and Compliance
RoadLedger 6.4.2  |  Run 4471  |  Letter 6 of 12

--- page 7 of 12 ---
Adirondack Continental Freight System
Safety and Compliance  |  Watertown, New York
June 15, 2026
Driver 2155
Syracuse, NY terminal
Hours-of-service violation: 30-minute break
Reference
4471-023
Date of violation
June 2, 2026
Start of violation
14:00 home terminal time
Driving past the limit
40 min
Regulation
49 CFR 395.3(a)(3)(ii)
An audit of your record of duty status found driving past the limit shown above.
The rule: Driving is not permitted if more than 8 hours have passed since the end of the driver's last
off-duty or sleeper-berth period of at least 30 minutes.
Please meet with your terminal manager within seven days to go over this record. This letter will be
placed in your driver file. A second violation within 90 days may lead to suspension without pay.
If you believe the record is wrong, bring your log and any supporting documents to the meeting.
Kimberly Jordan
Director, Safety and Compliance
RoadLedger 6.4.2  |  Run 4471  |  Letter 7 of 12

--- page 8 of 12 ---
Adirondack Continental Freight System
Safety and Compliance  |  Watertown, New York
June 15, 2026
Driver 2344
Syracuse, NY terminal
Hours-of-service violation: 14-hour period
Reference
4471-027
Date of violation
June 4, 2026
Start of violation
19:30 home terminal time
Driving past the limit
1 hr 35 min
Regulation
49 CFR 395.3(a)(3)(i)
An audit of your record of duty status found driving past the limit shown above.
The rule: A driver may not drive after a period of 14 consecutive hours after coming on duty following
10 consecutive hours off duty.
Please meet with your terminal manager within seven days to go over this record. This letter will be
placed in your driver file. A second violation within 90 days may lead to suspension without pay.
If you believe the record is wrong, bring your log and any supporting documents to the meeting.
Kimberly Jordan
Director, Safety and Compliance
RoadLedger 6.4.2  |  Run 4471  |  Letter 8 of 12

--- page 9 of 12 ---
Adirondack Continental Freight System
Safety and Compliance  |  Watertown, New York
June 15, 2026
Driver 2409
Syracuse, NY terminal
Hours-of-service violation: 70 hours in 8 days
Reference
4471-028
Date of violation
June 8, 2026
Start of violation
18:40 home terminal time
Driving past the limit
3 hr 45 min
Regulation
49 CFR 395.3(b)(2)
An audit of your record of duty status found driving past the limit shown above.
The rule: A driver may not drive after having been on duty 70 hours in any period of 8 consecutive
days.
Please meet with your terminal manager within seven days to go over this record. This letter will be
placed in your driver file. A second violation within 90 days may lead to suspension without pay.
If you believe the record is wrong, bring your log and any supporting documents to the meeting.
Kimberly Jordan
Director, Safety and Compliance
RoadLedger 6.4.2  |  Run 4471  |  Letter 9 of 12

--- page 10 of 12 ---
Adirondack Continental Freight System
Safety and Compliance  |  Watertown, New York
June 15, 2026
Driver 3108
Joliet, IL terminal
Hours-of-service violation: 70 hours in 8 days
Reference
4471-031
Date of violation
June 9, 2026
Start of violation
22:24 home terminal time
Driving past the limit
36 min
Regulation
49 CFR 395.3(b)(2)
An audit of your record of duty status found driving past the limit shown above.
The rule: A driver may not drive after having been on duty 70 hours in any period of 8 consecutive
days.
Please meet with your terminal manager within seven days to go over this record. This letter will be
placed in your driver file. A second violation within 90 days may lead to suspension without pay.
If you believe the record is wrong, bring your log and any supporting documents to the meeting.
Kimberly Jordan
Director, Safety and Compliance
RoadLedger 6.4.2  |  Run 4471  |  Letter 10 of 12

--- page 11 of 12 ---
Adirondack Continental Freight System
Safety and Compliance  |  Watertown, New York
June 15, 2026
Driver 3140
Joliet, IL terminal
Hours-of-service violation: 30-minute break
Reference
4471-032
Date of violation
June 13, 2026
Start of violation
13:54 home terminal time
Driving past the limit
7 min
Regulation
49 CFR 395.3(a)(3)(ii)
An audit of your record of duty status found driving past the limit shown above.
The rule: Driving is not permitted if more than 8 hours have passed since the end of the driver's last
off-duty or sleeper-berth period of at least 30 minutes.
Please meet with your terminal manager within seven days to go over this record. This letter will be
placed in your driver file. A second violation within 90 days may lead to suspension without pay.
If you believe the record is wrong, bring your log and any supporting documents to the meeting.
Kimberly Jordan
Director, Safety and Compliance
RoadLedger 6.4.2  |  Run 4471  |  Letter 11 of 12

--- page 12 of 12 ---
Adirondack Continental Freight System
Safety and Compliance  |  Watertown, New York
June 15, 2026
Driver 3316
Joliet, IL terminal
Hours-of-service violation: 70 hours in 8 days
Reference
4471-034
Date of violation
June 10, 2026
Start of violation
12:35 home terminal time
Driving past the limit
1 hr 20 min
Regulation
49 CFR 395.3(b)(2)
An audit of your record of duty status found driving past the limit shown above.
The rule: A driver may not drive after having been on duty 70 hours in any period of 8 consecutive
days.
Please meet with your terminal manager within seven days to go over this record. This letter will be
placed in your driver file. A second violation within 90 days may lead to suspension without pay.
If you believe the record is wrong, bring your log and any supporting documents to the meeting.
Kimberly Jordan
Director, Safety and Compliance
RoadLedger 6.4.2  |  Run 4471  |  Letter 12 of 12
```

## driver\_roster.xlsx

[Open the file](inputs/driver_roster.xlsx) · Excel workbook, 8 KB

**Sheet: Roster**

| RoadLedger driver roster - audit group NE/MW, as of 06/15/2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| driver\_id | terminal | terminal\_city | home\_tz | cycle | unit | unit\_type | board | hire\_date | status |
| 1012 | WTN | Watertown, NY | America/New\_York | 70/8 | 7387 | Day cab | Linehaul | 2003-09-25 | Active |
| 1093 | WTN | Watertown, NY | America/New\_York | 70/8 | 7157 | Day cab | Linehaul | 2004-09-27 | Active |
| 1129 | WTN | Watertown, NY | America/New\_York | 70/8 | 7829 | Day cab | Linehaul | 2012-05-02 | Active |
| 1160 | WTN | Watertown, NY | America/New\_York | 70/8 | 7583 | Day cab | Linehaul | 2011-04-12 | Active |
| 1184 | WTN | Watertown, NY | America/New\_York | 70/8 | 7166 | Day cab | Linehaul | 2022-11-04 | Active |
| 1205 | WTN | Watertown, NY | America/New\_York | 70/8 | 7723 | Day cab | Linehaul | 2011-08-02 | Active |
| 1237 | WTN | Watertown, NY | America/New\_York | 70/8 | 7363 | Day cab | Linehaul | 2016-03-01 | Active |
| 1266 | WTN | Watertown, NY | America/New\_York | 70/8 | 7639 | Day cab | Linehaul | 2015-06-26 | Active |
| 1318 | WTN | Watertown, NY | America/New\_York | 70/8 | 7520 | Day cab | Linehaul | 2019-10-02 | Active |
| 1342 | CAR | Carlisle, PA | America/New\_York | 70/8 | 7101 | Day cab | Linehaul | 2013-05-19 | Active |
| 1388 | WTN | Watertown, NY | America/New\_York | 70/8 | 7358 | Day cab | Linehaul | 2013-06-12 | Active |
| 1421 | WTN | Watertown, NY | America/New\_York | 70/8 | 7218 | Day cab | Linehaul | 2021-01-03 | Active |
| 1450 | WTN | Watertown, NY | America/New\_York | 70/8 | 7191 | Day cab | Linehaul | 2022-12-08 | Active |
| 1455 | CAR | Carlisle, PA | America/New\_York | 70/8 | 7704 | Day cab | Linehaul | 2003-07-31 | Active |
| 1507 | CAR | Carlisle, PA | America/New\_York | 70/8 | 7667 | Day cab | Linehaul | 2021-02-14 | Active |
| 1533 | CAR | Carlisle, PA | America/New\_York | 70/8 | 7872 | Day cab | Linehaul | 2018-08-25 | Active |
| 1578 | CAR | Carlisle, PA | America/New\_York | 70/8 | 7864 | Day cab | Linehaul | 2016-05-28 | Active |
| 1590 | CAR | Carlisle, PA | America/New\_York | 70/8 | 7804 | Day cab | Linehaul | 2015-04-15 | Active |
| 1619 | CAR | Carlisle, PA | America/New\_York | 70/8 | 4219 | Sleeper | Regional | 2015-10-23 | Active |
| 1660 | CAR | Carlisle, PA | America/New\_York | 70/8 | 4503 | Sleeper | Regional | 2012-02-09 | Active |
| 1687 | CAR | Carlisle, PA | America/New\_York | 70/8 | 7192 | Day cab | Linehaul | 2011-03-20 | Active |
| 1714 | CAR | Carlisle, PA | America/New\_York | 70/8 | 7468 | Day cab | Linehaul | 2009-12-10 | Active |
| 1733 | CAR | Carlisle, PA | America/New\_York | 70/8 | 7790 | Day cab | Linehaul | 2012-01-31 | Active |
| 1752 | CAR | Carlisle, PA | America/New\_York | 70/8 | 4199 | Sleeper | Regional | 2010-08-16 | Active |
| 1805 | CAR | Carlisle, PA | America/New\_York | 70/8 | 4906 | Sleeper | Regional | 2011-06-09 | Active |
| 2010 | SYR | Syracuse, NY | America/New\_York | 70/8 | 7347 | Day cab | Linehaul | 2020-05-27 | Active |
| 2033 | SYR | Syracuse, NY | America/New\_York | 70/8 | 7754 | Day cab | Linehaul | 2007-08-27 | Active |
| 2071 | SYR | Syracuse, NY | America/New\_York | 70/8 | 7207 | Day cab | Linehaul | 2008-03-26 | Active |
| 2098 | SYR | Syracuse, NY | America/New\_York | 70/8 | 7779 | Day cab | Linehaul | 2017-05-13 | Active |
| 2126 | SYR | Syracuse, NY | America/New\_York | 70/8 | 7186 | Day cab | Linehaul | 2010-03-08 | Active |
| 2155 | SYR | Syracuse, NY | America/New\_York | 70/8 | 7672 | Day cab | Linehaul | 2006-12-07 | Active |
| 2187 | SYR | Syracuse, NY | America/New\_York | 70/8 | 7601 | Day cab | Linehaul | 2020-09-12 | Active |
| 2218 | SYR | Syracuse, NY | America/New\_York | 70/8 | 7532 | Day cab | Linehaul | 2005-09-08 | Active |
| 2262 | SYR | Syracuse, NY | America/New\_York | 70/8 | 7719 | Day cab | Linehaul | 2014-11-24 | Active |
| 2290 | SYR | Syracuse, NY | America/New\_York | 70/8 | 7798 | Day cab | Linehaul | 2019-07-23 | Active |
| 2344 | SYR | Syracuse, NY | America/New\_York | 70/8 | 7129 | Day cab | Linehaul | 2013-08-07 | Active |
| 2371 | SYR | Syracuse, NY | America/New\_York | 70/8 | 4990 | Sleeper | Regional | 2020-04-17 | Active |
| 2409 | SYR | Syracuse, NY | America/New\_York | 70/8 | 7534 | Day cab | Linehaul | 2003-05-03 | Active |
| 3011 | JOL | Joliet, IL | America/Chicago | 70/8 | 7168 | Day cab | Linehaul | 2025-04-07 | Active |
| 3052 | JOL | Joliet, IL | America/Chicago | 70/8 | 7223 | Day cab | Linehaul | 2023-08-24 | Active |
| 3071 | JOL | Joliet, IL | America/Chicago | 70/8 | 7490 | Day cab | Linehaul | 2024-10-01 | Active |
| 3089 | JOL | Joliet, IL | America/Chicago | 70/8 | 7468 | Day cab | Linehaul | 2007-10-31 | Active |
| 3108 | JOL | Joliet, IL | America/Chicago | 70/8 | 7842 | Day cab | Linehaul | 2024-01-16 | Active |
| 3140 | JOL | Joliet, IL | America/Chicago | 70/8 | 7208 | Day cab | Linehaul | 2003-06-09 | Active |
| 3160 | JOL | Joliet, IL | America/Chicago | 70/8 | 7376 | Day cab | Linehaul | 2013-11-26 | Active |
| 3194 | JOL | Joliet, IL | America/Chicago | 70/8 | 7337 | Day cab | Linehaul | 2018-07-05 | Active |
| 3227 | JOL | Joliet, IL | America/Chicago | 70/8 | 7317 | Day cab | Linehaul | 2024-12-14 | Active |
| 3253 | JOL | Joliet, IL | America/Chicago | 70/8 | 4818 | Sleeper | Regional | 2013-01-15 | Active |
| 3285 | JOL | Joliet, IL | America/Chicago | 70/8 | 7317 | Day cab | Linehaul | 2014-03-03 | Active |
| 3316 | JOL | Joliet, IL | America/Chicago | 70/8 | 4392 | Sleeper | Regional | 2021-04-29 | Active |
| 3342 | JOL | Joliet, IL | America/Chicago | 70/8 | 4257 | Sleeper | Regional | 2016-06-24 | Active |
| 3370 | JOL | Joliet, IL | America/Chicago | 70/8 | 7176 | Day cab | Linehaul | 2022-12-18 | Active |

## hos\_events\_0523\_0614.csv

[Open the file](inputs/hos_events_0523_0614.csv) · CSV table, 478 KB

| driver\_id | seq\_id | event\_type | event\_code | record\_status | record\_origin | event\_utc | unit | odometer\_mi | location | annotation |
|---|---|---|---|---|---|---|---|---|---|---|
| 1012 | 2480 | 1 | 1 | 1 | 1 | 2026-05-23T12:00Z | 7387 | 113174 | Watertown, NY |   |
| 1012 | 2481 | 1 | 4 | 1 | 2 | 2026-05-26T08:52Z | 7387 | 113174 | Watertown, NY |   |
| 1012 | 2482 | 1 | 3 | 1 | 1 | 2026-05-26T09:13Z | 7387 | 113174 | Watertown, NY |   |
| 1012 | 2483 | 1 | 4 | 1 | 2 | 2026-05-26T13:40Z | 7387 | 113438 | 4 mi N Frackville, PA |   |
| 1012 | 2484 | 1 | 3 | 1 | 1 | 2026-05-26T14:24Z | 7387 | 113438 | 4 mi N Frackville, PA |   |
| 1012 | 2485 | 1 | 4 | 1 | 2 | 2026-05-26T16:49Z | 7387 | 113576 | 6 mi S Whitney Point, NY |   |
| 1012 | 2486 | 1 | 3 | 1 | 1 | 2026-05-26T17:06Z | 7387 | 113576 | 6 mi S Whitney Point, NY |   |
| 1012 | 2487 | 1 | 4 | 1 | 2 | 2026-05-26T19:29Z | 7387 | 113710 | Watertown, NY |   |
| 1012 | 2488 | 1 | 1 | 1 | 2 | 2026-05-26T19:42Z | 7387 | 113710 | Watertown, NY |   |
| 1012 | 2489 | 4 | 1 | 1 | 2 | 2026-05-26T19:43Z | 7387 |   |   |   |
| 1012 | 2490 | 1 | 4 | 1 | 2 | 2026-05-27T09:12Z | 7387 | 113710 | Watertown, NY |   |
| 1012 | 2491 | 1 | 3 | 1 | 1 | 2026-05-27T09:26Z | 7387 | 113710 | Watertown, NY |   |
| 1012 | 2492 | 1 | 4 | 1 | 2 | 2026-05-27T11:15Z | 7387 | 113815 | Cortland, NY |   |
| 1012 | 2493 | 1 | 3 | 1 | 1 | 2026-05-27T11:20Z | 7387 | 113815 | Cortland, NY |   |
| 1012 | 2494 | 1 | 1 | 1 | 2 | 2026-05-27T13:29Z | 7387 | 113940 | 13 mi N Hazleton, PA |   |
| 1012 | 2495 | 1 | 3 | 1 | 1 | 2026-05-27T14:13Z | 7387 | 113940 | 13 mi N Hazleton, PA |   |
| 1012 | 2496 | 1 | 4 | 1 | 2 | 2026-05-27T16:34Z | 7387 | 114086 | 8 mi N Whitney Point, NY |   |
| 1012 | 2497 | 1 | 3 | 1 | 1 | 2026-05-27T16:49Z | 7387 | 114086 | 8 mi N Whitney Point, NY |   |
| 1012 | 2498 | 1 | 4 | 1 | 2 | 2026-05-27T18:50Z | 7387 | 114206 | Watertown, NY |   |
| 1012 | 2499 | 1 | 1 | 1 | 2 | 2026-05-27T19:13Z | 7387 | 114206 | Watertown, NY |   |
| 1012 | 2500 | 4 | 1 | 1 | 2 | 2026-05-27T19:18Z | 7387 |   |   |   |
| 1012 | 2501 | 1 | 4 | 1 | 2 | 2026-05-28T08:45Z | 7387 | 114206 | Watertown, NY |   |
| 1012 | 2502 | 1 | 3 | 1 | 1 | 2026-05-28T08:59Z | 7387 | 114206 | Watertown, NY |   |
| 1012 | 2503 | 1 | 1 | 1 | 2 | 2026-05-28T13:29Z | 7387 | 114472 | 2 mi N Frackville, PA |   |
| 1012 | 2504 | 1 | 3 | 1 | 1 | 2026-05-28T14:13Z | 7387 | 114472 | 2 mi N Frackville, PA |   |
| 1012 | 2505 | 1 | 4 | 1 | 2 | 2026-05-28T18:20Z | 7387 | 114726 | 2 mi N Liverpool, NY |   |
| 1012 | 2506 | 1 | 3 | 1 | 1 | 2026-05-28T18:54Z | 7387 | 114726 | 2 mi N Liverpool, NY |   |
| 1012 | 2507 | 1 | 4 | 1 | 2 | 2026-05-28T20:01Z | 7387 | 114790 | Watertown, NY |   |
| 1012 | 2508 | 1 | 1 | 1 | 2 | 2026-05-28T20:13Z | 7387 | 114790 | Watertown, NY |   |
| 1012 | 2509 | 4 | 1 | 1 | 2 | 2026-05-28T20:17Z | 7387 |   |   |   |
| 1012 | 2510 | 1 | 4 | 1 | 2 | 2026-05-29T08:48Z | 7387 | 114790 | Watertown, NY |   |
| 1012 | 2511 | 1 | 3 | 1 | 1 | 2026-05-29T09:12Z | 7387 | 114790 | Watertown, NY |   |
| 1012 | 2512 | 1 | 4 | 1 | 2 | 2026-05-29T13:28Z | 7387 | 115046 | 12 mi N Frackville, PA |   |
| 1012 | 2513 | 3 | 2 | 1 | 2 | 2026-05-29T13:30Z | 7387 | 115046 | 12 mi N Frackville, PA |   |
| 1012 | 2514 | 3 | 0 | 1 | 2 | 2026-05-29T13:37Z | 7387 | 115046 | 12 mi N Frackville, PA |   |
| 1012 | 2515 | 1 | 3 | 1 | 1 | 2026-05-29T14:22Z | 7387 | 115046 | 12 mi N Frackville, PA |   |
| 1012 | 2516 | 1 | 4 | 1 | 2 | 2026-05-29T17:21Z | 7387 | 115235 | 6 mi S Whitney Point, NY |   |
| 1012 | 2517 | 1 | 3 | 1 | 1 | 2026-05-29T17:34Z | 7387 | 115235 | 6 mi S Whitney Point, NY |   |
| 1012 | 2518 | 1 | 4 | 1 | 2 | 2026-05-29T19:46Z | 7387 | 115369 | Watertown, NY |   |
| 1012 | 2519 | 1 | 1 | 1 | 2 | 2026-05-29T20:09Z | 7387 | 115369 | Watertown, NY |   |
| 1012 | 2520 | 4 | 1 | 1 | 2 | 2026-05-29T20:14Z | 7387 |   |   |   |
| 1012 | 2521 | 1 | 4 | 1 | 2 | 2026-06-01T09:12Z | 7387 | 115369 | Watertown, NY |   |
| 1012 | 2522 | 1 | 3 | 1 | 1 | 2026-06-01T09:34Z | 7387 | 115369 | Watertown, NY |   |
| 1012 | 2523 | 1 | 4 | 1 | 2 | 2026-06-01T13:35Z | 7387 | 115606 | 6 mi N Hazleton, PA |   |
| 1012 | 2524 | 1 | 3 | 1 | 1 | 2026-06-01T14:36Z | 7387 | 115606 | 6 mi N Hazleton, PA |   |
| 1012 | 2525 | 1 | 4 | 1 | 2 | 2026-06-01T16:08Z | 7387 | 115695 | 13 mi S Great Bend, PA |   |
| 1012 | 2526 | 1 | 3 | 1 | 1 | 2026-06-01T16:39Z | 7387 | 115695 | 13 mi S Great Bend, PA |   |
| 1012 | 2527 | 1 | 4 | 1 | 2 | 2026-06-01T19:26Z | 7387 | 115869 | Watertown, NY |   |
| 1012 | 2528 | 1 | 1 | 1 | 2 | 2026-06-01T19:46Z | 7387 | 115869 | Watertown, NY |   |
| 1012 | 2529 | 4 | 1 | 1 | 2 | 2026-06-01T19:52Z | 7387 |   |   |   |
| 1012 | 2530 | 1 | 4 | 1 | 2 | 2026-06-02T09:03Z | 7387 | 115869 | Watertown, NY |   |
| 1012 | 2531 | 1 | 3 | 1 | 1 | 2026-06-02T09:26Z | 7387 | 115869 | Watertown, NY |   |
| 1012 | 2532 | 1 | 4 | 1 | 2 | 2026-06-02T12:00Z | 7387 | 116017 | 2 mi S Binghamton, NY |   |
| 1012 | 2533 | 1 | 3 | 1 | 1 | 2026-06-02T12:07Z | 7387 | 116017 | 2 mi S Binghamton, NY |   |
| 1012 | 2534 | 1 | 4 | 1 | 2 | 2026-06-02T13:44Z | 7387 | 116108 | 4 mi N Hazleton, PA |   |
| 1012 | 2535 | 1 | 1 | 1 | 2 | 2026-06-02T13:54Z | 7387 | 116108 | 4 mi N Hazleton, PA |   |
| 1012 | 2536 | 1 | 3 | 1 | 1 | 2026-06-02T14:27Z | 7387 | 116108 | 4 mi N Hazleton, PA |   |
| 1012 | 2537 | 1 | 4 | 1 | 2 | 2026-06-02T17:06Z | 7387 | 116269 | 3 mi N Whitney Point, NY |   |
| 1012 | 2538 | 1 | 3 | 1 | 1 | 2026-06-02T17:32Z | 7387 | 116269 | 3 mi N Whitney Point, NY |   |

… (7,264 more rows in the original file)

## hos\_recap\_run4471.csv

[Open the file](inputs/hos_recap_run4471.csv) · CSV table, 53 KB

| run\_id | driver\_id | terminal | log\_date | off\_h | sb\_h | drive\_h | on\_h | cycle\_total\_h | cycle\_avail\_h | restart\_credited | first\_on\_duty\_local | rest\_credit\_h |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4471 | 1012 | WTN | 2026-05-31 | 24.00 | 0.00 | 0.00 | 0.00 | 42.20 | 27.80 | N |   |   |
| 4471 | 1012 | WTN | 2026-06-01 | 13.43 | 0.00 | 8.33 | 2.23 | 10.57 | 59.43 | Y | 06/01 05:12 | 61.00 |
| 4471 | 1012 | WTN | 2026-06-02 | 13.78 | 0.00 | 8.95 | 1.27 | 20.78 | 49.22 | N | 06/02 05:03 | 13.25 |
| 4471 | 1012 | WTN | 2026-06-03 | 16.08 | 0.00 | 6.83 | 1.08 | 28.70 | 41.30 | N | 06/03 06:20 | 14.50 |
| 4471 | 1012 | WTN | 2026-06-04 | 14.67 | 0.00 | 7.83 | 1.50 | 38.03 | 31.97 | N | 06/04 08:10 | 10.50 |
| 4471 | 1012 | WTN | 2026-06-05 | 13.73 | 0.00 | 9.08 | 1.18 | 48.30 | 21.70 | N | 06/05 05:14 | 11.25 |
| 4471 | 1012 | WTN | 2026-06-06 | 24.00 | 0.00 | 0.00 | 0.00 | 48.30 | 21.70 | N |   |   |
| 4471 | 1012 | WTN | 2026-06-07 | 24.00 | 0.00 | 0.00 | 0.00 | 48.30 | 21.70 | N |   |   |
| 4471 | 1012 | WTN | 2026-06-08 | 13.03 | 0.00 | 8.90 | 2.07 | 10.97 | 59.03 | Y | 06/08 05:04 | 61.00 |
| 4471 | 1012 | WTN | 2026-06-09 | 12.80 | 0.00 | 9.05 | 2.15 | 22.17 | 47.83 | N | 06/09 05:15 | 13.25 |
| 4471 | 1012 | WTN | 2026-06-10 | 13.27 | 0.00 | 8.97 | 1.77 | 32.90 | 37.10 | N | 06/10 05:09 | 12.75 |
| 4471 | 1012 | WTN | 2026-06-11 | 14.53 | 0.00 | 8.47 | 1.00 | 42.37 | 27.63 | N | 06/11 05:11 | 13.25 |
| 4471 | 1012 | WTN | 2026-06-12 | 13.83 | 0.00 | 9.10 | 1.07 | 52.53 | 17.47 | N | 06/12 05:18 | 14.00 |
| 4471 | 1012 | WTN | 2026-06-13 | 24.00 | 0.00 | 0.00 | 0.00 | 52.53 | 17.47 | N |   |   |
| 4471 | 1093 | WTN | 2026-05-31 | 14.78 | 0.00 | 7.80 | 1.42 | 9.22 | 60.78 | Y | 05/31 05:32 | 36.50 |
| 4471 | 1093 | WTN | 2026-06-01 | 15.05 | 0.00 | 7.53 | 1.42 | 18.17 | 51.83 | N | 06/01 05:35 | 14.25 |
| 4471 | 1093 | WTN | 2026-06-02 | 14.85 | 0.00 | 7.73 | 1.42 | 27.32 | 42.68 | N | 06/02 05:25 | 14.25 |
| 4471 | 1093 | WTN | 2026-06-03 | 14.90 | 0.00 | 7.68 | 1.42 | 36.42 | 33.58 | N | 06/03 05:30 | 14.25 |
| 4471 | 1093 | WTN | 2026-06-04 | 15.32 | 0.00 | 7.27 | 1.42 | 45.10 | 24.90 | N | 06/04 05:38 | 14.50 |
| 4471 | 1093 | WTN | 2026-06-05 | 14.90 | 0.00 | 7.68 | 1.42 | 54.20 | 15.80 | N | 06/05 05:28 | 14.50 |
| 4471 | 1093 | WTN | 2026-06-06 | 15.20 | 0.00 | 7.38 | 1.42 | 63.00 | 7.00 | N | 06/06 05:37 | 14.50 |
| 4471 | 1093 | WTN | 2026-06-07 | 15.67 | 0.00 | 7.08 | 1.25 | 71.33 | 0.00 | N | 06/07 06:00 | 15.00 |
| 4471 | 1093 | WTN | 2026-06-08 | 24.00 | 0.00 | 0.00 | 0.00 | 62.12 | 7.88 | N |   |   |
| 4471 | 1093 | WTN | 2026-06-09 | 24.00 | 0.00 | 0.00 | 0.00 | 53.17 | 16.83 | N |   |   |
| 4471 | 1093 | WTN | 2026-06-10 | 13.33 | 0.00 | 8.33 | 2.33 | 10.67 | 59.33 | Y | 06/10 05:45 | 63.50 |
| 4471 | 1093 | WTN | 2026-06-11 | 13.33 | 0.00 | 8.33 | 2.33 | 21.33 | 48.67 | N | 06/11 05:45 | 13.25 |
| 4471 | 1093 | WTN | 2026-06-12 | 13.33 | 0.00 | 8.33 | 2.33 | 32.00 | 38.00 | N | 06/12 05:45 | 13.25 |
| 4471 | 1093 | WTN | 2026-06-13 | 24.00 | 0.00 | 0.00 | 0.00 | 32.00 | 38.00 | N |   |   |
| 4471 | 1129 | WTN | 2026-05-31 | 24.00 | 0.00 | 0.00 | 0.00 | 41.65 | 28.35 | N |   |   |
| 4471 | 1129 | WTN | 2026-06-01 | 13.50 | 0.00 | 8.18 | 2.32 | 10.50 | 59.50 | Y | 06/01 05:43 | 61.25 |
| 4471 | 1129 | WTN | 2026-06-02 | 12.27 | 0.00 | 9.73 | 2.00 | 22.23 | 47.77 | N | 06/02 05:44 | 13.50 |
| 4471 | 1129 | WTN | 2026-06-03 | 15.00 | 0.00 | 8.10 | 0.90 | 31.23 | 38.77 | N | 06/03 05:16 | 11.75 |
| 4471 | 1129 | WTN | 2026-06-04 | 13.45 | 0.00 | 9.50 | 1.05 | 41.78 | 28.22 | N | 06/04 05:17 | 14.25 |
| 4471 | 1129 | WTN | 2026-06-05 | 14.40 | 0.00 | 8.63 | 0.97 | 51.38 | 18.62 | N | 06/05 05:27 | 12.75 |
| 4471 | 1129 | WTN | 2026-06-06 | 24.00 | 0.00 | 0.00 | 0.00 | 51.38 | 18.62 | N |   |   |
| 4471 | 1129 | WTN | 2026-06-07 | 24.00 | 0.00 | 0.00 | 0.00 | 51.38 | 18.62 | N |   |   |
| 4471 | 1129 | WTN | 2026-06-08 | 13.92 | 0.00 | 8.93 | 1.15 | 10.08 | 59.92 | Y | 06/08 05:19 | 61.25 |
| 4471 | 1129 | WTN | 2026-06-09 | 13.42 | 0.00 | 8.57 | 2.02 | 20.67 | 49.33 | N | 06/09 05:41 | 13.75 |
| 4471 | 1129 | WTN | 2026-06-10 | 13.08 | 0.00 | 9.53 | 1.38 | 31.58 | 38.42 | N | 06/10 05:24 | 13.25 |
| 4471 | 1129 | WTN | 2026-06-11 | 14.02 | 0.00 | 8.92 | 1.07 | 41.57 | 28.43 | N | 06/11 05:32 | 12.25 |
| 4471 | 1129 | WTN | 2026-06-12 | 14.38 | 0.00 | 8.58 | 1.03 | 51.18 | 18.82 | N | 06/12 05:10 | 13.00 |
| 4471 | 1129 | WTN | 2026-06-13 | 24.00 | 0.00 | 0.00 | 0.00 | 51.18 | 18.82 | N |   |   |
| 4471 | 1160 | WTN | 2026-05-31 | 24.00 | 0.00 | 0.00 | 0.00 | 48.62 | 21.38 | N |   |   |
| 4471 | 1160 | WTN | 2026-06-01 | 24.00 | 0.00 | 0.00 | 0.00 | 48.62 | 21.38 | N |   |   |
| 4471 | 1160 | WTN | 2026-06-02 | 13.17 | 0.00 | 9.55 | 1.28 | 10.83 | 59.17 | Y | 06/02 06:18 | 62.50 |
| 4471 | 1160 | WTN | 2026-06-03 | 13.75 | 0.00 | 8.72 | 1.53 | 21.08 | 48.92 | N | 06/03 06:09 | 12.25 |
| 4471 | 1160 | WTN | 2026-06-04 | 14.30 | 0.00 | 8.58 | 1.12 | 30.78 | 39.22 | N | 06/04 05:44 | 13.25 |
| 4471 | 1160 | WTN | 2026-06-05 | 13.78 | 0.00 | 9.05 | 1.17 | 41.00 | 29.00 | N | 06/05 06:00 | 14.00 |
| 4471 | 1160 | WTN | 2026-06-06 | 12.83 | 0.00 | 9.77 | 1.40 | 52.17 | 17.83 | N | 06/06 06:16 | 13.50 |
| 4471 | 1160 | WTN | 2026-06-07 | 24.00 | 0.00 | 0.00 | 0.00 | 52.17 | 17.83 | N |   |   |
| 4471 | 1160 | WTN | 2026-06-08 | 24.00 | 0.00 | 0.00 | 0.00 | 52.17 | 17.83 | N |   |   |
| 4471 | 1160 | WTN | 2026-06-09 | 13.08 | 0.00 | 9.47 | 1.45 | 10.92 | 59.08 | Y | 06/09 05:49 | 59.75 |
| 4471 | 1160 | WTN | 2026-06-10 | 13.03 | 0.00 | 9.67 | 1.30 | 21.88 | 48.12 | N | 06/10 06:13 | 13.00 |
| 4471 | 1160 | WTN | 2026-06-11 | 12.95 | 0.00 | 9.07 | 1.98 | 32.93 | 37.07 | N | 06/11 06:00 | 12.25 |
| 4471 | 1160 | WTN | 2026-06-12 | 13.55 | 0.00 | 9.65 | 0.80 | 43.38 | 26.62 | N | 06/12 05:51 | 12.75 |
| 4471 | 1160 | WTN | 2026-06-13 | 13.50 | 0.00 | 8.73 | 1.77 | 53.88 | 16.12 | N | 06/13 06:02 | 12.75 |
| 4471 | 1184 | WTN | 2026-05-31 | 24.00 | 0.00 | 0.00 | 0.00 | 40.58 | 29.42 | N |   |   |
| 4471 | 1184 | WTN | 2026-06-01 | 12.72 | 0.00 | 9.83 | 1.45 | 11.28 | 58.72 | Y | 06/01 05:16 | 61.75 |
| 4471 | 1184 | WTN | 2026-06-02 | 14.97 | 0.00 | 8.07 | 0.97 | 20.32 | 49.68 | N | 06/02 05:18 | 12.25 |

… (669 more rows in the original file)

## hos\_violations\_run4471.csv

[Open the file](inputs/hos_violations_run4471.csv) · CSV table, 3 KB

| violation\_id | run\_id | driver\_id | terminal | log\_date | rule\_code | start\_utc | start\_local | over\_min | limit\_min |
|---|---|---|---|---|---|---|---|---|---|
| 4471-001 | 4471 | 1012 | WTN | 2026-06-03 | W14 | 2026-06-04T00:20Z | 2026-06-03 20:20 | 60 | 840 |
| 4471-002 | 4471 | 1093 | WTN | 2026-06-07 | C70 | 2026-06-07T17:00Z | 2026-06-07 13:00 | 60 | 4200 |
| 4471-003 | 4471 | 1184 | WTN | 2026-06-03 | D11 | 2026-06-03T21:10Z | 2026-06-03 17:10 | 22 | 660 |
| 4471-004 | 4471 | 1205 | WTN | 2026-06-08 | W14 | 2026-06-08T23:20Z | 2026-06-08 19:20 | 60 | 840 |
| 4471-005 | 4471 | 1266 | WTN | 2026-06-03 | W14 | 2026-06-03T08:30Z | 2026-06-03 04:30 | 440 | 840 |
| 4471-006 | 4471 | 1266 | WTN | 2026-06-03 | D11 | 2026-06-03T09:30Z | 2026-06-03 05:30 | 380 | 660 |
| 4471-007 | 4471 | 1342 | CAR | 2026-06-04 | B30 | 2026-06-04T17:52Z | 2026-06-04 13:52 | 18 | 480 |
| 4471-008 | 4471 | 1342 | CAR | 2026-06-11 | W14 | 2026-06-11T23:05Z | 2026-06-11 19:05 | 12 | 840 |
| 4471-009 | 4471 | 1388 | WTN | 2026-06-13 | B30 | 2026-06-13T18:22Z | 2026-06-13 14:22 | 36 | 480 |
| 4471-010 | 4471 | 1421 | WTN | 2026-06-11 | B30 | 2026-06-11T22:10Z | 2026-06-11 18:10 | 32 | 480 |
| 4471-011 | 4471 | 1421 | WTN | 2026-06-11 | D11 | 2026-06-11T22:25Z | 2026-06-11 18:25 | 17 | 780 |
| 4471-012 | 4471 | 1421 | WTN | 2026-06-11 | W14 | 2026-06-11T22:30Z | 2026-06-11 18:30 | 12 | 840 |
| 4471-013 | 4471 | 1507 | CAR | 2026-06-09 | B30 | 2026-06-09T18:16Z | 2026-06-09 14:16 | 26 | 480 |
| 4471-014 | 4471 | 1533 | CAR | 2026-06-09 | W14 | 2026-06-09T23:00Z | 2026-06-09 19:00 | 30 | 840 |
| 4471-015 | 4471 | 1578 | CAR | 2026-06-05 | W14 | 2026-06-05T23:30Z | 2026-06-05 19:30 | 75 | 840 |
| 4471-016 | 4471 | 1590 | CAR | 2026-06-12 | B30 | 2026-06-12T07:54Z | 2026-06-12 03:54 | 102 | 480 |
| 4471-017 | 4471 | 1619 | CAR | 2026-06-04 | B30 | 2026-06-04T17:47Z | 2026-06-04 13:47 | 53 | 480 |
| 4471-018 | 4471 | 1660 | CAR | 2026-06-08 | C70 | 2026-06-08T19:15Z | 2026-06-08 15:15 | 430 | 4200 |
| 4471-019 | 4471 | 1660 | CAR | 2026-06-09 | C70 | 2026-06-09T18:31Z | 2026-06-09 14:31 | 459 | 4200 |
| 4471-020 | 4471 | 1660 | CAR | 2026-06-10 | C70 | 2026-06-10T20:07Z | 2026-06-10 16:07 | 193 | 4200 |
| 4471-021 | 4471 | 1733 | CAR | 2026-06-12 | B30 | 2026-06-12T17:28Z | 2026-06-12 13:28 | 177 | 480 |
| 4471-022 | 4471 | 2071 | SYR | 2026-06-13 | W14 | 2026-06-13T23:10Z | 2026-06-13 19:10 | 35 | 840 |
| 4471-023 | 4471 | 2155 | SYR | 2026-06-02 | B30 | 2026-06-02T18:00Z | 2026-06-02 14:00 | 40 | 480 |
| 4471-024 | 4471 | 2218 | SYR | 2026-06-10 | D11 | 2026-06-10T21:05Z | 2026-06-10 17:05 | 9 | 660 |
| 4471-025 | 4471 | 2290 | SYR | 2026-06-09 | B30 | 2026-06-09T08:57Z | 2026-06-09 04:57 | 92 | 480 |
| 4471-026 | 4471 | 2290 | SYR | 2026-06-10 | B30 | 2026-06-10T08:25Z | 2026-06-10 04:25 | 30 | 480 |
| 4471-027 | 4471 | 2344 | SYR | 2026-06-04 | W14 | 2026-06-04T23:30Z | 2026-06-04 19:30 | 95 | 840 |
| 4471-028 | 4471 | 2409 | SYR | 2026-06-08 | C70 | 2026-06-08T22:40Z | 2026-06-08 18:40 | 225 | 4200 |
| 4471-029 | 4471 | 2409 | SYR | 2026-06-09 | C70 | 2026-06-09T22:34Z | 2026-06-09 18:34 | 96 | 4200 |
| 4471-030 | 4471 | 3052 | JOL | 2026-06-09 | B30 | 2026-06-09T18:56Z | 2026-06-09 13:56 | 42 | 480 |
| 4471-031 | 4471 | 3108 | JOL | 2026-06-08 | C70 | 2026-06-09T03:24Z | 2026-06-08 22:24 | 36 | 4200 |
| 4471-032 | 4471 | 3140 | JOL | 2026-06-13 | B30 | 2026-06-13T18:54Z | 2026-06-13 13:54 | 7 | 480 |
| 4471-033 | 4471 | 3227 | JOL | 2026-06-04 | B30 | 2026-06-04T08:34Z | 2026-06-04 03:34 | 23 | 480 |
| 4471-034 | 4471 | 3316 | JOL | 2026-06-10 | C70 | 2026-06-10T17:35Z | 2026-06-10 12:35 | 80 | 4200 |

## log\_annotations.csv

[Open the file](inputs/log_annotations.csv) · CSV table, 4 KB

| driver\_id | log\_date | entered\_local | code | text |
|---|---|---|---|---|
| 3052 | 2026-06-01 | 06:50 | NOTE | PALLET JACK BATTERY DEAD |
| 1578 | 2026-06-01 | 08:08 | NOTE | CUSTOMER REFUSED 2 SKIDS |
| 2010 | 2026-06-01 | 08:38 | NOTE | HEAVY RAIN 81, NO DELAY |
| 1266 | 2026-06-01 | 11:14 | NOTE | CONSTRUCTION ZONE SLOW, POSTED LAST WEEK |
| 2409 | 2026-06-01 | 15:57 | NOTE | TABLET REBOOT, NO DATA LOST |
| 1590 | 2026-06-01 | 23:51 | NOTE | REEFER ALARM CLEARED |
| 1687 | 2026-06-02 | 07:19 | NOTE | TRAILER SWAP 53-20881 |
| 3253 | 2026-06-02 | 07:49 | NOTE | SEAL # VERIFIED |
| 2126 | 2026-06-02 | 08:55 | NOTE | TRAILER SWAP 53-20881 |
| 1342 | 2026-06-02 | 10:19 | NOTE | DVIR DEFECT NOTED - MUDFLAP |
| 3227 | 2026-06-02 | 23:20 | NOTE | LEFT MARKER LIGHT OUT, REPAIRED AT TERMINAL |
| 3194 | 2026-06-02 | 23:23 | NOTE | CONSTRUCTION ZONE SLOW, POSTED LAST WEEK |
| 2344 | 2026-06-03 | 06:53 | NOTE | HEAVY RAIN 81, NO DELAY |
| 2010 | 2026-06-03 | 07:01 | NOTE | SEAL # VERIFIED |
| 2155 | 2026-06-03 | 07:28 | NOTE | CONSTRUCTION ZONE SLOW, POSTED LAST WEEK |
| 2218 | 2026-06-03 | 08:28 | NOTE | TRAILER SWAP 53-20881 |
| 1455 | 2026-06-04 | 06:21 | NOTE | FUEL PUMP 6 DOWN, WAITED |
| 1388 | 2026-06-04 | 07:04 | NOTE | REEFER ALARM CLEARED |
| 2126 | 2026-06-04 | 09:43 | NOTE | DVIR DEFECT NOTED - MUDFLAP |
| 2187 | 2026-06-04 | 11:25 | NOTE | TRAINING VIDEO DONE |
| 1714 | 2026-06-04 | 12:19 | NOTE | CONSTRUCTION ZONE SLOW, POSTED LAST WEEK |
| 2344 | 2026-06-04 | 15:55 | ADV | I-90 EB CLOSED AT LEROY, HAZMAT ROLLOVER AFTER I WAS ROLLING, HELD THEN RT 5 |
| 2409 | 2026-06-04 | 18:38 | NOTE | DVIR DEFECT NOTED - MUDFLAP |
| 2290 | 2026-06-04 | 20:28 | NOTE | SEAL # VERIFIED |
| 3160 | 2026-06-04 | 23:20 | NOTE | SCALE BYPASS GREEN |
| 1388 | 2026-06-05 | 06:22 | NOTE | SCALE BYPASS GREEN |
| 1578 | 2026-06-05 | 07:35 | NOTE | TABLET REBOOT, NO DATA LOST |
| 2033 | 2026-06-05 | 09:34 | NOTE | ROADSIDE INSP LVL 3, NO VIOLATIONS |
| 1160 | 2026-06-05 | 12:31 | NOTE | HEAVY RAIN 81, NO DELAY |
| 3285 | 2026-06-05 | 14:18 | NOTE | LATE LOAD FROM DOCK 14 |
| 1578 | 2026-06-05 | 17:10 | ADV | USUAL FRIDAY BACKUP SCRANTON 81/84 SPLIT, KNEW IT WOULD BE SLOW |
| 3108 | 2026-06-05 | 22:07 | NOTE | DVIR DEFECT NOTED - MUDFLAP |
| 2371 | 2026-06-06 | 08:27 | NOTE | DVIR DEFECT NOTED - MUDFLAP |
| 2409 | 2026-06-06 | 20:06 | NOTE | SCALE BYPASS GREEN |
| 1093 | 2026-06-07 | 12:03 | NOTE | TABLET REBOOT, NO DATA LOST |
| 3160 | 2026-06-07 | 20:52 | NOTE | REEFER ALARM CLEARED |
| 1619 | 2026-06-08 | 06:50 | NOTE | DVIR DEFECT NOTED - MUDFLAP |
| 1687 | 2026-06-08 | 11:26 | NOTE | HEAVY RAIN 81, NO DELAY |
| 1318 | 2026-06-08 | 14:51 | NOTE | CUSTOMER REFUSED 2 SKIDS |
| 1205 | 2026-06-08 | 16:40 | ADV | HAIL AND FLASH FLOODING 81 AT CENTRAL SQUARE, ROAD SHUT, NOT FORECAST AT DISPATCH |
| 3227 | 2026-06-08 | 21:59 | NOTE | SCALE BYPASS GREEN |
| 3285 | 2026-06-09 | 07:56 | NOTE | REEFER ALARM CLEARED |
| 1012 | 2026-06-09 | 08:54 | NOTE | HEAVY RAIN 81, NO DELAY |
| 2155 | 2026-06-09 | 08:54 | NOTE | HEAVY RAIN 81, NO DELAY |
| 2010 | 2026-06-09 | 09:40 | NOTE | SCALE BYPASS GREEN |
| 1578 | 2026-06-09 | 09:54 | NOTE | LEFT MARKER LIGHT OUT, REPAIRED AT TERMINAL |
| 2262 | 2026-06-09 | 12:09 | NOTE | ROADSIDE INSP LVL 3, NO VIOLATIONS |
| 2098 | 2026-06-09 | 20:00 | NOTE | FUEL PUMP 6 DOWN, WAITED |
| 2218 | 2026-06-10 | 07:39 | NOTE | SCALE BYPASS GREEN |
| 1160 | 2026-06-10 | 10:14 | NOTE | TRAINING VIDEO DONE |
| 1421 | 2026-06-10 | 11:15 | NOTE | TABLET REBOOT, NO DATA LOST |
| 1318 | 2026-06-10 | 17:09 | NOTE | TRAILER SWAP 53-20881 |
| 3052 | 2026-06-11 | 08:26 | NOTE | DVIR DEFECT NOTED - MUDFLAP |
| 2187 | 2026-06-11 | 09:37 | NOTE | DVIR DEFECT NOTED - MUDFLAP |
| 1160 | 2026-06-11 | 12:28 | NOTE | LATE LOAD FROM DOCK 14 |
| 2187 | 2026-06-11 | 13:20 | ADV | CRASH I-90 W OF DUNKIRK THEN SINGLE LANE, NOT POSTED AT DISPATCH |
| 1421 | 2026-06-11 | 14:05 | ADV | DENSE FOG 81 HAZLETON TO CLARKS SUMMIT, 35 MPH, NOT IN FORECAST AT DISPATCH |
| 3052 | 2026-06-12 | 08:50 | NOTE | DVIR DEFECT NOTED - MUDFLAP |
| 2010 | 2026-06-12 | 10:24 | NOTE | REEFER ALARM CLEARED |

… (3 more rows in the original file)

## screen\_dashboard\_run4471.png

[Open the file](inputs/screen_dashboard_run4471.png) · picture, 44 KB

Picture, 1440 x 860 pixels (44 KB).

## screen\_dayview\_1184\_0603.png

[Open the file](inputs/screen_dayview_1184_0603.png) · picture, 53 KB

Picture, 1440 x 860 pixels (53 KB).

## screen\_dayview\_3108\_0608.png

[Open the file](inputs/screen_dayview_3108_0608.png) · picture, 54 KB

Picture, 1440 x 860 pixels (54 KB).
