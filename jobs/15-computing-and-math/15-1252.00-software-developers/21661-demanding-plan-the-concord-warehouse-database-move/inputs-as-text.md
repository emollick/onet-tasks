# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Build\_sheet\_cdc-wes-db1n\_db2n.pdf

[Open the file](inputs/Build_sheet_cdc-wes-db1n_db2n.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
BLD-1187 rev B
Page 1
Server build sheet
Tryon Managed IT for Uwharrie Grocers Supply  |  Change FW-2291 / BLD-1187  |  Built 12-16 Oct 2026, K.
Sandoval  |  Audit sign-off C. Williams 19 Oct 2026
1. Machines
Item
cdc-wes-db1n (Concord)
cdc-wes-db2n (Statesville)
Address
10.40.12.31
10.60.4.31
Hardware
HPE DL380 Gen11, 2x 16-core, 768 GB
same
/pgdata
7.0 TB NVMe, XFS
same
/pgwal
900 GB NVMe, XFS
same
Network
2x 25 GbE bonded
2x 10 GbE bonded
Concord to
Statesville
10 Gb/s, 3 ms
2. Operating system (both)
Check
Output
cat /etc/redhat-release
Red Hat Enterprise Linux release 9.6 (Plow)
rpm -q glibc
glibc-2.34-168.el9_6.23.x86_64
rpm -q openssl
openssl-3.2.2-6.el9_5.1.x86_64
fips-mode-setup --check
FIPS mode is enabled.
update-crypto-policies --show
FIPS:NO-ENFORCE-EMS
timedatectl
Time zone: UTC (UTC, +0000)
localectl
System Locale: LANG=C.UTF-8
locale -a | grep en_US
en_US.utf8
getenforce
Enforcing
python3 --version
Python 3.9.21
3. PostgreSQL (both)
Item
Setting
Packages
postgresql16-server, -contrib, -plpython3 16.15 (PGDG); postgresql11-server,
-contrib 11.22 (PGDG, for the move)
Cluster
/pgdata/16/data, created with postgresql-16-setup initdb. Empty. Data checksums on
Locale / encoding
C.UTF-8 / UTF8 (from system)
postgresql.conf
as installed, except listen_addresses, shared_buffers = 192GB, ssl = on
pg_hba.conf
hostssl all all 10.0.0.0/8 scram-sha-256
4. Firewall (FW-2291)
From
To
Port
Status
cdc-wes-db1n
cdc-wes-db1
5432
open since 19 Oct 2026
10.40.12.0/24, 10.40.14.60, 10.40.16.0/22
cdc-wes-db1n
5432
open
10.12.0.0/16 (office, reports, ERP)
cdc-wes-db1n
5432
open

--- page 2 of 2 ---
BLD-1187 rev B
Page 2
From
To
Port
Status
cdc-wes-db1n, cdc-wes-db2n
each other
5432
open
anything else
both
5432
closed
5. Hand-over notes
FIPS mode was switched on at install per UGS-SEC-014 and is part of the signed build. The
NO-ENFORCE-EMS module is there so that older TLS 1.2 clients can still open an encrypted connection,
agreed with C. Williams. Nightly backup job for the new pair is not set up yet, waiting for the final design. Old pair
(cdc-wes-db1, rdc-wes-db2) to be unplugged when Sugaw Creek says so, and before the policy date.
```

## Concord\_weekend\_windows\_rev6.xlsx

[Open the file](inputs/Concord_weekend_windows_rev6.xlsx) · Excel workbook, 8 KB

**Sheet: Weekend windows**

| Concord DC - weekend system windows, winter/spring |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Owner: L. Rivera, Concord operations. Rev 6, 11 Nov 2026. Times are local. |   |   |   |   |   |   |
| Blank = no window. A window is the gap between the last outbound trailer closing and receiving opening. |   |   |   |   |   |   |
| Saturday | Sunday | Window opens | Window closes (Sun) | Hours | What is going on | Forecast cases/day, week after |
| 2026-11-21 | 2026-11-22 |   |   | 0 | PEAK FREEZE. Thanksgiving build, DC runs through | 612000 |
| 2026-11-28 | 2026-11-29 | 22:00 | 04:00 | 6 | PEAK FREEZE | 548000 |
| 2026-12-05 | 2026-12-06 | 22:00 | 04:00 | 6 | PEAK FREEZE | 566000 |
| 2026-12-12 | 2026-12-13 |   |   | 0 | PEAK FREEZE. Christmas build, DC runs through | 624000 |
| 2026-12-19 | 2026-12-20 |   |   | 0 | PEAK FREEZE. Christmas build, DC runs through | 631000 |
| 2026-12-26 | 2026-12-27 | 22:00 | 04:00 | 6 | PEAK FREEZE. Short crew | 534000 |
| 2027-01-02 | 2027-01-03 | 22:00 | 04:00 | 6 | PEAK FREEZE (ends midnight Sunday) | 472000 |
| 2027-01-09 | 2027-01-10 | 22:00 | 04:00 | 6 | Normal weekend | 468000 |
| 2027-01-16 | 2027-01-17 | 22:00 | 04:00 | 6 | Normal weekend. MLK Monday is a normal ship day for us | 470000 |
| 2027-01-23 | 2027-01-24 |   |   | 0 | ANNUAL PHYSICAL COUNT Sat 06:00 - Mon 04:00. Every location scanned, system has to be up | 461000 |
| 2027-01-30 | 2027-01-31 | 00:00 | 04:00 | 4 | Period 1 close. ERP posts shipments until midnight Saturday so window opens Sun 00:00, not Sat 22:00 | 474000 |
| 2027-02-06 | 2027-02-07 | 22:00 | 04:00 | 6 | Normal weekend. Big-game orders start Mon 8 Feb | 511000 |
| 2027-02-13 | 2027-02-14 |   |   | 0 | Big game Sunday + Valentine's. DC runs through | 483000 |
| 2027-02-20 | 2027-02-21 | 22:00 | 04:00 | 6 | Normal weekend | 466000 |
| 2027-02-27 | 2027-02-28 | 20:00 | 08:00 | 12 | Main switchgear replacement (Duke + Hanlon Electric). Conveyor control panels dead 20:00-08:00. Server room on the rental generator. | 469000 |
| 2027-03-06 | 2027-03-07 | 22:00 | 04:00 | 6 | Normal weekend | 477000 |
| 2027-03-13 | 2027-03-14 | 22:00 | 04:00 | 6 | Normal weekend. Clocks change | 479000 |
| 2027-03-20 | 2027-03-21 |   |   | 0 | Easter build, DC runs through | 528000 |
| 2027-03-27 | 2027-03-28 | 22:00 | 04:00 | 30 | Easter Sunday closed. Window closes MONDAY 29 Mar 04:00 | 455000 |
| 2027-04-03 | 2027-04-04 | 22:00 | 04:00 | 6 | Period 3 close, normal window | 468000 |

**Sheet: House rules**

| Peak freeze | Mon 16 Nov 2026 to Sun 3 Jan 2027 inclusive. No changes to anything in production: FlowDeck, its database, the RF and voice systems, ERP, printers, network. Machines not yet in production, and the test system cdc-wes-tst1, are not covered by the freeze. |
|---|---|
| Weekdays | The DC runs Sunday 04:00 to Saturday 22:00. There is no weekday window, not even five minutes. Last unplanned stop (Aug, 22 minutes) cost us 11 late trailers. |
| End of window | The last 30 minutes of every window belong to Controls. FlowDeck must be up, checked and left alone by then so the shuttles can re-home and receiving can print. |
| People | Two supervisors plus four checkers on the floor for any window with a checkout in it. Four weeks notice for overtime. |
| Who says go | L. Rivera for the floor, Sugaw Creek lead for the system. Both, on the call, out loud. |
| Storm plan | Ice or heavy snow cancels any window. January and February have each lost one weekend in the last four winters. |

## Database\_connections\_2026-11-06.xlsx

[Open the file](inputs/Database_connections_2026-11-06.xlsx) · Excel workbook, 7 KB

**Sheet: Connections**

| What talks to the FlowDeck database |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Compiled by Tryon Managed IT from pg\_stat\_activity and a walk round, 6 Nov 2026. DNS time-to-live on wes-db.uwharrie.lan is 86400 s. |   |   |   |   |   |   |   |
| System | Looked after by | Where it runs | Database login | Driver and version | Connects to | Used for | Notes |
| FlowDeck app servers (2) | Sugaw Creek | fd-app1, fd-app2 | flowdeck\_app | pgjdbc 42.1.4 (bundled with 7.6) | wes-db.uwharrie.lan | Everything | Windows Server 2019. Driver comes with the FlowDeck release, cannot be swapped on its own |
| FlowDeck scheduler | Sugaw Creek | fd-app1 | flowdeck\_app | pgjdbc 42.1.4 (bundled with 7.6) | wes-db.uwharrie.lan | Waves, replenishment | Same install as above |
| RF gateways (2) | Sugaw Creek | rf-gw1, rf-gw2 | rf\_gateway | libpq 9.6.24 (RF Gateway 4.8) | wes-db.uwharrie.lan | 340 handhelds | Own installer, separate from FlowDeck |
| PLC bridge | Sugaw Creek | plc-br1 | plc\_bridge | libpq 10.23 | 10.40.12.21 | Conveyor and sorters, 18 zones | Address is in plcbridge.ini |
| VoxPick voice appliance | VoxPick Systems | voxpick1 (10.40.14.60) | voxpick | pgjdbc 9.4-1201, Java 8u381 | 10.40.12.21 | 110 voice pickers, 60% of cases | Sealed box. Address, user, password and SSL on/off can be set on its admin page, nothing else. Vendor: next release with a newer driver is May 2027 |
| Label print server (LabelWright 6) | Uwharrie IT | cdc-lbl1 | labelwright | psqlODBC 09.03.0300 | wes-db.uwharrie.lan | Every carton and pallet label | Windows Server 2016. LabelWright supports any current psqlODBC, 64-bit |
| ERP interface | Uwharrie IT | uwh-int2 | host\_erp | pgjdbc 42.2.5 | wes-db.uwharrie.lan | Orders in, shipments out | Connection pool caches the address until restarted |
| Crystal Reports server | Uwharrie IT | uwh-rpt1 | ugs\_bi | psqlODBC 09.05.0400 | wes-db.uwharrie.lan | 41 reports, 06:00 pack to store ops | Shares the login with Power BI |
| Power BI gateway | Uwharrie IT | uwh-pbi1 | ugs\_bi | Npgsql 4.0.10 | wes-db.uwharrie.lan | Dashboards | Refresh at :15 past the hour |
| Yard app | Dockline | uwh-yard1 | yardapp | Npgsql 3.1.9 | wes-db.uwharrie.lan | Trailer moves, gate | Dockline says build 2.8 (Npgsql 6) is ready when we are |
| Claims portal | Uwharrie IT for J. Warren | uwh-web3 | claims\_portal | PHP 7.2 pdo\_pgsql, libpq 9.6.10 | wes-db.uwharrie.lan | Load and damage photos for store claims | Reads photos straight out of the database. Heaviest on Mondays |
| Slotting script | Tryon Managed IT | uwh-int2 | slotting | psycopg2-binary 2.9.9 | wes-db.uwharrie.lan | Nightly slotting run 05:00, calls cust.uw\_slot\_score | Wrote it in 2018, has been fine since |
| Monitoring | Tryon Managed IT | cdc-mon1 | monitor | psql 9.2.24 (CentOS 7) | 10.40.12.21 | check\_postgres, pages the on-call |   |
| DR standby | Tryon Managed IT | rdc-wes-db2 | repl | PostgreSQL 11.22 (RHEL 7.9) | 10.40.12.21 | Streaming copy in Statesville | To be replaced by cdc-wes-db2n |
| Analyst desktops | Various | about 9 PCs | ugs\_bi | pgAdmin, Excel ODBC, mixed | wes-db.uwharrie.lan | Ad hoc | Not sure anyone has a full list |

## FlowDeck\_7.9\_and\_8.4\_installation\_notes.docx

[Open the file](inputs/FlowDeck_7.9_and_8.4_installation_notes.docx) · Word document, 38 KB

Sugaw Creek Automation, Product Engineering. Document FD-IN-0412, issue 3, 2 October 2026. Questions: care@sugawcreekautomation.com

#### 1. What runs on what

| FlowDeck | PostgreSQL      | Database server OS | Can be reached from |
|----------|-----------------|--------------------|---------------------|
| 7.6      | 9.6, 10, 11, 12 | RHEL 6, 7          | 7.x                 |
| 7.9      | 11 to 16        | RHEL 7, 8, 9       | 7.4 and later       |
| 8.4      | 14 to 17        | RHEL 8, 9          | 7.9 only            |

Combinations outside the table are not supported. The installer checks the database version and stops.

#### 2. Release 7.9

##### Installing

- FlowDeck is down for the whole installation. Allow 75 minutes on a site with 1 to 3 TB, including the floor spot check.

- The installer adds three tables (intf.outbound_retry, event.lane_balance, cfg.dock_profile), eleven columns on existing tables and their defaults. It does not rewrite large tables.

- It can be undone. The uninstaller drops what was added and returns the site to 7.6 in about 20 minutes, with no loss of data.

- Run flowdeck-collect again afterwards. Listings made before the installation no longer describe the database.

##### What changes

- FlowDeck servers: bundled PostgreSQL driver is now pgjdbc 42.7.4 (was 42.1.4).

- RF Gateway 5.3 is on the same media as an optional install. It carries libpq 16. Twelve minutes for a pair, one at a time, handhelds reconnect by themselves.

- Label rules: the label parser is now written in PL/pgSQL. FlowDeck itself no longer uses PL/Python. Functions added by a customer are left alone.

- Duplicate message check: new setting intf.dedupe.hash = md5 \| sha256, default md5 as before. With sha256, FlowDeck matches on ux_inbound_message_payload_sha256, a unique index on sha256(raw_payload). Build it first with flowdeck-admin dedupe-index, which works online (about 40 minutes for 40 million messages). The older index ux_inbound_message_payload_md5 is not removed. Needs PostgreSQL 11 or later.

- DocStore is unchanged in 7.9. Photos stay where they are. Photos are written once and never edited.

- Partition and housekeeping jobs are unchanged.

#### 3. Release 8.4

##### Installing

- FlowDeck is down for the whole installation. On a 2 TB site allow 150 minutes.

- The installer rewrites event.scan_event with a new column layout, splits ord.order_header in two, and moves DocStore photos into ordinary tables.

- It cannot be undone. The way back to 7.9 is to restore the backup taken before the installation.

##### What is new

- Dock screens: live door map, trailer dwell, load photos on the tile.

- Wave planner with drag and drop.

- Slotting advisor. Replaces customer slotting scripts if you choose.

- Single sign-on.

#### 4. Known issues

| Ref      | Release      | Issue                                                               | Way round               |
|----------|--------------|---------------------------------------------------------------------|-------------------------|
| FD-9918  | 7.9.0        | Dock profile screen shows metric units after upgrade                | Set units once per site |
| FD-9931  | 7.9.0, 7.9.1 | Scheduler starts twice if the service is restarted within 5 seconds | Fixed in 7.9.2          |
| FD-10077 | 8.4.0        | Sign-on page slow with more than 500 users                          | Fixed in 8.4.1          |

## Greer\_move\_and\_Concord\_bench.xlsx

[Open the file](inputs/Greer_move_and_Concord_bench.xlsx) · Excel workbook, 9 KB

**Sheet: Greer cutover Sep 2025**

| Greer SC (Palmetto Table Foods) - database move, Sun 14 Sep 2025 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| FlowDeck 7.8, PostgreSQL 13 on RHEL 8 to PostgreSQL 16 on RHEL 9. 612 GB. Table-by-table live copy, A. Berry. Window was 23:00-05:00. |   |   |   |   |   |   |   |
| Photos at Greer are kept on a file share. Greer signed off with no way back after go. |   |   |   |   |   |   |   |
| Concord column added by P. Ramirez, 10 Nov 2026. Like for like with the Greer steps only. |   |   |   |   |   |   |   |
| # | Step | Start | Finish | Greer minutes | Concord estimate, minutes (PR) | Remarks | Order |
| 1 | Close waves, stop the ERP interface, run the conveyor empty | 23:00 | 23:18 | 18 | 25 | More zones at Concord |   |
| 2 | Stop FlowDeck, RF gateways, voice | 23:18 | 23:25 | 7 | 10 |   |   |
| 3 | Old database to read-only, wait for the new one to catch up, confirm | 23:25 | 23:33 | 8 | 10 | Lag was 4 s |   |
| 4 | Set sequences on the new database | 23:33 | 23:36 | 3 | 5 | Script generates the statements |   |
| 5 | Refresh materialized views on the new database | 23:36 | 23:52 | 16 | 35 | Does not depend on 6 | Can share the time with step 6 |
| 6 | Compare old and new: counts and spot sums | 23:36 | 00:04 | 28 | 40 | Concord figure assumes closed months are compared in the days before | Needs step 4 |
| 7 | Repoint every client and start FlowDeck on the new database | 00:04 | 00:22 | 18 | 30 | Greer had 8 clients |   |
| 8 | PLC bridge re-registers all zones | 00:22 | 00:37 | 15 | 25 | Needs FlowDeck up. 18 zones at Concord |   |
| 9 | Floor checkout, 14 scripted scenarios | 00:37 | 01:12 | 35 | 50 | Receive, putaway, wave, RF pick, voice pick, label, sort, load, ship confirm | Needs step 8 |
| 10 | Go / no-go call | 01:12 | 01:20 | 8 | 10 |   |   |
| 11 | IF NO-GO: repoint clients to the old database, restart FlowDeck, spot check | - | - | 26 | 40 | Timed at the Greer rehearsal, not needed on the night | Starts after step 10 |

**Sheet: Concord bench Oct 2026**

| Timings on the new Concord servers |   |   |   |
|---|---|---|---|
| K. Sandoval (Tryon) and P. Ramirez. GB and MB here are 1024-based. |   |   |   |
| When | What | Result | Remarks |
| 20 Oct | pg\_dump -Fd -j 6, cdc-wes-db1 to cdc-wes-db1n over the LAN, started 21:30 | 5 h 38 min | RF response went from 0.4 s to 2.1 s after 04:00 |
| 21 Oct | pg\_restore -j 8 of the same dump into an empty database (en\_US.UTF-8) | 9 h 52 min | Finished. "errors ignored on restore: 5". Log not kept |
| 21 Oct | of which: indexes with a text or varchar column in the key, all jobs together | 142 GB of index per hour | Reference rate for building or rebuilding on this box |
| 21 Oct | of which: indexes on numbers and timestamps only, all jobs together | 230 GB of index per hour |   |
| 24 Oct (Sat 22:30) | COPY old to new, 4 streams, floor idle | 85 MB/s total, 38 MB/s best single stream | Old box network card is the limit |
| 27 Oct (Tue 10:00) | COPY old to new, 4 streams, floor busy | 40 MB/s total | Highest rate at which RF response stayed under 0.5 s |
| 27 Oct | Old box disk for write-ahead log (/pgwal) | cannot be enlarged | Mirrored M.2 pair, no free bays. Monitoring pages at 85% full |
| 28 Oct | pg\_upgrade --link 11 to 16 on a half-size copy | 11 min | Say 15 for full size. Had to drop plpythonu and the slotting function to get past its check. Started and answered queries, only tried a handful |

**Sheet: Greer scripts**

- -- A. Berry, Sep 2025. Worked first time at Greer, keep for the next one.
- -- 1. schema
- --    pg\_dump -s flowdeck \| psql -h grr-db1n flowdeck
- -- 2. on the OLD database
- CREATE PUBLICATION flowdeck\_pub FOR ALL TABLES;
- -- 3. on the NEW database
- CREATE SUBSCRIPTION flowdeck\_sub
- CONNECTION 'host=grr-db1 dbname=flowdeck user=repl password=\*\*\*\*\*\*\*\*'
- PUBLICATION flowdeck\_pub;
- -- 4. watch it
- SELECT srrelid::regclass, srsubstate FROM pg\_subscription\_rel ORDER BY 2,1;
- SELECT slot\_name, pg\_size\_pretty(pg\_wal\_lsn\_diff(pg\_current\_wal\_lsn(), confirmed\_flush\_lsn)) FROM pg\_replication\_slots;
- -- 5. on the night, sequences (run on OLD, pipe the output to NEW)
- SELECT format('SELECT setval(%L, %s);', schemaname\|\|'.'\|\|sequencename, last\_value + 1000)
- FROM pg\_sequences WHERE last\_value IS NOT NULL;
- -- 6. finish
- DROP SUBSCRIPTION flowdeck\_sub;   -- on NEW
- DROP PUBLICATION flowdeck\_pub;    -- on OLD

## Service\_agreement\_Schedule\_C.pdf

[Open the file](inputs/Service_agreement_Schedule_C.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
SCA-UGS-2017-014 Amendment 3, Schedule C
Page 1
Support and Services Agreement
between Sugaw Creek Automation, Inc., Charlotte, North Carolina (“Provider”) and Uwharrie Grocers Supply,
Inc. (“Customer”)
Agreement SCA-UGS-2017-014, Amendment 3, effective 1 July 2024. Extract: Schedule C, Changes to
Production.
C.1 Definitions
“Release” means a numbered version of the FlowDeck software. “Platform Change” means a change of the
database software, its version, its operating system or the server on which the production database runs. “Prior
Environment” means the production environment as it stood before a Platform Change. “Go-Live” means the
moment Customer resumes production transactions on the changed environment.
“Recorded Transactions” means all data committed by FlowDeck or by a connected system, including
documents and images.
C.2 Requests
Customer requests changes through Customer Care. Provider answers planning requests with a written
recommendation and plan. Work on site outside a window published by Customer is not permitted.
C.3 Planning
Provider states the proposed date, an alternative date, the expected interruption and the conditions on which the
change will be abandoned. Customer approves in writing not less than four weeks before Go-Live.
C.4 Rehearsal
A Platform Change is preceded by at least one complete, timed rehearsal, including the return to the Prior
Environment. The last rehearsal is completed without a Severity 1 finding not fewer than ten (10) calendar days
before Go-Live. A rehearsal may use a copy of production data.
C.5 One change at a time
The installation of a Release and a Platform Change are separated by not less than fourteen (14) calendar days
of production operation.
C.6 Fallback Period
For seven (7) consecutive calendar days after Go-Live of a Platform Change the Prior Environment is kept
ready, so that production can be returned to it within two (2) hours of Customer’s request and with the loss of no
more than fifteen (15) minutes of Recorded Transactions made since Go-Live.
During the Fallback Period neither party makes a change that would prevent return to the Prior Environment.
C.7 Protection of data
At Go-Live the changed environment has a verified backup and a running standby copy. Photographs attached
to loads and receipts are retained for twenty-four (24) months.
C.8 Go / no-go
The decision is taken jointly by the persons named in the plan, against checks agreed beforehand, and is
recorded with the time. If the checks are not passed by the latest decision time in the plan, the change is
abandoned for that window.

--- page 2 of 2 ---
SCA-UGS-2017-014 Amendment 3, Schedule C
Page 2
C.9 Charges
Planning and one Platform Change in any thirty-six month period are included in the annual fee. A change
abandoned for weather or on Customer’s instruction is not charged again.
```

## case\_41872\_thread.txt

[Open the file](inputs/case_41872_thread.txt) · text, 5 KB

```
SUGAW CREEK AUTOMATION - CUSTOMER CARE          CASE 41872          exported 17 Nov 2026 16:40
Customer: Uwharrie Grocers Supply (Concord DC)  Product: FlowDeck WES 7.6.3
Subject:  Database server is out of support - move to new servers
Severity: 3 (planning)   Owner: B. Matthews
================================================================================

#1  12 Oct 2026 09:20   Sharon Sims (Uwharrie)
Opening this so it has a number. The database server at Concord is from 2017 and Red Hat 7, and
our insurance people have finally noticed. The two new boxes are racked. I need Sugaw Creek to
tell us how we get from one to the other without the DC missing trucks.

#2  12 Oct 2026 14:02   Benjamin Matthews (Sugaw Creek)
Thanks Sharon. Covered under your agreement as a Platform Change. Piotr will collect what we need
from the server and we will get somebody from development to write the recommendation and plan.

#3  15 Oct 2026 10:47   Carmen Williams (Uwharrie Information Security)
For the record, since dates have drifted before. Condition 4 of the cyber policy: nothing running
Red Hat or CentOS 7 may be connected to our network after Sunday 28 February 2027. Paid extended
support does not count, we asked. We have used our one extension. The new boxes were built to our
standard (build sheet attached by Kwame) and the auditors have already signed that build, so it
stays as built. No exceptions on the encryption settings and please do not ask Kwame for one.

#4  22 Oct 2026 08:15   Kwame Sandoval (Tryon Managed IT, for Uwharrie)
Did a full dump and restore on the new box this week. Way too long for a weekend, as expected,
timings are in the sheet Piotr has. A few errors at the end of the restore, didn't chase them
since we won't be going that way.

#5  29 Oct 2026 11:32   Kwame Sandoval (Tryon)
Here is what I'd do. We already keep a streaming standby in Statesville, so do the same again: put
PostgreSQL 11 on the new box (it's installed), let it stream from the old one for a week, and on
the night promote it and run pg_upgrade with --link. Tried it on a half size copy, 11 minutes. It
started, I ran a few queries, fine. Everything in the database comes across because it is a byte
for byte copy, photos and all. No copying tables one by one, nobody has to understand 130 tables.
Call it 20 minutes plus your checkout. If we wanted extra room there is a 12 hour window on
27 Feb with the electrical work.

#6  29 Oct 2026 15:10   Sharon Sims (Uwharrie)
20 minutes sounds lovely. Arthur saw this and has started saying "20 minutes" to people.

#7  2 Nov 2026 09:05   Piotr Ramirez (Sugaw Creek)
Greer went the other way last year, live copy table by table, and it was also quiet. Alexander's
scripts and the timings are in the workbook. He has moved to the Dallas project and is not
reachable on this one. I don't have a view between the two, development should say.

#8  3 Nov 2026 13:26   Linh Rivera (Uwharrie, Concord operations)
Windows sheet attached (rev 5, will update). Please read the rules tab. I would rather not have
this the weekend before the big game, but I'd also rather not have it at all, so tell me what you
think and why. Whatever it is I want to be able to go back. In 2019 we had an upgrade that could
not be undone by Monday lunchtime and we shipped off paper for a day and a half.

#9  4 Nov 2026 10:31   Kwame Sandoval (Tryon)
FYI tuned autovacuum on the old box this morning and zeroed the statistics so we can see the effect.

#10 5 Nov 2026 16:48   Benjamin Matthews (Sugaw Creek)
One for the plan. Uwharrie has paid for 8.4 and the new dock screens are the thing Linh's team
actually wants. If we are taking the system down anyway, can 8.4 go in on the same night? One
outage instead of two, and it would be a good story for the spring user group.

#11 6 Nov 2026 09:12   Linh Rivera (Uwharrie)
Yes please to the dock screens. One outage is better than two.

#12 9 Nov 2026 11:40   Jean Warren (Uwharrie, Store Claims)
Sharon asked me to say what we use. My team settles about 1,100 store claims a month from the load
and damage photos. We need two years back and they need to open on Monday morning. If a photo
is missing we pay the claim.

#13 10 Nov 2026 17:22   Arthur Reyes (Uwharrie, VP Supply Chain)
I will sign whatever is sensible. I want to know the date, how long we are down, what could go
wrong, and that we can go back. Is it still 20 minutes?

#14 11 Nov 2026 08:30   Linh Rivera (Uwharrie)
Windows rev 6 attached. Physical count confirmed 23-24 January.

#15 13 Nov 2026 14:55   Kwame Sandoval (Tryon)
Connections list attached. Firewall lets the new servers reach the old one, that was FW-2291.
I can open others, allow three working days. Outside the freeze obviously.

#16 16 Nov 2026 10:05   Piotr Ramirez (Sugaw Creek)
Collect output, table and index listings and the schema are attached. Listing covers FlowDeck's
own schemas. Write-ahead log volume per hour is in the csv, two ordinary weeks. For rehearsing there is
cdc-wes-tst1: same Red Hat 7, PostgreSQL 11 and FlowDeck 7.6 as production, 3 TB, can be refreshed
from last night's backup in a day.
================================================================================
Attachments on case: see folder
```

## cdc-wes-db1\_collect\_2026-11-16.txt

[Open the file](inputs/cdc-wes-db1_collect_2026-11-16.txt) · text, 10 KB

```
=== flowdeck-collect 2.3 === host cdc-wes-db1 === Mon Nov 16 09:12:07 EST 2026 === run by pramirez (Sugaw Creek support) ===
Case 41872 / Uwharrie Grocers Supply, Concord DC / FlowDeck 7.6.3

--- uname / release / libc
Linux cdc-wes-db1 3.10.0-1160.119.1.el7.x86_64 #1 SMP x86_64 GNU/Linux
Red Hat Enterprise Linux Server release 7.9 (Maipo)
glibc-2.17-326.el7_9.3.x86_64
openssl-1.0.2k-26.el7_9.x86_64
Dell PowerEdge R730, 2x E5-2667v4, 384 GB, purchased 2017-04.  eth0 10.40.12.21/24 1000Mb/s full duplex

--- timedatectl
      Local time: Mon 2026-11-16 09:12:08 EST
       Time zone: America/New_York (EST, -0500)
NTP synchronized: yes

--- df -BG
Filesystem                 1G-blocks   Used  Avail Use% Mounted on
/dev/mapper/vg0-root             80G    31G    49G  39% /
/dev/mapper/vgdata-pgdata      2560G  2379G   181G  93% /pgdata
/dev/md1                        112G    41G    71G  37% /pgwal          (mirrored pair, internal M.2)
nas-cdc:/wes_backup            9000G  6120G  2880G  68% /backup

--- psql: select version(), pg_database_size, settings
PostgreSQL 11.22 on x86_64-pc-linux-gnu, compiled by gcc (GCC) 4.8.5 20150623 (Red Hat 4.8.5-44), 64-bit
 datname  | encoding | datcollate  |  datctype   | pg_database_size | pretty
----------+----------+-------------+-------------+------------------+---------
 flowdeck | UTF8     | en_US.UTF-8 | en_US.UTF-8 |    2485335714365 | 2315 GB
data_checksums = off
pg_stat_database.stats_reset for flowdeck: 2026-11-04 10:22:51-05   (reset by kss after autovacuum tuning)

--- postgresql.conf (non-comment lines)
listen_addresses = '*'
port = 5432
max_connections = 400
shared_buffers = 96GB
work_mem = 32MB
maintenance_work_mem = 2GB
effective_cache_size = 256GB
shared_preload_libraries = 'pg_stat_statements'
wal_level = replica
max_wal_senders = 5
max_replication_slots = 2
wal_keep_segments = 2048
max_wal_size = 8GB
checkpoint_timeout = 15min
hot_standby = on
password_encryption = md5
ssl = on
ssl_cert_file = 'server.crt'
ssl_key_file = 'server.key'
timezone = 'America/New_York'
log_timezone = 'America/New_York'
datestyle = 'iso, mdy'
bytea_output = 'escape'            # LabelWright needs this
default_with_oids = off
operator_precedence_warning = off
stats_temp_directory = '/run/pg_stats'
autovacuum_max_workers = 6
autovacuum_vacuum_cost_limit = 2000
log_min_duration_statement = 2000

--- pg_hba.conf
local   all           postgres                         peer
local   all           all                              md5
hostssl flowdeck      all              10.40.12.0/24   md5
hostssl flowdeck      all              10.40.16.0/22   md5
hostssl flowdeck      voxpick          10.40.14.60/32  md5
hostssl flowdeck      ugs_bi,claims_portal,yardapp 10.12.0.0/16 md5
host    replication   repl             10.60.4.21/32   md5

--- pg_stat_replication
 pid  | usename | application_name | client_addr |   state   | sync_state | replay_lag
------+---------+------------------+-------------+-----------+------------+-----------------
 4471 | repl    | rdc-wes-db2      | 10.60.4.21  | streaming | async      | 00:00:00.412
pg_replication_slots: (0 rows)

--- \du  (rolpassword prefix only)
    rolname     | attributes        | password | used by
----------------+-------------------+----------+----------------------------------
 flowdeck_owner | create db         | md5      | installer, nightly jobs
 flowdeck_app   |                   | md5      | FlowDeck app servers, scheduler
 rf_gateway     |                   | md5      | RF gateways
 plc_bridge     |                   | md5      | PLC bridge
 labelwright    |                   | md5      | label print server
 voxpick        |                   | md5      | voice appliance
 host_erp       |                   | md5      | ERP interface
 ugs_bi         |                   | md5      | Crystal Reports, Power BI gateway
 yardapp        |                   | md5      | yard app
 claims_portal  |                   | md5      | claims portal
 slotting       |                   | md5      | slotting script
 monitor        |                   | md5      | cdc-mon1
 repl           | replication       | md5      | rdc-wes-db2
 postgres       | superuser         | (none)   | local only

--- \dx
        name        | version |   schema
--------------------+---------+------------
 btree_gist         | 1.5     | public
 hstore             | 1.5     | public
 pg_stat_statements | 1.6     | public
 pg_trgm            | 1.4     | public
 pgcrypto           | 1.3     | public
 plpgsql            | 1.0     | pg_catalog
 plpythonu          | 1.0     | pg_catalog

--- crontab -l -u postgres
# m h dom mon dow
0  23 *  * *   /opt/flowdeck/jobs/nightly_dump.sh          # pg_dump -Fc flowdeck to /backup, keeps 3. runs 7-8 h
30 3  *  * *   psql -d flowdeck -f /opt/flowdeck/jobs/rpt_lane_totals.sql
0  2  *  * 0   psql -d flowdeck -f /opt/flowdeck/jobs/refresh_matviews.sql
40 4  *  * 0   vacuumlo -v flowdeck >> /var/log/flowdeck/vacuumlo.log
10 5  3  * *   /opt/flowdeck/jobs/purge.sh
15 3  25 * *   /opt/flowdeck/jobs/make_partitions.sh
*/10 * *  * *  /opt/flowdeck/jobs/lag_check.sh

--- /opt/flowdeck/jobs/purge.sh
#!/bin/bash
# monthly housekeeping. pr 2019, kss 2023
set -e
P="psql -v ON_ERROR_STOP=1 -d flowdeck"
$P -c "DELETE FROM event.exception_log WHERE logged_at < now() - interval '400 days'"
$P -c "DELETE FROM intf.inbound_message WHERE received_at < now() - interval '400 days'"
$P -c "DELETE FROM audit.login_history WHERE logged_in_at < now() - interval '730 days'"
OLD=$(date -d "$(date +%Y-%m-01) -13 months" +%Y_%m)
for t in event.scan_event event.divert_event event.conveyor_fault pick.pick_task; do
  $P -c "ALTER TABLE $t DETACH PARTITION ${t}_p$OLD" -c "DROP TABLE ${t}_p$OLD"
done

--- /opt/flowdeck/jobs/make_partitions.sh
#!/bin/bash
# creates NEXT month's partitions
set -e
N=$(date -d "$(date +%Y-%m-01) +1 month" +%Y-%m-01); E=$(date -d "$N +1 month" +%Y-%m-01); S=$(date -d "$N" +%Y_%m)
for t in event.scan_event event.divert_event event.conveyor_fault pick.pick_task; do
  psql -v ON_ERROR_STOP=1 -d flowdeck -c "CREATE TABLE ${t}_p$S PARTITION OF $t FOR VALUES FROM ('$N') TO ('$E')"
done

--- sequences (schema.sequence  last_value)
audit.change_log_change_id_seq                           787309045
audit.login_history_login_id_seq                           6584357
cfg.device_device_id_seq                                      2654
cfg.label_template_template_id_seq                             409
cfg.location_loc_id_seq                                     134113
cfg.operator_operator_id_seq                                  4907
cfg.printer_printer_id_seq                                     746
cfg.site_site_id_seq                                           490
cfg.sorter_lane_lane_id_seq                                    404
cfg.sorter_sorter_id_seq                                       136
cfg.wave_template_wave_template_id_seq                         906
cfg.zone_zone_id_seq                                           292
cust.uw_claim_claim_id_seq                                  341471
cust.uw_slot_result_result_id_seq                          9140118
event.alert_alert_id_seq                                   4717148
event.battery_swap_swap_id_seq                             2541482
event.conveyor_fault_fault_id_seq                        118400813
event.divert_event_divert_id_seq                        3310800151
event.scan_event_scan_id_seq                            9120440464
intf.inbound_message_message_id_seq                       48498535
intf.item_staging_staging_id_seq                             68656
intf.job_run_run_id_seq                                    3087558
intf.order_staging_staging_id_seq                           389928
intf.outbound_message_message_id_seq                      64782828
inv.adjustment_adjustment_id_seq                           8838941
inv.cycle_count_count_id_seq                              13267396
inv.hold_hold_id_seq                                        491876
inv.item_item_id_seq                                         67853
inv.item_slot_slot_id_seq                                   103919
inv.lot_lot_id_seq                                         2176685
inv.lpn_lpn_id_seq                                        58388748
inv.movement_movement_id_seq                             381843431
inv.on_hand_on_hand_id_seq                                 2009527
inv.replen_task_replen_id_seq                             44852707
lab.label_print_log_print_id_seq                         270532562
lab.label_queue_queue_id_seq                                  2463
lab.serial_block_block_id_seq                                 1128
ord.allocation_allocation_id_seq                          10821719
ord.customer_customer_id_seq                                  1800
ord.order_header_order_id_seq                             10981634
ord.order_line_order_line_id_seq                         474535518
ord.order_note_note_id_seq                                 2811807
ord.route_route_id_seq                                         653
ord.substitution_substitution_id_seq                       3833563
pick.assignment_assignment_id_seq                         24642276
pick.labor_std_std_id_seq                                     7007
pick.pick_task_task_id_seq                              1104220024
pick.short_pick_short_id_seq                               5768062
pick.tote_tote_id_seq                                        49023
pick.voice_session_session_id_seq                          9273655
pick.wave_wave_id_seq                                       190589
recv.appointment_appt_id_seq                                827653
recv.damage_photo_photo_id_seq                              216601
recv.po_line_po_line_id_seq                               27086878
recv.purchase_order_po_id_seq                              1150449
recv.receipt_line_receipt_line_id_seq                     33733971
recv.receipt_receipt_id_seq                                1714215
ship.bol_bol_id_seq                                         456748
ship.carton_carton_id_seq                                234718107
ship.load_photo_photo_id_seq                               2086237
ship.load_plan_load_plan_id_seq                             335205
ship.stop_stop_id_seq                                      3355508
ship.trailer_trailer_id_seq                                 458469

--- FlowDeck server.properties (extract)
docstore.backend=pg_largeobject
docstore.tables=ship.load_photo,recv.damage_photo
docstore.immutable=true
intf.dedupe.hash=md5
schedule.tz=server
db.url=jdbc:postgresql://wes-db.uwharrie.lan:5432/flowdeck?ssl=true

=== end of collect === 0 errors ===
```

## db\_indexes\_2026-11-16.csv

[Open the file](inputs/db_indexes_2026-11-16.csv) · CSV table, 43 KB

| schema | table | index | method | is\_unique | is\_primary | key\_columns | key\_types | key\_collations | nullable\_key\_columns | predicate | size\_bytes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| audit | change\_log | change\_log\_pkey | btree | t | t | change\_id | bigint | - |   |   | 17994776576 |
| audit | change\_log | ix\_change\_log\_changed\_at | btree | f | f | changed\_at | timestamp with time zone | - | changed\_at |   | 20499988480 |
| audit | change\_log | ix\_change\_log\_table\_name\_row\_key | btree | f | f | table\_name, row\_key | character varying(40), character varying(40) | default, default | table\_name, row\_key |   | 48792068096 |
| audit | login\_history | ix\_login\_history\_user\_name\_logged\_in\_at | btree | f | f | user\_name, logged\_in\_at | character varying(40), timestamp with time zone | default, - | user\_name, logged\_in\_at |   | 361373696 |
| audit | login\_history | login\_history\_pkey | btree | t | t | login\_id | bigint | - |   |   | 150888448 |
| cfg | device | device\_pkey | btree | t | t | device\_id | integer | - |   |   | 49152 |
| cfg | device | ux\_device\_device\_code | btree | t | f | device\_code | character varying(24) | default | device\_code |   | 81920 |
| cfg | label\_template | label\_template\_pkey | btree | t | t | template\_id | integer | - |   |   | 8192 |
| cfg | label\_template | ux\_label\_template\_template\_code\_version\_no | btree | t | f | template\_code, version\_no | character varying(30), integer | default, - | template\_code, version\_no |   | 8192 |
| cfg | location | ix\_location\_aisle\_bay | btree | f | f | aisle, bay | character varying(4), character varying(4) | default, default | aisle, bay |   | 3383296 |
| cfg | location | ix\_location\_pick\_path\_seq | btree | f | f | pick\_path\_seq | integer | - | pick\_path\_seq |   | 3342336 |
| cfg | location | location\_pkey | btree | t | t | loc\_id | integer | - |   |   | 3039232 |
| cfg | location | ux\_location\_loc\_code | btree | t | f | loc\_code | character varying(14) | default | loc\_code |   | 4612096 |
| cfg | operator | operator\_pkey | btree | t | t | operator\_id | integer | - |   |   | 98304 |
| cfg | operator | ux\_operator\_badge\_no | btree | t | f | badge\_no | character varying(12) | default | badge\_no |   | 106496 |
| cfg | parameter | parameter\_pkey | btree | t | t | param\_key | character varying(80) | default |   |   | 65536 |
| cfg | printer | printer\_pkey | btree | t | t | printer\_id | integer | - |   |   | 8192 |
| cfg | printer | ux\_printer\_printer\_code | btree | t | f | printer\_code | character varying(20) | default | printer\_code |   | 8192 |
| cfg | reason\_code | reason\_code\_pkey | btree | t | t | reason\_code | character varying(12) | default |   |   | 8192 |
| cfg | site | site\_pkey | btree | t | t | site\_id | integer | - |   |   | 8192 |
| cfg | sorter | sorter\_pkey | btree | t | t | sorter\_id | integer | - |   |   | 8192 |
| cfg | sorter | ux\_sorter\_sorter\_code | btree | t | f | sorter\_code | character varying(12) | default | sorter\_code |   | 8192 |
| cfg | sorter\_lane | sorter\_lane\_pkey | btree | t | t | lane\_id | integer | - |   |   | 8192 |
| cfg | sorter\_lane | ux\_sorter\_lane\_sorter\_id\_lane\_no | btree | t | f | sorter\_id, lane\_no | integer, integer | -, - | sorter\_id, lane\_no |   | 8192 |
| cfg | user\_account | user\_account\_pkey | btree | t | t | user\_id | integer | - |   |   | 8192 |
| cfg | user\_account | ux\_user\_account\_lower\_name | btree | t | f | lower(user\_name::text) | text | default |   |   | 16384 |
| cfg | user\_role | user\_role\_pkey | btree | t | t | user\_id, role\_code | integer, character varying(30) | -, default |   |   | 49152 |
| cfg | wave\_template | wave\_template\_pkey | btree | t | t | wave\_template\_id | integer | - |   |   | 8192 |
| cfg | zone | ux\_zone\_zone\_code | btree | t | f | zone\_code | character varying(12) | default | zone\_code |   | 8192 |
| cfg | zone | zone\_pkey | btree | t | t | zone\_id | integer | - |   |   | 8192 |
| cust | uw\_claim | ix\_uw\_claim\_trailer\_id | btree | f | f | trailer\_id | integer | - | trailer\_id |   | 8019968 |
| cust | uw\_claim | uw\_claim\_pkey | btree | t | t | claim\_id | bigint | - |   |   | 7446528 |
| cust | uw\_claim | ux\_uw\_claim\_claim\_no | btree | t | f | claim\_no | character varying(20) | default | claim\_no |   | 13950976 |
| cust | uw\_slot\_result | ix\_uw\_slot\_result\_item\_id\_run\_date | btree | f | f | item\_id, run\_date | integer, date | -, - | run\_date, item\_id |   | 218939392 |
| cust | uw\_slot\_result | ix\_uw\_slot\_result\_loc\_code | btree | f | f | loc\_code | character varying(14) | C | loc\_code |   | 282812416 |
| cust | uw\_slot\_result | uw\_slot\_result\_pkey | btree | t | t | result\_id | bigint | - |   |   | 187088896 |
| cust | uw\_store\_calendar | uw\_store\_calendar\_pkey | btree | t | t | customer\_id, cal\_date | integer, date | -, - |   |   | 2179072 |
| event | alert | alert\_pkey | btree | t | t | alert\_id | bigint | - |   |   | 107757568 |
| event | alert | ix\_alert\_raised\_at | btree | f | f | raised\_at | timestamp without time zone | - | raised\_at |   | 127664128 |
| event | battery\_swap | battery\_swap\_pkey | btree | t | t | swap\_id | bigint | - |   |   | 55140352 |
| event | battery\_swap | ix\_battery\_swap\_device\_id\_swapped\_at | btree | f | f | device\_id, swapped\_at | integer, timestamp without time zone | -, - | device\_id, swapped\_at |   | 84918272 |
| event | conveyor\_fault\_p2025\_11 | conveyor\_fault\_p2025\_11\_pkey | btree | t | t | fault\_id, fault\_ts | bigint, timestamp without time zone | -, - |   |   | 104693760 |
| event | conveyor\_fault\_p2025\_11 | conveyor\_fault\_p2025\_11\_plc\_code\_fault\_ts\_idx | btree | f | f | plc\_code, fault\_ts | character varying(16), timestamp without time zone | default, - | plc\_code |   | 145006592 |
| event | conveyor\_fault\_p2025\_12 | conveyor\_fault\_p2025\_12\_pkey | btree | t | t | fault\_id, fault\_ts | bigint, timestamp without time zone | -, - |   |   | 108142592 |
| event | conveyor\_fault\_p2025\_12 | conveyor\_fault\_p2025\_12\_plc\_code\_fault\_ts\_idx | btree | f | f | plc\_code, fault\_ts | character varying(16), timestamp without time zone | default, - | plc\_code |   | 159186944 |
| event | conveyor\_fault\_p2026\_01 | conveyor\_fault\_p2026\_01\_pkey | btree | t | t | fault\_id, fault\_ts | bigint, timestamp without time zone | -, - |   |   | 89047040 |
| event | conveyor\_fault\_p2026\_01 | conveyor\_fault\_p2026\_01\_plc\_code\_fault\_ts\_idx | btree | f | f | plc\_code, fault\_ts | character varying(16), timestamp without time zone | default, - | plc\_code |   | 128851968 |
| event | conveyor\_fault\_p2026\_02 | conveyor\_fault\_p2026\_02\_pkey | btree | t | t | fault\_id, fault\_ts | bigint, timestamp without time zone | -, - |   |   | 91258880 |
| event | conveyor\_fault\_p2026\_02 | conveyor\_fault\_p2026\_02\_plc\_code\_fault\_ts\_idx | btree | f | f | plc\_code, fault\_ts | character varying(16), timestamp without time zone | default, - | plc\_code |   | 129761280 |
| event | conveyor\_fault\_p2026\_03 | conveyor\_fault\_p2026\_03\_pkey | btree | t | t | fault\_id, fault\_ts | bigint, timestamp without time zone | -, - |   |   | 96960512 |
| event | conveyor\_fault\_p2026\_03 | conveyor\_fault\_p2026\_03\_plc\_code\_fault\_ts\_idx | btree | f | f | plc\_code, fault\_ts | character varying(16), timestamp without time zone | default, - | plc\_code |   | 135708672 |
| event | conveyor\_fault\_p2026\_04 | conveyor\_fault\_p2026\_04\_pkey | btree | t | t | fault\_id, fault\_ts | bigint, timestamp without time zone | -, - |   |   | 98369536 |
| event | conveyor\_fault\_p2026\_04 | conveyor\_fault\_p2026\_04\_plc\_code\_fault\_ts\_idx | btree | f | f | plc\_code, fault\_ts | character varying(16), timestamp without time zone | default, - | plc\_code |   | 141844480 |
| event | conveyor\_fault\_p2026\_05 | conveyor\_fault\_p2026\_05\_pkey | btree | t | t | fault\_id, fault\_ts | bigint, timestamp without time zone | -, - |   |   | 102711296 |
| event | conveyor\_fault\_p2026\_05 | conveyor\_fault\_p2026\_05\_plc\_code\_fault\_ts\_idx | btree | f | f | plc\_code, fault\_ts | character varying(16), timestamp without time zone | default, - | plc\_code |   | 144769024 |
| event | conveyor\_fault\_p2026\_06 | conveyor\_fault\_p2026\_06\_pkey | btree | t | t | fault\_id, fault\_ts | bigint, timestamp without time zone | -, - |   |   | 97918976 |
| event | conveyor\_fault\_p2026\_06 | conveyor\_fault\_p2026\_06\_plc\_code\_fault\_ts\_idx | btree | f | f | plc\_code, fault\_ts | character varying(16), timestamp without time zone | default, - | plc\_code |   | 148078592 |
| event | conveyor\_fault\_p2026\_07 | conveyor\_fault\_p2026\_07\_pkey | btree | t | t | fault\_id, fault\_ts | bigint, timestamp without time zone | -, - |   |   | 102924288 |
| event | conveyor\_fault\_p2026\_07 | conveyor\_fault\_p2026\_07\_plc\_code\_fault\_ts\_idx | btree | f | f | plc\_code, fault\_ts | character varying(16), timestamp without time zone | default, - | plc\_code |   | 143130624 |

… (290 more rows in the original file)

## db\_relations\_2026-11-16.csv

[Open the file](inputs/db_relations_2026-11-16.csv) · CSV table, 14 KB

| schema | relation | kind | partition\_of | persistence | has\_primary\_key | replica\_identity | est\_rows | heap\_bytes | toast\_bytes | index\_bytes | total\_bytes | n\_tup\_ins | n\_tup\_upd | n\_tup\_del |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| audit | change\_log | table |   | permanent | t | default | 702000000 | 369964523520 | 0 | 87286833152 | 457251356672 | 10542369 | 0 | 0 |
| audit | login\_history | table |   | permanent | t | default | 6100000 | 498999296 | 0 | 512262144 | 1011261440 | 104533 | 0 | 0 |
| cfg | device | table |   | permanent | t | default | 2160 | 188416 | 0 | 131072 | 319488 | 1 | 3101232 | 0 |
| cfg | label\_template | table |   | permanent | t | default | 96 | 8192 | 589824 | 16384 | 614400 | 0 | 0 | 0 |
| cfg | location | table |   | permanent | t | default | 118400 | 12255232 | 0 | 14376960 | 26632192 | 65 | 0 | 0 |
| cfg | operator | table |   | permanent | t | default | 3890 | 466944 | 0 | 204800 | 671744 | 2 | 0 | 0 |
| cfg | parameter | table |   | permanent | t | default | 1240 | 204800 | 0 | 65536 | 270336 | 0 | 0 | 0 |
| cfg | printer | table |   | permanent | t | default | 184 | 16384 | 0 | 16384 | 32768 | 0 | 0 | 0 |
| cfg | printer\_map\_legacy | table |   | permanent | f | default | 311 | 24576 | 0 | 0 | 24576 | 0 | 0 | 0 |
| cfg | reason\_code | table |   | permanent | t | default | 143 | 8192 | 0 | 8192 | 16384 | 0 | 0 | 0 |
| cfg | site | table |   | permanent | t | default | 1 | 8192 | 0 | 8192 | 16384 | 0 | 0 | 0 |
| cfg | sorter | table |   | permanent | t | default | 4 | 8192 | 0 | 16384 | 24576 | 0 | 0 | 0 |
| cfg | sorter\_lane | table |   | permanent | t | default | 212 | 8192 | 0 | 16384 | 24576 | 0 | 0 | 0 |
| cfg | user\_account | table |   | permanent | t | default | 612 | 73728 | 0 | 24576 | 98304 | 0 | 0 | 0 |
| cfg | user\_role | table |   | permanent | t | default | 1320 | 81920 | 0 | 49152 | 131072 | 0 | 0 | 0 |
| cfg | wave\_template | table |   | permanent | t | default | 74 | 16384 | 0 | 8192 | 24576 | 0 | 0 | 0 |
| cfg | zone | table |   | permanent | t | default | 46 | 8192 | 0 | 16384 | 24576 | 0 | 0 | 0 |
| cust | uw\_claim | table |   | permanent | t | default | 286000 | 28631040 | 0 | 29417472 | 58048512 | 4437 | 5975 | 0 |
| cust | uw\_slot\_result | table |   | permanent | t | default | 7400000 | 605347840 | 0 | 688840704 | 1294188544 | 107274 | 0 | 0 |
| cust | uw\_store\_calendar | table |   | permanent | t | default | 88200 | 7315456 | 0 | 2179072 | 9494528 | 1288 | 0 | 0 |
| event | alert | table |   | permanent | t | default | 4300000 | 351756288 | 0 | 235421696 | 587177984 | 73716 | 0 | 0 |
| event | battery\_swap | table |   | permanent | t | default | 2200000 | 132128768 | 0 | 140058624 | 272187392 | 35151 | 0 | 0 |
| event | conveyor\_fault | partitioned table |   | permanent | t | default | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| event | conveyor\_fault\_p2025\_11 | table | event.conveyor\_fault | permanent | t | default | 3103515 | 264536064 | 0 | 249700352 | 514236416 | 0 | 0 | 0 |
| event | conveyor\_fault\_p2025\_12 | table | event.conveyor\_fault | permanent | t | default | 3233910 | 275644416 | 0 | 267329536 | 542973952 | 0 | 0 | 0 |
| event | conveyor\_fault\_p2026\_01 | table | event.conveyor\_fault | permanent | t | default | 2684543 | 228818944 | 0 | 217899008 | 446717952 | 0 | 0 | 0 |
| event | conveyor\_fault\_p2026\_02 | table | event.conveyor\_fault | permanent | t | default | 2692898 | 229531648 | 0 | 221020160 | 450551808 | 0 | 0 | 0 |
| event | conveyor\_fault\_p2026\_03 | table | event.conveyor\_fault | permanent | t | default | 2894078 | 246677504 | 0 | 232669184 | 479346688 | 0 | 0 | 0 |
| event | conveyor\_fault\_p2026\_04 | table | event.conveyor\_fault | permanent | t | default | 2923062 | 249151488 | 0 | 240214016 | 489365504 | 0 | 0 | 0 |
| event | conveyor\_fault\_p2026\_05 | table | event.conveyor\_fault | permanent | t | default | 3006713 | 256278528 | 0 | 247480320 | 503758848 | 0 | 0 | 0 |
| event | conveyor\_fault\_p2026\_06 | table | event.conveyor\_fault | permanent | t | default | 2978550 | 253878272 | 0 | 245997568 | 499875840 | 0 | 0 | 0 |
| event | conveyor\_fault\_p2026\_07 | table | event.conveyor\_fault | permanent | t | default | 2994444 | 255238144 | 0 | 246054912 | 501293056 | 0 | 0 | 0 |
| event | conveyor\_fault\_p2026\_08 | table | event.conveyor\_fault | permanent | t | default | 2862136 | 243957760 | 0 | 235470848 | 479428608 | 0 | 0 | 0 |
| event | conveyor\_fault\_p2026\_09 | table | event.conveyor\_fault | permanent | t | default | 2861350 | 243892224 | 0 | 232873984 | 476766208 | 0 | 0 | 0 |
| event | conveyor\_fault\_p2026\_10 | table | event.conveyor\_fault | permanent | t | default | 2936226 | 250273792 | 0 | 239509504 | 489783296 | 0 | 0 | 0 |
| event | conveyor\_fault\_p2026\_11 | table | event.conveyor\_fault | permanent | t | default | 1593331 | 135806976 | 0 | 128016384 | 263823360 | 1258731 | 31866 | 0 |
| event | divert\_event | partitioned table |   | permanent | t | default | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| event | divert\_event\_p2025\_11 | table | event.divert\_event | permanent | t | default | 78568070 | 8045797376 | 0 | 9470763008 | 17516560384 | 0 | 0 | 0 |
| event | divert\_event\_p2025\_12 | table | event.divert\_event | permanent | t | default | 81961543 | 8393310208 | 0 | 9744556032 | 18137866240 | 0 | 0 | 0 |
| event | divert\_event\_p2026\_01 | table | event.divert\_event | permanent | t | default | 68686735 | 7033896960 | 0 | 8411537408 | 15445434368 | 0 | 0 | 0 |
| event | divert\_event\_p2026\_02 | table | event.divert\_event | permanent | t | default | 69411009 | 7108067328 | 0 | 8435744768 | 15543812096 | 0 | 0 | 0 |
| event | divert\_event\_p2026\_03 | table | event.divert\_event | permanent | t | default | 73771921 | 7554646016 | 0 | 8912625664 | 16467271680 | 0 | 0 | 0 |
| event | divert\_event\_p2026\_04 | table | event.divert\_event | permanent | t | default | 74350145 | 7613857792 | 0 | 8946466816 | 16560324608 | 0 | 0 | 0 |
| event | divert\_event\_p2026\_05 | table | event.divert\_event | permanent | t | default | 76983019 | 7883481088 | 0 | 9022521344 | 16906002432 | 0 | 0 | 0 |
| event | divert\_event\_p2026\_06 | table | event.divert\_event | permanent | t | default | 76041317 | 7787044864 | 0 | 9046900736 | 16833945600 | 0 | 0 | 0 |
| event | divert\_event\_p2026\_07 | table | event.divert\_event | permanent | t | default | 76015026 | 7784349696 | 0 | 9270558720 | 17054908416 | 0 | 0 | 0 |
| event | divert\_event\_p2026\_08 | table | event.divert\_event | permanent | t | default | 72957258 | 7471218688 | 0 | 8828133376 | 16299352064 | 0 | 0 | 0 |
| event | divert\_event\_p2026\_09 | table | event.divert\_event | permanent | t | default | 72758978 | 7450918912 | 0 | 8642117632 | 16093036544 | 0 | 0 | 0 |
| event | divert\_event\_p2026\_10 | table | event.divert\_event | permanent | t | default | 75474291 | 7728979968 | 0 | 9065889792 | 16794869760 | 0 | 0 | 0 |
| event | divert\_event\_p2026\_11 | table | event.divert\_event | permanent | t | default | 40779040 | 4175994880 | 0 | 5005606912 | 9181601792 | 32215441 | 0 | 0 |
| event | exception\_log | table |   | permanent | f | default | 96200000 | 22292807680 | 0 | 7622230016 | 29915037696 | 2886000 | 0 | 0 |
| event | scan\_event | partitioned table |   | permanent | t | default | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| event | scan\_event\_p2025\_11 | table | event.scan\_event | permanent | t | default | 258862385 | 35989504000 | 0 | 46083530752 | 82073034752 | 0 | 0 | 0 |
| event | scan\_event\_p2025\_12 | table | event.scan\_event | permanent | t | default | 274146793 | 38114484224 | 0 | 48478339072 | 86592823296 | 0 | 0 | 0 |
| event | scan\_event\_p2026\_01 | table | event.scan\_event | permanent | t | default | 231170583 | 32139526144 | 0 | 41624059904 | 73763586048 | 0 | 0 | 0 |
| event | scan\_event\_p2026\_02 | table | event.scan\_event | permanent | t | default | 230288854 | 32016941056 | 0 | 41355337728 | 73372278784 | 0 | 0 | 0 |
| event | scan\_event\_p2026\_03 | table | event.scan\_event | permanent | t | default | 248614604 | 34564759552 | 0 | 44355100672 | 78919860224 | 0 | 0 | 0 |
| event | scan\_event\_p2026\_04 | table | event.scan\_event | permanent | t | default | 248376910 | 34531713024 | 0 | 45171113984 | 79702827008 | 0 | 0 | 0 |
| event | scan\_event\_p2026\_05 | table | event.scan\_event | permanent | t | default | 255416842 | 35510468608 | 0 | 44875874304 | 80386342912 | 0 | 0 | 0 |

… (76 more rows in the original file)

## flowdeck\_schema\_2026-11-16.sql

[Open the file](inputs/flowdeck_schema_2026-11-16.sql) · SQL code, 230 KB

```
--
-- PostgreSQL database dump
--

-- Dumped from database version 11.22
-- Dumped by pg_dump version 11.22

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
-- Name: audit; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA audit;


ALTER SCHEMA audit OWNER TO flowdeck_owner;

--
-- Name: cfg; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA cfg;


ALTER SCHEMA cfg OWNER TO flowdeck_owner;

--
-- Name: cust; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA cust;


ALTER SCHEMA cust OWNER TO flowdeck_owner;

--
-- Name: event; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA event;


ALTER SCHEMA event OWNER TO flowdeck_owner;

--
-- Name: intf; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA intf;


ALTER SCHEMA intf OWNER TO flowdeck_owner;

--
-- Name: inv; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA inv;


ALTER SCHEMA inv OWNER TO flowdeck_owner;

--
-- Name: lab; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA lab;


ALTER SCHEMA lab OWNER TO flowdeck_owner;

--
-- Name: ord; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA ord;


ALTER SCHEMA ord OWNER TO flowdeck_owner;

--
-- Name: pick; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA pick;


ALTER SCHEMA pick OWNER TO flowdeck_owner;

--
-- Name: public; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

-- *not* creating schema, since initdb creates it


ALTER SCHEMA public OWNER TO flowdeck_owner;

--
-- Name: recv; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA recv;


ALTER SCHEMA recv OWNER TO flowdeck_owner;

--
-- Name: rpt; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA rpt;


ALTER SCHEMA rpt OWNER TO flowdeck_owner;

--
-- Name: rt; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA rt;


ALTER SCHEMA rt OWNER TO flowdeck_owner;

--
-- Name: ship; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA ship;


ALTER SCHEMA ship OWNER TO flowdeck_owner;

--
-- Name: btree_gist; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS btree_gist WITH SCHEMA public;


--
-- Name: EXTENSION btree_gist; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION btree_gist IS 'support for indexing common datatypes in GiST';


--
-- Name: hstore; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS hstore WITH SCHEMA public;


--
-- Name: EXTENSION hstore; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION hstore IS 'data type for storing sets of (key, value) pairs';


--
-- Name: pg_stat_statements; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS pg_stat_statements WITH SCHEMA public;


--
-- Name: EXTENSION pg_stat_statements; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION pg_stat_statements IS 'track execution statistics of all SQL statements executed';


--
-- Name: pg_trgm; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS pg_trgm WITH SCHEMA public;


--
-- Name: EXTENSION pg_trgm; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION pg_trgm IS 'text similarity measurement and index searching based on trigrams';


--
-- Name: pgcrypto; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS pgcrypto WITH SCHEMA public;


--
-- Name: EXTENSION pgcrypto; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION pgcrypto IS 'cryptographic functions';


--
-- Name: plpythonu; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS plpythonu WITH SCHEMA pg_catalog;


--
-- Name: EXTENSION plpythonu; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION plpythonu IS 'PL/PythonU untrusted procedural language';


--
-- Name: f_log_change(); Type: FUNCTION; Schema: audit; Owner: flowdeck_owner
--

CREATE FUNCTION audit.f_log_change() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  INSERT INTO audit.change_log(table_name,row_key,action,old_row,new_row,changed_by)
  VALUES (TG_TABLE_SCHEMA||'.'||TG_TABLE_NAME, TG_ARGV[0], left(TG_OP,1),
          CASE WHEN TG_OP<>'INSERT' THEN to_jsonb(OLD) END,
          CASE WHEN TG_OP<>'DELETE' THEN to_jsonb(NEW) END, current_user);
  RETURN NULL;
END $$;


ALTER FUNCTION audit.f_log_change() OWNER TO flowdeck_owner;

--
-- Name: uw_slot_score(numeric, numeric, text); Type: FUNCTION; Schema: cust; Owner: flowdeck_owner
--

CREATE FUNCTION cust.uw_slot_score(velocity numeric, cube numeric, level text) RETURNS numeric
    LANGUAGE plpythonu
    AS $$
# UGS slotting score - K. Sandoval 2018-03
w = {'A': 1.0, 'B': 0.82, 'C': 0.55}
if velocity is None or cube is None:
    return None
base = float(velocity) / max(float(cube), 0.01)
if not w.has_key(level):
    plpy.notice("no weight for level " + str(level))
return round(base * w.get(level, 0.4), 3)
$$;


ALTER FUNCTION cust.uw_slot_score(velocity numeric, cube numeric, level text) OWNER TO flowdeck_owner;

--
-- Name: f_ack(bigint, integer, text); Type: FUNCTION; Schema: intf; Owner: flowdeck_owner
--

CREATE FUNCTION intf.f_ack(p_message bigint, p_seq integer, p_code text) RETURNS void
    LANGUAGE sql
    AS $$
  UPDATE intf.host_ack SET ack_code = p_code, status = 'A', updated_at = now()
   WHERE message_id = p_message AND ack_seq = p_seq AND status <> 'X';
$$;


ALTER FUNCTION intf.f_ack(p_message bigint, p_seq integer, p_code text) OWNER TO flowdeck_owner;

--
-- Name: f_claim_next(integer, text); Type: FUNCTION; Schema: pick; Owner: flowdeck_owner
--

CREATE FUNCTION pick.f_claim_next(p_zone integer, p_who text) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE v_wave integer; v_seq integer;
BEGIN
  SELECT wave_id, seq_no INTO v_wave, v_seq FROM pick.wave_release_queue
   WHERE zone_id = p_zone AND state = 'READY' ORDER BY wave_id, seq_no LIMIT 1 FOR UPDATE SKIP LOCKED;
  IF NOT FOUND THEN RETURN NULL; END IF;
  UPDATE pick.wave_release_queue SET state='CLAIMED', claimed_by=p_who, claimed_at=now()
   WHERE wave_id = v_wave AND seq_no = v_seq;
  RETURN v_wave;
END $$;


ALTER FUNCTION pick.f_claim_next(p_zone integer, p_who text) OWNER TO flowdeck_owner;

SET default_tablespace = '';

--
-- Name: change_log; Type: TABLE; Schema: audit; Owner: flowdeck_owner
--

CREATE TABLE audit.change_log (
    change_id bigint NOT NULL,
    table_name character varying(40),
    row_key character varying(40),
    action character varying(2),
    old_row jsonb,
    new_row jsonb,
    changed_by character varying(40),
    changed_at timestamp with time zone DEFAULT now()
);


ALTER TABLE audit.change_log OWNER TO flowdeck_owner;

--
-- Name: change_log_change_id_seq; Type: SEQUENCE; Schema: audit; Owner: flowdeck_owner
--

CREATE SEQUENCE audit.change_log_change_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE audit.change_log_change_id_seq OWNER TO flowdeck_owner;

--
-- Name: change_log_change_id_seq; Type: SEQUENCE OWNED BY; Schema: audit; Owner: flowdeck_owner
--

ALTER SEQUENCE audit.change_log_change_id_seq OWNED BY audit.change_log.change_id;


--
-- Name: login_history; Type: TABLE; Schema: audit; Owner: flowdeck_owner
--

CREATE TABLE audit.login_history (
    login_id bigint NOT NULL,
    user_name character varying(40),
    logged_in_at timestamp with time zone DEFAULT now(),
    source_ip inet,
    success boolean
);


ALTER TABLE audit.login_history OWNER TO flowdeck_owner;

--
-- Name: login_history_login_id_seq; Type: SEQUENCE; Schema: audit; Owner: flowdeck_owner
--

CREATE SEQUENCE audit.login_history_login_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE audit.login_history_login_id_seq OWNER TO flowdeck_owner;

--
-- Name: login_history_login_id_seq; Type: SEQUENCE OWNED BY; Schema: audit; Owner: flowdeck_owner
--

ALTER SEQUENCE audit.login_history_login_id_seq OWNED BY audit.login_history.login_id;


--
-- Name: device; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.device (
    device_id integer NOT NULL,
    device_code character varying(24),
    device_type character varying(16),
    zone_id integer,
    ip_addr inet,
    last_seen timestamp without time zone
);


ALTER TABLE cfg.device OWNER TO flowdeck_owner;

--
-- Name: device_device_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.device_device_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.device_device_id_seq OWNER TO flowdeck_owner;

--
-- Name: device_device_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.device_device_id_seq OWNED BY cfg.device.device_id;


--
-- Name: label_template; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.label_template (
    template_id integer NOT NULL,
    template_code character varying(30),
    version_no integer,
    zpl_body text,
    active boolean
);


ALTER TABLE cfg.label_template OWNER TO flowdeck_owner;

--
-- Name: label_template_template_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.label_template_template_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.label_template_template_id_seq OWNER TO flowdeck_owner;

--
-- Name: label_template_template_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.label_template_template_id_seq OWNED BY cfg.label_template.template_id;


--
-- Name: location; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.location (
    loc_id integer NOT NULL,
    zone_id integer,
    loc_code character varying(14),
    aisle character varying(4),
    bay character varying(4),
    level character varying(4),
    slot character varying(4),
    loc_type character varying(12),
    pick_path_seq integer,
    max_cube numeric(12,3),
    max_weight numeric(12,3),
    active boolean
);


ALTER TABLE cfg.location OWNER TO flowdeck_owner;

--
-- Name: location_loc_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.location_loc_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.location_loc_id_seq OWNER TO flowdeck_owner;

--
-- Name: location_loc_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.location_loc_id_seq OWNED BY cfg.location.loc_id;


--
-- Name: operator; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.operator (
    operator_id integer NOT NULL,
    badge_no character varying(12),
    full_name character varying(80),
    shift_code character varying(6),
    active boolean,
    pin_hash character varying(64)
);


ALTER TABLE cfg.operator OWNER TO flowdeck_owner;

--
-- Name: operator_operator_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.operator_operator_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.operator_operator_id_seq OWNER TO flowdeck_owner;

--
-- Name: operator_operator_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.operator_operator_id_seq OWNED BY cfg.operator.operator_id;


--
-- Name: parameter; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.parameter (
    param_key character varying(80) NOT NULL,
    param_value text,
    updated_by character varying(40),
    updated_at timestamp without time zone DEFAULT now()
);


ALTER TABLE cfg.parameter OWNER TO flowdeck_owner;

--
-- Name: printer; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.printer (
    printer_id integer NOT NULL,
    printer_code character varying(20),
    ip_addr inet,
    model character varying(40),
    zone_id integer
);


ALTER TABLE cfg.printer OWNER TO flowdeck_owner;

--
-- Name: printer_map_legacy; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.printer_map_legacy (
    old_code character varying(20) NOT NULL,
    new_code character varying(20) NOT NULL,
    moved_on date
);


ALTER TABLE cfg.printer_map_legacy OWNER TO flowdeck_owner;

--
-- Name: printer_printer_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.printer_printer_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.printer_printer_id_seq OWNER TO flowdeck_owner;

--
-- Name: printer_printer_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.printer_printer_id_seq OWNED BY cfg.printer.printer_id;


--
-- Name: reason_code; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.reason_code (
    reason_code character varying(12) NOT NULL,
    reason_group character varying(20),
    description character varying(80)
);


ALTER TABLE cfg.reason_code OWNER TO flowdeck_owner;

--
-- Name: site; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.site (
    site_id integer NOT NULL,
    site_code character varying(10),
    site_name character varying(60),
    timezone character varying(40),
    active boolean
);


ALTER TABLE cfg.site OWNER TO flowdeck_owner;

--
-- Name: site_site_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.site_site_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.site_site_id_seq OWNER TO flowdeck_owner;

--
-- Name: site_site_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.site_site_id_seq OWNED BY cfg.site.site_id;


--
-- Name: sorter; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.sorter (
    sorter_id integer NOT NULL,
    sorter_code character varying(12),
    lane_count integer,
    speed_fpm integer
);


ALTER TABLE cfg.sorter OWNER TO flowdeck_owner;

--
-- Name: sorter_lane; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.sorter_lane (
    lane_id integer NOT NULL,
    sorter_id integer,
    lane_no integer,
    door_no character varying(8),
    route_code character varying(12)
);


ALTER TABLE cfg.sorter_lane OWNER TO flowdeck_owner;

--
-- Name: sorter_lane_lane_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.sorter_lane_lane_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.sorter_lane_lane_id_seq OWNER TO flowdeck_owner;

--
-- Name: sorter_lane_lane_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.sorter_lane_lane_id_seq OWNED BY cfg.sorter_lane.lane_id;


--
-- Name: sorter_sorter_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.sorter_sorter_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.sorter_sorter_id_seq OWNER TO flowdeck_owner;

--
-- Name: sorter_sorter_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.sorter_sorter_id_seq OWNED BY cfg.sorter.sorter_id;


--
-- Name: user_account; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.user_account (
    user_id integer NOT NULL,
    user_name character varying(40),
    email character varying(120),
    last_login timestamp with time zone,
    locked boolean
);


ALTER TABLE cfg.user_account OWNER TO flowdeck_owner;

--
-- Name: user_role; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.user_role (
    user_id integer NOT NULL,
    role_code character varying(30) NOT NULL,
    granted_at timestamp with time zone
);


ALTER TABLE cfg.user_role OWNER TO flowdeck_owner;

--
-- Name: wave_template; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.wave_template (
    wave_template_id integer NOT NULL,
    template_name character varying(60),
    cutoff_time character varying(8),
    rule_json jsonb
);


ALTER TABLE cfg.wave_template OWNER TO flowdeck_owner;

--
-- Name: wave_template_wave_template_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.wave_template_wave_template_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.wave_template_wave_template_id_seq OWNER TO flowdeck_owner;

--
-- Name: wave_template_wave_template_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.wave_template_wave_template_id_seq OWNED BY cfg.wave_template.wave_template_id;


--
-- Name: zone; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.zone (
    zone_id integer NOT NULL,
    site_id integer,
    zone_code character varying(12),
    zone_name character varying(60),
    zone_type character varying(16)
);


ALTER TABLE cfg.zone OWNER TO flowdeck_owner;

--
-- Name: zone_zone_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.zone_zone_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.zone_zone_id_seq OWNER TO flowdeck_owner;

--
-- Name: zone_zone_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.zone_zone_id_seq OWNED BY cfg.zone.zone_id;


--
-- Name: uw_claim; Type: TABLE; Schema: cust; Owner: flowdeck_owner
--

CREATE TABLE cust.uw_claim (
    claim_id bigint NOT NULL,
    claim_no character varying(20),
    trailer_id integer,
    photo_id bigint,
    opened_on date,
    amount numeric(12,3),
    status character varying(10)
);


ALTER TABLE cust.uw_claim OWNER TO flowdeck_owner;

--
-- Name: uw_claim_claim_id_seq; Type: SEQUENCE; Schema: cust; Owner: flowdeck_owner
--

CREATE SEQUENCE cust.uw_claim_claim_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cust.uw_claim_claim_id_seq OWNER TO flowdeck_owner;

--
-- Name: uw_claim_claim_id_seq; Type: SEQUENCE OWNED BY; Schema: cust; Owner: flowdeck_owner
--

ALTER SEQUENCE cust.uw_claim_claim_id_seq OWNED BY cust.uw_claim.claim_id;


--
-- Name: uw_slot_result; Type: TABLE; Schema: cust; Owner: flowdeck_owner
--

CREATE TABLE cust.uw_slot_result (
    result_id bigint NOT NULL,
    run_date date,
    item_id integer,
    loc_code character varying(14),
    score numeric(12,3),
    rank_no integer
);


ALTER TABLE cust.uw_slot_result OWNER TO flowdeck_owner;

--
-- Name: uw_slot_result_result_id_seq; Type: SEQUENCE; Schema: cust; Owner: flowdeck_owner
--

CREATE SEQUENCE cust.uw_slot_result_result_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cust.uw_slot_result_result_id_seq OWNER TO flowdeck_owner;

--
-- Name: uw_slot_result_result_id_seq; Type: SEQUENCE OWNED BY; Schema: cust; Owner: flowdeck_owner
--

ALTER SEQUENCE cust.uw_slot_result_result_id_seq OWNED BY cust.uw_slot_result.result_id;


--
-- Name: uw_store_calendar; Type: TABLE; Schema: cust; Owner: flowdeck_owner
--

CREATE TABLE cust.uw_store_calendar (
    customer_id integer NOT NULL,
    cal_date date NOT NULL,
    delivery_flag boolean,
    note character varying(80)
);


ALTER TABLE cust.uw_store_calendar OWNER TO flowdeck_owner;

--
-- Name: alert; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.alert (
    alert_id bigint NOT NULL,

… (the rest is in the original file)
```

## wal\_generated\_hourly\_2026-11-02\_to\_11-15.csv

[Open the file](inputs/wal_generated_hourly_2026-11-02_to_11-15.csv) · CSV table, 14 KB

| hour\_start\_local | weekday | wal\_bytes | wal\_gb | checkpoints\_timed | checkpoints\_req |
|---|---|---|---|---|---|
| 2026-11-02 00:00 | Mon | 9618194432 | 8.96 | 3 | 1 |
| 2026-11-02 01:00 | Mon | 9984901120 | 9.3 | 4 | 0 |
| 2026-11-02 02:00 | Mon | 10338213888 | 9.63 | 4 | 0 |
| 2026-11-02 03:00 | Mon | 10451959808 | 9.73 | 4 | 1 |
| 2026-11-02 04:00 | Mon | 6795534336 | 6.33 | 4 | 0 |
| 2026-11-02 05:00 | Mon | 5238824960 | 4.88 | 4 | 0 |
| 2026-11-02 06:00 | Mon | 5641641984 | 5.25 | 4 | 0 |
| 2026-11-02 07:00 | Mon | 6462029824 | 6.02 | 3 | 0 |
| 2026-11-02 08:00 | Mon | 6332891136 | 5.9 | 3 | 0 |
| 2026-11-02 09:00 | Mon | 7363248128 | 6.86 | 3 | 0 |
| 2026-11-02 10:00 | Mon | 6872711168 | 6.4 | 4 | 0 |
| 2026-11-02 11:00 | Mon | 6963781632 | 6.49 | 3 | 0 |
| 2026-11-02 12:00 | Mon | 5502468096 | 5.12 | 4 | 0 |
| 2026-11-02 13:00 | Mon | 6856392704 | 6.39 | 3 | 0 |
| 2026-11-02 14:00 | Mon | 6264971264 | 5.83 | 4 | 0 |
| 2026-11-02 15:00 | Mon | 6805823488 | 6.34 | 4 | 0 |
| 2026-11-02 16:00 | Mon | 6128386048 | 5.71 | 4 | 0 |
| 2026-11-02 17:00 | Mon | 6034694144 | 5.62 | 4 | 0 |
| 2026-11-02 18:00 | Mon | 5163491328 | 4.81 | 4 | 0 |
| 2026-11-02 19:00 | Mon | 5611888640 | 5.23 | 4 | 0 |
| 2026-11-02 20:00 | Mon | 5963726848 | 5.55 | 4 | 0 |
| 2026-11-02 21:00 | Mon | 7780507648 | 7.25 | 4 | 0 |
| 2026-11-02 22:00 | Mon | 8426389504 | 7.85 | 3 | 0 |
| 2026-11-02 23:00 | Mon | 8743804928 | 8.14 | 4 | 1 |
| 2026-11-03 00:00 | Tue | 9025961984 | 8.41 | 4 | 0 |
| 2026-11-03 01:00 | Tue | 9530400768 | 8.88 | 4 | 1 |
| 2026-11-03 02:00 | Tue | 10259423232 | 9.55 | 4 | 0 |
| 2026-11-03 03:00 | Tue | 9985294336 | 9.3 | 4 | 0 |
| 2026-11-03 04:00 | Tue | 7219486720 | 6.72 | 3 | 0 |
| 2026-11-03 05:00 | Tue | 5454774272 | 5.08 | 3 | 0 |
| 2026-11-03 06:00 | Tue | 5157625856 | 4.8 | 4 | 0 |
| 2026-11-03 07:00 | Tue | 6722191360 | 6.26 | 3 | 0 |
| 2026-11-03 08:00 | Tue | 7351566336 | 6.85 | 4 | 0 |
| 2026-11-03 09:00 | Tue | 7504461824 | 6.99 | 4 | 0 |
| 2026-11-03 10:00 | Tue | 7172685824 | 6.68 | 4 | 0 |
| 2026-11-03 11:00 | Tue | 6962159616 | 6.48 | 4 | 0 |
| 2026-11-03 12:00 | Tue | 5574524928 | 5.19 | 3 | 0 |
| 2026-11-03 13:00 | Tue | 6290874368 | 5.86 | 4 | 0 |
| 2026-11-03 14:00 | Tue | 6153109504 | 5.73 | 4 | 0 |
| 2026-11-03 15:00 | Tue | 6768967680 | 6.3 | 3 | 0 |
| 2026-11-03 16:00 | Tue | 6162161664 | 5.74 | 4 | 0 |
| 2026-11-03 17:00 | Tue | 5287723008 | 4.92 | 3 | 0 |
| 2026-11-03 18:00 | Tue | 5421629440 | 5.05 | 4 | 0 |
| 2026-11-03 19:00 | Tue | 6087131136 | 5.67 | 4 | 0 |
| 2026-11-03 20:00 | Tue | 6502809600 | 6.06 | 4 | 0 |
| 2026-11-03 21:00 | Tue | 6904020992 | 6.43 | 4 | 0 |
| 2026-11-03 22:00 | Tue | 9033752576 | 8.41 | 3 | 0 |
| 2026-11-03 23:00 | Tue | 8496832512 | 7.91 | 4 | 0 |
| 2026-11-04 00:00 | Wed | 10146488320 | 9.45 | 4 | 0 |
| 2026-11-04 01:00 | Wed | 11187429376 | 10.42 | 4 | 2 |
| 2026-11-04 02:00 | Wed | 11334868992 | 10.56 | 4 | 0 |
| 2026-11-04 03:00 | Wed | 10671226880 | 9.94 | 4 | 0 |
| 2026-11-04 04:00 | Wed | 7342137344 | 6.84 | 4 | 0 |
| 2026-11-04 05:00 | Wed | 4995366912 | 4.65 | 4 | 0 |
| 2026-11-04 06:00 | Wed | 5555601408 | 5.17 | 4 | 0 |
| 2026-11-04 07:00 | Wed | 6606635008 | 6.15 | 4 | 0 |
| 2026-11-04 08:00 | Wed | 7091511296 | 6.6 | 4 | 0 |
| 2026-11-04 09:00 | Wed | 7044276224 | 6.56 | 4 | 0 |
| 2026-11-04 10:00 | Wed | 7425163264 | 6.92 | 4 | 0 |

… (277 more rows in the original file)
