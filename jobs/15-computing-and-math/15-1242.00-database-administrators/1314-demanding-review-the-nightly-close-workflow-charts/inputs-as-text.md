# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BR-0261\_Nightly\_Close\_Requirements.docx

[Open the file](inputs/BR-0261_Nightly_Close_Requirements.docx) · Word document, 39 KB

| **Document**            | BR-0261, version 1.2                                                                           |
|-------------------------|------------------------------------------------------------------------------------------------|
| **Prepared by**         | Scott Sandoval, Programmer Analyst, IT                                                         |
| **Approved 04/28/2026** | Ashley Cook (Controller), Nancy Wong (Returns and Dock), Bruce Washington (Counter Operations) |
| **System**              | RentalDB on BCR-SQL01; sites North Hollywood (NHW), Santa Clarita (SCV), San Pedro (SPD)       |

#### 1. Why we are doing this

The nightly close has run at 23:30 since 2014. It posts the day's returns, bills the day's rental and refreshes the availability calendar for anything that moved. A lot of our night-shoot customers wrap and drop between midnight and 02:00, and those returns sit until the next night. The gear is on the shelf but the system says it is still out. Moving the close to 02:00 picks those returns up the same night. While we are in there, late items, loss and damage and credit holds, which Accounting does by hand every morning, become part of the job.

#### 2. Terms

- **Business date.** The calendar day being closed. Thursday's close closes Thursday, whatever the clock says when it runs.

- **Line.** One serialized item on one order. Bulk items are not in scope.

- **On rent.** From the time the item is checked out at the counter until the time the dock scans it back in.

- **Turnaround.** An item that comes back and goes out again on another order before the close has run. The counter can do this as soon as the dock has scanned the item in. Happens every day.

- **Rental week.** Sunday through Saturday.

#### 3. Rental billing

| **No.** | **Rule**                                                                                                               | **Asked for by** |
|---------|------------------------------------------------------------------------------------------------------------------------|------------------|
| **B-1** | A line bills one day rate for every calendar day it is on rent, weekends and holidays included, subject to B-2 to B-4. | Accounting       |
| **B-2** | Pickup day bills if the item left before 15:00. If it left at 15:00 or later, the first billable day is the next day.  | Accounting       |
| **B-3** | Return day bills if the dock scanned the item in at 10:00 or later. Scanned in before 10:00, the return day is free.   | Accounting       |
| **B-4** | No line bills more than the DaysPerWeek on its order in any one rental week.                                           | Accounting       |
| **B-5** | Day amount is DayRate less DiscPct, rounded to the cent.                                                               | Accounting       |
| **B-6** | A late item stays on rent and keeps billing until it is scanned in or billed as loss and damage.                       | Accounting       |
| **B-7** | One DAY charge per line per business date, never two. The charge carries the business date.                            | Accounting       |

#### 4. Returns

| **No.** | **Rule**                                                                                                                                                            | **Asked for by** |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| **R-1** | Every scan taken before the 02:00 start posts in that night's close. Scans after that belong to the next night.                                                     | Returns          |
| **R-2** | A return posts to the order the item came back from.                                                                                                                | Returns          |
| **R-3** | Scans that do not match anything go on a reject list for the dock lead in the morning. Second reads of the same item (the QC bench re-scans some) can go there too. | Returns          |
| **R-4** | Condition DM sends the item to QC. It does not go back on the shelf.                                                                                                | Returns          |

#### 5. Late items, loss and damage

| **No.** | **Rule**                                                                                                                                                                                     | **Asked for by** |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| **L-1** | An item is late if it has not been scanned in by 10:00 on the day after it was due. The close picks up everything due back before the business date and still out, and queues a late notice. | Counter          |
| **L-2** | At 14 full days past the due date, counted to the business date, the item is billed as L&D at replacement cost. That is on top of the rental through that day.                               | Accounting       |
| **L-3** | A late item counts as out on the counter screens, in availability and on the web portal until it is back.                                                                                    | Counter          |

#### 6. Balances and credit

| **No.** | **Rule**                                                                                                                                 | **Asked for by** |
|---------|------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| **C-1** | Customer.OpenBalance is the running balance the counter sees. Every charge is in it once, whoever or whatever made the charge.           | Accounting       |
| **C-2** | Once the night's charges are in, any customer charged that night whose balance is over the credit limit goes on hold, reason OVER LIMIT. | Accounting       |
| **C-3** | Only Accounting takes a hold off, whatever the reason for it.                                                                            | Accounting       |

#### 7. Running it

| **No.** | **Rule**                                                                                                             | **Asked for by** |
|---------|----------------------------------------------------------------------------------------------------------------------|------------------|
| **O-1** | Starts 02:00, seven nights a week, unattended.                                                                       | IT               |
| **O-2** | All or nothing. If any part of the close fails, none of that night stays posted.                                     | Accounting       |
| **O-3** | The dock and the counter work all night. No handheld or counter screen may time out because the close is running.    | Returns          |
| **O-4** | Availability is current before the 03:15 web feed.                                                                   | Counter          |
| **O-5** | Pick tickets print at 04:00 with that night's holds applied. Trucks start loading at 04:30. This time does not move. | Counter          |
| **O-6** | The night's charges are in the 03:30 AR export.                                                                      | Accounting       |
| **O-7** | If the close has to be run again, nobody gets billed twice.                                                          | Accounting       |

#### 8. Volumes

June is an ordinary month. August through October runs about 1.6 times June on returns and open lines. The availability calendar is the same size all year: every equipment type, every site, 180 days.

#### 9. Parked

- Sub-rented gear from other houses: stays in the sub-rental spreadsheet for now. (B. Washington, 04/21)

- Delivery charges on late pickups: phase 2. (A. Cook, 04/21)

- Text message late notices: phase 2, e-mail only for go-live. (N. Wong, 04/24)

#### Revision history

| **Version** | **Date**   | **Change**                               |
|-------------|------------|------------------------------------------|
| **1.0**     | 04/14/2026 | First draft                              |
| **1.1**     | 04/22/2026 | Added section 5, L&D at 14 days (was 21) |
| **1.2**     | 04/28/2026 | O-3 and C-3 added at review. Approved    |

## NightlyClose\_Workflow\_v0.4.pdf

[Open the file](inputs/NightlyClose_Workflow_v0.4.pdf) · PDF, 21 KB

```
--- page 1 of 8 ---
NC-00   Overview
Barham Cine Rentals, Inc.
Nightly Close / RentalDB
Drawn by
S. Sandoval
Date
06/10/2026
Version
0.4 for review
Sheet
1 of 8
Start: SQL Agent job
NIGHTLY_CLOSE, every day
02:00
0.1
BEGIN TRAN
0.2
NC-01
Load return scans
0.3
NC-02
Post returns
0.4
NC-03
Accrue rental
0.5
NC-04
Late and loss
0.6
NC-05
Balances and credit hold
0.7
NC-06
Rebuild availability
0.8
Mark scans done: every
ScanStaging row with
ProcessedFlag = N is set to Y
0.9
COMMIT TRAN
0.10
Write BatchLog row: run OK,
start and end time
0.11
End
0.12
NC-07
Error and restart
SQL error in any box, on any page
Runs unattended. Replaces the 23:30 LEGACY_CLOSE job, which comes off the schedule the
day this goes live. Same database, same tables, plus #Scan (work table), ScanReject, MailQueue
and BatchLog.
Row work is one row at a time through a cursor unless the box says otherwise.
Key
Start / end
Step
Decision
See other sheet
Off-page connector
Transaction statement

--- page 2 of 8 ---
NC-01   Load return scans
Barham Cine Rentals, Inc.
Nightly Close / RentalDB
Drawn by
S. Sandoval
Date
06/10/2026
Version
0.4 for review
Sheet
2 of 8
From NC-00
BEGIN TRAN
1.1
Copy ScanStaging rows with
ProcessedFlag = N into #Scan, in
ScanID order
1.2
Another row in #Scan?
1.3
COMMIT TRAN
1.8
To NC-02
Look up the item in Asset by
barcode
1.4
Item found?
1.5
Write ScanReject: UNKNOWN
BARCODE
1.6
Keep AssetID on the #Scan row
1.7
No
Yes
No
Yes
Serialized items only. Bulk (cable, stands, expendables) stays in the counter module and is not part of this job.
The dock keeps scanning while we run. ScanID is the identity on ScanStaging.

--- page 3 of 8 ---
NC-02   Post returns
Barham Cine Rentals, Inc.
Nightly Close / RentalDB
Drawn by
S. Sandoval
Date
06/10/2026
Version
0.4 for review
Sheet
3 of 8
From NC-01
BEGIN TRAN
2.1
Another #Scan row with an
AssetID?
2.2
COMMIT TRAN
2.12
To NC-03
Get the item's open order line: OrderLine for
this AssetID, status OUT. If there is more
than one take the most recent
CheckedOutAt
2.3
Line found?
2.4
Write ScanReject: NO OPEN
LINE
2.5
Condition code on the
scan OK?
2.6
Asset: status IN
2.7
Asset: status QC
2.8
Asset: site = dock site, current
order line blank, last move =
now
2.8a
OrderLine: status RET,
ReturnedAt = now
2.9
Any line on this order still
OUT?
2.10
RentalOrder: status CLS
2.11
No
Yes
No
Yes
Yes
No
No
Yes

--- page 4 of 8 ---
NC-03   Accrue rental
Barham Cine Rentals, Inc.
Nightly Close / RentalDB
Drawn by
S. Sandoval
Date
06/10/2026
Version
0.4 for review
Sheet
4 of 8
From NC-02
BEGIN TRAN
3.1
Open cursor: every OrderLine
with status OUT, with its
RentalOrder
3.2
Another line?
3.3
COMMIT TRAN
3.9
To NC-04
DaysBilledThisWk less than
DaysPerWeek on the order?
3.4
Week is full. No charge
3.5
Amount = DayRate less
DiscPct, rounded to cents
3.6
Insert Charge: type DAY, the line's order
and customer, ChargeDate = today,
CreatedBy = NCLOSE
3.7
OrderLine: add 1 to
DaysBilledThisWk
3.8
No
Yes
No
Yes
Today is the system date (GETDATE) in this box and everywhere else in the set.
DaysBilledThisWk is cleared by the weekly job, nothing to do here.

--- page 5 of 8 ---
NC-04   Late and loss
Barham Cine Rentals, Inc.
Nightly Close / RentalDB
Drawn by
S. Sandoval
Date
06/10/2026
Version
0.4 for review
Sheet
5 of 8
From NC-03
BEGIN TRAN
4.1
Open cursor: every OrderLine with
status OUT and DueBackAt
before now
4.2
Another line?
4.3
COMMIT TRAN
4.11
To NC-05
Days past due = today minus
the due back date
4.4
14 days or more?
4.5
Insert Charge: type LND, amount =
ReplacementCost from EquipType,
ChargeDate = today, CreatedBy =
NCLOSE
4.6
Asset: status LOST
4.7
OrderLine: status LND
4.8
OrderLine: status LATE
4.9
Insert MailQueue: late notice to
the order's contact
4.10
No
Yes
Yes
No
LATE is the new line status that went in with CR-2217 on 05/19. Nothing sets it today. L&D = loss and damage.

--- page 6 of 8 ---
NC-05   Balances and credit hold
Barham Cine Rentals, Inc.
Nightly Close / RentalDB
Drawn by
S. Sandoval
Date
06/10/2026
Version
0.4 for review
Sheet
6 of 8
From NC-04
BEGIN TRAN
5.1
Total tonight's charges by customer:
Charge rows with ChargeDate = today
and CreatedBy = NCLOSE
5.2
Another customer in the
total?
5.3
COMMIT TRAN
5.8
To NC-06
Customer: OpenBalance =
OpenBalance + tonight's total
5.4
OpenBalance over
CreditLimit?
5.5
Customer: CreditHold = 1,
HoldReason = OVER LIMIT
5.6
Customer: CreditHold = 0,
HoldReason blank
5.7
No
Yes
Yes
No
Pick tickets at 04:00 leave out any customer with CreditHold = 1, so this page has to be right before then.

--- page 7 of 8 ---
NC-06   Rebuild availability
Barham Cine Rentals, Inc.
Nightly Close / RentalDB
Drawn by
S. Sandoval
Date
06/10/2026
Version
0.4 for review
Sheet
7 of 8
From NC-05
BEGIN TRAN
6.1
Another equipment
type?
6.2
Another site?
6.3
Another day? (today through
today + 179)
6.4
COMMIT TRAN
6.13
Back to NC-00
Owned = count of Asset for type
and site, status not LOST
6.5
Out = count of OrderLine, status OUT, due
back on or after this day. Past-due lines count
as out every day
6.6
Reserved = count of OrderLine, status
RES, pickup and due dates cover this day
6.7
Delete the AvailabilityCalendar row
for type, site, day
6.8
Insert the new row: Available = Owned
less Out less Reserved
6.9
Yes
Yes
Yes
No
No
No
3,480 types x 3 sites x 180 days. The calendar on the web portal reads this table, so it always
has all 180 days in it.

--- page 8 of 8 ---
NC-07   Error and restart
Barham Cine Rentals, Inc.
Nightly Close / RentalDB
Drawn by
S. Sandoval
Date
06/10/2026
Version
0.4 for review
Sheet
8 of 8
Any box, any page
Catch the error: number,
message, page (NC-nn)
7.1
ROLLBACK TRAN
(undo the failed page)
7.2
Insert BatchLog: page, error
number, message
7.3
Fewer than 3 retries so far
on this page?
7.4
Wait 30 seconds
7.5
Back to the top of the failed
page
E-mail the DBA on call
7.6
On to the next page on NC-00
Yes
No
Covers deadlocks and timeouts as well: the page just goes again.
If the whole job dies (server restart and so on), whoever is on call starts it again from the top of NC-00.
One bad page does not stop the others, so the counter still gets its pick tickets.
```

