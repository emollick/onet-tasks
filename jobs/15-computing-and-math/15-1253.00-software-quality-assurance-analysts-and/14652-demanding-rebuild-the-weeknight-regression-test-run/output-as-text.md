# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## benchrun.ini

[Open the file](output/benchrun.ini) · INI file, 1 KB

```
; Benchrun 3.2.4  lab controller
; Work order LAB-0418: weeknight run in the 19:15 to 21:45 window
; Load with lane_plan.csv, saturday_plan.csv and quarantine.csv
[run]
days          = mon-fri
start         = 19:15
order         = plan
plan          = lane_plan.csv
; network backups start at 21:45. Anything unfinished turns the run red.
hard_stop     = 21:45
unfinished    = fail

[saturday]
enabled       = yes
start         = 08:00
order         = plan
plan          = saturday_plan.csv
hard_stop     = none
unfinished    = fail

[tests]
; every test has its own limit and rerun setting in the plans. These are the fallback.
timeout_default = 600
retries       = 1
; a pass on the rerun is listed in the morning mail, not hidden
retry_pass    = flag
quarantine    = quarantine.csv

[cases]
root          = \\lab-nas\cases\2026R2
; 2026R2\AXL is empty. Axle tests read 2026R1 until the tables are converted.
; 2026R1 is kept only to 31 Dec 2026. Remove this line once 2026R2\AXL is filled.
root.AXL      = \\lab-nas\cases\2026R1
; on: a test that finds no case files ends in error instead of passing
strict        = on

[report]
mail_to       = engineering@stonycreekweighing.com
; always: so that passes on rerun and quarantined results are seen after a green run
mail_on       = always
keep_days     = 60
```

## lane\_plan.csv

[Open the file](output/lane_plan.csv) · CSV table, 6 KB

| bench | seq | item | timeout\_s | retries |
|---|---|---|---|---|
| B1 | 1 | RESTORE LANDFILL |   |   |
| B1 | 2 | WGH-143 | 70 | 1 |
| B1 | 3 | WGH-154 | 130 | 1 |
| B1 | 4 | WGH-141 | 130 | 1 |
| B1 | 5 | WGH-140 | 70 | 1 |
| B1 | 6 | WGH-142 | 230 | 1 |
| B1 | 7 | WGH-145 | 120 | 0 |
| B1 | 8 | WGH-147 | 360 | 1 |
| B1 | 9 | WGH-148 | 130 | 1 |
| B1 | 10 | WGH-149 | 150 | 1 |
| B1 | 11 | WGH-160 | 230 | 1 |
| B1 | 12 | WGH-157 | 160 | 1 |
| B1 | 13 | WGH-151 | 170 | 1 |
| B1 | 14 | WGH-159 | 90 | 1 |
| B1 | 15 | WGH-150 | 80 | 1 |
| B1 | 16 | WGH-152 | 150 | 1 |
| B1 | 17 | WGH-155 | 130 | 1 |
| B1 | 18 | WGH-161 | 210 | 1 |
| B1 | 19 | WGH-162 | 100 | 1 |
| B1 | 20 | WGH-167 | 170 | 1 |
| B1 | 21 | WGH-163 | 200 | 1 |
| B1 | 22 | WGH-164 | 320 | 1 |
| B1 | 23 | WGH-165 | 100 | 1 |
| B1 | 24 | TKT-225 | 120 | 1 |
| B1 | 25 | TKT-223 | 60 | 1 |
| B1 | 26 | TKT-222 | 340 | 0 |
| B1 | 27 | TKT-224 | 170 | 1 |
| B1 | 28 | RPT-612 | 120 | 1 |
| B1 | 29 | TKT-233 | 160 | 1 |
| B1 | 30 | TKT-235 | 180 | 1 |
| B1 | 31 | TKT-236 | 200 | 1 |
| B1 | 32 | TKT-239 | 90 | 1 |
| B1 | 33 | TKT-240 | 140 | 1 |
| B1 | 34 | RPT-608 | 120 | 1 |
| B1 | 35 | RPT-611 | 130 | 1 |
| B1 | 36 | TKT-227 | 210 | 1 |
| B1 | 37 | TKT-228 | 170 | 1 |
| B1 | 38 | TKT-231 | 110 | 1 |
| B1 | 39 | TKT-232 | 160 | 1 |
| B1 | 40 | TKT-234 | 120 | 1 |
| B1 | 41 | RPT-610 | 160 | 1 |
| B1 | 42 | RPT-613 | 230 | 1 |
| B1 | 43 | RPT-614 | 90 | 1 |
| B1 | 44 | PAY-406 | 170 | 1 |
| B1 | 45 | PAY-408 | 90 | 1 |
| B1 | 46 | PAY-405 | 110 | 1 |
| B1 | 47 | PAY-409 | 190 | 1 |
| B1 | 48 | PAY-410 | 440 | 1 |
| B1 | 49 | TKT-230 | 160 | 1 |
| B1 | 50 | TKT-237 | 190 | 1 |
| B1 | 51 | RESTORE QUARRY |   |   |
| B1 | 52 | WGH-130 | 210 | 1 |
| B1 | 53 | WGH-132 | 110 | 1 |
| B1 | 54 | WGH-133 | 110 | 1 |
| B1 | 55 | WGH-137 | 140 | 1 |
| B1 | 56 | WGH-128 | 460 | 1 |
| B1 | 57 | WGH-129 | 190 | 1 |
| B1 | 58 | WGH-135 | 120 | 1 |
| B1 | 59 | WGH-138 | 140 | 1 |

