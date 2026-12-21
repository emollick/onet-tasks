# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BISTPG01\_server\_sheet.docx

[Open the file](inputs/BISTPG01_server_sheet.docx) · Word document, 38 KB

#### BISTPG01 server sheet

Duane Wood, updated Thu 9 July 2026. New production database server, rack 2, Shreveport yard office.

| **Item**       | **What's there**                                                                                                                                                                                                                |
|----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Box**        | Dell PowerEdge R660xs, 1 x Xeon Gold 5416S (16 cores), 64 GB RAM, dual power supplies on the UPS                                                                                                                                |
| **OS**         | Rocky Linux 9.6. Clock on NTP, OS time zone UTC                                                                                                                                                                                 |
| **Disks**      | 2 x 480 GB SSD mirrored: OS, plus /pgwal. 2 x 960 GB SSD mirrored: /pgdata. Both bays are full and that was the last of this year's hardware money. No more until the 2030 refresh.                                             |
| **PostgreSQL** | 16, current minor release, from the PGDG packages, contrib package included. Nothing else: no outside extensions, and the box has no route to the internet.                                                                     |
| **Cluster**    | initdb already run. Data directory /pgdata/16/data, WAL directory linked to /pgwal. Port 5432. postgresql.conf is stock and ends with include_dir = 'conf.d', so drop your file in /pgdata/16/data/conf.d                       |
| **Roles**      | Melissa and I have already made the logins and passwords on it: bist_owner, ticket_app, dispatch_app, gateway_ingest, rpt_office, monitor (member of pg_monitor). I'll set who can read and write what after your tables exist. |
| **Database**   | None yet. Calling it swdprod                                                                                                                                                                                                    |

As it sits today:

> \$ df -h /pgdata /pgwal  
> Filesystem Size Used Avail Use% Mounted on  
> /dev/mapper/vg1-data 893G 6.4G 887G 1% /pgdata  
> /dev/mapper/vg0-wal 32G 289M 32G 1% /pgwal  
>   
> postgres=# \l  
> Name \| Owner \| Encoding \| Locale Provider \| Collate \| Ctype  
> -----------+----------+-----------+-----------------+---------+-------  
> postgres \| postgres \| SQL_ASCII \| libc \| C \| C  
> template0 \| postgres \| SQL_ASCII \| libc \| C \| C  
> template1 \| postgres \| SQL_ASCII \| libc \| C \| C  
>   
> \$ locale -a \| egrep 'C\|en_US'  
> C  
> C.utf8  
> en_US.utf8  
> POSIX

##### Backups and the NAS

The NAS is a Synology with about 6 TB free, mounted at /mnt/nas. A base backup goes to it every Saturday night at 22:00; that job is mine and already written. WAL goes to it with my script, which returns 0 only when the file is safely over there:

> archive_command = '/usr/local/bin/push_wal.sh %p %f'

The NAS takes its own updates every Sunday at 2:00 in the morning and reboots. It has always been back inside 45 minutes. I'm not allowed to turn that off; the insurance people want it patched. Folder /mnt/nas/photo_archive is empty and can be used for whatever you like.

##### Scheduling and messages

Cron on BISTPG01 as user postgres. There is also a small utility box, BISTADM01, with cron, psql 16 and a .pgpass for the monitor role. On both boxes:

> /usr/local/bin/textout "message" text to Agnieszka and me, 140 characters  
> /usr/local/bin/mailout "subject" email to both of us, body on stdin

I'm on site Monday to Friday, 7 to 4. Nights and weekends I can get to a laptop, but at the lake it can take me a day. On holiday weekends count on nobody touching the server from Friday at 4 until Tuesday at 7.

##### About the old pilot box (BISTPILOT)

PostgreSQL 13 on a 4 core VM with 16 GB. It restarts every Monday at 6:00 from cron, because by the end of most weeks the dispatch board takes three or four seconds to come up and a restart puts it right. I took it for autovacuum falling behind. Since May I have had autovacuum_max_workers at 6, naptime at 15 seconds and the cost delay at 0, and a REINDEX of dispatch_queue on Wednesday nights. Can't say any of it has helped much. If you want to go further that way on the new box, go ahead.

## exhibit\_C\_measurement\_records.pdf

[Open the file](inputs/exhibit_C_measurement_records.pdf) · PDF, 3 KB

```
Master Water Disposal Agreement MWDA-2026-114   Exhibit C
C-1
EXHIBIT C
MEASUREMENT AND LOAD RECORDS
to Master Water Disposal Agreement MWDA-2026-114, effective September 1, 2026, between Harmon
Ridge Energy, L.P. (“Producer”) and Bistineau Water Disposal, LLC (“Contractor”)
C-1. Regulated Points.
“Regulated Point” means, for each disposal well operated by Contractor at which Producer’s water may be
delivered, and for each injection string in that well: (a) injection tubing pressure; (b) tubing-casing annulus
pressure; (c) injection rate; and (d) cumulative injected volume. Schedule 1 lists all of Contractor’s present
and planned disposal wells. Pump, tank, power and equipment condition measurements are not Regulated
Points.
C-2. Interval.
Contractor shall measure and record each Regulated Point at intervals of not more than five (5) seconds,
with the date and time of the measurement. Averages and other summaries may be kept in addition to the
readings but do not satisfy this section.
C-3. Retention of readings.
Contractor shall keep every reading of a Regulated Point for thirty-six (36) months after the end of the
calendar month in which it was taken. During that time the readings shall be held on line, meaning that
Contractor’s personnel can query them on the same business day in Contractor’s working system without
restoring a backup or an archive.
C-4. Completeness.
In each calendar month, Central Time, Contractor shall hold readings for at least 99.9 percent of the
scheduled intervals of each Regulated Point. A reading delivered late by field equipment counts if it is
recorded within ten (10) days. For each Regulated Point below 99.9 percent in a month, Producer may
deduct $150 from that month’s invoice.
C-5. Load tickets and photographs.
Contractor shall keep each load ticket and the photographs taken with it for thirty-six (36) months after the
load. Tickets and photographs need not be held on line. Contractor shall produce any ticket or photograph
within two (2) business days of a request. Photographs may be held in any medium from which a legible
copy can be made.
C-6. Audit.
On ten days’ notice and not more than twice a year, Producer may inspect the records described in this
Exhibit and may take copies in electronic form.
C-7. Disputed volumes.
A dispute over the volume of a load shall be raised within one hundred eighty (180) days after the load.
Producer: ____________________
Contractor: ____________________
Harmon Ridge Energy, L.P.
Bistineau Water Disposal, LLC
Initials: JRH   6/18/26
Initials: AA   6/22/26
```

## gateway\_notes.docx

[Open the file](inputs/gateway_notes.docx) · Word document, 37 KB

#### SiteLink gateways: how they talk to the database

Robert Thomas, field automation. Written for whoever builds the new database. 8 July 2026

One SiteLink 400 at every disposal site. It polls the RTU and sends each reading straight to the database. The maker went out of business in 2024, so what is in the firmware (4.2.7) is what we have. The only things I can set are the server address, login, the list of tag ids and how often each tag is read.

##### What it sends

This statement is compiled in. One reading, one statement, one commit. It doesn't batch. Each gateway opens one connection and keeps it open.

> INSERT INTO telemetry_reading  
> (tag_id, reading_ts, quality, value, gateway_seq, is_backfill)  
> VALUES (\$1, \$2, \$3, \$4, \$5, \$6)  
> ON CONFLICT (tag_id, reading_ts) DO NOTHING

Off the wire from Grand Cane this afternoon (parameters go as text):

> \$1 = 1016  
> \$2 = 2026-07-08T14:05:10-05:00  
> \$3 = 192  
> \$4 = 1184220.5  
> \$5 = 48211907  
> \$6 = f

Quality 192 is good, anything under 64 is bad. Times are our local time, on the even scan second. After a dropped connection it sends the last ten minutes or so again with \$6 = t, which is why it needs the DO NOTHING.

##### When something goes wrong

If the database gives any error at all, or can't be reached, the gateway holds that reading, tries it again every two seconds, and queues everything else behind it in order. It will not skip one. The queue holds about nine days at our scan rates; after that the oldest readings are overwritten. So an hour or a night of downtime costs us nothing, it all catches up by itself.

When somebody pulls the battery or a board dies, the RTU clock comes back as 6 January 1980 (one old board comes back as 1 January 2000) until it gets the time from the network, usually in a few minutes. Readings taken in between go out with that date on them. It happens two or three times a month across the twelve pilot sites and I can't stop it.

High and low pressure callouts come from the PLC dialer at the site. They don't depend on the gateway or the database.

##### Tags

tag_register.csv is the full list: the 46 sites going live on September 1, and the ten more that come on by the end of January with their ids already set aside (status planned). Four retired tags are in there for the record; nothing sends to those ids any more. Tag ids are keyed into the gateways by hand so please don't renumber. I add a tag or two most months when something gets changed out at a site, and I can send you the new line when I do.

What I use the readings for: pump, tank and battery tags I look back a few weeks, and 90 days is plenty. What has to be kept for the pressure and volume side is in Olga's contract exhibit.

## james\_app\_notes.eml

[Open the file](inputs/james_app_notes.eml) · email, 3 KB

```
From: James Davis <james.davis@sligoroadsoftware.com>
To: Database Administration <dba@sligoroadsoftware.com>
Cc: Melissa Bergstrom <melissa.bergstrom@sligoroadsoftware.com>
Date: Mon, 13 Jul 2026 10:22:41 -0500
Subject: Bistineau production database: what the app needs

Hi,

Agnieszka has asked for the Bistineau production database and I told her it was yours. Here is what the application side needs. It is the same code as the pilot.

Names. Keep the table and column names as they are in pilot_schema.sql. Types, keys, indexes and how things are laid out on disk are up to you, so long as you tell me what changed. Every INSERT we have names its columns. Anything sent from our own screens and services I can change, if I have the exact SQL from you by August 14, when I freeze the release. The gateway statement isn't ours and I can't touch it.

Times. The apps and the driver phones all send timestamps with the offset on them, same style as the gateways. Screens show whatever the session time zone gives them, and people there expect Central.

Connections, when all the sites are on:
  ticket-web       2 nodes, pool of 30 each
  driver-api       2 nodes, pool of 25 each (the phones)
  dispatch-worker  6, kept open, and it uses LISTEN/NOTIFY so it needs its own session
  gateways         1 per site, kept open
  office reports   Excel through the PostgreSQL ODBC driver and a SQL editor or two, login rpt_office, say 8
The pools do fill up at shift change (5:30 to 6:30, morning and evening).

Screens that matter:
  - Dispatch board. Refreshes every five seconds on five screens. dispatch_queue only ever has a couple of hundred live rows, one for each truck on a pad or waiting. The worker touches each row every few seconds with a heartbeat and deletes it when the truck leaves.
  - Ticket search. Runs as the dispatcher types, from the front of the ticket number (BWD-26-0...).
  - Trend chart. One tag, a time range, usually a day, up to a month.
  - Alarm detail. Opens from alarm_event and goes and gets the reading by reading_id. raised_at is a copy of that reading's reading_ts.
  - Ticket photos. By ticket_id. If there are no photo rows the screen says "photo archived, call the office", so it copes with them not being there.
  - Completeness count. Olga's nightly count of readings by tag for the day before. It runs at 00:15.

We are starting empty. Customers, haulers and drivers I will load myself from the app. Sites and tags need to be there first, from Robert's register.

The old monitoring script is in the pack as well. It was something I put together in an afternoon for the pilot and nobody has loved it since.

James

James Davis
Sligo Road Software, LLC
Bossier City, LA
```

## old\_monitor.sql

[Open the file](inputs/old_monitor.sql) · SQL code, 1 KB

