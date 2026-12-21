# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## T6\_P10\_report\_workbook.xlsx

[Open the file](output/T6_P10_report_workbook.xlsx) · Excel workbook, 296 KB

**Sheet: Summary**

| Team 6, Period 10 FY2026: numbers behind the report |   |   |
|---|---|---|
| September 28 to October 25, 2026. Every number in the report is here, linked to the sheet that works it out. |   |   |
| Number | Value | Where it comes from |
| Good units | 316 | Output |
| Plan | 336 | Output |
| Over / short | -20 | Output |
| Good units, week of 10/19 | 101 | Output. 107 pack scans less 6 on hold |
| Hours worked | 3310.5 | Labor |
| Earned hours | 2538.1 | Labor |
| Labor efficiency | 0.7667 | Labor |
| First pass yield, leak check | 0.9618 | Yield |
| First pass yield, run test | 0.8809 | Yield |
| First pass yield, final | 0.9749 | Yield |
| Downtime, minutes | 3342 | Downtime |
| In process at close | 34 | WIP and holds |
| On open hold at close | 6 | WIP and holds |
| Question 1: units lost to the motor shortage | 3 | Q1 Motor claim |
| Question 1: fan switch failures, bay time in units | 21.481 | Q1b Substitute motors. Not in the claim number |
| Question 2: build hours finished, first shift | 1187.7 | Q2 Shifts |
| Question 2: build hours finished, second shift | 1197.3 | Q2 Shifts |
| Question 3: test hours over or short, Mercado in, no WG-23S moved | -76.526 | Q3 P11 capacity |
| Question 3: fewest WG-23S to move | 26 | Q3 P11 capacity |
| Question 3: cushion with 30 moved, hours | 13.474 | Q3 P11 capacity |
| P11 good units expected | 354 | Q3 P11 capacity |
| Judgment calls |   |   |
| 1. Run test yield: five first tests cut off by the power dip or the dead logger are judged on the next test. Counting every cut test as a miss gives 86.8%. |   |   |
| 2. Motor claim: 3 is direct loss only. The fan switch failures are shown apart because the switch was ours to check. |   |   |
| 3. Bay rate for P11 is the P9 actual, 14.4 good test hours per bay per day, not last week. |   |   |
| 4. P11 need includes P10 shorts and gives credit for the 13 extra WG-23S. |   |   |
| 5. QA inspector hours are not in hours worked. They are not in the Team 6 clock file. |   |   |
| 6. Bay 7 tester is counted at 8 hours a shift, 5 on second shift 10/21, from the shift log. |   |   |
| How to use it |   |   |
| Kelly: Q1 Motor claim is the sheet for Corvane. Print or PDF that one sheet. The other sheets are internal. Jennifer: Q3 P11 capacity. Change the blue cells. D\_ sheets are the source files, unchanged, with the columns we added on the right. |   |   |

**Sheet: Q1 Motor claim**

| Fan motor shortage: units lost, October 5 to 16, 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| How the number is worked out, start to finish. This sheet stands on its own and prints on its own. |   |   |   |   |   |   |   |
| Units lost to the shortage | 3 |   |   |   |   |   |   |
| A motor stop at station 20 only loses a unit if it leaves a run test bay empty. Every unit needs 3 to 6 hours in a bay, the bays run at their limit, and an hour a bay stands empty cannot be made up. When units are already waiting for test, a stop at station 20 only makes the wait shorter. |   |   |   |   |   |   |   |
| Step 1. The motor stops (andon, station 20) |   |   |   |   |   |   |   |
| Event | From | To | Minutes | Comment |   |   |   |
| AN-70439 | 2026-10-05 13:10 | 2026-10-05 18:30 | 320 | No motor kits at station |   |   |   |
| AN-70442 | 2026-10-06 06:00 | 2026-10-06 11:45 | 345 | No EM-118 fan motor kits |   |   |   |
| AN-70451 | 2026-10-07 09:20 | 2026-10-07 14:30 | 310 | Waiting on fan motors, Corvane short again |   |   |   |
| AN-70454 | 2026-10-07 18:00 | 2026-10-07 23:00 | 300 | No EM-118 fan motor kits |   |   |   |
| AN-70460 | 2026-10-09 06:00 | 2026-10-09 09:50 | 230 | Out of fan motors |   |   |   |
| AN-70469 | 2026-10-12 14:30 | 2026-10-12 19:00 | 270 | No motor kits at station |   |   |   |
| AN-70475 | 2026-10-13 06:00 | 2026-10-13 12:20 | 380 | Out of fan motors |   |   |   |
| AN-70508 | 2026-10-15 17:10 | 2026-10-15 23:00 | 350 | No EM-118 fan motor kits |   |   |   |
| AN-70514 | 2026-10-16 06:00 | 2026-10-16 08:30 | 150 | Out of fan motors |   |   |   |
| Total |   |   | 2655 | 44.25 |   |   |   |
| Step 2. Station 20 caught up inside each week |   |   |   |   |   |   |   |
| Units finished | 9/28 | 10/5 | 10/12 | 10/19 |   |   |   |
| Motor stop minutes | 0 | 1505 | 1150 | 0 |   |   |   |
| Station 20 (coil, fans, braze) | 84 | 83 | 82 | 88 |   |   |   |
| Station 50 (feeds run test) | 83 | 84 | 80 | 95 |   |   |   |
| Step 3. When a bay stood empty with nothing to load: Tuesday 10/6 only |   |   |   |   |   |   |   |
| Run test bay, 10/6 | Empty from | To | Minutes empty | Less normal changeover | Minutes lost | Next unit in |   |
| Bay 1 | 2026-10-06 14:52 | 2026-10-06 16:03 | 71 | 14 | 57 | 6K-02107 |   |
| Bay 1 | 2026-10-06 19:04 | 2026-10-06 23:00 | 236 | 14 | 222 | None that fit before 23:00 |   |
| Bay 2 | 2026-10-06 17:53 | 2026-10-06 18:15 | 22 | 14 | 8 | 6K-02106 |   |
| Bay 3 | 2026-10-06 06:00 | 2026-10-06 06:17 | 17 | 0 | 17 | 6K-02099 |   |
| Bay 3 | 2026-10-06 09:21 | 2026-10-06 09:48 | 27 | 14 | 13 | 6K-02104 |   |
| Bay 4 | 2026-10-06 06:00 | 2026-10-06 07:44 | 104 | 0 | 104 | 6K-02100 |   |
| Bay 5 | 2026-10-06 06:00 | 2026-10-06 09:06 | 186 | 0 | 186 | 6K-02101 |   |
| Bay 5 | 2026-10-06 13:07 | 2026-10-06 14:34 | 87 | 14 | 73 | 6K-02103 |   |
| Total |   |   | 750 | 70 | 680 | 11.3333 |   |
| Each bay reloaded the minute the next unit came off station 50, or within minutes of it. Bay 3 is counted only up to 10:20, when its temperature logger failed. |   |   |   |   |   |   |   |
| Step 4. How many more tests would have fit: bays 1 and 5 on 10/6 with units waiting |   |   |   |   |   |   |   |
| Bay | Model | Start | Test (min) | End | Actual start | What it is | Before 23:00? |
| Bay 5 | WG-23S | 2026-10-06 06:00 | 182 | 2026-10-06 09:02 | - | Extra unit | Yes |
| Bay 5 | WG-49S | 2026-10-06 09:16 | 241 | 2026-10-06 13:17 | 2026-10-06 09:06 | Ran that day | Yes |
| Bay 5 | OA-60 | 2026-10-06 13:31 | 362 | 2026-10-06 19:33 | 2026-10-06 14:34 | Ran that day | Yes |
| Bay 5 | WG-23S | 2026-10-06 19:47 | 182 | 2026-10-06 22:49 | - | Extra unit | Yes |
| Bay 1 | WG-72S | 2026-10-06 06:00 | 334 | 2026-10-06 11:34 | 2026-10-06 06:00 | Ran that day | Yes |
| Bay 1 | WG-23S | 2026-10-06 11:48 | 183 | 2026-10-06 14:51 | 2026-10-06 11:49 | Ran that day | Yes |
| Bay 1 | WG-23S | 2026-10-06 15:05 | 181 | 2026-10-06 18:06 | 2026-10-06 16:03 | Ran that day | Yes |
| Bay 1 | WG-49S | 2026-10-06 18:20 | 242 | 2026-10-06 22:22 | - | Extra unit | Yes |
| Bays 2, 3 and 4 have no room for another full test even with no waiting. Extra tests use the shortest models that fit. Tests are attended, so none can run past 23:00. The extra tests use normal P10 run times (about 2 minutes over the book cycle). |   |   |   |   |   |   |   |
| Step 5. Cross-check by hours |   |   |   |   |   |   |   |
| Bay hours lost | 11.3333 |   |   |   |   |   |   |
| Bay hours per average unit | 4.5948 |   |   |   |   |   |   |
| Units, by hours | 2.4666 |   |   |   |   |   |   |
| The hours method gives 2.5. The schedule in step 4 shows three whole units would have fit, so the number is 3. |   |   |   |   |   |   |   |
| Step 6. Why the later stops cost nothing: units already waiting for run test |   |   |   |   |   |   |   |
| End of day (23:00) | Waiting for test | Motor stop min that day |   |   |   |   |   |
| 2026-09-28 | 7 | 0 |   |   |   |   |   |
| 2026-09-29 | 6 | 0 |   |   |   |   |   |
| 2026-09-30 | 6 | 0 |   |   |   |   |   |
| 2026-10-01 | 4 | 0 |   |   |   |   |   |
| 2026-10-02 | 5 | 0 |   |   |   |   |   |
| 2026-10-05 | 2 | 320 |   |   |   |   |   |
| 2026-10-06 | 4 | 345 |   |   |   |   |   |
| 2026-10-07 | 10 | 610 |   |   |   |   |   |
| 2026-10-08 | 14 | 0 |   |   |   |   |   |