… (210 more rows in the original file)

## memo.docx

[Open the file](output/memo.docx) · Word document, 41 KB

**To:** Folake Kelley **From:** QA Tools **Copy:** Nancy Gonzales, Larry Bailey **Date:** 23 October 2026

**Subject:** LAB-0418, weeknight run rebuilt for the 19:15 to 21:45 window

The run fits. On typical timings the last bench finishes at 21:33. All 81 legal-for-trade tests stay on weeknights, and nine scrap-yard print tests move to Saturday. I put false reds at 2.1% of nights, about one in 47.

**Expect a red run every night from 2 November until a TicketYard defect is fixed.** Tickets appear to be dated in UTC, so any made after 19:00 Eastern Standard Time carry tomorrow’s date. Reruns were also hiding two other legal-for-trade defects: duplicate ticket numbers, and weights recorded while the truck is moving.

**I need two decisions from you.**

1\. May I load the new setup on Monday 26 October, for five trial nights at 19:15? Tests for different devices now share a database, which they never did under shuffle. I need the week to find and fix any clash before it counts.

2\. If the date fix is late, do we accept a red run each night? I advise yes. A green run would clear builds for customers under QA-07 5.2 with a wrong date on the ticket.

#### Planned finish times

| **Bench** | **Tests** | **Finish** | **What it runs**                                                                            |
|-----------|-----------|------------|---------------------------------------------------------------------------------------------|
| B1        | 70        | 21:32      | All streaming and all card payment tests; landfill scale and ticket tests; BIL-709, RPT-616 |
| B2        | 94        | 21:32      | Quarry and scrap scale tests (not streaming), quarry and scrap tickets, axle tests, set-up  |
| B3        | 30        | 21:31      | Quarry and landfill printing                                                                |
| B4        | 64        | 21:33      | Upgrades, multi-site, billing                                                               |

The times are median durations on today’s PCs, plus 7 seconds a test for launch and clean-up, which the history leaves out. Reports use their slower timings since build 4.18.0; axle tests use timings from before 22 September. In a 20,000-night simulation each bench finished by 21:35 on at least 97% of nights, and none ran past 21:45. Each test has its own time limit, about one and a half times its typical duration. Anything unfinished at 21:45 turns the run red.

The handover says four benches need roughly 100 minutes. The real figure is about 137 minutes a bench, because the note leaves out restores, launch time and the slower B3. That is with restores already cut from about 34 a night to 11.

#### Every test that failed on more than one night

Nights failed, out of 44, are in brackets. I disagree with Hassan Tidwell’s handover note on most of these, and say where.

[TABLE]

**The axle tests never failed because they test nothing.** The handover calls AXL “solid” and “quick now”. The case files moved on 22 September to a share whose AXL folder is empty. Since then all eight tests have passed in 0.4 s, against 57 to 232 s before, so no 4.18 build has been checked against the axle tables. I pointed AXL back to the 2026R1 share and set Benchrun to fail any test that finds no case files.

**Two smaller changes.** CFG-910 leaves quarantine, because it passed on all 44 nights. The morning mail now comes after every run and lists any test that needed its rerun to pass. QA Tools will report each legal-for-trade failure to Nancy the next working day, even if the rerun passed.

#### How I got the false-red figure

