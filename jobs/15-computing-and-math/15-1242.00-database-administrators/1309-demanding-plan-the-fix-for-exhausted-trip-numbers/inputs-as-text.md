# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Database\_Platform\_Manual\_r9.pdf

[Open the file](inputs/Database_Platform_Manual_r9.pdf) · PDF, 12 KB

```
--- page 1 of 5 ---
Corvane Mobility Services  |  DBP-001 r9  |  Internal
Page 1
Database Platform Manual
PostgreSQL 16 estate
Document
DBP-001, revision 9
In force from
2 March 2026
Owner
Rebecca Schmidt, Manager, Database Platforms
Applies to
All Tier 1 and Tier 2 databases run by Corvane Mobility Services for its client agencies
Replaces
Revision 8 (14 April 2025)
What changed in revision 9
Section
Change
4.3
Planning margin raised from 15 to 25 percent after CHG0046620 overran
5.2
Early release of superseded copies now needs the data owner in writing
7.4
Rebuild and swap procedure added
8.3
Backlog ceiling for the reporting feed added

--- page 2 of 5 ---
Corvane Mobility Services  |  DBP-001 r9  |  Internal
Page 2
1 About this manual
This manual says how we carry out change on our databases: who agrees it, when it can run, how much room
it may use and the order of work. It does not repeat the PostgreSQL documentation. For what a command
does, which lock it takes and what it will refuse, the PostgreSQL 16 documentation is the authority, and
whoever writes the change package is expected to have read the pages for every command in it.
“Must” means the package will be sent back without it. “Should” means you may do otherwise if the package
says why.
2 The estate
Database
Server
Tier
Client and use
tollprod
tollprod-db1 (standby db2)
1
BCMA tolling: posting, billing, interop, enforcement
tollrpt
tollrpt-db1
2
BCMA reporting, fed from tollprod by logical replication
fareprod
fareprod-db1 (standby db2)
1
Transit fare accounts, two client agencies
parkprod
parkprod-db1
2
Municipal parking permits and citations
cmsops
ops-db1
3
Internal job control, change records
The client agency is the data owner of its database. For tollprod and tollrpt that is BCMA, represented by its toll
systems manager.
3 Agreeing a change
Class
What it covers
Who agrees
Routine
Pre-approved, no lock beyond 4.2, under 5 GB written
Platform manager
Significant
Any change to Tier 1 that needs a window, or writes more than
100 GB
Change Advisory Board (CAB)
and data owner
Emergency
Service is down or will be within 24 hours
Duty manager, reviewed at next
CAB
3.1 CAB sits every Thursday at 14:00. Packages must be with the change manager, Gerald Haddad, by noon
on the Tuesday of the same week.
3.2 Work on production for a Significant change, including work done online beforehand, must not start before
the day after CAB has agreed it.
3.3 One package may cover several windows. A change that will need more than one window must be
presented whole.
4 Windows and locks
4.1 The Tier 1 window is Sunday 01:00 to 05:00 Central. Individual Sundays are withdrawn in the change
calendar, which takes precedence over this manual.
4.2 Outside a window, work on Tier 1 tables in use may take locks up to and including SHARE UPDATE
EXCLUSIVE for as long as needed. SHARE ROW EXCLUSIVE may be taken outside a window if it is held for
under 5 seconds and the session has lock_timeout set to 3 seconds or less. ACCESS EXCLUSIVE on a table
in use must be inside a window.
4.3 Planned time is rehearsed time plus 25 percent.

--- page 3 of 5 ---
Corvane Mobility Services  |  DBP-001 r9  |  Internal
Page 3
4.4 Inside a window allow 15 minutes at the start for stopping work and 15 minutes at the end for checks, as
well as the planned time of the steps. The total must not exceed 180 minutes. The last hour belongs to
backout.
4.5 Scheduled jobs that fall inside a window or would compete with the change must be listed in the package
with what is done about each.
5 Space
5.1 At least 15 percent of the /pgdata volume must stay free at all times, including at the peak of a change.
Show the peak in the package.
5.2 A superseded copy of a Tier 1 table is kept for 14 days after the swap. It may be released sooner if all four
of these are recorded in the package or the change record:
1. a full backup taken after the swap has passed its restore check;
2. foreign keys involving the replacement table have been validated;
3. the data owner has agreed in writing;
4. the platform manager has signed.
A superseded copy is not a table in use for the purposes of 4.2.
5.3 Data files must not be placed on /pgarch or /pgwal, temporarily or otherwise.
5.4 New storage counts from the day it is mounted, not the day it is promised.
6 Backups
6.1 Tier 1 full backup runs on Sunday at 06:00. The restore check finishes by 18:00 on the Tuesday after.
6.2 An extra full backup can be requested with one working day’s notice. Its restore check takes two working
days.
7 Changing the type of a column
7.1 Choosing a procedure. There are three. The package must say which is used for each table and why.
7.2 In place
7.3 Shadow column
7.4 Rebuild and swap
How
ALTER TABLE ... ALTER
COLUMN ... TYPE
New column, filled in batches,
names exchanged
New table beside the old, filled
online, names exchanged
Table unavailable
For the whole rewrite
Moments, at the exchange
Minutes, at the swap
Extra room
Table and indexes again, until
commit
Up to the table and indexes
again, not handed back
Table and indexes again, until
the old copy is released
Suits
Tables whose rewrite fits in a
window
Large tables with room for a
long run
Large tables with the room to
hold two copies
The procedures below are written for an ordinary table that nothing else depends on. Views, functions,
partitions, replication and foreign keys all add steps, and it is the author’s job to work those out from the
PostgreSQL documentation and the schema.
7.2 In place
1. Confirm the planned time fits the window and the room fits 5.1.

--- page 4 of 5 ---
Corvane Mobility Services  |  DBP-001 r9  |  Internal
Page 4
2. Stop the work that uses the table.
3. Remove whatever prevents the change, keeping its definition.
4. Alter the column. Where more than one column of a table is to change, do it in one statement so that the
table is rewritten once.
5. Put back what was removed. Analyze the table. Check.
7.3 Shadow column
1. Add the new column, empty.
2. Keep it filled for new and changed rows.
3. Fill the older rows in batches of no more than 50,000, pausing so that the reporting feed keeps to its limit
(8.1).
4. Prepare the constraints and indexes on the new column online.
5. In a window, exchange the names and move over everything that depended on the old column.
6. Drop the old column at a later window.
7.4 Rebuild and swap
1. Confirm the room under 5.1 and the release date of any other superseded copy on the volume.
2. Create the new table with the new type and everything else that the original carries.
3. Arrange for changes made to the original from now on to reach the copy.
4. Copy the rows in batches of no more than 250,000 per transaction, then build the remaining indexes.
5. Vacuum and analyze the copy. Compare counts and totals with the original.
6. In a window, stop the work that uses the table, swap the names in one transaction and move over
everything that depended on the original.
7. Check, then let work resume.
8. Release the superseded copy under 5.2.
7.5 A table should be rewritten once. Before choosing a date, look at what else on it is due to change.
8 Databases fed by logical replication
8.1 Reporting must not fall more than 15 minutes behind outside hours agreed with the reporting lead, Svetlana
Mitchell.
8.2 A change to a replicated table is a change to two databases. The package must cover both.
8.3 When the feed is stopped, tollprod keeps the WAL the subscriber has not yet taken. The backlog must be
planned to stay under 80 percent of max_slot_wal_keep_size. Past the limit the slot is lost and reporting has to
be loaded again from nothing, which took nine days in 2024. Count everything that writes WAL while the feed is
stopped, not only normal traffic.
8.4 max_slot_wal_keep_size may be raised for the length of a change if /pgwal keeps 25 percent free at the
worst point. Record the old value and put it back.
9 Long-running work
9.1 Batched work may run day and night. It must be restartable and must log how far it has got.

--- page 5 of 5 ---
Corvane Mobility Services  |  DBP-001 r9  |  Internal
Page 5
9.2 It must be stopped if posting delay goes over 2 seconds or the reporting feed over its limit.
9.3 Long-running work should not run during the month-end close (last day of the month to the 1st).
10 The change package
A Significant package is a Word document with its scripts as separate .sql files, numbered in the order they run.
The document must hold:
1. why the change is needed and the date by which it must be in, with the working;
2. every object that changes, in every database;
3. the procedure chosen for each table, with the figures behind it;
4. a dated timetable, including room on disk and reporting backlog at the worst points;
5. the steps, each with the script it runs, expected time, who does it, what to check and when to stop;
6. the backout for each stage, and the point after which there is none;
7. anything outside the databases that has to happen for the change to succeed, and by when.
Scripts must run as they stand. Generated statements are acceptable where the script generates them itself.
Scripts must be safe to stop on the first error.
11 Afterwards
Record actual times against planned in the change record within five working days. Send the rehearsal log and
any lesson for this manual to the owner.
```

## FW\_BCMA\_trip\_number\_ceiling.eml

[Open the file](inputs/FW_BCMA_trip_number_ceiling.eml) · email, 4 KB

```
From: Rebecca Schmidt <rebecca.schmidt@corvanemobility.com>
To: Tuan Salazar <tuan.salazar@corvanemobility.com>
Date: Mon, 12 Oct 2026 16:48:22 -0500
Subject: FW: BCMA trip number ceiling (CHG0051877)

Tuan,

This one is yours. Priya at BCMA will write to you directly with what she wants. Everything I have is below and in the change folder. Samuel started his leave this morning, so his log is all we will get from him.

Package goes to Gerald, to the manual, like any other. I sign the early-release line if you need one, but only if it is filled in properly.

I have answered what I can. Please don't wait on me for the rest, I'm travelling until the 21st.

Rebecca Schmidt
Manager, Database Platforms
Corvane Mobility Services, Austin


-----Original Message-----
From: Svetlana Mitchell
Sent: Monday, October 12, 2026 2:15 PM
To: Rebecca Schmidt
Subject: RE: BCMA trip number ceiling (CHG0051877)

Reporting's answer, after checking with the BCMA finance people:

Weekdays, no. They look at it all day and the contract says 15 minutes.
Weekends I can live with it being behind from midnight going into Saturday, as long as it has fully caught up by 8 pm Sunday. Two weekends are off the table. Oct 31/Nov 1 is month end, and Nov 14/15 is the Segment 4 opening, when their board will be watching the hourly numbers.

You can take the reporting database's own tables and views down in the same hours. The analysts' flags (rpt.trip_flag) are typed in by hand, so please don't lose those.

Svetlana


-----Original Message-----
From: Lars Robertson
Sent: Monday, October 12, 2026 11:02 AM
To: Rebecca Schmidt
Subject: RE: BCMA trip number ceiling (CHG0051877)

The extra 800 GB for tollprod is on a truck. Earliest I can have it zoned and mounted on both db1 and db2 is Tue Nov 17. I tried for sooner and there isn't a sooner.

Lars


-----Original Message-----
From: Christian Hayes
Sent: Friday, October 9, 2026 4:37 PM
To: Rebecca Schmidt; Samuel Espinoza
Subject: RE: BCMA trip number ceiling (CHG0051877)

From the roadside side:

If posting stops, the plazas hold on to trips and send them when it comes back. They are good for 6 hours at Sunday night volumes. Drivers see nothing.

You asked about the repeat messages. That is the 4.2 lane firmware that went on over the night of Aug 17. When an acknowledgement is slow the lane sends the same trip again. Posting throws the repeats away so there are no double charges and we have left it alone. The vendor's fix is down for the first quarter.

Christian


-----Original Message-----
From: Anna Hall
Sent: Friday, October 9, 2026 10:20 AM
To: Rebecca Schmidt
Subject: RE: BCMA trip number ceiling (CHG0051877)

Code scan attached to the change (trip_number_code_scan.csv). Most teams are fine or have a fix in a release that is already dated. The services run happily against either width of column, it is only a number past the old limit that hurts the ones still on 32 bits.

We can pull a fix forward into an earlier release if somebody tells us by the Friday before it ships.

Anna


-----Original Message-----
From: Samuel Espinoza
Sent: Thursday, October 8, 2026 6:55 PM
To: Rebecca Schmidt; Christian Hayes; Anna Hall; Lars Robertson; Svetlana Mitchell
Subject: BCMA trip number ceiling (CHG0051877)

All,

toll.trip numbers its rows with a 4-byte counter that stops at 2,147,483,647. We are in the last stretch. I am rehearsing the fix on staging this week and will leave the log in the folder.

One thing to keep in your back pocket. When we moved BCMA off the old vendor's system in May 2021 the counter was jumped from 309,214,880 to 640,000,000 to stay clear of their import. Nothing was ever issued in between, I checked again today and the hole is empty. So we could point the counter back at 309,214,881 and have about 330 million numbers to burn. One line, takes a second, and it would get us well into next year before anyone has to do anything hard. I mentioned it to Priya and she liked it.

The manual's rebuild procedure was the one that looked workable to me for the two big tables, but I have only been through the mechanics, not the whole plan.

Samuel
```