… (12 more rows in the original file)

(1 chart on this sheet)

**Sheet: Q1b Substitute motors**

| Substitute motors (EM-118B): the fan switch problem |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Internal. Not part of the 3 units. Do not send with the claim sheet unless you decide to raise it. |   |   |   |   |   |   |
| First run test | EM-118 | EM-118B |   |   |   |   |
| Units with the kit, tested by close | 248 | 59 |   |   |   |   |
| Failed, fans found on LO | 0 | 21 |   |   |   |   |
| Share | 0 | 0.3559 |   |   |   |   |
| What the failed tests cost |   |   |   |   |   |   |
| Hours in the bay, failed tests | 93.8 |   |   |   |   |   |
| Changeovers | 4.9 |   |   |   |   |   |
| Bay hours used | 98.7 |   |   |   |   |   |
| Units' worth of bay time | 21.481 |   |   |   |   |   |
| If the 34 kits left in stores go out with the switch on LO |   |   |   |   |   |   |
| Kits | 34 |   |   |   |   |   |
| Likely failed tests at the same share | 12.1017 |   |   |   |   |   |
| Bay hours lost | 56.878 |   |   |   |   |   |
| Two Saturdays add, bay hours | 59.724 |   |   |   |   |   |
| EM-118 kits on hand for P11 (336 + 40) | 376 |   |   |   |   |   |
| New units to start in P11, Mercado included | 314 |   |   |   |   |   |
| We do not need the EM-118B kits to make P11. If they are used, set every switch to HI before the kit goes to the line. The kit count on hand is from Kelly Bergstrom, 10/26. |   |   |   |   |   |   |
| The log shows the motors come out of the box on LO. Nothing in the folder says the switch was checked on the B units that passed first time. They passed the full test, but Quality should look at any that are still here. They are marked below. |   |   |   |   |   |   |
| For the Corvane talk: 44.25 hours at the plan rate (84 units in 85 scheduled hours) gives about 44 units. Do not use it. Those units were built anyway, the whole period was only 20 short, and 33 units sat waiting at test at close. Corvane may argue the 3 down to 2, because the hours method gives … |   |   |   |   |   |   |
| All 59 units with EM-118B motors |   |   |   |   |   |   |
| Serial | Model | Kit issued | First test | Failed on LO? | At close | Note |
| 6K-02134 | WG-23S | 2026-10-08 06:00 | PASS | No | Good | No record that the switch was checked |
| 6K-02142 | WG-49S | 2026-10-08 12:06 | PASS | No | Good | No record that the switch was checked |
| 6K-02145 | OA-60 | 2026-10-08 14:25 | PASS | No | Good | No record that the switch was checked |
| 6K-02148 | WG-49S | 2026-10-08 16:46 | PASS | No | Good | No record that the switch was checked |
| 6K-02149 | WG-23S | 2026-10-08 17:19 | PASS | No | Good | No record that the switch was checked |
| 6K-02150 | WG-72S | 2026-10-08 18:40 | ABORT | Yes | Good |   |
| 6K-02153 | WG-23S | 2026-10-08 20:56 | PASS | No | Good | No record that the switch was checked |
| 6K-02154 | WG-49S | 2026-10-08 21:51 | FAIL | Yes | Good |   |
| 6K-02155 | WG-72S | 2026-10-08 21:48 | FAIL | Yes | Good |   |
| 6K-02156 | OA-60 | 2026-10-08 22:44 | PASS | No | Good | No record that the switch was checked |
| 6K-02160 | WG-49S | 2026-10-09 11:30 | FAIL | Yes | Good |   |
| 6K-02161 | WG-23S | 2026-10-09 12:03 | PASS | No | Good | No record that the switch was checked |
| 6K-02166 | OA-60 | 2026-10-09 15:33 | FAIL | Yes | Good |   |
| 6K-02167 | WG-23S | 2026-10-09 15:39 | PASS | No | Good | No record that the switch was checked |
| 6K-02169 | WG-72S | 2026-10-09 17:13 | ABORT | Yes | Good |   |
| 6K-02172 | OA-60 | 2026-10-09 20:10 | ABORT | No | Good | No record that the switch was checked |
| 6K-02174 | WG-72S | 2026-10-09 21:56 | PASS | No | Good | No record that the switch was checked |
| 6K-02185 | WG-23S | 2026-10-12 18:48 | PASS | No | Good | No record that the switch was checked |
| 6K-02186 | WG-49S | 2026-10-12 18:48 | FAIL | Yes | Good |   |
| 6K-02187 | WG-72S | 2026-10-12 20:26 | FAIL | Yes | Good |   |
| 6K-02196 | WG-23S | 2026-10-13 15:43 | ABORT | No | Good | No record that the switch was checked |
| 6K-02197 | WG-72S | 2026-10-13 17:22 | FAIL | Yes | Good |   |
| 6K-02198 | WG-49S | 2026-10-13 17:28 | FAIL | Yes | Good |   |
| 6K-02200 | WG-49S | 2026-10-13 19:19 | PASS | No | Good | No record that the switch was checked |
| 6K-02201 | WG-23S | 2026-10-13 19:33 | FAIL | Yes | Good |   |
| 6K-02214 | WG-23S | 2026-10-14 12:00 | PASS | No | Good | No record that the switch was checked |
| 6K-02217 | WG-72S | 2026-10-14 14:17 | FAIL | Yes | Good |   |
| 6K-02218 | WG-23S | 2026-10-14 14:58 | PASS | No | Good | No record that the switch was checked |
| 6K-02220 | WG-49S | 2026-10-14 17:03 | PASS | No | Good | No record that the switch was checked |
| 6K-02221 | WG-23S | 2026-10-14 18:04 | PASS | No | Good | No record that the switch was checked |
| 6K-02222 | WG-72S | 2026-10-14 19:22 | ABORT | Yes | Good |   |
| 6K-02223 | WG-23S | 2026-10-14 19:57 | PASS | No | Good | No record that the switch was checked |
| 6K-02224 | WG-49S | 2026-10-14 21:16 | FAIL | No | Good | No record that the switch was checked |
| 6K-02225 | WG-49S | 2026-10-14 22:32 | FAIL | Yes | Good |   |
| 6K-02236 | WG-72S | 2026-10-15 16:39 | FAIL | Yes | Good |   |
| 6K-02238 | OA-60 | 2026-10-16 08:28 | PASS | No | Good | No record that the switch was checked |
| 6K-02243 | WG-49S | 2026-10-16 12:08 | PASS | No | Good | No record that the switch was checked |

