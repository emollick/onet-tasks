# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## README.txt

[Open the file](inputs/README.txt) · text, 3 KB

```
WOTS - Work Order Tracking System
Convent Hill Housing Services, IT
Last edited 11/18/2025 KJ
=================================================================

WHAT IT IS
  In-house work order system for Facilities. One SQLite database
  (workorders.db), a web front end (Kai has the screens), and two
  scheduled Python scripts. Facilities uses it for repairs (REP) and
  preventive maintenance (PM). Calls closed before 7/1/2025 are in
  the archive file, not here.

WHERE IT RUNS
  CHHS-APP02, D:\WOTS.  Python 3.11, openpyxl 3.1, SQLite 3.40.
  Nothing else is installed on that box.
  Backup: nightly copy to \\CHHS-FS01\backup\wots, kept 30 days.

SCHEDULED JOBS
  nightly.py         every day 5:00 AM   puts out PM work orders
  monday_report.py   Mondays 6:00 AM     Excel report to J. Willis
                                         and the supers
  Both take --asof YYYY-MM-DD and --db path for testing on a copy.

TABLES
  buildings       one row per building
  units           one row per apartment. apt is text ("4B", "304").
  trades          SUP super, JAN porters, GEN general maintenance,
                  PLB plumbing, ELE electrical, PNT paint, FLR floors,
                  HVC heat/boiler, EXT exterminator
  crews           who does the work. X- in front means outside vendor.
  default_crews   the regular crew for each building and trade. The
                  screens fill crew_code from here; it can be changed
                  on the work order.
  priorities      1 emergency, 2 urgent, 3 routine, 4 can wait.
                  On a repair, due_on = opened_on + target_days
                  (calendar days).
  holidays        office holidays, for add_workdays() in nightly.py.
                  HR sends the list each December.
  pm_schedules    recurring maintenance. nightly.py moves next_due
                  ahead when it puts a work order out.
  work_orders     everything. See below.
  job_log         what the scheduled jobs did

WORK_ORDERS
  wo_no        next number is the highest one plus 1
  wo_type      REP or PM
  unit_id      blank for common areas; then location says where
  status       O open, H hold, C closed, X cancelled
  closed_on    trigger fills it with today if the screen leaves it
               blank on close. Also set on cancel.
  opened_by    network ID, or frontdesk / portal / nightly
  pm_id        set on PM work orders only
  Dates are text, YYYY-MM-DD.

VIEW
  v_open_work_orders   status O or H, with the apartment number.
                       The report and the Open screen both read this.

CHANGES
  2023-08-14  WR  went live
  2024-02-05  WR  lead_days on pm_schedules
  2024-11-20  KJ  holidays table
  2025-03-17  KJ  age buckets on Monday report
  2025-11-18  KJ  2026 holidays loaded
```

## Re\_ turnovers on the Monday report.eml

[Open the file](inputs/Re_%20turnovers%20on%20the%20Monday%20report.eml) · email, 2 KB

```
From: Jack Willis <jwillis@conventhillhousing.org>
To: Wei Ross <wross@conventhillhousing.org>
Cc: Doris Robertson <drobertson@conventhillhousing.org>
Date: Fri, 09 Jan 2026 16:52:10 -0500
Subject: Re: turnovers on the Monday report

Wei,

Here's what I'd like to see. One new tab, Turnovers, two parts.

Top part, every apartment that's still open, longest empty first:
- building, apt, Standard or Light
- keys back date and how many days it's been empty (calendar days, that's how the rent people count)
- what step it's on and which crew has it. If there's two or three out at once show me all of them
- when each of those steps is due, and flag it if it's past due or on hold
- target ready date, and late or not. Late means the target date has gone by

Bottom part, apartments that got finished in the last 90 days, Standard and Light separately and then together:
- how many
- average days from keys back to ready (calendar again)
- how many made the target date

On the Summary tab just add one column, apartments in turnover, by building. Keep the turnover work orders out of the repair columns and out of Open total. I track that total against last year and it has to mean the same thing.

Everything else on the report stays how it is.

Thanks,
Jack

Jack Willis
Director of Facilities
Convent Hill Housing Services


On Thu, Jan 8, 2026 at 11:20 AM Wei Ross <wross@conventhillhousing.org> wrote:
> Jack, we're going to put Doris's turnovers into WOTS this month.
> What do you want to see on Mondays once they're in there?
>
> Wei
```

## Turnover Tracker.xlsx

[Open the file](inputs/Turnover%20Tracker.xlsx) · Excel workbook, 9 KB

**Sheet: Turnovers**