```
-- pilot_monitor.sql   J. Davis  Sept 2025
-- runs from cron every 5 minutes on BISTPILOT, one row per rule.
-- the shell wrapper sends a text when a rule goes from ok to BAD, and nothing again until it has been ok in between.
-- everything goes to textout. numbers are from a blog post, adjust if noisy

\pset format unaligned
\pset tuples_only on

-- 1 cache hit ratio (wrapper takes the difference from the last run)
SELECT 'cache_hit', CASE WHEN round(100.0*sum(heap_blks_hit)/nullif(sum(heap_blks_hit+heap_blks_read),0),1) < 95 THEN 'BAD' ELSE 'ok' END
FROM pg_statio_user_tables;

-- 2 connections
SELECT 'connections', CASE WHEN count(*) > 38 THEN 'BAD' ELSE 'ok' END FROM pg_stat_activity WHERE backend_type = 'client backend';

-- 3 longest transaction, minutes
SELECT 'long_xact', CASE WHEN max(extract(epoch FROM now()-xact_start))/60 > 30 THEN 'BAD' ELSE 'ok' END FROM pg_stat_activity WHERE backend_type = 'client backend';

-- 4 dead rows on the dispatch table
SELECT 'dispatch_dead', CASE WHEN n_dead_tup > 50000 THEN 'BAD' ELSE 'ok' END FROM pg_stat_user_tables WHERE relname = 'dispatch_queue';

-- 5 cpu over 60 is done in the wrapper from /proc/stat
```

## pilot\_metrics\_june2026.csv

[Open the file](inputs/pilot_metrics_june2026.csv) · CSV table, 734 KB

| sample\_time | rows\_5min | sites\_silent | newest\_reading\_age\_s | connections | active | idle\_in\_txn | longest\_xact\_min | oldest\_xmin\_age | dispatch\_dead\_tup | cache\_hit\_pct | cpu\_pct | pgdata\_used\_gb | pgwal\_used\_mb | wal\_ready\_files | archive\_fail\_count |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-01 00:00 | 7318 | 0 | 3 | 24 | 6 | 0 | 0.1 | 226 | 313 | 98.7 | 11.4 | 117.8 | 2064 | 0 | 3 |
| 2026-06-01 00:05 | 7320 | 0 | 4 | 24 | 2 | 0 | 0.4 | 849 | 934 | 98.7 | 9.4 | 117.8 | 2032 | 0 | 3 |
| 2026-06-01 00:10 | 7319 | 0 | 1 | 26 | 3 | 0 | 0.1 | 206 | 879 | 98.7 | 15.5 | 117.8 | 2128 | 0 | 3 |
| 2026-06-01 00:15 | 7319 | 0 | 2 | 25 | 1 | 0 | 0.1 | 144 | 411 | 94.2 | 46.1 | 117.81 | 2096 | 0 | 3 |
| 2026-06-01 00:20 | 7320 | 0 | 3 | 31 | 2 | 0 | 0.4 | 631 | 352 | 90.0 | 30.1 | 117.81 | 2096 | 0 | 3 |
| 2026-06-01 00:25 | 7318 | 0 | 5 | 24 | 2 | 0 | 0.3 | 514 | 748 | 90.0 | 43.1 | 117.81 | 2112 | 0 | 3 |
| 2026-06-01 00:30 | 7318 | 0 | 3 | 31 | 1 | 0 | 0.1 | 181 | 374 | 92.5 | 42.0 | 117.81 | 2064 | 0 | 3 |
| 2026-06-01 00:35 | 7320 | 0 | 2 | 26 | 1 | 0 | 0.0 | 507 | 503 | 94.0 | 47.8 | 117.81 | 2048 | 0 | 3 |
| 2026-06-01 00:40 | 7319 | 0 | 2 | 25 | 1 | 0 | 0.0 | 481 | 445 | 93.6 | 41.4 | 117.81 | 2048 | 0 | 3 |
| 2026-06-01 00:45 | 7318 | 0 | 1 | 27 | 1 | 0 | 0.3 | 585 | 622 | 89.9 | 35.5 | 117.81 | 2112 | 0 | 3 |
| 2026-06-01 00:50 | 7318 | 0 | 3 | 26 | 1 | 0 | 0.3 | 598 | 572 | 94.5 | 31.5 | 117.82 | 2064 | 0 | 3 |
| 2026-06-01 00:55 | 7319 | 0 | 1 | 26 | 2 | 0 | 0.0 | 184 | 280 | 91.1 | 50.2 | 117.82 | 2096 | 0 | 3 |
| 2026-06-01 01:00 | 7319 | 0 | 4 | 25 | 3 | 0 | 0.0 | 164 | 692 | 98.7 | 12.0 | 117.82 | 2096 | 0 | 3 |
| 2026-06-01 01:05 | 7318 | 0 | 1 | 24 | 1 | 0 | 0.3 | 868 | 855 | 98.6 | 11.3 | 117.82 | 2128 | 0 | 3 |
| 2026-06-01 01:10 | 7319 | 0 | 5 | 27 | 1 | 0 | 0.1 | 184 | 287 | 99.0 | 11.2 | 117.82 | 2112 | 0 | 3 |
| 2026-06-01 01:15 | 7318 | 0 | 5 | 26 | 1 | 0 | 0.3 | 369 | 760 | 98.8 | 8.5 | 117.82 | 2048 | 0 | 3 |
| 2026-06-01 01:20 | 7317 | 0 | 2 | 25 | 1 | 0 | 0.2 | 917 | 732 | 98.2 | 13.8 | 117.83 | 2048 | 0 | 3 |
| 2026-06-01 01:25 | 7318 | 0 | 5 | 27 | 1 | 0 | 0.2 | 107 | 418 | 99.0 | 12.2 | 117.83 | 2112 | 0 | 3 |
| 2026-06-01 01:30 | 7319 | 0 | 5 | 27 | 4 | 0 | 0.4 | 261 | 404 | 98.6 | 8.1 | 117.83 | 2064 | 0 | 3 |
| 2026-06-01 01:35 | 7317 | 0 | 3 | 23 | 1 | 0 | 0.0 | 636 | 710 | 98.6 | 14.6 | 117.83 | 2128 | 0 | 3 |
| 2026-06-01 01:40 | 7319 | 0 | 3 | 25 | 3 | 0 | 0.1 | 314 | 895 | 98.7 | 14.4 | 117.83 | 2112 | 0 | 3 |
| 2026-06-01 01:45 | 7317 | 0 | 4 | 27 | 6 | 0 | 0.2 | 832 | 451 | 98.7 | 12.8 | 117.83 | 2080 | 0 | 3 |
| 2026-06-01 01:50 | 7319 | 0 | 3 | 27 | 1 | 0 | 0.1 | 489 | 392 | 98.6 | 12.0 | 117.83 | 2080 | 0 | 3 |
| 2026-06-01 01:55 | 7319 | 0 | 3 | 27 | 1 | 0 | 0.1 | 474 | 781 | 98.4 | 11.8 | 117.84 | 2096 | 0 | 3 |
| 2026-06-01 02:00 | 7319 | 0 | 5 | 28 | 1 | 0 | 0.1 | 232 | 729 | 98.6 | 16.2 | 117.84 | 2080 | 0 | 3 |
| 2026-06-01 02:05 | 7320 | 0 | 1 | 30 | 1 | 0 | 0.0 | 209 | 653 | 98.7 | 9.9 | 117.84 | 2128 | 0 | 3 |
| 2026-06-01 02:10 | 7319 | 0 | 4 | 28 | 2 | 0 | 0.1 | 657 | 940 | 98.6 | 17.1 | 117.84 | 2032 | 0 | 3 |
| 2026-06-01 02:15 | 7319 | 0 | 4 | 25 | 2 | 0 | 0.3 | 733 | 645 | 98.9 | 16.0 | 117.84 | 2096 | 0 | 3 |
| 2026-06-01 02:20 | 7318 | 0 | 2 | 26 | 2 | 0 | 0.1 | 859 | 610 | 98.6 | 12.5 | 117.84 | 2112 | 0 | 3 |
| 2026-06-01 02:25 | 7319 | 0 | 1 | 29 | 1 | 0 | 0.2 | 855 | 901 | 98.7 | 13.7 | 117.84 | 2112 | 0 | 3 |
| 2026-06-01 02:30 | 7318 | 0 | 5 | 25 | 1 | 0 | 0.3 | 389 | 932 | 98.5 | 15.6 | 117.85 | 2096 | 0 | 3 |
| 2026-06-01 02:35 | 7319 | 0 | 1 | 27 | 1 | 0 | 0.0 | 287 | 288 | 98.8 | 10.0 | 117.85 | 2080 | 0 | 3 |
| 2026-06-01 02:40 | 7318 | 0 | 1 | 27 | 2 | 0 | 0.4 | 452 | 469 | 98.3 | 12.4 | 117.85 | 2032 | 0 | 3 |
| 2026-06-01 02:45 | 7320 | 0 | 5 | 27 | 1 | 0 | 0.1 | 272 | 923 | 98.5 | 18.1 | 117.85 | 2128 | 0 | 3 |
| 2026-06-01 02:50 | 7319 | 0 | 5 | 25 | 2 | 0 | 0.2 | 115 | 818 | 98.6 | 12.8 | 117.85 | 2080 | 0 | 3 |
| 2026-06-01 02:55 | 7319 | 0 | 2 | 23 | 4 | 0 | 0.4 | 932 | 885 | 98.7 | 9.3 | 117.85 | 2128 | 0 | 3 |
| 2026-06-01 03:00 | 7319 | 0 | 4 | 28 | 1 | 0 | 0.0 | 565 | 806 | 98.7 | 14.4 | 117.85 | 2128 | 0 | 3 |
| 2026-06-01 03:05 | 7320 | 0 | 1 | 26 | 4 | 0 | 0.2 | 236 | 357 | 98.5 | 15.3 | 117.86 | 2032 | 0 | 3 |
| 2026-06-01 03:10 | 7318 | 0 | 5 | 24 | 1 | 0 | 0.4 | 624 | 397 | 98.8 | 11.4 | 117.86 | 2080 | 0 | 3 |
| 2026-06-01 03:15 | 7318 | 0 | 1 | 27 | 1 | 0 | 0.1 | 675 | 375 | 98.6 | 12.5 | 117.86 | 2112 | 0 | 3 |
| 2026-06-01 03:20 | 7319 | 0 | 4 | 26 | 1 | 0 | 0.2 | 58 | 847 | 98.6 | 14.5 | 117.86 | 2128 | 0 | 3 |
| 2026-06-01 03:25 | 7318 | 0 | 1 | 26 | 1 | 0 | 0.1 | 469 | 357 | 98.5 | 14.2 | 117.86 | 2032 | 0 | 3 |
| 2026-06-01 03:30 | 7318 | 0 | 3 | 28 | 3 | 0 | 0.3 | 47 | 756 | 98.6 | 13.1 | 117.86 | 2064 | 0 | 3 |
| 2026-06-01 03:35 | 7320 | 0 | 1 | 27 | 1 | 0 | 0.2 | 107 | 755 | 98.7 | 19.3 | 117.87 | 2112 | 0 | 3 |
| 2026-06-01 03:40 | 7317 | 0 | 5 | 28 | 1 | 0 | 0.3 | 289 | 566 | 98.5 | 10.5 | 117.87 | 2032 | 0 | 3 |
| 2026-06-01 03:45 | 7317 | 0 | 5 | 29 | 3 | 0 | 0.1 | 826 | 947 | 98.3 | 14.0 | 117.87 | 2064 | 0 | 3 |
| 2026-06-01 03:50 | 7319 | 0 | 2 | 26 | 3 | 0 | 0.0 | 250 | 506 | 98.5 | 13.1 | 117.87 | 2096 | 0 | 3 |
| 2026-06-01 03:55 | 7320 | 0 | 3 | 26 | 2 | 0 | 0.1 | 544 | 324 | 98.8 | 14.6 | 117.87 | 2080 | 0 | 3 |
| 2026-06-01 04:00 | 7317 | 0 | 3 | 26 | 1 | 0 | 0.2 | 88 | 319 | 98.5 | 16.4 | 117.87 | 2112 | 0 | 3 |
| 2026-06-01 04:05 | 7318 | 0 | 1 | 30 | 1 | 0 | 0.3 | 673 | 413 | 98.5 | 16.6 | 117.87 | 2032 | 0 | 3 |
| 2026-06-01 04:10 | 7318 | 0 | 2 | 25 | 1 | 0 | 0.4 | 866 | 681 | 98.6 | 38.5 | 117.88 | 2128 | 0 | 3 |
| 2026-06-01 04:15 | 7319 | 0 | 4 | 25 | 1 | 0 | 0.1 | 504 | 328 | 98.2 | 10.2 | 117.88 | 2080 | 0 | 3 |
| 2026-06-01 04:20 | 7318 | 0 | 3 | 28 | 4 | 0 | 0.4 | 391 | 512 | 98.7 | 14.0 | 117.88 | 2032 | 0 | 3 |
| 2026-06-01 04:25 | 7320 | 0 | 1 | 27 | 2 | 0 | 0.1 | 45 | 323 | 98.6 | 13.7 | 117.88 | 2080 | 0 | 3 |
| 2026-06-01 04:30 | 7317 | 0 | 5 | 27 | 2 | 0 | 0.4 | 541 | 774 | 98.7 | 14.0 | 117.88 | 2064 | 0 | 3 |
| 2026-06-01 04:35 | 7318 | 0 | 1 | 29 | 2 | 0 | 0.3 | 645 | 622 | 98.9 | 17.4 | 117.88 | 2064 | 0 | 3 |
| 2026-06-01 04:40 | 7317 | 0 | 3 | 28 | 1 | 0 | 0.4 | 810 | 435 | 98.1 | 17.6 | 117.89 | 2096 | 0 | 3 |
| 2026-06-01 04:45 | 7318 | 0 | 5 | 29 | 1 | 0 | 0.4 | 654 | 795 | 98.6 | 14.3 | 117.89 | 2064 | 0 | 3 |
| 2026-06-01 04:50 | 7318 | 0 | 4 | 26 | 1 | 0 | 0.0 | 865 | 307 | 98.4 | 11.0 | 117.89 | 2096 | 0 | 3 |