… (22 more rows in the original file)

**Sheet: Q2 Shifts**

| First shift and second shift |   |   |
|---|---|---|
| Weekdays only, so Saturday 10/24 (first shift only) does not tilt it. |   |   |
| Weekdays in P10 | First shift | Second shift |
| Pack scans | 127 | 189 |
| Std hours of build work finished, St 10 to 50 | 1187.7 | 1197.3 |
| People on the shift | 10 | 11 |
| Hours worked on Team 6 (clock less loans) | 1496 | 1673.5 |
| Build hours finished per hour worked | 0.7939 | 0.7154 |
| Run tests started that went on to pass | 202 | 107 |
| What moved when the inspector started an hour earlier |   |   |
| First shift pack scans | Inspector from 12:30 (9/28 to 10/16) | Inspector from 11:30 (10/19 to 10/23) |
| Total, weekdays | 83 | 44 |
| Days | 15 | 5 |
| Per day | 5.5333 | 8.8 |
| Second shift, per day | 9.0667 | 10.6 |
| First pack scan of the day | 12:30 | 11:30 |
| Scans packed before 12:30 on weekdays, 9/28 to 10/16 |   |   |
| Started before 12:30 | 0 |   |
| PR-014 credits a unit to the shift that packs it. One QA inspector does station 70, normally 12:30 to 21:00. First shift gets two hours of that and second shift gets six and a half. What first shift finishes building and testing is mostly packed after 14:30. An earlier inspector start moves units … |   |   |

**Sheet: Q3 P11 capacity**

| Can we add 28 WG-72S by Friday, November 20? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Blue cells are inputs. Change one and the rest follows. Hours are run test hours in a bay at the book cycle. |   |   |   |   |   |   |   |   |   |
| Cushion left, hours | 13.474 | Above zero means everything fits. |   |   |   |   |   |   |   |
| A. Standards (build plan file, Model data) |   |   |   |   |   |   |   |   |   |
| Model | St 10 | St 20 | St 30 | St 40 | St 50 | St 60 | St 70 | Total std hrs | Test cycle, hrs |
| WG-23S | 0.7 | 1.6 | 1 | 0.6 | 1.1 | 0.4 | 0.4 | 5.8 | 3 |
| WG-49S | 0.9 | 2.1 | 1.3 | 0.7 | 1.6 | 0.5 | 0.5 | 7.6 | 4 |
| WG-72S | 1.2 | 2.9 | 1.8 | 0.9 | 2.3 | 0.6 | 0.7 | 10.4 | 5.5 |
| OA-60 | 1.4 | 3.2 | 2.3 | 1 | 2.6 | 0.7 | 0.7 | 11.9 | 6 |
| B. What has to be tested by 11/20 |   |   |   |   |   |   |   |   |   |
|   | WG-23S | WG-49S | WG-72S | OA-60 | Total |   |   |   |   |
| P11 plan, rev 0 | 88 | 120 | 80 | 48 | 336 |   |   |   |   |
| P10 shorts (+) and overs (-), they carry | -13 | 12 | 10 | 11 | 20 |   |   |   |   |
| Less: on hold, already tested, release 10/27 | 0 | -3 | -2 | -1 | -6 |   |   |   |   |
| Less: passed test, waiting to pack | 0 | -1 | 0 | 0 | -1 |   |   |   |   |
| To test, before Mercado | 75 | 128 | 88 | 58 | 349 |   |   |   |   |
| Mercado Alameda | 0 | 0 | 28 | 0 | 28 |   |   |   |   |
| WG-23S moved out of P11 (ask) | -30 | 0 | 0 | 0 | -30 |   |   |   |   |
| To test, all in | 45 | 128 | 116 | 58 | 347 |   |   |   |   |
| Test hours, before Mercado | 225 | 512 | 484 | 348 | 1569 |   |   |   |   |
| Test hours, Mercado | 0 | 0 | 154 | 0 | 154 |   |   |   |   |
| Test hours, WG-23S moved out | -90 | 0 | 0 | 0 | -90 |   |   |   |   |
| C. What a bay really gives in a day |   |   |   |   |   |   |   |   |   |
| P9 good units: 24 days, five bays, no borrowed bay | WG-23S | WG-49S | WG-72S | OA-60 | Total |   |   |   |   |
| Good units, P9 report | 117 | 144 | 84 | 57 | 402 |   |   |   |   |
| Test hours in those units | 351 | 576 | 462 | 342 | 1731 |   |   |   |   |
| Good test hours per bay per day, P9 | 14.425 |   |   |   |   |   |   |   |   |
| Same, P10 week of 9/28 (no bay trouble) | 14.52 |   |   |   |   |   |   |   |   |
| A bay is open 17 hours a day. Changeovers, retests at the normal rate, and the end of the night when no full test fits take the rest. P9 and the clean week in P10 agree, so this rate is used as is. |   |   |   |   |   |   |   |   |   |
| D. Bay hours on offer, 10/26 to 11/20 |   |   |   |   |   |   |   |   |   |
|   | Hours | Bays | Days |   |   |   |   |   |   |
| Our five bays, weekdays | 1442.5 | 5 | 20 |   |   |   |   |   |   |
| Bay 7, Nov 2 to 13, both shifts | 144.25 | 1 | 10 |   |   |   |   |   |   |
| Saturday 10/24: book hours loaded | 31.5 | OA-60; two WG-23S; two WG-49S; WG-72S; OA-60. One bay each. |   |   |   |   |   |   |   |
| Times normal first pass at run test (P9) | 0.948 |   |   |   |   |   |   |   |   |
| Good hours per Saturday | 29.862 |   |   |   |   |   |   |   |   |
| Saturdays (Nov 7 and 14, first shift) | 2 |   |   |   |   |   |   |   |   |
| Both Saturdays | 59.724 |   |   |   |   |   |   |   |   |
| E. Does it fit |   |   |   |   |   |   |   |   |   |
|   | Hours over (+) or short (-) |   |   |   |   |   |   |   |   |
| Everything below, all in | 13.474 |   |   |   |   |   |   |   |   |
| P11 plan and P10 shorts on our five bays | -126.5 |   |   |   |   |   |   |   |   |
| Add Mercado | -280.5 |   |   |   |   |   |   |   |   |
| Add bay 7 | -136.25 |   |   |   |   |   |   |   |   |
| Add two Saturdays | -76.526 |   |   |   |   |   |   |   |   |
| Move the WG-23S out | 13.474 |   |   |   |   |   |   |   |   |
| Fewest WG-23S that have to move | 26 | We ask for 30. The extra 4 cover about one lost bay day. |   |   |   |   |   |   |   |
| If no WG-23S move: average units short at 11/20 | 17.4679 |   |   |   |   |   |   |   |   |
| F. Is the line able to build them (people and motors) |   |   |   |   |   |   |   |   |   |
|   | WG-23S | WG-49S | WG-72S | OA-60 | Total |   |   |   |   |
| New units to build through St 50 | 44 | 113 | 107 | 50 | 314 |   |   |   |   |
| Std hours, St 10 to 50 | 220 | 745.8 | 973.7 | 525 | 2464.5 |   |   |   |   |
| Std hours, test and pack | 36 | 128.5 | 150.8 | 81.2 | 396.5 |   |   |   |   |
| Std hours needed | 2861 |   |   |   |   |   |   |   |   |
| Clock hours, 20 weekdays (same as P10 regular) | 3273.5 |   |   |   |   |   |   |   |   |
| Saturdays, 8 people, 8 hrs each | 128 |   |   |   |   |   |   |   |   |
| Bay 7 tester, both shifts | 160 |   |   |   |   |   |   |   |   |
| Std hours we turn out at the P10 pace | 2949.04 |   |   |   |   |   |   |   |   |
| To spare without temps | 88.036 |   |   |   |   |   |   |   |   |
| To spare, share | 0.0299 |   |   |   |   |   |   |   |   |

