# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG-2025-03\_app\_server\_move.docx

[Open the file](inputs/CHG-2025-03_app_server_move.docx) · Word document, 39 KB

LIMS app server move to lims-app1

| **Prepared by**        | Tyler Armstrong, 2 May 2025                                    |
|------------------------|----------------------------------------------------------------|
| **Approved by**        | Carlos Lawrence, 6 May 2025                                    |
| **Day of change**      | Sunday 18 May 2025, 14:00                                      |
| **LIMS down for**      | 2 h 45 min planned, 5 h at most                                |
| **Backup date**        | Sunday 1 June 2025                                             |
| **Working on the day** | Tyler Armstrong, Jamal Ivanova, Jonathan Bergstrom (lab check) |

#### 1. What we are doing and why

The LIMS web app and its worker move from the old app server (Ubuntu 16.04, 2016) to a new one, lims-app1 (Ubuntu 22.04). The old server gets no more security updates and the app cannot go past Django 2.2 on it. The database stays where it is. Nothing changes on the screen for the lab.

#### 2. How, and what we ruled out

We build the new server alongside the old one, test it against a copy of the database, then switch the web address over on a Sunday after the micro reads.

Upgrading the old server in place was ruled out. It takes two operating system upgrades in a row, each about 90 minutes, and there is no quick way back if the second one fails. Running both servers side by side for a week was ruled out because both workers would send the same certificates.

#### 3. Before the day

| **No.** | **Task**                                                                    | **Who**      | **By** | **Done** |
|---------|-----------------------------------------------------------------------------|--------------|--------|----------|
| 1       | Install the app on lims-app1 from the release tag. Run the test suite.      | Tyler        | 9 May  |          |
| 2       | Copy /etc/lims/lims.env. Change ALLOWED_HOSTS.                              | Tyler        | 9 May  |          |
| 3       | Move the TLS certificate and its renewal job.                               | Jamal        | 12 May |          |
| 4       | Drop the DNS lifetime for lims.reemscreeklab.lan from 1 hour to 5 minutes.  | Jamal        | 15 May |          |
| 5       | Full practice run against last night's database copy. Write down the times. | Tyler, Jamal | 15 May |          |
| 6       | Tell staff: email on Thursday, note on the receiving desk on Saturday.      | Keisha       | 15 May |          |

#### 4. On the day

[TABLE]

#### 5. Go or no-go, and going back

Tyler makes the call at 16:15. If the lab check is not clean by 18:15 we go back. That leaves 45 minutes to do it before the 5 hour limit at 19:00.

To go back: stop the app on lims-app1, point the DNS name at the old server, start the old app and worker there. About 20 minutes. Once staff have been let in on the new server, uploaded files would have to be copied back first.

#### 6. After

| **Task**                                                         | **Who** | **When** |
|------------------------------------------------------------------|---------|----------|
| Check that Monday's receiving and the 06:00 Metabase emails work | Tyler   | 19 May   |
| Check the state export file                                      | Joshua  | 19 May   |
| DNS lifetime back to 1 hour                                      | Jamal   | 23 May   |
| Shut down the old server, keep the disk image 90 days            | Jamal   | 18 June  |

#### 7. Phone numbers for the day

| **Who**            | **Mobile**   |
|--------------------|--------------|
| Tyler Armstrong    | 828-555-0142 |
| Jamal Ivanova      | 828-555-0117 |
| Jonathan Bergstrom | 828-555-0163 |
| Cheyenne Larson    | 828-555-0171 |
| Sven Collins       | 828-555-0128 |
| Carlos Lawrence    | 828-555-0105 |

#### 8. Approval

| **Approved** | Carlos Lawrence                                         |
|--------------|---------------------------------------------------------|
| **Date**     | 6 May 2025                                              |
| **Result**   | Done 18 May 2025. Back up at 16:40. Nothing to undo. TA |

## RE\_lims-db2\_is\_ready.eml

[Open the file](inputs/RE_lims-db2_is_ready.eml) · email, 2 KB