… (8,561 more rows and more columns in the original file)

## pilot\_postgresql.conf

[Open the file](inputs/pilot_postgresql.conf) · CONF file, 1 KB

```
# BISTPILOT  postgresql.conf, lines that differ from stock (grep -v '^#')
# PostgreSQL 13, 4 vCPU, 16 GB

listen_addresses = '*'
max_connections = 100
shared_buffers = 4GB                    # was 1GB, see ticket 2231
effective_cache_size = 12GB
work_mem = 64MB
maintenance_work_mem = 512MB
wal_level = replica
archive_mode = on
archive_command = '/usr/local/bin/push_wal.sh %p %f'
archive_timeout = 30min
max_wal_size = 2GB
wal_keep_size = 1GB
checkpoint_completion_target = 0.9
random_page_cost = 1.1
stats_temp_directory = '/run/pg_stat_tmp'
shared_preload_libraries = 'pg_stat_statements'
pg_stat_statements.track = all
track_io_timing = on

# DW May 2026
autovacuum_max_workers = 6
autovacuum_naptime = 15s
autovacuum_vacuum_cost_delay = 0
vacuum_cleanup_index_scale_factor = 0.02
vacuum_defer_cleanup_age = 0

log_min_duration_statement = 1000
log_autovacuum_min_duration = 0
log_checkpoints = on
log_line_prefix = '%m [%p] %q%u@%d '
timezone = 'America/Chicago'
log_timezone = 'America/Chicago'
```

## pilot\_postgresql\_jul06-10.log

[Open the file](inputs/pilot_postgresql_jul06-10.log) · log, 196 KB

```
# BISTPILOT  /var/lib/pgsql/13/data/log/  Mon 6 Jul - Fri 10 Jul 2026, cut down for mailing (D. Wood)
# repeats thinned out: checkpoints, dispatch_queue vacuums (one runs about every 15 s), and the slow dispatch board statement
2026-07-06 00:04:11.454 CDT [812] LOG:  checkpoint complete: wrote 23193 buffers (4.4%); 0 WAL file(s) added, 0 removed, 4 recycled; write=270.419 s, sync=0.038 s, total=270.479 s; sync files=72, longest=0.023 s, average=0.001 s; distance=54531 kB, estimate=75664 kB
2026-07-06 00:09:30.377 CDT [39901] LOG:  automatic vacuum of table "swdpilot.public.dispatch_queue": index scans: 0
	pages: 0 removed, 22356 remain, 0 skipped due to pins, 0 skipped frozen
	tuples: 0 removed, 1743939 remain, 1743778 are dead but not yet removable, oldest xmin: 642325010
	buffer usage: 44742 hits, 3 misses, 5 dirtied
	avg read rate: 0.183 MB/s, avg write rate: 0.149 MB/s
	system usage: CPU: user: 0.67 s, system: 0.08 s, elapsed: 1.08 s
	WAL usage: 30 records, 4 full page images, 11389 bytes
2026-07-06 00:11:00.713 CDT [1348] ticket_app@swdpilot LOG:  duration: 2508.954 ms  execute <unnamed>: SELECT q.queue_id, q.site_code, q.bay, q.status, t.ticket_no, t.lease_name, c.name AS customer, d.full_name AS driver, q.heartbeat_at FROM dispatch_queue q JOIN run_ticket t ON t.ticket_id = q.ticket_id JOIN customer c ON c.customer_id = t.customer_id JOIN driver d ON d.driver_id = t.driver_id WHERE q.status IN ('waiting','on_pad','unloading') ORDER BY q.site_code, q.heartbeat_at
2026-07-06 00:15:34.964 CDT [5760] rpt_office@swdpilot LOG:  duration: 7588.417 ms  statement: SELECT tag_id, count(*) FROM telemetry_reading WHERE reading_ts >= '2026-07-05' AND reading_ts < '2026-07-06' GROUP BY tag_id
2026-07-06 00:27:22.605 CDT [1408] ticket_app@swdpilot LOG:  duration: 2969.187 ms  execute <unnamed>: SELECT q.queue_id, q.site_code, q.bay, q.status, t.ticket_no, t.lease_name, c.name AS customer, d.full_name AS driver, q.heartbeat_at FROM dispatch_queue q JOIN run_ticket t ON t.ticket_id = q.ticket_id JOIN customer c ON c.customer_id = t.customer_id JOIN driver d ON d.driver_id = t.driver_id WHERE q.status IN ('waiting','on_pad','unloading') ORDER BY q.site_code, q.heartbeat_at
2026-07-06 00:37:57.564 CDT [1347] ticket_app@swdpilot LOG:  duration: 3094.227 ms  execute <unnamed>: SELECT q.queue_id, q.site_code, q.bay, q.status, t.ticket_no, t.lease_name, c.name AS customer, d.full_name AS driver, q.heartbeat_at FROM dispatch_queue q JOIN run_ticket t ON t.ticket_id = q.ticket_id JOIN customer c ON c.customer_id = t.customer_id JOIN driver d ON d.driver_id = t.driver_id WHERE q.status IN ('waiting','on_pad','unloading') ORDER BY q.site_code, q.heartbeat_at
2026-07-06 00:58:44.635 CDT [1411] ticket_app@swdpilot LOG:  duration: 2475.926 ms  execute <unnamed>: SELECT q.queue_id, q.site_code, q.bay, q.status, t.ticket_no, t.lease_name, c.name AS customer, d.full_name AS driver, q.heartbeat_at FROM dispatch_queue q JOIN run_ticket t ON t.ticket_id = q.ticket_id JOIN customer c ON c.customer_id = t.customer_id JOIN driver d ON d.driver_id = t.driver_id WHERE q.status IN ('waiting','on_pad','unloading') ORDER BY q.site_code, q.heartbeat_at
2026-07-06 01:20:09.594 CDT [1327] ticket_app@swdpilot LOG:  duration: 2768.272 ms  execute <unnamed>: SELECT q.queue_id, q.site_code, q.bay, q.status, t.ticket_no, t.lease_name, c.name AS customer, d.full_name AS driver, q.heartbeat_at FROM dispatch_queue q JOIN run_ticket t ON t.ticket_id = q.ticket_id JOIN customer c ON c.customer_id = t.customer_id JOIN driver d ON d.driver_id = t.driver_id WHERE q.status IN ('waiting','on_pad','unloading') ORDER BY q.site_code, q.heartbeat_at
2026-07-06 01:29:39.395 CDT [54053] LOG:  automatic vacuum of table "swdpilot.public.dispatch_queue": index scans: 0
	pages: 0 removed, 22542 remain, 0 skipped due to pins, 0 skipped frozen
	tuples: 0 removed, 1758456 remain, 1758301 are dead but not yet removable, oldest xmin: 642325010
	buffer usage: 45114 hits, 1 misses, 6 dirtied
	avg read rate: 0.125 MB/s, avg write rate: 0.138 MB/s
	system usage: CPU: user: 0.68 s, system: 0.08 s, elapsed: 1.09 s
	WAL usage: 15 records, 5 full page images, 4755 bytes
2026-07-06 01:38:41.612 CDT [1377] ticket_app@swdpilot LOG:  duration: 2910.015 ms  execute <unnamed>: SELECT q.queue_id, q.site_code, q.bay, q.status, t.ticket_no, t.lease_name, c.name AS customer, d.full_name AS driver, q.heartbeat_at FROM dispatch_queue q JOIN run_ticket t ON t.ticket_id = q.ticket_id JOIN customer c ON c.customer_id = t.customer_id JOIN driver d ON d.driver_id = t.driver_id WHERE q.status IN ('waiting','on_pad','unloading') ORDER BY q.site_code, q.heartbeat_at
2026-07-06 01:52:55.464 CDT [1369] ticket_app@swdpilot LOG:  duration: 2636.575 ms  execute <unnamed>: SELECT q.queue_id, q.site_code, q.bay, q.status, t.ticket_no, t.lease_name, c.name AS customer, d.full_name AS driver, q.heartbeat_at FROM dispatch_queue q JOIN run_ticket t ON t.ticket_id = q.ticket_id JOIN customer c ON c.customer_id = t.customer_id JOIN driver d ON d.driver_id = t.driver_id WHERE q.status IN ('waiting','on_pad','unloading') ORDER BY q.site_code, q.heartbeat_at
2026-07-06 01:53:00.987 CDT [25903] LOG:  automatic vacuum of table "swdpilot.public.alarm_event": index scans: 0
	pages: 0 removed, 96 remain, 0 skipped due to pins, 0 skipped frozen
	tuples: 0 removed, 6645 remain, 814 are dead but not yet removable, oldest xmin: 642325010
	buffer usage: 223 hits, 1 misses, 3 dirtied
	avg read rate: 0.187 MB/s, avg write rate: 0.003 MB/s
	system usage: CPU: user: 0.01 s, system: 0.00 s, elapsed: 0.02 s
	WAL usage: 21 records, 1 full page images, 2017 bytes
2026-07-06 02:02:13.193 CDT [1394] ticket_app@swdpilot LOG:  duration: 3038.149 ms  execute <unnamed>: SELECT q.queue_id, q.site_code, q.bay, q.status, t.ticket_no, t.lease_name, c.name AS customer, d.full_name AS driver, q.heartbeat_at FROM dispatch_queue q JOIN run_ticket t ON t.ticket_id = q.ticket_id JOIN customer c ON c.customer_id = t.customer_id JOIN driver d ON d.driver_id = t.driver_id WHERE q.status IN ('waiting','on_pad','unloading') ORDER BY q.site_code, q.heartbeat_at
2026-07-06 02:04:11.132 CDT [812] LOG:  checkpoint complete: wrote 20670 buffers (3.9%); 0 WAL file(s) added, 2 removed, 2 recycled; write=270.749 s, sync=0.008 s, total=270.809 s; sync files=96, longest=0.013 s, average=0.001 s; distance=56599 kB, estimate=70107 kB
2026-07-06 02:25:04.537 CDT [1376] ticket_app@swdpilot LOG:  duration: 3335.508 ms  execute <unnamed>: SELECT q.queue_id, q.site_code, q.bay, q.status, t.ticket_no, t.lease_name, c.name AS customer, d.full_name AS driver, q.heartbeat_at FROM dispatch_queue q JOIN run_ticket t ON t.ticket_id = q.ticket_id JOIN customer c ON c.customer_id = t.customer_id JOIN driver d ON d.driver_id = t.driver_id WHERE q.status IN ('waiting','on_pad','unloading') ORDER BY q.site_code, q.heartbeat_at
2026-07-06 02:27:00.113 CDT [27722] LOG:  automatic vacuum of table "swdpilot.public.invoice": index scans: 0
	pages: 0 removed, 30 remain, 0 skipped due to pins, 0 skipped frozen
	tuples: 0 removed, 2170 remain, 164 are dead but not yet removable, oldest xmin: 642325010
	buffer usage: 91 hits, 1 misses, 6 dirtied
	avg read rate: 0.045 MB/s, avg write rate: 0.062 MB/s
	system usage: CPU: user: 0.01 s, system: 0.00 s, elapsed: 0.02 s
	WAL usage: 14 records, 3 full page images, 786 bytes
2026-07-06 02:36:50.501 CDT [1373] ticket_app@swdpilot LOG:  duration: 3076.804 ms  execute <unnamed>: SELECT q.queue_id, q.site_code, q.bay, q.status, t.ticket_no, t.lease_name, c.name AS customer, d.full_name AS driver, q.heartbeat_at FROM dispatch_queue q JOIN run_ticket t ON t.ticket_id = q.ticket_id JOIN customer c ON c.customer_id = t.customer_id JOIN driver d ON d.driver_id = t.driver_id WHERE q.status IN ('waiting','on_pad','unloading') ORDER BY q.site_code, q.heartbeat_at
2026-07-06 02:50:14.328 CDT [22238] LOG:  automatic vacuum of table "swdpilot.public.dispatch_queue": index scans: 0
	pages: 0 removed, 22729 remain, 0 skipped due to pins, 0 skipped frozen
	tuples: 0 removed, 1773046 remain, 1772903 are dead but not yet removable, oldest xmin: 642325010
	buffer usage: 45489 hits, 1 misses, 2 dirtied
	avg read rate: 0.009 MB/s, avg write rate: 0.163 MB/s
	system usage: CPU: user: 0.68 s, system: 0.08 s, elapsed: 1.10 s
	WAL usage: 4 records, 3 full page images, 12555 bytes
2026-07-06 02:51:23.868 CDT [1398] ticket_app@swdpilot LOG:  duration: 2621.084 ms  execute <unnamed>: SELECT q.queue_id, q.site_code, q.bay, q.status, t.ticket_no, t.lease_name, c.name AS customer, d.full_name AS driver, q.heartbeat_at FROM dispatch_queue q JOIN run_ticket t ON t.ticket_id = q.ticket_id JOIN customer c ON c.customer_id = t.customer_id JOIN driver d ON d.driver_id = t.driver_id WHERE q.status IN ('waiting','on_pad','unloading') ORDER BY q.site_code, q.heartbeat_at
2026-07-06 03:05:06.512 CDT [1390] ticket_app@swdpilot LOG:  duration: 3282.800 ms  execute <unnamed>: SELECT q.queue_id, q.site_code, q.bay, q.status, t.ticket_no, t.lease_name, c.name AS customer, d.full_name AS driver, q.heartbeat_at FROM dispatch_queue q JOIN run_ticket t ON t.ticket_id = q.ticket_id JOIN customer c ON c.customer_id = t.customer_id JOIN driver d ON d.driver_id = t.driver_id WHERE q.status IN ('waiting','on_pad','unloading') ORDER BY q.site_code, q.heartbeat_at
2026-07-06 03:15:57.624 CDT [1362] ticket_app@swdpilot LOG:  duration: 3212.276 ms  execute <unnamed>: SELECT q.queue_id, q.site_code, q.bay, q.status, t.ticket_no, t.lease_name, c.name AS customer, d.full_name AS driver, q.heartbeat_at FROM dispatch_queue q JOIN run_ticket t ON t.ticket_id = q.ticket_id JOIN customer c ON c.customer_id = t.customer_id JOIN driver d ON d.driver_id = t.driver_id WHERE q.status IN ('waiting','on_pad','unloading') ORDER BY q.site_code, q.heartbeat_at
2026-07-06 03:16:09.439 CDT [3874] ticket_app@swdpilot ERROR:  duplicate key value violates unique constraint "run_ticket_no_key"
DETAIL:  Key (ticket_no)=(BWD-26-053286) already exists.
2026-07-06 03:28:39.504 CDT [1333] ticket_app@swdpilot LOG:  duration: 2790.820 ms  execute <unnamed>: SELECT q.queue_id, q.site_code, q.bay, q.status, t.ticket_no, t.lease_name, c.name AS customer, d.full_name AS driver, q.heartbeat_at FROM dispatch_queue q JOIN run_ticket t ON t.ticket_id = q.ticket_id JOIN customer c ON c.customer_id = t.customer_id JOIN driver d ON d.driver_id = t.driver_id WHERE q.status IN ('waiting','on_pad','unloading') ORDER BY q.site_code, q.heartbeat_at
2026-07-06 03:30:00.035 CDT [45305] LOG:  automatic vacuum of table "swdpilot.public.run_ticket": index scans: 0
	pages: 0 removed, 2010 remain, 0 skipped due to pins, 0 skipped frozen
	tuples: 0 removed, 81877 remain, 237 are dead but not yet removable, oldest xmin: 642325010
	buffer usage: 4051 hits, 0 misses, 5 dirtied
	avg read rate: 0.078 MB/s, avg write rate: 0.022 MB/s
	system usage: CPU: user: 0.03 s, system: 0.00 s, elapsed: 0.05 s
	WAL usage: 1 records, 2 full page images, 38014 bytes
2026-07-06 03:51:26.601 CDT [1398] ticket_app@swdpilot LOG:  duration: 2637.541 ms  execute <unnamed>: SELECT q.queue_id, q.site_code, q.bay, q.status, t.ticket_no, t.lease_name, c.name AS customer, d.full_name AS driver, q.heartbeat_at FROM dispatch_queue q JOIN run_ticket t ON t.ticket_id = q.ticket_id JOIN customer c ON c.customer_id = t.customer_id JOIN driver d ON d.driver_id = t.driver_id WHERE q.status IN ('waiting','on_pad','unloading') ORDER BY q.site_code, q.heartbeat_at
2026-07-06 04:02:38.792 CDT [1340] ticket_app@swdpilot LOG:  duration: 3190.109 ms  execute <unnamed>: SELECT q.queue_id, q.site_code, q.bay, q.status, t.ticket_no, t.lease_name, c.name AS customer, d.full_name AS driver, q.heartbeat_at FROM dispatch_queue q JOIN run_ticket t ON t.ticket_id = q.ticket_id JOIN customer c ON c.customer_id = t.customer_id JOIN driver d ON d.driver_id = t.driver_id WHERE q.status IN ('waiting','on_pad','unloading') ORDER BY q.site_code, q.heartbeat_at

… (the rest is in the original file)
```

