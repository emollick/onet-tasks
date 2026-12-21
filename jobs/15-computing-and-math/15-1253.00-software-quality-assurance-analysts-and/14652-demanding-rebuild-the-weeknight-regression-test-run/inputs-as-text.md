# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## QA-07\_weeknight\_regression.docx

[Open the file](inputs/QA-07_weeknight_regression.docx) · Word document, 37 KB

#### QA-07 Weeknight regression run

Stonycreek Weighing Systems, Inc. Revision 4, 9 March 2026  
Owner: Nancy Gonzales, weights and measures compliance

##### 1. Scope

This procedure covers the automated regression run of TicketYard in the Johnstown bench lab. It does not cover field acceptance or scale certification.

##### 2. Legal-for-trade tests

A test is marked legal for trade in the catalogue when it checks something a state inspector can hold us or a customer to: the captured weight, the tare, the net, the ticket record or the printed ticket.

2.1 Every legal-for-trade test runs every weeknight.

2.2 A legal-for-trade test is not quarantined, skipped or moved off the weeknight run without the written release of the compliance owner.

2.3 A failure in a legal-for-trade test is reported to the compliance owner on the next working day.

##### 3. Other tests

3.1 Every other test in the catalogue runs at least once a week.

3.2 The QA tools analyst may quarantine a test that is not legal for trade.

##### 4. Reruns

4.1 A failed test may be rerun once in the same run.

4.2 No test is edited, shortened or removed to obtain a pass.

##### 5. Morning review

5.1 The QA tools analyst reads the result by 9:00 and names an owner for every failure.

5.2 No build goes to a customer on a red run unless the engineering manager has signed the exception.

##### 6. People

| Role                                       | Name            |
|--------------------------------------------|-----------------|
| Engineering manager                        | Folake Kelley   |
| Compliance owner                           | Nancy Gonzales  |
| Bench lab technician                       | Larry Bailey    |
| Developer, weighing and tickets            | Benjamin Wang   |
| Developer, billing, reports and case files | Sanjay James    |
| Customer support                           | Betty Armstrong |

## bench\_inventory.xlsx

[Open the file](inputs/bench_inventory.xlsx) · Excel workbook, 7 KB

**Sheet: Benches**

| Bench | PC | CPU / RAM | In service | Attached devices | Clock | Notes |
|---|---|---|---|---|---|---|
| B1 | Dell OptiPlex 7010 | i5-13500 / 16 GB | 2024-02-12 | Indicator simulators SIM-01, SIM-02 (RS-232 through USB adapter, FTDI FT232R) | US Eastern, auto DST | Streams at 10 Hz on both ports |
| B2 | Dell OptiPlex 7010 | i5-13500 / 16 GB | 2024-02-12 | Indicator simulators SIM-03, SIM-04 (RS-232 through USB adapter, unbranded, CH340) | US Eastern, auto DST | Adapter changed 28 Sep, see lab log |
| B3 | HP ProDesk 600 G4 | i5-8500 / 16 GB | 2019-06-03 | Epson LQ-590II forms printer, Zebra ZD421 label printer, Star TSP143 roll printer, HP M404 laser | US Eastern, auto DST | Only bench with printers. Printer output captured over the parallel/USB tap built into the B3 cabinet |
| B4 | Dell Pro Slim | Core 5 / 16 GB | 2026-09-19 | None | US Eastern, auto DST | Replaced Sept. Old unit (i3-6100) recycled |

**Sheet: Software and licences**

| Item | Version | Installed on | Licence | Seats | Renewal |
|---|---|---|---|---|---|
| Benchrun | 3.2.4 | B1 B2 B3 B4 | site | n/a |   |
| PayTerm terminal emulator | 7.1 | B1 B2 B3 B4 | floating, lab licence server | 1 | 2027-03-31 |
| SQL Server Developer | 2022 | B1 B2 B3 B4 | free | n/a |   |
| Chrome, pinned | 140 | B1 B2 B3 B4 | free | n/a |   |
| ScaleSim indicator simulator | 5.0 | B1 B2 | per device | 4 | 2027-01-15 |
| Snapshot store (database restores) | n/a | lab-nas | n/a | n/a |   |