| Apartment turnovers - D. Robertson |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Date = day that step was finished. n/a = not needed. Dash = not part of a Light. Updated Mon 1/12/26, 8:15 am |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bldg | Apt | Type | Keys back | Inspect | Clean-out / locks | Punch list | Punch WO # | Plumb | Elec | Paint | Paint WO # | Floors | Final clean | Final insp = READY | Notes |
| EDG | 3D | Std | 2025-09-08 | 2025-09-09 | 2025-09-11 | 2025-09-19 |   | 2025-09-15 | 2025-09-16 | 2025-09-26 |   | 2025-10-01 | 2025-10-02 | 2025-10-06 |   |
| AUD | 405 | Light | 2025-09-18 | 2025-09-19 | 2025-09-23 | - | - | 2025-09-25 | 2025-09-26 | 2025-10-02 |   | - | 2025-10-03 | 2025-10-07 | transfer to 4th fl front |
| JER | 5C | Std | 2025-09-22 | 2025-09-23 | 2025-09-25 | 2025-10-06 |   | 2025-09-29 | 2025-09-30 | 2025-10-10 | 48987 | 2025-10-16 | 2025-10-17 | 2025-10-20 |   |
| HAM | 2F | Std | 2025-10-01 | 2025-10-02 | 2025-10-06 | 2025-10-10 | 48991 | 2025-10-09 | 2025-10-08 | 2025-10-15 | 49050 | 2025-10-17 | 2025-10-21 | 2025-10-22 |   |
| GER | 307 | Light | 2025-10-03 | 2025-10-06 | 2025-10-08 | - | - | 2025-10-14 | 2025-10-09 | 2025-10-21 | 49083 | - | 2025-10-23 | 2025-10-27 |   |
| CON | 211 | Std | 2025-10-06 | 2025-10-07 | 2025-10-09 | 2025-10-22 | 49032 | 2025-10-10 | 2025-10-16 | 2025-10-27 | 49164 | 2025-10-30 | 2025-10-31 | 2025-11-03 | bad shape, 2 loads to dump |
| STN | 4A | Std | 2025-10-08 | 2025-10-09 | 2025-10-17 | 2025-10-27 | 49102 | 2025-10-21 | 2025-10-21 | 2025-11-03 | 49203 | 2025-11-06 | 2025-11-10 | 2025-11-13 | lock cyl backordered |
| OGD | 502 | Light | 2025-10-15 | 2025-10-17 | 2025-10-20 | - | - | 2025-10-22 | 2025-10-23 | 2025-10-27 | 49167 | - | 2025-10-28 | 2025-10-29 |   |
| JER | 2E | Std | 2025-10-16 | 2025-10-20 | 2025-10-21 | 2025-10-28 | 49143 | 2025-10-23 | 2025-10-23 | 2025-10-31 | 49218 | 2025-11-06 | 2025-11-10 | 2025-11-12 |   |
| BRD | 6B | Std | 2025-10-20 | 2025-10-21 | 2025-10-24 | 2025-11-04 | 49187 | 2025-10-28 | 2025-10-27 | 2025-11-10 | 49275 | 2025-11-14 | 2025-11-17 | 2025-11-18 | tub reglazed |
| AUD | 609 | Light | 2025-10-24 | 2025-10-27 | 2025-10-30 | - | - | 2025-11-03 | 2025-10-31 | 2025-11-07 | 49277 | - | 2025-11-10 | 2025-11-12 |   |
| GER | 804 | Std | 2025-10-27 | 2025-10-29 | 2025-10-31 | 2025-11-05 | 49250 | 2025-11-05 | 2025-11-06 | 2025-11-14 | 49317 | n/a | 2025-11-18 | 2025-11-19 | VCT in good shape |
| CON | 509 | Light | 2025-10-30 | 2025-10-31 | 2025-11-04 | - | - | 2025-11-06 | 2025-11-05 | 2025-11-13 | 49322 | - | 2025-11-17 | 2025-11-18 | transfer |
| EDG | 1B | Std | 2025-11-03 | 2025-11-04 | 2025-11-06 | 2025-11-12 | 49303 | 2025-11-12 | 2025-11-13 | 2025-11-17 | 49372 | 2025-11-21 | 2025-11-24 | 2025-11-25 |   |
| JER | 7A | Std | 2025-11-05 | 2025-11-07 | 2025-11-12 | 2025-11-19 | 49356 | 2025-11-14 | 2025-11-14 | 2025-11-24 | 49418 | 2025-12-02 | 2025-12-03 | 2025-12-05 |   |
| STN | 2G | Light | 2025-11-07 | 2025-11-12 | 2025-11-14 | - | - | 2025-11-17 | 2025-11-18 | n/a |   | - | 2025-11-19 | 2025-11-21 | painted over summer, touch-ups by super |
| OGD | 308 | Std | 2025-11-10 | 2025-11-12 | 2025-11-17 | 2025-11-25 | 49384 | 2025-11-19 | 2025-11-19 | 2025-12-02 | 49477 | 2025-12-04 | 2025-12-05 | 2025-12-08 |   |
| STN | 5E | Std | 2025-11-10 | 2025-11-12 | 2025-11-14 |   | 49378 | 2025-11-19 | 2025-11-18 |   |   |   |   |   | HOLD - leak from 6E, waiting on ins. adjuster |
| HAM | 5-C | Std | 2025-11-12 | 2025-11-13 | 2025-11-17 | 2025-12-08 | 49389 | 2025-11-19 | 2025-11-18 | 2025-12-12 | 49553 | 2025-12-18 | 2025-12-19 | 2025-12-22 | new kit cabs, waited on delivery |
| CON | 304 | Light | 2025-11-17 | 2025-11-18 | 2025-11-19 | - | - | 2025-11-24 | 2025-11-20 | 2025-12-03 | 49450 | - | 2025-12-04 | 2025-12-08 |   |
| AUD | 203 | Light | 2025-11-19 | 2025-11-20 | 2025-11-24 | - | - | 2025-11-25 | 2025-12-01 | 2025-12-03 | 49497 | - | 2025-12-04 | 2025-12-05 |   |
| BRD | 3H | Std | 2025-11-20 | 2025-11-24 | 2025-11-25 | 2025-12-08 | 49462 | 2025-11-26 | 2025-12-02 | 2025-12-15 | 49564 | 2025-12-17 | 2025-12-18 | 2025-12-22 | holiday week |
| HAM | 3B | Std | 2025-12-01 | 2025-12-02 | 2025-12-04 | 2025-12-12 | 49538 | 2025-12-08 | 2025-12-09 | 2025-12-19 | 49607 |   |   |   | floor guy rescheduled twice |
| GER | 502 | Light | 2025-12-02 | 2025-12-03 | 2025-12-05 | - | - | 2025-12-09 | 2025-12-09 | 2025-12-11 | 49568 | - | 2025-12-12 | 2025-12-15 |   |
| JER | 4F | Light | 2025-12-08 | 2025-12-09 | 2025-12-11 | - | - | 2025-12-12 | 2025-12-17 | 2025-12-24 | 49643 | - | 2025-12-26 | 2025-12-29 |   |
| CON | 407 | Std | 2025-12-08 | 2025-12-09 | 2025-12-11 | 2025-12-19 | 49606 | 2025-12-15 | 2025-12-16 | 2025-12-30 | 49670 | 2026-01-08 |   |   |   |
| JER | 6D | Std | 2025-12-10 | 2025-12-11 | 2025-12-15 | 2025-12-22 | 49626 | 2025-12-17 | 2025-12-17 | 2025-12-31 | 49688 | n/a |   |   | floors redone 2024, skip |
| BRD | 2c | Std | 2025-12-15 | 2025-12-16 | 2025-12-18 | 2025-12-30 | 49668 | 2025-12-22 | 2025-12-23 |   | 49730 |   |   |   |   |
| OGD | 603 | Light | 2025-12-17 | 2025-12-18 | 2025-12-22 | - | - | 2025-12-24 | 2025-12-26 | n/a |   | - | 2026-01-06 |   | painted in Sept |
| EDG | 4F | Std | 2025-12-19 | 2025-12-22 | 2025-12-26 |   | 49714 |   | 2026-01-02 |   |   |   |   |   | kitchen waste line slow, plumber going back |
| AUD | 308 | Light | 2025-12-22 | 2025-12-23 | 2025-12-29 | - | - | 2025-12-31 | 2026-01-05 |   | 49777 | - |   |   | transfer |
| GER | 605 | Std | 2025-12-29 | 2025-12-30 | 2026-01-05 |   | 49766 | 2026-01-08 | 2026-01-07 |   |   |   |   |   |   |
| CON | 512 | Light | 2025-12-30 | 2025-12-31 | 2026-01-05 | - | - |   | 2026-01-08 |   |   | - |   |   |   |
| JER | 1G | Std | 2026-01-02 | 2026-01-05 | 2026-01-08 |   |   |   |   |   |   |   |   |   |   |
| STN | 6C | Std | 2026-01-05 | 2026-01-07 |   |   |   |   |   |   |   |   |   |   |   |
| AUD | 210 | Light | 2026-01-07 | 2026-01-08 |   | - | - |   |   |   |   | - |   |   |   |
| OGD | 502 | Light | 2026-01-09 |   |   | - | - |   |   |   |   | - |   |   | 2nd time since Oct |

## Turnover steps - Doris.docx

[Open the file](inputs/Turnover%20steps%20-%20Doris.docx) · Word document, 37 KB

#### Apartment turnover steps

Doris Robertson, Facilities. For Wei and Sara, 1/9/2026

A turnover starts the day we get the keys back and ends the day the super passes the final inspection. Standard is the full job. Light is for transfers and apartments in good shape. I decide which when the keys come in.