## LSIH\_Trip\_File\_Spec\_v3.2.pdf

[Open the file](inputs/LSIH_Trip_File_Spec_v3.2.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Lone Star Interop Hub  |  Trip exchange file specification 3.2
Page 1
Lone Star Interop Hub
Trip exchange file specification, version 3.2
Effective 1 July 2025. Issued by the Hub technical committee to all member agencies and their operators.
1 Purpose
A driver whose tag belongs to one agency uses the roads of others. Each night the agency that owns the road
(the home agency) sends the passages to the Hub, which routes them to the agency that holds the tag (the
away agency) for payment. This document sets out the outbound trip file and the rules for accepting it.
2 File naming and timing
TRP_home_away_yyyymmdd_seq.txt, plain ASCII, fixed width, one record per line. Files must arrive by 04:30
Central. Seq rises by one with each file sent to the same away agency. A missed night may be sent the
following night as a separate file.
3 Header record (type 01)
#
Field
Position
Format
Rule
1
REC_TYPE
1-2
N(2)
01
2
HOME_AGENCY
3-6
A(4)
Registered code
3
AWAY_AGENCY
7-10
A(4)
Registered code
4
FILE_SEQ
11-16
N(6)
Previous + 1
5
CREATED
17-30
N(14)
yyyymmddhhmmss, Central
6
RECORD_COUNT
31-38
N(8)
Detail records in file
7
TOTAL_CENTS
39-50
N(12)
Sum of AMOUNT
4 Trip record (type 10)
#
Field
Position
Format
Rule
1
REC_TYPE
1-2
N(2)
10
2
HOME_TRIP_NO
3-12
N(10)
Unsigned, zero filled. Never reused by a home agency.
See 5.2
3
HOME_DATE
13-20
N(8)
yyyymmdd
4
PASSAGE_TIME
21-26
N(6)
hhmmss, Central
5
TAG_SERIAL
27-46
A(20)
Left justified
6
PLAZA
47-50
N(4)
Home agency plaza number
7
AXLE_CLASS
51-52
N(2)
02 to 09
8
AMOUNT
53-60
N(8)
Cents, after any interop discount
9
FILLER
61-80
A(20)
Spaces
Trailer record (type 99) repeats fields 2 to 7 of the header.

--- page 2 of 3 ---
Lone Star Interop Hub  |  Trip exchange file specification 3.2
Page 2
5 Acceptance
5.1 The Hub checks the header and trailer first. Any disagreement rejects the file (R01 to R07).
5.2 Trip records must be in rising order of HOME_TRIP_NO. The first must be higher than the highest number
already accepted from that home agency for that away agency. A file that starts lower is taken as a repeat and
rejected whole (R14).
5.3 Single records are rejected for an unknown tag (R21), a date more than 45 days old (R22), or a
HOME_TRIP_NO the away agency cannot store (R25, see section 6).
5.4 A record not accepted within 45 days of HOME_DATE cannot be submitted again and the toll is the home
agency’s loss.
6 Member register at 1 October 2026
The storage profile states what the away agency’s own system can hold. Profile B stores HOME_TRIP_NO as
a 32-bit signed number, largest value 2147483647. Profile C stores the full ten digits.
Code
Member
Profile
Since
BCMA
Blackland Corridor Mobility Authority
C
2021
BZTA
Brazos Tollway Association
C
2022
CPLT
Coastal Plain Turnpike
C
2023
EPMA
Trans-Pecos Mobility Alliance
C
2024
GVCC
Guadalupe Valley Causeway Commission
C
2022
MTXT
Metroplex Express Tolls
C
2019
NGRT
North Grand Regional Tollway
C
2023
OKTC
Red River Turnpike Commission
C
2021
PHMA
Panhandle Mobility Authority
C
2025
RGTB
Rio Grande Toll Bridge System
C
2024
SPCA
Sabine Pass Causeway Authority
B
2018
6.1 A change of profile is asked for by the home agency affected, through the Hub service desk, and agreed
with the away agency. Allow 20 working days from the request for retest and release.
7 Acknowledgement file
The away agency returns one record per trip with HOME_TRIP_NO, HOME_DATE, a two-character disposition
and the amount accepted. Acknowledgements may arrive up to 10 days after the trip file.

--- page 3 of 3 ---
Lone Star Interop Hub  |  Trip exchange file specification 3.2
Page 3
8 Result codes
Code
Meaning
Level
R00
Accepted
File
R01-R07
Header or trailer does not agree
File
R14
HOME_TRIP_NO not higher than last accepted
File
R21
Tag not known
Record
R22
Too old
Record
R25
HOME_TRIP_NO cannot be stored by away agency
Record
```

## change\_calendar\_Q4\_2026.xlsx

[Open the file](inputs/change_calendar_Q4_2026.xlsx) · Excel workbook, 9 KB

**Sheet: Calendar**

| From | To | Database | What | Owner | State | Notes |
|---|---|---|---|---|---|---|
| 2026-10-01 | 2026-10-01 | tollprod | Month-end close, September | Anna Hall | Done |   |
| 2026-10-04 | 2026-10-04 | parkprod | Permit renewal load | Platforms | Done | CHG0051702 |
| 2026-10-11 | 2026-10-11 | tollprod | Minor index tidy-up, roadside schema | Samuel Espinoza | Done | CHG0051790 |
| 2026-10-14 | 2026-10-14 | all | Application release 26.10 | Anna Hall | Agreed |   |
| 2026-10-15 | 2026-10-15 |   | CAB | Gerald Haddad |   | Agenda closed 13 Oct noon |
| 2026-10-18 | 2026-10-18 | tollprod | Storage controller firmware, db1 and db2 | Lars Robertson | Agreed | CHG0051811. Uses the whole window |
| 2026-10-22 | 2026-10-22 |   | CAB | Gerald Haddad |   | Packages by noon 20 Oct |
| 2026-10-24 | 2026-10-24 | fareprod | Fare table update | Platforms | Agreed | CHG0051840 |
| 2026-10-25 | 2026-10-25 | parkprod | Monthly patch | Platforms | Agreed |   |
| 2026-10-29 | 2026-10-29 |   | CAB | Gerald Haddad |   | Packages by noon 27 Oct |
| 2026-10-31 | 2026-11-01 | tollprod, tollrpt | Month-end close, October. No change on either database | Anna Hall | Fixed | Clocks also go back at 02:00 on 1 Nov |
| 2026-11-05 | 2026-11-05 |   | CAB | Gerald Haddad |   | Packages by noon 3 Nov |
| 2026-11-08 | 2026-11-08 | fareprod | Standby rebuild | Platforms | Proposed | No effect on tollprod |
| 2026-11-11 | 2026-11-11 | all | Application release 26.11 | Anna Hall | Planned | Last application release before the holiday freeze |
| 2026-11-12 | 2026-11-12 |   | CAB | Gerald Haddad |   | Last before the freeze |
| 2026-11-14 | 2026-11-16 | tollprod, tollrpt | BCMA 290 East Connector, Segment 4 opens to traffic Sat 14 Nov. No change on either database 14 to 16 Nov | Christian Hayes | Fixed | BCMA traffic forecast: posted trips up 35 percent across the system from opening day |
| 2026-11-17 | 2026-11-17 | tollprod | Extra storage mounted, db1 and db2 | Lars Robertson | Proposed |   |
| 2026-11-20 | 2027-01-04 | all | Holiday freeze. Emergency changes only, for databases and applications | Gerald Haddad | Fixed | Both dates included |
| 2026-11-26 | 2026-11-26 |   | Thanksgiving |   |   |   |
| 2026-11-30 | 2026-12-01 | tollprod, tollrpt | Month-end close, November | Anna Hall | Fixed |   |
| 2026-12-31 | 2027-01-01 | tollprod, tollrpt | Year-end close | Anna Hall | Fixed |   |
| 2027-01-06 | 2027-01-06 | all | Application release 26.12 | Anna Hall | Planned | Moved from 9 Dec because of the freeze |
| 2027-01-07 | 2027-01-07 |   | CAB | Gerald Haddad |   | First after the freeze |

**Sheet: Tier 1 windows tollprod**

| Sunday | Hours (Central) | State | Reason |
|---|---|---|---|
| 2026-10-18 | 01:00-05:00 | Taken | CHG0051811 storage firmware |
| 2026-10-25 | 01:00-05:00 | Open |   |
| 2026-11-01 | 01:00-05:00 | Withdrawn | Month-end close |
| 2026-11-08 | 01:00-05:00 | Open |   |
| 2026-11-15 | 01:00-05:00 | Withdrawn | Segment 4 opening weekend |
| 2026-11-22 | 01:00-05:00 | Withdrawn | Holiday freeze |
| 2026-11-29 | 01:00-05:00 | Withdrawn | Holiday freeze |
| 2026-12-06 | 01:00-05:00 | Withdrawn | Holiday freeze |
| 2026-12-13 | 01:00-05:00 | Withdrawn | Holiday freeze |
| 2026-12-20 | 01:00-05:00 | Withdrawn | Holiday freeze |
| 2026-12-27 | 01:00-05:00 | Withdrawn | Holiday freeze |
| 2027-01-03 | 01:00-05:00 | Withdrawn | Holiday freeze |
| 2027-01-10 | 01:00-05:00 | Open |   |
| 2027-01-17 | 01:00-05:00 | Open |   |
| 2027-01-24 | 01:00-05:00 | Open |   |
| 2027-01-31 | 01:00-05:00 | Open |   |

**Sheet: Scheduled jobs**

| Job | Database | Runs | Time (Central) | What it does | Owner |
|---|---|---|---|---|---|
| posting-monitor | tollprod | every minute | 00:00-24:00 | Alerts on posting delay | Roadside |
| trip-stage-clear | tollprod | daily | 03:40 | Deletes roadside.trip\_stage rows older than 3 days | Roadside |
| billing-run | tollprod | daily | 23:30, usually done by 02:40 | Invoice lines for the day's trips | Billing |
| interop-sender | tollprod | daily | 02:30 | interop.build\_outbound for each partner, then file transfer. File due at the hub 04:30 | Interop |
| interop-receiver | tollprod | daily | every 2 hours from 05:15 | interop.apply\_acks | Interop |
| trip-partition | tollprod | monthly, 25th | 02:15 | select toll.ensure\_trip\_partition(3) | Platforms |
| plaza-month-refresh | tollprod | daily | 04:10 | refresh materialized view concurrently toll.mv\_plaza\_month | Reporting |
| audit-trim | tollprod | Saturday | 22:00 | Deletes audit.trip\_change rows older than 155 days | Platforms |
| statement-batch | tollprod | monthly, 3rd | 20:00 | billing.render\_batch for the closed cycle | Billing |
| registration-block | tollprod | Wednesday | 21:00 | County file | Enforcement |
| full-backup-t1 | tollprod | Sunday | 06:00, about 5 hours | Full backup; restore check finishes Tuesday 18:00 | Platforms |
| rpt-partition | tollrpt | monthly, 24th | 02:15 | Adds the matching partition ahead of tollprod | Reporting |
| rpt-feed-refresh | tollrpt | monthly, 25th | 04:30 | alter subscription sub\_rpt refresh publication | Reporting |
| rpt-daily-revenue | tollrpt | daily | 05:00 | refresh materialized view concurrently rpt.mv\_daily\_revenue | Reporting |
| rpt-board-snapshot | tollrpt | monthly, 2nd | 06:30 | Fills rpt.board\_snapshot | Reporting |
| rpt-backup | tollrpt | Sunday | 21:00 | Full backup | Platforms |

## rehearsal\_tollstg\_2026-10.log

[Open the file](inputs/rehearsal_tollstg_2026-10.log) · log, 14 KB

```
tollstg-db1  |  typescript of rehearsal sessions 5-11 Oct 2026  |  S. Espinoza
Box is the same build as tollprod-db1 (same CPU, memory, disk layout) and was restored from
the Sunday 4 Oct backup, so row counts are a week behind production.
\timing is on throughout. I trimmed prompts and the odd typo, nothing else.
maintenance_work_mem 8GB, max_parallel_maintenance_workers 4, default_transaction_isolation read committed
==========================================================================================

### RUN 1  straight ALTER on toll.trip (manual 7.2)
[2026-10-05 08:12:40] views on toll.trip dropped by hand first, inbound foreign keys left on
tollstg=# ALTER TABLE toll.trip ALTER COLUMN trip_id TYPE bigint;
^CCancel request sent
ERROR:  canceling statement due to user request
Time: 14711200.799 ms (04:05:11.200)
[2026-10-05 12:17:51] stopped it. 30 of 96 partitions had been rewritten, every session touching toll.trip was waiting the whole time

### RUN 2  shadow column on toll.trip (manual 7.3)
[2026-10-06 07:30:05] tollrpt-stg subscribed to this box for this run, same settings as production
tollstg=# ALTER TABLE toll.trip ADD COLUMN trip_id_new bigint;
ALTER TABLE
Time: 61.240 ms (00:00.061)
tollstg=# \i backfill_shadow.sql     -- 50,000 rows a batch, commit each batch
[2026-10-06 07:41:00] pause   0 ms   2h00m    29.2 M rows updated   (14.6 M rows/hour)   reporting lag: climbing, 1h52m behind after 2 hours
[2026-10-06 10:06:00] pause 250 ms   2h00m    19.6 M rows updated   (9.8 M rows/hour)   reporting lag: climbing, 48m behind after 2 hours
[2026-10-06 12:31:00] pause 500 ms   2h00m    14.8 M rows updated   (7.4 M rows/hour)   reporting lag: climbing slowly, 17m behind after 2 hours
[2026-10-06 14:56:00] pause 700 ms   2h00m    12.4 M rows updated   (6.2 M rows/hour)   reporting lag: flat, 2-4 m
[2026-10-06 17:21:00] 6.2 M rows/hour is the most the reporting feed keeps up with. It is one apply process however many tables it feeds.
restored the box from backup before the next run

### RUN 3  rebuild of toll.trip beside the original (manual 7.4)
[2026-10-07 00:05:12] copy table built with the wide column, primary key in place, other indexes left until after. Copy table not published.
tollstg=# \i copy_trip.sql           -- commits every 250,000 rows; one line per month
trip_y2019m01: 7,881,760 rows
Time: 281035.311 ms (04:41.035)
trip_y2019m02: 7,910,984 rows
Time: 299688.912 ms (04:59.689)
trip_y2019m03: 8,869,205 rows
Time: 331584.576 ms (05:31.584)
trip_y2019m04: 9,067,282 rows
Time: 357559.917 ms (05:57.560)
trip_y2019m05: 9,728,967 rows
Time: 364019.788 ms (06:04.019)
trip_y2019m06: 9,715,108 rows
Time: 355401.572 ms (05:55.401)
trip_y2019m07: 9,531,824 rows
Time: 357782.543 ms (05:57.782)
trip_y2019m08: 10,064,380 rows
Time: 357319.129 ms (05:57.319)
trip_y2019m09: 9,789,264 rows
Time: 363216.036 ms (06:03.215)
trip_y2019m10: 10,543,758 rows
Time: 410217.583 ms (06:50.217)
trip_y2019m11: 10,179,872 rows
Time: 391659.925 ms (06:31.659)
trip_y2019m12: 10,436,517 rows
Time: 388335.508 ms (06:28.335)
trip_y2020m01: 9,781,269 rows
Time: 367321.259 ms (06:07.321)
trip_y2020m02: 9,812,298 rows
Time: 379001.393 ms (06:19.001)
trip_y2020m03: 11,356,663 rows
Time: 446804.013 ms (07:26.804)
trip_y2020m04: 5,149,779 rows
Time: 203466.562 ms (03:23.466)
trip_y2020m05: 5,399,881 rows
Time: 202615.101 ms (03:22.615)
trip_y2020m06: 9,191,099 rows
Time: 353412.419 ms (05:53.412)
trip_y2020m07: 9,433,056 rows
Time: 371563.374 ms (06:11.563)
trip_y2020m08: 9,853,683 rows
Time: 348004.766 ms (05:48.004)
trip_y2020m09: 9,521,852 rows
Time: 339636.627 ms (05:39.636)
trip_y2020m10: 10,194,103 rows
Time: 389697.872 ms (06:29.698)
trip_y2020m11: 9,459,183 rows
Time: 361759.792 ms (06:01.760)
trip_y2020m12: 9,642,577 rows
Time: 342814.821 ms (05:42.814)
trip_y2021m01: 12,086,909 rows
Time: 474819.532 ms (07:54.819)
trip_y2021m02: 11,576,803 rows
Time: 410041.664 ms (06:50.041)
trip_y2021m03: 13,463,863 rows
Time: 518782.431 ms (08:38.782)
trip_y2021m04: 13,686,095 rows
Time: 486345.901 ms (08:06.345)
trip_y2021m05: 14,376,626 rows
Time: 530366.857 ms (08:50.366)
trip_y2021m06: 14,127,237 rows
Time: 505029.166 ms (08:25.029)
trip_y2021m07: 14,011,227 rows
Time: 497760.181 ms (08:17.760)
trip_y2021m08: 14,463,437 rows
Time: 570422.247 ms (09:30.422)
trip_y2021m09: 14,234,887 rows
Time: 524430.050 ms (08:44.429)
trip_y2021m10: 15,035,643 rows
Time: 568900.301 ms (09:28.900)
trip_y2021m11: 14,175,862 rows
Time: 551510.098 ms (09:11.510)
trip_y2021m12: 14,770,054 rows
Time: 538571.733 ms (08:58.571)
trip_y2022m01: 13,978,893 rows
Time: 503080.753 ms (08:23.080)
trip_y2022m02: 13,855,100 rows
Time: 488040.165 ms (08:08.040)
trip_y2022m03: 15,491,167 rows
Time: 605394.955 ms (10:05.394)
trip_y2022m04: 16,157,208 rows
Time: 624233.908 ms (10:24.234)
trip_y2022m05: 16,146,150 rows
Time: 595214.735 ms (09:55.214)
trip_y2022m06: 16,413,113 rows
Time: 627952.864 ms (10:27.952)
trip_y2022m07: 16,629,638 rows
Time: 646160.706 ms (10:46.160)
trip_y2022m08: 17,151,487 rows
Time: 669207.857 ms (11:09.207)
trip_y2022m09: 16,267,725 rows
Time: 595257.854 ms (09:55.257)
trip_y2022m10: 17,437,212 rows
Time: 688636.526 ms (11:28.636)
trip_y2022m11: 16,617,897 rows
Time: 619595.908 ms (10:19.595)
trip_y2022m12: 16,626,734 rows
Time: 623381.842 ms (10:23.381)
trip_y2023m01: 15,979,828 rows
Time: 623794.859 ms (10:23.794)
trip_y2023m02: 15,732,974 rows
Time: 592515.083 ms (09:52.514)
trip_y2023m03: 18,142,887 rows
Time: 643965.835 ms (10:43.965)
trip_y2023m04: 17,953,380 rows
Time: 659844.394 ms (10:59.844)
trip_y2023m05: 19,005,047 rows
Time: 745511.983 ms (12:25.511)
trip_y2023m06: 18,671,304 rows
Time: 712826.476 ms (11:52.826)
trip_y2023m07: 18,724,309 rows
Time: 718501.945 ms (11:58.501)
trip_y2023m08: 19,286,007 rows
Time: 748932.426 ms (12:28.932)
trip_y2023m09: 18,507,894 rows
Time: 730816.358 ms (12:10.816)
trip_y2023m10: 19,535,544 rows
Time: 741165.437 ms (12:21.164)
trip_y2023m11: 18,225,659 rows
Time: 697878.613 ms (11:37.879)
trip_y2023m12: 19,102,610 rows
Time: 724415.618 ms (12:04.415)
trip_y2024m01: 17,765,232 rows
Time: 683924.161 ms (11:23.924)
trip_y2024m02: 17,940,969 rows
Time: 709420.475 ms (11:49.420)
trip_y2024m03: 20,622,110 rows
Time: 725088.606 ms (12:05.089)
trip_y2024m04: 20,126,049 rows
Time: 710696.516 ms (11:50.696)
trip_y2024m05: 20,985,131 rows
Time: 814390.095 ms (13:34.389)
trip_y2024m06: 20,790,736 rows
Time: 807535.376 ms (13:27.535)
trip_y2024m07: 21,149,245 rows
Time: 749803.028 ms (12:29.802)
trip_y2024m08: 21,279,614 rows
Time: 784821.224 ms (13:04.821)
trip_y2024m09: 21,196,621 rows
Time: 790651.895 ms (13:10.651)
trip_y2024m10: 21,755,092 rows
Time: 795949.313 ms (13:15.949)
trip_y2024m11: 20,724,385 rows
Time: 781941.220 ms (13:01.940)
trip_y2024m12: 21,036,476 rows
Time: 801446.391 ms (13:21.446)
trip_y2025m01: 20,332,031 rows
Time: 777986.913 ms (12:57.987)
trip_y2025m02: 19,358,509 rows
Time: 766589.251 ms (12:46.589)
trip_y2025m03: 22,072,534 rows
Time: 809257.536 ms (13:29.257)
trip_y2025m04: 22,217,150 rows
Time: 830615.800 ms (13:50.615)
trip_y2025m05: 23,716,357 rows
Time: 871127.422 ms (14:31.127)
trip_y2025m06: 23,490,604 rows
Time: 896086.433 ms (14:56.086)
trip_y2025m07: 23,233,456 rows
Time: 863012.397 ms (14:23.012)
trip_y2025m08: 24,242,584 rows
Time: 954373.733 ms (15:54.373)
trip_y2025m09: 23,122,196 rows
Time: 841464.315 ms (14:01.464)
trip_y2025m10: 24,880,280 rows
Time: 907321.041 ms (15:07.321)
trip_y2025m11: 22,892,096 rows
Time: 867767.282 ms (14:27.767)
trip_y2025m12: 23,523,255 rows
Time: 911239.635 ms (15:11.239)
trip_y2026m01: 21,895,812 rows
Time: 822644.204 ms (13:42.644)
trip_y2026m02: 21,777,026 rows
Time: 852548.156 ms (14:12.548)
trip_y2026m03: 24,811,131 rows
Time: 919683.300 ms (15:19.683)
trip_y2026m04: 25,209,659 rows
Time: 953129.855 ms (15:53.129)
trip_y2026m05: 25,595,978 rows
Time: 999423.462 ms (16:39.423)
trip_y2026m06: 25,260,189 rows
Time: 896315.893 ms (14:56.316)
trip_y2026m07: 25,590,029 rows
Time: 974658.772 ms (16:14.658)
trip_y2026m08: 26,086,814 rows
Time: 957678.526 ms (15:57.678)
trip_y2026m09: 25,801,629 rows
Time: 1011776.163 ms (16:51.776)
trip_y2026m10: 2,789,569 rows
Time: 101706.090 ms (01:41.706)
trip_y2026m11: 0 rows
trip_y2026m12: 0 rows
[2026-10-07 16:15:21] copy done, reporting lag never above 3m40s
-- index unique (lane_id, passage_ts, trip_date)
Time: 5561135.589 ms (01:32:41.135)
-- index (account_id, trip_date)
Time: 4299022.106 ms (01:11:39.022)
-- index (plate_state, plate_no, trip_date) where account_id is null
Time: 1661859.405 ms (27:41.859)
-- index (last_modified)
Time: 3663562.916 ms (01:01:03.562)
tollstg=# VACUUM (FREEZE, ANALYZE) ...
VACUUM
Time: 5832000.933 ms (01:37:12.000)
-- row counts and fare totals by month, old against new: 96 of 96 agree
Time: 2664000.611 ms (44:24.000)
 new table, heap + indexes |  438 GB
 WAL written during run    |  455 GB
[2026-10-07 22:50:08] finished

### RUN 4  swap of names, toll.trip
[2026-10-07 23:10:08] renames, counter, inbound foreign keys re-added without checking old rows
Time: 128400.022 ms (02:08.400)
-- then checked the old rows online
tollstg=# ALTER TABLE billing.invoice_line VALIDATE CONSTRAINT invoice_line_trip_fk;
ALTER TABLE
Time: 7488000.726 ms (02:04:48.000)
[2026-10-08 01:17:06] no publication on this box for runs 4, 6 and 7, and no application traffic

### RUN 5  rebuild of billing.invoice_line, first go
[2026-10-08 06:10:00] old copy of toll.trip still on disk
ids 1M-50M: 34,083,372 rows
Time: 1115456.349 ms (18:35.456)
ids 50M-100M: 34,727,082 rows
Time: 1136523.202 ms (18:56.523)
ids 100M-150M: 35,737,075 rows
Time: 1169577.032 ms (19:29.577)
ERROR:  could not extend file "base/16402/918823.41": No space left on device
HINT:  Check free disk space.
[2026-10-08 07:07:05] staging volume is 2,000 GB, smaller than production. Dropped the old toll.trip, started over.

### RUN 6  rebuild of billing.invoice_line, second go
tollstg=# \i copy_invoice_line.sql   -- by invoice_line_id, commits every 250,000 rows
ids 0M-50M: 34,993,260 rows
Time: 1171283.376 ms (19:31.282)
ids 50M-100M: 35,957,805 rows
Time: 1173119.286 ms (19:33.119)
ids 100M-150M: 32,156,668 rows
Time: 1022708.188 ms (17:02.707)
ids 150M-200M: 36,733,081 rows
Time: 1180012.613 ms (19:40.012)
ids 200M-250M: 36,490,823 rows
Time: 1245582.399 ms (20:45.582)
ids 250M-300M: 32,932,284 rows
Time: 1042193.859 ms (17:22.193)
ids 300M-350M: 37,555,683 rows
Time: 1167484.439 ms (19:27.484)
ids 350M-400M: 31,382,539 rows
Time: 1000053.509 ms (16:40.053)
ids 400M-450M: 34,779,885 rows
Time: 1111167.016 ms (18:31.166)
ids 450M-500M: 31,616,450 rows
Time: 991099.482 ms (16:31.099)
ids 500M-550M: 32,319,966 rows
Time: 1017349.290 ms (16:57.349)
ids 550M-600M: 35,420,974 rows
Time: 1120485.097 ms (18:40.484)
ids 600M-650M: 35,882,967 rows
Time: 1220899.975 ms (20:20.899)
ids 650M-700M: 34,323,960 rows
Time: 1078084.067 ms (17:58.083)
ids 700M-750M: 32,710,112 rows
Time: 1070884.160 ms (17:50.884)
ids 750M-800M: 34,777,185 rows
Time: 1129507.302 ms (18:49.507)
ids 800M-850M: 34,111,602 rows
Time: 1078001.041 ms (17:58.001)
ids 850M-900M: 33,664,534 rows
Time: 1153387.910 ms (19:13.387)
ids 900M-950M: 33,848,804 rows
Time: 1128997.752 ms (18:48.997)
ids 950M-1000M: 34,205,950 rows
Time: 1064938.259 ms (17:44.938)
ids 1000M-1050M: 33,569,103 rows
Time: 1084166.682 ms (18:04.166)
ids 1050M-1100M: 31,864,010 rows
Time: 1084681.387 ms (18:04.681)
ids 1100M-1150M: 34,445,486 rows
Time: 1172422.930 ms (19:32.423)
ids 1150M-1200M: 32,977,216 rows
Time: 1120878.389 ms (18:40.878)
ids 1200M-1250M: 36,486,363 rows
Time: 1144801.396 ms (19:04.801)
ids 1250M-1300M: 37,606,677 rows
Time: 1230084.056 ms (20:30.084)
ids 1300M-1350M: 36,158,123 rows
Time: 1135109.124 ms (18:55.109)
ids 1350M-1400M: 33,293,708 rows
Time: 1107424.252 ms (18:27.424)
ids 1400M-1450M: 34,305,772 rows
Time: 1155534.774 ms (19:15.534)
ids 1450M-1500M: 36,114,731 rows
Time: 1182386.317 ms (19:42.386)

… (the rest is in the original file)
```

## relation\_sizes\_2026-10-12.csv

[Open the file](inputs/relation_sizes_2026-10-12.csv) · CSV table, 22 KB

| database | schemaname | relname | relkind | partition\_of | est\_rows | heap\_bytes | index\_bytes | toast\_bytes | total\_bytes |
|---|---|---|---|---|---|---|---|---|---|
| tollprod | toll | trip\_y2019m01 | table | toll.trip | 7881760 | 1243627520 | 946470912 | 8192 | 2190106624 |
| tollprod | toll | trip\_y2019m02 | table | toll.trip | 7910984 | 1237827584 | 960184320 | 8192 | 2198020096 |
| tollprod | toll | trip\_y2019m03 | table | toll.trip | 8869205 | 1418043392 | 1043308544 | 8192 | 2461360128 |
| tollprod | toll | trip\_y2019m04 | table | toll.trip | 9067282 | 1436090368 | 1064558592 | 8192 | 2500657152 |
| tollprod | toll | trip\_y2019m05 | table | toll.trip | 9728967 | 1526022144 | 1150246912 | 8192 | 2676277248 |
| tollprod | toll | trip\_y2019m06 | table | toll.trip | 9715108 | 1546395648 | 1159692288 | 8192 | 2706096128 |
| tollprod | toll | trip\_y2019m07 | table | toll.trip | 9531824 | 1498464256 | 1162469376 | 8192 | 2660941824 |
| tollprod | toll | trip\_y2019m08 | table | toll.trip | 10064380 | 1615347712 | 1207549952 | 8192 | 2822905856 |
| tollprod | toll | trip\_y2019m09 | table | toll.trip | 9789264 | 1550786560 | 1196728320 | 8192 | 2747523072 |
| tollprod | toll | trip\_y2019m10 | table | toll.trip | 10543758 | 1665286144 | 1249984512 | 8192 | 2915278848 |
| tollprod | toll | trip\_y2019m11 | table | toll.trip | 10179872 | 1630117888 | 1206083584 | 8192 | 2836209664 |
| tollprod | toll | trip\_y2019m12 | table | toll.trip | 10436517 | 1667702784 | 1250738176 | 8192 | 2918449152 |
| tollprod | toll | trip\_y2020m01 | table | toll.trip | 9781269 | 1530445824 | 1200308224 | 8192 | 2730762240 |
| tollprod | toll | trip\_y2020m02 | table | toll.trip | 9812298 | 1527709696 | 1166655488 | 8192 | 2694373376 |
| tollprod | toll | trip\_y2020m03 | table | toll.trip | 11356663 | 1775099904 | 1369825280 | 8192 | 3144933376 |
| tollprod | toll | trip\_y2020m04 | table | toll.trip | 5149779 | 821690368 | 621060096 | 8192 | 1442758656 |
| tollprod | toll | trip\_y2020m05 | table | toll.trip | 5399881 | 844685312 | 633905152 | 8192 | 1478598656 |
| tollprod | toll | trip\_y2020m06 | table | toll.trip | 9191099 | 1444249600 | 1114947584 | 8192 | 2559205376 |
| tollprod | toll | trip\_y2020m07 | table | toll.trip | 9433056 | 1485094912 | 1132814336 | 8192 | 2617917440 |
| tollprod | toll | trip\_y2020m08 | table | toll.trip | 9853683 | 1549860864 | 1210032128 | 8192 | 2759901184 |
| tollprod | toll | trip\_y2020m09 | table | toll.trip | 9521852 | 1529954304 | 1148944384 | 8192 | 2678906880 |
| tollprod | toll | trip\_y2020m10 | table | toll.trip | 10194103 | 1622982656 | 1248788480 | 8192 | 2871779328 |
| tollprod | toll | trip\_y2020m11 | table | toll.trip | 9459183 | 1504960512 | 1109123072 | 8192 | 2614091776 |
| tollprod | toll | trip\_y2020m12 | table | toll.trip | 9642577 | 1514897408 | 1128529920 | 8192 | 2643435520 |
| tollprod | toll | trip\_y2021m01 | table | toll.trip | 12086909 | 1935253504 | 1476468736 | 8192 | 3411730432 |
| tollprod | toll | trip\_y2021m02 | table | toll.trip | 11576803 | 1826177024 | 1395884032 | 8192 | 3222069248 |
| tollprod | toll | trip\_y2021m03 | table | toll.trip | 13463863 | 2109669376 | 1587478528 | 8192 | 3697156096 |
| tollprod | toll | trip\_y2021m04 | table | toll.trip | 13686095 | 2197962752 | 1665736704 | 8192 | 3863707648 |
| tollprod | toll | trip\_y2021m05 | table | toll.trip | 14376626 | 2301886464 | 1720442880 | 8192 | 4022337536 |
| tollprod | toll | trip\_y2021m06 | table | toll.trip | 14127237 | 2246270976 | 1664196608 | 8192 | 3910475776 |
| tollprod | toll | trip\_y2021m07 | table | toll.trip | 14011227 | 2177228800 | 1717526528 | 8192 | 3894763520 |
| tollprod | toll | trip\_y2021m08 | table | toll.trip | 14463437 | 2251497472 | 1747517440 | 8192 | 3999023104 |
| tollprod | toll | trip\_y2021m09 | table | toll.trip | 14234887 | 2209701888 | 1748140032 | 8192 | 3957850112 |
| tollprod | toll | trip\_y2021m10 | table | toll.trip | 15035643 | 2341486592 | 1836498944 | 8192 | 4177993728 |
| tollprod | toll | trip\_y2021m11 | table | toll.trip | 14175862 | 2238267392 | 1701568512 | 8192 | 3939844096 |
| tollprod | toll | trip\_y2021m12 | table | toll.trip | 14770054 | 2340478976 | 1761968128 | 8192 | 4102455296 |
| tollprod | toll | trip\_y2022m01 | table | toll.trip | 13978893 | 2237120512 | 1660944384 | 8192 | 3898073088 |
| tollprod | toll | trip\_y2022m02 | table | toll.trip | 13855100 | 2169135104 | 1642471424 | 8192 | 3811614720 |
| tollprod | toll | trip\_y2022m03 | table | toll.trip | 15491167 | 2492825600 | 1832370176 | 8192 | 4325203968 |
| tollprod | toll | trip\_y2022m04 | table | toll.trip | 16157208 | 2538676224 | 1935220736 | 8192 | 4473905152 |
| tollprod | toll | trip\_y2022m05 | table | toll.trip | 16146150 | 2589040640 | 1929166848 | 8192 | 4518215680 |
| tollprod | toll | trip\_y2022m06 | table | toll.trip | 16413113 | 2593775616 | 1921949696 | 8192 | 4515733504 |
| tollprod | toll | trip\_y2022m07 | table | toll.trip | 16629638 | 2655551488 | 1949696000 | 8192 | 4605255680 |
| tollprod | toll | trip\_y2022m08 | table | toll.trip | 17151487 | 2752053248 | 2064351232 | 8192 | 4816412672 |
| tollprod | toll | trip\_y2022m09 | table | toll.trip | 16267725 | 2545606656 | 1914372096 | 8192 | 4459986944 |
| tollprod | toll | trip\_y2022m10 | table | toll.trip | 17437212 | 2801082368 | 2129862656 | 8192 | 4930953216 |
| tollprod | toll | trip\_y2022m11 | table | toll.trip | 16617897 | 2606047232 | 1971339264 | 8192 | 4577394688 |
| tollprod | toll | trip\_y2022m12 | table | toll.trip | 16626734 | 2598141952 | 1950605312 | 8192 | 4548755456 |
| tollprod | toll | trip\_y2023m01 | table | toll.trip | 15979828 | 2548629504 | 1886339072 | 8192 | 4434976768 |
| tollprod | toll | trip\_y2023m02 | table | toll.trip | 15732974 | 2497544192 | 1882152960 | 8192 | 4379705344 |
| tollprod | toll | trip\_y2023m03 | table | toll.trip | 18142887 | 2855870464 | 2195415040 | 8192 | 5051293696 |
| tollprod | toll | trip\_y2023m04 | table | toll.trip | 17953380 | 2823708672 | 2177589248 | 8192 | 5001306112 |
| tollprod | toll | trip\_y2023m05 | table | toll.trip | 19005047 | 3001147392 | 2321850368 | 8192 | 5323005952 |
| tollprod | toll | trip\_y2023m06 | table | toll.trip | 18671304 | 2962735104 | 2247827456 | 8192 | 5210570752 |
| tollprod | toll | trip\_y2023m07 | table | toll.trip | 18724309 | 2909855744 | 2202902528 | 8192 | 5112766464 |
| tollprod | toll | trip\_y2023m08 | table | toll.trip | 19286007 | 3009708032 | 2276941824 | 8192 | 5286658048 |
| tollprod | toll | trip\_y2023m09 | table | toll.trip | 18507894 | 2922176512 | 2214248448 | 8192 | 5136433152 |
| tollprod | toll | trip\_y2023m10 | table | toll.trip | 19535544 | 3138134016 | 2308358144 | 8192 | 5446500352 |
| tollprod | toll | trip\_y2023m11 | table | toll.trip | 18225659 | 2868641792 | 2199371776 | 8192 | 5068021760 |

… (199 more rows in the original file)

## sequence\_samples\_tollprod.csv

[Open the file](inputs/sequence_samples_tollprod.csv) · CSV table, 851 KB

| sampled\_at | schemaname | sequencename | data\_type | increment\_by | cache\_size | last\_value |
|---|---|---|---|---|---|---|
| 2025-09-01 05:55:03 | account | account\_account\_id\_seq | bigint | 1 | 1 | 3594015 |
| 2025-09-01 05:55:04 | account | address\_address\_id\_seq | bigint | 1 | 1 | 5186213 |
| 2025-09-01 05:55:03 | account | contact\_log\_contact\_id\_seq | bigint | 1 | 1 | 71503653 |
| 2025-09-01 05:55:02 | account | holder\_holder\_id\_seq | bigint | 1 | 1 | 4332300 |
| 2025-09-01 05:55:02 | account | ledger\_ledger\_id\_seq | bigint | 1 | 1 | 2618409603 |
| 2025-09-01 05:55:03 | account | tag\_tag\_id\_seq | bigint | 1 | 1 | 5159175 |
| 2025-09-01 05:55:02 | account | vehicle\_vehicle\_id\_seq | bigint | 1 | 1 | 6235702 |
| 2025-09-01 05:55:04 | audit | login\_event\_login\_event\_id\_seq | bigint | 1 | 1 | 41733649 |
| 2025-09-01 05:55:03 | audit | trip\_change\_change\_id\_seq | bigint | 1 | 1 | 1412604708 |
| 2025-09-01 05:55:04 | billing | collection\_placement\_placement\_id\_seq | integer | 1 | 1 | 2181057 |
| 2025-09-01 05:55:03 | billing | dispute\_dispute\_id\_seq | integer | 1 | 1 | 3186475 |
| 2025-09-01 05:55:01 | billing | dispute\_item\_dispute\_item\_id\_seq | integer | 1 | 1 | 7279108 |
| 2025-09-01 05:55:01 | billing | invoice\_invoice\_id\_seq | bigint | 1 | 1 | 102903335 |
| 2025-09-01 05:55:04 | billing | invoice\_line\_invoice\_line\_id\_seq | integer | 1 | 1 | 1655742679 |
| 2025-09-01 05:55:04 | billing | line\_credit\_credit\_id\_seq | integer | 1 | 1 | 15519071 |
| 2025-09-01 05:55:02 | billing | payment\_payment\_id\_seq | integer | 1 | 1 | 164928682 |
| 2025-09-01 05:55:03 | billing | refund\_refund\_id\_seq | integer | 1 | 1 | 867229 |
| 2025-09-01 05:55:02 | billing | statement\_batch\_batch\_id\_seq | integer | 1 | 1 | 2479745 |
| 2025-09-01 05:55:02 | enforcement | notice\_notice\_id\_seq | integer | 1 | 1 | 9171799 |
| 2025-09-01 05:55:04 | enforcement | registration\_block\_block\_id\_seq | integer | 1 | 1 | 140103 |
| 2025-09-01 05:55:04 | enforcement | violation\_case\_case\_id\_seq | integer | 1 | 1 | 4887426 |
| 2025-09-01 05:55:02 | interop | away\_trip\_away\_trip\_id\_seq | integer | 1 | 1 | 156979069 |
| 2025-09-01 05:55:03 | interop | file\_log\_file\_id\_seq | integer | 1 | 1 | 60051 |
| 2025-09-01 05:55:03 | ops | job\_run\_job\_run\_id\_seq | bigint | 1 | 1 | 1541688 |
| 2025-09-01 05:55:01 | roadside | read\_event\_read\_event\_id\_seq | bigint | 1 | 1 | 4659945285 |
| 2025-09-01 05:55:04 | roadside | trip\_stage\_stage\_id\_seq | bigint | 1 | 1 | 1968470729 |
| 2025-09-01 05:55:03 | toll | trip\_adjustment\_adjustment\_id\_seq | integer | 1 | 1 | 26509924 |
| 2025-09-01 05:55:01 | toll | trip\_image\_image\_id\_seq | bigint | 1 | 1 | 2013541499 |
| 2025-09-01 05:55:04 | toll | trip\_trip\_id\_seq | integer | 1 | 1 | 1707688812 |
| 2025-09-02 05:55:01 | account | account\_account\_id\_seq | bigint | 1 | 1 | 3595560 |
| 2025-09-02 05:55:01 | account | address\_address\_id\_seq | bigint | 1 | 1 | 5188513 |
| 2025-09-02 05:55:02 | account | contact\_log\_contact\_id\_seq | bigint | 1 | 1 | 71548097 |
| 2025-09-02 05:55:02 | account | holder\_holder\_id\_seq | bigint | 1 | 1 | 4334089 |
| 2025-09-02 05:55:03 | account | ledger\_ledger\_id\_seq | bigint | 1 | 1 | 2620418908 |
| 2025-09-02 05:55:01 | account | tag\_tag\_id\_seq | bigint | 1 | 1 | 5161463 |
| 2025-09-02 05:55:03 | account | vehicle\_vehicle\_id\_seq | bigint | 1 | 1 | 6238868 |
| 2025-09-02 05:55:03 | audit | login\_event\_login\_event\_id\_seq | bigint | 1 | 1 | 41782795 |
| 2025-09-02 05:55:03 | audit | trip\_change\_change\_id\_seq | bigint | 1 | 1 | 1413839578 |
| 2025-09-02 05:55:02 | billing | collection\_placement\_placement\_id\_seq | integer | 1 | 1 | 2182589 |
| 2025-09-02 05:55:01 | billing | dispute\_dispute\_id\_seq | integer | 1 | 1 | 3188821 |
| 2025-09-02 05:55:01 | billing | dispute\_item\_dispute\_item\_id\_seq | integer | 1 | 1 | 7284273 |
| 2025-09-02 05:55:01 | billing | invoice\_invoice\_id\_seq | bigint | 1 | 1 | 103000938 |
| 2025-09-02 05:55:02 | billing | invoice\_line\_invoice\_line\_id\_seq | integer | 1 | 1 | 1656716208 |
| 2025-09-02 05:55:03 | billing | line\_credit\_credit\_id\_seq | integer | 1 | 1 | 15537431 |
| 2025-09-02 05:55:03 | billing | payment\_payment\_id\_seq | integer | 1 | 1 | 165047611 |
| 2025-09-02 05:55:03 | billing | refund\_refund\_id\_seq | integer | 1 | 1 | 867838 |
| 2025-09-02 05:55:02 | billing | statement\_batch\_batch\_id\_seq | integer | 1 | 1 | 2479745 |
| 2025-09-02 05:55:03 | enforcement | notice\_notice\_id\_seq | integer | 1 | 1 | 9179301 |
| 2025-09-02 05:55:02 | enforcement | registration\_block\_block\_id\_seq | integer | 1 | 1 | 140233 |
| 2025-09-02 05:55:04 | enforcement | violation\_case\_case\_id\_seq | integer | 1 | 1 | 4891641 |
| 2025-09-02 05:55:03 | interop | away\_trip\_away\_trip\_id\_seq | integer | 1 | 1 | 157183806 |
| 2025-09-02 05:55:01 | interop | file\_log\_file\_id\_seq | integer | 1 | 1 | 60079 |
| 2025-09-02 05:55:04 | ops | job\_run\_job\_run\_id\_seq | bigint | 1 | 1 | 1542374 |
| 2025-09-02 05:55:01 | roadside | read\_event\_read\_event\_id\_seq | bigint | 1 | 1 | 4663520729 |
| 2025-09-02 05:55:04 | roadside | trip\_stage\_stage\_id\_seq | bigint | 1 | 1 | 1969725598 |
| 2025-09-02 05:55:01 | toll | trip\_adjustment\_adjustment\_id\_seq | integer | 1 | 1 | 26542644 |
| 2025-09-02 05:55:03 | toll | trip\_image\_image\_id\_seq | bigint | 1 | 1 | 2015317990 |
| 2025-09-02 05:55:03 | toll | trip\_trip\_id\_seq | integer | 1 | 1 | 1708639989 |
| 2025-09-03 05:55:02 | account | account\_account\_id\_seq | bigint | 1 | 1 | 3597016 |

… (11,744 more rows in the original file)

## servers\_and\_settings\_2026-10-12.txt

[Open the file](inputs/servers_and_settings_2026-10-12.txt) · text, 4 KB

```
Collected 2026-10-12 06:20 CDT by dba-collect 3.4   change record CHG0051877
Sizes are GB = 10^9 bytes.

=== tollprod-db1 (primary, Austin) ============================================
PostgreSQL 16.15 on x86_64-pc-linux-gnu, Ubuntu 24.04
64 cores, 512 GB memory

$ df -BGB
Filesystem              1GB-blocks     Used    Avail  Use%  Mounted on
/dev/mapper/vg0-pgdata      2500GB   1612GB    888GB   65%  /pgdata
/dev/mapper/vg0-pgwal        400GB     61GB    339GB   16%  /pgwal
/dev/mapper/vg1-pgarch      1500GB    402GB   1098GB   27%  /pgarch
/dev/mapper/vg0-root          80GB     19GB     61GB   24%  /

/pgdata growth, last 30 days           1.1 GB/day
WAL written, last 30 days, average      88 GB/day  (peak day 101 GB)
/pgarch is cleared of files older than 3 days once the off-site copy is confirmed

name                                  setting
------------------------------------- -----------------
autovacuum_freeze_max_age             800000000
autovacuum_max_workers                6
checkpoint_timeout                    15min
default_toast_compression             lz4
hot_standby_feedback                  on
idle_in_transaction_session_timeout   10min
lock_timeout                          0
maintenance_work_mem                  8GB
max_connections                       500
max_locks_per_transaction             256
max_parallel_maintenance_workers      4
max_replication_slots                 10
max_slot_wal_keep_size                250GB
max_wal_senders                       12
max_wal_size                          120GB
max_worker_processes                  24
session_replication_role              origin
shared_buffers                        128GB
synchronous_commit                    on
TimeZone                              America/Chicago
wal_compression                       lz4
wal_level                             logical

pg_stat_replication
application_name | state     | sync_state | write_lag | flush_lag | replay_lag
-----------------+-----------+------------+-----------+-----------+-----------
tollprod-db2     | streaming | sync       | 00:00.001 | 00:00.002 | 00:00.011
sub_rpt          | streaming | async      | 00:00.214 | 00:00.214 | 00:00.391

pg_replication_slots
slot_name     | plugin   | slot_type | database | active | wal_status | restart_lsn behind
--------------+----------+-----------+----------+--------+------------+-------------------
tollprod_db2  |          | physical  |          | t      | reserved   | 12 MB
sub_rpt       | pgoutput | logical   | tollprod | t      | reserved   | 610 MB

age(datfrozenxid)   tollprod   311,402,118
Longest transaction seen in the last 7 days      38 min  (billing-run, Sat 10 Oct)

=== tollprod-db2 (standby, San Antonio) =======================================
Same build and volumes as db1. Failover only, no application traffic.

=== tollrpt-db1 (reporting, Austin) ===========================================
PostgreSQL 16.15 on x86_64-pc-linux-gnu, Ubuntu 24.04
32 cores, 256 GB memory

$ df -BGB
Filesystem              1GB-blocks     Used    Avail  Use%  Mounted on
/dev/mapper/vg0-pgdata      1200GB    655GB    545GB   55%  /pgdata
/dev/mapper/vg0-pgwal        200GB     22GB    178GB   11%  /pgwal

name                                  setting
------------------------------------- -----------------
hot_standby_feedback                  off
maintenance_work_mem                  8GB
max_connections                       200
max_logical_replication_workers       8
max_parallel_maintenance_workers      4
max_sync_workers_per_subscription     2
shared_buffers                        64GB
TimeZone                              America/Chicago
wal_level                             replica

Apply processes running: 1 (sub_rpt)
Catch-up after a stop, measured 13 Sep 2026: an hour of backlog clears in about 15 minutes
```

## tollprod\_schema\_2026-10-12.sql

[Open the file](inputs/tollprod_schema_2026-10-12.sql) · SQL code, 448 KB

```
--
-- PostgreSQL database dump
--

\restrict 6SkwBbib00a3wyq2tCOxpaYfiJ2OdQu05Uhph90iLYbl0wuS8pmLXNqBiZgbdUj

-- Dumped from database version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)
-- Dumped by pg_dump version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: account; Type: SCHEMA; Schema: -; Owner: tollprod_owner
--