**Sheet: Case shares**

| Share | Folder | Files | Last written | Notes |
|---|---|---|---|---|
| \\\\lab-nas\\cases\\2026R1 | AXL | 61 | 2026-04-14 | PA axle and bridge tables |
| \\\\lab-nas\\cases\\2026R1 | BIL | 38 | 2026-04-14 |   |
| \\\\lab-nas\\cases\\2026R1 | SIT | 17 | 2026-04-14 | R1 share is read-only, kept to 31 Dec 2026 |
| \\\\lab-nas\\cases\\2026R2 | AXL | 0 | 2026-09-21 | empty, conversion not started (SJ) |
| \\\\lab-nas\\cases\\2026R2 | BIL | 44 | 2026-09-21 |   |
| \\\\lab-nas\\cases\\2026R2 | SIT | 19 | 2026-09-21 |   |

## benchrun.ini

[Open the file](inputs/benchrun.ini) · INI file, 1 KB

```
; Benchrun 3.2.4  lab controller  HT
; last change 2026-09-22
[run]
days          = mon-fri
start         = 22:00
order         = shuffle
plan          =
hard_stop     = none
unfinished    = ignore

[saturday]
enabled       = no
start         = 08:00
order         = shuffle
plan          =
hard_stop     = none

[tests]
timeout_default = 600
retries       = 1
retry_pass    = pass
quarantine    = quarantine.csv

[cases]
root          = \\lab-nas\cases\2026R2
strict        = off

[report]
mail_to       = engineering@stonycreekweighing.com
mail_on       = red
keep_days     = 60
```

## benchrun\_operator\_guide.pdf