| Step | What                      | Trade               | Workdays | Goes out after              | Standard | Light |
|------|---------------------------|---------------------|----------|-----------------------------|----------|-------|
| 1    | Move-out inspection       | Super               | 1        | Keys back                   | Yes      | Yes   |
| 2    | Clean-out and lock change | Porters             | 2        | 1                           | Yes      | Yes   |
| 3    | Punch list repairs        | General maintenance | 5        | 2                           | Yes      | No    |
| 4    | Plumbing check            | Plumbing            | 2        | 2                           | Yes      | Yes   |
| 5    | Electric, smoke/CO check  | Electrical          | 2        | 2                           | Yes      | Yes   |
| 6    | Paint                     | Paint               | 3        | 3, 4 and 5 (Light: 4 and 5) | Yes      | Yes   |
| 7    | Floors                    | Floors              | 2        | 6                           | Yes      | No    |
| 8    | Final clean               | Porters             | 1        | 7 (Light: 6)                | Yes      | Yes   |
| 9    | Final inspection          | Super               | 1        | 8                           | Yes      | Yes   |

##### How it should work

- The next step goes out the morning after the step before it is closed. Paint waits for all the ones ahead of it.

- Each one goes to the regular crew for that building, priority 3. Due date is the workdays in the table, counted from the day it goes out. Not the 10 days we give repairs.

- If we don’t need a step, the super cancels the work order. That counts as done and the next one goes out.

- If a step is on hold, nothing after it goes out until it’s closed. The apartment stays on the list and the clock keeps running.

- The apartment is ready on the day the final inspection is closed. If it doesn’t pass, the super leaves the work order open until it does.

- Target from keys back to ready is 20 workdays for Standard and 14 for Light. Don’t count holidays.

- The same apartment can turn over more than once a year, but only one at a time.

##### Bringing in my spreadsheet

- Please bring in every row, done and not done. Every step that got finished should be there as a closed work order with my date on it.

- For steps I never put in WOTS, use the day the step before it finished as the day it went out (keys back for the first one). Do the same for the step each open apartment is on now, so it doesn’t look like it just started.

- Since early October I’ve been putting punch list and paint jobs in WOTS as repairs. The numbers are on the sheet. Please switch those over instead of making second ones, and leave their number, dates, hours and costs alone. If a step has no number, I never put one in.

- n/a means we didn’t need the step. Treat it like a cancelled one.

## WOTS\_Monday\_2026-01-12.xlsx

[Open the file](inputs/WOTS_Monday_2026-01-12.xlsx) · Excel workbook, 14 KB

**Sheet: Summary**

| WOTS Monday report - 01/12/2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Bldg | Name | Open repairs | 0-7 days | 8-14 days | 15-30 days | Over 30 days | Repairs past due | Avg age, open repairs | Open PM | Open total |
| AUD | Audubon House | 9 | 5 | 3 | 1 | 0 | 3 | 9.8 | 0 | 9 |
| BRD | Bradhurst Court | 8 | 3 | 2 | 0 | 3 | 4 | 22.8 | 0 | 8 |
| CON | Convent Hill House | 6 | 4 | 2 | 0 | 0 | 0 | 6.7 | 0 | 6 |
| EDG | Edgecombe Terrace | 5 | 3 | 1 | 1 | 0 | 1 | 9.4 | 2 | 7 |
| GER | Gerard Residence | 8 | 8 | 0 | 0 | 0 | 1 | 4.1 | 1 | 9 |
| HAM | Hamilton Place | 0 | 0 | 0 | 0 | 0 | 0 |   | 1 | 1 |
| JER | Jerome Avenue Homes | 3 | 2 | 1 | 0 | 0 | 0 | 8 | 0 | 3 |
| OGD | Ogden Residence | 11 | 6 | 0 | 4 | 1 | 4 | 14 | 1 | 12 |
| STN | St. Nicholas Apartments | 6 | 2 | 2 | 1 | 1 | 4 | 20 | 0 | 6 |
| All |   | 56 | 33 | 11 | 7 | 5 | 17 | 12.3 | 5 | 61 |

**Sheet: Open Repairs**