## pilot\_schema.sql

[Open the file](inputs/pilot_schema.sql) · SQL code, 19 KB

```
--
-- PostgreSQL database dump
--

\restrict lpHbwSGWYFRW6Q68XjOxFgublva6spR9Z50jBlmb5q4NKhDf0joNWo57BXsaBMZ

-- Dumped from database version 13.22
-- Dumped by pg_dump version 13.22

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

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: alarm_event; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.alarm_event (
    alarm_id bigint NOT NULL,
    tag_id integer NOT NULL,
    reading_id bigint NOT NULL,
    raised_at timestamp without time zone NOT NULL,
    cleared_at timestamp without time zone,
    severity smallint NOT NULL,
    acked_by character varying(30),
    note text
);


ALTER TABLE public.alarm_event OWNER TO bist_owner;

--
-- Name: alarm_event_alarm_id_seq; Type: SEQUENCE; Schema: public; Owner: bist_owner
--

CREATE SEQUENCE public.alarm_event_alarm_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.alarm_event_alarm_id_seq OWNER TO bist_owner;

--
-- Name: alarm_event_alarm_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bist_owner
--

ALTER SEQUENCE public.alarm_event_alarm_id_seq OWNED BY public.alarm_event.alarm_id;


--
-- Name: customer; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.customer (
    customer_id integer NOT NULL,
    name character varying(80) NOT NULL,
    terms_days smallint DEFAULT 30 NOT NULL,
    rate_per_bbl numeric(7,4) NOT NULL,
    active boolean DEFAULT true NOT NULL
);


ALTER TABLE public.customer OWNER TO bist_owner;

--
-- Name: customer_customer_id_seq; Type: SEQUENCE; Schema: public; Owner: bist_owner
--

CREATE SEQUENCE public.customer_customer_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.customer_customer_id_seq OWNER TO bist_owner;

--
-- Name: customer_customer_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bist_owner
--

ALTER SEQUENCE public.customer_customer_id_seq OWNED BY public.customer.customer_id;


--
-- Name: dispatch_queue; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.dispatch_queue (
    queue_id bigint NOT NULL,
    ticket_id bigint NOT NULL,
    site_code character varying(6) NOT NULL,
    bay smallint,
    status character varying(12) NOT NULL,
    heartbeat_at timestamp without time zone DEFAULT now() NOT NULL,
    payload jsonb
);


ALTER TABLE public.dispatch_queue OWNER TO bist_owner;

--
-- Name: dispatch_queue_queue_id_seq; Type: SEQUENCE; Schema: public; Owner: bist_owner
--

CREATE SEQUENCE public.dispatch_queue_queue_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.dispatch_queue_queue_id_seq OWNER TO bist_owner;

--
-- Name: dispatch_queue_queue_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bist_owner
--

ALTER SEQUENCE public.dispatch_queue_queue_id_seq OWNED BY public.dispatch_queue.queue_id;


--
-- Name: driver; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.driver (
    driver_id integer NOT NULL,
    hauler_id integer NOT NULL,
    full_name character varying(60) NOT NULL,
    phone character varying(20),
    active boolean DEFAULT true NOT NULL
);


ALTER TABLE public.driver OWNER TO bist_owner;

--
-- Name: driver_driver_id_seq; Type: SEQUENCE; Schema: public; Owner: bist_owner
--

CREATE SEQUENCE public.driver_driver_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.driver_driver_id_seq OWNER TO bist_owner;

--
-- Name: driver_driver_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bist_owner
--

ALTER SEQUENCE public.driver_driver_id_seq OWNED BY public.driver.driver_id;


--
-- Name: hauler; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.hauler (
    hauler_id integer NOT NULL,
    name character varying(80) NOT NULL,
    permit_no character varying(20),
    active boolean DEFAULT true NOT NULL
);


ALTER TABLE public.hauler OWNER TO bist_owner;

--
-- Name: hauler_hauler_id_seq; Type: SEQUENCE; Schema: public; Owner: bist_owner
--

CREATE SEQUENCE public.hauler_hauler_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.hauler_hauler_id_seq OWNER TO bist_owner;

--
-- Name: hauler_hauler_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bist_owner
--

ALTER SEQUENCE public.hauler_hauler_id_seq OWNED BY public.hauler.hauler_id;


--
-- Name: invoice; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.invoice (
    invoice_id integer NOT NULL,
    invoice_no character varying(16) NOT NULL,
    customer_id integer NOT NULL,
    period_start date NOT NULL,
    period_end date NOT NULL,
    issued_on date,
    total numeric(12,2) DEFAULT 0 NOT NULL
);


ALTER TABLE public.invoice OWNER TO bist_owner;

--
-- Name: invoice_invoice_id_seq; Type: SEQUENCE; Schema: public; Owner: bist_owner
--

CREATE SEQUENCE public.invoice_invoice_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.invoice_invoice_id_seq OWNER TO bist_owner;

--
-- Name: invoice_invoice_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bist_owner
--

ALTER SEQUENCE public.invoice_invoice_id_seq OWNED BY public.invoice.invoice_id;


--
-- Name: invoice_line; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.invoice_line (
    invoice_id integer NOT NULL,
    ticket_id bigint NOT NULL,
    bbl numeric(8,2) NOT NULL,
    rate numeric(7,4) NOT NULL,
    amount numeric(12,2) NOT NULL
);


ALTER TABLE public.invoice_line OWNER TO bist_owner;

--
-- Name: run_ticket; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.run_ticket (
    ticket_id bigint NOT NULL,
    ticket_no character varying(16) NOT NULL,
    customer_id integer NOT NULL,
    site_code character varying(6) NOT NULL,
    driver_id integer NOT NULL,
    lease_name character varying(60),
    gauge_open_in numeric(6,2),
    gauge_close_in numeric(6,2),
    net_bbl numeric(8,2),
    arrived_at timestamp without time zone NOT NULL,
    unloaded_at timestamp without time zone,
    status character varying(12) DEFAULT 'open'::character varying NOT NULL,
    created_at timestamp without time zone DEFAULT now() NOT NULL
);


ALTER TABLE public.run_ticket OWNER TO bist_owner;

--
-- Name: run_ticket_ticket_id_seq; Type: SEQUENCE; Schema: public; Owner: bist_owner
--

CREATE SEQUENCE public.run_ticket_ticket_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.run_ticket_ticket_id_seq OWNER TO bist_owner;

--
-- Name: run_ticket_ticket_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bist_owner
--

ALTER SEQUENCE public.run_ticket_ticket_id_seq OWNED BY public.run_ticket.ticket_id;


--
-- Name: tag; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.tag (
    tag_id integer NOT NULL,
    site_code character varying(6) NOT NULL,
    point_code character varying(16) NOT NULL,
    description character varying(80) NOT NULL,
    units character varying(8) NOT NULL,
    scan_s smallint NOT NULL,
    status character varying(10) DEFAULT 'active'::character varying NOT NULL
);


ALTER TABLE public.tag OWNER TO bist_owner;

--
-- Name: telemetry_reading; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.telemetry_reading (
    reading_id bigint NOT NULL,
    tag_id integer NOT NULL,
    reading_ts timestamp without time zone NOT NULL,
    quality smallint NOT NULL,
    value double precision,
    gateway_seq bigint NOT NULL,
    is_backfill boolean DEFAULT false NOT NULL,
    received_at timestamp without time zone DEFAULT now() NOT NULL
);


ALTER TABLE public.telemetry_reading OWNER TO bist_owner;

--
-- Name: telemetry_reading_reading_id_seq; Type: SEQUENCE; Schema: public; Owner: bist_owner
--

CREATE SEQUENCE public.telemetry_reading_reading_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.telemetry_reading_reading_id_seq OWNER TO bist_owner;

--
-- Name: telemetry_reading_reading_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bist_owner
--

ALTER SEQUENCE public.telemetry_reading_reading_id_seq OWNED BY public.telemetry_reading.reading_id;


--
-- Name: ticket_photo; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.ticket_photo (
    photo_id bigint NOT NULL,
    ticket_id bigint NOT NULL,
    taken_at timestamp without time zone NOT NULL,
    kind character varying(10) NOT NULL,
    jpeg bytea NOT NULL
);


ALTER TABLE public.ticket_photo OWNER TO bist_owner;

--
-- Name: ticket_photo_photo_id_seq; Type: SEQUENCE; Schema: public; Owner: bist_owner
--

CREATE SEQUENCE public.ticket_photo_photo_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.ticket_photo_photo_id_seq OWNER TO bist_owner;

--
-- Name: ticket_photo_photo_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bist_owner
--

ALTER SEQUENCE public.ticket_photo_photo_id_seq OWNED BY public.ticket_photo.photo_id;


--
-- Name: well_site; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.well_site (
    site_code character varying(6) NOT NULL,
    site_name character varying(60) NOT NULL,
    parish character varying(20) NOT NULL,
    gateway_ip inet,
    status character varying(10) DEFAULT 'active'::character varying NOT NULL
);


ALTER TABLE public.well_site OWNER TO bist_owner;

--
-- Name: alarm_event alarm_id; Type: DEFAULT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.alarm_event ALTER COLUMN alarm_id SET DEFAULT nextval('public.alarm_event_alarm_id_seq'::regclass);


--
-- Name: customer customer_id; Type: DEFAULT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.customer ALTER COLUMN customer_id SET DEFAULT nextval('public.customer_customer_id_seq'::regclass);


--
-- Name: dispatch_queue queue_id; Type: DEFAULT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.dispatch_queue ALTER COLUMN queue_id SET DEFAULT nextval('public.dispatch_queue_queue_id_seq'::regclass);


--
-- Name: driver driver_id; Type: DEFAULT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.driver ALTER COLUMN driver_id SET DEFAULT nextval('public.driver_driver_id_seq'::regclass);


--
-- Name: hauler hauler_id; Type: DEFAULT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.hauler ALTER COLUMN hauler_id SET DEFAULT nextval('public.hauler_hauler_id_seq'::regclass);


--
-- Name: invoice invoice_id; Type: DEFAULT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.invoice ALTER COLUMN invoice_id SET DEFAULT nextval('public.invoice_invoice_id_seq'::regclass);


--
-- Name: run_ticket ticket_id; Type: DEFAULT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.run_ticket ALTER COLUMN ticket_id SET DEFAULT nextval('public.run_ticket_ticket_id_seq'::regclass);


--
-- Name: telemetry_reading reading_id; Type: DEFAULT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.telemetry_reading ALTER COLUMN reading_id SET DEFAULT nextval('public.telemetry_reading_reading_id_seq'::regclass);


--
-- Name: ticket_photo photo_id; Type: DEFAULT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.ticket_photo ALTER COLUMN photo_id SET DEFAULT nextval('public.ticket_photo_photo_id_seq'::regclass);


--
-- Name: alarm_event alarm_event_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.alarm_event
    ADD CONSTRAINT alarm_event_pkey PRIMARY KEY (alarm_id);


--
-- Name: customer customer_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.customer
    ADD CONSTRAINT customer_pkey PRIMARY KEY (customer_id);


--
-- Name: dispatch_queue dispatch_queue_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.dispatch_queue
    ADD CONSTRAINT dispatch_queue_pkey PRIMARY KEY (queue_id);


--
-- Name: driver driver_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.driver
    ADD CONSTRAINT driver_pkey PRIMARY KEY (driver_id);


--
-- Name: hauler hauler_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.hauler
    ADD CONSTRAINT hauler_pkey PRIMARY KEY (hauler_id);


--
-- Name: invoice invoice_invoice_no_key; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.invoice
    ADD CONSTRAINT invoice_invoice_no_key UNIQUE (invoice_no);


--
-- Name: invoice_line invoice_line_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.invoice_line
    ADD CONSTRAINT invoice_line_pkey PRIMARY KEY (invoice_id, ticket_id);


--
-- Name: invoice invoice_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.invoice
    ADD CONSTRAINT invoice_pkey PRIMARY KEY (invoice_id);


--
-- Name: run_ticket run_ticket_no_key; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.run_ticket
    ADD CONSTRAINT run_ticket_no_key UNIQUE (ticket_no);


--
-- Name: run_ticket run_ticket_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.run_ticket
    ADD CONSTRAINT run_ticket_pkey PRIMARY KEY (ticket_id);


--
-- Name: tag tag_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.tag
    ADD CONSTRAINT tag_pkey PRIMARY KEY (tag_id);


--
-- Name: telemetry_reading telemetry_reading_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.telemetry_reading
    ADD CONSTRAINT telemetry_reading_pkey PRIMARY KEY (reading_id);


--
-- Name: telemetry_reading telemetry_reading_tag_ts_key; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.telemetry_reading
    ADD CONSTRAINT telemetry_reading_tag_ts_key UNIQUE (tag_id, reading_ts);


--
-- Name: ticket_photo ticket_photo_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.ticket_photo
    ADD CONSTRAINT ticket_photo_pkey PRIMARY KEY (photo_id);


--
-- Name: well_site well_site_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.well_site
    ADD CONSTRAINT well_site_pkey PRIMARY KEY (site_code);


--
-- Name: ix_alarm_open; Type: INDEX; Schema: public; Owner: bist_owner
--

CREATE INDEX ix_alarm_open ON public.alarm_event USING btree (severity, raised_at) WHERE (cleared_at IS NULL);


--
-- Name: ix_dispatch_heartbeat; Type: INDEX; Schema: public; Owner: bist_owner
--

CREATE INDEX ix_dispatch_heartbeat ON public.dispatch_queue USING btree (heartbeat_at);


--
-- Name: ix_dispatch_status; Type: INDEX; Schema: public; Owner: bist_owner
--

CREATE INDEX ix_dispatch_status ON public.dispatch_queue USING btree (status, site_code);


--
-- Name: ix_photo_ticket; Type: INDEX; Schema: public; Owner: bist_owner
--

CREATE INDEX ix_photo_ticket ON public.ticket_photo USING btree (ticket_id);


--
-- Name: ix_telemetry_reading_ts; Type: INDEX; Schema: public; Owner: bist_owner
--

CREATE INDEX ix_telemetry_reading_ts ON public.telemetry_reading USING btree (reading_ts);


--
-- Name: ix_telemetry_tag; Type: INDEX; Schema: public; Owner: bist_owner
--

CREATE INDEX ix_telemetry_tag ON public.telemetry_reading USING btree (tag_id);


--
-- Name: ix_ticket_customer; Type: INDEX; Schema: public; Owner: bist_owner
--

CREATE INDEX ix_ticket_customer ON public.run_ticket USING btree (customer_id, arrived_at);


--
-- Name: ix_ticket_site_arrived; Type: INDEX; Schema: public; Owner: bist_owner
--

CREATE INDEX ix_ticket_site_arrived ON public.run_ticket USING btree (site_code, arrived_at);


--
-- Name: alarm_event alarm_event_tag_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.alarm_event
    ADD CONSTRAINT alarm_event_tag_id_fkey FOREIGN KEY (tag_id) REFERENCES public.tag(tag_id);


--
-- Name: dispatch_queue dispatch_queue_site_code_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.dispatch_queue
    ADD CONSTRAINT dispatch_queue_site_code_fkey FOREIGN KEY (site_code) REFERENCES public.well_site(site_code);


--
-- Name: dispatch_queue dispatch_queue_ticket_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.dispatch_queue
    ADD CONSTRAINT dispatch_queue_ticket_id_fkey FOREIGN KEY (ticket_id) REFERENCES public.run_ticket(ticket_id);


--
-- Name: driver driver_hauler_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.driver
    ADD CONSTRAINT driver_hauler_id_fkey FOREIGN KEY (hauler_id) REFERENCES public.hauler(hauler_id);


--
-- Name: invoice invoice_customer_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.invoice
    ADD CONSTRAINT invoice_customer_id_fkey FOREIGN KEY (customer_id) REFERENCES public.customer(customer_id);


--
-- Name: invoice_line invoice_line_invoice_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.invoice_line
    ADD CONSTRAINT invoice_line_invoice_id_fkey FOREIGN KEY (invoice_id) REFERENCES public.invoice(invoice_id);


--
-- Name: invoice_line invoice_line_ticket_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.invoice_line
    ADD CONSTRAINT invoice_line_ticket_id_fkey FOREIGN KEY (ticket_id) REFERENCES public.run_ticket(ticket_id);


--
-- Name: run_ticket run_ticket_customer_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.run_ticket
    ADD CONSTRAINT run_ticket_customer_id_fkey FOREIGN KEY (customer_id) REFERENCES public.customer(customer_id);


--
-- Name: run_ticket run_ticket_driver_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.run_ticket
    ADD CONSTRAINT run_ticket_driver_id_fkey FOREIGN KEY (driver_id) REFERENCES public.driver(driver_id);


--
-- Name: run_ticket run_ticket_site_code_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.run_ticket
    ADD CONSTRAINT run_ticket_site_code_fkey FOREIGN KEY (site_code) REFERENCES public.well_site(site_code);


--
-- Name: tag tag_site_code_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.tag
    ADD CONSTRAINT tag_site_code_fkey FOREIGN KEY (site_code) REFERENCES public.well_site(site_code);


--
-- Name: ticket_photo ticket_photo_ticket_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.ticket_photo
    ADD CONSTRAINT ticket_photo_ticket_id_fkey FOREIGN KEY (ticket_id) REFERENCES public.run_ticket(ticket_id);


--
-- PostgreSQL database dump complete
--

\unrestrict lpHbwSGWYFRW6Q68XjOxFgublva6spR9Z50jBlmb5q4NKhDf0joNWo57BXsaBMZ
```

