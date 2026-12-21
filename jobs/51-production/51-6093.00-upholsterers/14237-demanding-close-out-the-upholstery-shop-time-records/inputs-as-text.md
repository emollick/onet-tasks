# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SOP\_UPH-07\_bench\_time.docx

[Open the file](inputs/SOP_UPH-07_bench_time.docx) · Word document, 37 KB

#### SOP UPH-07 Bench Time and Job Time Records

Presidio Coast Health, Facility Shops, Furniture & Upholstery (dept 7420)  
Rev 3, January 2025. Owner: Manager, Facility Shops

##### 1. Purpose

Every job that comes through the shop carries a record of the labor it took. Finance uses the record to charge departments. The shop uses it to quote and schedule.

##### 2. Logging time at the bench

- Each person logs his or her own time on the shop tablet, at change-over from one job or operation to the next.

- Job number, op code, pieces finished in that entry, start, stop. The tablet works out hours and takes out the 11:30-12:00 meal if an entry runs across it. It stamps the date and time the entry was saved.

- Pieces: whole pieces finished. If a piece carries over to the next entry, enter 0 and pick it up when it is done.

- Rest breaks stay inside whatever you are working on. Do not log them.

- Armchairs (WC) and stools (ST) go on one line, code ALL. Everything else by operation.

- Time that belongs to no job goes to a G code with the job number left blank.

- If the tablet is down use the paper ticket. Paper tickets are not keyed in afterwards, they are kept with the file.

##### 3. Codes

| Code  | Use for                                |
|-------|----------------------------------------|
| STRIP | Tear-down, staple pulling, frame check |
| FOAM  | Foam, wrap, webbing, padding           |
| PATT  | Making or correcting a pattern         |
| CUT   | Lay out and cut covers                 |
| SEW   | Machine sewing, welt, zippers          |
| COVER | Fit, stretch, fasten covers            |
| ASSY  | Re-assembly, hardware, final check     |
| SITE  | Take out and set at the department     |
| ALL   | Whole piece, start to finish (WC, ST)  |
| G10   | Meetings, training                     |
| G20   | Clean-up, shop and machine upkeep      |
| G30   | Pick-up, delivery, stock               |
| G40   | Waiting, other                         |

##### 4. Job types

EX exam table top. RC treatment recliner. GS guest sleeper chair. BN built-in bench (a piece is one 6-ft section). WC waiting room armchair. ST stool. MS one-off. RW callback on earlier work; opened as its own ticket with the first job in the Ref job column.

##### 5. The job time record

Kept by the lead. One line per job: job number, cost center, type, pieces, labor hours by operation, total, hours per piece, who worked on it, status, remarks. Jobs still open at the cut-off are listed with hours to date. Total labor hours are the hours of everybody who worked on the job, added together.

The record is checked to the time clock export each period. The time clock is the pay record and belongs to Payroll.

##### 6. Time per piece sheet

Shows what one piece should take, in labor hours, from actual jobs. Used for quotes and for the schedule. Reviewed when the lead or the manager asks for it.

## bench\_log\_2026-03-02\_to\_05-29.csv

[Open the file](inputs/bench_log_2026-03-02_to_05-29.csv) · CSV table, 154 KB