```
From: Jamal Ivanova <jivanova@reemscreeklab.com>
To: Sven Collins <scollins@reemscreeklab.com>
Cc: Tyler Armstrong <tarmstrong@reemscreeklab.com>
Date: Wed, 09 Dec 2026 16:41:08 -0500
Subject: RE: Is lims-db2 ready?

Sven, Tyler,

lims-db2 is built and patched. What Tyler needs for the plan:

- 10.20.1.24, Ubuntu 24.04, 8 cores, 32 GB RAM. /data is 800 GB with about 510
  free while trial C is still on it.
- PostgreSQL 17 from the Postgres repo, cluster 17/main on /data, checksums on,
  en_US.UTF-8. Config is as it came out of the package apart from
  listen_addresses and port. None of the lims-db1 settings are on it yet.
- The server clock is UTC, like the other new boxes. It can be changed.
- pg_hba.conf only has the local postgres line so far. The insurer's form asks
  if any passwords are still stored as md5, so I want scram-sha-256 on every
  line. The passwords can stay the same, they just need setting again on DB2
  so they get stored the new way. If something really can't do SCRAM, keep the
  md5 line to that one role and one machine and say so in the plan.
- The firewall (ufw) lets 10.20.1.22 and my laptop in on 5432 and nothing else.
  Give me the list of what else to open.
- The NAS share isn't mounted. The NAS only lets lims-db1 in at the moment, so
  I have to add DB2 there as well. No mail command on it yet either.
- DNS: lims-db is a CNAME to lims-db1 with a 1 hour lifetime.

lims-db1 keeps its name and address after the move. I would sooner not swap
IPs, we need both up for the 30 days.

PC driver installs take me about 20 minutes each and the user has to be off the
machine. The current psqlODBC works with the old server too, so those can go in
any time changes are allowed.

I leave on the 19th and am back at work Monday the 4th.

Jamal

-----Original Message-----
From: Sven Collins
Sent: Wednesday, December 9, 2026 2:15 PM
To: Jamal Ivanova
Cc: Tyler Armstrong
Subject: Is lims-db2 ready?

The meeting is tomorrow at 9 and I'd like to say the new server is up. Is it?
Tyler will be writing the plan, so send him whatever he needs about the new box.

Sven
```

## lab\_calendar\_dec-feb.xlsx

[Open the file](inputs/lab_calendar_dec-feb.xlsx) · Excel workbook, 9 KB

**Sheet: Calendar**

| Reems Creek Analytical - lab calendar, December 2026 to February 2027 |   |   |   |   |   |
|---|---|---|---|---|---|
| Kept by Keisha Hollis. Updated 9 Dec 2026 |   |   |   |   |   |
| Date | Receiving | LIMS in use by the lab | Sunday micro reads | LIMS changes allowed | What is on |
| 2026-12-10 | 07:00-17:00 | 06:00-20:00 |   | No | State monthly results due |
| 2026-12-11 | 07:00-17:00 | 06:00-20:00 |   | Yes |   |
| 2026-12-12 | 08:00-12:00 | 07:30-15:00 |   | Yes |   |
| 2026-12-13 | None | 09:00-13:00 | Jonathan | Yes |   |
| 2026-12-14 | 07:00-17:00 | 06:00-20:00 |   | Yes |   |
| 2026-12-15 | 07:00-17:00 | 06:00-20:00 |   | Yes |   |
| 2026-12-16 | 07:00-17:00 | 06:00-20:00 |   | Yes | Holiday lunch 12:00-14:00 |
| 2026-12-17 | 07:00-17:00 | 06:00-20:00 |   | Yes |   |
| 2026-12-18 | 07:00-17:00 | 06:00-20:00 |   | Yes |   |
| 2026-12-19 | 08:00-12:00 | 07:30-15:00 |   | Yes |   |
| 2026-12-20 | None | 09:00-13:00 | Cheyenne | Yes |   |
| 2026-12-21 | 07:00-17:00 | 06:00-20:00 |   | Yes |   |
| 2026-12-22 | 07:00-17:00 | 06:00-20:00 |   | Yes |   |
| 2026-12-23 | 07:00-17:00 | 06:00-20:00 |   | Yes |   |
| 2026-12-24 | 07:00-11:00 | 06:00-14:00 |   | Yes | Early close |
| 2026-12-25 | None | None |   | Yes | Closed |
| 2026-12-26 | None | 09:00-12:00 |   | Yes | No receiving, reads only |
| 2026-12-27 | None | 09:00-13:00 | Jonathan | Yes |   |
| 2026-12-28 | 07:00-17:00 | 06:00-20:00 |   | Yes |   |
| 2026-12-29 | 07:00-17:00 | 06:00-20:00 |   | Yes |   |
| 2026-12-30 | 07:00-17:00 | 06:00-20:00 |   | Yes |   |
| 2026-12-31 | 07:00-17:00 | 06:00-20:00 |   | No | Year-end invoicing |
| 2027-01-01 | None | None |   | No | Closed; Year-end invoicing |
| 2027-01-02 | None | 09:00-12:00 |   | No | No receiving, reads only; Year-end invoicing |
| 2027-01-03 | None | 09:00-13:00 | Cheyenne | No | Year-end invoicing |
| 2027-01-04 | 07:00-17:00 | 06:00-20:00 |   | No | Year-end invoicing, state monthly results |
| 2027-01-05 | 07:00-17:00 | 06:00-20:00 |   | No | Year-end invoicing, state monthly results |
| 2027-01-06 | 07:00-17:00 | 06:00-20:00 |   | No | State monthly results |
| 2027-01-07 | 07:00-17:00 | 06:00-20:00 |   | No | State monthly results |
| 2027-01-08 | 07:00-17:00 | 06:00-20:00 |   | No | State monthly results |
| 2027-01-09 | 08:00-12:00 | 07:30-15:00 |   | No | State monthly results |
| 2027-01-10 | None | 09:00-13:00 | Jonathan | No | State monthly results, due today |
| 2027-01-11 | 07:00-17:00 | 06:00-20:00 |   | Yes |   |
| 2027-01-12 | 07:00-17:00 | 06:00-20:00 |   | Yes |   |
| 2027-01-13 | 07:00-17:00 | 06:00-20:00 |   | Yes |   |
| 2027-01-14 | 07:00-17:00 | 06:00-20:00 |   | Yes |   |
| 2027-01-15 | 07:00-17:00 | 06:00-20:00 |   | Yes |   |
| 2027-01-16 | 08:00-12:00 | 07:30-15:00 |   | Yes |   |
| 2027-01-17 | None | 09:00-13:00 | Cheyenne | Yes |   |
| 2027-01-18 | None | None |   | Yes | MLK Day, closed |
| 2027-01-19 | 07:00-17:00 | 06:00-20:00 |   | Yes |   |
| 2027-01-20 | 07:00-17:00 | 06:00-20:00 |   | No | Audit prep |
| 2027-01-21 | 07:00-17:00 | 06:00-20:00 |   | No | Audit prep |
| 2027-01-22 | 07:00-17:00 | 06:00-20:00 |   | No | Audit prep |
| 2027-01-23 | 08:00-12:00 | 07:30-15:00 |   | No | Audit prep |
| 2027-01-24 | None | 09:00-13:00 | Jonathan | No | Audit prep |
| 2027-01-25 | 07:00-17:00 | 06:00-20:00 |   | No | Audit prep |
| 2027-01-26 | 07:00-17:00 | 06:00-20:00 |   | No | Accreditation auditors on site |
| 2027-01-27 | 07:00-17:00 | 06:00-20:00 |   | No | Accreditation auditors on site |
| 2027-01-28 | 07:00-17:00 | 06:00-20:00 |   | No | Accreditation auditors on site |
| 2027-01-29 | 07:00-17:00 | 06:00-20:00 |   | No | Month-end invoicing |
| 2027-01-30 | 08:00-12:00 | 07:30-15:00 |   | No | Month-end invoicing |
| 2027-01-31 | None | 09:00-13:00 | Cheyenne | No | Month-end invoicing |
| 2027-02-01 | 07:00-17:00 | 06:00-20:00 |   | No | Month-end invoicing |
| 2027-02-02 | 07:00-17:00 | 06:00-20:00 |   | No | Month-end invoicing |
| 2027-02-03 | 07:00-17:00 | 06:00-20:00 |   | No | Month-end invoicing |
| 2027-02-04 | 07:00-17:00 | 06:00-20:00 |   | No | State monthly results |