## Prototype\_timings\_2026-06-09.eml

[Open the file](inputs/Prototype_timings_2026-06-09.eml) · email, 2 KB

```
From: Scott Sandoval <s.sandoval@barhamcinerentals.com>
To: DBA <dba@barhamcinerentals.com>
Cc: Frank Abebe <f.abebe@barhamcinerentals.com>
Date: Tue, 09 Jun 2026 17:42:08 -0700
Subject: Nightly Close prototype timings

Hi,

Frank and I ran a throwaway version of each page on TEST-SQL02 today so there are
some numbers to go with the charts. Restored copy of production from Sunday, same
hardware as BCR-SQL01, nobody else on it. Input was Wednesday June 3's scans.
Each page was run by itself and committed before we started the next one. Timings
only, I haven't compared the results to anything yet.

Page    What one pass is               Passes    Elapsed (s)   Log used (MB)  Log reserved (MB)
NC-01   scan row                        1,388         9.7            0.6            0.4
NC-02   scan row with an item           1,379        33.1            4.8            3.9
NC-03   open order line                 3,512        73.8            6.1            4.7
NC-04   past due line                     352         5.6            1.0            0.8
NC-05   customer                          176         5.5            0.2            0.1
NC-06   type / site / day             104,400       640.0          412.6          398.0

Log figures are database_transaction_log_bytes_used and
database_transaction_log_bytes_reserved from sys.dm_tran_database_transactions,
read just before the commit.

For NC-06 I only did North Hollywood and 30 days, all 3,480 types, because it was
getting late. Log was around 400 MB and the file can go to 8 GB so I don't see a
space problem there.

Charts should be in your inbox tomorrow.

Scott

--
Scott Sandoval
Programmer Analyst, IT
Barham Cine Rentals, Inc.
North Hollywood / Santa Clarita / San Pedro
```

## RentalDB\_environment\_and\_jobs.xlsx

[Open the file](inputs/RentalDB_environment_and_jobs.xlsx) · Excel workbook, 15 KB

**Sheet: Server and DB**

| BCR-SQL01 / RentalDB, captured 2026-06-12 09:30 |   |   |
|---|---|---|
| Item | Value | Note |
| Version | SQL Server 2019 Standard Edition, 15.0 CU | Same build on TEST-SQL02 |
| Server | 8 cores, 128 GB RAM, Pacific time |   |
| Recovery model | FULL |   |
| READ\_COMMITTED\_SNAPSHOT | OFF |   |
| ALLOW\_SNAPSHOT\_ISOLATION | OFF |   |
| Default isolation level | READ COMMITTED | Counter app, dock handhelds and all job procs use the default |
| user options | 0 |   |
| RentalDB\_data | D: 186,400 MB used of 400,000 MB volume | Autogrow 1,024 MB |
| RentalDB\_log | L: current size 4,096 MB, maxsize 8,192 MB, autogrow 512 MB | L: is a 10 GB volume with nothing else on it |
| Log use, normal night | Under 3% between log backups |   |
| Log backups | Every 15 minutes | Shipped to BCR-SQLDR in the Phoenix colo, restored on arrival |
| Recovery point promised to the insurer | 15 minutes | Cyber policy renewal, 01/2026 |
| tempdb | 8 files, 4,096 MB each, T: volume 60 GB |   |
| Counter app command timeout | 30 seconds | No retry. Clerk gets an error and keys it again |
| Dock handheld command timeout | 30 seconds | Scan is lost if the insert fails. Dock re-scans |

**Sheet: Tables**

| Row counts and size, RentalDB, 2026-06-12 |   |   |
|---|---|---|
| Table | Rows | MB incl. indexes |
| Asset | 19849 | 9 |
| AvailabilityCalendar | 1879200 | 402 |
| Charge | 6214880 | 1490 |
| Customer | 412 | 1 |
| EquipType | 3480 | 1 |
| OrderLine | 2907413 | 812 |
| OrderLineHist | 11863204 | 1720 |
| RentalOrder | 117904 | 31 |
| ScanStaging | 1502266 | 188 |
| Site | 3 | 1 |
| ScanReject | 0 | 0 |
| MailQueue | 0 | 0 |
| BatchLog | 0 | 0 |

**Sheet: Job schedule**

| SQL Agent schedule, BCR-SQL01. All jobs are time-triggered; none waits for another |   |   |   |   |
|---|---|---|---|---|
| Job | Schedule | Runs | Purpose | Usual duration |
| WK\_RESET | Sunday 00:15 | usp\_WeekReset | Clears DaysBilledThisWk on open lines | Under 1 min |
| NIGHTLY\_CLOSE | Daily 02:00 | (new) | Not live. Replaces LEGACY\_CLOSE | See charts |
| WEB\_AVAIL\_FEED | Daily 03:15 | usp\_WebAvailFeed | Pushes availability to the web portal | 5 to 7 min |
| AR\_EXPORT | Daily 03:30 | usp\_ARExport | Charge file to the accounting system | Under 1 min |
| PICK\_TICKETS | Daily 04:00 | usp\_PickTickets | Prints at all three sites | 2 to 3 min |
| AVAIL\_FULL\_SUNDAY | Sunday 05:00 | usp\_AvailFullRebuild | Full refresh of AvailabilityCalendar | About 21 min |
| CHECKDB | Sunday 07:00 | DBCC CHECKDB |   | About 35 min |
| INDEX\_MAINT | Saturday 21:00 | Maintenance solution, reorganize only |   | 25 to 40 min |
| DIFF\_BACKUP | Daily 22:15 | Differential backup | Full backup Sunday 09:00 | 8 to 12 min |
| LEGACY\_CLOSE | Daily 23:30 | Compiled program, vendor gone | To be switched off at go-live | 15 to 19 min |
| LOG\_BACKUP | Every 15 min | Log backup and ship |   | Seconds |

**Sheet: Job history**

| SQL Agent history, 2026-05-15 to 2026-06-12 (LOG\_BACKUP left out) |   |   |   |   |
|---|---|---|---|---|
| Job | Started | Duration, seconds | Rows reported | Outcome |
| WEB\_AVAIL\_FEED | 2026-05-15 03:15 | 346 | 1879200 | Succeeded |
| AR\_EXPORT | 2026-05-15 03:30 | 20 | 2552 | Succeeded |
| PICK\_TICKETS | 2026-05-15 04:00 | 136 |   | Succeeded |
| DIFF\_BACKUP | 2026-05-15 22:15 | 632 |   | Succeeded |
| LEGACY\_CLOSE | 2026-05-15 23:30 | 942 | 1493 | Succeeded |
| WEB\_AVAIL\_FEED | 2026-05-16 03:15 | 385 | 1879200 | Succeeded |
| AR\_EXPORT | 2026-05-16 03:30 | 14 | 3026 | Succeeded |
| PICK\_TICKETS | 2026-05-16 04:00 | 119 |   | Succeeded |
| INDEX\_MAINT | 2026-05-16 21:00 | 1676 |   | Succeeded |
| DIFF\_BACKUP | 2026-05-16 22:15 | 619 |   | Succeeded |
| LEGACY\_CLOSE | 2026-05-16 23:30 | 951 | 1607 | Succeeded |
| WK\_RESET | 2026-05-17 00:15 | 22 | 3089 | Succeeded |
| WEB\_AVAIL\_FEED | 2026-05-17 03:15 | 375 | 1879200 | Succeeded |
| AR\_EXPORT | 2026-05-17 03:30 | 31 | 3147 | Succeeded |
| PICK\_TICKETS | 2026-05-17 04:00 | 131 |   | Succeeded |
| AVAIL\_FULL\_SUNDAY | 2026-05-17 05:00 | 1256 | 1879200 | Succeeded |
| CHECKDB | 2026-05-17 07:00 | 2040 |   | Succeeded |
| DIFF\_BACKUP | 2026-05-17 22:15 | 668 |   | Succeeded |
| LEGACY\_CLOSE | 2026-05-17 23:30 | 1057 | 1466 | Succeeded |
| WEB\_AVAIL\_FEED | 2026-05-18 03:15 | 373 | 1879200 | Succeeded |
| AR\_EXPORT | 2026-05-18 03:30 | 36 | 1539 | Succeeded |
| PICK\_TICKETS | 2026-05-18 04:00 | 131 |   | Succeeded |
| DIFF\_BACKUP | 2026-05-18 22:15 | 574 |   | Succeeded |
| LEGACY\_CLOSE | 2026-05-18 23:30 | 929 | 1615 | Succeeded |
| WEB\_AVAIL\_FEED | 2026-05-19 03:15 | 364 | 1879200 | Succeeded |
| AR\_EXPORT | 2026-05-19 03:30 | 17 | 2431 | Succeeded |
| PICK\_TICKETS | 2026-05-19 04:00 | 146 |   | Succeeded |
| DIFF\_BACKUP | 2026-05-19 22:15 | 688 |   | Succeeded |
| LEGACY\_CLOSE | 2026-05-19 23:30 | 994 | 1462 | Succeeded |
| WEB\_AVAIL\_FEED | 2026-05-20 03:15 | 312 | 1879200 | Succeeded |
| AR\_EXPORT | 2026-05-20 03:30 | 38 | 3140 | Succeeded |
| PICK\_TICKETS | 2026-05-20 04:00 | 156 |   | Succeeded |
| DIFF\_BACKUP | 2026-05-20 22:15 | 553 |   | Succeeded |
| LEGACY\_CLOSE | 2026-05-20 23:30 | 1025 | 1292 | Succeeded |
| WEB\_AVAIL\_FEED | 2026-05-21 03:15 | 399 | 1879200 | Succeeded |
| AR\_EXPORT | 2026-05-21 03:30 | 14 | 2491 | Succeeded |
| PICK\_TICKETS | 2026-05-21 04:00 | 121 |   | Succeeded |
| DIFF\_BACKUP | 2026-05-21 22:15 | 651 |   | Succeeded |
| LEGACY\_CLOSE | 2026-05-21 23:30 | 996 | 1200 | Succeeded |
| WEB\_AVAIL\_FEED | 2026-05-22 03:15 | 320 | 1879200 | Succeeded |
| AR\_EXPORT | 2026-05-22 03:30 | 32 | 2612 | Succeeded |
| PICK\_TICKETS | 2026-05-22 04:00 | 149 |   | Succeeded |
| DIFF\_BACKUP | 2026-05-22 22:15 | 656 |   | Succeeded |
| LEGACY\_CLOSE | 2026-05-22 23:30 | 1072 | 1421 | Succeeded |
| WEB\_AVAIL\_FEED | 2026-05-23 03:15 | 323 | 1879200 | Succeeded |
| AR\_EXPORT | 2026-05-23 03:30 | 16 | 2655 | Succeeded |
| PICK\_TICKETS | 2026-05-23 04:00 | 171 |   | Succeeded |
| INDEX\_MAINT | 2026-05-23 21:00 | 1861 |   | Succeeded |
| DIFF\_BACKUP | 2026-05-23 22:15 | 637 |   | Succeeded |
| LEGACY\_CLOSE | 2026-05-23 23:30 | 1108 | 1180 | Succeeded |
| WK\_RESET | 2026-05-24 00:15 | 19 | 3242 | Succeeded |
| WEB\_AVAIL\_FEED | 2026-05-24 03:15 | 306 | 1879200 | Succeeded |
| AR\_EXPORT | 2026-05-24 03:30 | 35 | 2595 | Succeeded |
| PICK\_TICKETS | 2026-05-24 04:00 | 125 |   | Succeeded |
| AVAIL\_FULL\_SUNDAY | 2026-05-24 05:00 | 1292 | 1879200 | Succeeded |
| CHECKDB | 2026-05-24 07:00 | 2054 |   | Succeeded |
| DIFF\_BACKUP | 2026-05-24 22:15 | 556 |   | Succeeded |
| LEGACY\_CLOSE | 2026-05-24 23:30 | 946 | 1287 | Succeeded |