CREATE SCHEMA account;


ALTER SCHEMA account OWNER TO tollprod_owner;

--
-- Name: audit; Type: SCHEMA; Schema: -; Owner: tollprod_owner
--

CREATE SCHEMA audit;


ALTER SCHEMA audit OWNER TO tollprod_owner;

--
-- Name: billing; Type: SCHEMA; Schema: -; Owner: tollprod_owner
--

CREATE SCHEMA billing;


ALTER SCHEMA billing OWNER TO tollprod_owner;

--
-- Name: enforcement; Type: SCHEMA; Schema: -; Owner: tollprod_owner
--

CREATE SCHEMA enforcement;


ALTER SCHEMA enforcement OWNER TO tollprod_owner;

--
-- Name: interop; Type: SCHEMA; Schema: -; Owner: tollprod_owner
--

CREATE SCHEMA interop;


ALTER SCHEMA interop OWNER TO tollprod_owner;

--
-- Name: ops; Type: SCHEMA; Schema: -; Owner: tollprod_owner
--

CREATE SCHEMA ops;


ALTER SCHEMA ops OWNER TO tollprod_owner;

--
-- Name: ref; Type: SCHEMA; Schema: -; Owner: tollprod_owner
--

CREATE SCHEMA ref;


ALTER SCHEMA ref OWNER TO tollprod_owner;