… (26 more rows in the original file)

**Sheet: Time off**

| Who | From | To | Note |
|---|---|---|---|
| Jamal Ivanova | 2026-12-19 | 2027-01-03 | Out of the country |
| Tyler Armstrong | 2026-12-24 | 2026-12-28 |   |
| Cheyenne Larson | 2026-12-28 | 2027-01-01 |   |
| Keisha Hollis | 2026-12-23 | 2026-12-27 |   |
| Jonathan Bergstrom | 2027-01-15 | 2027-01-18 | Back Tue |
| Tammy Tesfaye | 2027-01-22 | 2027-01-22 |   |
| Sven Collins | 2027-02-08 | 2027-02-09 | Conference, reachable |
| Cheyenne Larson | 2027-02-19 | 2027-02-21 |   |

## lims-db1\_config.txt

[Open the file](inputs/lims-db1_config.txt) · text, 2 KB

```
lims-db1 : PostgreSQL settings and access rules, copied off the box 10 Dec 2026, JI

===== settings =====
# /etc/postgresql/12/main/conf.d/lims.conf   (lims-db1)
# everything we changed from the packaged defaults. the main postgresql.conf is untouched.
# last edit 2024-02-11 JI

listen_addresses = '*'
port = 5432
max_connections = 200

# memory - sized for the old VM (16 GB)
shared_buffers = 4GB
effective_cache_size = 11GB
work_mem = 24MB
maintenance_work_mem = 1GB

# WAL
wal_level = replica
max_wal_size = 8GB
min_wal_size = 1GB
wal_keep_segments = 64                  # for base backups
checkpoint_completion_target = 0.9
archive_mode = off

# planner
random_page_cost = 1.2
jit = off                               # batch screen went from 0.3s to 4s with it on, 2020-06

# vacuum
autovacuum_max_workers = 4
autovacuum_vacuum_scale_factor = 0.05
vacuum_cleanup_index_scale_factor = 0.05   # raw_result, see 2021 ticket

# stats
shared_preload_libraries = 'pg_stat_statements'
pg_stat_statements.max = 5000
stats_temp_directory = '/run/postgresql/12-main.pg_stat_tmp'

# logging
log_min_duration_statement = 2000
log_line_prefix = '%m [%p] %q%u@%d %h '
log_lock_waits = on

# locale and time - the LIMS stores local time with no zone, so this matters
timezone = 'America/New_York'
log_timezone = 'America/New_York'
datestyle = 'iso, mdy'


===== access rules =====
# /etc/postgresql/12/main/pg_hba.conf   (lims-db1)
# TYPE  DATABASE   USER        ADDRESS            METHOD

local   all        postgres                       peer
local   all        all                            md5
host    all        all         127.0.0.1/32       md5
host    all        all         ::1/128            md5

# servers
host    all        all         10.20.1.0/24       md5
# lab bench
host    lims       instr_loader 10.20.3.0/24      md5
host    lims       temp_gw     10.20.3.40/32      md5
# office and receiving
host    lims       all         10.20.4.0/24       md5

# old label printer PC, gone 2022
#host   lims       all         10.20.4.60/32      trust

local   replication all                           peer
```