## pilot\_stats\_2026-07-10.xlsx

[Open the file](inputs/pilot_stats_2026-07-10.xlsx) · Excel workbook, 19 KB

**Sheet: tables**

| pg\_stat\_user\_tables + sizes, BISTPILOT, Fri 10 Jul 2026 14:05 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| relname | n\_live\_tup | n\_dead\_tup | heap\_bytes | total\_bytes (heap+toast+indexes) | seq\_scan | autovacuum\_count | last\_autovacuum | age(relfrozenxid) |
| telemetry\_reading | 595488002 | 0 | 55433977856 | 97481383936 | 41 | 5 | 2026-07-01 04:12:51 | 73118204 |
| ticket\_photo | 162867 | 11 | 15630336 | 37785141248 | 2 | 3 | 2026-06-28 16:40:07 | 41220511 |
| run\_ticket | 81642 | 612 | 15343616 | 21872640 | 61904 | 388 | 2026-07-09 23:14:40 | 30112870 |
| dispatch\_queue | 146 | 1113307 | 190955520 | 422092800 | 3511872 | 388114 | 2026-07-10 14:05:09 | 9118402 |
| alarm\_event | 6544 | 37 | 770048 | 1236992 | 880 | 4 | 2026-07-09 21:33:02 | 28114007 |
| invoice | 1934 | 3 | 180224 | 344064 | 211 | 2 | 2026-07-08 08:01:55 | 30871102 |
| invoice\_line | 80211 | 0 | 4972544 | 8257536 | 12 | 1 | 2026-07-02 01:10:20 | 35008116 |
| tag | 170 | 4 | 16384 | 32768 | 90177 | 1 | 2026-03-30 10:12:00 | 61200340 |
| well\_site | 12 | 0 | 8192 | 24576 | 410221 | 0 |   | 63110022 |
| customer | 61 | 2 | 8192 | 24576 | 402118 | 0 | 2026-02-11 09:44:31 | 60041190 |
| driver | 418 | 9 | 40960 | 73728 | 401990 | 0 | 2026-05-20 13:20:18 | 60220871 |
| hauler | 37 | 0 | 8192 | 24576 | 8120 | 0 |   | 60220871 |