| Open repairs, oldest first |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| WO | Bldg | Apt / location | Description | Pri | Crew | Opened | Due | Age, days | Status |
| 49370 | BRD | 6E | Mice, behind stove | 3 | X-PEST | 2025-11-14 | 2025-11-24 | 59 | Open |
| 49378 | STN | 5E | TURNOVER - punch list apt 5E | 3 | GEN-1 | 2025-11-14 | 2025-11-24 | 59 | Hold |
| 49493 | BRD | 6B | Intercom not buzzing | 3 | ELE-1 | 2025-12-02 | 2025-12-12 | 41 | Open |
| 49533 | BRD | 5A | Breaker trips w/ microwave | 2 | ELE-1 | 2025-12-04 | 2025-12-07 | 39 | Open |
| 49585 | OGD | 202 | Radiator valve leaking | 2 | PLB-2 | 2025-12-10 | 2025-12-13 | 33 | Open |
| 49641 | STN | 5F | Shower rod down | 4 | GEN-1 | 2025-12-17 | 2026-01-16 | 26 | Open |
| 49646 | OGD | 701 | Shower rod down | 4 | GEN-3 | 2025-12-17 | 2026-01-16 | 26 | Open |
| 49649 | OGD | 2nd fl hall | Hall door closer broken | 3 | GEN-3 | 2025-12-17 | 2025-12-27 | 26 | Open |
| 49650 | AUD | 202 | Screen torn | 4 | GEN-1 | 2025-12-18 | 2026-01-17 | 25 | Open |
| 49680 | OGD | 407 | Screen torn | 4 | SUP-OGD | 2025-12-22 | 2026-01-21 | 21 | Open |
| 49703 | OGD | Stair A | Graffiti, stair A | 4 | PNT-2 | 2025-12-24 | 2026-01-23 | 19 | Open |
| 49714 | EDG | 4F | TURNOVER - punch list apt 4F | 3 | GEN-1 | 2025-12-26 | 2026-01-05 | 17 | Open |
| 49722 | JER | Stair A | Graffiti, stair A | 4 | PNT-2 | 2025-12-29 | 2026-01-28 | 14 | Open |
| 49723 | CON | 301 | Stove hood light out | 4 | ELE-1 | 2025-12-29 | 2026-01-28 | 14 | Open |
| 49725 | AUD | 309 | Bulk pickup from apt | 4 | JAN-N | 2025-12-29 | 2026-01-28 | 14 | Open |
| 49728 | EDG | 2D | Shower rod down | 4 | GEN-1 | 2025-12-29 | 2026-01-28 | 14 | Open |
| 49730 | BRD | 2C | TURNOVER - paint apt 2C | 3 | PNT-2 | 2025-12-30 | 2026-01-09 | 13 | Open |
| 49735 | BRD | 3B | Shower rod down | 4 | GEN-2 | 2025-12-30 | 2026-01-29 | 13 | Open |
| 49737 | STN | 4C | Heat will not shut off | 3 | HVC-1 | 2025-12-30 | 2026-01-09 | 13 | Open |
| 49741 | STN | 3C | Mailbox lock broken | 3 | GEN-1 | 2025-12-31 | 2026-01-10 | 12 | Open |
| 49747 | AUD | 310 | Kitchen faucet dripping | 3 | PLB-1 | 2025-12-31 | 2026-01-10 | 12 | Open |
| 49752 | AUD | 302 | Kitchen faucet dripping | 3 | PLB-1 | 2026-01-02 | 2026-01-12 | 10 | Open |
| 49754 | CON | 405 | Stove hood light out | 4 | ELE-1 | 2026-01-02 | 2026-02-01 | 10 | Open |
| 49764 | BRD | 1D | Screen torn | 4 | SUP-BRD | 2026-01-05 | 2026-02-04 | 7 | Open |
| 49765 | EDG | 1D | Lav sink trap leaking | 3 | PLB-1 | 2026-01-05 | 2026-01-15 | 7 | Open |
| 49766 | GER | 605 | TURNOVER - punch list apt 605 | 3 | GEN-3 | 2026-01-05 | 2026-01-15 | 7 | Open |
| 49769 | JER | Stair A | Graffiti, stair A | 4 | PNT-2 | 2026-01-05 | 2026-02-04 | 7 | Open |
| 49773 | AUD | 504 | Bathtub drain slow | 3 | PLB-1 | 2026-01-06 | 2026-01-16 | 6 | Open |
| 49774 | GER | 501 | Bathtub drain slow | 3 | PLB-2 | 2026-01-06 | 2026-01-16 | 6 | Open |
| 49775 | OGD | 402 | Lav sink trap leaking | 3 | PLB-2 | 2026-01-06 | 2026-01-16 | 6 | Open |
| 49777 | AUD | 308 | TURNOVER - paint apt 308 | 3 | PNT-1 | 2026-01-06 | 2026-01-16 | 6 | Open |
| 49779 | OGD | 201 | Breaker trips w/ microwave | 2 | ELE-1 | 2026-01-06 | 2026-01-09 | 6 | Open |
| 49780 | STN | 1D | Toilet clogged | 2 | PLB-1 | 2026-01-06 | 2026-01-09 | 6 | Open |
| 49781 | EDG | 4B | Toilet runs, replace flapper | 3 | PLB-1 | 2026-01-06 | 2026-01-16 | 6 | Open |
| 49783 | BRD | 2E | Thermostat not reading | 3 | HVC-1 | 2026-01-07 | 2026-01-17 | 5 | Open |
| 49784 | AUD | 601 | Tile loose, bath floor | 3 | GEN-1 | 2026-01-07 | 2026-01-17 | 5 | Open |
| 49785 | AUD | 507 | Fridge not cooling | 2 | GEN-1 | 2026-01-07 | 2026-01-10 | 5 | Open |
| 49787 | CON | Elevator lobby | Handrail loose | 3 | GEN-2 | 2026-01-07 | 2026-01-17 | 5 | Open |
| 49790 | OGD | 405 | No hot water in unit | 2 | PLB-2 | 2026-01-07 | 2026-01-10 | 5 | Open |
| 49791 | AUD | 206 | Bedbug inspection | 2 | X-PEST | 2026-01-07 | 2026-01-10 | 5 | Open |
| 49792 | OGD | 204 | Kitchen faucet dripping | 3 | PLB-2 | 2026-01-07 | 2026-01-17 | 5 | Open |
| 49793 | BRD | 6G | Peephole missing | 3 | GEN-2 | 2026-01-07 | 2026-01-17 | 5 | Open |
| 49795 | STN | 4C | Kit cabinet door off hinge | 3 | SUP-STN | 2026-01-08 | 2026-01-18 | 4 | Open |
| 49797 | CON | 205 | Closet door off track | 3 | SUP-CON | 2026-01-08 | 2026-01-18 | 4 | Open |
| 49798 | GER | 301 | Stove burner will not light | 2 | GEN-3 | 2026-01-08 | 2026-01-11 | 4 | Open |
| 49799 | OGD | 401 | Tile loose, bath floor | 3 | GEN-3 | 2026-01-08 | 2026-01-18 | 4 | Hold |
| 49801 | GER | 2nd fl hall | Hall door closer broken | 3 | GEN-3 | 2026-01-08 | 2026-01-18 | 4 | Open |
| 49802 | CON | 406 | Toilet runs, replace flapper | 3 | PLB-1 | 2026-01-08 | 2026-01-18 | 4 | Hold |
| 49804 | EDG | 4C | Smoke/CO detector chirping | 2 | ELE-1 | 2026-01-09 | 2026-01-12 | 3 | Open |
| 49805 | JER | 6A | Kitchen faucet dripping | 3 | PLB-2 | 2026-01-09 | 2026-01-19 | 3 | Open |
| 49806 | OGD | 605 | Shower rod down | 4 | SUP-OGD | 2026-01-09 | 2026-02-08 | 3 | Open |
| 49807 | CON | Roof | Roof door alarm sounding | 2 | GEN-2 | 2026-01-09 | 2026-01-12 | 3 | Open |
| 49808 | GER | Stair A | Graffiti, stair A | 4 | PNT-2 | 2026-01-09 | 2026-02-08 | 3 | Open |
| 49809 | GER | 705 | Shower rod down | 4 | GEN-3 | 2026-01-09 | 2026-02-08 | 3 | Open |
| 49810 | GER | 609 | Lav sink trap leaking | 3 | PLB-2 | 2026-01-09 | 2026-01-19 | 3 | Open |
| 49811 | GER | 805 | Lav sink trap leaking | 3 | PLB-2 | 2026-01-09 | 2026-01-19 | 3 | Open |

**Sheet: PM**

| Open preventive maintenance, by due date |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| WO | Bldg | Location | Description | Crew | Opened | Due | Status |
| 49770 | GER | Boiler rm | Monthly boiler check, log readings | HVC-1 | 2026-01-06 | 2026-01-13 | Open |
| 49794 | HAM | Common areas | Monthly exterminator visit | X-PEST | 2026-01-08 | 2026-01-13 | Open |
| 49812 | EDG | Roof | Check roof drains and gutters | SUP-EDG | 2026-01-10 | 2026-01-17 | Open |
| 49803 | EDG | Whole bldg | Test hall and stair emergency lights | ELE-1 | 2026-01-09 | 2026-01-19 | Open |
| 49813 | OGD | Whole bldg | Test hall and stair emergency lights | ELE-1 | 2026-01-11 | 2026-01-21 | Open |

**Sheet: Closed Last 7 Days**