--
-- Name: roadside; Type: SCHEMA; Schema: -; Owner: tollprod_owner
--

CREATE SCHEMA roadside;


ALTER SCHEMA roadside OWNER TO tollprod_owner;

--
-- Name: toll; Type: SCHEMA; Schema: -; Owner: tollprod_owner
--

CREATE SCHEMA toll;


ALTER SCHEMA toll OWNER TO tollprod_owner;

--
-- Name: trip_ack; Type: TYPE; Schema: interop; Owner: tollprod_owner
--

CREATE TYPE interop.trip_ack AS (
	home_trip_no integer,
	home_date date,
	disposition character(2),
	amount_cents integer
);


ALTER TYPE interop.trip_ack OWNER TO tollprod_owner;

--
-- Name: trip_key; Type: DOMAIN; Schema: toll; Owner: tollprod_owner
--

CREATE DOMAIN toll.trip_key AS integer
	CONSTRAINT trip_key_positive CHECK ((VALUE > 0));


ALTER DOMAIN toll.trip_key OWNER TO tollprod_owner;

--
-- Name: DOMAIN trip_key; Type: COMMENT; Schema: toll; Owner: tollprod_owner
--

COMMENT ON DOMAIN toll.trip_key IS 'Trip number where the trip row itself may have been written off';