**Sheet: indexes**

| pg\_stat\_user\_indexes since pilot start |   |   |   |   |   |
|---|---|---|---|---|---|
| table | index | columns | kind | idx\_scan | bytes |
| telemetry\_reading | telemetry\_reading\_pkey | reading\_id | PK | 211 | 13380608000 |
| telemetry\_reading | telemetry\_reading\_tag\_ts\_key | tag\_id, reading\_ts | UNIQUE | 141882304 | 18793594880 |
| telemetry\_reading | ix\_telemetry\_reading\_ts | reading\_ts |   | 39 | 5454667776 |
| telemetry\_reading | ix\_telemetry\_tag | tag\_id |   | 0 | 4358971392 |
| run\_ticket | run\_ticket\_pkey | ticket\_id | PK | 511820444 | 1843200 |
| run\_ticket | run\_ticket\_no\_key | ticket\_no | UNIQUE | 14206 | 2539520 |
| run\_ticket | ix\_ticket\_site\_arrived | site\_code, arrived\_at |   | 88120 | 1220608 |
| run\_ticket | ix\_ticket\_customer | customer\_id, arrived\_at |   | 9127 | 892928 |
| ticket\_photo | ticket\_photo\_pkey | photo\_id | PK | 0 | 3661824 |
| ticket\_photo | ix\_photo\_ticket | ticket\_id |   | 31408 | 2129920 |
| dispatch\_queue | dispatch\_queue\_pkey | queue\_id | PK | 10332111 | 43679744 |
| dispatch\_queue | ix\_dispatch\_status | status, site\_code |   | 38114 | 120119296 |
| dispatch\_queue | ix\_dispatch\_heartbeat | heartbeat\_at |   | 2 | 67338240 |
| alarm\_event | alarm\_event\_pkey | alarm\_id | PK | 6711 | 155648 |
| alarm\_event | ix\_alarm\_open | severity, raised\_at (where cleared\_at is null) |   | 342011 | 16384 |
| invoice | invoice\_pkey | invoice\_id | PK | 80404 | 57344 |
| invoice | invoice\_invoice\_no\_key | invoice\_no | UNIQUE | 612 | 73728 |
| invoice\_line | invoice\_line\_pkey | invoice\_id, ticket\_id | PK | 5120 | 3284992 |

**Sheet: statements**

| pg\_stat\_statements, counters last reset Mon 1 Jun 2026 00:00 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| usename | query | calls | mean\_exec\_time\_ms | max\_exec\_time\_ms | rows\_per\_call | wal\_bytes\_per\_call | total\_exec\_time\_s |
| ticket\_app | SELECT q.queue\_id, q.site\_code, q.bay, q.status, t.ticket\_no, t.lease\_name, c.name AS customer, d.full\_name AS driver, q.heartbeat\_at FROM dispatch\_queue q JOIN run\_ticket t ON t.ticket\_id = q.ticket\_id JOIN customer c ON c.customer\_id = t.customer\_id JOIN driver d ON d.driver\_id = t.driver\_id … | 3418022 | 1187.31 | 4120.6 | 134 | 0 | 4,058,251.70 |
| dispatch\_app | UPDATE dispatch\_queue SET heartbeat\_at = now(), status = \$1 WHERE queue\_id = \$2 | 10331946 | 0.71 | 96.2 | 1 | 612.8 | 7335.7 |
| gateway\_ingest | INSERT INTO telemetry\_reading (tag\_id, reading\_ts, quality, value, gateway\_seq, is\_backfill) VALUES (\$1, \$2, \$3, \$4, \$5, \$6) ON CONFLICT (tag\_id, reading\_ts) DO NOTHING | 83441103 | 0.058 | 812.4 |   | 480.1 | 4839.6 |
| ticket\_app | SELECT t.tag\_id, t.site\_code, t.description, r.reading\_ts, r.value, r.quality FROM tag t LEFT JOIN LATERAL (SELECT reading\_ts, value, quality FROM telemetry\_reading WHERE tag\_id = t.tag\_id ORDER BY reading\_ts DESC LIMIT \$1) r ON true WHERE t.status = \$2 ORDER BY t.site\_code, t.tag\_id | 342011 | 4.72 | 310.5 | 168 | 0 | 1614.3 |
| ticket\_app | SELECT ticket\_id, ticket\_no, lease\_name, net\_bbl FROM run\_ticket WHERE ticket\_no LIKE \$1 ORDER BY ticket\_no LIMIT \$2 | 61377 | 21.6 | 188 | 20 | 0 | 1325.7 |
| ticket\_app | SELECT reading\_ts, value, quality FROM telemetry\_reading WHERE tag\_id = \$1 AND reading\_ts &gt;= \$2 AND reading\_ts &lt; \$3 ORDER BY reading\_ts | 21877 | 38.9 | 1904.2 | 17102 | 0 | 851 |
| rpt\_office | SELECT tag\_id, count(\*) FROM telemetry\_reading WHERE reading\_ts &gt;= \$1 AND reading\_ts &lt; \$2 GROUP BY tag\_id | 39 | 8412.6 | 11380.1 | 168 | 0 | 328.1 |
| ticket\_app | INSERT INTO ticket\_photo (ticket\_id, taken\_at, kind, jpeg) VALUES (\$1, \$2, \$3, \$4) | 22959 | 9.71 | 240.8 | 1 | 233914 | 222.9 |
| ticket\_app | SELECT reading\_id, tag\_id, reading\_ts, value, quality FROM telemetry\_reading WHERE tag\_id = \$1 ORDER BY reading\_ts DESC LIMIT \$2 | 1368044 | 0.06 | 9.7 | 1 | 0 | 82.1 |
| ticket\_app | SELECT \* FROM alarm\_event WHERE cleared\_at IS NULL ORDER BY severity, raised\_at | 341980 | 0.08 | 3.6 | 6 | 0 | 27.4 |
| ticket\_app | SELECT \* FROM run\_ticket WHERE site\_code = \$1 AND arrived\_at &gt;= \$2 AND arrived\_at &lt; \$3 ORDER BY arrived\_at | 12011 | 1.94 | 40.2 | 24 | 0 | 23.3 |
| ticket\_app | SELECT photo\_id, kind, taken\_at, jpeg FROM ticket\_photo WHERE ticket\_id = \$1 ORDER BY taken\_at | 4406 | 3.8 | 61 | 2 | 0 | 16.7 |
| monitor | SELECT sum(heap\_blks\_hit)\*\$1/nullif(sum(heap\_blks\_hit+heap\_blks\_read),\$2) FROM pg\_statio\_user\_tables | 11388 | 1.1 | 12 | 1 | 0 | 12.5 |
| dispatch\_app | SELECT pg\_notify(\$1, \$2) | 344398 | 0.02 | 1.4 | 1 | 0 | 6.9 |
| ticket\_app | INSERT INTO run\_ticket (ticket\_no, customer\_id, site\_code, driver\_id, lease\_name, gauge\_open\_in, arrived\_at) VALUES (\$1, \$2, \$3, \$4, \$5, \$6, \$7) RETURNING ticket\_id | 11484 | 0.44 | 22.1 | 1 | 1104.6 | 5.1 |
| dispatch\_app | INSERT INTO dispatch\_queue (ticket\_id, site\_code, bay, status, payload) VALUES (\$1, \$2, \$3, \$4, \$5) RETURNING queue\_id | 11479 | 0.31 | 14.2 | 1 | 908 | 3.6 |
| ticket\_app | SELECT \* FROM driver WHERE active ORDER BY full\_name | 8802 | 0.4 | 3.1 | 402 | 0 | 3.5 |
| ticket\_app | UPDATE run\_ticket SET gauge\_close\_in = \$1, net\_bbl = \$2, unloaded\_at = \$3, status = \$4 WHERE ticket\_id = \$5 | 11479 | 0.29 | 11.4 | 1 | 877.9 | 3.3 |
| ticket\_app | SELECT customer\_id, sum(net\_bbl) FROM run\_ticket WHERE arrived\_at &gt;= \$1 AND arrived\_at &lt; \$2 GROUP BY customer\_id | 64 | 44.1 | 90.2 | 58 | 0 | 2.8 |
| dispatch\_app | DELETE FROM dispatch\_queue WHERE queue\_id = \$1 | 11470 | 0.22 | 8.8 | 1 | 70.1 | 2.5 |
| ticket\_app | INSERT INTO invoice\_line (invoice\_id, ticket\_id, bbl, rate, amount) SELECT \$1, t.ticket\_id, t.net\_bbl, c.rate\_per\_bbl, round(t.net\_bbl \* c.rate\_per\_bbl, \$2) FROM run\_ticket t JOIN customer c USING (customer\_id) WHERE t.customer\_id = \$3 AND t.arrived\_at &gt;= \$4 AND t.arrived\_at &lt; \$5 | 228 | 5.5 | 38.8 | 50 | 9122 | 1.3 |
| ticket\_app | SELECT \* FROM well\_site ORDER BY site\_name | 17003 | 0.02 | 0.5 | 12 | 0 | 0.3 |
| ticket\_app | INSERT INTO alarm\_event (tag\_id, reading\_id, raised\_at, severity) VALUES (\$1, \$2, \$3, \$4) RETURNING alarm\_id | 921 | 0.2 | 4.1 | 1 | 402.2 | 0.2 |
| ticket\_app | SELECT \* FROM run\_ticket WHERE ticket\_no = \$1 | 2904 | 0.05 | 0.9 | 1 | 0 | 0.1 |
| ticket\_app | UPDATE alarm\_event SET cleared\_at = now(), acked\_by = \$1, note = \$2 WHERE alarm\_id = \$3 | 918 | 0.11 | 1.9 | 1 | 330 | 0.1 |
| dispatch\_app | LISTEN dispatch\_board | 51 | 0.01 | 0.1 | 0 | 0 | 0 |
| ticket\_app | SELECT reading\_ts, value, quality FROM telemetry\_reading WHERE reading\_id = \$1 | 211 | 0.09 | 1.2 | 1 | 0 | 0 |
| rpt\_office | DECLARE "SQL\_CUR000001D2A5B0C340" CURSOR FOR SELECT t.ticket\_no, t.arrived\_at, t.site\_code, c.name, t.net\_bbl, c.rate\_per\_bbl, t.net\_bbl \* c.rate\_per\_bbl AS amount FROM run\_ticket t JOIN customer c ON c.customer\_id = t.customer\_id WHERE t.arrived\_at &gt;= \$1 | 5 | 0.4 | 0.9 | 0 | 0 | 0 |
| rpt\_office | FETCH 100 IN "SQL\_CUR000001D2A5B0C340" | 29 | 0.21 | 1.1 | 100 | 0 | 0 |

**Sheet: activity**