… (13 more rows in the original file)

**Sheet: Output**

| Good units against plan |   |   |   |   |   |
|---|---|---|---|---|---|
| PR-014 sections 3 and 4. Counted from D\_Units, which comes from the station 70 scans and the QA hold register. |   |   |   |   |   |
| Model | Plan | Good units | Over / short | Std hrs per unit | Earned hrs |
| WG-23S | 96 | 109 | 13 | 5.8 | 632.2 |
| WG-49S | 120 | 108 | -12 | 7.6 | 820.8 |
| WG-72S | 72 | 62 | -10 | 10.4 | 644.8 |
| OA-60 | 48 | 37 | -11 | 11.9 | 440.3 |
| Total | 336 | 316 | -20 |   | 2538.1 |
| Good units by week and shift |   |   |   |   |   |
| Week of | 9/28 | 10/5 | 10/12 | 10/19 | Total |
| First shift | 26 | 26 | 28 | 52 | 132 |
| Second shift | 61 | 39 | 35 | 49 | 184 |
| Good units | 87 | 65 | 63 | 101 | 316 |
| Plan | 84 | 84 | 84 | 84 | 336 |
| By model and week |   |   |   |   |   |
| Model | 9/28 | 10/5 | 10/12 | 10/19 | Total |
| WG-23S | 25 | 19 | 18 | 47 | 109 |
| WG-49S | 32 | 23 | 21 | 32 | 108 |
| WG-72S | 18 | 13 | 16 | 15 | 62 |
| OA-60 | 12 | 10 | 8 | 7 | 37 |
| From pack scans to good units |   |   |   |   |   |
| Step | 9/28 | 10/5 | 10/12 | 10/19 | Total |
| PASS scans at St 70 | 87 | 69 | 63 | 107 | 326 |
| Less: packed 10/8, held, released 10/12 (HT-1004) | 0 | -4 | 0 | 0 | -4 |
| Less: on open hold at close (HT-1019) | 0 | 0 | 0 | -6 | -6 |
| Good units | 87 | 65 | 63 | 101 | 316 |
| Check against table above | OK | OK | OK | OK | OK |
| The three units packed on 9/25 and held (HT-0931) were released 10/1. They were left out of the P9 count of 402, so they count here. The four on HT-1004 count once, on their release date 10/12. |   |   |   |   |   |
| Last week: the board and the shift log say 107. That is pack scans. Six of those units are on HT-1019, so good units are 101. |   |   |   |   |   |
| What was behind last week's 101: |   |   |   |   |   |
| Item | Units |   |   |   |   |
| Passed test in bay 7 (borrowed) | 14 |   |   |   |   |
| Passed test on Saturday 10/24 | 6 |   |   |   |   |
| WG-23S in the 101 (plan 24) | 47 |   |   |   |   |

**Sheet: Labor**

| Labor |   |   |   |   |   |
|---|---|---|---|---|---|
| PR-014 section 5. Clock hours less people lent out, plus people lent in, from the shift log. |   |   |   |   |   |
| Hours worked | Hours |   |   |   |   |
| Clocked, regular | 3273.5 |   |   |   |   |
| Clocked, overtime (Sat 10/24) | 64 |   |   |   |   |
| Less: lent to Team 4 | -104 |   |   |   |   |
| Add: Team 5 tester on bay 7 | 77 |   |   |   |   |
| Hours worked on Team 6 product | 3310.5 |   |   |   |   |
| Earned standard hours (good units) | 2538.1 |   |   |   |   |
| Labor efficiency | 0.7667 |   |   |   |   |
| Memo: sick and vacation, not counted | 56 |   |   |   |   |
| Memo: std hours of all station work finished in P10 | 2741.2 |   |   |   |   |
| Memo: that work over hours worked | 0.828 |   |   |   |   |
| Lent to Team 4 (shift log) |   |   |   |   |   |
| Date | Shift | People | Hrs each | Hours |   |
| 2026-10-06 | First | 3 | 4.5 | 13.5 |   |
| 2026-10-07 | First | 3 | 4.5 | 13.5 |   |
| 2026-10-07 | Second | 4 | 4.5 | 18 |   |
| 2026-10-09 | First | 2 | 3 | 6 |   |
| 2026-10-12 | Second | 3 | 4 | 12 |   |
| 2026-10-13 | First | 4 | 5.5 | 22 |   |
| 2026-10-15 | Second | 3 | 5 | 15 |   |
| 2026-10-16 | First | 2 | 2 | 4 |   |
| Team 5 tester on bay 7 (shift log) |   |   |   |   |   |
| Date | Shift | People | Hrs each | Hours |   |
| 2026-10-19 | First | 1 | 8 | 8 |   |
| 2026-10-19 | Second | 1 | 8 | 8 |   |
| 2026-10-20 | First | 1 | 8 | 8 |   |
| 2026-10-20 | Second | 1 | 8 | 8 |   |
| 2026-10-21 | First | 1 | 8 | 8 |   |
| 2026-10-21 | Second | 1 | 5 | 5 | Went home sick after 5 hrs. 6211 finished; already on our clock. |
| 2026-10-22 | First | 1 | 8 | 8 |   |
| 2026-10-22 | Second | 1 | 8 | 8 |   |
| 2026-10-23 | First | 1 | 8 | 8 |   |
| 2026-10-23 | Second | 1 | 8 | 8 |   |
| QA inspector hours are not in the Team 6 clock file and are not in the hours above. Earned hours on good units leave out the work in units still waiting at test and on hold, which is why efficiency fell from 82.6% while the pace of work (the last memo line) did not. |   |   |   |   |   |