## lims-db1\_cron\_and\_scripts.txt

[Open the file](inputs/lims-db1_cron_and_scripts.txt) · text, 2 KB

```
lims-db1 : scheduled jobs and the scripts they run
copied off the box 10 Dec 2026, JI
(server clock on lims-db1 is US Eastern)

===== crontab -l -u postgres =====
# m  h  dom mon dow  command
30   1  *   *   *    /opt/lims/backup_lims.sh      >> /var/log/lims/backup.log 2>&1
*/5  *  *   *   *    /opt/lims/check_pg.sh
15   5  *   *   *    /opt/lims/purge_orphan_pdfs.sh >> /var/log/lims/purge.log 2>&1
45   5  *   *   0    /usr/lib/postgresql/12/bin/vacuumdb --analyze -d lims -q
0    6  1   *   *    psql -q -d lims -f /opt/lims/month_summary.sql
0    4  1   12  *    /opt/lims/add_raw_partition.sh

===== /opt/lims/backup_lims.sh =====
#!/bin/bash
# nightly dump to the NAS, keep 14
set -e
DEST=/mnt/nas/pgbackup
F=$DEST/lims_$(date +%F).dump
/usr/lib/postgresql/12/bin/pg_dump -Fc -U backup -h localhost -f "$F.part" lims
mv "$F.part" "$F"
find $DEST -name 'lims_*.dump' -mtime +14 -delete
echo "$(date '+%F %T') ok $(du -h "$F" | cut -f1)"

# last three lines of backup.log
# 2026-12-08 04:38:51 ok 63G
# 2026-12-09 04:39:20 ok 63G
# 2026-12-10 04:39:07 ok 63G

===== /opt/lims/check_pg.sh =====
#!/bin/bash
# feeds the dashboard on the office screen, emails if the DB does not answer
OUT=/mnt/nas/status/lims_db.txt
export PGPASSFILE=/var/lib/postgresql/.pgpass
psql -h localhost -U monitor -d lims -At -F, > $OUT.tmp <<'SQL' || mail -s "LIMS DB not answering" it@reemscreeklab.com < /dev/null
select 'conns', count(*) from pg_stat_activity;
select 'size_mb', pg_database_size('lims')/1048576;
select 'slow', left(query,60), calls, round(mean_time::numeric,1)
  from pg_stat_statements order by total_time desc limit 5;
SQL
mv $OUT.tmp $OUT

===== /opt/lims/purge_orphan_pdfs.sh =====
#!/bin/bash
# drops certificate PDFs that no row points at any more
/usr/lib/postgresql/12/bin/vacuumlo -v lims

===== /opt/lims/month_summary.sql =====
insert into month_summary_log (run_at) values (now());
refresh materialized view mv_month_counts;

===== /opt/lims/add_raw_partition.sh =====
#!/bin/bash
# makes next year's raw_result partition. ran OK 2026-12-01 for 2027
Y=$(( $(date +%Y) + 1 ))
psql -q -d lims -c "create table if not exists raw_result_$Y partition of raw_result for values from ('$Y-01-01') to ('$((Y+1))-01-01')"
```

## lims-db1\_inventory.txt

[Open the file](inputs/lims-db1_inventory.txt) · text, 9 KB