… (101 more rows in the original file)

**Sheet: Activity by hour**

| Average per hour, all sites, last 28 days |   |   |   |
|---|---|---|---|
| Hour starting | Items checked out | Items scanned in | Counter screens opened |
| 00:00 | 21 | 34 | 148 |
| 01:00 | 19 | 31 | 138 |
| 02:00 | 16 | 26 | 129 |
| 03:00 | 13 | 19 | 102 |
| 04:00 | 22 | 18 | 164 |
| 05:00 | 71 | 24 | 390 |
| 06:00 | 140 | 66 | 716 |
| 07:00 | 158 | 104 | 843 |
| 08:00 | 121 | 97 | 643 |
| 09:00 | 104 | 62 | 564 |
| 10:00 | 96 | 58 | 512 |
| 11:00 | 88 | 61 | 480 |
| 12:00 | 79 | 57 | 436 |
| 13:00 | 84 | 55 | 454 |
| 14:00 | 102 | 63 | 530 |
| 15:00 | 131 | 70 | 689 |
| 16:00 | 118 | 78 | 624 |
| 17:00 | 87 | 83 | 480 |
| 18:00 | 64 | 76 | 357 |
| 19:00 | 52 | 69 | 309 |
| 20:00 | 41 | 62 | 263 |
| 21:00 | 36 | 55 | 206 |
| 22:00 | 30 | 48 | 161 |
| 23:00 | 24 | 41 | 168 |

## RentalDB\_objects.sql

[Open the file](inputs/RentalDB_objects.sql) · SQL code, 15 KB