--
-- Name: adjust_balance(bigint, integer, character varying); Type: FUNCTION; Schema: account; Owner: tollprod_owner
--

CREATE FUNCTION account.adjust_balance(p_account bigint, p_cents integer, p_kind character varying) RETURNS bigint
    LANGUAGE sql
    AS $$
  INSERT INTO account.ledger(account_id, kind, amount_cents) VALUES (p_account, p_kind, p_cents);
  UPDATE account.account SET balance_cents = balance_cents + p_cents WHERE account_id = p_account RETURNING balance_cents;
$$;


ALTER FUNCTION account.adjust_balance(p_account bigint, p_cents integer, p_kind character varying) OWNER TO tollprod_owner;

--
-- Name: add_invoice_line(bigint, integer, date, integer); Type: FUNCTION; Schema: billing; Owner: tollprod_owner
--

CREATE FUNCTION billing.add_invoice_line(p_invoice_id bigint, p_trip_id integer, p_trip_date date, p_amount_cents integer) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE v_line integer;
BEGIN
  INSERT INTO billing.invoice_line(invoice_id, trip_id, trip_date, amount_cents)
  VALUES (p_invoice_id, p_trip_id, p_trip_date, p_amount_cents)
  RETURNING invoice_line_id INTO v_line;
  UPDATE toll.trip SET trip_status = 'B' WHERE trip_id = p_trip_id AND trip_date = p_trip_date;
  RETURN v_line;