| Repairs closed in the last 7 days |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| WO | Bldg | Apt / location | Description | Crew | Opened | Closed | Days to close | Hours | Materials \$ |
| 49696 | CON | 306 | Shower rod down | GEN-2 | 2025-12-23 | 2026-01-05 | 13 | 2 | 44.69 |
| 49701 | GER | 506 | Outlet dead, living rm | ELE-1 | 2025-12-24 | 2026-01-05 | 12 | 0.5 | 4.93 |
| 49710 | EDG | 4D | Roaches, kitchen | X-PEST | 2025-12-26 | 2026-01-05 | 10 | 1 |   |
| 49719 | BRD | 4D | Radiator banging | HVC-1 | 2025-12-26 | 2026-01-05 | 10 | 3 | 146.68 |
| 49729 | STN | Roof | Roof door alarm sounding | GEN-1 | 2025-12-29 | 2026-01-05 | 7 | 3 | 53.79 |
| 49731 | AUD | 407 | Thermostat not reading | HVC-1 | 2025-12-30 | 2026-01-05 | 6 | 1 | 71.75 |
| 49742 | GER | 308 | Kit cabinet door off hinge | SUP-GER | 2025-12-31 | 2026-01-05 | 5 | 0.5 |   |
| 49748 | OGD | 501 | Radiator valve leaking | PLB-2 | 2026-01-01 | 2026-01-05 | 4 | 1.5 | 20.07 |
| 49755 | HAM | 4B | Leak under kit sink | PLB-1 | 2026-01-02 | 2026-01-05 | 3 | 0.5 | 33.86 |
| 49501 | AUD | 301 | Touch-up hallway wall | PNT-1 | 2025-12-02 | 2026-01-06 | 35 | 2.5 |   |
| 49574 | AUD | 210 | Shower rod down | GEN-1 | 2025-12-09 | 2026-01-06 | 28 | 1 | 27.07 |
| 49733 | GER | 204 | Kitchen faucet dripping | PLB-2 | 2025-12-30 | 2026-01-06 | 7 | 1.5 | 64.53 |
| 49744 | BRD | 2B | Bathtub drain slow | PLB-1 | 2025-12-31 | 2026-01-06 | 6 | 0.5 | 26.93 |
| 49761 | JER | 6B | Apt door not latching | GEN-3 | 2026-01-04 | 2026-01-06 | 2 | 3 | 106.95 |
| 49762 | AUD | 508 | Smoke/CO detector chirping | ELE-1 | 2026-01-05 | 2026-01-06 | 1 | 0.5 | 22.44 |
| 49593 | JER | 4C | Screen torn | GEN-3 | 2025-12-10 | 2026-01-07 | 28 | 1 | 75.35 |
| 49624 | JER | 8B | Mailbox lock broken | SUP-JER | 2025-12-15 | 2026-01-07 | 23 | 2 |   |
| 49776 | OGD | 301 | Toilet clogged | PLB-2 | 2026-01-06 | 2026-01-07 | 1 | 1.5 |   |
| 49782 | AUD | 206 | Ceiling leak from above, bath | PLB-1 | 2026-01-07 | 2026-01-07 | 0 | 0.5 | 32.41 |
| 49343 | OGD | 608 | Mice, behind stove | X-PEST | 2025-11-12 | 2026-01-08 | 57 | 2 |   |
| 49534 | CON | Stair A | Graffiti, stair A | PNT-1 | 2025-12-04 | 2026-01-08 | 35 | 0.5 | 16.19 |
| 49691 | BRD | 4B | Stove hood light out | ELE-1 | 2025-12-23 | 2026-01-08 | 16 | 0.5 |   |
| 49695 | HAM | 1B | Touch-up hallway wall | PNT-2 | 2025-12-23 | 2026-01-08 | 16 | 3 | 22.49 |
| 49705 | STN | 3G | Window will not stay up | GEN-1 | 2025-12-24 | 2026-01-08 | 15 | 1 | 85.03 |
| 49724 | EDG | 1A | Thermostat not reading | HVC-1 | 2025-12-29 | 2026-01-08 | 10 | 2 |   |
| 49726 | GER | 806 | Shower diverter stuck | PLB-2 | 2025-12-29 | 2026-01-08 | 10 | 2 |   |
| 49739 | STN | Lobby | Lobby light out | ELE-1 | 2025-12-31 | 2026-01-08 | 8 | 1 |   |
| 49745 | GER | 807 | Mice, behind stove | X-PEST | 2025-12-31 | 2026-01-08 | 8 | 3 |   |
| 49751 | EDG | 6E | Mice, behind stove | X-PEST | 2026-01-02 | 2026-01-08 | 6 | 1.5 |   |
| 49756 | HAM | 1B | Tile loose, bath floor | GEN-2 | 2026-01-02 | 2026-01-08 | 6 | 0.5 | 87.66 |
| 49763 | GER | 508 | Outlet dead, living rm | ELE-1 | 2026-01-05 | 2026-01-08 | 3 | 0.5 | 45.75 |
| 49767 | CON | Roof | Roof door alarm sounding | GEN-2 | 2026-01-05 | 2026-01-08 | 3 | 3 |   |
| 49778 | HAM | Community rm | Community rm too cold | HVC-1 | 2026-01-06 | 2026-01-08 | 2 | 0.5 | 37.4 |
| 49786 | GER | 704 | Leak under kit sink | PLB-2 | 2026-01-07 | 2026-01-08 | 1 | 3 |   |
| 49759 | GER | 609 | Toilet clogged | PLB-2 | 2026-01-03 | 2026-01-09 | 6 | 2.5 | 63.74 |
| 49768 | HAM | Laundry rm | Washer #3 leaking | PLB-1 | 2026-01-05 | 2026-01-09 | 4 | 2 |   |
| 49788 | JER | 6A | Smoke/CO detector chirping | ELE-1 | 2026-01-07 | 2026-01-09 | 2 | 0.5 | 14.66 |
| 49789 | JER | 2G | Compactor chute blocked | JAN-BX | 2026-01-07 | 2026-01-09 | 2 | 2 |   |
| 49800 | BRD | 5C | Leak under kit sink | PLB-1 | 2026-01-08 | 2026-01-09 | 1 | 1 | 72.7 |

## monday\_report.py

[Open the file](inputs/monday_report.py) · Python code, 6 KB