```
/*  RentalDB  -  scripted from BCR-SQL01, 2026-06-12 09:41
    Objects touched by the counter, the dock and the nightly jobs.
    Grants, extended properties and unrelated tables left out.
    Compatibility level 150, collation SQL_Latin1_General_CP1_CI_AS            */
USE RentalDB;
GO

/* ---------------------------------------------------------------- tables -- */
CREATE TABLE dbo.Site (
    SiteID            tinyint       NOT NULL CONSTRAINT PK_Site PRIMARY KEY CLUSTERED,
    SiteCode          char(3)       NOT NULL,      -- NHW, SCV, SPD
    SiteName          varchar(40)   NOT NULL
);
GO
CREATE TABLE dbo.EquipType (
    TypeID            int           NOT NULL CONSTRAINT PK_EquipType PRIMARY KEY CLUSTERED,
    Descr             varchar(80)   NOT NULL,
    Category          varchar(6)    NOT NULL,
    ListDayRate       decimal(9,2)  NOT NULL,
    ReplacementCost   decimal(12,2) NOT NULL
);
GO
CREATE TABLE dbo.Customer (
    CustomerID        int           NOT NULL CONSTRAINT PK_Customer PRIMARY KEY CLUSTERED,
    CustName          varchar(80)   NOT NULL,
    Terms             varchar(6)    NOT NULL,
    CreditLimit       decimal(12,2) NOT NULL,
    OpenBalance       decimal(12,2) NOT NULL CONSTRAINT DF_Customer_Bal DEFAULT (0),
    CreditHold        bit           NOT NULL CONSTRAINT DF_Customer_Hold DEFAULT (0),
    HoldReason        varchar(20)   NULL,          -- OVER LIMIT, COI EXPIRED, NSF CHECK, LEGAL
    InsuranceExp      date          NULL
);
GO
CREATE TABLE dbo.RentalOrder (
    OrderID           int           NOT NULL CONSTRAINT PK_RentalOrder PRIMARY KEY CLUSTERED,
    CustomerID        int           NOT NULL CONSTRAINT FK_RentalOrder_Customer REFERENCES dbo.Customer(CustomerID),
    SiteID            tinyint       NOT NULL CONSTRAINT FK_RentalOrder_Site REFERENCES dbo.Site(SiteID),
    JobName           varchar(40)   NULL,
    OrderStatus       char(3)       NOT NULL CONSTRAINT CK_RentalOrder_Status CHECK (OrderStatus IN ('RES','OUT','CLS','CAN')),
    PickupAt          datetime2(0)  NOT NULL,
    DueBackAt         datetime2(0)  NOT NULL,
    DaysPerWeek       tinyint       NOT NULL
);
CREATE INDEX IX_RentalOrder_Customer ON dbo.RentalOrder (CustomerID, OrderStatus);
CREATE INDEX IX_RentalOrder_Pickup   ON dbo.RentalOrder (PickupAt) INCLUDE (OrderStatus, CustomerID, SiteID);
GO
CREATE TABLE dbo.Asset (
    AssetID           int           NOT NULL CONSTRAINT PK_Asset PRIMARY KEY CLUSTERED,
    Barcode           varchar(12)   NOT NULL,
    TypeID            int           NOT NULL CONSTRAINT FK_Asset_Type REFERENCES dbo.EquipType(TypeID),
    SiteID            tinyint       NOT NULL CONSTRAINT FK_Asset_Site REFERENCES dbo.Site(SiteID),
    AssetStatus       varchar(4)    NOT NULL CONSTRAINT CK_Asset_Status CHECK (AssetStatus IN ('IN','OUT','QC','REP','LOST')),
    CurrentOrderLineID int          NULL,
    LastMoveAt        datetime2(0)  NULL
);
CREATE UNIQUE INDEX UX_Asset_Barcode ON dbo.Asset (Barcode);
CREATE INDEX IX_Asset_TypeSite ON dbo.Asset (TypeID, SiteID, AssetStatus);
GO
CREATE TABLE dbo.OrderLine (
    OrderLineID       int IDENTITY(1,1) NOT NULL CONSTRAINT PK_OrderLine PRIMARY KEY CLUSTERED,
    OrderID           int           NOT NULL CONSTRAINT FK_OrderLine_Order REFERENCES dbo.RentalOrder(OrderID),
    TypeID            int           NOT NULL CONSTRAINT FK_OrderLine_Type REFERENCES dbo.EquipType(TypeID),
    AssetID           int           NULL     CONSTRAINT FK_OrderLine_Asset REFERENCES dbo.Asset(AssetID),
    DayRate           decimal(9,2)  NOT NULL,
    DiscPct           decimal(5,2)  NOT NULL CONSTRAINT DF_OrderLine_Disc DEFAULT (0),
    LineStatus        varchar(4)    NOT NULL
        CONSTRAINT CK_OrderLine_Status CHECK (LineStatus IN ('RES','OUT','RET','LND','CAN','LATE')),  -- LATE added 2026-05-19, CR-2217
    CheckedOutAt      datetime2(0)  NULL,
    DueBackAt         datetime2(0)  NOT NULL,
    ReturnedAt        datetime2(0)  NULL,
    DaysBilledThisWk  tinyint       NOT NULL CONSTRAINT DF_OrderLine_Days DEFAULT (0)
);
CREATE INDEX IX_OrderLine_Order  ON dbo.OrderLine (OrderID, LineStatus);
CREATE INDEX IX_OrderLine_Open   ON dbo.OrderLine (AssetID, CheckedOutAt)
       INCLUDE (OrderID, TypeID, DueBackAt, DaysBilledThisWk) WHERE LineStatus = 'OUT';
CREATE INDEX IX_OrderLine_TypeDue ON dbo.OrderLine (TypeID, LineStatus, DueBackAt) INCLUDE (OrderID);
GO
CREATE TABLE dbo.OrderLineHist (
    HistID            bigint IDENTITY(1,1) NOT NULL CONSTRAINT PK_OrderLineHist PRIMARY KEY CLUSTERED,
    OrderLineID       int           NOT NULL,
    OldStatus         varchar(4)    NOT NULL,
    OldDaysBilled     tinyint       NOT NULL,
    OldReturnedAt     datetime2(0)  NULL,
    ChangedAt         datetime2(0)  NOT NULL,
    ChangedBy         nvarchar(128) NOT NULL
);
CREATE INDEX IX_OrderLineHist_Line ON dbo.OrderLineHist (OrderLineID, ChangedAt);
GO
CREATE TABLE dbo.Charge (
    ChargeID          bigint IDENTITY(1,1) NOT NULL CONSTRAINT PK_Charge PRIMARY KEY CLUSTERED,
    OrderLineID       int           NULL     CONSTRAINT FK_Charge_Line REFERENCES dbo.OrderLine(OrderLineID),
    OrderID           int           NOT NULL CONSTRAINT FK_Charge_Order REFERENCES dbo.RentalOrder(OrderID),
    CustomerID        int           NOT NULL CONSTRAINT FK_Charge_Customer REFERENCES dbo.Customer(CustomerID),
    ChargeDate        date          NOT NULL,
    ChargeType        char(3)       NOT NULL,      -- DAY, LND, EXP, ADJ, DLV
    Amount            decimal(12,2) NOT NULL,
    CreatedAt         datetime2(0)  NOT NULL CONSTRAINT DF_Charge_At DEFAULT (SYSDATETIME()),
    CreatedBy         varchar(30)   NOT NULL
);
CREATE INDEX IX_Charge_Date ON dbo.Charge (ChargeDate, ChargeType) INCLUDE (CustomerID, Amount);
CREATE INDEX IX_Charge_Line ON dbo.Charge (OrderLineID, ChargeDate);
GO
CREATE TABLE dbo.ScanStaging (
    ScanID            int IDENTITY(1,1) NOT NULL CONSTRAINT PK_ScanStaging PRIMARY KEY CLUSTERED,
    Barcode           varchar(12)   NOT NULL,
    SiteID            tinyint       NOT NULL,
    DockDoor          varchar(6)    NOT NULL,
    ScannedAt         datetime2(0)  NOT NULL,
    ConditionCode     char(2)       NOT NULL,      -- OK, DM
    HandheldID        varchar(6)    NOT NULL,
    ProcessedFlag     char(1)       NOT NULL CONSTRAINT DF_Scan_Flag DEFAULT ('N')
);
CREATE INDEX IX_Scan_Flag ON dbo.ScanStaging (ProcessedFlag, Barcode);
GO
CREATE TABLE dbo.AvailabilityCalendar (
    TypeID            int           NOT NULL,
    SiteID            tinyint       NOT NULL,
    CalDate           date          NOT NULL,
    QtyOwned          smallint      NOT NULL,
    QtyOut            smallint      NOT NULL,
    QtyReserved       smallint      NOT NULL,
    QtyAvail          smallint      NOT NULL,
    RefreshedAt       datetime2(0)  NOT NULL,
    CONSTRAINT PK_AvailabilityCalendar PRIMARY KEY CLUSTERED (TypeID, SiteID, CalDate)
);
CREATE INDEX IX_Avail_Date ON dbo.AvailabilityCalendar (CalDate, SiteID) INCLUDE (QtyAvail);
CREATE INDEX IX_Avail_Short ON dbo.AvailabilityCalendar (SiteID, CalDate, QtyAvail);
GO
/* new for Nightly Close, created 2026-05-19 with CR-2217, empty */
CREATE TABLE dbo.ScanReject (
    RejectID          int IDENTITY(1,1) NOT NULL CONSTRAINT PK_ScanReject PRIMARY KEY CLUSTERED,
    ScanID            int           NOT NULL,
    Reason            varchar(20)   NOT NULL,
    LoggedAt          datetime2(0)  NOT NULL CONSTRAINT DF_Reject_At DEFAULT (SYSDATETIME())
);
CREATE TABLE dbo.MailQueue (
    MailID            int IDENTITY(1,1) NOT NULL CONSTRAINT PK_MailQueue PRIMARY KEY CLUSTERED,
    OrderLineID       int           NOT NULL,
    Template          varchar(20)   NOT NULL,
    QueuedAt          datetime2(0)  NOT NULL CONSTRAINT DF_Mail_At DEFAULT (SYSDATETIME()),
    SentAt            datetime2(0)  NULL           -- mailer service polls every 60 seconds
);
CREATE TABLE dbo.BatchLog (
    LogID             int IDENTITY(1,1) NOT NULL CONSTRAINT PK_BatchLog PRIMARY KEY CLUSTERED,
    JobName           varchar(30)   NOT NULL,
    PageCode          varchar(6)    NULL,
    StartedAt         datetime2(0)  NULL,
    EndedAt           datetime2(0)  NULL,
    ErrNumber         int           NULL,
    Msg               nvarchar(2000) NULL
);
GO

/* -------------------------------------------------------------- triggers -- */
CREATE TRIGGER dbo.trg_OrderLine_AU ON dbo.OrderLine AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    INSERT dbo.OrderLineHist (OrderLineID, OldStatus, OldDaysBilled, OldReturnedAt, ChangedAt, ChangedBy)
    SELECT d.OrderLineID, d.LineStatus, d.DaysBilledThisWk, d.ReturnedAt, SYSDATETIME(), SUSER_SNAME()
    FROM deleted d;
END
GO
CREATE TRIGGER dbo.trg_Charge_AI ON dbo.Charge AFTER INSERT
AS
BEGIN
    -- 2014-09-03 rl
    SET NOCOUNT ON;
    DECLARE @CustomerID int, @Amount decimal(12,2);
    SELECT @CustomerID = CustomerID, @Amount = Amount FROM inserted;

    UPDATE dbo.Customer
       SET OpenBalance = OpenBalance + @Amount
     WHERE CustomerID = @CustomerID;
END
GO

/* ------------------------------------------------------ dock and counter -- */
CREATE PROCEDURE dbo.usp_DockScan
    @Barcode varchar(12), @SiteID tinyint, @DockDoor varchar(6), @ConditionCode char(2), @HandheldID varchar(6)
AS
BEGIN
    SET NOCOUNT ON;
    INSERT dbo.ScanStaging (Barcode, SiteID, DockDoor, ScannedAt, ConditionCode, HandheldID)
    VALUES (@Barcode, @SiteID, @DockDoor, SYSDATETIME(), @ConditionCode, @HandheldID);
END
GO
CREATE PROCEDURE dbo.usp_CheckoutLine
    @OrderID int, @Barcode varchar(12), @DayRate decimal(9,2), @DiscPct decimal(5,2), @NewLineID int OUTPUT
AS
BEGIN
    SET NOCOUNT ON; SET XACT_ABORT ON;
    DECLARE @AssetID int, @TypeID int, @Status varchar(4), @Due datetime2(0);

    SELECT @Due = DueBackAt FROM dbo.RentalOrder WHERE OrderID = @OrderID;

    BEGIN TRAN;
        SELECT @AssetID = AssetID, @TypeID = TypeID, @Status = AssetStatus
        FROM dbo.Asset WHERE Barcode = @Barcode;

        -- OUT is allowed if the dock has already scanned it back in.
        -- The earlier line stays OUT until the close posts the scan.
        IF @Status NOT IN ('IN')
           AND NOT (@Status = 'OUT' AND EXISTS (SELECT 1 FROM dbo.ScanStaging
                                                WHERE Barcode = @Barcode AND ProcessedFlag = 'N'))
        BEGIN
            ROLLBACK; RAISERROR('Item is not available to check out.', 16, 1); RETURN 1;
        END

        INSERT dbo.OrderLine (OrderID, TypeID, AssetID, DayRate, DiscPct, LineStatus, CheckedOutAt, DueBackAt)
        VALUES (@OrderID, @TypeID, @AssetID, @DayRate, @DiscPct, 'OUT', SYSDATETIME(), @Due);
        SET @NewLineID = SCOPE_IDENTITY();

        UPDATE dbo.RentalOrder SET OrderStatus = 'OUT' WHERE OrderID = @OrderID AND OrderStatus = 'RES';

        UPDATE dbo.Asset
           SET AssetStatus = 'OUT', CurrentOrderLineID = @NewLineID, LastMoveAt = SYSDATETIME()
         WHERE AssetID = @AssetID;
    COMMIT;
END
GO
CREATE PROCEDURE dbo.usp_AddCounterCharge            -- expendables, delivery, adjustments: one call per charge
    @OrderID int, @OrderLineID int = NULL, @ChargeType char(3), @Amount decimal(12,2), @User varchar(30)
AS
BEGIN
    SET NOCOUNT ON;
    INSERT dbo.Charge (OrderLineID, OrderID, CustomerID, ChargeDate, ChargeType, Amount, CreatedBy)
    SELECT @OrderLineID, o.OrderID, o.CustomerID, CAST(GETDATE() AS date), @ChargeType, @Amount, @User
    FROM dbo.RentalOrder o WHERE o.OrderID = @OrderID;
END
GO
CREATE PROCEDURE dbo.usp_CounterOpenItems            -- "what does this customer still have"
    @CustomerID int
AS
BEGIN
    SET NOCOUNT ON;
    SELECT o.OrderID, o.JobName, l.OrderLineID, a.Barcode, t.Descr, l.CheckedOutAt, l.DueBackAt
    FROM dbo.OrderLine l
    JOIN dbo.RentalOrder o ON o.OrderID = l.OrderID
    JOIN dbo.Asset a       ON a.AssetID = l.AssetID
    JOIN dbo.EquipType t   ON t.TypeID  = l.TypeID
    WHERE o.CustomerID = @CustomerID AND l.LineStatus = 'OUT'
    ORDER BY l.DueBackAt;
END
GO

/* ------------------------------------------------------------ job procs -- */
CREATE PROCEDURE dbo.usp_WeekReset                   -- job WK_RESET
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE dbo.OrderLine SET DaysBilledThisWk = 0
    WHERE LineStatus = 'OUT' AND DaysBilledThisWk > 0;
END
GO
CREATE PROCEDURE dbo.usp_WebAvailFeed                -- job WEB_AVAIL_FEED
AS
BEGIN
    SET NOCOUNT ON;
    SELECT TypeID, SiteID, CalDate, QtyAvail
    FROM dbo.AvailabilityCalendar
    WHERE CalDate BETWEEN CAST(GETDATE() AS date) AND DATEADD(day, 179, CAST(GETDATE() AS date))
    ORDER BY TypeID, SiteID, CalDate;
END
GO
CREATE PROCEDURE dbo.usp_ARExport                    -- job AR_EXPORT
AS
BEGIN
    SET NOCOUNT ON;
    SELECT c.ChargeID, c.CustomerID, c.OrderID, c.ChargeType, c.ChargeDate, c.Amount
    FROM dbo.Charge c
    WHERE c.ChargeDate = DATEADD(day, -1, CAST(GETDATE() AS date))
    ORDER BY c.CustomerID, c.ChargeID;
END
GO
CREATE PROCEDURE dbo.usp_PickTickets                 -- job PICK_TICKETS
AS
BEGIN
    SET NOCOUNT ON;
    SELECT o.SiteID, o.OrderID, c.CustName, o.JobName, o.PickupAt, t.Descr, COUNT(*) AS Qty
    FROM dbo.RentalOrder o
    JOIN dbo.Customer  c ON c.CustomerID = o.CustomerID
    JOIN dbo.OrderLine l ON l.OrderID = o.OrderID AND l.LineStatus = 'RES'
    JOIN dbo.EquipType t ON t.TypeID = l.TypeID
    WHERE o.OrderStatus = 'RES'
      AND o.PickupAt >= CAST(GETDATE() AS date)
      AND o.PickupAt <  DATEADD(day, 1, CAST(GETDATE() AS date))
      AND c.CreditHold = 0
    GROUP BY o.SiteID, o.OrderID, c.CustName, o.JobName, o.PickupAt, t.Descr
    ORDER BY o.SiteID, o.PickupAt, o.OrderID;
END
GO
CREATE PROCEDURE dbo.usp_AvailFullRebuild            -- job AVAIL_FULL_SUNDAY
AS
BEGIN
    SET NOCOUNT ON; SET XACT_ABORT ON;
    DECLARE @today date = CAST(GETDATE() AS date), @from int, @max int;
    SELECT @from = MIN(TypeID), @max = MAX(TypeID) FROM dbo.EquipType;

    WHILE @from <= @max                              -- 37 types x 3 sites x 180 days, about 20,000 rows a pass
    BEGIN
        BEGIN TRAN;
        DELETE dbo.AvailabilityCalendar WHERE TypeID BETWEEN @from AND @from + 36;

        INSERT dbo.AvailabilityCalendar (TypeID, SiteID, CalDate, QtyOwned, QtyOut, QtyReserved, QtyAvail, RefreshedAt)
        SELECT t.TypeID, s.SiteID, d.CalDate, ow.n, ou.n, rs.n, ow.n - ou.n - rs.n, SYSDATETIME()
        FROM dbo.EquipType t
        CROSS JOIN dbo.Site s
        CROSS JOIN (SELECT TOP (180) DATEADD(day, ROW_NUMBER() OVER (ORDER BY object_id) - 1, @today) AS CalDate
                    FROM sys.all_objects) d
        CROSS APPLY (SELECT COUNT(*) n FROM dbo.Asset a
                     WHERE a.TypeID = t.TypeID AND a.SiteID = s.SiteID AND a.AssetStatus <> 'LOST') ow
        CROSS APPLY (SELECT COUNT(*) n FROM dbo.OrderLine l JOIN dbo.RentalOrder o ON o.OrderID = l.OrderID
                     WHERE l.TypeID = t.TypeID AND o.SiteID = s.SiteID AND l.LineStatus = 'OUT'
                       AND (l.DueBackAt >= d.CalDate OR l.DueBackAt < @today)) ou
        CROSS APPLY (SELECT COUNT(*) n FROM dbo.OrderLine l JOIN dbo.RentalOrder o ON o.OrderID = l.OrderID
                     WHERE l.TypeID = t.TypeID AND o.SiteID = s.SiteID AND l.LineStatus = 'RES'
                       AND d.CalDate BETWEEN CAST(o.PickupAt AS date) AND CAST(o.DueBackAt AS date)) rs
        WHERE t.TypeID BETWEEN @from AND @from + 36;
        COMMIT;
        SET @from += 37;
    END
END
GO
```

## thu\_extract/Asset.csv

[Open the file](inputs/thu_extract/Asset.csv) · CSV table, 276 KB