A false red needs a first failure and a failed rerun. From the failure rates above, two in a row comes to 0.8% for CFG-918 and 0.5% each for WGH-154 and TKT-218. One-off browser faults (7 in 44 nights) add 0.4% across the six counted tests that get no rerun. Total: 2.1%. Replaying the 44 nights under the new rules gives no false reds, and 16 red nights for real defects, not counting the date defect.

Counting SIT-816 would raise the figure to 6.6%, over your limit. Counting INV-956 would raise it to 4.3%, too close to 5%, so I quarantined both. Forty-four nights is a short record: the true rate could still be as high as about 6%.

#### What moved to Saturday (08:00, B3, about 33 minutes)

**PRN-340 to PRN-348, scrap-yard labels and sheets.** Only B3 has printers, and all 39 print tests would take it to 22:04. These nine are not legal for trade, found no defects in 12 months and never failed in the history. Moving them also saves a 400-second restore. Bringing back even the shortest would push out at least one test that has found defects. The cost: a scrap printing fault can now go unseen for up to a week.

#### What other people have to do

| **Who**         | **Before Monday 2 November**                                                                                                                                                                                                                                     | **Later**                                                                                                         |
|-----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| Benjamin Wang   | Fix the ticket date (TKT-201, 222, 241) by Friday 30 October. Start on WGH-115 and WGH-145. In the trial week a date test proves the fix only if it starts after 20:00.                                                                                          | SIT-816: find why the badge is late. Finish WGH-115 and WGH-145.                                                  |
| Nancy Gonzales  | Take this as the QA-07 2.3 report. WGH-115 failed on 24 and 26 August and 1, 15 and 16 September; WGH-145 on 20 August, 9 and 23 September and 13 October. Decide whether customers must be told. Quarantining any of the five tests needs your written release. | —                                                                                                                 |
| Larry Bailey    | By Monday 26 October: confirm all benches can read \\lab-nas\cases\2026R1, and that nobody uses PayTerm from 19:15 to 21:45.                                                                                                                                     | Fit B2 with the same FTDI adapter as B1. Leave B3 on for Saturdays.                                               |
| Sanjay James    | Review the first real axle results on Tuesday 27 October.                                                                                                                                                                                                        | Convert the axle tables into 2026R2 before 31 December, when 2026R1 may go. INV-956: move or shorten the message. |
| Betty Armstrong | Look for customer reports of tickets dated a day ahead, or of two tickets with one number. Tell Nancy by Friday 30 October.                                                                                                                                      | —                                                                                                                 |
| Folake Kelley   | The two decisions above. Sign an exception for any build that ships on a red run.                                                                                                                                                                                | —                                                                                                                 |

#### What it takes to leave quarantine

The named developer finds and fixes the cause, without loosening the check (QA-07 4.2). The test then passes on the first attempt 21 weeknights in a row; unfixed, INV-956 would manage that less than 5% of the time. QA Tools then removes the line and tells you. Anything still there on 18 December comes to you. No legal-for-trade test goes in without Nancy’s written release.

## quarantine.csv

[Open the file](output/quarantine.csv) · CSV table, 1 KB

| test\_id | mode | note |
|---|---|---|
| SIT-816 | run | Sync badge not shown within 10 s. Failed 8 of 44 nights and 2 of 8 reruns. Owner Benjamin Wang. Leaves after the cause is fixed and 21 weeknights in a row pass on the first attempt. Review 18 Dec 2026. |
| INV-956 | run | 'Saved' message covers the Post button. Failed 6 of 44 nights and 1 of 6 reruns. Owner Sanjay James. Leaves after the cause is fixed and 21 weeknights in a row pass on the first attempt. Review 18 Dec 2026. |

## saturday\_plan.csv

[Open the file](output/saturday_plan.csv) · CSV table, 1 KB

| bench | seq | item | timeout\_s | retries |
|---|---|---|---|---|
| B3 | 1 | RESTORE SCRAP |   |   |
| B3 | 2 | PRN-340 | 250 | 1 |
| B3 | 3 | PRN-341 | 350 | 1 |
| B3 | 4 | PRN-342 | 160 | 1 |
| B3 | 5 | PRN-343 | 310 | 1 |
| B3 | 6 | PRN-344 | 430 | 1 |
| B3 | 7 | PRN-345 | 110 | 1 |
| B3 | 8 | PRN-346 | 160 | 1 |
| B3 | 9 | PRN-347 | 350 | 1 |
| B3 | 10 | PRN-348 | 370 | 1 |