| entry\_id | entered\_at | work\_date | emp\_id | employee | job\_no | op\_code | pieces | start | stop | hours | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 41208 | 2026-03-02 07:20:17 | 2026-03-02 | 28940 | Malia Schmidt |   | G10 |   | 07:00 | 07:20 | 0.33 | Mon huddle |
| 41209 | 2026-03-02 07:20:28 | 2026-03-02 | 40713 | Nathan Kim |   | G10 |   | 07:00 | 07:20 | 0.33 | Mon huddle |
| 41210 | 2026-03-02 07:24:02 | 2026-03-02 | 31882 | Chidi Harper |   | G10 |   | 07:00 | 07:20 | 0.33 | Mon huddle |
| 41211 | 2026-03-02 07:24:38 | 2026-03-02 | 33056 | Carolyn Myers |   | G10 |   | 07:00 | 07:20 | 0.33 | Mon huddle |
| 41212 | 2026-03-02 08:21:45 | 2026-03-02 | 33056 | Carolyn Myers |   | G40 |   | 07:20 | 08:20 | 1.00 | waiting on covers |
| 41213 | 2026-03-02 08:36:54 | 2026-03-02 | 31882 | Chidi Harper |   | G20 |   | 07:20 | 08:33 | 1.22 |   |
| 41214 | 2026-03-02 09:33:13 | 2026-03-02 | 28940 | Malia Schmidt | U26-121 | CUT | 7 | 07:20 | 09:29 | 2.15 |   |
| 41215 | 2026-03-02 09:40:37 | 2026-03-02 | 33056 | Carolyn Myers |   | G30 |   | 08:20 | 09:37 | 1.28 |   |
| 41216 | 2026-03-02 11:30:33 | 2026-03-02 | 31882 | Chidi Harper | U26-119 | COVER | 2 | 08:34 | 11:30 | 2.93 |   |
| 41217 | 2026-03-02 11:32:27 | 2026-03-02 | 33056 | Carolyn Myers |   | G40 |   | 09:37 | 11:30 | 1.88 | waiting on covers |
| 41218 | 2026-03-02 11:32:35 | 2026-03-02 | 40713 | Nathan Kim | U26-122 | ALL | 1 | 07:20 | 11:30 | 4.17 |   |
| 41219 | 2026-03-02 11:34:37 | 2026-03-02 | 28940 | Malia Schmidt | U26-121 | SEW | 3 | 09:31 | 11:30 | 1.98 |   |
| 41220 | 2026-03-02 12:34:01 | 2026-03-02 | 40713 | Nathan Kim | U26-122 | ALL | 0 | 12:01 | 12:30 | 0.48 |   |
| 41221 | 2026-03-02 13:20:31 | 2026-03-02 | 40713 | Nathan Kim |   | G30 |   | 12:32 | 13:19 | 0.78 |   |
| 41222 | 2026-03-02 14:02:46 | 2026-03-02 | 28940 | Malia Schmidt | U26-121 | SEW | 3 | 12:00 | 14:00 | 2.00 |   |
| 41223 | 2026-03-02 14:41:06 | 2026-03-02 | 28940 | Malia Schmidt |   | G40 |   | 14:00 | 14:39 | 0.65 |   |
| 41224 | 2026-03-02 15:03:35 | 2026-03-02 | 28940 | Malia Schmidt | U26-121 | SEW | 1 | 14:40 | 14:59 | 0.32 |   |
| 41225 | 2026-03-02 15:14:46 | 2026-03-02 | 28940 | Malia Schmidt | U26-120 | CUT | 0 | 15:01 | 15:12 | 0.18 |   |
| 41226 | 2026-03-02 15:18:06 | 2026-03-02 | 33056 | Carolyn Myers |   | G40 |   | 12:03 | 15:14 | 3.18 | waiting on covers |
| 41227 | 2026-03-02 15:18:09 | 2026-03-02 | 31882 | Chidi Harper | U26-119 | COVER | 2 | 12:01 | 15:17 | 3.27 |   |
| 41228 | 2026-03-02 15:21:37 | 2026-03-02 | 40713 | Nathan Kim | U26-122 | ALL | 1 | 13:20 | 15:18 | 1.97 |   |
| 41229 | 2026-03-02 15:29:25 | 2026-03-02 | 28940 | Malia Schmidt |   | G20 |   | 15:14 | 15:28 | 0.23 |   |
| 41230 | 2026-03-02 15:30:06 | 2026-03-02 | 31882 | Chidi Harper |   | G20 |   | 15:17 | 15:28 | 0.18 |   |
| 41231 | 2026-03-02 15:30:35 | 2026-03-02 | 33056 | Carolyn Myers |   | G20 |   | 15:14 | 15:30 | 0.27 |   |
| 41232 | 2026-03-02 15:33:08 | 2026-03-02 | 40713 | Nathan Kim |   | G20 |   | 15:19 | 15:30 | 0.18 |   |
| 41233 | 2026-03-03 08:54:46 | 2026-03-03 | 31882 | Chidi Harper | U26-119 | COVER | 2 | 07:00 | 08:51 | 1.85 |   |
| 41234 | 2026-03-03 09:19:34 | 2026-03-03 | 28940 | Malia Schmidt | U26-120 | CUT | 6 | 07:00 | 09:17 | 2.28 |   |
| 41235 | 2026-03-03 11:30:37 | 2026-03-03 | 31882 | Chidi Harper | U26-120 | STRIP | 4 | 08:52 | 11:30 | 2.63 |   |
| 41236 | 2026-03-03 11:30:41 | 2026-03-03 | 33056 | Carolyn Myers | U26-123 | ALL | 1 | 07:00 | 11:30 | 4.50 |   |
| 41237 | 2026-03-03 11:31:33 | 2026-03-03 | 28940 | Malia Schmidt | U26-120 | SEW | 1 | 09:19 | 11:30 | 2.18 |   |
| 41238 | 2026-03-03 11:31:55 | 2026-03-03 | 40713 | Nathan Kim | U26-122 | ALL | 1 | 07:00 | 11:30 | 4.50 |   |
| 41239 | 2026-03-03 12:34:22 | 2026-03-03 | 33056 | Carolyn Myers | U26-123 | ALL | 1 | 12:01 | 12:30 | 0.48 |   |
| 41240 | 2026-03-03 12:46:22 | 2026-03-03 | 28940 | Malia Schmidt |   | G30 |   | 12:00 | 12:46 | 0.77 |   |
| 41241 | 2026-03-03 13:02:10 | 2026-03-03 | 33056 | Carolyn Myers |   | G30 |   | 12:30 | 12:58 | 0.47 |   |
| 41242 | 2026-03-03 13:21:15 | 2026-03-03 | 31882 | Chidi Harper |   | G30 |   | 12:03 | 13:19 | 1.27 |   |
| 41243 | 2026-03-03 13:30:43 | 2026-03-03 | 33056 | Carolyn Myers |   | G40 |   | 13:00 | 13:28 | 0.47 |   |
| 41244 | 2026-03-03 14:00:59 | 2026-03-03 | 40713 | Nathan Kim | U26-122 | ALL | 1 | 12:03 | 14:00 | 1.95 |   |
| 41245 | 2026-03-03 14:34:36 | 2026-03-03 | 31882 | Chidi Harper | U26-120 | STRIP | 2 | 13:21 | 14:33 | 1.20 |   |
| 41246 | 2026-03-03 14:39:48 | 2026-03-03 | 40713 | Nathan Kim |   | G30 |   | 14:00 | 14:39 | 0.65 |   |
| 41247 | 2026-03-03 15:14:52 | 2026-03-03 | 40713 | Nathan Kim | U26-122 | ALL | 0 | 14:40 | 15:12 | 0.53 |   |
| 41248 | 2026-03-03 15:16:13 | 2026-03-03 | 28940 | Malia Schmidt | U26-120 | SEW | 3 | 12:47 | 15:15 | 2.47 |   |
| 41249 | 2026-03-03 15:19:30 | 2026-03-03 | 31882 | Chidi Harper | U26-120 | FOAM | 1 | 14:35 | 15:16 | 0.68 |   |
| 41250 | 2026-03-03 15:22:49 | 2026-03-03 | 33056 | Carolyn Myers | U26-123 | ALL | 0 | 13:30 | 15:18 | 1.80 |   |
| 41251 | 2026-03-03 15:29:15 | 2026-03-03 | 40713 | Nathan Kim |   | G20 |   | 15:12 | 15:28 | 0.27 |   |
| 41252 | 2026-03-03 15:32:56 | 2026-03-03 | 28940 | Malia Schmidt |   | G20 |   | 15:16 | 15:30 | 0.23 |   |
| 41253 | 2026-03-03 15:33:24 | 2026-03-03 | 31882 | Chidi Harper |   | G20 |   | 15:17 | 15:30 | 0.22 |   |
| 41254 | 2026-03-03 15:33:47 | 2026-03-03 | 33056 | Carolyn Myers |   | G20 |   | 15:19 | 15:29 | 0.17 |   |
| 41255 | 2026-03-04 07:35:56 | 2026-03-04 | 28940 | Malia Schmidt |   | G20 |   | 07:00 | 07:34 | 0.57 |   |
| 41256 | 2026-03-04 10:43:08 | 2026-03-04 | 28940 | Malia Schmidt | U26-125 | CUT | 4 | 09:33 | 10:42 | 1.15 |   |
| 41257 | 2026-03-04 11:20:46 | 2026-03-04 | 31882 | Chidi Harper | U26-120 | FOAM | 5 | 07:00 | 11:20 | 4.33 | glued up &amp; left to set, worked 126 while it cured |
| 41258 | 2026-03-04 11:30:33 | 2026-03-04 | 33056 | Carolyn Myers | U26-123 | ALL | 2 | 07:00 | 11:30 | 4.50 |   |
| 41259 | 2026-03-04 11:33:04 | 2026-03-04 | 28940 | Malia Schmidt | U26-125 | SEW | 1 | 10:43 | 11:30 | 0.78 |   |
| 41260 | 2026-03-04 11:34:05 | 2026-03-04 | 40713 | Nathan Kim | U26-122 | ALL | 1 | 07:00 | 11:30 | 4.50 |   |
| 41261 | 2026-03-04 11:34:13 | 2026-03-04 | 31882 | Chidi Harper | U26-126 | ALL | 1 | 09:21 | 11:30 | 2.15 |   |
| 41262 | 2026-03-04 12:31:45 | 2026-03-04 | 40713 | Nathan Kim | U26-122 | ALL | 0 | 12:01 | 12:30 | 0.48 |   |
| 41263 | 2026-03-04 13:26:14 | 2026-03-04 | 40713 | Nathan Kim |   | G40 |   | 12:30 | 13:25 | 0.92 |   |
| 41264 | 2026-03-04 13:49:21 | 2026-03-04 | 28940 | Malia Schmidt | U26-125 | SEW | 3 | 12:02 | 13:45 | 1.72 |   |
| 41265 | 2026-03-04 14:04:05 | 2026-03-04 | 31882 | Chidi Harper | U26-126 | ALL | 1 | 12:02 | 14:00 | 1.97 |   |
| 41266 | 2026-03-04 14:04:20 | 2026-03-04 | 33056 | Carolyn Myers | U26-123 | ALL | 1 | 12:03 | 14:00 | 1.95 |   |

… (1,727 more rows in the original file)

## crew\_calendar\_summer\_2026.xlsx