END $$;


ALTER FUNCTION billing.add_invoice_line(p_invoice_id bigint, p_trip_id integer, p_trip_date date, p_amount_cents integer) OWNER TO tollprod_owner;

--
-- Name: credit_line(integer, integer, character varying, character varying); Type: FUNCTION; Schema: billing; Owner: tollprod_owner
--

CREATE FUNCTION billing.credit_line(p_line_id integer, p_cents integer, p_reason character varying, p_who character varying) RETURNS integer
    LANGUAGE sql
    AS $$
  INSERT INTO billing.line_credit(invoice_line_id, credit_cents, reason_code, issued_by) VALUES (p_line_id, p_cents, p_reason, p_who) RETURNING credit_id;
$$;


ALTER FUNCTION billing.credit_line(p_line_id integer, p_cents integer, p_reason character varying, p_who character varying) OWNER TO tollprod_owner;

--
-- Name: post_payment(bigint, bigint, integer, character varying); Type: FUNCTION; Schema: billing; Owner: tollprod_owner
--

CREATE FUNCTION billing.post_payment(p_account bigint, p_invoice bigint, p_cents integer, p_method character varying) RETURNS integer
    LANGUAGE sql
    AS $$
  INSERT INTO billing.payment(account_id, invoice_id, amount_cents, method, received_at) VALUES (p_account, p_invoice, p_cents, p_method, now()) RETURNING payment_id;
$$;


ALTER FUNCTION billing.post_payment(p_account bigint, p_invoice bigint, p_cents integer, p_method character varying) OWNER TO tollprod_owner;

--
-- Name: render_batch(integer, bigint); Type: FUNCTION; Schema: billing; Owner: tollprod_owner
--

CREATE FUNCTION billing.render_batch(p_cycle integer, p_account bigint) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_trips integer[];
  v_batch integer;
BEGIN
  SELECT array_agg(l.trip_id ORDER BY l.trip_date, l.trip_id) INTO v_trips
    FROM billing.invoice_line l JOIN billing.invoice i USING (invoice_id)
   WHERE i.cycle_id = p_cycle AND i.account_id = p_account AND l.line_kind = 'T';
  INSERT INTO billing.statement_batch(cycle_id, account_id, trip_list) VALUES (p_cycle, p_account, coalesce(v_trips,'{}')) RETURNING batch_id INTO v_batch;
  RETURN v_batch;
END $$;


ALTER FUNCTION billing.render_batch(p_cycle integer, p_account bigint) OWNER TO tollprod_owner;

--
-- Name: roll_invoice_total(); Type: FUNCTION; Schema: billing; Owner: tollprod_owner
--

CREATE FUNCTION billing.roll_invoice_total() RETURNS trigger
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
BEGIN
  IF TG_OP IN ('UPDATE','DELETE') THEN
    UPDATE billing.invoice SET total_cents = total_cents - OLD.amount_cents WHERE invoice_id = OLD.invoice_id;
  END IF;
  IF TG_OP IN ('INSERT','UPDATE') THEN
    UPDATE billing.invoice SET total_cents = total_cents + NEW.amount_cents WHERE invoice_id = NEW.invoice_id;
  END IF;
  RETURN NULL;
END $$;


ALTER FUNCTION billing.roll_invoice_total() OWNER TO tollprod_owner;

--
-- Name: open_case(character, character varying, integer[], bigint); Type: FUNCTION; Schema: enforcement; Owner: tollprod_owner
--

CREATE FUNCTION enforcement.open_case(p_state character, p_plate character varying, p_trips integer[], p_balance bigint) RETURNS integer
    LANGUAGE sql
    AS $$
  INSERT INTO enforcement.violation_case(plate_state, plate_no, opened_on, lead_trip, trip_count, balance_cents, stage)
  VALUES (p_state, p_plate, current_date, p_trips[1], cardinality(p_trips), p_balance, 'NOTICE1') RETURNING case_id;
$$;


ALTER FUNCTION enforcement.open_case(p_state character, p_plate character varying, p_trips integer[], p_balance bigint) OWNER TO tollprod_owner;

--
-- Name: apply_acks(smallint, interop.trip_ack[]); Type: FUNCTION; Schema: interop; Owner: tollprod_owner
--

CREATE FUNCTION interop.apply_acks(p_partner smallint, p_acks interop.trip_ack[]) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE
  a interop.trip_ack;
  n integer := 0;
BEGIN
  FOREACH a IN ARRAY p_acks LOOP
    UPDATE interop.away_trip SET disposition = a.disposition
     WHERE partner_id = p_partner AND home_ref = a.home_trip_no AND home_date = a.home_date;
    n := n + 1;
  END LOOP;
  RETURN n;
END $$;


ALTER FUNCTION interop.apply_acks(p_partner smallint, p_acks interop.trip_ack[]) OWNER TO tollprod_owner;

--
-- Name: build_outbound(smallint, integer); Type: FUNCTION; Schema: interop; Owner: tollprod_owner
--

CREATE FUNCTION interop.build_outbound(p_partner smallint, p_file_id integer) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_last integer;
  v_hi   integer;
  n      integer;
BEGIN
  SELECT last_trip_id INTO v_last FROM interop.outbound_watermark WHERE partner_id = p_partner FOR UPDATE;
  INSERT INTO interop.away_trip(partner_id, home_ref, home_date, tag_serial, amount_cents, file_id)
  SELECT p_partner, home_trip_no, home_date, tag_serial, amount_cents, p_file_id
    FROM interop.v_outbound_trip WHERE home_trip_no > v_last AND home_date >= current_date - 10 ORDER BY home_trip_no;
  GET DIAGNOSTICS n = ROW_COUNT;
  SELECT max(home_ref) INTO v_hi FROM interop.away_trip WHERE file_id = p_file_id;
  UPDATE interop.outbound_watermark SET last_trip_id = greatest(v_last, coalesce(v_hi, v_last)), last_file_seq = last_file_seq + 1, updated_at = now() WHERE partner_id = p_partner;
  RETURN n;
END $$;


ALTER FUNCTION interop.build_outbound(p_partner smallint, p_file_id integer) OWNER TO tollprod_owner;

--
-- Name: note_job(character varying, character varying, text); Type: FUNCTION; Schema: ops; Owner: tollprod_owner
--

CREATE FUNCTION ops.note_job(p_job character varying, p_result character varying, p_detail text) RETURNS void
    LANGUAGE sql
    AS $$
  INSERT INTO ops.job_run(job_name, started_at, ended_at, result, detail) VALUES (p_job, now(), now(), p_result, p_detail);
$$;


ALTER FUNCTION ops.note_job(p_job character varying, p_result character varying, p_detail text) OWNER TO tollprod_owner;

--
-- Name: adjust_fare(integer, date, integer, character varying, character varying); Type: FUNCTION; Schema: toll; Owner: tollprod_owner
--

CREATE FUNCTION toll.adjust_fare(p_trip_id integer, p_trip_date date, p_new_cents integer, p_reason character varying, p_who character varying) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_old integer;
  v_adj integer;
BEGIN
  PERFORM toll.lock_trip(p_trip_id);
  SELECT fare_cents INTO STRICT v_old FROM toll.trip WHERE trip_id = p_trip_id AND trip_date = p_trip_date;
  UPDATE toll.trip SET fare_cents = p_new_cents WHERE trip_id = p_trip_id AND trip_date = p_trip_date;
  INSERT INTO toll.trip_adjustment(trip_id, trip_date, reason_code, old_fare_cents, new_fare_cents, adjusted_by)
  VALUES (p_trip_id, p_trip_date, p_reason, v_old, p_new_cents, p_who) RETURNING adjustment_id INTO v_adj;
  RETURN v_adj;
END $$;


ALTER FUNCTION toll.adjust_fare(p_trip_id integer, p_trip_date date, p_new_cents integer, p_reason character varying, p_who character varying) OWNER TO tollprod_owner;

--
-- Name: ensure_trip_partition(integer); Type: FUNCTION; Schema: toll; Owner: tollprod_owner
--