```
lims-db1 : what is in the LIMS database
collected Thu 10 Dec 2026 07:12, jivanova, from lims-db1 (read only)

$ lsb_release -ds ; ldd --version | head -1
Ubuntu 18.04.6 LTS
ldd (Ubuntu GLIBC 2.27-3ubuntu1.6) 2.27

$ psql -h localhost -U jivanova lims
psql (12.22)

lims=# select version();
PostgreSQL 12.22 on x86_64-pc-linux-gnu, compiled by gcc (Ubuntu 7.5.0-3ubuntu1~18.04) 7.5.0, 64-bit

lims=# \l lims
 Name |   Owner    | Encoding |   Collate   |    Ctype
------+------------+----------+-------------+-------------
 lims | lims_owner | UTF8     | en_US.UTF-8 | en_US.UTF-8
(1 row)

lims=# select pg_size_pretty(pg_database_size('lims'));
 221 GB

-- tables. counters are since stats reset 2026-01-02 06:10
-- last_write comes from the app (max modified_at), '-' = nothing this year
       table       | total_mb | index_mb | rows_est |   ins    |  upd   |  del   | last_write
-------------------+----------+----------+----------+----------+--------+--------+------------
 raw_result_2025   |    24166 |     9885 | 43099871 |        0 |   1284 |      0 | 2026-11-24
 raw_result_2026   |    23654 |     9564 | 42604414 | 42604414 |  40112 |      0 | 2026-12-10
 raw_result_2024   |    23450 |     9218 | 42417968 |        0 |      0 |      0 | -
 raw_result_2023   |    20070 |     7930 | 37108867 |        0 |      0 |      0 | -
 raw_result_2022   |    18227 |     6834 | 32741479 |        0 |      0 |      0 | -
 raw_result_2021   |    16282 |     6301 | 29960652 |        0 |      0 |      0 | -
 raw_result_2019   |    14950 |     5554 | 27083923 |        0 |      0 |      0 | -
 raw_result_2018   |    13824 |     5147 | 25117468 |        0 |      0 |      0 | -
 raw_result_2020   |    13312 |     4963 | 23784137 |        0 |      0 |      0 | -
 raw_result_2017   |    12390 |     4850 | 22385087 |        0 |      0 |      0 | -
 raw_result_2016   |    10650 |     4218 | 19013168 |        0 |      0 |      0 | -
 raw_result_2015   |     8397 |     3216 | 15038990 |        0 |      0 |      0 | -
 audit_trail       |     5325 |     2013 | 38116420 |  4410213 |      0 |      0 | 2026-12-10
 result            |     4710 |     1493 | 21344871 |  2388140 | 310552 |      0 | 2026-12-10
 temp_reading      |     1946 |      587 | 16204377 |  1472180 |      0 |      0 | 2026-12-10
 qc_point          |     1434 |      502 |  6930118 |   702355 |   1870 |     12 | 2026-12-10
 sample            |     1331 |      475 |  1288406 |   121960 | 402117 |     38 | 2026-12-10
 test_request      |      922 |      299 |  4017733 |   388214 | 401006 |    211 | 2026-12-10
 import_log        |      614 |      212 |  5511902 |   641077 |      0 |      0 | 2026-12-10
 invoice_line      |      318 |       91 |  1402266 |   130718 |   9044 |     17 | 2026-12-10
 batch             |       96 |       29 |   402871 |    39556 |  78210 |      3 | 2026-12-10
 instrument_event  |       77 |       27 |   611209 |    58804 |      0 |      0 | 2026-12-10
 coa_document      |       41 |       12 |    94118 |     9023 |      0 |      0 | 2026-12-10
 tmp_import_gc2    |       12 |        5 |    90114 |        0 |      0 |      0 | -
 client            |        6 |        2 |     3127 |      166 |    702 |      0 | 2026-12-09
 method_limit      |        3 |        1 |     9844 |      212 |    388 |      0 | 2026-11-18
 label_queue       |        2 |        1 |      188 |   120344 | 120344 | 120301 | 2026-12-10
 analyte           |        1 |        0 |      412 |        3 |      9 |      0 | 2026-10-06
 holiday_old       |        1 |        0 |       61 |        0 |      0 |      0 | -
 month_summary_log |        1 |        0 |       83 |       12 |      0 |      0 | 2026-12-01
 raw_result_2027   |        0 |        0 |        0 |        0 |      0 |      0 | -
(31 rows)

lims=# \d+ raw_result
                         Partitioned table "public.raw_result"
    Column    |            Type             | Collation | Nullable |   Default
--------------+-----------------------------+-----------+----------+-------------
 run_uid      | uuid                        |           | not null |
 acquired_at  | timestamp without time zone |           | not null |
 sample_no    | text                        |           | not null |
 analyte_code | text                        |           | not null |
 instrument   | text                        |           | not null |
 batch_no     | text                        |           |          |
 reading      | double precision            |           |          |
 flags        | text                        |           |          |
 peak_data    | jsonb                       |           |          |
 loaded_at    | timestamp without time zone |           | not null | now()
 modified_at  | timestamp without time zone |           |          |
Partition key: RANGE (acquired_at)
Indexes:
    "raw_result_pkey" PRIMARY KEY, btree (run_uid, acquired_at)
    "raw_result_analyte_code_idx" btree (analyte_code)
    "raw_result_batch_no_idx" btree (batch_no)
    "raw_result_instrument_acquired_at_idx" btree (instrument, acquired_at)
    "raw_result_sample_no_idx" btree (sample_no)
Partitions: raw_result_2015 FOR VALUES FROM ('2015-01-01 00:00:00') TO ('2016-01-01 00:00:00'),
            raw_result_2016 FOR VALUES FROM ('2016-01-01 00:00:00') TO ('2017-01-01 00:00:00'),
            raw_result_2017 FOR VALUES FROM ('2017-01-01 00:00:00') TO ('2018-01-01 00:00:00'),
            raw_result_2018 FOR VALUES FROM ('2018-01-01 00:00:00') TO ('2019-01-01 00:00:00'),
            raw_result_2019 FOR VALUES FROM ('2019-01-01 00:00:00') TO ('2020-01-01 00:00:00'),
            raw_result_2020 FOR VALUES FROM ('2020-01-01 00:00:00') TO ('2021-01-01 00:00:00'),
            raw_result_2021 FOR VALUES FROM ('2021-01-01 00:00:00') TO ('2022-01-01 00:00:00'),
            raw_result_2022 FOR VALUES FROM ('2022-01-01 00:00:00') TO ('2023-01-01 00:00:00'),
            raw_result_2023 FOR VALUES FROM ('2023-01-01 00:00:00') TO ('2024-01-01 00:00:00'),
            raw_result_2024 FOR VALUES FROM ('2024-01-01 00:00:00') TO ('2025-01-01 00:00:00'),
            raw_result_2025 FOR VALUES FROM ('2025-01-01 00:00:00') TO ('2026-01-01 00:00:00'),
            raw_result_2026 FOR VALUES FROM ('2026-01-01 00:00:00') TO ('2027-01-01 00:00:00'),
            raw_result_2027 FOR VALUES FROM ('2027-01-01 00:00:00') TO ('2028-01-01 00:00:00')

-- no foreign keys in or out of raw_result (dropped in 2019 to speed up loading)

-- tables with no primary key
      table
------------------
 holiday_old
 import_log
 instrument_event
 label_queue
 tmp_import_gc2
(5 rows)

-- one materialized view: mv_month_counts (4 MB), refreshed by cron
-- no per-database or per-role settings (\drds is empty)

-- large objects (the issued certificate PDFs, pointed at by coa_document.pdf_oid)
lims=# select count(*) from pg_largeobject_metadata;
 93871

lims=# select pg_size_pretty(pg_total_relation_size('pg_largeobject'));
 9626 MB

lims=# \dx
        Name        | Version |   Schema   |                            Description
--------------------+---------+------------+-------------------------------------------------------------------
 adminpack          | 2.0     | pg_catalog | administrative functions for PostgreSQL
 citext             | 1.6     | public     | data type for case-insensitive character strings
 pg_stat_statements | 1.7     | public     | track execution statistics of all SQL statements executed
 pg_trgm            | 1.4     | public     | text similarity measurement and index searching based on trigrams
 pgcrypto           | 1.3     | public     | cryptographic functions
 plpgsql            | 1.0     | pg_catalog | PL/pgSQL procedural language
 tablefunc          | 1.0     | public     | functions that manipulate whole tables, including crosstab
(7 rows)

-- our own aggregates, and what uses them
lims=# \da public.array_accum
 public | array_accum | anyarray | anyelement |

CREATE AGGREGATE public.array_accum(anyelement) (
    SFUNC = array_append,
    STYPE = anyarray,
    INITCOND = '{}'
);

lims=# \d+ v_batch_analytes
View definition:
 SELECT tr.batch_no,
    array_accum(DISTINCT tr.analyte_code) AS analytes
   FROM test_request tr
  GROUP BY tr.batch_no;

-- nothing else depends on array_accum. the app reads v_batch_analytes for the batch screen.

-- sequences: 24. triggers: 6 (all audit_trail). plpgsql functions: 31. no plpython.

-- indexes with at least one text/citext/varchar column: 111 (52 on raw_result partitions)

-- roles. pw = first characters of the stored password in pg_authid
   rolname    | super | login |  pw |                comment
--------------+-------+-------+-----+---------------------------------------
 backup       | t     | t     | md5 | nightly dump
 bottle_app   | f     | t     | md5 | Access front end
 instr_loader | f     | t     | md5 | instrument importers
 jivanova     | t     | t     | md5 |
 lims_app     | f     | t     | md5 | web app and worker
 lims_owner   | f     | t     | md5 | owns every table, used for migrations
 lims_read    | f     | f     | -   | group
 metabase     | f     | t     | md5 |
 monitor      | f     | t     | md5 | check_pg.sh
 postgres     | t     | t     | -   | local peer only
 qbsync       | f     | t     | md5 | QuickBooks sync
 report_ro    | f     | t     | md5 | Excel
 tarmstrong   | f     | t     | md5 |
 temp_gw      | f     | t     | md5 | temperature gateway
(14 rows)
```