[Open the file](inputs/crew_calendar_summer_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Jun 29 - Aug 28**

| Upholstery crew calendar, summer 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hours in the shop.  V = vacation (approved)   H = holiday   Updated 6/5/26 KH |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 2026-06-29 | 2026-06-30 | 2026-07-01 | 2026-07-02 | 2026-07-03 | 2026-07-06 | 2026-07-07 | 2026-07-08 | 2026-07-09 | 2026-07-10 | 2026-07-13 | 2026-07-14 | 2026-07-15 | 2026-07-16 | 2026-07-17 |
| Name | Mon | Tue | Wed | Thu | Fri | Mon | Tue | Wed | Thu | Fri | Mon | Tue | Wed | Thu | Fri |
| Gloria Dominguez | 4 | 4 | 4 | 4 | H | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Vincent Fernandez | 8 | 8 | 8 | 8 | H | 8 | 8 | 8 | 8 | 8 | V | V | V | V | V |
| Chidi Harper | 8 | 8 | 8 | 8 | H | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| Carolyn Myers | 8 | 8 | 8 | 8 | H | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| Malia Schmidt | 8 | 8 | 8 | 8 | H | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| Nathan Kim | 8 | 8 | 8 | 8 | H | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |

… (more columns in the original file)

**Sheet: Who does what**

| Name | Title | Work |
|---|---|---|
| Gloria Dominguez | Lead Upholsterer (from 6/1) | Half days on the bench, rest is lead work. Can cover any station incl. the sewing machines. |
| Vincent Fernandez | Upholsterer II | Exam tables, guest chairs, armchairs. Tear-down and covering. |
| Chidi Harper | Upholsterer II | Recliners, benches, exam tables. Tear-down, covering, installs. |
| Carolyn Myers | Upholsterer II | Benches, exam tables, guest chairs. Tear-down, covering, installs. Hand sewing only. |
| Malia Schmidt | Industrial Sewer | All cutting and machine sewing. |
| Nathan Kim | Upholstery Trainee (hired 2/2026) | Armchairs, stools, tear-down and re-assembly, helps on installs. Not on machines yet. |

## dialysis\_recliners\_AEvans.eml

[Open the file](inputs/dialysis_recliners_AEvans.eml) · email, 1 KB

```
From: Astrid Evans <aevans@presidiocoasthealth.org>
To: Katherine Harvey <kharvey@presidiocoasthealth.org>
Date: Wed, 03 Jun 2026 16:12:08 -0700
Subject: Recliners for the summer - dates

Hi Katherine,

Thanks for getting on this. Here is where we are.

- 64 Tidewell 500s in all: 40 at Chula Vista, 24 at Linda Vista. Same chair as the 18 your crew did for us this spring.
- All of them need new vinyl and new seat cores. The seats have gone flat and patients are on them four hours at a stretch.
- I can spare up to 12 chairs at a time between the two units, first ones from Monday July 6. Your driver can swap them on any weekday.
- I would like the last one back on the floor by Friday, August 14. We have a full patient schedule from the 17th and no slack in chairs after that.

Purchasing says the vinyl (Harbor Blue 5561, all one dye lot) lands at Kearny Mesa on Monday June 29. The 64 seat cores are already there, on the mezzanine.

If August 14 is not realistic I would much rather hear it now, with a date I can count on or a number of chairs I can count on. I have to book rental chairs six weeks ahead.

Are you still charging us by the hour? If so I need the hours for the budget line too.

Thank you!
Astrid

Astrid Evans
Director, Dialysis Services
Presidio Coast Health
```

## job\_register\_FY26.xlsx

[Open the file](inputs/job_register_FY26.xlsx) · Excel workbook, 13 KB

**Sheet: Jobs**

| Furniture &amp; Upholstery Shop - Job Register FY26 (U26-118 on) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Presidio Coast Health / Facility Shops, Kearny Mesa.   Status as of 5/29/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Job no. | Opened | Cost ctr | Site | Department | Type | Description | Qty | Assigned | Status | Qty done | Closed | Ref job | Remarks |
| U26-118 | 2026-02-19 | 41330 | Linda Vista Hospital | Surgical Waiting | GS | Guest sleeper chairs, recover | 4 | Vincent Fernandez | CLOSED | 4 | 2026-03-05 |   | Carried in - tear-down thru sewing finished before 3/2 |
| U26-119 | 2026-02-23 | 63160 | Encinitas Clinic | Dermatology | EX | Exam table tops, recover | 6 | Chidi Harper | CLOSED | 6 | 2026-03-03 |   | Carried in - tear-down thru sewing finished before 3/2 |
| U26-120 | 2026-03-02 | 52225 | Chula Vista Pavilion | Orthopedics &amp; Rehab | BN | Built-in waiting bench, 6-ft sections | 6 | Chidi Harper / N. Kim | CLOSED | 6 | 2026-03-24 |   |   |
| U26-121 | 2026-03-02 | 52225 | Chula Vista Pavilion | Orthopedics &amp; Rehab | EX | Exam table tops, recover | 7 | Vincent Fernandez | CLOSED | 7 | 2026-03-05 |   |   |
| U26-122 | 2026-03-02 | 41330 | Linda Vista Hospital | Surgical Waiting | WC | Waiting room armchairs, recover seat &amp; back | 14 | Nathan Kim | CLOSED | 14 | 2026-03-10 |   | Swap chairs in two lots |
| U26-123 | 2026-03-03 | 41330 | Linda Vista Hospital | Surgical Waiting | WC | Waiting room armchairs, recover seat &amp; back | 16 | Carolyn Myers | CLOSED | 16 | 2026-03-10 |   |   |
| U26-124 | 2026-03-03 | 41120 | Linda Vista Hospital | Emergency Dept | WC | Waiting room armchairs, recover seat &amp; back | 24 | Vincent Fernandez | CLOSED | 24 | 2026-03-13 |   | Pick up from dock B |
| U26-125 | 2026-03-04 | 52225 | Chula Vista Pavilion | Orthopedics &amp; Rehab | EX | Exam table tops, recover | 4 | Carolyn Myers | CLOSED | 4 | 2026-03-12 |   |   |
| U26-126 | 2026-03-04 | 70100 | System Offices, Kearny Mesa | Administration | WC | Waiting room armchairs, recover seat &amp; back | 12 | Chidi Harper | CLOSED | 12 | 2026-03-09 |   |   |
| U26-127 | 2026-03-05 | 71400 | Linda Vista Hospital | Spiritual Care | MS | Chapel kneeler pads (6) - new covers, re-used foam | 1 | Carolyn Myers | CLOSED | 1 | 2026-03-17 |   |   |
| U26-128 | 2026-03-05 | 52225 | Chula Vista Pavilion | Orthopedics &amp; Rehab | ST | Physician stools, round top | 18 | Carolyn Myers | CLOSED | 18 | 2026-03-18 |   |   |
| U26-129 | 2026-03-09 | 41120 | Linda Vista Hospital | Emergency Dept | GS | Guest sleeper chairs, recover | 5 | Vincent Fernandez | CLOSED | 5 | 2026-03-23 |   |   |
| U26-130 | 2026-03-09 | 41508 | Linda Vista Hospital | Dialysis | RC | Tidewell 500 treatment recliners, recover | 4 | Chidi Harper | CLOSED | 4 | 2026-03-13 |   | First of this model. Patterns to be kept, hang on rack 3 |
| U26-131 | 2026-03-09 | 41210 | Linda Vista Hospital | Outpatient Imaging | WC | Waiting room armchairs, recover seat &amp; back | 16 | Nathan Kim | CLOSED | 16 | 2026-03-17 |   |   |
| U26-132 | 2026-03-10 | 52225 | Chula Vista Pavilion | Orthopedics &amp; Rehab | BN | Built-in waiting bench, 6-ft sections | 5 | Carolyn Myers / N. Kim | CLOSED | 5 | 2026-03-25 |   |   |
| U26-133 | 2026-03-11 | 41120 | Linda Vista Hospital | Emergency Dept | GS | Guest sleeper chairs, recover | 4 | Carolyn Myers | CLOSED | 4 | 2026-04-01 |   |   |
| U26-134 | 2026-03-12 | 63160 | Encinitas Clinic | Dermatology | EX | Exam table tops, recover | 5 | Chidi Harper | CLOSED | 5 | 2026-03-17 |   |   |
| U26-135 | 2026-03-12 | 41415 | Linda Vista Hospital | Women &amp; Infants | MS | Privacy screen panels, hem &amp; re-grommet (14) | 1 | Malia Schmidt | CLOSED | 1 | 2026-03-23 |   |   |
| U26-136 | 2026-03-16 | 41120 | Linda Vista Hospital | Emergency Dept | EX | Exam table tops, recover | 8 | Vincent Fernandez | CLOSED | 8 | 2026-03-20 |   |   |
| U26-137 | 2026-03-16 | 52110 | Chula Vista Pavilion | Primary Care | ST | Physician stools, round top | 12 | Nathan Kim | CLOSED | 12 | 2026-03-18 |   |   |
| U26-138 | 2026-03-17 | 63105 | Encinitas Clinic | Primary Care | WC | Waiting room armchairs, recover seat &amp; back | 18 | Vincent Fernandez | CLOSED | 18 | 2026-04-01 |   |   |
| U26-139 | 2026-03-18 | 52225 | Chula Vista Pavilion | Orthopedics &amp; Rehab | MS | Wheelchair arm pads, bulk re-wrap (30) | 1 | Nathan Kim | CLOSED | 1 | 2026-03-20 |   |   |
| U26-140 | 2026-03-19 | 41330 | Linda Vista Hospital | Surgical Waiting | WC | Waiting room armchairs, recover seat &amp; back | 14 | Carolyn Myers | CLOSED | 14 | 2026-03-25 |   | Return by freight elevator only |
| U26-141 | 2026-03-20 | 63160 | Encinitas Clinic | Dermatology | WC | Waiting room armchairs, recover seat &amp; back | 20 | Nathan Kim | CLOSED | 20 | 2026-04-03 |   |   |
| U26-142 | 2026-03-23 | 52110 | Chula Vista Pavilion | Primary Care | EX | Exam table tops, recover | 5 | Carolyn Myers | CLOSED | 5 | 2026-03-27 |   | Seafoam 2146 vinyl |
| U26-143 | 2026-03-23 | 52225 | Chula Vista Pavilion | Orthopedics &amp; Rehab | EX | Exam table tops, recover | 8 | Chidi Harper | CLOSED | 8 | 2026-03-27 |   | Seafoam 2146 vinyl |
| U26-144 | 2026-03-24 | 63105 | Encinitas Clinic | Primary Care | EX | Exam table tops, recover | 4 | Carolyn Myers | CLOSED | 4 | 2026-03-30 |   | Seafoam 2146 vinyl |
| U26-145 | 2026-03-24 | 41120 | Linda Vista Hospital | Emergency Dept | MS | Cubicle curtain repairs, lot | 1 | Malia Schmidt | CLOSED | 1 | 2026-03-30 |   |   |
| U26-146 | 2026-03-24 | 41330 | Linda Vista Hospital | Surgical Waiting | WC | Waiting room armchairs, recover seat &amp; back | 15 | Chidi Harper | CLOSED | 15 | 2026-04-07 |   |   |
| U26-147 | 2026-03-25 | 41330 | Linda Vista Hospital | Surgical Waiting | BN | Built-in waiting bench, 6-ft sections | 6 | Chidi Harper / N. Kim | CLOSED | 6 | 2026-04-01 |   |   |
| U26-148 | 2026-03-30 | 52610 | Chula Vista Pavilion | Main Lobby | MS | Lobby settee, tufted back, 1 ea - retie 4 springs | 1 | Carolyn Myers | CLOSED | 1 | 2026-04-03 |   |   |
| U26-149 | 2026-03-30 | 52110 | Chula Vista Pavilion | Primary Care | ST | Physician stools, round top | 24 | Nathan Kim | CLOSED | 24 | 2026-04-07 |   |   |
| U26-150 | 2026-04-01 | 52110 | Chula Vista Pavilion | Primary Care | EX | Exam table tops, recover | 8 | Vincent Fernandez | CLOSED | 8 | 2026-04-07 |   |   |
| U26-151 | 2026-04-02 | 41415 | Linda Vista Hospital | Women &amp; Infants | GS | Guest sleeper chairs, recover | 4 | Chidi Harper | CLOSED | 4 | 2026-04-10 |   |   |
| U26-152 | 2026-04-03 | 41330 | Linda Vista Hospital | Surgical Waiting | MS | Patient lift slings - replace edge binding (12) | 1 | Malia Schmidt | CLOSED | 1 | 2026-04-13 |   |   |
| U26-153 | 2026-04-06 | 41120 | Linda Vista Hospital | Emergency Dept | GS | Guest sleeper chairs, recover | 6 | Vincent Fernandez | CLOSED | 6 | 2026-04-13 |   |   |
| U26-154 | 2026-04-07 | 41120 | Linda Vista Hospital | Emergency Dept | BN | Built-in waiting bench, 6-ft sections | 4 | Carolyn Myers / N. Kim | CLOSED | 4 | 2026-04-15 |   |   |
| U26-155 | 2026-04-07 | 41210 | Linda Vista Hospital | Outpatient Imaging | WC | Waiting room armchairs, recover seat &amp; back | 12 | Nathan Kim | CLOSED | 12 | 2026-04-15 |   |   |
| U26-156 | 2026-04-08 | 63105 | Encinitas Clinic | Primary Care | WC | Waiting room armchairs, recover seat &amp; back | 22 | Vincent Fernandez | CLOSED | 22 | 2026-04-20 |   |   |
| U26-157 | 2026-04-09 | 41210 | Linda Vista Hospital | Outpatient Imaging | ST | Physician stools, round top | 10 | Carolyn Myers | CLOSED | 10 | 2026-04-16 |   |   |
| U26-158 | 2026-04-09 | 41210 | Linda Vista Hospital | Outpatient Imaging | WC | Waiting room armchairs, recover seat &amp; back | 16 | Chidi Harper | CLOSED | 16 | 2026-04-15 |   |   |
| U26-159 | 2026-04-10 | 52140 | Chula Vista Pavilion | Pediatrics | WC | Waiting room armchairs, recover seat &amp; back | 12 | Carolyn Myers | CLOSED | 12 | 2026-04-22 |   |   |
| U26-160 | 2026-04-13 | 52140 | Chula Vista Pavilion | Pediatrics | EX | Exam table tops, recover | 6 | Carolyn Myers | CLOSED | 6 | 2026-04-23 |   |   |
| U26-161 | 2026-04-13 | 52508 | Chula Vista Pavilion | Dialysis | RC | Tidewell 500 treatment recliners, recover | 6 | Chidi Harper | CLOSED | 6 | 2026-04-22 |   |   |
| U26-162 | 2026-04-14 | 71400 | Linda Vista Hospital | Spiritual Care | MS | Piano bench + 2 chaplain chairs | 1 | Carolyn Myers | CLOSED | 1 | 2026-05-08 |   |   |
| U26-163 | 2026-04-15 | 41120 | Linda Vista Hospital | Emergency Dept | EX | Exam table tops, recover | 3 | Chidi Harper | CLOSED | 3 | 2026-04-23 |   |   |
| U26-164 | 2026-04-16 | 41330 | Linda Vista Hospital | Surgical Waiting | BN | Built-in waiting bench, 6-ft sections | 6 | Chidi Harper / N. Kim | CLOSED | 6 | 2026-04-28 |   |   |
| U26-165 | 2026-04-16 | 63105 | Encinitas Clinic | Primary Care | WC | Waiting room armchairs, recover seat &amp; back | 18 | Nathan Kim | CLOSED | 18 | 2026-04-23 |   |   |
| U26-166 | 2026-04-17 | 41508 | Linda Vista Hospital | Dialysis | MS | Infusion pole bags (40) | 1 | Malia Schmidt | CLOSED | 1 | 2026-04-24 |   |   |
| U26-167 | 2026-04-20 | 52110 | Chula Vista Pavilion | Primary Care | EX | Exam table tops, recover | 6 | Vincent Fernandez | CLOSED | 6 | 2026-04-23 |   |   |
| U26-168 | 2026-04-20 | 41330 | Linda Vista Hospital | Surgical Waiting | GS | Guest sleeper chairs, recover | 4 | Carolyn Myers | CLOSED | 4 | 2026-05-04 |   |   |
| U26-169 | 2026-04-21 | 41120 | Linda Vista Hospital | Emergency Dept | ST | Physician stools, round top | 16 | Carolyn Myers | CLOSED | 16 | 2026-05-11 |   |   |
| U26-170 | 2026-04-22 | 63105 | Encinitas Clinic | Primary Care | WC | Waiting room armchairs, recover seat &amp; back | 16 | Vincent Fernandez | CLOSED | 16 | 2026-04-30 |   |   |
| U26-171 | 2026-04-23 | 52140 | Chula Vista Pavilion | Pediatrics | WC | Waiting room armchairs, recover seat &amp; back | 18 | Carolyn Myers | CLOSED | 18 | 2026-05-18 |   | 2 spare chairs kept on site |
| U26-172 | 2026-04-24 | 52225 | Chula Vista Pavilion | Orthopedics &amp; Rehab | WC | Waiting room armchairs, recover seat &amp; back | 16 | Chidi Harper | CLOSED | 16 | 2026-05-05 |   | Gray 8810 vinyl |
| U26-173 | 2026-04-27 | 41210 | Linda Vista Hospital | Outpatient Imaging | EX | Exam table tops, recover | 5 | Carolyn Myers | CLOSED | 5 | 2026-04-29 |   |   |
| U26-174 | 2026-04-27 | 41120 | Linda Vista Hospital | Emergency Dept | MS | Ambulance bench pads, 3 units - cushions only | 1 | Nathan Kim | CLOSED | 1 | 2026-04-29 |   |   |

… (32 more rows in the original file)

**Sheet: Cost centers**

| Cost ctr | Site | Department |
|---|---|---|
| 41120 | Linda Vista Hospital | Emergency Dept |
| 41210 | Linda Vista Hospital | Outpatient Imaging |
| 41330 | Linda Vista Hospital | Surgical Waiting |
| 41415 | Linda Vista Hospital | Women &amp; Infants |
| 41508 | Linda Vista Hospital | Dialysis |
| 52110 | Chula Vista Pavilion | Primary Care |
| 52140 | Chula Vista Pavilion | Pediatrics |
| 52225 | Chula Vista Pavilion | Orthopedics &amp; Rehab |
| 52508 | Chula Vista Pavilion | Dialysis |
| 52610 | Chula Vista Pavilion | Main Lobby |
| 63105 | Encinitas Clinic | Primary Care |
| 63160 | Encinitas Clinic | Dermatology |
| 70100 | System Offices, Kearny Mesa | Administration |
| 71400 | Linda Vista Hospital | Spiritual Care |

## paper\_tickets\_2026-04-20\_21.pdf

[Open the file](inputs/paper_tickets_2026-04-20_21.pdf) · PDF, 1.1 MB

4 drawn or scanned pages (1,078 KB).

## payroll\_clock\_export\_BRogers.eml

[Open the file](inputs/payroll_clock_export_BRogers.eml) · email, 1 KB

```
From: Barbara Rogers <brogers@presidiocoasthealth.org>
To: Katherine Harvey <kharvey@presidiocoasthealth.org>
Date: Thu, 04 Jun 2026 09:37:51 -0700
Subject: Clock export for 7420, Mar 2 - May 29

Katherine,

Export for the upholstery crew is in your shared folder (timeclock_PP2026-05_to_11.csv). Five people, every workday from 3/2 to 5/29. Memorial Day is in there as holiday pay. Nobody has put in for a correction on any of those periods.

What I need back for the year-end recharge is the job time record: job number, cost center, type, hours. We close June 30, so by the 19th please. I charge departments $84.50 an hour off whatever hours are on it.

Last time the shop's hours did not agree with the clock and there was nothing to say why, so I spent two days on the phone. If there is a difference this time, please show me what it is made of.

The tablet was out for repair April 20 and 21. IT had it back on the bench the morning of the 22nd. I scanned the paper tickets that were in the tray, all eight of them.

Barbara Rogers
Payroll & Cost Accounting
```

## stock\_issues\_mar-may\_2026.csv

[Open the file](inputs/stock_issues_mar-may_2026.csv) · CSV table, 15 KB

| issue\_no | date | job\_no | item | description | qty | uom | issued\_to | note |
|---|---|---|---|---|---|---|---|---|
| 88311 | 03/02/2026 | SHOP | SND-0120 | Shop supply | 3 | EA | Chidi Harper |   |
| 88313 | 03/02/2026 | U26-120 | VNL-8834 | Healthcare vinyl 54in | 25.0 | YD | Malia Schmidt |   |
| 88315 | 03/02/2026 | U26-120 | FOM-3050 | Foam HR 3in sheet 24x72 | 6 | EA | Chidi Harper |   |
| 88319 | 03/02/2026 | U26-120 | ADH-0070 | Contact adhesive, gal | 1 | EA | Chidi Harper |   |
| 88321 | 03/02/2026 | U26-121 | VNL-5020 | Healthcare vinyl 54in | 14.5 | YD | Malia Schmidt |   |
| 88324 | 03/02/2026 | U26-121 | FOM-1042 | Foam topper 1in x 24 x 72 | 7 | EA | Vincent Fernandez |   |
| 88329 | 03/02/2026 | U26-122 | VNL-8810 | Healthcare vinyl 54in | 18.25 | YD | Nathan Kim |   |
| 88337 | 03/02/2026 | U26-122 | FOM-2025 | Seat foam HR 20x20x2.5 | 14 | EA | Nathan Kim |   |
| 88340 | 03/02/2026 | U26-122 | WEB-0035 | Elastic webbing 3in | 98 | FT | Nathan Kim |   |
| 88343 | 03/02/2026 | U26-122 | STP-7110 | Staples 71 ser 3/8, box | 2 | EA | Nathan Kim |   |
| 88346 | 03/02/2026 | U26-123 | VNL-2146 | Healthcare vinyl 54in | 20.75 | YD | Carolyn Myers |   |
| 88353 | 03/02/2026 | U26-123 | FOM-2025 | Seat foam HR 20x20x2.5 | 16 | EA | Carolyn Myers |   |
| 88356 | 03/02/2026 | U26-123 | WEB-0035 | Elastic webbing 3in | 112 | FT | Carolyn Myers |   |
| 88358 | 03/04/2026 | U26-125 | VNL-8810 | Healthcare vinyl 54in | 8.25 | YD | Malia Schmidt |   |
| 88362 | 03/04/2026 | U26-125 | FOM-1042 | Foam topper 1in x 24 x 72 | 4 | EA | Carolyn Myers |   |
| 88363 | 03/04/2026 | U26-126 | VNL-2146 | Healthcare vinyl 54in | 15.5 | YD | Chidi Harper |   |
| 88372 | 03/05/2026 | U26-127 | THR-0069 | Thread B69 bonded, cone | 1 | EA | Malia Schmidt |   |
| 88374 | 03/06/2026 | U26-124 | VNL-5020 | Healthcare vinyl 54in | 31.25 | YD | Vincent Fernandez |   |
| 88381 | 03/06/2026 | U26-124 | STP-7110 | Staples 71 ser 3/8, box | 2 | EA | Vincent Fernandez |   |
| 88383 | 03/06/2026 | U26-130 | VNL-8834 | Healthcare vinyl 54in | 20.75 | YD | Malia Schmidt |   |
| 88388 | 03/06/2026 | U26-130 | FOM-T5SC | Seat core, Tidewell 500 | 4 | EA | Chidi Harper |   |
| 88389 | 03/06/2026 | U26-130 | STP-7110 | Staples 71 ser 3/8, box | 2 | EA | Chidi Harper |   |
| 88391 | 03/06/2026 | U26-130 | THR-0069 | Thread B69 bonded, cone | 1 | EA | Malia Schmidt |   |
| 88398 | 03/10/2026 | U26-131 | VNL-8834 | Healthcare vinyl 54in | 20.75 | YD | Nathan Kim |   |
| 88401 | 03/10/2026 | U26-131 | STP-7110 | Staples 71 ser 3/8, box | 2 | EA | Nathan Kim |   |
| 88402 | 03/12/2026 | U26-132 | VNL-8834 | Healthcare vinyl 54in | 20.75 | YD | Malia Schmidt |   |
| 88409 | 03/12/2026 | U26-132 | FOM-3050 | Foam HR 3in sheet 24x72 | 5 | EA | Carolyn Myers |   |
| 88411 | 03/12/2026 | U26-132 | ADH-0070 | Contact adhesive, gal | 1 | EA | Carolyn Myers |   |
| 88417 | 03/12/2026 | U26-132 | STP-7110 | Staples 71 ser 3/8, box | 2 | EA | Carolyn Myers |   |
| 88425 | 03/12/2026 | U26-133 | VNL-8834 | Healthcare vinyl 54in | 18.75 | YD | Malia Schmidt |   |
| 88433 | 03/12/2026 | U26-133 | FOM-2210 | Dacron wrap 27in | 12 | YD | Carolyn Myers |   |
| 88439 | 03/12/2026 | U26-133 | STP-7110 | Staples 71 ser 3/8, box | 2 | EA | Carolyn Myers |   |
| 88445 | 03/12/2026 | U26-134 | VNL-8834 | Healthcare vinyl 54in | 10.5 | YD | Malia Schmidt |   |
| 88446 | 03/12/2026 | U26-134 | FOM-1042 | Foam topper 1in x 24 x 72 | 5 | EA | Chidi Harper |   |
| 88449 | 03/12/2026 | U26-134 | THR-0069 | Thread B69 bonded, cone | 1 | EA | Malia Schmidt |   |
| 88454 | 03/13/2026 | SHOP | ADH-0012 | Shop supply | 4 | EA | Nathan Kim |   |
| 88457 | 03/13/2026 | U26-129 | VNL-8810 | Healthcare vinyl 54in | 23.5 | YD | Malia Schmidt |   |
| 88466 | 03/13/2026 | U26-129 | FOM-2210 | Dacron wrap 27in | 15 | YD | Vincent Fernandez |   |
| 88471 | 03/13/2026 | U26-136 | VNL-8834 | Healthcare vinyl 54in | 16.75 | YD | Malia Schmidt |   |
| 88480 | 03/13/2026 | U26-136 | FOM-1042 | Foam topper 1in x 24 x 72 | 8 | EA | Vincent Fernandez |   |
| 88489 | 03/16/2026 | U26-137 | VNL-2146 | Healthcare vinyl 54in | 4.25 | YD | Nathan Kim |   |
| 88493 | 03/16/2026 | U26-137 | FOM-0514 | Foam disc 14in x 2 | 12 | EA | Nathan Kim |   |
| 88498 | 03/17/2026 | U26-128 | VNL-8834 | Healthcare vinyl 54in | 6.5 | YD | Carolyn Myers |   |
| 88500 | 03/17/2026 | U26-128 | FOM-0514 | Foam disc 14in x 2 | 18 | EA | Carolyn Myers |   |
| 88509 | 03/17/2026 | U26-128 | STP-7110 | Staples 71 ser 3/8, box | 1 | EA | Carolyn Myers |   |
| 88513 | 03/17/2026 | U26-139 | STP-7110 | Staples 71 ser 3/8, box | 2 | EA | Nathan Kim |   |
| 88518 | 03/19/2026 | U26-135 | THR-0069 | Thread B69 bonded, cone | 1 | EA | Malia Schmidt |   |
| 88523 | 03/19/2026 | U26-140 | VNL-5020 | Healthcare vinyl 54in | 18.25 | YD | Carolyn Myers |   |
| 88532 | 03/19/2026 | U26-140 | STP-7110 | Staples 71 ser 3/8, box | 3 | EA | Carolyn Myers |   |
| 88535 | 03/19/2026 | U26-141 | VNL-8834 | Healthcare vinyl 54in | 26.0 | YD | Nathan Kim |   |
| 88539 | 03/19/2026 | U26-141 | FOM-2025 | Seat foam HR 20x20x2.5 | 5 | EA | Nathan Kim |   |
| 88545 | 03/19/2026 | U26-141 | WEB-0035 | Elastic webbing 3in | 35 | FT | Nathan Kim |   |
| 88553 | 03/19/2026 | U26-141 | STP-7110 | Staples 71 ser 3/8, box | 1 | EA | Nathan Kim |   |
| 88560 | 03/20/2026 | U26-140 | FOM-2025 | Seat foam HR 20x20x2.5 | 14 | EA | Carolyn Myers |   |
| 88563 | 03/23/2026 | U26-138 | VNL-2146 | Healthcare vinyl 54in | 23.5 | YD | Vincent Fernandez |   |
| 88566 | 03/23/2026 | U26-138 | FOM-2025 | Seat foam HR 20x20x2.5 | 18 | EA | Vincent Fernandez |   |
| 88567 | 03/23/2026 | U26-138 | WEB-0035 | Elastic webbing 3in | 126 | FT | Vincent Fernandez |   |
| 88573 | 03/23/2026 | U26-140 | FOM-2025 | Seat foam HR 20x20x2.5 | -14 | EA | Carolyn Myers | returned unopened, seats OK |
| 88575 | 03/23/2026 | U26-142 | VNL-2146 | Healthcare vinyl 54in | 10.5 | YD | Malia Schmidt |   |

… (134 more rows in the original file)

## time\_per\_piece\_rev4\_2019.xlsx

[Open the file](inputs/time_per_piece_rev4_2019.xlsx) · Excel workbook, 6 KB

**Sheet: Time per piece**

| FURNITURE &amp; UPHOLSTERY SHOP - TIME PER PIECE |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Labor hours per piece, all hands.  Rev 4, August 2019.  Post at cutting table. |   |   |   |   |   |   |   |   |   |   |   |   |
| Type | Piece | STRIP | FOAM | PATT | CUT | SEW | COVER | ASSY | SITE | ALL | Total | Notes |
| EX | Exam table top, recover | 0.4 | 0.3 |   | 0.25 | 0.45 | 1.1 |   |   |   | 2.5 |   |
| RC | Treatment recliner | 0.8 | 0.6 |   | 0.5 | 1.8 | 1.8 | 0.5 |   |   | 6 | Set on the Lumen 300, retired 2023 |
| GS | Guest sleeper chair | 0.8 | 0.5 |   | 0.5 | 1.4 | 1.8 | 0.5 |   |   | 5.5 |   |
| BN | Built-in bench, per 6-ft section | 0.6 | 0.5 |   | 0.4 | 1.1 | 1.4 |   | 1 |   | 5 | SITE = take out and set |
| WC | Waiting room armchair, seat &amp; back |   |   |   |   |   |   |   |   | 1.5 | 1.5 | One line per chair, pull-over covers |
| ST | Stool top, round |   |   |   |   |   |   |   |   | 0.4 | 0.4 |   |
| MS (one-offs) and RW (callbacks) carry no standard. |   |   |   |   |   |   |   |   |   |   |   |   |

## timeclock\_PP2026-05\_to\_11.csv

[Open the file](inputs/timeclock_PP2026-05_to_11.csv) · CSV table, 32 KB

| work\_date | emp\_id | employee | dept | clock\_in | meal\_out | meal\_in | clock\_out | worked\_hrs | pto\_hrs | holiday\_hrs | pay\_code |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-03-02 | 20417 | Vincent Fernandez | 7420 Furniture &amp; Upholstery | 06:56 | 11:31 | 12:01 | 15:33 | 8.12 | 0.00 | 0.00 | REG |
| 2026-03-02 | 31882 | Chidi Harper | 7420 Furniture &amp; Upholstery | 06:56 | 11:30 | 12:01 | 15:30 | 8.05 | 0.00 | 0.00 | REG |
| 2026-03-02 | 33056 | Carolyn Myers | 7420 Furniture &amp; Upholstery | 06:58 | 11:31 | 12:00 | 15:31 | 8.07 | 0.00 | 0.00 | REG |
| 2026-03-02 | 28940 | Malia Schmidt | 7420 Furniture &amp; Upholstery | 06:55 | 11:31 | 12:00 | 15:30 | 8.10 | 0.00 | 0.00 | REG |
| 2026-03-02 | 40713 | Nathan Kim | 7420 Furniture &amp; Upholstery | 06:59 | 11:31 | 12:00 | 15:30 | 8.03 | 0.00 | 0.00 | REG |
| 2026-03-03 | 20417 | Vincent Fernandez | 7420 Furniture &amp; Upholstery | 06:58 | 11:31 | 12:00 | 15:31 | 8.07 | 0.00 | 0.00 | REG |
| 2026-03-03 | 31882 | Chidi Harper | 7420 Furniture &amp; Upholstery | 06:56 | 11:31 | 12:00 | 15:33 | 8.13 | 0.00 | 0.00 | REG |
| 2026-03-03 | 33056 | Carolyn Myers | 7420 Furniture &amp; Upholstery | 06:55 | 11:30 | 12:01 | 15:32 | 8.10 | 0.00 | 0.00 | REG |
| 2026-03-03 | 28940 | Malia Schmidt | 7420 Furniture &amp; Upholstery | 06:56 | 11:31 | 12:01 | 15:32 | 8.10 | 0.00 | 0.00 | REG |
| 2026-03-03 | 40713 | Nathan Kim | 7420 Furniture &amp; Upholstery | 07:00 | 11:31 | 12:00 | 15:30 | 8.02 | 0.00 | 0.00 | REG |
| 2026-03-04 | 20417 | Vincent Fernandez | 7420 Furniture &amp; Upholstery | 06:59 | 11:30 | 12:00 | 15:31 | 8.03 | 0.00 | 0.00 | REG |
| 2026-03-04 | 31882 | Chidi Harper | 7420 Furniture &amp; Upholstery | 07:01 | 11:31 | 12:00 | 15:33 | 8.05 | 0.00 | 0.00 | REG |
| 2026-03-04 | 33056 | Carolyn Myers | 7420 Furniture &amp; Upholstery | 06:57 | 11:31 | 12:01 | 15:33 | 8.10 | 0.00 | 0.00 | REG |
| 2026-03-04 | 28940 | Malia Schmidt | 7420 Furniture &amp; Upholstery | 06:58 | 11:30 | 12:01 | 15:33 | 8.07 | 0.00 | 0.00 | REG |
| 2026-03-04 | 40713 | Nathan Kim | 7420 Furniture &amp; Upholstery | 06:58 | 11:31 | 12:01 | 15:32 | 8.07 | 0.00 | 0.00 | REG |
| 2026-03-05 | 20417 | Vincent Fernandez | 7420 Furniture &amp; Upholstery | 06:57 | 11:30 | 12:00 | 15:33 | 8.10 | 0.00 | 0.00 | REG |
| 2026-03-05 | 31882 | Chidi Harper | 7420 Furniture &amp; Upholstery | 06:58 | 11:31 | 12:01 | 15:33 | 8.08 | 0.00 | 0.00 | REG |
| 2026-03-05 | 33056 | Carolyn Myers | 7420 Furniture &amp; Upholstery | 06:59 | 11:30 | 12:01 | 15:33 | 8.05 | 0.00 | 0.00 | REG |
| 2026-03-05 | 28940 | Malia Schmidt | 7420 Furniture &amp; Upholstery | 06:57 | 11:31 | 12:01 | 15:30 | 8.05 | 0.00 | 0.00 | REG |
| 2026-03-05 | 40713 | Nathan Kim | 7420 Furniture &amp; Upholstery | 06:56 | 11:31 | 12:01 | 15:33 | 8.12 | 0.00 | 0.00 | REG |
| 2026-03-06 | 20417 | Vincent Fernandez | 7420 Furniture &amp; Upholstery | 07:01 | 11:30 | 12:00 | 15:31 | 8.00 | 0.00 | 0.00 | REG |
| 2026-03-06 | 31882 | Chidi Harper | 7420 Furniture &amp; Upholstery | 06:59 | 11:30 | 12:00 | 15:33 | 8.07 | 0.00 | 0.00 | REG |
| 2026-03-06 | 33056 | Carolyn Myers | 7420 Furniture &amp; Upholstery | 07:01 | 11:31 | 12:01 | 15:30 | 7.98 | 0.00 | 0.00 | REG |
| 2026-03-06 | 28940 | Malia Schmidt | 7420 Furniture &amp; Upholstery | 06:58 | 11:31 | 12:01 | 15:32 | 8.07 | 0.00 | 0.00 | REG |
| 2026-03-06 | 40713 | Nathan Kim | 7420 Furniture &amp; Upholstery | 07:01 | 11:31 | 12:01 | 15:31 | 8.00 | 0.00 | 0.00 | REG |
| 2026-03-09 | 20417 | Vincent Fernandez | 7420 Furniture &amp; Upholstery | 06:58 | 11:31 | 12:00 | 15:33 | 8.10 | 0.00 | 0.00 | REG |
| 2026-03-09 | 31882 | Chidi Harper | 7420 Furniture &amp; Upholstery | 06:57 | 11:31 | 12:01 | 15:31 | 8.07 | 0.00 | 0.00 | REG |
| 2026-03-09 | 33056 | Carolyn Myers | 7420 Furniture &amp; Upholstery | 07:00 | 11:30 | 12:00 | 15:33 | 8.05 | 0.00 | 0.00 | REG |
| 2026-03-09 | 28940 | Malia Schmidt | 7420 Furniture &amp; Upholstery | 06:56 | 11:31 | 12:00 | 15:32 | 8.12 | 0.00 | 0.00 | REG |
| 2026-03-09 | 40713 | Nathan Kim | 7420 Furniture &amp; Upholstery | 07:01 | 11:31 | 12:01 | 15:32 | 8.02 | 0.00 | 0.00 | REG |
| 2026-03-10 | 20417 | Vincent Fernandez | 7420 Furniture &amp; Upholstery | 06:57 | 11:30 | 12:01 | 15:33 | 8.08 | 0.00 | 0.00 | REG |
| 2026-03-10 | 31882 | Chidi Harper | 7420 Furniture &amp; Upholstery | 07:00 | 11:30 | 12:00 | 15:31 | 8.02 | 0.00 | 0.00 | REG |
| 2026-03-10 | 33056 | Carolyn Myers | 7420 Furniture &amp; Upholstery | 06:59 | 11:30 | 12:01 | 15:32 | 8.03 | 0.00 | 0.00 | REG |
| 2026-03-10 | 28940 | Malia Schmidt | 7420 Furniture &amp; Upholstery | 07:00 | 11:30 | 12:01 | 15:31 | 8.00 | 0.00 | 0.00 | REG |
| 2026-03-10 | 40713 | Nathan Kim | 7420 Furniture &amp; Upholstery | 06:55 | 11:31 | 12:00 | 15:30 | 8.10 | 0.00 | 0.00 | REG |
| 2026-03-11 | 20417 | Vincent Fernandez | 7420 Furniture &amp; Upholstery | 06:55 | 11:30 | 12:00 | 15:31 | 8.10 | 0.00 | 0.00 | REG |
| 2026-03-11 | 31882 | Chidi Harper | 7420 Furniture &amp; Upholstery | 06:55 | 11:31 | 12:01 | 15:32 | 8.12 | 0.00 | 0.00 | REG |
| 2026-03-11 | 33056 | Carolyn Myers | 7420 Furniture &amp; Upholstery | 06:56 | 11:30 | 12:01 | 15:31 | 8.07 | 0.00 | 0.00 | REG |
| 2026-03-11 | 28940 | Malia Schmidt | 7420 Furniture &amp; Upholstery | 07:01 | 11:30 | 12:01 | 15:31 | 7.98 | 0.00 | 0.00 | REG |
| 2026-03-11 | 40713 | Nathan Kim | 7420 Furniture &amp; Upholstery | 07:00 | 11:31 | 12:01 | 15:30 | 8.00 | 0.00 | 0.00 | REG |
| 2026-03-12 | 20417 | Vincent Fernandez | 7420 Furniture &amp; Upholstery | 07:01 | 11:31 | 12:00 | 15:30 | 8.00 | 0.00 | 0.00 | REG |
| 2026-03-12 | 31882 | Chidi Harper | 7420 Furniture &amp; Upholstery | 06:55 | 11:31 | 12:00 | 15:31 | 8.12 | 0.00 | 0.00 | REG |
| 2026-03-12 | 33056 | Carolyn Myers | 7420 Furniture &amp; Upholstery | 06:55 | 11:30 | 12:00 | 15:32 | 8.12 | 0.00 | 0.00 | REG |
| 2026-03-12 | 28940 | Malia Schmidt | 7420 Furniture &amp; Upholstery | 06:55 | 11:31 | 12:00 | 15:31 | 8.12 | 0.00 | 0.00 | REG |
| 2026-03-12 | 40713 | Nathan Kim | 7420 Furniture &amp; Upholstery | 06:57 | 11:31 | 12:01 | 15:33 | 8.10 | 0.00 | 0.00 | REG |
| 2026-03-13 | 20417 | Vincent Fernandez | 7420 Furniture &amp; Upholstery | 06:59 | 11:31 | 12:01 | 15:32 | 8.05 | 0.00 | 0.00 | REG |
| 2026-03-13 | 31882 | Chidi Harper | 7420 Furniture &amp; Upholstery | 07:00 | 11:31 | 12:00 | 15:32 | 8.05 | 0.00 | 0.00 | REG |
| 2026-03-13 | 33056 | Carolyn Myers | 7420 Furniture &amp; Upholstery | 06:56 | 11:31 | 12:00 | 15:33 | 8.13 | 0.00 | 0.00 | REG |
| 2026-03-13 | 28940 | Malia Schmidt | 7420 Furniture &amp; Upholstery | 06:59 | 11:30 | 12:00 | 15:30 | 8.02 | 0.00 | 0.00 | REG |
| 2026-03-13 | 40713 | Nathan Kim | 7420 Furniture &amp; Upholstery | 06:56 | 11:30 | 12:00 | 15:32 | 8.10 | 0.00 | 0.00 | REG |
| 2026-03-16 | 20417 | Vincent Fernandez | 7420 Furniture &amp; Upholstery | 06:56 | 11:30 | 12:01 | 15:31 | 8.07 | 0.00 | 0.00 | REG |
| 2026-03-16 | 31882 | Chidi Harper | 7420 Furniture &amp; Upholstery | 06:57 | 11:30 | 12:01 | 15:30 | 8.03 | 0.00 | 0.00 | REG |
| 2026-03-16 | 33056 | Carolyn Myers | 7420 Furniture &amp; Upholstery | 06:55 | 11:31 | 12:00 | 15:32 | 8.13 | 0.00 | 0.00 | REG |
| 2026-03-16 | 28940 | Malia Schmidt | 7420 Furniture &amp; Upholstery | 06:56 | 11:30 | 12:00 | 15:32 | 8.10 | 0.00 | 0.00 | REG |
| 2026-03-16 | 40713 | Nathan Kim | 7420 Furniture &amp; Upholstery | 06:56 | 11:30 | 12:01 | 15:30 | 8.05 | 0.00 | 0.00 | REG |
| 2026-03-17 | 20417 | Vincent Fernandez | 7420 Furniture &amp; Upholstery | 07:01 | 11:30 | 12:00 | 15:31 | 8.00 | 0.00 | 0.00 | REG |
| 2026-03-17 | 31882 | Chidi Harper | 7420 Furniture &amp; Upholstery | 06:59 | 11:30 | 12:00 | 15:32 | 8.05 | 0.00 | 0.00 | REG |
| 2026-03-17 | 33056 | Carolyn Myers | 7420 Furniture &amp; Upholstery | 06:56 | 11:31 | 12:00 | 15:31 | 8.10 | 0.00 | 0.00 | REG |
| 2026-03-17 | 28940 | Malia Schmidt | 7420 Furniture &amp; Upholstery | 07:01 | 11:30 | 12:00 | 15:32 | 8.02 | 0.00 | 0.00 | REG |

… (266 more rows in the original file)