CREATE FUNCTION toll.ensure_trip_partition(p_months_ahead integer DEFAULT 3) RETURNS text
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
DECLARE
  v_from date := (date_trunc('month', current_date) + make_interval(months => p_months_ahead))::date;
  v_name text := format('trip_y%sm%s', to_char(v_from,'YYYY'), to_char(v_from,'MM'));
BEGIN
  IF to_regclass('toll.' || v_name) IS NOT NULL THEN
    RETURN v_name || ' already there';
  END IF;
  EXECUTE format('CREATE TABLE toll.%I PARTITION OF toll.trip FOR VALUES FROM (%L) TO (%L) WITH (fillfactor=90, autovacuum_vacuum_scale_factor=0.02)',
                 v_name, v_from, (v_from + interval '1 month')::date);
  RETURN v_name || ' created';
END $$;


ALTER FUNCTION toll.ensure_trip_partition(p_months_ahead integer) OWNER TO tollprod_owner;

--
-- Name: format_trip_no(integer); Type: FUNCTION; Schema: toll; Owner: tollprod_owner
--

CREATE FUNCTION toll.format_trip_no(p_trip_id integer) RETURNS text
    LANGUAGE sql IMMUTABLE
    AS $$
  SELECT 'BC' || lpad(p_trip_id::text, 10, '0');
$$;


ALTER FUNCTION toll.format_trip_no(p_trip_id integer) OWNER TO tollprod_owner;

--
-- Name: lock_trip(integer); Type: FUNCTION; Schema: toll; Owner: tollprod_owner
--

CREATE FUNCTION toll.lock_trip(p_trip_id integer) RETURNS void
    LANGUAGE sql
    AS $$
  SELECT pg_advisory_xact_lock(4102, p_trip_id);
$$;


ALTER FUNCTION toll.lock_trip(p_trip_id integer) OWNER TO tollprod_owner;

--
-- Name: log_trip_change(); Type: FUNCTION; Schema: toll; Owner: tollprod_owner
--

CREATE FUNCTION toll.log_trip_change() RETURNS trigger
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
BEGIN
  INSERT INTO audit.trip_change(trip_id, trip_date, changed_by, before_row, after_row)
  VALUES (OLD.trip_id, OLD.trip_date, session_user, to_jsonb(OLD), to_jsonb(NEW));
  RETURN NULL;
END $$;


ALTER FUNCTION toll.log_trip_change() OWNER TO tollprod_owner;

--
-- Name: post_trip(integer, timestamp with time zone, bigint, bigint, character, character varying, smallint, integer, character); Type: FUNCTION; Schema: toll; Owner: tollprod_owner
--

CREATE FUNCTION toll.post_trip(p_lane_id integer, p_passage_ts timestamp with time zone, p_account_id bigint, p_tag_id bigint, p_plate_state character, p_plate_no character varying, p_axle smallint, p_fare_cents integer, p_payment_kind character) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_trip_id integer;
  v_date    date := (p_passage_ts AT TIME ZONE 'America/Chicago')::date;
  v_plaza   smallint;
BEGIN
  SELECT plaza_id INTO STRICT v_plaza FROM roadside.lane WHERE lane_id = p_lane_id;
  INSERT INTO toll.trip(trip_date, plaza_id, lane_id, passage_ts, account_id, tag_id, plate_state, plate_no, axle_class, fare_cents, payment_kind)
  VALUES (v_date, v_plaza, p_lane_id, p_passage_ts, p_account_id, p_tag_id, p_plate_state, p_plate_no, p_axle, p_fare_cents, p_payment_kind)
  ON CONFLICT (lane_id, passage_ts, trip_date) DO NOTHING
  RETURNING trip_id INTO v_trip_id;
  IF v_trip_id IS NULL THEN   -- lane sent it again
    SELECT trip_id INTO v_trip_id FROM toll.trip
     WHERE lane_id = p_lane_id AND passage_ts = p_passage_ts AND trip_date = v_date;
  END IF;
  RETURN v_trip_id;
END $$;


ALTER FUNCTION toll.post_trip(p_lane_id integer, p_passage_ts timestamp with time zone, p_account_id bigint, p_tag_id bigint, p_plate_state character, p_plate_no character varying, p_axle smallint, p_fare_cents integer, p_payment_kind character) OWNER TO tollprod_owner;

--
-- Name: refuse_delete(); Type: FUNCTION; Schema: toll; Owner: tollprod_owner
--

CREATE FUNCTION toll.refuse_delete() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  RAISE EXCEPTION 'trips are voided, not deleted (trip %)', OLD.trip_id;
END $$;


ALTER FUNCTION toll.refuse_delete() OWNER TO tollprod_owner;

--
-- Name: touch_last_modified(); Type: FUNCTION; Schema: toll; Owner: tollprod_owner
--

CREATE FUNCTION toll.touch_last_modified() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  NEW.last_modified := now();
  RETURN NEW;
END $$;


ALTER FUNCTION toll.touch_last_modified() OWNER TO tollprod_owner;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: account; Type: TABLE; Schema: account; Owner: tollprod_owner
--

CREATE TABLE account.account (
    account_id bigint NOT NULL,
    account_no character varying(14) NOT NULL,
    account_kind character(1) NOT NULL,
    status character(1) DEFAULT 'A'::bpchar NOT NULL,
    balance_cents bigint DEFAULT 0 NOT NULL,
    low_balance_cents integer DEFAULT 1000 NOT NULL,
    opened_on date NOT NULL,
    closed_on date,
    last_modified timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE account.account OWNER TO tollprod_owner;

--
-- Name: account_account_id_seq; Type: SEQUENCE; Schema: account; Owner: tollprod_owner
--

CREATE SEQUENCE account.account_account_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE account.account_account_id_seq OWNER TO tollprod_owner;

--
-- Name: account_account_id_seq; Type: SEQUENCE OWNED BY; Schema: account; Owner: tollprod_owner
--

ALTER SEQUENCE account.account_account_id_seq OWNED BY account.account.account_id;


--
-- Name: address; Type: TABLE; Schema: account; Owner: tollprod_owner
--

CREATE TABLE account.address (
    address_id bigint NOT NULL,
    account_id bigint NOT NULL,
    line1 character varying(120),
    line2 character varying(120),
    city character varying(60),
    state character(2),
    zip character varying(10),
    kind character(1) NOT NULL
);


ALTER TABLE account.address OWNER TO tollprod_owner;

--
-- Name: address_address_id_seq; Type: SEQUENCE; Schema: account; Owner: tollprod_owner
--

CREATE SEQUENCE account.address_address_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE account.address_address_id_seq OWNER TO tollprod_owner;

--
-- Name: address_address_id_seq; Type: SEQUENCE OWNED BY; Schema: account; Owner: tollprod_owner
--

ALTER SEQUENCE account.address_address_id_seq OWNED BY account.address.address_id;


--
-- Name: auto_replenish; Type: TABLE; Schema: account; Owner: tollprod_owner
--

CREATE TABLE account.auto_replenish (
    account_id bigint NOT NULL,
    trigger_cents integer NOT NULL,
    amount_cents integer NOT NULL,
    token_ref character varying(40)
);


ALTER TABLE account.auto_replenish OWNER TO tollprod_owner;

--
-- Name: contact_log; Type: TABLE; Schema: account; Owner: tollprod_owner
--

CREATE TABLE account.contact_log (
    contact_id bigint NOT NULL,
    account_id bigint NOT NULL,
    channel character varying(10),
    contacted_at timestamp with time zone,
    agent character varying(40),
    notes text
);


ALTER TABLE account.contact_log OWNER TO tollprod_owner;

--
-- Name: contact_log_contact_id_seq; Type: SEQUENCE; Schema: account; Owner: tollprod_owner
--

CREATE SEQUENCE account.contact_log_contact_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE account.contact_log_contact_id_seq OWNER TO tollprod_owner;

--
-- Name: contact_log_contact_id_seq; Type: SEQUENCE OWNED BY; Schema: account; Owner: tollprod_owner
--

ALTER SEQUENCE account.contact_log_contact_id_seq OWNED BY account.contact_log.contact_id;


--
-- Name: holder; Type: TABLE; Schema: account; Owner: tollprod_owner
--

CREATE TABLE account.holder (
    holder_id bigint NOT NULL,
    account_id bigint NOT NULL,
    full_name character varying(120) NOT NULL,
    email character varying(160),
    phone character varying(20),
    is_primary boolean DEFAULT false NOT NULL
);


ALTER TABLE account.holder OWNER TO tollprod_owner;

--
-- Name: holder_holder_id_seq; Type: SEQUENCE; Schema: account; Owner: tollprod_owner
--

CREATE SEQUENCE account.holder_holder_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE account.holder_holder_id_seq OWNER TO tollprod_owner;

--
-- Name: holder_holder_id_seq; Type: SEQUENCE OWNED BY; Schema: account; Owner: tollprod_owner
--

ALTER SEQUENCE account.holder_holder_id_seq OWNED BY account.holder.holder_id;


--
-- Name: ledger; Type: TABLE; Schema: account; Owner: tollprod_owner
--

CREATE TABLE account.ledger (
    ledger_id bigint NOT NULL,
    account_id bigint NOT NULL,
    entry_ts timestamp with time zone DEFAULT now() NOT NULL,
    kind character varying(10) NOT NULL,
    amount_cents integer NOT NULL,
    ref_kind character(1),
    ref_no bigint
);


ALTER TABLE account.ledger OWNER TO tollprod_owner;

--
-- Name: COLUMN ledger.ref_no; Type: COMMENT; Schema: account; Owner: tollprod_owner
--

COMMENT ON COLUMN account.ledger.ref_no IS 'Trip, payment or credit number depending on ref_kind';


--
-- Name: ledger_ledger_id_seq; Type: SEQUENCE; Schema: account; Owner: tollprod_owner
--

CREATE SEQUENCE account.ledger_ledger_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE account.ledger_ledger_id_seq OWNER TO tollprod_owner;

--
-- Name: ledger_ledger_id_seq; Type: SEQUENCE OWNED BY; Schema: account; Owner: tollprod_owner
--

ALTER SEQUENCE account.ledger_ledger_id_seq OWNED BY account.ledger.ledger_id;


--
-- Name: tag; Type: TABLE; Schema: account; Owner: tollprod_owner
--


… (the rest is in the original file)
```

## tollrpt\_schema\_2026-10-12.sql

[Open the file](inputs/tollrpt_schema_2026-10-12.sql) · SQL code, 191 KB

```
--
-- PostgreSQL database dump
--

\restrict TZbqsjA3YsB9UbuXuwcOy8sc2PTWcQStmjAS3yQXU5aT4V5Xdwo6OOpX8PaYqgf

-- Dumped from database version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)
-- Dumped by pg_dump version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: account; Type: SCHEMA; Schema: -; Owner: rpt_owner
--

CREATE SCHEMA account;


ALTER SCHEMA account OWNER TO rpt_owner;

--
-- Name: billing; Type: SCHEMA; Schema: -; Owner: rpt_owner
--

CREATE SCHEMA billing;


ALTER SCHEMA billing OWNER TO rpt_owner;

--
-- Name: enforcement; Type: SCHEMA; Schema: -; Owner: rpt_owner
--

CREATE SCHEMA enforcement;


ALTER SCHEMA enforcement OWNER TO rpt_owner;

--
-- Name: interop; Type: SCHEMA; Schema: -; Owner: rpt_owner
--

CREATE SCHEMA interop;


ALTER SCHEMA interop OWNER TO rpt_owner;

--
-- Name: roadside; Type: SCHEMA; Schema: -; Owner: rpt_owner
--

CREATE SCHEMA roadside;


ALTER SCHEMA roadside OWNER TO rpt_owner;

--
-- Name: rpt; Type: SCHEMA; Schema: -; Owner: rpt_owner
--

CREATE SCHEMA rpt;


ALTER SCHEMA rpt OWNER TO rpt_owner;

--
-- Name: toll; Type: SCHEMA; Schema: -; Owner: rpt_owner
--

CREATE SCHEMA toll;


ALTER SCHEMA toll OWNER TO rpt_owner;

--
-- Name: trip_key; Type: DOMAIN; Schema: toll; Owner: rpt_owner
--

CREATE DOMAIN toll.trip_key AS integer;


ALTER DOMAIN toll.trip_key OWNER TO rpt_owner;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: account; Type: TABLE; Schema: account; Owner: rpt_owner
--