```
#!/usr/bin/env python3
"""
monday_report.py - WOTS Monday report for Facilities

    python monday_report.py                    (today, workorders.db in this folder)
    python monday_report.py --asof 2026-01-12 --db copy.db --out some.xlsx

Runs Mondays at 6:00, after nightly.py. Goes to J. Willis and the supers.
Tabs: Summary, Open Repairs, PM, Closed Last 7 Days

W. Ross   2023-09-06  first version
K. Jacobs 2025-03-17  age buckets on Summary, Jack's request
"""
import argparse
import datetime as dt
import os
import sqlite3

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

HERE = os.path.dirname(os.path.abspath(__file__))
HEAD = PatternFill("solid", fgColor="1F3A4D")
LATE = PatternFill("solid", fgColor="F6D5CF")
STATUS = {"O": "Open", "H": "Hold", "C": "Closed", "X": "Cancelled"}


def d(text):
    return dt.date.fromisoformat(text) if text else None


def start_sheet(wb, title, heading, columns):
    """columns: list of (header, width). Returns the sheet, data starts on row 4."""
    ws = wb.create_sheet(title)
    ws["A1"] = heading
    ws["A1"].font = Font(bold=True, size=13)
    for i, (name, width) in enumerate(columns, 1):
        c = ws.cell(row=3, column=i, value=name)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = HEAD
        c.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[get_column_letter(i)].width = width
    ws.freeze_panes = "A4"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "3:3"
    return ws


def add_row(ws, values, late=False, bold=False):
    r = ws.max_row + 1
    for i, v in enumerate(values, 1):
        c = ws.cell(row=r, column=i, value=v)
        if isinstance(v, dt.date):
            c.number_format = "mm/dd/yy"
            c.alignment = Alignment(horizontal="left")
        if late:
            c.fill = LATE
        if bold:
            c.font = Font(bold=True)


def summary(wb, con, asof):
    ws = start_sheet(wb, "Summary", "WOTS Monday report - %s" % asof.strftime("%m/%d/%Y"), [
        ("Bldg", 8), ("Name", 26), ("Open repairs", 10), ("0-7 days", 9), ("8-14 days", 9),
        ("15-30 days", 9), ("Over 30 days", 9), ("Repairs past due", 10),
        ("Avg age, open repairs", 12), ("Open PM", 9), ("Open total", 9)])
    tot = [0] * 8
    age_sum = 0
    for b in con.execute("SELECT * FROM buildings ORDER BY bldg_code").fetchall():
        wos = con.execute("SELECT * FROM v_open_work_orders WHERE bldg_code = ?",
                          (b["bldg_code"],)).fetchall()
        reps = [w for w in wos if w["wo_type"] == "REP"]
        ages = [(asof - d(w["opened_on"])).days for w in reps]
        counts = [
            len(reps),
            sum(a <= 7 for a in ages),
            sum(8 <= a <= 14 for a in ages),
            sum(15 <= a <= 30 for a in ages),
            sum(a > 30 for a in ages),
            sum(d(w["due_on"]) < asof for w in reps),
            sum(w["wo_type"] == "PM" for w in wos),
            len(wos)]
        avg = round(sum(ages) / len(ages), 1) if ages else None
        add_row(ws, [b["bldg_code"], b["name"]] + counts[:6] + [avg] + counts[6:])
        tot = [x + y for x, y in zip(tot, counts)]
        age_sum += sum(ages)
    avg = round(age_sum / tot[0], 1) if tot[0] else None
    add_row(ws, ["All", None] + tot[:6] + [avg] + tot[6:], bold=True)


def open_repairs(wb, con, asof):
    ws = start_sheet(wb, "Open Repairs", "Open repairs, oldest first", [
        ("WO", 9), ("Bldg", 7), ("Apt / location", 18), ("Description", 48), ("Pri", 5),
        ("Crew", 11), ("Opened", 11), ("Due", 11), ("Age, days", 8), ("Status", 9)])
    for w in con.execute("""SELECT * FROM v_open_work_orders WHERE wo_type = 'REP'
                            ORDER BY opened_on, wo_no"""):
        add_row(ws, [w["wo_no"], w["bldg_code"], w["apt"] or w["location"], w["description"],
                     w["priority"], w["crew_code"], d(w["opened_on"]), d(w["due_on"]),
                     (asof - d(w["opened_on"])).days, STATUS[w["status"]]],
                late=d(w["due_on"]) < asof)


def pm(wb, con, asof):
    ws = start_sheet(wb, "PM", "Open preventive maintenance, by due date", [
        ("WO", 9), ("Bldg", 7), ("Location", 18), ("Description", 48), ("Crew", 11),
        ("Opened", 11), ("Due", 11), ("Status", 9)])
    for w in con.execute("""SELECT * FROM v_open_work_orders WHERE wo_type = 'PM'
                            ORDER BY due_on, wo_no"""):
        add_row(ws, [w["wo_no"], w["bldg_code"], w["location"], w["description"],
                     w["crew_code"], d(w["opened_on"]), d(w["due_on"]), STATUS[w["status"]]],
                late=d(w["due_on"]) < asof)


def closed_last_week(wb, con, asof):
    ws = start_sheet(wb, "Closed Last 7 Days", "Repairs closed in the last 7 days", [
        ("WO", 9), ("Bldg", 7), ("Apt / location", 18), ("Description", 48), ("Crew", 11),
        ("Opened", 11), ("Closed", 11), ("Days to close", 9), ("Hours", 8), ("Materials $", 11)])
    since = (asof - dt.timedelta(days=7)).isoformat()
    for w in con.execute("""SELECT w.*, u.apt FROM work_orders w
                            LEFT JOIN units u ON u.unit_id = w.unit_id
                            WHERE w.wo_type = 'REP' AND w.status = 'C'
                              AND w.closed_on >= ? AND w.closed_on < ?
                            ORDER BY w.closed_on, w.wo_no""", (since, asof.isoformat())):
        add_row(ws, [w["wo_no"], w["bldg_code"], w["apt"] or w["location"], w["description"],
                     w["crew_code"], d(w["opened_on"]), d(w["closed_on"]),
                     (d(w["closed_on"]) - d(w["opened_on"])).days,
                     w["labor_hours"], w["material_cost"]])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--asof", default=dt.date.today().isoformat())
    ap.add_argument("--db", default=os.path.join(HERE, "workorders.db"))
    ap.add_argument("--out")
    a = ap.parse_args()
    asof = dt.date.fromisoformat(a.asof)
    out = a.out or os.path.join(HERE, "WOTS_Monday_%s.xlsx" % asof.isoformat())
    con = sqlite3.connect(a.db)
    con.row_factory = sqlite3.Row
    wb = Workbook()
    wb.remove(wb.active)
    wb.properties.creator = "WOTS"
    summary(wb, con, asof)
    open_repairs(wb, con, asof)
    pm(wb, con, asof)
    closed_last_week(wb, con, asof)
    wb.save(out)
    print("Wrote", out)


if __name__ == "__main__":
    main()
```

## nightly.py

[Open the file](inputs/nightly.py) · Python code, 3 KB

```
#!/usr/bin/env python3
"""
nightly.py - WOTS overnight job

Runs from Task Scheduler on the WOTS server at 5:00 every morning, weekends too.
    python nightly.py                          (today, workorders.db in this folder)
    python nightly.py --asof 2026-01-12 --db copy.db

1. pm_generate  - puts out work orders for preventive maintenance coming due
2. trim_log     - drops job_log rows older than 180 days

Safe to run twice for the same day.

W. Ross  2023-08-14  first version
W. Ross  2024-02-05  lead_days per schedule
K. Jacobs 2024-11-20 holidays table, add_workdays
"""
import argparse
import datetime as dt
import os
import sqlite3
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def connect(path):
    if not os.path.exists(path):
        sys.exit("No database at " + path)
    con = sqlite3.connect(path)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con


def add_workdays(con, start, n):
    """Date n workdays after start. The start day itself is not counted.
    Skips Saturdays, Sundays and anything in the holidays table."""
    off = {r[0] for r in con.execute("SELECT holiday_on FROM holidays")}
    d = start
    while n > 0:
        d += dt.timedelta(days=1)
        if d.weekday() < 5 and d.isoformat() not in off:
            n -= 1
    return d


def next_wo_no(con):
    return con.execute("SELECT COALESCE(MAX(wo_no), 0) + 1 FROM work_orders").fetchone()[0]


def log(con, asof, job, detail):
    con.execute("INSERT INTO job_log (run_for, job, detail) VALUES (?, ?, ?)",
                (asof.isoformat(), job, detail))


def pm_generate(con, asof):
    """One work order per schedule once we are inside its lead time."""
    made = 0
    rows = con.execute("SELECT * FROM pm_schedules WHERE active = 1 ORDER BY pm_id").fetchall()
    for pm in rows:
        next_due = dt.date.fromisoformat(pm["next_due"])
        if next_due - dt.timedelta(days=pm["lead_days"]) > asof:
            continue
        con.execute(
            """INSERT INTO work_orders
                 (wo_no, wo_type, bldg_code, location, trade_code, crew_code, priority,
                  description, opened_on, opened_by, due_on, status, pm_id)
               VALUES (?, 'PM', ?, ?, ?, ?, 3, ?, ?, 'nightly', ?, 'O', ?)""",
            (next_wo_no(con), pm["bldg_code"], pm["location"], pm["trade_code"],
             pm["crew_code"], pm["description"], asof.isoformat(),
             next_due.isoformat(), pm["pm_id"]))
        con.execute("UPDATE pm_schedules SET next_due = ? WHERE pm_id = ?",
                    ((next_due + dt.timedelta(days=pm["every_days"])).isoformat(), pm["pm_id"]))
        made += 1
    log(con, asof, "pm_generate", "%d work order(s)" % made)
    return made


def trim_log(con, asof):
    cutoff = (asof - dt.timedelta(days=180)).isoformat()
    con.execute("DELETE FROM job_log WHERE run_for < ?", (cutoff,))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--asof", default=dt.date.today().isoformat())
    ap.add_argument("--db", default=os.path.join(HERE, "workorders.db"))
    a = ap.parse_args()
    asof = dt.date.fromisoformat(a.asof)
    con = connect(a.db)
    with con:                       # all or nothing
        made = pm_generate(con, asof)
        trim_log(con, asof)
    con.close()
    print("%s  PM work orders: %d" % (asof, made))


if __name__ == "__main__":
    main()
```