| AssetID | Barcode | TypeID | SiteID | AssetStatus | CurrentOrderLineID | LastMoveAt |
|---|---|---|---|---|---|---|
| 40003 | NHW040003H | 1001 | 1 | OUT | 2943954 | 2026-06-07 04:46:50 |
| 40007 | SPD040007B | 1003 | 3 | OUT | 2941647 | 2026-06-01 08:57:05 |
| 40021 | SPD040021Y | 1003 | 3 | OUT | 2945682 | 2026-06-09 17:28:53 |
| 40022 | SPD040022P | 1004 | 3 | OUT | 2946111 | 2026-06-10 10:18:31 |
| 40036 | NHW040036W | 1005 | 1 | OUT | 2946112 | 2026-06-10 11:01:18 |
| 40044 | SCV040044F | 1006 | 2 | OUT | 2945708 | 2026-06-09 12:10:02 |
| 40045 | NHW040045P | 1006 | 1 | OUT | 2943394 | 2026-06-07 18:04:53 |
| 40059 | NHW040059A | 1006 | 1 | OUT | 2944785 | 2026-06-09 18:02:01 |
| 40061 | SCV040061H | 1006 | 2 | OUT | 2944579 | 2026-06-08 11:26:19 |
| 40087 | NHW040087W | 1011 | 1 | OUT | 2942114 | 2026-06-03 15:09:00 |
| 40115 | NHW040115J | 1015 | 1 | OUT | 2949630 | 2026-06-12 00:23:44 |
| 40116 | NHW040116K | 1015 | 1 | OUT | 2947660 | 2026-06-11 06:47:34 |
| 40120 | NHW040120B | 1016 | 1 | OUT | 2949662 | 2026-06-12 00:15:10 |
| 40123 | SCV040123G | 1016 | 2 | OUT | 2947859 | 2026-06-11 14:17:39 |
| 40128 | SCV040128M | 1016 | 2 | OUT | 2941864 | 2026-06-02 07:58:41 |
| 40140 | NHW040140E | 1017 | 1 | OUT | 2941453 | 2026-06-01 19:32:13 |
| 40141 | NHW040141Y | 1018 | 1 | OUT | 2949528 | 2026-06-11 20:25:02 |
| 40145 | SPD040145M | 1018 | 3 | OUT | 2949005 | 2026-06-11 18:46:07 |
| 40146 | NHW040146Y | 1018 | 1 | OUT | 2945172 | 2026-06-09 19:30:07 |
| 40147 | SCV040147Y | 1018 | 2 | OUT | 2941688 | 2026-06-01 13:25:49 |
| 40153 | SPD040153D | 1018 | 3 | OUT | 2947052 | 2026-06-10 08:55:22 |
| 40162 | SCV040162N | 1018 | 2 | OUT | 2944415 | 2026-06-08 10:51:06 |
| 40165 | NHW040165B | 1018 | 1 | OUT | 2948380 | 2026-06-11 07:12:37 |
| 40168 | NHW040168Z | 1018 | 1 | OUT | 2945562 | 2026-06-09 06:21:23 |
| 40171 | NHW040171X | 1018 | 1 | OUT | 2941543 | 2026-06-01 12:16:15 |
| 40177 | NHW040177M | 1018 | 1 | OUT | 2946765 | 2026-06-10 06:29:17 |
| 40191 | NHW040191X | 1019 | 1 | OUT | 2944107 | 2026-06-08 13:32:15 |
| 40208 | NHW040208X | 1020 | 1 | OUT | 2949230 | 2026-06-11 20:46:22 |
| 40213 | NHW040213M | 1020 | 1 | OUT | 2943677 | 2026-06-07 04:49:07 |
| 40217 | NHW040217F | 1021 | 1 | OUT | 2943007 | 2026-06-05 10:28:29 |
| 40222 | SPD040222P | 1021 | 3 | OUT | 2944227 | 2026-06-08 16:32:16 |
| 40225 | NHW040225D | 1021 | 1 | OUT | 2947577 | 2026-06-11 14:16:24 |
| 40229 | SPD040229F | 1023 | 3 | OUT | 2942917 | 2026-06-05 11:49:38 |
| 40231 | NHW040231D | 1023 | 1 | OUT | 2948928 | 2026-06-11 15:30:38 |
| 40232 | NHW040232Y | 1024 | 1 | OUT | 2946045 | 2026-06-10 17:52:20 |
| 40239 | NHW040239E | 1025 | 1 | OUT | 2947552 | 2026-06-11 06:23:02 |
| 40241 | NHW040241S | 1025 | 1 | OUT | 2949817 | 2026-05-28 10:39:14 |
| 40250 | NHW040250W | 1027 | 1 | OUT | 2943953 | 2026-06-07 04:46:40 |
| 40253 | SCV040253P | 1027 | 2 | OUT | 2949581 | 2026-06-12 01:32:55 |
| 40254 | NHW040254V | 1027 | 1 | OUT | 2945046 | 2026-06-09 09:19:07 |
| 40266 | NHW040266M | 1029 | 1 | OUT | 2942264 | 2026-06-03 05:09:08 |
| 40275 | NHW040275F | 1029 | 1 | OUT | 2944463 | 2026-06-08 11:45:54 |
| 40280 | SCV040280S | 1029 | 2 | OUT | 2946413 | 2026-06-10 09:31:40 |
| 40294 | SPD040294R | 1030 | 3 | OUT | 2945751 | 2026-06-09 14:15:33 |
| 40304 | NHW040304H | 1030 | 1 | OUT | 2943845 | 2026-06-07 16:22:17 |
| 40307 | SPD040307N | 1030 | 3 | OUT | 2941587 | 2026-06-01 19:14:36 |
| 40308 | NHW040308K | 1030 | 1 | OUT | 2945564 | 2026-06-09 06:21:55 |
| 40311 | NHW040311Y | 1030 | 1 | OUT | 2946972 | 2026-06-10 05:15:16 |
| 40314 | NHW040314Z | 1031 | 1 | OUT | 2944803 | 2026-06-09 17:41:59 |
| 40320 | NHW040320E | 1031 | 1 | OUT | 2948495 | 2026-06-11 16:51:57 |
| 40325 | SCV040325S | 1032 | 2 | OUT | 2946254 | 2026-06-10 17:00:15 |
| 40326 | SCV040326C | 1033 | 2 | OUT | 2944499 | 2026-06-08 16:35:26 |
| 40327 | SPD040327B | 1034 | 3 | OUT | 2944900 | 2026-06-09 05:51:04 |
| 40345 | NHW040345V | 1035 | 1 | OUT | 2945600 | 2026-06-09 19:27:03 |
| 40377 | NHW040377E | 1042 | 1 | OUT | 2944309 | 2026-06-08 10:01:24 |
| 40399 | NHW040399N | 1043 | 1 | OUT | 2942163 | 2026-06-03 13:56:25 |
| 40402 | NHW040402T | 1043 | 1 | OUT | 2947900 | 2026-06-11 06:30:16 |
| 40408 | SCV040408H | 1044 | 2 | OUT | 2946755 | 2026-06-10 13:19:27 |
| 40432 | SCV040432D | 1046 | 2 | OUT | 2946128 | 2026-06-10 19:06:17 |

… (4,899 more rows in the original file)

## thu\_extract/Customer.csv

[Open the file](inputs/thu_extract/Customer.csv) · CSV table, 27 KB

| CustomerID | CustName | Terms | CreditLimit | OpenBalance | CreditHold | HoldReason | InsuranceExp |
|---|---|---|---|---|---|---|---|
| 2000 | Moth Creative, LLC | NET30 | 40000.00 | 47280.84 | 1 | OVER LIMIT | 2027-02-24 |
| 2004 | Glass Pictures, LLC | COD | 100000.00 | 113061.41 | 1 | OVER LIMIT | 2027-03-11 |
| 2007 | Orchard Entertainment | NET30 | 250000.00 | 42192.90 | 0 |   | 2026-09-21 |
| 2011 | Concrete Studio Co., LLC | NET45 | 50000.00 | 56330.38 | 1 | OVER LIMIT | 2026-09-21 |
| 2013 | Blue Door Entertainment, Inc. | NET30 | 25000.00 | 7849.65 | 1 | COI EXPIRED | 2026-05-31 |
| 2015 | Night Bus Content, Inc. | NET30 | 50000.00 | 40774.71 | 1 | LEGAL | 2027-05-15 |
| 2019 | Kite Studio Co., Inc. | NET30 | 250000.00 | 200285.57 | 0 |   | 2026-12-21 |
| 2023 | Fig Tree Media Group, LLC | NET30 | 75000.00 | 42495.21 | 0 |   | 2026-08-05 |
| 2025 | Glass Entertainment, LLC | COD | 100000.00 | 44553.98 | 0 |   | 2026-11-05 |
| 2027 | Jacaranda Motion, LLC | COD | 100000.00 | 73783.75 | 0 |   | 2026-07-12 |
| 2032 | Broken Compass Productions | NET30 | 50000.00 | 40107.69 | 0 |   | 2026-09-04 |
| 2034 | Cactus Wren Entertainment | NET30 | 25000.00 | 2588.47 | 0 |   | 2026-10-19 |
| 2037 | Marble Productions, LLC | NET45 | 100000.00 | 45446.80 | 0 |   | 2026-10-11 |
| 2039 | Long Shadow Motion, Inc. | NET45 | 10000.00 | 2626.29 | 0 |   | 2027-04-13 |
| 2042 | Marble Films, LLC | COD | 50000.00 | 29249.28 | 0 |   | 2026-12-02 |
| 2046 | Quiet Entertainment | NET15 | 25000.00 | 20510.94 | 0 |   | 2027-02-08 |
| 2049 | Yellow Line Productions | NET45 | 75000.00 | 26797.22 | 0 |   | 2026-12-07 |
| 2053 | Orchard Unit | COD | 75000.00 | 25982.97 | 0 |   | 2027-03-18 |
| 2056 | Yellow Line Media Group, LLC | NET30 | 100000.00 | 31614.82 | 0 |   | 2026-12-15 |
| 2059 | Juniper Media Group, Inc. | COD | 50000.00 | 7498.25 | 0 |   | 2026-07-16 |
| 2060 | Red Awning Entertainment, Inc. | COD | 75000.00 | 14002.44 | 0 |   | 2027-02-28 |
| 2063 | Second Story Productions, LLC | NET15 | 40000.00 | 30795.51 | 0 |   | 2027-04-19 |
| 2066 | Quiet Unit, LLC | NET30 | 75000.00 | 18297.90 | 0 |   | 2026-11-11 |
| 2069 | Velvet Media Group, LLC | NET45 | 50000.00 | 12716.07 | 0 |   | 2026-09-02 |
| 2074 | Concrete Unit, Inc. | NET15 | 75000.00 | 36746.77 | 0 |   | 2026-12-31 |
| 2077 | Blue Door Pictures, LLC | NET15 | 25000.00 | 11344.74 | 0 |   | 2027-03-15 |
| 2079 | Red Awning Pictures, Inc. | NET15 | 40000.00 | 9288.53 | 0 |   | 2026-09-27 |
| 2081 | Copper Entertainment, Inc. | NET30 | 50000.00 | 38328.23 | 0 |   | 2026-12-06 |
| 2086 | Salt Unit, Inc. | COD | 40000.00 | 4320.20 | 0 |   | 2026-09-15 |
| 2087 | Iron Studio Co. | NET15 | 50000.00 | 15234.97 | 0 |   | 2026-08-14 |
| 2091 | Copper Studio Co., Inc. | NET30 | 150000.00 | 21111.84 | 1 | NSF CHECK | 2026-10-09 |
| 2093 | Silver Ladder Films, Inc. | NET30 | 40000.00 | 23497.63 | 0 |   | 2026-11-10 |
| 2097 | Zinc Unit | NET15 | 40000.00 | 32949.09 | 0 |   | 2027-01-07 |
| 2101 | Salt Pictures, Inc. | NET30 | 100000.00 | 62108.13 | 0 |   | 2027-01-07 |
| 2103 | Marble Content, Inc. | NET45 | 10000.00 | 9101.79 | 0 |   | 2026-07-13 |
| 2106 | Tin Roof Studio Co. | COD | 75000.00 | 62610.11 | 0 |   | 2027-02-15 |
| 2109 | Juniper Entertainment, LLC | NET15 | 50000.00 | 42976.39 | 0 |   | 2027-03-12 |
| 2113 | Quiet Media Group, Inc. | NET30 | 25000.00 | 12550.59 | 0 |   | 2026-10-13 |
| 2114 | Copper Productions, LLC | NET30 | 10000.00 | 3707.28 | 0 |   | 2026-12-17 |
| 2118 | Amber Media Group, LLC | NET30 | 50000.00 | 22189.09 | 0 |   | 2027-04-21 |
| 2122 | East Third Creative, LLC | NET30 | 100000.00 | 54560.06 | 0 |   | 2027-01-01 |
| 2123 | Candle Entertainment, LLC | COD | 25000.00 | 23094.18 | 0 |   | 2027-04-08 |
| 2127 | Cactus Wren Pictures, LLC | NET45 | 10000.00 | 2224.38 | 0 |   | 2027-04-04 |
| 2130 | Two Dog Media Group, LLC | COD | 75000.00 | 41760.73 | 0 |   | 2026-07-03 |
| 2133 | Dry Creek Motion, LLC | NET45 | 250000.00 | 72606.02 | 0 |   | 2026-12-12 |
| 2135 | Copper Media Group, LLC | NET15 | 25000.00 | 23912.49 | 0 |   | 2026-12-04 |
| 2138 | Second Story Motion, LLC | NET45 | 40000.00 | 16345.97 | 0 |   | 2026-08-11 |
| 2142 | Fig Tree Productions | NET45 | 25000.00 | 15790.62 | 0 |   | 2026-08-23 |
| 2144 | Night Bus Creative, Inc. | NET30 | 100000.00 | 28102.44 | 0 |   | 2027-01-01 |
| 2147 | Firebreak Studio Co., LLC | NET45 | 25000.00 | 19362.38 | 0 |   | 2027-02-16 |
| 2151 | Broken Compass Films, LLC | NET30 | 50000.00 | 21767.42 | 0 |   | 2027-02-07 |
| 2154 | Silver Ladder Unit, LLC | NET30 | 50000.00 | 44652.78 | 0 |   | 2027-05-12 |
| 2157 | Firebreak Films | NET15 | 100000.00 | 91090.04 | 0 |   | 2026-12-03 |
| 2159 | West Porch Pictures, LLC | NET45 | 15000.00 | 8566.48 | 0 |   | 2026-12-20 |
| 2163 | Lemon Grove Entertainment | NET30 | 40000.00 | 11217.44 | 0 |   | 2027-05-24 |
| 2166 | East Third Studio Co., LLC | NET45 | 25000.00 | 4514.20 | 0 |   | 2026-09-28 |
| 2169 | Back Forty Unit, LLC | NET30 | 40000.00 | 20836.43 | 0 |   | 2026-11-12 |
| 2172 | Yellow Line Entertainment, LLC | NET45 | 150000.00 | 35483.66 | 0 |   | 2027-05-20 |
| 2176 | Candle Productions | NET30 | 50000.00 | 36582.30 | 0 |   | 2026-11-30 |