## lims\_db\_connections.xlsx

[Open the file](inputs/lims_db_connections.xlsx) · Excel workbook, 8 KB

**Sheet: Connections**

| What connects to the LIMS database |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| From 30 days of connection logs on lims-db1, then checked at each machine. J. Ivanova, 8 Dec 2026 |   |   |   |   |   |   |   |   |   |   |
| No. | Client | Machine | IP | Who uses it | DB role | Driver | Server address it uses | Where that is set | When it runs | Notes |
| C01 | LIMS web app | lims-app1 | 10.20.1.22 | Everyone | lims\_app | psycopg2-binary 2.9.9 (Django 4.2) | lims-db | /etc/lims/lims.env | All day, every day | systemd: lims-web. Has a maintenance page: touch /etc/lims/maintenance |
| C02 | LIMS worker | lims-app1 | 10.20.1.22 | - | lims\_app | psycopg2-binary 2.9.9 | lims-db | /etc/lims/lims.env | All day, every day | systemd: lims-worker. Certificates, emails, imports from the web side. Stop it after the queue is empty |
| C03 | State results export | lims-app1 | 10.20.1.22 | Joshua | lims\_app | psql 14 | lims-db | /opt/lims/export\_state.sh and .pgpass | Cron, daily 23:00 | Writes the file only. Joshua uploads it by hand each month |
| C04 | Metabase | lims-app1 (docker) | 10.20.1.22 | Carlos, Keisha | metabase | PostgreSQL JDBC 42.7 | lims-db1 | Metabase admin page, Databases | On demand. Emails Mon 06:00 |   |
| C05 | ICP-MS importer | BENCH-ICP1 | 10.20.3.31 | Metals | instr\_loader | Npgsql 4.1.9 | 10.20.1.21 | C:\\LimsImport\\appsettings.json | Windows service, 24/7 | Our program. Leaves files in the folder if the database is away and picks them up later |
| C06 | GC importer | BENCH-GC1 | 10.20.3.32 | Organics | instr\_loader | psycopg2-binary 2.8.6 | lims-db | C:\\LimsImport\\config.ini | Scheduled task, every 10 min | Our program. Same, files wait |
| C07 | IC importer | BENCH-IC1 | 10.20.3.33 | Wet chem | instr\_loader | psycopg2-binary 2.8.6 | lims-db | C:\\LimsImport\\config.ini | Scheduled task, every 10 min | Our program. Same, files wait |
| C08 | Temperature gateway | TEMPGW | 10.20.3.40 | Joshua | temp\_gw | libpq 9.6, inside vendor firmware 3.8 | 10.20.1.21 | Gateway web page, Output tab | 24/7, every 5 min | Sealed box, 22 probes. Holds 12 h of readings, then overwrites. Vendor: newer libpq comes with firmware 4, due mid 2027 |
| C09 | Bottles and Labels (Access) | RCV-01 | 10.20.4.11 | Receiving | bottle\_app | psqlODBC 09.03.0400, 32-bit | lims-db | System DSN LIMS32 | Mon to Sat |   |
| C10 | Bottles and Labels (Access) | RCV-02 | 10.20.4.12 | Receiving | bottle\_app | psqlODBC 09.03.0400, 32-bit | lims-db | System DSN LIMS32 | Mon to Sat |   |
| C11 | Bottles and Labels (Access) | PREP-01 | 10.20.4.15 | Sample prep | bottle\_app | psqlODBC 13.02.0000, 32-bit | lims-db | System DSN LIMS32 | Mon to Fri | PC replaced 2024 |
| C12 | QC charts (Excel) | QC-01 | 10.20.4.21 | Joshua | report\_ro | psqlODBC 09.03.0400, 64-bit | 10.20.1.21 | System DSN LIMS64 | On demand |   |
| C13 | QC charts (Excel) | QC-02 | 10.20.4.22 | Jonathan | report\_ro | psqlODBC 09.03.0400, 64-bit | lims-db | System DSN LIMS64 | On demand |   |
| C14 | Turnaround report (Excel) | OFF-03 | 10.20.4.30 | Keisha | report\_ro | psqlODBC 16.00.0000, 64-bit | lims-db | System DSN LIMS64 | Mondays |   |
| C15 | QuickBooks sync | ACCT-01 | 10.20.4.41 | Tammy | qbsync | psqlODBC 12.02.0000, 32-bit | lims-db1 | System DSN LIMSQB | Mon to Fri 21:00 | Pulls new invoice lines. Catches up by itself if a night is missed |
| C16 | DBeaver | TYLER-LT | 10.20.4.51 | Tyler | tarmstrong, lims\_owner | PostgreSQL JDBC 42.7 | lims-db1 | Saved connection | On demand |   |
| C17 | pgAdmin, psql | JAMAL-LT | 10.20.4.52 | Jamal | jivanova | pgAdmin 4 v8, psql 16 | lims-db1 | Saved connection | On demand |   |
| C18 | Backup, checks, clean-up | lims-db1 itself | localhost | - | backup, monitor, postgres | PG12 tools | localhost | See the cron file | See the cron file | These live on the database server |
| lims-db is an internal DNS alias. Today it points to lims-db1 (10.20.1.21). |   |   |   |   |   |   |   |   |   |   |
| lims-db2 is 10.20.1.24. |   |   |   |   |   |   |   |   |   |   |
| Service passwords are in the vault under LIMS / database. |   |   |   |   |   |   |   |   |   |   |