**Sheet: Yield**

| First pass yield |   |   |   |
|---|---|---|---|
| PR-014 section 6. First attempt at the station in P10. Units re-scanned after a hold are not counted again. |   |   |   |
|   | Leak check (40) | Run test (60) | Final (70) |
| Units through for the first time | 340 | 319 | 319 |
| Passed first attempt | 327 | 277 | 311 |
| Add back: test cut by power or logger, then passed | 0 | 4 | 0 |
| Right first time | 327 | 281 | 311 |
| First pass yield | 0.9618 | 0.8809 | 0.9749 |
| If every ABORT counts against the unit | 0.9618 | 0.8683 | 0.9749 |
| Without the fan switch failures |   | 0.9467 |   |
| P9, for comparison | 0.955 | 0.948 | 0.973 |
| First tests cut off, nothing wrong with the unit | Serial | Cause | Next result |
| 2026-10-06 09:48 | 6K-02104 | Bay 3 logger | PASS |
| 2026-10-15 13:42 | 6K-02196 | Power dip | FAIL |
| 2026-10-15 15:06 | 6K-02192 | Power dip | PASS |
| 2026-10-15 16:17 | 6K-02194 | Power dip | PASS |
| 2026-10-15 16:40 | 6K-02204 | Power dip | PASS |
| A test the operator stopped because the unit was failing counts as a miss. Five first tests were cut off by the power dip on 10/15 or the dead bay 3 logger on 10/6. The shift log says nothing was wrong with those units, so they are judged on their next test. One of the five (6K-02196) then failed … |   |   |   |

**Sheet: Downtime**

| Downtime from andon |   |   |   |
|---|---|---|---|
| Minutes by reason code, all events. |   |   |   |
| Reason | Code | Minutes | Note |
| Equipment | EQ | 384 | Bay 3 is in here as 12 minutes. The bay was out from 10/6 to 10/14. |
| Material | MAT | 2874 | 2,655 of these are fan motors at station 20. |
| Utilities | UTIL | 23 | Power dip 10/15. Dropped the test running in all five bays. |
| Other | OTH | 61 |   |
| Total |   | 3342 |   |
| Fan motors, St 20 | MAT | 2655 | 44.25 |

**Sheet: WIP and holds**

| Work in process and holds at close |   |   |   |   |   |
|---|---|---|---|---|---|
| PR-014 section 9. Started, not packed, by the station they are waiting on. |   |   |   |   |   |
| Waiting on | Units |   |   |   |   |
| St 10 | 0 |   |   |   |   |
| St 20 | 0 |   |   |   |   |
| St 30 | 0 |   |   |   |   |
| St 40 | 0 |   |   |   |   |
| St 50 | 0 |   |   |   |   |
| St 60 | 33 |   |   |   |   |
| St 70 | 1 |   |   |   |   |
| Total | 34 |   |   |   |   |
| P9 close | 18 |   |   |   |   |
| The units |   |   |   |   |   |
| Serial | Model | Waiting on | Last scan | Last result | Note |
| 6K-02264 | OA-60 | 60 | 2026-10-22 18:33 | FAIL | Failed run test. Found switch at LO on all fans, set HI, retest. No pass scan yet. |
| 6K-02273 | OA-60 | 60 | 2026-10-23 15:23 | FAIL | Failed run test. Found switch at LO on all fans, set HI, retest. No pass scan yet. |
| 6K-02283 | OA-60 | 60 | 2026-10-24 12:04 | FAIL | Failed run test. Recovered, weighed in to nameplate, retested. No pass scan yet. |
| 6K-02285 | WG-49S | 60 | 2026-10-23 14:19 | FAIL | Failed run test. Fan speed on LO from the box. Changed to HI. Full retest. No pass scan yet. |
| 6K-02295 | WG-72S | 60 | 2026-10-21 17:41 | PASS |   |
| 6K-02299 | WG-72S | 60 | 2026-10-21 22:23 | PASS |   |
| 6K-02301 | WG-49S | 70 | 2026-10-24 14:22 | PASS |   |
| 6K-02303 | OA-60 | 60 | 2026-10-22 11:07 | PASS |   |
| 6K-02304 | WG-49S | 60 | 2026-10-22 07:15 | PASS |   |
| 6K-02306 | WG-72S | 60 | 2026-10-22 12:01 | PASS |   |
| 6K-02308 | WG-49S | 60 | 2026-10-22 11:13 | PASS |   |
| 6K-02309 | WG-49S | 60 | 2026-10-22 13:06 | PASS |   |
| 6K-02310 | WG-72S | 60 | 2026-10-22 16:05 | PASS |   |
| 6K-02312 | OA-60 | 60 | 2026-10-22 18:59 | PASS |   |
| 6K-02314 | WG-49S | 60 | 2026-10-22 17:29 | PASS |   |
| 6K-02315 | WG-49S | 60 | 2026-10-22 19:15 | PASS |   |
| 6K-02317 | WG-72S | 60 | 2026-10-22 22:34 | PASS |   |
| 6K-02319 | WG-49S | 60 | 2026-10-22 22:10 | PASS |   |
| 6K-02320 | OA-60 | 60 | 2026-10-23 10:07 | PASS |   |
| 6K-02322 | WG-49S | 60 | 2026-10-23 08:40 | PASS |   |
| 6K-02323 | WG-72S | 60 | 2026-10-23 12:06 | PASS |   |
| 6K-02324 | WG-49S | 60 | 2026-10-23 10:29 | PASS |   |
| 6K-02327 | WG-49S | 60 | 2026-10-23 14:11 | PASS |   |
| 6K-02328 | WG-72S | 60 | 2026-10-23 17:05 | PASS |   |
| 6K-02329 | WG-49S | 60 | 2026-10-23 15:17 | PASS |   |
| 6K-02331 | OA-60 | 60 | 2026-10-23 22:29 | PASS |   |
| 6K-02332 | WG-49S | 60 | 2026-10-23 19:12 | PASS |   |
| 6K-02334 | WG-72S | 60 | 2026-10-23 22:50 | PASS |   |
| 6K-02336 | WG-49S | 60 | 2026-10-23 22:59 | PASS |   |
| 6K-02337 | WG-49S | 60 | 2026-10-24 06:53 | PASS |   |
| 6K-02339 | WG-72S | 60 | 2026-10-24 11:22 | PASS |   |
| 6K-02340 | OA-60 | 60 | 2026-10-24 14:20 | PASS |   |
| 6K-02341 | WG-23S | 60 | 2026-10-24 09:03 | PASS |   |
| 6K-02342 | WG-49S | 60 | 2026-10-24 11:56 | PASS |   |
| On open QA hold (HT-1019), packed, not counted as good and not in process |   |   |   |   |   |
| Serial | Model | Motor kit | Packed |   | Note |
| 6K-02252 | WG-72S | EM-118 | 2026-10-22 13:39 |   |   |
| 6K-02256 | OA-60 | EM-118B | 2026-10-22 14:38 |   | Check the fan speed switch while it is open |
| 6K-02257 | WG-49S | EM-118 | 2026-10-22 12:45 |   |   |
| 6K-02263 | WG-49S | EM-118 | 2026-10-22 15:38 |   |   |
| 6K-02277 | WG-72S | EM-118 | 2026-10-23 17:36 |   |   |
| 6K-02288 | WG-49S | EM-118B | 2026-10-23 15:21 |   | Check the fan speed switch while it is open |
| QA plans to open the six on Tuesday 10/27. They count in P11 when released. |   |   |   |   |   |