## workorders.db

[Open the file](inputs/workorders.db) · SQLite database, 332 KB

**Table: buildings** (9 rows)

| bldg\_code | name | address | borough | program | opened\_year |
|---|---|---|---|---|---|
| AUD | Audubon House | 512 W 174th St | Manhattan | Supportive | 2006 |
| BRD | Bradhurst Court | 291 W 149th St | Manhattan | Affordable | 2011 |
| CON | Convent Hill House | 468 W 146th St | Manhattan | Supportive | 1994 |
| EDG | Edgecombe Terrace | 337 Edgecombe Ave | Manhattan | Affordable | 2002 |
| GER | Gerard Residence | 1188 Gerard Ave | Bronx | Supportive | 2014 |
| HAM | Hamilton Place | 94 Hamilton Pl | Manhattan | Affordable | 1998 |
| JER | Jerome Avenue Homes | 1640 Jerome Ave | Bronx | Affordable | 2017 |
| OGD | Ogden Residence | 1031 Ogden Ave | Bronx | Supportive | 2009 |
| STN | St. Nicholas Apartments | 725 St. Nicholas Ave | Manhattan | Affordable | 1996 |

**Table: units** (448 rows)

| unit\_id | bldg\_code | apt | unit\_size | active |
|---|---|---|---|---|
| 1001 | AUD | 201 | Studio | 1 |
| 1002 | AUD | 202 | Studio | 1 |
| 1003 | AUD | 203 | Studio | 1 |
| 1004 | AUD | 204 | Studio | 1 |
| 1005 | AUD | 205 | Studio | 1 |
| 1006 | AUD | 206 | Studio | 1 |
| 1007 | AUD | 207 | Studio | 1 |
| 1008 | AUD | 208 | Studio | 1 |
| 1009 | AUD | 209 | Studio | 1 |
| 1010 | AUD | 210 | Studio | 1 |
| 1011 | AUD | 301 | Studio | 1 |
| 1012 | AUD | 302 | Studio | 1 |
| 1013 | AUD | 303 | Studio | 1 |
| 1014 | AUD | 304 | Studio | 1 |
| 1015 | AUD | 305 | Studio | 1 |

… (433 more rows in the original file)

**Table: trades** (9 rows)

| trade\_code | name |
|---|---|
| SUP | Super |
| JAN | Porters |
| GEN | General maintenance |
| PLB | Plumbing |
| ELE | Electrical |
| PNT | Paint |
| FLR | Floors |
| HVC | Heat / boiler |
| EXT | Exterminator |

**Table: crews** (25 rows)

| crew\_code | name | trade\_code | active |
|---|---|---|---|
| SUP-AUD | Super, Audubon House | SUP | 1 |
| SUP-BRD | Super, Bradhurst Court | SUP | 1 |
| SUP-CON | Super, Convent Hill House | SUP | 1 |
| SUP-EDG | Super, Edgecombe Terrace | SUP | 1 |
| SUP-GER | Super, Gerard Residence | SUP | 1 |
| SUP-HAM | Super, Hamilton Place | SUP | 1 |
| SUP-JER | Super, Jerome Avenue Homes | SUP | 1 |
| SUP-OGD | Super, Ogden Residence | SUP | 1 |
| SUP-STN | Super, St. Nicholas Apartments | SUP | 1 |
| JAN-N | Porters, Manhattan | JAN | 1 |
| JAN-BX | Porters, Bronx | JAN | 1 |
| GEN-1 | Maintenance crew 1 | GEN | 1 |
| GEN-2 | Maintenance crew 2 | GEN | 1 |
| GEN-3 | Maintenance crew 3 (Bronx) | GEN | 1 |
| PLB-1 | Plumber | PLB | 1 |

… (10 more rows in the original file)

**Table: default\_crews** (81 rows)

| bldg\_code | trade\_code | crew\_code |
|---|---|---|
| AUD | SUP | SUP-AUD |
| AUD | JAN | JAN-N |
| AUD | GEN | GEN-1 |
| AUD | PLB | PLB-1 |
| AUD | ELE | ELE-1 |
| AUD | PNT | PNT-1 |
| AUD | FLR | FLR-1 |
| AUD | HVC | HVC-1 |
| AUD | EXT | X-PEST |
| BRD | SUP | SUP-BRD |
| BRD | JAN | JAN-N |
| BRD | GEN | GEN-2 |
| BRD | PLB | PLB-1 |
| BRD | ELE | ELE-1 |
| BRD | PNT | PNT-2 |

… (66 more rows in the original file)

**Table: priorities** (4 rows)

| priority | label | target\_days |
|---|---|---|
| 1 | Emergency | 1 |
| 2 | Urgent | 3 |
| 3 | Routine | 10 |
| 4 | Can wait | 30 |

**Table: holidays** (19 rows)

| holiday\_on | name |
|---|---|
| 2025-07-04 | Independence Day |
| 2025-09-01 | Labor Day |
| 2025-10-13 | Columbus / Indigenous Peoples Day |
| 2025-11-11 | Veterans Day |
| 2025-11-27 | Thanksgiving |
| 2025-11-28 | Day after Thanksgiving |
| 2025-12-25 | Christmas |
| 2026-01-01 | New Year's Day |
| 2026-01-19 | Martin Luther King Jr. Day |
| 2026-02-16 | Presidents' Day |
| 2026-05-25 | Memorial Day |
| 2026-06-19 | Juneteenth |
| 2026-07-03 | Independence Day (observed) |
| 2026-09-07 | Labor Day |
| 2026-10-12 | Columbus / Indigenous Peoples Day |

… (4 more rows in the original file)

**Table: pm\_schedules** (49 rows)