… (353 more rows in the original file)

## thu\_extract/EquipType.csv

[Open the file](inputs/thu_extract/EquipType.csv) · CSV table, 155 KB

| TypeID | Descr | Category | ListDayRate | ReplacementCost |
|---|---|---|---|---|
| 1001 | 18K HMI joker hi-speed | LGT | 390.00 | 25350.00 |
| 1002 | Optar 21mm T1.3 E | LENS | 165.00 | 29700.00 |
| 1003 | Meridian 32mm T1.5 E | LENS | 75.00 | 16500.00 |
| 1004 | LED Sable Panel RGBWW | LGT | 75.00 | 4125.00 |
| 1005 | Cinelog FIZ 1-ch G2 | ACC | 65.00 | 2925.00 |
| 1006 | Vaxor media 2TB G2 | ACC | 95.00 | 6175.00 |
| 1007 | Halden 21mm T2.3 LPL | LENS | 70.00 | 10500.00 |
| 1008 | Arcline 25mm T1.5 E | LENS | 85.00 | 12750.00 |
| 1009 | Arcline 18mm T2.1 PL | LENS | 100.00 | 22000.00 |
| 1010 | Filter 5x5 Clear | FILT | 10.00 | 250.00 |
| 1011 | Ariel LF body | CAM | 995.00 | 79600.00 |
| 1012 | Boom arm #411 | GRIP | 25.00 | 1125.00 |
| 1013 | 400W HMI par | LGT | 275.00 | 17875.00 |
| 1014 | Meridian 65mm T1.5 E | LENS | 75.00 | 13500.00 |
| 1015 | Speed rail dolly #110 | GRIP | 25.00 | 875.00 |
| 1016 | Boom arm #462 | GRIP | 8.00 | 200.00 |
| 1017 | Teralink media 1TB G2 | ACC | 25.00 | 1625.00 |
| 1018 | Teralink battery 98Wh | ACC | 185.00 | 10175.00 |
| 1019 | Snorkel bracket #207 | GRIP | 12.00 | 420.00 |
| 1020 | Condor bracket #703 | GRIP | 35.00 | 1225.00 |
| 1021 | Filter 4x5.65 ND1.5 | FILT | 8.00 | 200.00 |
| 1022 | Sachem remote head | SUP | 175.00 | 12250.00 |
| 1023 | Crank-O stand #659 | GRIP | 25.00 | 625.00 |
| 1024 | Solano 14mm T2.3 PL | LENS | 125.00 | 18750.00 |
| 1025 | Osprey fluid head Mitchell | SUP | 75.00 | 4500.00 |
| 1026 | Norden slider 2ft Mk II | SUP | 75.00 | 3750.00 |
| 1027 | Solano 12mm T1.5 PL | LENS | 130.00 | 23400.00 |
| 1028 | Filter 138mm ND.9 | FILT | 12.00 | 420.00 |
| 1029 | LED Keystone Bulb kit 8-lamp kit | LGT | 75.00 | 4125.00 |
| 1030 | Butterfly kit #720 | GRIP | 12.00 | 420.00 |
| 1031 | Teralink media 2TB G3 | ACC | 185.00 | 8325.00 |
| 1032 | Arcline 150mm T2.3 PL | LENS | 85.00 | 15300.00 |
| 1033 | Teralink FIZ 1-ch G3 | ACC | 40.00 | 2200.00 |
| 1034 | LED Sable Tube RGBWW | LGT | 145.00 | 7975.00 |
| 1035 | Nimbus FX2 high-speed pkg | CAM | 275.00 | 22000.00 |
| 1036 | Meridian 40mm T2.3 E | LENS | 75.00 | 13500.00 |
| 1037 | LED Alcor Panel 1x1 | LGT | 25.00 | 1375.00 |
| 1038 | 1.2K HMI open face | LGT | 125.00 | 5625.00 |
| 1039 | LED Fathom Panel 4x4 | LGT | 210.00 | 11550.00 |
| 1040 | Corvo 150mm T2.0 E | LENS | 165.00 | 24750.00 |
| 1041 | Arcline 14mm T2.3 EF | LENS | 95.00 | 20900.00 |
| 1042 | LED Alcor Spot RGBWW | LGT | 145.00 | 6525.00 |
| 1043 | Vaxor recorder G2 | ACC | 185.00 | 12025.00 |
| 1044 | Butterfly kit #195 | GRIP | 8.00 | 280.00 |
| 1045 | Car mount #093 | GRIP | 18.00 | 450.00 |
| 1046 | Filter 5x5 Polarizer | FILT | 12.00 | 420.00 |
| 1047 | Car mount #021 | GRIP | 18.00 | 630.00 |
| 1048 | Butterfly kit #596 | GRIP | 25.00 | 1125.00 |
| 1049 | Car mount #771 | GRIP | 8.00 | 280.00 |
| 1050 | LED Fathom Fresnel Bi | LGT | 210.00 | 11550.00 |
| 1051 | Optar 35mm T2.0 LPL | LENS | 180.00 | 32400.00 |
| 1052 | Lumen S 50mm T1.8 EF | LENS | 65.00 | 14300.00 |
| 1053 | Speed rail dolly #588 | GRIP | 25.00 | 875.00 |
| 1054 | Optar 85mm T2.0 E | LENS | 165.00 | 29700.00 |
| 1055 | Wall spreader #335 | GRIP | 35.00 | 875.00 |
| 1056 | Menace arm #240 | GRIP | 35.00 | 1575.00 |
| 1057 | Car mount #597 | GRIP | 8.00 | 200.00 |
| 1058 | Filter 6.6x6.6 Glimmer 1/8 | FILT | 25.00 | 875.00 |
| 1059 | Vantage 80mm T2.1 LPL | LENS | 55.00 | 8250.00 |

… (3,421 more rows in the original file)

## thu\_extract/OrderLine.csv

[Open the file](inputs/thu_extract/OrderLine.csv) · CSV table, 404 KB