**Sheet: Bay time**

| Run test bay hours: what P10 lost and gained |   |   |   |
|---|---|---|---|
| Supports the statement that run test set the output in P10. |   |   |   |
| Average unit, plan mix | Value |   |   |
| Normal changeover between tests, minutes | 14 |   | Average gap between tests in the same bay, leaving out gaps over 21 minutes |
| Book test cycle, hours | 4.3214 |   |   |
| Run over the book cycle, hours | 0.04 |   | Average of the 323 passed tests |
| Changeover, hours | 0.2333 |   |   |
| Bay hours per average unit | 4.5948 |   |   |
| Lost | Bay hours | Units, about | How |
| No unit to load (motor shortage), 10/6 | 11.3333 | 2.4666 | Q1 Motor claim, step 3 |
| Bay 3 out, after 10/6 | 94.1667 | 20.4944 | Logger died 10/6 10:20, back 10/14 15:10. Five full days plus 06:00 to 15:10 on 10/14. The rest of 10/6 is left out because nothing was waiting that day. |
| Fan switch on LO, 21 failed tests | 98.7 | 21.481 | Q1b |
| Power dip, 10/15 | 8.8167 | 1.9189 | Five tests started over, plus 25 minutes to reload each bay |
| Total | 213.017 | 46.3608 |   |
| Gained | Bay hours | Units, about | How |
| Bay 7, week of 10/19 | 85 | 18.4993 | Five days, both shifts |
| Saturday 10/24 | 42.5 | 9.2497 | Five bays, first shift |
| Net lost | 85.5167 | 18.6118 | Rough check only |
| Short against plan |   | 20 |   |
| Ordinary test failures (charge, door, sensor and so on) are not listed. They ran near the P9 rate. The units column is rounded and is a way to compare causes, not a count of particular units. |   |   |   |

**Sheet: D\_Scans**