| pm\_id | bldg\_code | location | trade\_code | crew\_code | description | every\_days | lead\_days | next\_due | active |
|---|---|---|---|---|---|---|---|---|---|
| 1 | AUD | Boiler rm | HVC | HVC-1 | Monthly boiler check, log readings | 30 | 7 | 2026-01-27 | 1 |
| 2 | AUD | Common areas | EXT | X-PEST | Monthly exterminator visit | 30 | 5 | 2026-01-29 | 1 |
| 3 | AUD | Roof | SUP | SUP-AUD | Check roof drains and gutters | 60 | 7 | 2026-01-27 | 1 |
| 4 | AUD | Whole bldg | ELE | ELE-1 | Test hall and stair emergency lights | 90 | 10 | 2026-02-05 | 1 |
| 5 | AUD | Basement | PLB | PLB-1 | Sump and house pump check | 90 | 10 | 2026-01-28 | 1 |
| 6 | BRD | Boiler rm | HVC | HVC-1 | Monthly boiler check, log readings | 30 | 7 | 2026-02-01 | 1 |
| 7 | BRD | Common areas | EXT | X-PEST | Monthly exterminator visit | 30 | 5 | 2026-01-21 | 1 |
| 8 | BRD | Roof | SUP | SUP-BRD | Check roof drains and gutters | 60 | 7 | 2026-02-15 | 1 |
| 9 | BRD | Whole bldg | ELE | ELE-1 | Test hall and stair emergency lights | 90 | 10 | 2026-03-04 | 1 |
| 10 | BRD | Basement | PLB | PLB-1 | Sump and house pump check | 90 | 10 | 2026-03-05 | 1 |
| 11 | CON | Boiler rm | HVC | HVC-1 | Monthly boiler check, log readings | 30 | 7 | 2026-01-30 | 1 |
| 12 | CON | Common areas | EXT | X-PEST | Monthly exterminator visit | 30 | 5 | 2026-02-07 | 1 |
| 13 | CON | Roof | SUP | SUP-CON | Check roof drains and gutters | 60 | 7 | 2026-02-08 | 1 |
| 14 | CON | Whole bldg | ELE | ELE-1 | Test hall and stair emergency lights | 90 | 10 | 2026-03-06 | 1 |
| 15 | CON | Basement | PLB | PLB-1 | Sump and house pump check | 90 | 10 | 2026-02-12 | 1 |

… (34 more rows in the original file)

**Table: work\_orders** (1,603 rows)

| wo\_no | wo\_type | bldg\_code | unit\_id | location | trade\_code | crew\_code | priority | description | opened\_on | opened\_by | due\_on | status | closed\_on | labor\_hours | material\_cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 48211 | PM | GER |   | Whole bldg | ELE | ELE-1 | 3 | Test hall and stair emergency lights | 2025-07-01 | nightly | 2025-07-09 | C | 2025-07-14 | 1 |   |
| 48212 | REP | HAM |   | Front entry | GEN | GEN-2 | 1 | Entry door not locking | 2025-07-01 | super | 2025-07-02 | C | 2025-07-01 | 1 | 72.74 |
| 48213 | REP | AUD |   | Stair B | ELE | ELE-1 | 2 | Stair light out, 3rd fl | 2025-07-01 | super | 2025-07-04 | C | 2025-07-03 | 1 | 9.43 |
| 48214 | REP | BRD | 1075 |   | ELE | ELE-1 | 3 | Outlet dead, living rm | 2025-07-01 | super | 2025-07-11 | C | 2025-07-07 | 0.5 | 21.3 |
| 48215 | REP | GER | 1208 |   | ELE | ELE-1 | 1 | Outlet sparking, kitchen | 2025-07-01 | frontdesk | 2025-07-02 | C | 2025-07-02 | 2.5 | 50.84 |
| 48216 | REP | AUD | 1008 |   | GEN | GEN-1 | 3 | Kit cabinet door off hinge | 2025-07-01 | frontdesk | 2025-07-11 | C | 2025-07-11 | 1 |   |
| 48217 | REP | CON | 1166 |   | ELE | ELE-1 | 4 | Stove hood light out | 2025-07-01 | frontdesk | 2025-07-31 | C | 2025-07-08 | 2.5 | 35.07 |
| 48218 | REP | CON | 1139 |   | PLB | PLB-1 | 2 | Toilet clogged | 2025-07-01 | portal | 2025-07-04 | C | 2025-07-03 | 2 |   |
| 48219 | REP | STN | 1428 |   | PLB | PLB-1 | 2 | Leak under kit sink | 2025-07-01 | portal | 2025-07-04 | C | 2025-07-07 | 1 | 40.44 |
| 48220 | REP | JER | 1329 |   | GEN | GEN-3 | 2 | Apt door not latching | 2025-07-01 | portal | 2025-07-04 | C | 2025-07-07 | 1.5 | 79.45 |
| 48221 | REP | AUD |   | Front entry | GEN | SUP-AUD | 1 | Entry door not locking | 2025-07-01 | frontdesk | 2025-07-02 | C | 2025-07-01 | 1.5 |   |
| 48222 | REP | JER | 1305 |   | PNT | PNT-2 | 4 | Touch-up hallway wall | 2025-07-01 | frontdesk | 2025-07-31 | C | 2025-08-05 | 3 | 22.05 |
| 48223 | REP | EDG | 1196 |   | GEN | GEN-1 | 2 | Apt door not latching | 2025-07-01 | frontdesk | 2025-07-04 | C | 2025-07-02 | 0.5 | 42.34 |
| 48224 | REP | STN | 1438 |   | PNT | PNT-1 | 3 | Patch and paint after leak | 2025-07-01 | portal | 2025-07-11 | C | 2025-07-07 | 1 | 58.96 |
| 48225 | REP | BRD | 1081 |   | FLR | X-FLOOR | 3 | Floor tile lifting, kitchen | 2025-07-01 | super | 2025-07-11 | C | 2025-07-14 | 0.5 | 44.36 |

… (1,588 more rows and more columns in the original file)

**Table: job\_log** (181 rows)

| log\_id | run\_for | job | detail | logged\_at |
|---|---|---|---|---|
| 1 | 2025-07-16 | pm\_generate | 0 work order(s) | 2025-07-16 05:00:03 |
| 2 | 2025-07-17 | pm\_generate | 1 work order(s) | 2025-07-17 05:00:02 |
| 3 | 2025-07-18 | pm\_generate | 1 work order(s) | 2025-07-18 05:00:03 |
| 4 | 2025-07-19 | pm\_generate | 0 work order(s) | 2025-07-19 05:00:06 |
| 5 | 2025-07-20 | pm\_generate | 2 work order(s) | 2025-07-20 05:00:04 |
| 6 | 2025-07-21 | pm\_generate | 0 work order(s) | 2025-07-21 05:00:03 |
| 7 | 2025-07-22 | pm\_generate | 2 work order(s) | 2025-07-22 05:00:06 |
| 8 | 2025-07-23 | pm\_generate | 1 work order(s) | 2025-07-23 05:00:04 |
| 9 | 2025-07-24 | pm\_generate | 4 work order(s) | 2025-07-24 05:00:02 |
| 10 | 2025-07-25 | pm\_generate | 0 work order(s) | 2025-07-25 05:00:03 |
| 11 | 2025-07-26 | pm\_generate | 0 work order(s) | 2025-07-26 05:00:02 |
| 12 | 2025-07-27 | pm\_generate | 1 work order(s) | 2025-07-27 05:00:06 |
| 13 | 2025-07-28 | pm\_generate | 1 work order(s) | 2025-07-28 05:00:04 |
| 14 | 2025-07-29 | pm\_generate | 1 work order(s) | 2025-07-29 05:00:05 |
| 15 | 2025-07-30 | pm\_generate | 1 work order(s) | 2025-07-30 05:00:05 |

… (166 more rows in the original file)