| pg\_stat\_activity, Fri 10 Jul 2026 14:05:22 CDT  -  .31 = front office PC (Maria), .44 = dispatch PC (Kevin) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| pid | usename | application\_name | client\_addr | backend\_start | xact\_start | query\_start | state | wait\_event | backend\_xid | backend\_xmin | query |
| 1330 | gateway\_ingest | sitelink-10 | 10.60.10.10 | 2026-07-06 06:00:25 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | INSERT INTO telemetry\_reading (tag\_id, reading\_ts, quality, value, gateway\_seq, is\_backfill) VALUES (\$1, \$2, \$3, \$4, \$5, \$6) ON CONFLICT (tag\_id, reading\_ts) DO NOTHING |
| 1418 | dispatch\_app | dispatch-worker | 10.20.4.12 | 2026-07-06 06:00:39 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | UPDATE dispatch\_queue SET heartbeat\_at = now(), status = \$1 WHERE queue\_id = \$2 |
| 1361 | ticket\_app | ticket-web | 10.20.4.12 | 2026-07-10 11:24:22 |   | 2026-07-10 14:05:20 | idle | ClientRead |   |   | SELECT q.queue\_id, q.site\_code, q.bay, q.status, t.ticket\_no, t.lease\_name, c.name AS customer, d.full\_name AS driver, q.heartbeat\_at FROM dispatch\_queue q JOIN run\_ticket t ON t.ticket\_id = q.ticket\_id JOIN customer c ON c.customer\_id = t.customer\_id JOIN driver d ON d.driver\_id = t.driver\_id … |
| 1416 | dispatch\_app | dispatch-worker | 10.20.4.12 | 2026-07-06 06:00:38 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | UPDATE dispatch\_queue SET heartbeat\_at = now(), status = \$1 WHERE queue\_id = \$2 |
| 1321 | gateway\_ingest | sitelink-07 | 10.60.7.10 | 2026-07-06 06:00:22 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | INSERT INTO telemetry\_reading (tag\_id, reading\_ts, quality, value, gateway\_seq, is\_backfill) VALUES (\$1, \$2, \$3, \$4, \$5, \$6) ON CONFLICT (tag\_id, reading\_ts) DO NOTHING |
| 1312 | gateway\_ingest | sitelink-04 | 10.60.4.10 | 2026-07-06 06:00:19 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | INSERT INTO telemetry\_reading (tag\_id, reading\_ts, quality, value, gateway\_seq, is\_backfill) VALUES (\$1, \$2, \$3, \$4, \$5, \$6) ON CONFLICT (tag\_id, reading\_ts) DO NOTHING |
| 1306 | gateway\_ingest | sitelink-02 | 10.60.2.10 | 2026-07-06 06:00:17 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | INSERT INTO telemetry\_reading (tag\_id, reading\_ts, quality, value, gateway\_seq, is\_backfill) VALUES (\$1, \$2, \$3, \$4, \$5, \$6) ON CONFLICT (tag\_id, reading\_ts) DO NOTHING |
| 1414 | dispatch\_app | dispatch-worker | 10.20.4.12 | 2026-07-06 06:00:37 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | UPDATE dispatch\_queue SET heartbeat\_at = now(), status = \$1 WHERE queue\_id = \$2 |
| 1377 | ticket\_app | ticket-web | 10.20.4.12 | 2026-07-10 02:08:22 |   | 2026-07-10 14:05:19 | idle | ClientRead |   |   | SELECT \* FROM alarm\_event WHERE cleared\_at IS NULL ORDER BY severity, raised\_at |
| 1412 | dispatch\_app | dispatch-worker | 10.20.4.12 | 2026-07-06 06:00:36 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | UPDATE dispatch\_queue SET heartbeat\_at = now(), status = \$1 WHERE queue\_id = \$2 |
| 1333 | gateway\_ingest | sitelink-11 | 10.60.11.10 | 2026-07-06 06:00:26 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | INSERT INTO telemetry\_reading (tag\_id, reading\_ts, quality, value, gateway\_seq, is\_backfill) VALUES (\$1, \$2, \$3, \$4, \$5, \$6) ON CONFLICT (tag\_id, reading\_ts) DO NOTHING |
| 1309 | gateway\_ingest | sitelink-03 | 10.60.3.10 | 2026-07-06 06:00:18 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | INSERT INTO telemetry\_reading (tag\_id, reading\_ts, quality, value, gateway\_seq, is\_backfill) VALUES (\$1, \$2, \$3, \$4, \$5, \$6) ON CONFLICT (tag\_id, reading\_ts) DO NOTHING |
| 1353 | ticket\_app | ticket-web | 10.20.4.12 | 2026-07-10 01:23:22 |   | 2026-07-10 14:05:20 | idle | ClientRead |   |   | SELECT \* FROM alarm\_event WHERE cleared\_at IS NULL ORDER BY severity, raised\_at |
| 1349 | ticket\_app | ticket-web | 10.20.4.12 | 2026-07-10 09:25:22 | 2026-07-10 14:05:21 | 2026-07-10 14:05:20 | active |   |   | 668989393 | SELECT q.queue\_id, q.site\_code, q.bay, q.status, t.ticket\_no, t.lease\_name, c.name AS customer, d.full\_name AS driver, q.heartbeat\_at FROM dispatch\_queue q JOIN run\_ticket t ON t.ticket\_id = q.ticket\_id JOIN customer c ON c.customer\_id = t.customer\_id JOIN driver d ON d.driver\_id = t.driver\_id … |
| 1336 | gateway\_ingest | sitelink-12 | 10.60.12.10 | 2026-07-06 06:00:27 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | INSERT INTO telemetry\_reading (tag\_id, reading\_ts, quality, value, gateway\_seq, is\_backfill) VALUES (\$1, \$2, \$3, \$4, \$5, \$6) ON CONFLICT (tag\_id, reading\_ts) DO NOTHING |
| 30981 | postgres | psql |   | 2026-07-10 13:59:22 | 2026-07-10 14:05:22 | 2026-07-10 14:05:22 | active |   |   | 668989401 | select \* from pg\_stat\_activity |
| 1369 | ticket\_app | ticket-web | 10.20.4.12 | 2026-07-10 11:44:22 | 2026-07-10 14:05:21 | 2026-07-10 14:05:19 | active |   |   | 668989394 | SELECT q.queue\_id, q.site\_code, q.bay, q.status, t.ticket\_no, t.lease\_name, c.name AS customer, d.full\_name AS driver, q.heartbeat\_at FROM dispatch\_queue q JOIN run\_ticket t ON t.ticket\_id = q.ticket\_id JOIN customer c ON c.customer\_id = t.customer\_id JOIN driver d ON d.driver\_id = t.driver\_id … |
| 1373 | ticket\_app | ticket-web | 10.20.4.12 | 2026-07-10 02:05:22 |   | 2026-07-10 14:05:19 | idle | ClientRead |   |   | SELECT q.queue\_id, q.site\_code, q.bay, q.status, t.ticket\_no, t.lease\_name, c.name AS customer, d.full\_name AS driver, q.heartbeat\_at FROM dispatch\_queue q JOIN run\_ticket t ON t.ticket\_id = q.ticket\_id JOIN customer c ON c.customer\_id = t.customer\_id JOIN driver d ON d.driver\_id = t.driver\_id … |
| 1303 | gateway\_ingest | sitelink-01 | 10.60.1.10 | 2026-07-06 06:00:16 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | INSERT INTO telemetry\_reading (tag\_id, reading\_ts, quality, value, gateway\_seq, is\_backfill) VALUES (\$1, \$2, \$3, \$4, \$5, \$6) ON CONFLICT (tag\_id, reading\_ts) DO NOTHING |
| 1365 | ticket\_app | ticket-web | 10.20.4.12 | 2026-07-10 09:13:22 |   | 2026-07-10 14:05:20 | idle | ClientRead |   |   | SELECT \* FROM alarm\_event WHERE cleared\_at IS NULL ORDER BY severity, raised\_at |
| 2391 | rpt\_office | psqlODBC | 10.20.4.31 | 2026-07-06 07:41:02 | 2026-07-06 07:41:17 | 2026-07-06 07:41:18 | idle in transaction | ClientRead |   | 658888529 | fetch 100 in "SQL\_CUR000001D2A5B0C340" |
| 1357 | ticket\_app | ticket-web | 10.20.4.12 | 2026-07-10 12:12:22 |   | 2026-07-10 14:05:20 | idle | ClientRead |   |   | SELECT q.queue\_id, q.site\_code, q.bay, q.status, t.ticket\_no, t.lease\_name, c.name AS customer, d.full\_name AS driver, q.heartbeat\_at FROM dispatch\_queue q JOIN run\_ticket t ON t.ticket\_id = q.ticket\_id JOIN customer c ON c.customer\_id = t.customer\_id JOIN driver d ON d.driver\_id = t.driver\_id … |
| 1315 | gateway\_ingest | sitelink-05 | 10.60.5.10 | 2026-07-06 06:00:20 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | INSERT INTO telemetry\_reading (tag\_id, reading\_ts, quality, value, gateway\_seq, is\_backfill) VALUES (\$1, \$2, \$3, \$4, \$5, \$6) ON CONFLICT (tag\_id, reading\_ts) DO NOTHING |
| 2217 | rpt\_office | DBeaver 24.1.2 - SQLEditor &lt;Script-7.sql&gt; | 10.20.4.44 | 2026-07-06 06:52:03 | 2026-07-06 06:58:40 | 2026-07-06 07:02:11 | idle in transaction | ClientRead |   |   | SELECT site\_code, count(\*) FROM run\_ticket WHERE arrived\_at &gt;= '2026-06-28' GROUP BY site\_code |
| 1345 | ticket\_app | ticket-web | 10.20.4.12 | 2026-07-10 10:25:22 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | SELECT q.queue\_id, q.site\_code, q.bay, q.status, t.ticket\_no, t.lease\_name, c.name AS customer, d.full\_name AS driver, q.heartbeat\_at FROM dispatch\_queue q JOIN run\_ticket t ON t.ticket\_id = q.ticket\_id JOIN customer c ON c.customer\_id = t.customer\_id JOIN driver d ON d.driver\_id = t.driver\_id … |
| 1410 | dispatch\_app | dispatch-worker | 10.20.4.12 | 2026-07-06 06:00:35 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | LISTEN dispatch\_board |
| 1324 | gateway\_ingest | sitelink-08 | 10.60.8.10 | 2026-07-06 06:00:23 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | INSERT INTO telemetry\_reading (tag\_id, reading\_ts, quality, value, gateway\_seq, is\_backfill) VALUES (\$1, \$2, \$3, \$4, \$5, \$6) ON CONFLICT (tag\_id, reading\_ts) DO NOTHING |
| 1327 | gateway\_ingest | sitelink-09 | 10.60.9.10 | 2026-07-06 06:00:24 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | INSERT INTO telemetry\_reading (tag\_id, reading\_ts, quality, value, gateway\_seq, is\_backfill) VALUES (\$1, \$2, \$3, \$4, \$5, \$6) ON CONFLICT (tag\_id, reading\_ts) DO NOTHING |
| 1341 | ticket\_app | ticket-web | 10.20.4.12 | 2026-07-10 05:51:22 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | SELECT \* FROM alarm\_event WHERE cleared\_at IS NULL ORDER BY severity, raised\_at |
| 1318 | gateway\_ingest | sitelink-06 | 10.60.6.10 | 2026-07-06 06:00:21 |   | 2026-07-10 14:05:21 | idle | ClientRead |   |   | INSERT INTO telemetry\_reading (tag\_id, reading\_ts, quality, value, gateway\_seq, is\_backfill) VALUES (\$1, \$2, \$3, \$4, \$5, \$6) ON CONFLICT (tag\_id, reading\_ts) DO NOTHING |
| 1402 | ticket\_app | ticket-web | 10.20.4.12 | 2026-07-10 10:55:22 | 2026-07-10 14:05:21 | 2026-07-10 14:05:21 | idle in transaction | ClientRead | 668989400 |   | UPDATE run\_ticket SET gauge\_close\_in = \$1, net\_bbl = \$2, unloaded\_at = \$3, status = \$4 WHERE ticket\_id = \$5 |

**Sheet: daily\_rows**