| Scan ID | Serial | Model | Station | Bay | Start | End | Badge | Result | Week of P10 (0 = P9) | Shift (A first, B second) | Attempt no. at station | Std hrs | Run test cause | Repack after hold |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 884107 | 6K-01986 | WG-72S | 10 |   | 2026-09-24 17:21 | 2026-09-24 18:30 | 6204 | PASS | 0 | B | 1 | 1.2 |   |   |
| 884109 | 6K-01987 | WG-49S | 10 |   | 2026-09-24 18:22 | 2026-09-24 19:14 | 6204 | PASS | 0 | B | 1 | 0.9 |   |   |
| 884114 | 6K-01986 | WG-72S | 20 |   | 2026-09-24 18:30 | 2026-09-24 21:01 | 6205 | PASS | 0 | B | 1 | 2.9 |   |   |
| 884115 | 6K-01987 | WG-49S | 20 |   | 2026-09-24 19:14 | 2026-09-24 21:09 | 6207 | PASS | 0 | B | 1 | 2.1 |   |   |
| 884111 | 6K-01988 | OA-60 | 10 |   | 2026-09-24 19:24 | 2026-09-24 20:40 | 6204 | PASS | 0 | B | 1 | 1.4 |   |   |
| 884118 | 6K-01989 | WG-49S | 10 |   | 2026-09-24 20:26 | 2026-09-24 21:22 | 6204 | PASS | 0 | B | 1 | 0.9 |   |   |
| 884128 | 6K-01988 | OA-60 | 20 |   | 2026-09-24 20:40 | 2026-09-25 06:38 | 6107 | PASS | 0 | A | 1 | 3.2 |   |   |
| 884120 | 6K-01986 | WG-72S | 30 |   | 2026-09-24 21:01 | 2026-09-24 22:50 | 6208 | PASS | 0 | B | 1 | 1.8 |   |   |
| 884123 | 6K-01989 | WG-49S | 20 |   | 2026-09-24 21:22 | 2026-09-25 06:25 | 6105 | PASS | 0 | A | 1 | 2.1 |   |   |
| 884127 | 6K-01987 | WG-49S | 30 |   | 2026-09-24 22:05 | 2026-09-25 06:27 | 6108 | PASS | 0 | A | 1 | 1.3 |   |   |
| 884122 | 6K-01991 | WG-23S | 10 |   | 2026-09-24 22:30 | 2026-09-25 06:14 | 6104 | PASS | 0 | A | 1 | 0.7 |   |   |
| 884131 | 6K-01986 | WG-72S | 40 |   | 2026-09-24 22:50 | 2026-09-25 07:12 | 6110 | PASS | 0 | A | 1 | 0.9 |   |   |
| 884130 | 6K-01992 | WG-49S | 10 |   | 2026-09-25 06:00 | 2026-09-25 06:47 | 6104 | PASS | 0 | A | 1 | 0.9 |   |   |
| 884136 | 6K-01989 | WG-49S | 30 |   | 2026-09-25 06:25 | 2026-09-25 07:42 | 6109 | PASS | 0 | A | 1 | 1.3 |   |   |
| 884140 | 6K-01991 | WG-23S | 20 |   | 2026-09-25 06:25 | 2026-09-25 08:06 | 6107 | PASS | 0 | A | 1 | 1.6 |   |   |
| 884135 | 6K-01987 | WG-49S | 40 |   | 2026-09-25 06:27 | 2026-09-25 07:38 | 6110 | FAIL | 0 | A | 1 | 0.7 |   |   |
| 884151 | 6K-01988 | OA-60 | 30 |   | 2026-09-25 06:38 | 2026-09-25 09:09 | 6108 | PASS | 0 | A | 1 | 2.3 |   |   |
| 884150 | 6K-01992 | WG-49S | 20 |   | 2026-09-25 06:47 | 2026-09-25 09:02 | 6106 | PASS | 0 | A | 1 | 2.1 |   |   |
| 884141 | 6K-01993 | WG-72S | 10 |   | 2026-09-25 07:04 | 2026-09-25 08:21 | 6104 | PASS | 0 | A | 1 | 1.2 |   |   |
| 884152 | 6K-01986 | WG-72S | 50 |   | 2026-09-25 07:12 | 2026-09-25 09:39 | 6102 | PASS | 0 | A | 1 | 2.3 |   |   |
| 884144 | 6K-01987 | WG-49S | 40 |   | 2026-09-25 07:38 | 2026-09-25 08:58 | 6110 | PASS | 0 | A | 2 | 0.7 |   |   |
| 884142 | 6K-01989 | WG-49S | 40 |   | 2026-09-25 07:42 | 2026-09-25 08:47 | 6110 | PASS | 0 | A | 1 | 0.7 |   |   |
| 884148 | 6K-01994 | WG-49S | 10 |   | 2026-09-25 08:08 | 2026-09-25 09:00 | 6104 | PASS | 0 | A | 1 | 0.9 |   |   |
| 884170 | 6K-01993 | WG-72S | 20 |   | 2026-09-25 08:21 | 2026-09-25 11:04 | 6106 | PASS | 0 | A | 1 | 2.9 |   |   |
| 884153 | 6K-01991 | WG-23S | 30 |   | 2026-09-25 08:40 | 2026-09-25 09:46 | 6109 | PASS | 0 | A | 1 | 1 |   |   |
| 884160 | 6K-01989 | WG-49S | 50 |   | 2026-09-25 08:47 | 2026-09-25 10:33 | 6102 | PASS | 0 | A | 1 | 1.6 |   |   |
| 884165 | 6K-01994 | WG-49S | 20 |   | 2026-09-25 09:00 | 2026-09-25 10:54 | 6107 | PASS | 0 | A | 1 | 2.1 |   |   |
| 884161 | 6K-01992 | WG-49S | 30 |   | 2026-09-25 09:09 | 2026-09-25 10:34 | 6109 | PASS | 0 | A | 1 | 1.3 |   |   |
| 884166 | 6K-01988 | OA-60 | 40 |   | 2026-09-25 09:09 | 2026-09-25 10:54 | 6110 | PASS | 0 | A | 1 | 1 |   |   |
| 884157 | 6K-01995 | WG-23S | 10 |   | 2026-09-25 09:12 | 2026-09-25 09:52 | 6104 | PASS | 0 | A | 1 | 0.7 |   |   |
| 884174 | 6K-01987 | WG-49S | 50 |   | 2026-09-25 09:31 | 2026-09-25 11:07 | 6101 | PASS | 0 | A | 1 | 1.6 |   |   |
| 884162 | 6K-01991 | WG-23S | 40 |   | 2026-09-25 09:46 | 2026-09-25 10:50 | 6110 | PASS | 0 | A | 1 | 0.6 |   |   |
| 884177 | 6K-01995 | WG-23S | 20 |   | 2026-09-25 09:52 | 2026-09-25 11:39 | 6105 | PASS | 0 | A | 1 | 1.6 |   |   |
| 884175 | 6K-01996 | WG-72S | 10 |   | 2026-09-25 10:15 | 2026-09-25 11:33 | 6104 | PASS | 0 | A | 1 | 1.2 |   |   |
| 884178 | 6K-01992 | WG-49S | 40 |   | 2026-09-25 10:34 | 2026-09-25 11:49 | 6110 | PASS | 0 | A | 1 | 0.7 |   |   |
| 884179 | 6K-01991 | WG-23S | 50 |   | 2026-09-25 10:50 | 2026-09-25 11:57 | 6102 | PASS | 0 | A | 1 | 1.1 |   |   |
| 884184 | 6K-01994 | WG-49S | 30 |   | 2026-09-25 10:54 | 2026-09-25 12:18 | 6108 | PASS | 0 | A | 1 | 1.3 |   |   |
| 884193 | 6K-01988 | OA-60 | 50 |   | 2026-09-25 10:54 | 2026-09-25 13:39 | 6101 | PASS | 0 | A | 1 | 2.6 |   |   |
| 884186 | 6K-01993 | WG-72S | 30 |   | 2026-09-25 11:04 | 2026-09-25 12:40 | 6108 | PASS | 0 | A | 1 | 1.8 |   |   |
| 884180 | 6K-01997 | WG-49S | 10 |   | 2026-09-25 11:19 | 2026-09-25 12:16 | 6104 | PASS | 0 | A | 1 | 0.9 |   |   |
| 884210 | 6K-01996 | WG-72S | 20 |   | 2026-09-25 11:33 | 2026-09-25 14:30 | 6106 | PASS | 0 | A | 1 | 2.9 |   |   |
| 884189 | 6K-01992 | WG-49S | 50 |   | 2026-09-25 11:49 | 2026-09-25 13:19 | 6101 | PASS | 0 | A | 1 | 1.6 |   |   |
| 884206 | 6K-01997 | WG-49S | 20 |   | 2026-09-25 12:16 | 2026-09-25 14:19 | 6107 | PASS | 0 | A | 1 | 2.1 |   |   |
| 884253 | 6K-01986 | WG-72S | 60 | 2 | 2026-09-25 12:17 | 2026-09-25 17:47 | 6203 | PASS | 0 | B | 1 | 0.6 |   |   |
| 884190 | 6K-01995 | WG-23S | 30 |   | 2026-09-25 12:18 | 2026-09-25 13:22 | 6108 | PASS | 0 | A | 1 | 1 |   |   |
| 884192 | 6K-01994 | WG-49S | 40 |   | 2026-09-25 12:18 | 2026-09-25 13:35 | 6110 | PASS | 0 | A | 1 | 0.7 |   |   |
| 884195 | 6K-01998 | OA-60 | 10 |   | 2026-09-25 12:23 | 2026-09-25 13:55 | 6104 | PASS | 0 | A | 1 | 1.4 |   |   |
| 884229 | 6K-01989 | WG-49S | 60 | 3 | 2026-09-25 12:38 | 2026-09-25 16:42 | 6203 | PASS | 0 | B | 1 | 0.5 |   |   |
| 884202 | 6K-01993 | WG-72S | 40 |   | 2026-09-25 12:40 | 2026-09-25 14:18 | 6110 | PASS | 0 | A | 1 | 0.9 |   |   |
| 884213 | 6K-01995 | WG-23S | 40 |   | 2026-09-25 13:22 | 2026-09-25 14:30 | 6110 | PASS | 0 | A | 1 | 0.6 |   |   |
| 884199 | 6K-01999 | WG-23S | 10 |   | 2026-09-25 13:27 | 2026-09-25 14:07 | 6104 | PASS | 0 | A | 1 | 0.7 |   |   |
| 884217 | 6K-01994 | WG-49S | 50 |   | 2026-09-25 13:35 | 2026-09-25 14:59 | 6211 | PASS | 0 | B | 1 | 1.6 |   |   |
| 884241 | 6K-01998 | OA-60 | 20 |   | 2026-09-25 13:55 | 2026-09-25 16:56 | 6205 | PASS | 0 | B | 1 | 3.2 |   |   |
| 884237 | 6K-01993 | WG-72S | 50 |   | 2026-09-25 14:18 | 2026-09-25 16:53 | 6202 | PASS | 0 | B | 1 | 2.3 |   |   |
| 884220 | 6K-01999 | WG-23S | 20 |   | 2026-09-25 14:19 | 2026-09-25 15:43 | 6207 | PASS | 0 | B | 1 | 1.6 |   |   |
| 884222 | 6K-01997 | WG-49S | 30 |   | 2026-09-25 14:19 | 2026-09-25 15:45 | 6208 | PASS | 0 | B | 1 | 1.3 |   |   |
| 884218 | 6K-02000 | WG-49S | 10 |   | 2026-09-25 14:30 | 2026-09-25 15:28 | 6204 | PASS | 0 | B | 1 | 0.9 |   |   |
| 884219 | 6K-01995 | WG-23S | 50 |   | 2026-09-25 14:30 | 2026-09-25 15:37 | 6211 | PASS | 0 | B | 1 | 1.1 |   |   |
| 884223 | 6K-01996 | WG-72S | 30 |   | 2026-09-25 14:30 | 2026-09-25 16:26 | 6208 | PASS | 0 | B | 1 | 1.8 |   |   |