## trial\_runs\_nov-dec.txt

[Open the file](inputs/trial_runs_nov-dec.txt) · text, 4 KB

```
LIMS database move - trial runs
Jamal Ivanova. All runs onto lims-db2, pulling from the live lims-db1 over the
server LAN. Nothing on lims-db1 was changed. Times are wall clock, h:mm.
"DB2" = lims-db2. PG17 tools used everywhere (/usr/lib/postgresql/17/bin).
Globals first each time:
   pg_dumpall -h lims-db1 -U backup --globals-only > globals.sql ; psql -f globals.sql


==== TRIAL A - dump everything, restore everything ==== Sat 14 Nov 2026

  13:05  pg_dump -h lims-db1 -U backup -d lims -Fd -j4 -f /data/dump/a
  15:57  done                                                        2:52
  15:58  createdb -O lims_owner lims_trial_a
         pg_restore -d lims_trial_a -j4 /data/dump/a
  23:36  done                                                        7:38
  23:36  vacuumdb --analyze-only -j4 -d lims_trial_a
  00:10  done                                                        0:34

  -j6 and -j8 on the restore were no faster, the disk is the limit.

  pg_restore finished with "errors ignored on restore: 7". They were:

  ERROR:  extension "adminpack" is not available
  ERROR:  extension "adminpack" does not exist
     (create, then its comment)
  ERROR:  function array_append(anyarray, anyelement) does not exist
     Command was: CREATE AGGREGATE public.array_accum(anyelement) ( SFUNC = array_append, ...
  ERROR:  aggregate public.array_accum(anyelement) does not exist
     (its owner)
  ERROR:  function public.array_accum(text) does not exist
     Command was: CREATE VIEW public.v_batch_analytes AS ...
  ERROR:  relation "public.v_batch_analytes" does not exist
     (x2, its owner and its grant)

  Nothing has used adminpack since the old pgAdmin.
  Row counts matched on every table. Large object count matched.


==== TRIAL B - copy the data directory, pg_upgrade ==== Sat 21 Nov 2026

  Had to put the PG12 packages on DB2 for this, from the Postgres archive repo.
  Took them off again after.

  pg_basebackup from lims-db1                                        2:05
  pg_upgrade --check stopped three times:
     - checksums: DB2's cluster has them on, lims-db1's is off. Made a
       scratch 17 cluster with them off to get past it.
     - adminpack
     - array_accum
     Dropped the last two from the copy and went on.
  pg_upgrade --link                                                  0:06
  pg_amcheck: 11 text indexes out of order. Sort order changed between
     the two Ubuntus (glibc 2.27 -> 2.39). Any of the 111 could be wrong.
  reindexdb -j4, the 111 text indexes                                5:46
  vacuumdb --analyze-only -j4                                        0:34

  The base copy could be run ahead as a standby and kept in step, so call
  the 2:05 about 0:10 on the day for the final stop and catch up.


==== TRIAL C - old years ahead, the rest on the day ==== Sat 5 Dec 2026

  raw_result 2015 to 2024 does not change any more. Analysts can still
  re-integrate 2025, so 2025 stays with the rest.

  AHEAD (LIMS in use as normal, nobody noticed)
  pg_dump -h lims-db1 -U backup -d lims -Fd -j4 \
     -t 'public.raw_result_201[5-9]' -t 'public.raw_result_202[0-4]' \
     -f /data/dump/c_old                                             1:54
  createdb -O lims_owner lims_trial_c
  pg_restore -d lims_trial_c -j4 /data/dump/c_old                    5:06
     errors ignored on restore: 60. All of them ATTACH PARTITION for the ten
     tables and their five indexes each, because the parent is not there yet.

  ON THE DAY (pretend)
  pg_dump -h lims-db1 -U backup -d lims -Fd -j4 \
     -T 'public.raw_result_201[5-9]' -T 'public.raw_result_202[0-4]' \
     -f /data/dump/c_live                                            0:58
  pg_restore -d lims_trial_c -j4 /data/dump/c_live                   2:24
     same 7 errors as trial A, no others. Large objects came across.
  alter table raw_result attach partition ... x10                    0:38
     It reads each old table end to end to check the dates.
     The indexes hooked themselves up, nothing rebuilt.
  vacuumdb --analyze-only, live tables, then ANALYZE raw_result      0:12

  Row counts matched, all 13 years.


Not tried: logical replication.

Left on DB2: lims_trial_c. A and B are gone. Drop C whenever.
```