| select reading\_ts::date, count(\*) from telemetry\_reading group by 1 order by 1 |   |
|---|---|
| reading\_date | rows |
| 1980-01-06 | 1846 |
| 2000-01-01 | 38 |
| 2025-10-01 | 2107520 |
| 2025-10-02 | 2108002 |
| 2025-10-03 | 2107315 |
| 2025-10-04 | 2107946 |
| 2025-10-05 | 2107202 |
| 2025-10-06 | 2107543 |
| 2025-10-07 | 2107760 |
| 2025-10-08 | 2107888 |
| 2025-10-09 | 2107131 |
| 2025-10-10 | 2107296 |
| 2025-10-11 | 2107653 |
| 2025-10-12 | 2107826 |
| 2025-10-13 | 2108148 |
| 2025-10-14 | 2107605 |
| 2025-10-15 | 2107397 |
| 2025-10-16 | 2107199 |
| 2025-10-17 | 2107543 |
| 2025-10-18 | 2107311 |
| 2025-10-19 | 2107787 |
| 2025-10-20 | 2107515 |
| 2025-10-21 | 2107704 |
| 2025-10-22 | 2107626 |
| 2025-10-23 | 2108155 |
| 2025-10-24 | 2107477 |
| 2025-10-25 | 2107869 |
| 2025-10-26 | 2108064 |
| 2025-10-27 | 2107421 |
| 2025-10-28 | 2107407 |
| 2025-10-29 | 2107644 |
| 2025-10-30 | 2107656 |
| 2025-10-31 | 2108108 |
| 2025-11-01 | 2108121 |
| 2025-11-02 | 2107777 |
| 2025-11-03 | 2107628 |
| 2025-11-04 | 2107735 |
| 2025-11-05 | 2107110 |
| 2025-11-06 | 2107535 |
| 2025-11-07 | 2108055 |
| 2025-11-08 | 2107213 |
| 2025-11-09 | 2107578 |
| 2025-11-10 | 2107732 |
| 2025-11-11 | 2107873 |
| 2025-11-12 | 2107710 |
| 2025-11-13 | 2107610 |
| 2025-11-14 | 2107176 |
| 2025-11-15 | 2108125 |
| 2025-11-16 | 2107210 |
| 2025-11-17 | 2107182 |
| 2025-11-18 | 2107345 |
| 2025-11-19 | 2107424 |
| 2025-11-20 | 2107569 |
| 2025-11-21 | 2107400 |
| 2025-11-22 | 2107713 |
| 2025-11-23 | 2107253 |
| 2025-11-24 | 2107735 |
| 2025-11-25 | 2107715 |

… (226 more rows in the original file)

**Sheet: misc**

| other things you asked for |   |
|---|---|
| view / setting | result |
| pg\_prepared\_xacts | 0 rows |
| pg\_replication\_slots | 0 rows |
| pg\_stat\_replication | 0 rows |
| pg\_database | swdpilot \| bist\_owner \| UTF8 \| en\_US.UTF-8 \| en\_US.UTF-8 |
| pg\_extension | plpgsql 1.0, pg\_stat\_statements 1.8 |
| server\_version | 13.22 |
| TimeZone | America/Chicago |
| uptime | 4 days 08:05 |

## tag\_register.csv

[Open the file](inputs/tag_register.csv) · CSV table, 71 KB

| tag\_id | site\_code | site\_name | parish | gateway\_ip | point\_code | description | units | scan\_s | status |
|---|---|---|---|---|---|---|---|---|---|
| 1001 | FR01 | Frierson SWD 1 | DeSoto | 10.60.1.10 | OIL\_TEMP | Pump gearbox oil temperature | degF | 60 | active |
| 1002 | FR01 | Frierson SWD 1 | DeSoto | 10.60.1.10 | RTU\_BATT | RTU battery voltage | V | 60 | active |
| 1003 | FR01 | Frierson SWD 1 | DeSoto | 10.60.1.10 | TK3\_LVL | Tank 3 level (skim oil) | in | 15 | active |
| 1004 | FR01 | Frierson SWD 1 | DeSoto | 10.60.1.10 | TK2\_LVL | Tank 2 level | in | 15 | active |
| 1005 | FR01 | Frierson SWD 1 | DeSoto | 10.60.1.10 | INJ\_RATE | Injection rate | bbl/h | 5 | active |
| 1006 | FR01 | Frierson SWD 1 | DeSoto | 10.60.1.10 | TK1\_LVL | Tank 1 level | in | 15 | active |
| 1007 | FR01 | Frierson SWD 1 | DeSoto | 10.60.1.10 | PMP\_VIB | Pump vibration | in/s | 5 | active |
| 1008 | FR01 | Frierson SWD 1 | DeSoto | 10.60.1.10 | VFD\_HZ | Pump drive speed | Hz | 5 | active |
| 1009 | FR01 | Frierson SWD 1 | DeSoto | 10.60.1.10 | CSG\_PRES | Annulus pressure, tubing x production casing | psig | 5 | active |
| 1010 | FR01 | Frierson SWD 1 | DeSoto | 10.60.1.10 | TUB\_PRES | Injection tubing pressure | psig | 5 | active |
| 1011 | FR01 | Frierson SWD 1 | DeSoto | 10.60.1.10 | PMP\_AMPS | Pump motor current | A | 5 | active |
| 1012 | FR01 | Frierson SWD 1 | DeSoto | 10.60.1.10 | INJ\_CUM | Cumulative injected volume | bbl | 5 | active |
| 1013 | FR01 | Frierson SWD 1 | DeSoto | 10.60.1.10 | PMP\_DISCH | Injection pump discharge pressure | psig | 5 | active |
| 1014 | FR01 | Frierson SWD 1 | DeSoto | 10.60.1.10 | PMP\_SUCT | Injection pump suction pressure | psig | 5 | active |
| 1015 | GC02 | Grand Cane SWD 1 | DeSoto | 10.60.2.10 | TK2\_LVL | Tank 2 level | in | 15 | active |
| 1016 | GC02 | Grand Cane SWD 1 | DeSoto | 10.60.2.10 | INJ\_CUM | Cumulative injected volume | bbl | 5 | active |
| 1017 | GC02 | Grand Cane SWD 1 | DeSoto | 10.60.2.10 | TUB\_PRES | Injection tubing pressure | psig | 5 | active |
| 1018 | GC02 | Grand Cane SWD 1 | DeSoto | 10.60.2.10 | PMP\_AMPS | Pump motor current | A | 5 | active |
| 1019 | GC02 | Grand Cane SWD 1 | DeSoto | 10.60.2.10 | VFD\_HZ | Pump drive speed | Hz | 5 | active |
| 1020 | GC02 | Grand Cane SWD 1 | DeSoto | 10.60.2.10 | INJ\_RATE | Injection rate | bbl/h | 5 | active |
| 1021 | GC02 | Grand Cane SWD 1 | DeSoto | 10.60.2.10 | RTU\_BATT | RTU battery voltage | V | 60 | active |
| 1022 | GC02 | Grand Cane SWD 1 | DeSoto | 10.60.2.10 | CSG\_PRES | Annulus pressure, tubing x production casing | psig | 5 | active |
| 1023 | GC02 | Grand Cane SWD 1 | DeSoto | 10.60.2.10 | PMP\_SUCT | Injection pump suction pressure | psig | 5 | active |
| 1024 | GC02 | Grand Cane SWD 1 | DeSoto | 10.60.2.10 | PMP\_DISCH | Injection pump discharge pressure | psig | 5 | active |
| 1025 | GC02 | Grand Cane SWD 1 | DeSoto | 10.60.2.10 | TK3\_LVL | Tank 3 level (skim oil) | in | 15 | active |
| 1026 | GC02 | Grand Cane SWD 1 | DeSoto | 10.60.2.10 | TK1\_LVL | Tank 1 level | in | 15 | active |
| 1027 | GC02 | Grand Cane SWD 1 | DeSoto | 10.60.2.10 | OIL\_TEMP | Pump gearbox oil temperature | degF | 60 | active |
| 1028 | GC02 | Grand Cane SWD 1 | DeSoto | 10.60.2.10 | PMP\_VIB | Pump vibration | in/s | 5 | active |
| 1029 | HO03 | Holly SWD 1 | DeSoto | 10.60.3.10 | PMP\_AMPS | Pump motor current | A | 5 | active |
| 1030 | HO03 | Holly SWD 1 | DeSoto | 10.60.3.10 | INJ\_RATE | Injection rate | bbl/h | 5 | active |
| 1031 | HO03 | Holly SWD 1 | DeSoto | 10.60.3.10 | OIL\_TEMP | Pump gearbox oil temperature | degF | 60 | active |
| 1032 | HO03 | Holly SWD 1 | DeSoto | 10.60.3.10 | INJ\_CUM | Cumulative injected volume | bbl | 5 | active |
| 1033 | HO03 | Holly SWD 1 | DeSoto | 10.60.3.10 | TK3\_LVL | Tank 3 level (skim oil) | in | 15 | active |
| 1034 | HO03 | Holly SWD 1 | DeSoto | 10.60.3.10 | TK3\_LVL | Tank 3 level (old float, replaced) | in | 15 | retired |
| 1035 | HO03 | Holly SWD 1 | DeSoto | 10.60.3.10 | TK1\_LVL | Tank 1 level | in | 15 | active |
| 1036 | HO03 | Holly SWD 1 | DeSoto | 10.60.3.10 | RTU\_BATT | RTU battery voltage | V | 60 | active |
| 1037 | HO03 | Holly SWD 1 | DeSoto | 10.60.3.10 | TUB\_PRES | Injection tubing pressure | psig | 5 | active |
| 1038 | HO03 | Holly SWD 1 | DeSoto | 10.60.3.10 | TK2\_LVL | Tank 2 level | in | 15 | active |
| 1039 | HO03 | Holly SWD 1 | DeSoto | 10.60.3.10 | ANN\_PRES | Tubing-casing annulus pressure | psig | 5 | active |
| 1040 | HO03 | Holly SWD 1 | DeSoto | 10.60.3.10 | PMP\_SUCT | Injection pump suction pressure | psig | 5 | active |
| 1041 | HO03 | Holly SWD 1 | DeSoto | 10.60.3.10 | PMP\_DISCH | Injection pump discharge pressure | psig | 5 | active |
| 1042 | HO03 | Holly SWD 1 | DeSoto | 10.60.3.10 | VFD\_HZ | Pump drive speed | Hz | 5 | active |
| 1043 | HO03 | Holly SWD 1 | DeSoto | 10.60.3.10 | PMP\_VIB | Pump vibration | in/s | 5 | active |
| 1044 | GL04 | Gloster SWD 1 | DeSoto | 10.60.4.10 | PMP\_DISCH | Injection pump discharge pressure | psig | 5 | active |
| 1045 | GL04 | Gloster SWD 1 | DeSoto | 10.60.4.10 | TK1\_LVL | Tank 1 level | in | 15 | active |
| 1046 | GL04 | Gloster SWD 1 | DeSoto | 10.60.4.10 | OIL\_TEMP | Pump gearbox oil temperature | degF | 60 | active |
| 1047 | GL04 | Gloster SWD 1 | DeSoto | 10.60.4.10 | PMP\_AMPS | Pump motor current | A | 5 | active |
| 1048 | GL04 | Gloster SWD 1 | DeSoto | 10.60.4.10 | TK3\_LVL | Tank 3 level (skim oil) | in | 15 | active |
| 1049 | GL04 | Gloster SWD 1 | DeSoto | 10.60.4.10 | RTU\_BATT | RTU battery voltage | V | 60 | active |
| 1050 | GL04 | Gloster SWD 1 | DeSoto | 10.60.4.10 | CSG\_PRES | Annulus pressure, tubing x production casing | psig | 5 | active |
| 1051 | GL04 | Gloster SWD 1 | DeSoto | 10.60.4.10 | INJ\_CUM | Cumulative injected volume | bbl | 5 | active |
| 1052 | GL04 | Gloster SWD 1 | DeSoto | 10.60.4.10 | TK2\_LVL | Tank 2 level | in | 15 | active |
| 1053 | GL04 | Gloster SWD 1 | DeSoto | 10.60.4.10 | VFD\_HZ | Pump drive speed | Hz | 5 | active |
| 1054 | GL04 | Gloster SWD 1 | DeSoto | 10.60.4.10 | PMP\_VIB | Pump vibration | in/s | 5 | active |
| 1055 | GL04 | Gloster SWD 1 | DeSoto | 10.60.4.10 | TUB\_PRES | Injection tubing pressure | psig | 5 | active |
| 1056 | GL04 | Gloster SWD 1 | DeSoto | 10.60.4.10 | INJ\_RATE | Injection rate | bbl/h | 5 | active |
| 1057 | GL04 | Gloster SWD 1 | DeSoto | 10.60.4.10 | PMP\_SUCT | Injection pump suction pressure | psig | 5 | active |
| 1058 | ST05 | Stonewall SWD 1 | DeSoto | 10.60.5.10 | INJ\_RATE | Injection rate | bbl/h | 5 | active |
| 1059 | ST05 | Stonewall SWD 1 | DeSoto | 10.60.5.10 | ANN\_PRES | Tubing-casing annulus pressure | psig | 5 | active |

… (741 more rows in the original file)