… (2,439 more rows in the original file)

… (4 more sheets in the original file: D\_Units, D\_Clock, D\_Andon, D\_Defects60)

## T6\_production\_report\_P10.docx

[Open the file](output/T6_production_report_P10.docx) · Word document, 40 KB

**Team 6 production report, Period 10**

September 28 to October 25, 2026 (4 weeks, 20 working days plus Saturday 10/24)  
To: Barbara Hall, Plant Manager From: Team 6 Issued October 27, 2026

**Summary**

Last week was our best in P9 or P10: **101 good units** against a plan of 84. The period finished at **316 against 336, 20 short**, because the two weeks before made only 65 and 63. Run test held us back in those weeks. Bay 3 was down from 10/6 to 10/14, and substitute fan motors set on low speed failed 21 tests.

**Corvane:** the shortage cost us 3 units. **First shift:** there is no gap to close. **Mercado:** yes, once bay 7, two Saturdays and a trade on the WG-23S are settled.

**Needed today:** please have Kelly hold the 34 EM-118B motor kits that start going to the line today. They come set on low speed. If they go in that way, expect about 12 failed tests, which would use up nearly all the test time the two Saturdays add. Regular EM-118 stock covers P11 and Mercado without them.

**1. How many units did the motor shortage cost?**

**Three.** The 44 hours is right, but it is time station 20 waited, not units lost. Station 20 caught up within each week: it finished 83 and 82 units in the two short weeks, against 84 the week before. The shortage cost output only when a test bay stood empty with no unit to load. That happened on one day, Tuesday 10/6, for 11.3 bay hours. Three more tests would have fit. From 10/7 on, no bay stood empty for lack of a unit.

The low-speed motors cost far more: 21 of the 59 units built with them failed run test and had to run again, about 21 units’ worth of bay time. The shortage is why we used them, but they came from our own service stock and we did not check the switch. We left that out of the 3. Whether to raise it with Corvane is your call.

**2. What is first shift not doing?**

**Nothing.** A unit counts for the shift that packs it, and the one QA inspector starts at 12:30. First shift gets two hours of packing. Second shift gets the rest, including much of what first shift built and tested. On weekday build work (stations 10 to 50) first shift finished 1,188 standard hours with 10 people and second shift 1,197 with 11. When the inspector started at 11:30 last week, first shift went from 5.5 packed a day to 8.8. An earlier start evens out the count. It does not add units, because run test sets the pace.

**3. Can we add 28 WG-72S for Mercado by November 20?**

**Yes, with bay 7, both Saturdays and 30 WG-23S moved out of P11.** Please don’t judge it on last week. That week had bay 7, a Saturday, and 47 WG-23S, our shortest test, where the plan had 24. This is how test time adds up through 11/20:

| **Run test hours, running total**          | **Over / short** |
|--------------------------------------------|------------------|
| P11 plan plus P10 shorts, on our five bays | -127             |
| Add 28 for Mercado                         | -281             |
| Use bay 7, November 2 to 13                | -136             |
| Work Saturdays November 7 and 14           | -77              |
| **Move 30 WG-23S out of P11**              | **+13**          |

What we need from you:

> 1\. **Saturdays:** approve both, with a QA inspector on each.
>
> 2\. **Bay 7:** accept Alexander’s offer, both shifts, with his tester.
>
> 3\. **WG-23S:** get Jennifer’s OK to move 30. The least that works is 26. Counting the 13 we are already ahead, P11 would build 45 against a plan of 88. If none move, Mercado still ships but other orders end about 17 units short.
>
> 4\. **Temps:** don’t sign the requisition for this. Temps add no test hours. We have the people, with about 3% to spare, so we can’t lend to Team 4 in P11.

Tell Mercado yes when 1 to 3 are settled. We would run their units first and have all 28 through test by November 13. The 13 hours to spare is about one bay down for one day.

**Output against plan**

| **Model** | **Plan** | **Good units** | **Over / short** |
|-----------|----------|----------------|------------------|
| WG-23S    | 96       | 109            | +13              |
| WG-49S    | 120      | 108            | -12              |
| WG-72S    | 72       | 62             | -10              |
| OA-60     | 48       | 37             | -11              |
| **Total** | **336**  | **316**        | **-20**          |

| **Week of**    | **9/28** | **10/5** | **10/12** | **10/19** | **Total** |
|----------------|----------|----------|-----------|-----------|-----------|
| First shift    | 26       | 26       | 28        | 52        | 132       |
| Second shift   | 61       | 39       | 35        | 49        | 184       |
| **Good units** | **87**   | **65**   | **63**    | **101**   | **316**   |

The 107 on the board for last week is pack scans. Six of those units are on QA hold.

**Labor**

Earned 2,538 standard hours on 3,311 hours worked. Labor efficiency 76.7% (P9 was 82.6%). The pace of work held. More of it is sitting in units not yet packed, which earn nothing until they are. Hours leave out 104 lent to Team 4 and include 77 from Team 5’s bay 7 tester.

**Quality, first pass yield**

|     | **Leak check (40)** | **Run test (60)** | **Final (70)** |
|-----|---------------------|-------------------|----------------|
| P10 | 96.2%               | 88.1%             | 97.5%          |
| P9  | 95.5%               | 94.8%             | 97.3%          |

Without the low-speed motors, run test would have been 94.7%. Another 38 units with those motors have no record that the switch was checked. All passed the full test, but Quality should decide whether to check them. Two are on hold and being opened today: 6K-02256 and 6K-02288.

**Downtime from andon**

| **Reason** | **Equipment** | **Material** | **Utilities** | **Other** | **Total** |
|------------|---------------|--------------|---------------|-----------|-----------|
| Minutes    | 384           | 2,874        | 23            | 61        | 3,342     |

Fan motors are 2,655 of the material minutes. Andon shows only 12 minutes for bay 3 because the line kept running, but the outage cost about 20 units’ worth of test time. We would like a spare temperature logger on the shelf.

**Work in process and holds at close**

| **Waiting on** | **St 10** | **St 20** | **St 30** | **St 40** | **St 50** | **St 60** | **St 70** | **Total** |
|----------------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| Units          | 0         | 0         | 0         | 0         | 0         | 33        | 1         | 34        |

P9 closed with 18. Six more units are packed but on QA hold (HT-1019, drain pan heater bracket). They are not in the 316. QA plans to open them today.

**Outlook**

P11 plan is 336. Our five bays alone can’t cover that plus the P10 shorts, even without Mercado. With everything in question 3 in place we expect **354 good units**: 45 WG-23S, 132 WG-49S, 118 WG-72S (28 for Mercado) and 59 OA-60. That depends on no low-speed motors reaching test and no long bay outage.

**Calls we made**

Run test yield does not count tests cut off by the 10/15 power dip or the dead bay 3 logger against the unit. Counting them gives 86.8%. P11 test time uses the P9 rate, not last week’s. P10 shorts carry into P11, and so do the 13 extra WG-23S. The workbook has the math.