CREATE TABLE account.account (
    account_id bigint NOT NULL,
    account_no character varying(14) NOT NULL,
    account_kind character(1) NOT NULL,
    status character(1) NOT NULL,
    balance_cents bigint NOT NULL,
    low_balance_cents integer NOT NULL,
    opened_on date NOT NULL,
    closed_on date,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE account.account OWNER TO rpt_owner;

--
-- Name: dispute_item; Type: TABLE; Schema: billing; Owner: rpt_owner
--

CREATE TABLE billing.dispute_item (
    dispute_item_id integer NOT NULL,
    dispute_id integer NOT NULL,
    source_txn integer NOT NULL,
    source_line integer,
    claimed_cents integer,
    finding character(1),
    worked_by character varying(40)
);


ALTER TABLE billing.dispute_item OWNER TO rpt_owner;

--
-- Name: invoice; Type: TABLE; Schema: billing; Owner: rpt_owner
--

CREATE TABLE billing.invoice (
    invoice_id bigint NOT NULL,
    account_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    cycle_id integer,
    issued_on date,
    due_on date,
    total_cents bigint NOT NULL,
    status character(1) NOT NULL
);


ALTER TABLE billing.invoice OWNER TO rpt_owner;

--
-- Name: invoice_line; Type: TABLE; Schema: billing; Owner: rpt_owner
--

CREATE TABLE billing.invoice_line (
    invoice_line_id integer NOT NULL,
    invoice_id bigint NOT NULL,
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    line_kind character(1) NOT NULL,
    amount_cents integer NOT NULL,
    fee_code character varying(12),
    line_status character(1) NOT NULL,
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE billing.invoice_line OWNER TO rpt_owner;

--
-- Name: line_credit; Type: TABLE; Schema: billing; Owner: rpt_owner
--

CREATE TABLE billing.line_credit (
    credit_id integer NOT NULL,
    invoice_line_id integer NOT NULL,
    credit_cents integer NOT NULL,
    reason_code character varying(8),
    issued_by character varying(40),
    issued_at timestamp with time zone NOT NULL
);


ALTER TABLE billing.line_credit OWNER TO rpt_owner;

--
-- Name: violation_case; Type: TABLE; Schema: enforcement; Owner: rpt_owner
--

CREATE TABLE enforcement.violation_case (
    case_id integer NOT NULL,
    plate_state character(2) NOT NULL,
    plate_no character varying(10) NOT NULL,
    opened_on date NOT NULL,
    lead_trip toll.trip_key NOT NULL,
    trip_count integer NOT NULL,
    balance_cents bigint NOT NULL,
    stage character varying(12) NOT NULL
);


ALTER TABLE enforcement.violation_case OWNER TO rpt_owner;

--
-- Name: away_trip; Type: TABLE; Schema: interop; Owner: rpt_owner
--

CREATE TABLE interop.away_trip (
    away_trip_id integer NOT NULL,
    partner_id smallint NOT NULL,
    home_ref integer NOT NULL,
    home_date date NOT NULL,
    tag_serial character varying(20),
    amount_cents integer NOT NULL,
    disposition character(2),
    file_id integer,
    settled_on date
);


ALTER TABLE interop.away_trip OWNER TO rpt_owner;

--
-- Name: lane; Type: TABLE; Schema: roadside; Owner: rpt_owner
--

CREATE TABLE roadside.lane (
    lane_id integer NOT NULL,
    plaza_id smallint NOT NULL,
    lane_no smallint NOT NULL,
    lane_kind character varying(10) NOT NULL,
    firmware character varying(20),
    in_service boolean NOT NULL
);


ALTER TABLE roadside.lane OWNER TO rpt_owner;

--
-- Name: plaza; Type: TABLE; Schema: roadside; Owner: rpt_owner
--

CREATE TABLE roadside.plaza (
    plaza_id smallint NOT NULL,
    name character varying(60) NOT NULL,
    roadway character varying(20) NOT NULL,
    direction character(2),
    opened_on date
);


ALTER TABLE roadside.plaza OWNER TO rpt_owner;

--
-- Name: board_snapshot; Type: TABLE; Schema: rpt; Owner: rpt_owner
--

CREATE TABLE rpt.board_snapshot (
    snapshot_month date NOT NULL,
    metric character varying(40) NOT NULL,
    value numeric
);


ALTER TABLE rpt.board_snapshot OWNER TO rpt_owner;

--
-- Name: trip; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
)
PARTITION BY RANGE (trip_date);


ALTER TABLE toll.trip OWNER TO rpt_owner;

--
-- Name: mv_daily_revenue; Type: MATERIALIZED VIEW; Schema: rpt; Owner: rpt_owner
--

CREATE MATERIALIZED VIEW rpt.mv_daily_revenue AS
 SELECT trip_date,
    plaza_id,
    payment_kind,
    count(*) AS trips,
    sum(fare_cents) AS fares_cents,
    max(trip_id) AS high_trip
   FROM toll.trip
  GROUP BY trip_date, plaza_id, payment_kind
  WITH NO DATA;


ALTER MATERIALIZED VIEW rpt.mv_daily_revenue OWNER TO rpt_owner;

--
-- Name: target; Type: TABLE; Schema: rpt; Owner: rpt_owner
--

CREATE TABLE rpt.target (
    metric character varying(40) NOT NULL,
    fiscal_year smallint NOT NULL,
    value numeric
);


ALTER TABLE rpt.target OWNER TO rpt_owner;

--
-- Name: trip_flag; Type: TABLE; Schema: rpt; Owner: rpt_owner
--

CREATE TABLE rpt.trip_flag (
    flag_id bigint NOT NULL,
    trip_id integer NOT NULL,
    flag character varying(20) NOT NULL,
    flagged_by character varying(40),
    flagged_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE rpt.trip_flag OWNER TO rpt_owner;

--
-- Name: TABLE trip_flag; Type: COMMENT; Schema: rpt; Owner: rpt_owner
--

COMMENT ON TABLE rpt.trip_flag IS 'Analyst mark-ups. Local to reporting, not replicated.';


--
-- Name: trip_flag_flag_id_seq; Type: SEQUENCE; Schema: rpt; Owner: rpt_owner
--

CREATE SEQUENCE rpt.trip_flag_flag_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE rpt.trip_flag_flag_id_seq OWNER TO rpt_owner;

--
-- Name: trip_flag_flag_id_seq; Type: SEQUENCE OWNED BY; Schema: rpt; Owner: rpt_owner
--

ALTER SEQUENCE rpt.trip_flag_flag_id_seq OWNED BY rpt.trip_flag.flag_id;


--
-- Name: v_dispute_rate; Type: VIEW; Schema: rpt; Owner: rpt_owner
--

CREATE VIEW rpt.v_dispute_rate AS
 SELECT (date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date AS month,
    count(*) AS disputed
   FROM (billing.dispute_item d
     JOIN toll.trip t ON ((t.trip_id = d.source_txn)))
  GROUP BY ((date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date);


ALTER VIEW rpt.v_dispute_rate OWNER TO rpt_owner;

--
-- Name: v_leakage; Type: VIEW; Schema: rpt; Owner: rpt_owner
--

CREATE VIEW rpt.v_leakage AS
 SELECT (date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date AS month,
    count(*) AS trips,
    count(l.invoice_line_id) AS billed
   FROM (toll.trip t
     LEFT JOIN billing.invoice_line l ON (((l.trip_id = t.trip_id) AND (l.trip_date = t.trip_date))))
  GROUP BY ((date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date);


ALTER VIEW rpt.v_leakage OWNER TO rpt_owner;

--
-- Name: v_trip_detail; Type: VIEW; Schema: rpt; Owner: rpt_owner
--

CREATE VIEW rpt.v_trip_detail AS
 SELECT t.trip_id,
    t.trip_date,
    p.name AS plaza,
    t.fare_cents,
    t.trip_status,
    f.flag
   FROM ((toll.trip t
     JOIN roadside.plaza p USING (plaza_id))
     LEFT JOIN rpt.trip_flag f USING (trip_id));


ALTER VIEW rpt.v_trip_detail OWNER TO rpt_owner;

--
-- Name: trip_adjustment; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_adjustment (
    adjustment_id integer NOT NULL,
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    reason_code character varying(8) NOT NULL,
    old_fare_cents integer NOT NULL,
    new_fare_cents integer NOT NULL,
    adjusted_by character varying(40) NOT NULL,
    adjusted_at timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_adjustment OWNER TO rpt_owner;

--
-- Name: trip_y2019m01; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m01 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m01 OWNER TO rpt_owner;

--
-- Name: trip_y2019m02; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m02 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m02 OWNER TO rpt_owner;

--
-- Name: trip_y2019m03; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m03 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m03 OWNER TO rpt_owner;

--
-- Name: trip_y2019m04; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m04 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m04 OWNER TO rpt_owner;

--
-- Name: trip_y2019m05; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m05 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m05 OWNER TO rpt_owner;

--
-- Name: trip_y2019m06; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m06 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m06 OWNER TO rpt_owner;

--
-- Name: trip_y2019m07; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m07 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m07 OWNER TO rpt_owner;

--
-- Name: trip_y2019m08; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m08 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m08 OWNER TO rpt_owner;

--
-- Name: trip_y2019m09; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m09 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m09 OWNER TO rpt_owner;

--
-- Name: trip_y2019m10; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m10 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m10 OWNER TO rpt_owner;

--
-- Name: trip_y2019m11; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m11 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m11 OWNER TO rpt_owner;

--
-- Name: trip_y2019m12; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m12 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m12 OWNER TO rpt_owner;

--
-- Name: trip_y2020m01; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2020m01 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2020m01 OWNER TO rpt_owner;

--
-- Name: trip_y2020m02; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2020m02 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,

… (the rest is in the original file)
```

## trip\_number\_code\_scan.csv

[Open the file](inputs/trip_number_code_scan.csv) · CSV table, 2 KB

| service | team | language | database driver | holds connections | prepared statements | trip number held as | invoice line number held as | status | fixed in release | note |
|---|---|---|---|---|---|---|---|---|---|---|
| lane-gateway | Roadside | Java 17 | pgjdbc 42.7 | pool of 60; connections kept until service restarts | server-side after 5 uses | long | n/a | done | 26.08 | calls toll.post\_trip |
| trip-review-ui | Roadside | TypeScript | via trip-api | n/a | n/a | number | n/a | nothing to fix |   |   |
| trip-api | Roadside | Java 17 | pgjdbc 42.7 | pool of 40; connections kept until service restarts | server-side after 5 uses | long | long | done | 26.09 | reads toll.trip with select \* |
| image-linker | Roadside | Go 1.22 | pgx 5 | pool of 12; connections kept until service restarts | server-side always | int64 | n/a | nothing to fix |   |   |
| billing-run | Billing | Java 11 | pgjdbc 42.2 | pool of 24; connections kept until service restarts | server-side after 5 uses | int (32-bit) | int (32-bit) | in progress | 26.12 | builds invoice lines nightly from billing.v\_unbilled\_trip |
| statement-render | Billing | Java 11 | pgjdbc 42.2 | opened per job | no | int (32-bit) | int (32-bit) | in test | 26.11 | reads billing.statement\_batch |
| dispute-desk | Billing | C# .NET 8 | Npgsql 8 | pool of 20; connections kept until service restarts | server-side | long | long | done | 26.09 |   |
| credit-tool | Billing | Python 3.11 | psycopg 3 | opened per request | no | int (unbounded) | int (unbounded) | nothing to fix |   |   |
| customer-portal | Portal | TypeScript | node-postgres 8 | pool of 50; connections kept until service restarts | named statements | string | string | in test | 26.11 | sorted trips as text; changed to numeric sort |
| mobile-app | Portal | Kotlin / Swift | via customer-portal | n/a | n/a | string | string | nothing to fix |   |   |
| ivr-bridge | Portal | vendor hosted | via customer-portal | n/a | n/a | string | n/a | nothing to fix |   | vendor confirmed 2 Oct |
| interop-sender | Interop | Java 17 | pgjdbc 42.7 | opened per job | no | long | n/a | done | 26.10 | calls interop.build\_outbound |
| interop-receiver | Interop | Java 17 | pgjdbc 42.7 | opened per job | no | long | n/a | done | 26.10 | calls interop.apply\_acks |
| case-manager | Enforcement | C# .NET 8 | Npgsql 8 | pool of 16; connections kept until service restarts | server-side | long | n/a | in test | 26.11 | calls enforcement.open\_case |
| court-export | Enforcement | Python 3.11 | psycopg 3 | opened per job | no | int (unbounded) | n/a | nothing to fix |   |   |