| OrderLineID | OrderID | TypeID | AssetID | DayRate | DiscPct | LineStatus | CheckedOutAt | DueBackAt | ReturnedAt | DaysBilledThisWk |
|---|---|---|---|---|---|---|---|---|---|---|
| 2941004 | 118201 | 2926 | 57430 | 145.00 | 0 | OUT | 2026-05-30 05:59:53 | 2026-06-11 17:00:00 |   | 3 |
| 2941006 | 118201 | 1055 | 40503 | 35.00 | 0 | OUT | 2026-05-30 06:00:15 | 2026-06-11 17:00:00 |   | 3 |
| 2941007 | 118201 | 2991 | 58069 | 175.00 | 0 | OUT | 2026-05-30 06:00:36 | 2026-06-11 17:00:00 |   | 3 |
| 2941008 | 118201 | 4407 | 71081 | 18.00 | 0 | OUT | 2026-05-30 06:01:10 | 2026-06-11 17:00:00 |   | 3 |
| 2941009 | 118201 | 3385 | 61590 | 60.00 | 0 | OUT | 2026-05-30 06:01:20 | 2026-06-11 17:00:00 |   | 3 |
| 2941010 | 118201 | 2221 | 51247 | 95.00 | 0 | OUT | 2026-05-30 06:01:27 | 2026-06-11 17:00:00 |   | 3 |
| 2941011 | 118203 | 1906 | 48169 | 210.00 | 20 | OUT | 2026-05-30 15:15:00 | 2026-06-11 18:00:00 |   | 4 |
| 2941012 | 118203 | 2293 | 51876 | 35.00 | 20 | OUT | 2026-05-30 15:15:21 | 2026-06-11 18:00:00 |   | 4 |
| 2941016 | 118203 | 1124 | 41133 | 12.00 | 20 | OUT | 2026-05-30 15:15:29 | 2026-06-11 18:00:00 |   | 4 |
| 2941017 | 118203 | 4342 | 70445 | 120.00 | 20 | OUT | 2026-05-30 15:15:39 | 2026-06-11 18:00:00 |   | 4 |
| 2941019 | 118203 | 3561 | 63138 | 100.00 | 20 | OUT | 2026-05-30 15:15:54 | 2026-06-11 18:00:00 |   | 4 |
| 2941020 | 118203 | 2665 | 55228 | 25.00 | 20 | OUT | 2026-05-30 15:16:04 | 2026-06-11 18:00:00 |   | 4 |
| 2941021 | 118203 | 3749 | 64890 | 75.00 | 20 | OUT | 2026-05-30 15:16:22 | 2026-06-11 18:00:00 |   | 4 |
| 2941022 | 118203 | 1066 | 40644 | 35.00 | 20 | OUT | 2026-05-30 15:16:55 | 2026-06-11 18:00:00 |   | 4 |
| 2941023 | 118203 | 1276 | 42631 | 295.00 | 20 | OUT | 2026-05-30 15:17:34 | 2026-06-11 18:00:00 |   | 4 |
| 2941025 | 118204 | 1347 | 43212 | 12.00 | 35 | OUT | 2026-05-30 13:41:38 | 2026-06-13 12:00:00 |   | 3 |
| 2941029 | 118204 | 4332 | 70332 | 15.00 | 35 | OUT | 2026-05-30 13:42:14 | 2026-06-13 12:00:00 |   | 3 |
| 2941030 | 118204 | 4145 | 68606 | 95.00 | 35 | OUT | 2026-05-30 13:42:26 | 2026-06-13 12:00:00 |   | 3 |
| 2941031 | 118204 | 2472 | 53603 | 70.00 | 35 | OUT | 2026-05-30 13:42:54 | 2026-06-13 12:00:00 |   | 3 |
| 2941032 | 118204 | 1252 | 42332 | 8.00 | 35 | OUT | 2026-05-30 13:43:06 | 2026-06-13 12:00:00 |   | 3 |
| 2941033 | 118204 | 3745 | 64831 | 425.00 | 35 | OUT | 2026-05-30 13:43:34 | 2026-06-13 12:00:00 |   | 3 |
| 2941034 | 118204 | 4274 | 69800 | 75.00 | 35 | OUT | 2026-05-30 13:44:03 | 2026-06-13 12:00:00 |   | 3 |
| 2941036 | 118204 | 4179 | 68848 | 15.00 | 35 | OUT | 2026-05-30 13:44:41 | 2026-06-13 12:00:00 |   | 3 |
| 2941037 | 118204 | 2144 | 50447 | 18.00 | 35 | OUT | 2026-05-30 13:44:51 | 2026-06-13 12:00:00 |   | 3 |
| 2941038 | 118204 | 1420 | 43842 | 40.00 | 35 | OUT | 2026-05-30 13:45:31 | 2026-06-13 12:00:00 |   | 3 |
| 2941039 | 118207 | 2265 | 51591 | 185.00 | 10 | OUT | 2026-05-30 13:22:38 | 2026-06-16 10:00:00 |   | 3 |
| 2941040 | 118207 | 3482 | 62410 | 25.00 | 10 | OUT | 2026-05-30 13:22:47 | 2026-06-16 10:00:00 |   | 3 |
| 2941042 | 118207 | 1331 | 43004 | 390.00 | 10 | OUT | 2026-05-30 13:22:56 | 2026-06-16 10:00:00 |   | 3 |
| 2941046 | 118210 | 2695 | 55546 | 35.00 | 10 | OUT | 2026-05-30 08:27:20 | 2026-06-23 12:00:00 |   | 3 |
| 2941047 | 118210 | 2767 | 56161 | 12.00 | 10 | OUT | 2026-05-30 08:27:43 | 2026-06-23 12:00:00 |   | 3 |
| 2941048 | 118210 | 2300 | 51976 | 35.00 | 10 | OUT | 2026-05-30 08:28:13 | 2026-06-23 12:00:00 |   | 3 |
| 2941052 | 118210 | 3485 | 62457 | 18.00 | 10 | OUT | 2026-05-30 08:28:47 | 2026-06-23 12:00:00 |   | 3 |
| 2941053 | 118210 | 3074 | 58915 | 425.00 | 10 | OUT | 2026-05-30 08:28:57 | 2026-06-23 12:00:00 |   | 3 |
| 2941057 | 118210 | 1099 | 40955 | 70.00 | 10 | OUT | 2026-05-30 08:29:23 | 2026-06-23 12:00:00 |   | 3 |
| 2941058 | 118210 | 2258 | 51549 | 65.00 | 10 | OUT | 2026-05-30 08:29:32 | 2026-06-23 12:00:00 |   | 3 |
| 2941060 | 118210 | 3354 | 61339 | 55.00 | 10 | OUT | 2026-05-30 08:29:53 | 2026-06-23 12:00:00 |   | 3 |
| 2941061 | 118213 | 3862 | 65938 | 140.00 | 0 | OUT | 2026-05-30 18:45:07 | 2026-06-11 12:00:00 |   | 3 |
| 2941062 | 118213 | 2504 | 53844 | 18.00 | 0 | OUT | 2026-05-30 18:45:46 | 2026-06-11 12:00:00 |   | 3 |
| 2941063 | 118213 | 2267 | 51604 | 8.00 | 0 | OUT | 2026-05-30 18:46:23 | 2026-06-11 12:00:00 |   | 3 |
| 2941065 | 118213 | 2309 | 52110 | 25.00 | 0 | OUT | 2026-05-30 18:46:32 | 2026-06-11 12:00:00 |   | 3 |
| 2941069 | 118213 | 2554 | 54295 | 195.00 | 0 | OUT | 2026-05-30 18:46:56 | 2026-06-11 12:00:00 |   | 3 |
| 2941073 | 118213 | 2790 | 56411 | 85.00 | 0 | OUT | 2026-05-30 18:47:06 | 2026-06-11 12:00:00 |   | 3 |
| 2941074 | 118213 | 2339 | 52334 | 60.00 | 0 | OUT | 2026-05-30 18:47:12 | 2026-06-11 12:00:00 |   | 3 |
| 2941075 | 118213 | 2497 | 53773 | 165.00 | 0 | OUT | 2026-05-30 18:47:33 | 2026-06-11 12:00:00 |   | 3 |
| 2941076 | 118213 | 2228 | 51313 | 275.00 | 0 | OUT | 2026-05-30 18:48:05 | 2026-06-11 12:00:00 |   | 3 |
| 2941078 | 118213 | 2389 | 52782 | 140.00 | 0 | OUT | 2026-05-30 18:48:20 | 2026-06-11 12:00:00 |   | 3 |
| 2941079 | 118213 | 3393 | 61644 | 145.00 | 0 | OUT | 2026-05-30 18:48:58 | 2026-06-11 12:00:00 |   | 3 |
| 2941080 | 118213 | 2290 | 51826 | 350.00 | 0 | OUT | 2026-05-30 18:49:09 | 2026-06-11 12:00:00 |   | 3 |
| 2941081 | 118213 | 2776 | 56249 | 60.00 | 0 | OUT | 2026-05-30 18:49:34 | 2026-06-11 12:00:00 |   | 3 |
| 2941082 | 118213 | 4110 | 68260 | 100.00 | 0 | OUT | 2026-05-30 18:49:57 | 2026-06-11 12:00:00 |   | 3 |
| 2941083 | 118213 | 1478 | 44413 | 295.00 | 0 | OUT | 2026-05-30 18:50:31 | 2026-06-11 12:00:00 |   | 3 |
| 2941084 | 118213 | 2204 | 51049 | 12.00 | 0 | OUT | 2026-05-30 18:50:35 | 2026-06-11 12:00:00 |   | 3 |
| 2941085 | 118213 | 1616 | 45728 | 25.00 | 0 | OUT | 2026-05-30 18:50:41 | 2026-06-11 12:00:00 |   | 3 |
| 2941086 | 118213 | 2460 | 53456 | 70.00 | 0 | OUT | 2026-05-30 18:51:10 | 2026-06-11 12:00:00 |   | 3 |
| 2941087 | 118213 | 2159 | 50608 | 8.00 | 0 | OUT | 2026-05-30 18:51:26 | 2026-06-11 12:00:00 |   | 3 |
| 2941088 | 118213 | 3481 | 62398 | 90.00 | 0 | OUT | 2026-05-30 18:51:31 | 2026-06-11 12:00:00 |   | 3 |
| 2941089 | 118213 | 2524 | 54029 | 210.00 | 0 | OUT | 2026-05-30 18:52:02 | 2026-06-11 12:00:00 |   | 3 |
| 2941090 | 118213 | 1726 | 46648 | 60.00 | 0 | OUT | 2026-05-30 18:52:22 | 2026-06-11 12:00:00 |   | 3 |
| 2941091 | 118213 | 4472 | 71594 | 60.00 | 0 | OUT | 2026-05-30 18:52:40 | 2026-06-11 12:00:00 |   | 3 |

… (4,923 more rows in the original file)

## thu\_extract/README.txt

[Open the file](inputs/thu_extract/README.txt) · text, 1 KB

```
RentalDB extract for the Thursday, June 11, 2026 close
Pulled Friday 06/12/2026, 09:10 - 09:40. Comma separated, header row, times are local (Pacific).

Customer, RentalOrder, OrderLine, Asset and EquipType come from a point-in-time
restore to Fri 06/12 02:00:00. LEGACY_CLOSE was taken out of the replay for the
night of the 11th, so the last close in these tables is the one for Wed 06/10
(ran 23:30 on the 10th). Anything that run billed is already in OpenBalance and
DaysBilledThisWk, and so is everything the counter keyed up to 02:00.

ScanStaging comes from the live table at 09:00 Friday and holds every scan since
the 06/10 close. ProcessedFlag is shown as it would stand with no close on the 11th.

File              Rows   Which rows
Customer.csv       412   all
RentalOrder.csv    685   orders with a line out, plus Friday 06/12 pickups still in RES
OrderLine.csv     4982   serialized lines in status OUT. RES lines not included
Asset.csv         4958   items on those lines, plus items scanned
EquipType.csv     3480   all
ScanStaging.csv   1624   06/10 23:30 to 06/12 09:00
```

## thu\_extract/RentalOrder.csv

[Open the file](inputs/thu_extract/RentalOrder.csv) · CSV table, 47 KB