[Open the file](inputs/benchrun_operator_guide.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Benchrun 3.2 operator guide
1
Benchrun 3.2
Operator guide
Benchrun starts test suites on lab benches, restores the database each test needs, applies time limits and
reruns, and reports one colour for the run. This guide covers the controller settings and the files an operator
edits. Test authoring is in a separate guide.
1. Files
File
Purpose
benchrun.ini
Controller settings. Read once at the start of each run.
lane plan (.csv)
Which items run on which bench, in what order. Named by plan. Used only when order =
plan.
quarantine.csv
Tests whose results do not affect the colour of the run.
history export (.csv)
One row for every attempt and every restore. See section 8.
2. Settings
Key
Values
Effect
[run] days
mon-fri
Nights on which the run starts.
[run] start
hh:mm
Local controller time.
[run] order
shuffle | plan
shuffle: cuts the catalogue into batches of up to ten tests that
share a snapshot and a kind of device, shares the batches out
among benches that have the device, and restores before every
batch. plan: follows the lane plan exactly.
[run] plan
file name
Lane plan to follow. Ignored under shuffle.
[run] hard_stop
hh:mm | none
At this time no further item is started and any running test is killed.
[run] unfinished
ignore | fail
How items not started, or killed, at hard_stop count toward the
colour of the run.
[saturday] enabled
yes | no
Runs a second schedule on Saturdays. The section takes the
same keys as [run], except days. [tests], [cases] and [report] apply
to both.
[tests]
timeout_default
seconds
Used for a test when the lane plan gives no timeout, and for all
tests under shuffle.
[tests] retries
0 | 1
Reruns after a failure, error or timeout, where the lane plan gives
no value.
[tests] retry_pass
pass | flag | fail
What to make of a test that fails and then passes. pass: reported
as a pass. flag: does not turn the run red, and the test is listed in
the morning mail under "Passed on retry". fail: turns the run red.
[cases] root
path
Share that holds case files. Tests in modules AXL, BIL and SIT
loop over the case files found for them in root\module.
[cases] root.XXX
path
Share to use for module XXX in place of root. The module folder
name is added to it in the same way.
[cases] strict
on | off
on: a test that finds no case files ends in error. off: a test runs the
cases it finds.
[report] mail_to
addresses
Comma separated.

--- page 2 of 3 ---
Benchrun 3.2 operator guide
2
Key
Values
Effect
[report] mail_on
red | always
red: the morning mail goes out only after a red run.
[report] keep_days
number
Days of history kept on the controller.
3. Lane plan
A comma separated file with one header line and one line for each item. A bench works through its own lines in
seq order, independently of the other benches. All benches start together.
bench,seq,item,timeout_s,retries
B2,1,RESTORE EMPTY,,
B2,2,XYZ-001,90,1
B2,3,XYZ-002,240,0
Column
Content
bench
B1 to B4.
seq
Whole number, unique within the bench.
item
A test ID, or RESTORE and the snapshot name.
timeout_s
Seconds allowed for each attempt. Blank takes timeout_default. Leave blank on RESTORE lines.
retries
0 or 1. Blank takes the setting in benchrun.ini.
Under order = plan the controller does what the file says and nothing more. It restores only where there is a
RESTORE line. It does not check that the right snapshot is loaded, that the bench has the device, or that
another bench is holding something the test needs.
4. Snapshots and sessions
RESTORE replaces the bench database with a clean copy of the snapshot. The stretch from one restore to the
next is a session. Tests in a session share the database, and whatever one test writes is there for the tests that
follow it. Databases are local to each bench. A bench starts the night with whatever the previous run left on it.
5. Time limits and reruns
A test that reaches its time limit is killed and recorded as timeout. A rerun starts straight away, on the same
bench and in the same session. If the rerun also fails, the test has failed.
6. Colour of the run
The run is red if any test outside quarantine ends in fail, error or timeout after its reruns. Otherwise it is green.
Two settings in section 2, unfinished and retry_pass, change what counts.
7. Quarantine
A comma separated file with columns test_id,mode,note. Mode run runs the test where the lane plan puts
it and reports the result without counting it toward the colour. Mode skip does not run it. The note is free text
and is printed in the morning mail.
8. History export
Column
Content
run_id
N and the month and day on which the run started.
bench, seq
Bench, and position in that bench's lane that night.

--- page 3 of 3 ---
Benchrun 3.2 operator guide
3
Column
Content
item
Test ID or RESTORE line.
attempt
1, or 2 for a rerun.
start_local
Bench clock at the start of the attempt.
duration_s
Seconds from the first step of the item to the last. Launching the test process and clearing up after
it are outside this figure.
result
pass, fail, error, timeout. Restores show ok.
message
First line of the failure, or the last step before a kill.
9. Emulators and simulators
Indicator simulators belong to the bench they are cabled to. PayTerm is started by each PAY test as it begins
and released as it ends. It draws its licence from the lab licence server. Benchrun does not queue for it.
```

## handover\_tidwell.eml

[Open the file](inputs/handover_tidwell.eml) · email, 2 KB

```
From: Hassan Tidwell <htidwell@stonycreekweighing.com>
To: Folake Kelley <fkelley@stonycreekweighing.com>
Cc: Larry Bailey <lbailey@stonycreekweighing.com>
Date: Fri, 16 Oct 2026 16:12:08 -0400
Subject: Nightly run handover

Folake,

Here is where the nightly run stands before I go over to field service on Monday.

Room in the window. There are 267 tests and they average about a minute and a half. Over four benches that is roughly 100 minutes, so two and a half hours should be comfortable.

Ticket date tests (TKT-201, TKT-222, TKT-241). They depend on when in the night they land. Late in the run they pass, early they don't. I quarantined TKT-201 and meant to do the other two.

WGH-115 and WGH-145. Each one drops out now and then and passes on the rerun every time. Timing in the automation, I think. They need a longer wait, or quarantine.

PAY tests. The emulator refuses to open a session some nights. A rerun rarely helps. I put it down to the emulator.

UPG-854, the ten-year archive. It hangs at 600 seconds about half the time. I would skip it.

Streaming tests. They have been poor for about three weeks. I suspect the 4.18 work on the frame reader, but I have not chased it.

TKT-225, BIL-708, BIL-709, SIT-804 and TKT-202. Failures look random to me and reruns do not clear them. Candidates for quarantine.

AXL tests. These are solid. Not one failure since I can remember, and they are quick now.

If a test fails and passes on the rerun, Benchrun calls it a pass, so you will not see those unless you open the history export.

Hassan
```

## lab\_log.txt

[Open the file](inputs/lab_log.txt) · text, 2 KB

```
LAB LOG   bench lab, Johnstown   (newest at bottom, initial your entries)
LB Larry Bailey   HT Hassan Tidwell   SJ Sanjay James   BW Benjamin Wang

2026-08-14  HT  Benchrun 3.2.4 installed on controller and all four benches. Order set to shuffle.
2026-08-17  HT  First shuffled run tonight. History export starts here.
2026-08-21  LB  Ribbon changed on the LQ-590. Forms restocked, 2 cartons.
2026-08-24  BW  TicketYard build 4.17.1 to lab.
2026-08-28  SJ  Build 4.17.2. Credit memo sign fixed (TY-3391).
2026-09-04  LB  No run Monday 7 Sept, Labor Day. Controller calendar updated.
2026-09-08  BW  Build 4.17.3. New void form LF-2.
2026-09-11  SJ  Build 4.17.4. LF-2 reason line fixed (TY-3407).
2026-09-14  LB  UPS battery replaced on the lab rack, 20 min outage at lunch. Nothing running.
2026-09-16  SJ  Build 4.17.5. Hauler settlement changes.
2026-09-18  SJ  Build 4.17.6. Deduction posted twice, fixed (TY-3415).
2026-09-19  LB  B4 PC replaced, old one was on its last legs. Imaged from B1. Same name and address.
2026-09-22  HT  Case files: root moved to the 2026R2 share ahead of tonight's run. SJ still has the axle tables to convert.
2026-09-24  LB  Label stock for the Zebra, 4 x 6, two rolls left.
2026-09-28  LB  B2: USB to serial adapter had a cracked shell and kept dropping out when touched. Put in a spare from the drawer. Both simulators come up, weights read right on the screen.
2026-10-01  LB  Windows updates, all benches, rebooted. Clocks checked against time.nist.gov, all within a second.
2026-10-05  BW  Build 4.18.0. Reports now read through the audit store. They are slower. That is the design and it is staying.
2026-10-08  BW  Build 4.18.1. Site month-to-date report 500 fixed (TY-3436).
2026-10-12  LB  Inventory sheet brought up to date.
2026-10-16  HT  History exported for Folake, 17 Aug through run N1016, to be added Saturday morning. Keys and badge handed in.
```

## nightly\_history.csv

[Open the file](inputs/nightly_history.csv) · CSV table, 754 KB

| run\_id | bench | seq | item | attempt | start\_local | duration\_s | result | message |
|---|---|---|---|---|---|---|---|---|
| N0817 | B1 | 1 | RESTORE LANDFILL | 1 | 2026-08-17 22:00:05 | 475.4 | ok |   |
| N0817 | B1 | 2 | WGH-145 | 1 | 2026-08-17 22:08:07 | 63.1 | pass |   |
| N0817 | B1 | 3 | WGH-149 | 1 | 2026-08-17 22:09:18 | 84.6 | pass |   |
| N0817 | B1 | 4 | WGH-143 | 1 | 2026-08-17 22:10:50 | 26.3 | pass |   |
| N0817 | B1 | 5 | WGH-162 | 1 | 2026-08-17 22:11:24 | 47.7 | pass |   |
| N0817 | B1 | 6 | WGH-154 | 1 | 2026-08-17 22:12:19 | 69.6 | pass |   |
| N0817 | B1 | 7 | WGH-142 | 1 | 2026-08-17 22:13:35 | 138.1 | pass |   |
| N0817 | B1 | 8 | WGH-148 | 1 | 2026-08-17 22:16:00 | 73.1 | pass |   |
| N0817 | B1 | 9 | RESTORE LANDFILL | 1 | 2026-08-17 22:17:21 | 469.0 | ok |   |
| N0817 | B1 | 10 | WGH-155 | 1 | 2026-08-17 22:25:16 | 75.3 | pass |   |
| N0817 | B1 | 11 | WGH-167 | 1 | 2026-08-17 22:26:39 | 97.1 | pass |   |
| N0817 | B1 | 12 | WGH-147 | 1 | 2026-08-17 22:28:22 | 225.5 | pass |   |
| N0817 | B1 | 13 | WGH-152 | 1 | 2026-08-17 22:32:14 | 83.9 | pass |   |
| N0817 | B1 | 14 | WGH-161 | 1 | 2026-08-17 22:33:45 | 121.6 | pass |   |
| N0817 | B1 | 15 | WGH-141 | 1 | 2026-08-17 22:35:54 | 69.2 | pass |   |
| N0817 | B1 | 16 | WGH-140 | 1 | 2026-08-17 22:37:10 | 30.1 | pass |   |
| N0817 | B1 | 17 | WGH-151 | 1 | 2026-08-17 22:37:46 | 89.5 | pass |   |
| N0817 | B1 | 18 | RESTORE SCRAP | 1 | 2026-08-17 22:39:23 | 335.1 | ok |   |
| N0817 | B1 | 19 | WGH-170 | 1 | 2026-08-17 22:45:04 | 94.6 | pass |   |
| N0817 | B1 | 20 | WGH-171 | 1 | 2026-08-17 22:46:45 | 30.3 | pass |   |
| N0817 | B1 | 21 | WGH-177 | 1 | 2026-08-17 22:47:24 | 150.9 | pass |   |
| N0817 | B1 | 22 | WGH-174 | 1 | 2026-08-17 22:50:02 | 121.9 | pass |   |
| N0817 | B1 | 23 | WGH-179 | 1 | 2026-08-17 22:52:12 | 43.1 | pass |   |
| N0817 | B1 | 24 | WGH-169 | 1 | 2026-08-17 22:53:02 | 45.1 | pass |   |
| N0817 | B1 | 25 | RESTORE LANDFILL | 1 | 2026-08-17 22:53:54 | 494.9 | ok |   |
| N0817 | B1 | 26 | WGH-164 | 1 | 2026-08-17 23:02:17 | 205.1 | pass |   |
| N0817 | B1 | 27 | WGH-157 | 1 | 2026-08-17 23:05:50 | 90.1 | pass |   |
| N0817 | B1 | 28 | WGH-150 | 1 | 2026-08-17 23:07:27 | 37.8 | pass |   |
| N0817 | B1 | 29 | WGH-165 | 1 | 2026-08-17 23:08:11 | 50.8 | pass |   |
| N0817 | B1 | 30 | WGH-163 | 1 | 2026-08-17 23:09:09 | 120.7 | pass |   |
| N0817 | B1 | 31 | WGH-160 | 1 | 2026-08-17 23:11:16 | 144.7 | pass |   |
| N0817 | B1 | 32 | WGH-159 | 1 | 2026-08-17 23:13:47 | 48.3 | pass |   |
| N0817 | B1 | 33 | RESTORE QUARRY | 1 | 2026-08-17 23:14:42 | 293.5 | ok |   |
| N0817 | B1 | 34 | AXL-507 | 1 | 2026-08-17 23:19:42 | 86.7 | pass |   |
| N0817 | B1 | 35 | TKT-220 | 1 | 2026-08-17 23:21:17 | 73.6 | pass |   |
| N0817 | B1 | 36 | AXL-505 | 1 | 2026-08-17 23:22:37 | 111.4 | pass |   |
| N0817 | B1 | 37 | TKT-213 | 1 | 2026-08-17 23:24:36 | 31.6 | pass |   |
| N0817 | B1 | 38 | TKT-219 | 1 | 2026-08-17 23:25:14 | 143.2 | pass |   |
| N0817 | B1 | 39 | AXL-509 | 1 | 2026-08-17 23:27:44 | 137.2 | pass |   |
| N0817 | B1 | 40 | AXL-506 | 1 | 2026-08-17 23:30:08 | 226.2 | pass |   |
| N0817 | B1 | 41 | AXL-501 | 1 | 2026-08-17 23:34:02 | 59.2 | pass |   |
| N0817 | B1 | 42 | RPT-602 | 1 | 2026-08-17 23:35:09 | 36.6 | pass |   |
| N0817 | B1 | 43 | RESTORE MULTISITE | 1 | 2026-08-17 23:35:53 | 523.2 | ok |   |
| N0817 | B1 | 44 | SIT-811 | 1 | 2026-08-17 23:44:44 | 56.5 | pass |   |
| N0817 | B1 | 45 | SIT-804 | 1 | 2026-08-17 23:45:48 | 139.0 | pass |   |
| N0817 | B1 | 46 | SIT-806 | 1 | 2026-08-17 23:48:14 | 155.1 | pass |   |
| N0817 | B1 | 47 | RPT-625 | 1 | 2026-08-17 23:50:56 | 86.0 | pass |   |
| N0817 | B1 | 48 | RPT-623 | 1 | 2026-08-17 23:52:29 | 109.2 | pass |   |
| N0817 | B1 | 49 | SIT-815 | 1 | 2026-08-17 23:54:25 | 107.7 | pass |   |
| N0817 | B1 | 50 | SIT-809 | 1 | 2026-08-17 23:56:19 | 89.9 | pass |   |
| N0817 | B1 | 51 | SIT-812 | 1 | 2026-08-17 23:57:56 | 43.0 | pass |   |
| N0817 | B1 | 52 | SIT-808 | 1 | 2026-08-17 23:58:46 | 68.2 | pass |   |
| N0817 | B1 | 53 | RESTORE SCRAP | 1 | 2026-08-18 00:00:01 | 325.5 | ok |   |
| N0817 | B1 | 54 | TKT-246 | 1 | 2026-08-18 00:05:33 | 83.3 | pass |   |
| N0817 | B1 | 55 | TKT-243 | 1 | 2026-08-18 00:07:03 | 72.9 | pass |   |
| N0817 | B1 | 56 | INV-954 | 1 | 2026-08-18 00:08:24 | 64.0 | pass |   |
| N0817 | B1 | 57 | TKT-254 | 1 | 2026-08-18 00:09:34 | 86.8 | pass |   |
| N0817 | B1 | 58 | TKT-241 | 1 | 2026-08-18 00:11:09 | 62.9 | pass |   |
| N0817 | B1 | 59 | INV-953 | 1 | 2026-08-18 00:12:18 | 31.8 | pass |   |

… (13,494 more rows in the original file)

## quarantine.csv

[Open the file](inputs/quarantine.csv) · CSV table, 1 KB

| test\_id | mode | note |
|---|---|---|
| CFG-910 | run | fails about 1 in 5. HT 05/28 |
| SIT-816 | run | sync badge timing. HT 06/12 |
| TKT-201 | run | ticket date, comes and goes. HT 07/02 |

## test\_catalogue.xlsx

[Open the file](inputs/test_catalogue.xlsx) · Excel workbook, 21 KB

**Sheet: Catalogue**

| TicketYard regression catalogue, weeknight set, 267 tests. Defect counts from the tracker, 20 Oct 2025 to 16 Oct 2026, confirmed product defects only. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Test ID | Title | Snapshot | Device | Legal for trade | Added | Defects found, 12 mo | Last found |
| WGH-101 | Gross capture at 80,000 lb, single draft | QUARRY | indicator | Y | 2023-03-18 | 0 |   |
| WGH-102 | Gross capture at 20 lb division boundary | QUARRY | indicator | Y | 2022-09-07 | 0 |   |
| WGH-103 | Tare entry by keyboard, net computed to nearest division | QUARRY | indicator | Y | 2023-02-10 | 2 | 2025-10-23 |
| WGH-104 | Stored tare recalled by truck number | QUARRY | indicator | Y | 2024-09-05 | 0 |   |
| WGH-106 | Expired stored tare is refused | QUARRY | indicator | Y | 2023-09-19 | 1 | 2026-04-09 |
| WGH-107 | Net cannot be negative, outbound lighter than inbound | QUARRY | indicator | Y | 2024-03-15 | 3 | 2025-11-09 |
| WGH-108 | Zero key refused beyond 2% of capacity | QUARRY | indicator | Y | 2024-02-19 | 0 |   |
| WGH-109 | Over-capacity blanks weight and blocks ticket | QUARRY | indicator | Y | 2022-08-08 | 3 | 2026-05-24 |
| WGH-110 | Indicator unplugged mid-weigh, ticket held open | QUARRY | indicator | Y | 2022-04-22 | 0 |   |
| WGH-111 | Indicator reconnects, held ticket resumes | QUARRY | indicator | Y | 2023-08-01 | 0 |   |
| WGH-112 | lb to ton conversion on ticket, two decimals | QUARRY | indicator | Y | 2024-05-01 | 2 | 2025-11-21 |
| WGH-114 | Manual weight entry flagged MANUAL on record | QUARRY | indicator | Y | 2024-09-27 | 1 | 2025-12-11 |
| WGH-115 | Two lanes close a ticket at the same moment, numbers stay unique | QUARRY | indicator | Y | 2024-01-20 | 0 |   |
| WGH-116 | Operator lane switch keeps pending weight | QUARRY | indicator | N | 2024-05-21 | 0 |   |
| WGH-118 | Lane display follows active indicator | QUARRY | indicator | N | 2022-05-29 | 0 |   |
| WGH-120 | Traffic light turns green after accept | QUARRY | indicator | N | 2023-04-11 | 1 | 2026-02-04 |
| WGH-121 | Weigh-in queue shows oldest truck first | QUARRY | indicator | N | 2024-06-06 | 0 |   |
| WGH-122 | Queue survives client restart | QUARRY | indicator | N | 2024-02-24 | 0 |   |
| WGH-123 | Split draft, two platforms summed | QUARRY | indicator | Y | 2022-04-26 | 2 | 2026-05-18 |
| WGH-124 | Split draft refused when platform 2 is off zero | QUARRY | indicator | Y | 2022-07-21 | 2 | 2026-06-28 |
| WGH-125 | Indicator settings screen saves port and baud | QUARRY | indicator | N | 2023-05-09 | 0 |   |
| WGH-126 | Operator log shows indicator faults | QUARRY | indicator | N | 2023-11-02 | 1 | 2025-12-16 |
| WGH-128 | Continuous stream, weight updates at 10 per second | QUARRY | indicator (stream) | Y | 2024-04-21 | 0 |   |
| WGH-129 | Continuous stream, dropped frame is discarded | QUARRY | indicator (stream) | Y | 2024-09-02 | 0 |   |
| WGH-130 | Continuous stream, live weight matches indicator over 60 s | QUARRY | indicator (stream) | Y | 2022-03-09 | 2 | 2026-04-07 |
| WGH-132 | Continuous stream, sign and decimal decoded, format A | QUARRY | indicator (stream) | Y | 2023-09-04 | 2 | 2025-12-27 |
| WGH-133 | Continuous stream, sign and decimal decoded, format C | QUARRY | indicator (stream) | Y | 2022-05-26 | 2 | 2026-07-03 |
| WGH-134 | Continuous stream, graph of truck rolling on | QUARRY | indicator (stream) | N | 2023-09-02 | 0 |   |
| WGH-135 | Continuous stream, gate opens on threshold | QUARRY | indicator (stream) | N | 2022-05-10 | 3 | 2026-05-23 |
| WGH-136 | Continuous stream, idle lane falls back to poll | QUARRY | indicator (stream) | N | 2023-12-15 | 0 |   |
| WGH-137 | Continuous stream, overload flag decoded | QUARRY | indicator (stream) | Y | 2022-08-24 | 1 | 2026-01-02 |
| WGH-138 | Continuous stream, two hour soak, shortened | QUARRY | indicator (stream) | N | 2022-04-25 | 3 | 2025-11-10 |
| WGH-140 | Inbound and outbound weigh, landfill lane | LANDFILL | indicator | Y | 2024-01-29 | 0 |   |
| WGH-141 | Stored tare refused for roll-off containers | LANDFILL | indicator | Y | 2024-04-02 | 1 | 2026-01-04 |
| WGH-142 | Roll-off container tare plus truck tare | LANDFILL | indicator | Y | 2023-10-11 | 0 |   |
| WGH-143 | Minimum load rule, net under 400 lb | LANDFILL | indicator | Y | 2024-08-06 | 4 | 2025-12-21 |
| WGH-145 | Weight not recorded until indicator reads stable | LANDFILL | indicator | Y | 2024-09-13 | 0 |   |
| WGH-147 | Zero tracking off while ticket is open | LANDFILL | indicator | Y | 2023-11-16 | 0 |   |
| WGH-148 | Split weigh, transfer trailer on 70 ft deck | LANDFILL | indicator | Y | 2024-03-23 | 0 |   |
| WGH-149 | Outbound weigh with lane 2 indicator at kg | LANDFILL | indicator | Y | 2024-01-20 | 0 |   |
| WGH-150 | Unattended lane, badge read starts weigh | LANDFILL | indicator | N | 2023-09-30 | 0 |   |
| WGH-151 | Unattended lane, badge unknown, call office | LANDFILL | indicator | N | 2024-08-05 | 1 | 2025-12-03 |
| WGH-152 | Unattended lane, gate arm sequence | LANDFILL | indicator | N | 2024-08-01 | 0 |   |
| WGH-154 | Unattended lane, ticket closes on second weigh | LANDFILL | indicator | Y | 2023-06-06 | 2 | 2026-04-25 |
| WGH-155 | Lane camera still saved with weigh-in | LANDFILL | indicator | N | 2022-09-20 | 0 |   |
| WGH-157 | Queue order kept when two lanes feed one scale | LANDFILL | indicator | N | 2023-03-24 | 4 | 2025-10-29 |
| WGH-159 | Scale offline, flat-rate by volume offered | LANDFILL | indicator | N | 2022-03-01 | 1 | 2026-04-06 |
| WGH-160 | Scale back online, flat-rate no longer offered | LANDFILL | indicator | Y | 2022-10-05 | 0 |   |
| WGH-161 | Continuous stream, landfill lane, weight matches indicator | LANDFILL | indicator (stream) | Y | 2022-12-02 | 0 |   |
| WGH-162 | Continuous stream, stable flag decoded | LANDFILL | indicator (stream) | Y | 2022-05-30 | 0 |   |
| WGH-163 | Continuous stream, unattended lane threshold start | LANDFILL | indicator (stream) | N | 2022-12-17 | 0 |   |
| WGH-164 | Continuous stream, remote display mirror | LANDFILL | indicator (stream) | N | 2024-05-11 | 0 |   |
| WGH-165 | Continuous stream, lane 2 at 1200 baud | LANDFILL | indicator (stream) | N | 2023-03-26 | 0 |   |
| WGH-167 | Continuous stream, resumes after cable pull | LANDFILL | indicator (stream) | N | 2023-07-23 | 1 | 2026-05-27 |
| WGH-169 | Platform scale 5,000 lb x 1 lb, buy ticket | SCRAP | indicator | Y | 2024-05-05 | 0 |   |
| WGH-170 | Bench scale 100 lb x 0.02 lb, copper | SCRAP | indicator | Y | 2024-03-25 | 0 |   |
| WGH-171 | Scale selected by commodity, truck or platform | SCRAP | indicator | Y | 2023-12-24 | 0 |   |
| WGH-173 | Tare a gaylord box by barcode | SCRAP | indicator | Y | 2024-04-17 | 0 |   |

… (209 more rows in the original file)

**Sheet: Modules**

| Module | Area | Developer |
|---|---|---|
| WGH | Weighing, indicators, lanes | Benjamin Wang |
| TKT | Tickets, orders, kiosk, shift | Benjamin Wang |
| PRN | Printed output | Sanjay James |
| PAY | Card payments | Sanjay James |
| AXL | Axle weights and road limits | Sanjay James |
| RPT | Reports | Sanjay James |
| BIL | Billing and haulers | Sanjay James |
| SIT | Multi-site | Benjamin Wang |
| INV | Scrap inventory | Sanjay James |
| UPG | Upgrade and archive | Benjamin Wang |
| CFG | Set-up and administration | Benjamin Wang |