| OrderID | CustomerID | SiteID | JobName | OrderStatus | PickupAt | DueBackAt | DaysPerWeek |
|---|---|---|---|---|---|---|---|
| 118201 | 2619 | 1 | 2nd unit | OUT | 2026-05-30 05:45:00 | 2026-06-11 17:00:00 | 3 |
| 118203 | 2603 | 1 | Pickups | OUT | 2026-05-30 15:45:00 | 2026-06-11 18:00:00 | 7 |
| 118204 | 2463 | 2 | Music video | OUT | 2026-05-30 13:15:00 | 2026-06-13 12:00:00 | 3 |
| 118207 | 3234 | 3 | B-unit | OUT | 2026-05-30 13:30:00 | 2026-06-16 10:00:00 | 3 |
| 118210 | 2721 | 1 | EP 104 | OUT | 2026-05-30 08:45:00 | 2026-06-23 12:00:00 | 3 |
| 118213 | 2301 | 1 | Branded | OUT | 2026-05-30 18:15:00 | 2026-06-11 12:00:00 | 3 |
| 118214 | 2513 | 2 | EP 108 | OUT | 2026-05-30 06:15:00 | 2026-06-16 17:00:00 | 4 |
| 118215 | 3089 | 2 | EP 108 | OUT | 2026-05-30 12:45:00 | 2026-06-12 18:00:00 | 5 |
| 118217 | 2964 | 1 | Promo | OUT | 2026-05-30 17:30:00 | 2026-06-18 17:00:00 | 3 |
| 118220 | 3059 | 1 | B-unit | OUT | 2026-05-30 13:00:00 | 2026-06-14 12:00:00 | 3 |
| 118222 | 2575 | 3 | Reshoots | OUT | 2026-05-30 16:45:00 | 2026-06-11 17:00:00 | 3 |
| 118223 | 2673 | 1 | Pickups | OUT | 2026-05-30 15:00:00 | 2026-06-14 18:00:00 | 3 |
| 118224 | 2877 | 2 | EP 108 | OUT | 2026-05-30 14:23:00 | 2026-06-11 17:00:00 | 3 |
| 118225 | 2265 | 1 | Spec spot | OUT | 2026-05-30 05:00:00 | 2026-06-15 10:00:00 | 3 |
| 118228 | 2974 | 2 | Title seq | OUT | 2026-05-31 19:30:00 | 2026-06-16 12:00:00 | 4 |
| 118231 | 2556 | 2 | Title seq | OUT | 2026-05-31 07:45:00 | 2026-06-14 12:00:00 | 4 |
| 118232 | 2764 | 1 | EP 104 | OUT | 2026-05-31 08:15:00 | 2026-06-13 17:00:00 | 3 |
| 118234 | 3013 | 1 | 2nd unit | OUT | 2026-05-31 17:30:00 | 2026-06-12 12:00:00 | 3 |
| 118237 | 2741 | 1 | Short | OUT | 2026-05-31 16:00:00 | 2026-06-16 10:00:00 | 3 |
| 118240 | 2142 | 1 | Branded | OUT | 2026-05-31 17:30:00 | 2026-06-12 17:00:00 | 3 |
| 118243 | 3081 | 1 | Branded | OUT | 2026-05-31 08:15:00 | 2026-06-12 17:00:00 | 4 |
| 118244 | 2049 | 1 | Music video | OUT | 2026-05-31 14:12:00 | 2026-06-12 12:00:00 | 5 |
| 118245 | 3142 | 1 | Test shoot | OUT | 2026-05-31 17:30:00 | 2026-06-23 10:00:00 | 3 |
| 118246 | 2854 | 1 | Splinter unit | OUT | 2026-05-31 06:30:00 | 2026-06-18 10:00:00 | 3 |
| 118249 | 2984 | 1 | Pickups | OUT | 2026-05-31 19:00:00 | 2026-06-12 17:00:00 | 3 |
| 118250 | 2197 | 1 | Music video | OUT | 2026-05-31 08:15:00 | 2026-06-14 10:00:00 | 3 |
| 118252 | 3234 | 1 | Spec spot | OUT | 2026-05-31 08:00:00 | 2026-06-13 10:00:00 | 3 |
| 118255 | 2572 | 1 | Pickups | OUT | 2026-05-31 18:00:00 | 2026-06-15 10:00:00 | 5 |
| 118256 | 3072 | 1 | 2nd unit | OUT | 2026-05-31 04:00:00 | 2026-06-12 10:00:00 | 2 |
| 118258 | 2575 | 1 | B-unit | OUT | 2026-05-31 17:45:00 | 2026-06-23 12:00:00 | 5 |
| 118260 | 2913 | 1 | Music video | OUT | 2026-05-31 16:15:00 | 2026-06-20 10:00:00 | 3 |
| 118261 | 2641 | 1 | Pickups | OUT | 2026-05-31 06:00:00 | 2026-06-12 10:00:00 | 3 |
| 118263 | 2220 | 1 | EP 104 | OUT | 2026-06-01 07:45:00 | 2026-06-12 18:00:00 | 3 |
| 118264 | 3027 | 1 | Commercial | OUT | 2026-06-01 19:45:00 | 2026-06-11 12:00:00 | 7 |
| 118267 | 2157 | 3 | Title seq | OUT | 2026-06-01 14:27:00 | 2026-06-15 17:00:00 | 3 |
| 118269 | 2936 | 1 | Reshoots | OUT | 2026-06-01 19:30:00 | 2026-06-20 10:00:00 | 3 |
| 118270 | 2558 | 2 | Promo | OUT | 2026-06-01 16:00:00 | 2026-06-14 18:00:00 | 7 |
| 118273 | 2957 | 1 | Splinter unit | OUT | 2026-06-01 16:15:00 | 2026-06-15 12:00:00 | 3 |
| 118274 | 2565 | 3 | Pilot | OUT | 2026-06-01 17:30:00 | 2026-06-15 12:00:00 | 3 |
| 118275 | 2133 | 1 | Splinter unit | OUT | 2026-06-01 07:30:00 | 2026-06-14 18:00:00 | 3 |
| 118277 | 2060 | 1 | Reshoots | OUT | 2026-06-01 09:15:00 | 2026-06-11 10:00:00 | 3 |
| 118278 | 2447 | 1 | Title seq | OUT | 2026-06-01 12:15:00 | 2026-06-11 17:00:00 | 2 |
| 118279 | 3160 | 2 | Reshoots | OUT | 2026-06-01 14:03:00 | 2026-06-12 10:00:00 | 3 |
| 118280 | 2178 | 1 | Spec spot | OUT | 2026-06-01 10:00:00 | 2026-06-18 17:00:00 | 3 |
| 118282 | 2690 | 1 | Branded | OUT | 2026-06-01 11:45:00 | 2026-06-11 17:00:00 | 3 |
| 118285 | 2877 | 2 | EP 108 | OUT | 2026-06-01 09:45:00 | 2026-06-15 18:00:00 | 5 |
| 118287 | 2976 | 3 | Music video | OUT | 2026-06-01 19:15:00 | 2026-06-20 10:00:00 | 5 |
| 118289 | 2987 | 3 | Splinter unit | OUT | 2026-06-01 15:30:00 | 2026-06-17 10:00:00 | 3 |
| 118292 | 2114 | 3 | EP 104 | OUT | 2026-06-01 08:30:00 | 2026-06-27 12:00:00 | 3 |
| 118293 | 2130 | 2 | Test shoot | OUT | 2026-06-01 13:30:00 | 2026-06-11 10:00:00 | 4 |
| 118296 | 2635 | 1 | Music video | OUT | 2026-06-02 13:45:00 | 2026-06-11 18:00:00 | 3 |
| 118297 | 2936 | 3 | EP 108 | OUT | 2026-06-02 13:15:00 | 2026-06-12 17:00:00 | 3 |
| 118299 | 3136 | 1 | Spec spot | OUT | 2026-06-02 13:00:00 | 2026-06-15 18:00:00 | 4 |
| 118301 | 2182 | 1 | Pickups | OUT | 2026-06-02 15:00:00 | 2026-06-12 10:00:00 | 3 |
| 118303 | 2846 | 1 | Pickups | OUT | 2026-06-02 16:30:00 | 2026-06-27 12:00:00 | 3 |
| 118304 | 2764 | 2 | 2nd unit | OUT | 2026-06-02 17:30:00 | 2026-06-18 12:00:00 | 5 |
| 118306 | 2490 | 2 | Reshoots | OUT | 2026-06-02 13:15:00 | 2026-06-20 18:00:00 | 4 |
| 118307 | 2426 | 2 | Title seq | OUT | 2026-06-02 04:30:00 | 2026-06-13 12:00:00 | 3 |
| 118308 | 3156 | 1 | EP 104 | OUT | 2026-06-02 07:45:00 | 2026-06-11 10:00:00 | 4 |

… (626 more rows in the original file)

## thu\_extract/ScanStaging.csv

[Open the file](inputs/thu_extract/ScanStaging.csv) · CSV table, 94 KB

| ScanID | Barcode | SiteID | DockDoor | ScannedAt | ConditionCode | HandheldID | ProcessedFlag |
|---|---|---|---|---|---|---|---|
| 7718341 | NHW043192B | 1 | NHW-3 | 2026-06-10 23:52:13 | OK | HH103 | N |
| 7718342 | NHW061379Y | 1 | NHW-1 | 2026-06-10 23:52:32 | OK | HH105 | N |
| 7718343 | NHW048235Y | 1 | NHW-2 | 2026-06-10 23:52:58 | OK | HH107 | N |
| 7718344 | NHW044385C | 1 | NHW-2 | 2026-06-10 23:53:35 | OK | HH103 | N |
| 7718345 | NHW060595S | 1 | NHW-6 | 2026-06-10 23:53:46 | OK | HH109 | N |
| 7718346 | NHW042447Z | 3 | SPD-2 | 2026-06-10 23:54:01 | DM | HH303 | N |
| 7718347 | NHW061214W | 2 | SCV-1 | 2026-06-10 23:54:55 | OK | HH209 | N |
| 7718348 | NHW064561D | 1 | NHW-5 | 2026-06-10 23:55:10 | OK | HH102 | N |
| 7718349 | NHW065045A | 1 | NHW-6 | 2026-06-10 23:55:31 | OK | HH108 | N |
| 7718350 | NHW069674T | 1 | NHW-4 | 2026-06-10 23:56:02 | OK | HH109 | N |
| 7718351 | NHW047763E | 1 | NHW-3 | 2026-06-10 23:56:35 | OK | HH106 | N |
| 7718352 | NHW067482B | 1 | NHW-1 | 2026-06-10 23:57:06 | OK | HH103 | N |
| 7718353 | NHW061214W | 2 | SCV-2 | 2026-06-11 00:09:16 | OK | HH209 | N |
| 7718354 | SPD065959W | 3 | SPD-2 | 2026-06-11 00:20:12 | OK | HH302 | N |
| 7718355 | SPD043822G | 3 | SPD-2 | 2026-06-11 00:20:47 | OK | HH307 | N |
| 7718356 | SPD057456W | 3 | SPD-2 | 2026-06-11 00:21:41 | OK | HH309 | N |
| 7718357 | SPD058102B | 3 | SPD-2 | 2026-06-11 00:22:19 | OK | HH307 | N |
| 7718358 | SPD053789P | 3 | SPD-2 | 2026-06-11 00:22:50 | OK | HH309 | N |
| 7718359 | SPD047906W | 3 | SPD-1 | 2026-06-11 00:26:16 | OK | HH302 | N |
| 7718360 | SPD053725E | 3 | SPD-2 | 2026-06-11 00:26:56 | OK | HH304 | N |
| 7718361 | SPD070171A | 3 | SPD-2 | 2026-06-11 00:27:14 | OK | HH304 | N |
| 7718362 | SPD069530W | 3 | SPD-2 | 2026-06-11 00:27:24 | OK | HH303 | N |
| 7718363 | SPD048769C | 3 | SPD-2 | 2026-06-11 00:28:02 | OK | HH304 | N |
| 7718364 | SPD049487A | 3 | SPD-2 | 2026-06-11 00:28:53 | OK | HH303 | N |
| 7718365 | SPD057183X | 3 | SPD-2 | 2026-06-11 00:29:25 | OK | HH304 | N |
| 7718366 | SPD046050M | 3 | SPD-2 | 2026-06-11 00:30:10 | OK | HH305 | N |
| 7718367 | SPD069530W | 3 | SPD-1 | 2026-06-11 00:30:35 | OK | HH307 | N |
| 7718368 | SPD042153W | 3 | SPD-2 | 2026-06-11 00:30:56 | OK | HH308 | N |
| 7718369 | NHW049238F | 1 | NHW-3 | 2026-06-11 00:32:07 | OK | HH101 | N |
| 7718370 | NHW050209N | 1 | NHW-4 | 2026-06-11 00:32:35 | OK | HH109 | N |
| 7718371 | NHW069654J | 1 | NHW-5 | 2026-06-11 00:33:29 | OK | HH103 | N |
| 7718372 | NHW057062N | 1 | NHW-2 | 2026-06-11 00:34:18 | OK | HH107 | N |
| 7718373 | NHW063442B | 1 | NHW-4 | 2026-06-11 00:34:35 | DM | HH109 | N |
| 7718374 | NHW068956Y | 1 | NHW-5 | 2026-06-11 00:34:54 | OK | HH103 | N |
| 7718375 | NHW050306C | 1 | NHW-3 | 2026-06-11 00:35:29 | OK | HH102 | N |
| 7718376 | NHW043343A | 1 | NHW-4 | 2026-06-11 00:36:15 | OK | HH108 | N |
| 7718377 | SCV048229Y | 2 | SCV-1 | 2026-06-11 00:42:24 | OK | HH202 | N |
| 7718378 | SCV065288E | 2 | SCV-3 | 2026-06-11 00:42:32 | OK | HH202 | N |
| 7718379 | SCV064523V | 2 | SCV-3 | 2026-06-11 00:42:36 | OK | HH204 | N |
| 7718380 | SCV066388P | 2 | SCV-2 | 2026-06-11 00:43:15 | OK | HH201 | N |
| 7718381 | SCV062576W | 2 | SCV-1 | 2026-06-11 00:43:19 | OK | HH204 | N |
| 7718382 | NHW046769A | 1 | NHW-5 | 2026-06-11 00:45:11 | OK | HH108 | N |
| 7718383 | NHW056385B | 1 | NHW-3 | 2026-06-11 00:45:18 | OK | HH104 | N |
| 7718384 | NHW063255Z | 1 | NHW-2 | 2026-06-11 00:45:25 | OK | HH106 | N |
| 7718385 | NHW052030E | 1 | NHW-5 | 2026-06-11 00:45:36 | OK | HH106 | N |
| 7718386 | SPD051360R | 3 | SPD-1 | 2026-06-11 00:46:15 | OK | HH309 | N |
| 7718387 | SPD071633Y | 3 | SPD-1 | 2026-06-11 00:46:38 | OK | HH302 | N |
| 7718388 | SPD042362E | 3 | SPD-2 | 2026-06-11 00:46:56 | OK | HH304 | N |
| 7718389 | SPD064609V | 3 | SPD-1 | 2026-06-11 00:47:28 | OK | HH302 | N |
| 7718390 | SPD063268N | 3 | SPD-2 | 2026-06-11 00:48:11 | OK | HH302 | N |
| 7718391 | SPD062024P | 3 | SPD-1 | 2026-06-11 00:48:26 | OK | HH305 | N |
| 7718392 | SPD065628P | 3 | SPD-2 | 2026-06-11 00:48:48 | OK | HH306 | N |
| 7718393 | NHW048121T | 1 | NHW-5 | 2026-06-11 01:30:39 | OK | HH103 | N |
| 7718394 | NHW058508A | 1 | NHW-1 | 2026-06-11 01:31:01 | OK | HH108 | N |
| 7718395 | NHW049839G | 1 | NHW-5 | 2026-06-11 01:31:24 | OK | HH109 | N |
| 7718396 | NHW050249C | 1 | NHW-1 | 2026-06-11 01:31:56 | OK | HH101 | N |
| 7718397 | NHW054329W | 1 | NHW-1 | 2026-06-11 01:32:17 | OK | HH107 | N |
| 7718398 | NHW067390K | 1 | NHW-2 | 2026-06-11 01:33:04 | OK | HH107 | N |
| 7718399 | NHW058072J | 1 | NHW-2 | 2026-06-11 01:33:16 | OK | HH108 | N |

… (1,565 more rows in the original file)
