# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT-PR-04\_Change\_Procedure\_rev5.docx

[Open the file](inputs/IT-PR-04_Change_Procedure_rev5.docx) · Word document, 39 KB

| **Document** | **Revision** | **Effective** | **Owner**                                         |
|--------------|--------------|---------------|---------------------------------------------------|
| IT-PR-04     | 5            | 2 March 2026  | Winona Carter, Director of Information Technology |

#### 1. Purpose and scope

1.1 This procedure covers planned changes to production servers, databases and network equipment at the Toland Street terminal and the Sacramento site.

1.2 Emergency repairs are covered by IT-PR-06.

#### 2. Tiers

| **Tier** | **Systems**                                                                                           | **Standard window**                            |
|----------|-------------------------------------------------------------------------------------------------------|------------------------------------------------|
| 1        | Order desk, customer portal, warehouse scanners, EDI and the databases behind them (pgprd01, pgprd02) | Saturday 16:00 to 22:00                        |
| 2        | Finance, reporting, off-site standby (pgdr01)                                                         | Any evening after 19:00, or Sunday             |
| 3        | Office systems, staging                                                                               | Working hours, with notice to the service desk |

2.1 The last trucks are back by 14:00 on Saturday. The customer portal and EDI must be open again by 22:00, when hospital and hotel customers begin to send Monday orders.

2.2 Work that does not stop or slow a running Tier 1 service, such as installing packages beside the running version, may be done in the week before the window. It is listed in the runbook with its date.

#### 3. Approval

3.1 The runbook for a Tier 1 change goes to the Change Board at least five working days before the window. The Board meets on Tuesdays at 10:00.

3.2 The Board is the Director of Information Technology, the Vice President of Operations and the Applications Manager.

#### 4. The runbook

4.1 A Tier 1 runbook is written so that the second administrator can carry it out without the change lead. Commands are given in full, with the host and the account they are run under and the result to expect.

4.2 It contains:

- what is changing and why, with the systems and people affected

- work to be done before the day

- the steps in the window, numbered, each with the person responsible, planned start, planned duration and how the step is confirmed

- the go / no-go point and what must be true to proceed

- the backout plan, in the same detail as the steps, with the latest time it can begin

- checks before release, and follow-up in the days after

- notices to be sent, to whom and when

- a record page for actual times and signatures

#### 5. Time

5.1 Durations come from a rehearsal or from an earlier change. The plan adds 25 per cent to every one of them. Work that runs in the background beside other steps is shown but not added to the total.

5.2 The planned release, with the 25 per cent included, must fall inside the window.

#### 6. Backout

6.1 Up to the go / no-go point, the plan must allow the previous version to be back in service by the end of the window. The latest backout start is worked out with the same 25 per cent.

6.2 Where a step makes the planned backout impossible, it is marked as the point of no return. It is not started without the spoken approval of the Director of Information Technology and the Vice President of Operations, recorded with the time.

6.3 A backup of the previous version, finished after the applications have stopped, is taken before the first step that alters the database software or its files.

#### 7. Release

7.1 A Tier 1 database is not released to users until (a) the application checks have been passed, (b) at least one on-site standby is streaming and caught up, and (c) a full backup of the new version has been started.

7.2 The off-site standby may follow. It must be back within 48 hours of release.

#### 8. After the change

8.1 Performance is compared with the latest baseline over the first full business day. The ten statements with the highest total time in the baseline are checked by mean time. A statement more than 20 per cent slower than its baseline is logged as an incident and worked on the same day.

8.2 The files and packages of the previous version are removed from the changed servers no sooner than seven days after release, as a separate step with its own date.

8.3 Scripts, scheduled jobs and the inventory are brought up to date before the change is closed.

#### 9. Notices

| **When**                                                 | **To**                                              | **By**                                          |
|----------------------------------------------------------|-----------------------------------------------------|-------------------------------------------------|
| Five working days before                                 | All department managers                             | Service Desk Lead                               |
| The day before, 10:00                                    | Order desk, night warehouse, finance, EDI customers | Service Desk Lead                               |
| Start and end of the window, and at any backout decision | Same, and the status page                           | Service Desk Lead, on word from the change lead |

#### Revision history

| **Rev.** | **Date**         | **Change**                                            |
|----------|------------------|-------------------------------------------------------|
| 5        | 2 March 2026     | Section 7: standby and backup required before release |
| 4        | 9 September 2024 | Window moved from Sunday to Saturday                  |
| 3        | 14 February 2023 | Section 5: 25 per cent added to durations             |

## perf\_baseline\_pgprd01\_2026-08-03.xlsx

[Open the file](inputs/perf_baseline_pgprd01_2026-08-03.xlsx) · Excel workbook, 10 KB

**Sheet: Top statements**

| pg\_stat\_statements, pgprd01, all databases: Monday 27 July 05:00 to Monday 3 August 05:00, 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Rank by total time | application\_name | Calls | Total time (min) | Mean time (ms) | Rows per call | Shared blocks hit per call | Shared blocks read per call | Statement |
| 1 | orddesk | 241800 | 155.7 | 38.63 | 96.2 | 418 | 31.5 | SELECT ol.\* FROM order\_line ol WHERE ol.order\_id IN (\$1 /\*, ... \*/) ORDER BY ol.order\_id, ol.line\_no |
| 2 | wmsd | 684300 | 130.2 | 11.42 | 8.1 | 212 | 9.4 | SELECT l.lot\_id, l.qty\_on\_hand, l.expires\_on FROM warehouse.lot l WHERE l.item\_id = ANY(\$1) AND l.location\_id = ANY(\$2) AND l.qty\_on\_hand &gt; \$3 |
| 3 | pg\_cron | 672 | 81.9 | 7315.2 | 0 | 1184000 | 2040 | REFRESH MATERIALIZED VIEW CONCURRENTLY sales.mv\_net\_price |
| 4 | wmsd | 10080 | 69.3 | 412.35 | 12400 | 64800 | 22 | INSERT INTO warehouse.inventory\_snapshot SELECT now(), location\_id, item\_id, lot\_id, qty\_on\_hand FROM warehouse.lot WHERE qty\_on\_hand &gt; \$1 |
| 5 | pg\_cron | 6 | 51.2 | 512430 | 0 | 9418000 | 1276000 | CALL sales.build\_route\_costing(\$1) |
| 6 | orddesk | 64600 | 21.4 | 19.88 | 26 | 870 | 31 | SELECT o.order\_id, o.ship\_date, o.status, c.name FROM order\_header o JOIN customer c USING (customer\_id) WHERE o.ship\_date = \$1 AND o.route\_id = \$2 ORDER BY o.stop\_no |
| 7 | wmsd | 1127900 | 17.7 | 0.94 | 1 | 11 | 0.4 | INSERT INTO warehouse.scan\_event (order\_line\_id, lot\_id, qty, picker\_id, scanned\_at) VALUES (\$1,\$2,\$3,\$4,\$5) |
| 8 | orddesk | 139100 | 17.1 | 7.36 | 18 | 640 | 3 | SELECT i.item\_id, i.description FROM item i WHERE unaccent(i.description) ILIKE \$1 ORDER BY i.description LIMIT \$2 |
| 9 | orddesk | 182500 | 14.1 | 4.63 | 31.4 | 96 | 1.9 | SELECT np.item\_id, np.net\_price FROM mv\_net\_price np WHERE np.customer\_id = \$1 AND np.item\_id = ANY(\$2) |
| 10 | wmsd | 438800 | 12.5 | 1.71 | 1 | 9 | 0.3 | UPDATE warehouse.lot SET qty\_on\_hand = qty\_on\_hand - \$1 WHERE lot\_id = \$2 |
| 11 | wmsd | 8400 | 10.4 | 74.3 | 41 | 58 | 44 | SELECT m.\* FROM warehouse.lot\_movement m WHERE m.lot\_id = \$1 ORDER BY m.moved\_at |
| 12 | edigw | 120900 | 4.9 | 2.44 | 0.4 | 14 | 0 | SELECT \* FROM edi\_inbound WHERE processed\_at IS NULL ORDER BY received\_at LIMIT \$1 |
| 13 | orddesk | 214700 | 3 | 0.83 | 1 | 8 | 0.2 | INSERT INTO order\_line (order\_id, line\_no, item\_id, qty, uom, net\_price) VALUES (\$1,\$2,\$3,\$4,\$5,\$6) |
| 14 | finextract | 7 | 1.1 | 9820.4 | 1 | 402000 | 188000 | SELECT count(\*), sum(ext\_price) FROM order\_line ol JOIN order\_header o USING (order\_id) WHERE o.invoice\_date = \$1 |
| 15 | orddesk | 52300 | 1 | 1.12 | 1 | 10 | 0.4 | UPDATE order\_header SET status = \$1, updated\_at = now() WHERE order\_id = \$2 |
| Statistics were reset at the start of the week. User complaints in the same week: scanner lot lookup between 01:00 and 04:00 (3 tickets), order recall at the order desk (2 tickets). |   |   |   |   |   |   |   |   |

**Sheet: Autovacuum**

| Autovacuum runs on large tables, from the server log, six weeks |   |   |   |   |   |
|---|---|---|---|---|---|
| Started | Table | Dead rows removed | Index scans | Elapsed (min) | Finished |
| 2026-06-23 03:11 | warehouse.lot | 212244 | 1 | 2 | 2026-06-23 03:13 |
| 2026-06-26 06:01 | warehouse.lot | 211355 | 1 | 1 | 2026-06-26 06:02 |
| 2026-06-27 18:46 | warehouse.inventory\_snapshot | 126469160 | 3 | 382 | 2026-06-28 01:08 |
| 2026-06-30 10:44 | warehouse.lot | 213500 | 1 | 2 | 2026-06-30 10:46 |
| 2026-07-02 03:04 | sales.order\_line | 3080264 | 1 | 6 | 2026-07-02 03:10 |
| 2026-07-03 11:25 | warehouse.lot | 213335 | 1 | 2 | 2026-07-03 11:27 |
| 2026-07-04 18:39 | warehouse.inventory\_snapshot | 130502154 | 3 | 348 | 2026-07-05 00:27 |
| 2026-07-07 03:37 | warehouse.lot | 212611 | 1 | 1 | 2026-07-07 03:38 |
| 2026-07-10 07:06 | warehouse.lot | 210686 | 1 | 2 | 2026-07-10 07:08 |
| 2026-07-11 18:39 | warehouse.inventory\_snapshot | 131821846 | 3 | 370 | 2026-07-12 00:49 |
| 2026-07-14 09:58 | warehouse.lot | 211944 | 1 | 1 | 2026-07-14 09:59 |
| 2026-07-17 04:16 | warehouse.lot | 210803 | 1 | 1 | 2026-07-17 04:17 |
| 2026-07-18 18:39 | warehouse.inventory\_snapshot | 124851577 | 3 | 368 | 2026-07-19 00:47 |
| 2026-07-21 08:45 | warehouse.lot | 213092 | 1 | 1 | 2026-07-21 08:46 |
| 2026-07-24 07:53 | warehouse.lot | 214116 | 1 | 2 | 2026-07-24 07:55 |
| 2026-07-25 18:51 | warehouse.inventory\_snapshot | 117189305 | 3 | 381 | 2026-07-26 01:12 |
| 2026-07-28 09:29 | warehouse.lot | 210757 | 1 | 2 | 2026-07-28 09:31 |
| 2026-07-30 03:56 | sales.order\_line | 3090006 | 1 | 5 | 2026-07-30 04:01 |
| 2026-07-31 06:10 | warehouse.lot | 212228 | 1 | 1 | 2026-07-31 06:11 |
| 2026-08-01 18:40 | warehouse.inventory\_snapshot | 131171848 | 3 | 352 | 2026-08-02 00:32 |
| inventory\_snapshot follows the Saturday purge. The order desk reports slow screens on Saturday evenings while it runs. |   |   |   |   |   |

**Sheet: Checkpoints and WAL**

| Checkpoints and WAL, pgprd01, by week (Monday to Sunday) |   |   |   |   |   |
|---|---|---|---|---|---|
| Week starting | Checkpoints, timed | Checkpoints, requested | WAL written (GB) | Buffer cache hit ratio (%) | Standby query cancels on pgprd02 |
| 2026-06-22 | 969 | 67 | 460 | 98.35 | 6 |
| 2026-06-29 | 969 | 61 | 431 | 98.24 | 9 |
| 2026-07-06 | 965 | 65 | 395 | 98.65 | 9 |
| 2026-07-13 | 964 | 59 | 448 | 98.25 | 4 |
| 2026-07-20 | 964 | 63 | 388 | 98.89 | 8 |
| 2026-07-27 | 964 | 67 | 396 | 98.44 | 3 |
| Requested checkpoints come mostly between 23:00 and 05:00 and during the Saturday purge. |   |   |   |   |   |

## pg17\_rehearsal\_pgstg\_2026-07-25.log

[Open the file](inputs/pg17_rehearsal_pgstg_2026-07-25.log) · log, 13 KB

```
PG 14.22 -> 17.10 rehearsal, pgstg01 / pgstg02
Brian Mendez, Friday 24 July - Saturday 25 July 2026
Terminal capture, trimmed. My comments start with ##

## pgstg01 and pgstg02 are the same model, RAM, NVMe and volume layout as pgprd01/02.
## pgstg01 was restored from the production repo Friday night, promoted, and pgstg02
## rebuilt from it, so I started with a working 14.22 pair the same size as production.
## The 17 packages came from our own apt mirror (aptmirror, snapshot 2026-07-20).

bmendez@pgstg01:~$ time sudo -u postgres pgbackrest --stanza=tsp-main --process-max=8 --delta restore
real    95m48.310s

bmendez@pgstg01:~$ sudo apt-get install -y postgresql-17=17.10-1.pgdg22.04+1 postgresql-17-cron postgresql-17-repack
...
Setting up postgresql-17 (17.10-1.pgdg22.04+1) ...
Creating new PostgreSQL cluster 17/main ...
...
## The package makes an empty 17/main on port 5433 and starts it. It has no checksums, so it
## has to go. Same install done on pgstg02.

bmendez@pgstg01:~$ df -h /var/lib/postgresql
Filesystem      Size  Used Avail Use% Mounted on
/dev/nvme1n1p1  787G  463G  284G  62% /var/lib/postgresql

======================================================================
Run 1
======================================================================
bmendez@pgstg01:~$ sudo systemctl stop postgresql@14-main postgresql@17-main
bmendez@pgstg01:~$ sudo -iu postgres
postgres@pgstg01:~$ cat > ~/upg.sh
/usr/lib/postgresql/17/bin/pg_upgrade \
  -b /usr/lib/postgresql/14/bin -B /usr/lib/postgresql/17/bin \
  -d /var/lib/postgresql/14/main -D /var/lib/postgresql/17/main \
  -o '-c config_file=/etc/postgresql/14/main/postgresql.conf' \
  -O '-c config_file=/etc/postgresql/17/main/postgresql.conf' \
  --link --jobs=8 "$@"
postgres@pgstg01:~$ bash upg.sh --check
Performing Consistency Checks
-----------------------------
Checking cluster versions                                     ok

old cluster uses data checksums but the new one does not
Failure, exiting

postgres@pgstg01:~$ pg_dropcluster 17 main
postgres@pgstg01:~$ pg_createcluster 17 main -- --data-checksums
Creating new PostgreSQL cluster 17/main ...
/usr/lib/postgresql/17/bin/initdb -D /var/lib/postgresql/17/main --auth-local peer --auth-host scram-sha-256 --no-instructions --data-checksums
...
Data page checksums are enabled.
...
Ver Cluster Port Status Owner    Data directory              Log file
17  main    5433 down   postgres /var/lib/postgresql/17/main /var/log/postgresql/postgresql-17-main.log

======================================================================
Run 2
======================================================================
postgres@pgstg01:~$ bash upg.sh --check
Performing Consistency Checks
-----------------------------
Checking cluster versions                                     ok
Checking database user is the install user                    ok
Checking database connection settings                         ok
Checking for prepared transactions                            ok
Checking for contrib/isn with bigint-passing mismatch         ok
Checking data type usage                                      ok
Checking for presence of required libraries                   fatal

Your installation references loadable libraries that are missing from the
new installation.  You can add these libraries to the new installation,
or remove the functions using them from the old installation.  A list of
problem libraries is in the file:
    /var/lib/postgresql/17/main/pg_upgrade_output.d/20260725T091822.417/loadable_libraries.txt
Failure, exiting

postgres@pgstg01:~$ cat 17/main/pg_upgrade_output.d/20260725T091822.417/loadable_libraries.txt
could not load library "$libdir/adminpack": ERROR:  could not access file "$libdir/adminpack": No such file or directory
In database: postgres
could not load library "$libdir/pg_cron": ERROR:  pg_cron can only be loaded via shared_preload_libraries
HINT:  Add pg_cron to the shared_preload_libraries configuration variable in postgresql.conf.
In database: tsp_ops

## adminpack came in with pgAdmin years ago, nobody uses it, and 17 does not ship it.
## Dropped it on the 14 side. For pg_cron I added two lines to the packaged
## /etc/postgresql/17/main/postgresql.conf:
##     shared_preload_libraries = 'pg_stat_statements,pg_cron'
##     cron.database_name = 'tsp_ops'
## I ran the whole rehearsal on that packaged 17 file. I did NOT bring our own
## postgresql.conf over, so nothing in it has been tried on 17.

bmendez@pgstg01:~$ sudo systemctl start postgresql@14-main
postgres@pgstg01:~$ psql -d postgres -c 'DROP EXTENSION adminpack'
DROP EXTENSION
postgres@pgstg01:~$ psql -d tsp_ops -c 'DROP EXTENSION pg_repack'
DROP EXTENSION
## pg_repack: the new client wants the extension dropped and created again whenever
## the version moves, so I took it out before rather than after.
bmendez@pgstg01:~$ sudo systemctl stop postgresql@14-main

======================================================================
Run 3
======================================================================
postgres@pgstg01:~$ bash upg.sh --check
...
Checking for presence of required libraries                   ok
Checking database user is the install user                    ok
Checking for prepared transactions                            ok
Checking for new cluster tablespace directories               ok

*Clusters are compatible*
postgres@pgstg01:~$ bash upg.sh
...
Restoring global objects in the new cluster                   ok
Restoring database schemas in the new cluster                 
  tsp_ops                                                     
*failure*

Consult the last few lines of "/var/lib/postgresql/17/main/pg_upgrade_output.d/20260725T094406.902/log/pg_upgrade_dump_16412.log" for
the probable cause of the failure.
Failure, exiting

postgres@pgstg01:~$ tail -6 17/main/pg_upgrade_output.d/20260725T094406.902/log/pg_upgrade_dump_16412.log
pg_restore: while PROCESSING TOC:
pg_restore: from TOC entry 412; 1259 48211 VIEW v_checkpoint_stats postgres
pg_restore: error: could not execute query: ERROR:  column b.checkpoints_timed does not exist
LINE 14:     "b"."checkpoints_timed",
             ^

## --check does not catch this one. It failed before the link step, so 14 was untouched.
## Started 14, dropped dba.v_checkpoint_stats, stopped 14, threw away the half-built 17/main and
## made it again with --data-checksums, then put the two lines back in its postgresql.conf.

======================================================================
Run 4
======================================================================
postgres@pgstg01:~$ bash upg.sh --check | tail -1
*Clusters are compatible*
postgres@pgstg01:~$ time bash upg.sh
...
Restoring global objects in the new cluster                   ok
Restoring database schemas in the new cluster                 ok
Adding ".old" suffix to old global/pg_control                 ok

If you want to start the old cluster, you will need to remove
the ".old" suffix from /var/lib/postgresql/14/main/global/pg_control.old.
Because "link" mode was used, the old cluster cannot be safely
started once the new cluster has been started.

Linking user relation files                                   ok
Setting next OID for new cluster                              ok
Sync data directory to disk                                   ok
Creating script to delete old cluster                         ok
Checking for extension updates                                notice

Your installation contains extensions that should be updated
with the ALTER EXTENSION command.  The file
    update_extensions.sql
when executed by psql by the database superuser will update
these extensions.

Upgrade Complete
----------------
Optimizer statistics are not transferred by pg_upgrade.
Once you start the new server, consider running:
    /usr/lib/postgresql/17/bin/vacuumdb --all --analyze-in-stages
Running this script will delete the old cluster's data files:
    ./delete_old_cluster.sh

real    5m51.207s

bmendez@pgstg01:~$ sudo sed -i 's/^port = 5433/port = 5432/' /etc/postgresql/17/main/postgresql.conf
bmendez@pgstg01:~$ sudo systemctl start postgresql@17-main
postgres@pgstg01:~$ cat update_extensions.sql
\connect tsp_edi
ALTER EXTENSION "pg_stat_statements" UPDATE;
\connect tsp_ops
ALTER EXTENSION "btree_gist" UPDATE;
ALTER EXTENSION "pg_cron" UPDATE;
ALTER EXTENSION "pg_stat_statements" UPDATE;
postgres@pgstg01:~$ psql -f update_extensions.sql
You are now connected to database "tsp_edi" as user "postgres".
ALTER EXTENSION
You are now connected to database "tsp_ops" as user "postgres".
ALTER EXTENSION
ALTER EXTENSION
psql:update_extensions.sql:6: ERROR:  cannot drop view pg_stat_statements because other objects depend on it
DETAIL:  view dba.v_statement_io depends on view pg_stat_statements
HINT:  Use DROP ... CASCADE to drop the dependent objects too.

postgres@pgstg01:~$ psql -d tsp_ops
tsp_ops=# DROP VIEW dba.v_statement_io;
DROP VIEW
tsp_ops=# ALTER EXTENSION pg_stat_statements UPDATE;
ALTER EXTENSION
tsp_ops=# CREATE EXTENSION pg_repack;
CREATE EXTENSION
## I did not put either dba view back. Their 14 definitions will not load on 17, so the
## metrics and statement snapshot jobs have nothing to read on staging at the moment.

postgres@pgstg01:~$ time /usr/lib/postgresql/17/bin/vacuumdb --all --analyze-in-stages --jobs=8
vacuumdb: processing database "postgres": Generating minimal optimizer statistics (1 target)
...
vacuumdb: processing database "postgres": Generating medium optimizer statistics (10 targets)
...
vacuumdb: processing database "postgres": Generating default (full) optimizer statistics
...
real    45m08.664s
## stage 1 was done at 1m54, stage 2 at 8m07. Order desk lookups were poor until the last
## stage had finished on order_line.

postgres@pgstg01:~$ tail -5 /var/log/postgresql/postgresql-17-main.log
2026-07-25 11:15:00.214 PDT [48817] postgres@tsp_ops pg_cron ERROR:  relation "price_tier" does not exist at character 74
2026-07-25 11:15:00.214 PDT [48817] postgres@tsp_ops pg_cron QUERY:
          SELECT round(t.base_price * (1 - t.discount_pct / 100.0), 4)
          FROM   price_tier t
2026-07-25 11:15:00.214 PDT [48817] postgres@tsp_ops pg_cron STATEMENT:  REFRESH MATERIALIZED VIEW CONCURRENTLY sales.mv_net_price
## The same refresh runs on 14 every 15 minutes without complaint. 17 refreshes with a
## restricted search_path and net_price() names its tables without the schema. Left for Jordan.
## Until it is fixed the net prices on the order screen stay frozen at the last good refresh.

======================================================================
Standby, pgstg02
======================================================================
## pgstg02 was stopped on 14.22 the whole time. Built it new on 17:
bmendez@pgstg02:~$ sudo -u postgres rm -rf /var/lib/postgresql/17/main
bmendez@pgstg02:~$ time sudo -u postgres /usr/lib/postgresql/17/bin/pg_basebackup -h pgstg01 -U replicator \
    -D /var/lib/postgresql/17/main -X stream -c fast -C -S pgstg02 -R -P
real    37m40.925s
## 14/main had to be deleted from pgstg02 first, the volume does not hold both.
## Started, streaming and caught up about 4 minutes after that.

======================================================================
Backup
======================================================================
postgres@pgstg01:~$ # pg1-path changed to /var/lib/postgresql/17/main in pgbackrest.conf (host and repo)
## stanza-upgrade from the repo host, then "check": both clean, about 3 minutes together.
## stanza-upgrade was refused until a 17 primary was up, as expected.
## Full backup straight after: 1h 12m.

======================================================================
Timings to plan from (minutes, rounded up)
======================================================================
 Differential backup on production (last four Saturdays, average)        21

… (the rest is in the original file)
```

## pg\_estate\_inventory.xlsx

[Open the file](inputs/pg_estate_inventory.xlsx) · Excel workbook, 14 KB

**Sheet: Hosts**

| PostgreSQL hosts, as of 7 August 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Host | Role | Site | OS | CPU cores | RAM (GB) | vm.nr\_hugepages (2 MB) | /var/lib/postgresql volume | PostgreSQL running | pgBackRest | Remarks |
| pgprd01 | Primary. tsp\_ops, tsp\_edi, tsp\_reporting | Toland St server room | Ubuntu 22.04.5 | 16 | 128 | 8600 | ext4 787G, 463G used, 284G avail | 14.22 | 2.56.0 | RAM doubled from 64 GB on 16 May 2026 |
| pgprd02 | On-site standby, async. Reporting reads | Toland St server room | Ubuntu 22.04.5 | 16 | 128 | 8600 | ext4 787G, 463G used, 284G avail | 14.22 | 2.56.0 | RAM doubled from 64 GB on 16 May 2026. Same file as pgprd01 |
| pgdr01 | Off-site standby, async. No reads | Sacramento colo | Ubuntu 22.04.5 | 16 | 64 | 8600 | ext4 787G, 463G used, 284G avail | 14.22 | 2.56.0 | 300 Mbit/s link. Last rebuild over the link, 15 March 2026: 3 h 52 min |
| pgstg01 | Staging primary | Toland St server room | Ubuntu 22.04.5 | 16 | 128 | 8600 | ext4 787G | 17.10 | 2.56.0 | Left on 17 after rehearsal |
| pgstg02 | Staging standby | Toland St server room | Ubuntu 22.04.5 | 16 | 128 | 8600 | ext4 787G | 17.10 | 2.56.0 | Left on 17 after rehearsal |
| pgbak01 | pgBackRest repository host, stanza tsp-main | Toland St server room | Ubuntu 22.04.5 | 8 | 32 |   | n/a | n/a | 2.56.0 | Keeps 4 full backups with their differentials and WAL. 6.1 TB free |
| pgbnc01 / pgbnc02 | pgbouncer 1.23, active/passive on one floating address | Toland St server room | Ubuntu 22.04.5 | 4 | 8 |   | n/a | n/a | n/a | /etc/pgbouncer/pgbouncer.ini. tsp\_ops and tsp\_edi: host=pgprd01. tsp\_reporting: host=pgprd02. Port 6432 |
| ordchk01 | Admin host. Application check instances | Toland St server room | Ubuntu 22.04.5 | 4 | 16 |   | n/a | n/a | n/a | Connects straight to pgprd01:5432, not through pgbouncer |
| Short names resolve on all hosts. Admin accounts have sudo. The postgres and replicator accounts have .pgpass entries for every database host. |   |   |   |   |   |   |   |   |   |   |
| postgresql-17, postgresql-17-cron and postgresql-17-repack are in the local apt mirror (version 17.10-1.pgdg22.04+1 for the server). Not yet installed on pgprd01, pgprd02 or pgdr01. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cluster**

| Cluster 14/main on pgprd01 |   |
|---|---|
| Item | Value |
| Data directory | /var/lib/postgresql/14/main |
| Port | 5432 |
| Data checksums | on |
| Encoding / collation / ctype | UTF8 / en\_US.UTF-8 / en\_US.UTF-8 (libc provider, also the OS default locale) |
| WAL segment size | 16 MB |
| Install superuser | postgres |
| Tablespaces | pg\_default and pg\_global only |
| Prepared transactions | none, max\_prepared\_transactions = 0 |
| Logical replication | none |
| Replication slots (physical) | pgprd02, pgdr01 |
| Replication role | replicator (scram), allowed in pg\_hba.conf from pgprd01, pgprd02 and pgdr01 |
| pg\_hba.conf | Differs from the packaged file. No entries that are specific to 14 |
| pg\_ident.conf | Packaged file, no entries |
| pgBackRest | stanza tsp-main, pg1-path=/var/lib/postgresql/14/main in /etc/pgbackrest/pgbackrest.conf on the database hosts and on pgbak01 |

**Sheet: Databases**

| Databases and size |   |   |   |
|---|---|---|---|
| Database | Size (GB) | Owner | Used by |
| tsp\_ops | 338 | sales\_owner | Order desk, customer portal, warehouse scanners, finance extract |
| tsp\_reporting | 71 | report\_owner | Reports, read on pgprd02 |
| tsp\_edi | 22 | edi\_owner | EDI gateway (retail and hospital customers) |
| postgres | 0 | postgres | Maintenance database |
| Total | 431 |   |   |

**Sheet: Largest tables**

| Ten largest tables, tsp\_ops |   |   |   |   |
|---|---|---|---|---|
| Table | Rows (est.) | Heap (GB) | Indexes (GB) | Remarks |
| warehouse.inventory\_snapshot | 842000000 | 71 | 39 | One set of rows a minute, 45 days kept, weekly purge Saturday 17:30 |
| sales.delivery\_receipt | 2480000 | 104 | 1 | Signed receipts as images, heap figure includes TOAST |
| warehouse.scan\_event | 148300000 | 15 | 12 | Every handheld scan |
| warehouse.temp\_log | 212600000 | 14 | 10 | Cooler probes |
| warehouse.lot\_movement | 96100000 | 10 | 8 | Lot trace, 7 years kept |
| sales.order\_line | 61400000 | 8 | 6 |   |
| sales.price\_history | 48200000 | 5 | 4 |   |
| sales.order\_header | 2560000 | 1 | 1 |   |
| sales.price\_tier | 2400000 | 1 | 1 |   |
| warehouse.lot | 4200000 | 1 | 1 |   |

**Sheet: Extensions**

| Installed extensions |   |   |   |   |
|---|---|---|---|---|
| Database | Extension | Version on 14 | Version shipped for 17 | Source package |
| postgres | adminpack | 2.1 | not shipped | postgresql-14 |
| tsp\_ops | btree\_gist | 1.6 | 1.7 | postgresql-17 |
| tsp\_ops | pg\_cron | 1.5 | 1.6 | postgresql-17-cron |
| tsp\_ops | pg\_repack | 1.4.8 | 1.5.2 | postgresql-17-repack |
| tsp\_ops | pg\_stat\_statements | 1.9 | 1.11 | postgresql-17 |
| tsp\_ops | pg\_trgm | 1.6 | 1.6 | postgresql-17 |
| tsp\_ops | pgcrypto | 1.3 | 1.3 | postgresql-17 |
| tsp\_ops | unaccent | 1.1 | 1.1 | postgresql-17 |
| tsp\_edi | pg\_stat\_statements | 1.9 | 1.11 | postgresql-17 |
| tsp\_edi | pgcrypto | 1.3 | 1.3 | postgresql-17 |
| tsp\_reporting | postgres\_fdw | 1.1 | 1.1 | postgresql-17 |

**Sheet: Applications**

| Applications that use pgprd01 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Application | systemd unit | Host | Check done by | Stop order | Stop (min) | Start (min) | Start order | Check before release | Check (min) |
| Customer portal | portal.service | web01, web02 | S. Kelly | 1 | 1 | 1 | 5 | Log in as the test account, place and cancel an order | 6 |
| EDI gateway | edigw.service | edi01 | S. Kelly | 2 | 2 | 2 | 4 | Replay one 850 and confirm the 855 goes out to the test mailbox | 5 |
| Order desk | orddesk.service | app01, app02 | M. Ryan | 3 | 3 | 4 | 3 | Enter, price, change and release an order. Prices match the sheet in the order desk binder | 12 |
| Warehouse scanners | wmsd.service | wms01 | E. Hicks | 4 | 3 | 4 | 2 | Pick, short, and load one order on two handhelds. Lot trace on one lot | 14 |
| Finance extract | finextract.timer | app02 | A. Cook | 5 | 1 | 1 | 6 | Run the daily extract and compare the control total | 3 |
| pgbouncer | pgbouncer.service | pgbnc01, pgbnc02 | B. Mendez | 6 | 2 | 1 | 1 | None. Covered by the others | 0 |
| Total |   |   |   |   | 12 | 13 |   |   | 40 |
| Stop and start minutes are from the June patching, done one after another. The checks are also done one after another, from ordchk01 and two handhelds pointed at it, |   |   |   |   |   |   |   |   |   |
| so they do not need the production services running. They need all statistics to be in place. |   |   |   |   |   |   |   |   |   |

**Sheet: Contacts**

| Contacts for a Tier 1 change |   |   |   |
|---|---|---|---|
| Name | Position | Extension | Part in the change |
| Winona Carter | Director of Information Technology | 4100 | Approves go / no-go |
| Helen Rice | Vice President, Operations | 4010 | Approves go / no-go |
| Jordan Rios | Database Administrator | 4117 | Change lead |
| Brian Mendez | Systems Administrator | 4112 | Second administrator. Hosts, pgbouncer, backups |
| Svetlana Kelly | Applications Manager | 4120 | Portal and EDI checks |
| Michelle Ryan | Order Desk Manager | 4230 | Order desk check, notice to sales staff |
| Edward Hicks | Night Warehouse Manager | 4310 | Scanner check, notice to the night crew |
| Agnieszka Cook | Controller | 4050 | Finance extract check |
| Timothy George | Service Desk Lead | 4101 | Outage notices, status page, incident tickets |

## pgprd01\_jobs\_and\_views.txt

[Open the file](inputs/pgprd01_jobs_and_views.txt) · text, 5 KB

```
pgprd01: scheduled jobs, scripts and the database objects they use
Collected 2026-08-07 (B. Mendez). Same crontab is installed on pgprd02 with the
psql jobs commented out.

======================================================================
1. crontab -l -u postgres        (pgprd01)
======================================================================
MAILTO=dba@tolandstreetproduce.com
PATH=/usr/local/bin:/usr/bin:/bin

# m h dom mon dow  command
*/5 *  *   *   *   /opt/dba/bin/pg_metrics.sh
0   5  *   *   *   /opt/dba/bin/stmt_snapshot.sh
20  5  *   *   *   pgbadger -q -o /srv/reports/pgbadger/$(date +\%F).html /var/log/postgresql/postgresql-14-main.log.1
15  4  *   *   0   /usr/lib/postgresql/14/bin/vacuumdb -d tsp_edi --analyze --jobs=4
# retired Nov 2023, pgBackRest does this now
#0  1  *   *   0   /opt/dba/bin/san_snapshot.sh

Backup jobs run on pgbak01 (crontab of user pgbackrest):
30  22 *   *   1-6 pgbackrest --stanza=tsp-main --type=diff backup
0   1  *   *   0   pgbackrest --stanza=tsp-main --type=full backup

======================================================================
2. /opt/dba/bin/pg_metrics.sh
======================================================================
#!/bin/bash
set -euo pipefail
psql -XqAt -d tsp_ops <<'SQL'
INSERT INTO dba.checkpoint_history
       (sampled_at, checkpoints_timed, checkpoints_req, checkpoint_write_time,
        checkpoint_sync_time, buffers_checkpoint, buffers_clean,
        buffers_backend, buffers_alloc)
SELECT  sampled_at, checkpoints_timed, checkpoints_req, checkpoint_write_time,
        checkpoint_sync_time, buffers_checkpoint, buffers_clean,
        buffers_backend, buffers_alloc
FROM    dba.v_checkpoint_stats;
SQL

======================================================================
3. /opt/dba/bin/stmt_snapshot.sh
======================================================================
#!/bin/bash
set -euo pipefail
psql -XqAt -d tsp_ops -c "INSERT INTO dba.statement_history SELECT now(), * FROM dba.v_statement_io"

======================================================================
4. /opt/dba/bin/failover_to_pgprd02.sh    (run on pgprd02, tested 2026-03-14)
======================================================================
#!/bin/bash
# Promote pgprd02 when pgprd01 is confirmed down. Then repoint pgbouncer.
set -euo pipefail
touch /var/lib/postgresql/promote_me
until [ "$(psql -XAt -c 'select pg_is_in_recovery()')" = "f" ]; do sleep 1; done
echo "pgprd02 is now primary. Edit host= in /etc/pgbouncer/pgbouncer.ini on pgbnc01"
echo "and pgbnc02, then: psql -p 6432 -U pgbouncer pgbouncer -c 'RELOAD'"

======================================================================
5. pg_dump --schema-only extracts, database tsp_ops
======================================================================
CREATE VIEW dba.v_checkpoint_stats AS
 SELECT now() AS sampled_at,
    b.checkpoints_timed,
    b.checkpoints_req,
    b.checkpoint_write_time,
    b.checkpoint_sync_time,
    b.buffers_checkpoint,
    b.buffers_clean,
    b.buffers_backend,
    b.buffers_alloc
   FROM pg_stat_bgwriter b;
ALTER VIEW dba.v_checkpoint_stats OWNER TO postgres;

CREATE VIEW dba.v_statement_io AS
 SELECT d.datname,
    s.queryid,
    s.calls,
    s.total_exec_time,
    s.mean_exec_time,
    s.rows,
    s.shared_blks_hit,
    s.shared_blks_read,
    s.blk_read_time,
    s.blk_write_time,
    "left"(s.query, 500) AS query
   FROM (public.pg_stat_statements s
     JOIN pg_database d ON ((d.oid = s.dbid)));
ALTER VIEW dba.v_statement_io OWNER TO postgres;

CREATE FUNCTION sales.net_price(p_item integer, p_customer integer, p_on date)
RETURNS numeric
    LANGUAGE sql STABLE
    AS $$
  SELECT round(t.base_price * (1 - t.discount_pct / 100.0), 4)
  FROM   price_tier t
  JOIN   customer c ON c.price_tier_id = t.price_tier_id
  WHERE  t.item_id = p_item
  AND    c.customer_id = p_customer
  AND    p_on BETWEEN t.valid_from AND t.valid_to
$$;
ALTER FUNCTION sales.net_price(integer, integer, date) OWNER TO sales_owner;

CREATE MATERIALIZED VIEW sales.mv_net_price AS
 SELECT ci.customer_id,
    ci.item_id,
    sales.net_price(ci.item_id, ci.customer_id, CURRENT_DATE) AS net_price
   FROM sales.customer_item ci
  WITH NO DATA;
ALTER MATERIALIZED VIEW sales.mv_net_price OWNER TO sales_owner;
CREATE UNIQUE INDEX mv_net_price_pk ON sales.mv_net_price
    USING btree (customer_id, item_id);

-- database level setting (pg_dumpall)
ALTER DATABASE tsp_ops SET search_path TO 'sales', 'warehouse', 'public';

======================================================================
6. select jobid, schedule, command, active from cron.job   (tsp_ops)
======================================================================
 jobid |   schedule   |                            command                             | active
-------+--------------+----------------------------------------------------------------+--------
     1 | */15 * * * * | REFRESH MATERIALIZED VIEW CONCURRENTLY sales.mv_net_price       | t
     2 | 10 3 * * *   | DELETE FROM cron.job_run_details WHERE end_time < now() - '14 days'::interval | t
     4 | 30 17 * * 6  | CALL warehouse.purge_snapshots(45)                             | t
     7 | 40 4 * * 1-6 | CALL sales.build_route_costing(CURRENT_DATE - 1)               | t
(4 rows)
```

## pgprd01\_postgresql.conf

[Open the file](inputs/pgprd01_postgresql.conf) · CONF file, 6 KB

```
# -----------------------------
# PostgreSQL configuration file
# -----------------------------
# /etc/postgresql/14/main/postgresql.conf   pgprd01, pgprd02 (kept identical)
# pulled from pgprd01 2026-08-07 bmendez
#
# Settings still at the packaged default are left out of this file.
# Change notes are inline, newest wording wins.

#------------------------------------------------------------------------------
# FILE LOCATIONS
#------------------------------------------------------------------------------

data_directory = '/var/lib/postgresql/14/main'
hba_file = '/etc/postgresql/14/main/pg_hba.conf'
ident_file = '/etc/postgresql/14/main/pg_ident.conf'
external_pid_file = '/var/run/postgresql/14-main.pid'

#------------------------------------------------------------------------------
# CONNECTIONS AND AUTHENTICATION
#------------------------------------------------------------------------------

listen_addresses = '*'
port = 5432
max_connections = 300                   # pgbouncer holds ~180, rest is reporting + admin
superuser_reserved_connections = 5
unix_socket_directories = '/var/run/postgresql'

tcp_keepalives_idle = 60
tcp_keepalives_interval = 10
tcp_keepalives_count = 6

password_encryption = scram-sha-256     # moved off md5 2022-02

ssl = on
ssl_cert_file = '/etc/ssl/tsp/pgprd.crt'
ssl_key_file = '/etc/ssl/tsp/pgprd.key'
ssl_min_protocol_version = 'TLSv1.2'

#------------------------------------------------------------------------------
# RESOURCE USAGE (except WAL)
#------------------------------------------------------------------------------

# - Memory -
# sized for the 64 GB boxes, 2022-02 go-live

shared_buffers = 16GB
huge_pages = try                        # vm.nr_hugepages in /etc/sysctl.d/30-postgresql.conf
temp_buffers = 16MB
work_mem = 24MB
maintenance_work_mem = 256MB            # was 1GB, cut when pgprd02 ran short during a reindex, 2022-11
#autovacuum_work_mem = -1
max_stack_depth = 6MB
dynamic_shared_memory_type = posix

# - Disk -

temp_file_limit = 80GB

# - Kernel Resources -

max_files_per_process = 2000

# - Cost-Based Vacuum Delay -

vacuum_cost_limit = 1000

# - Background Writer -

bgwriter_delay = 100ms
bgwriter_lru_maxpages = 400
bgwriter_lru_multiplier = 3.0

# - Asynchronous Behavior -

effective_io_concurrency = 200          # NVMe
maintenance_io_concurrency = 100
max_worker_processes = 24
max_parallel_workers_per_gather = 2
max_parallel_maintenance_workers = 4
max_parallel_workers = 12
old_snapshot_threshold = 6h             # finance left a session open over a weekend, CHG-2022-118

#------------------------------------------------------------------------------
# WRITE-AHEAD LOG
#------------------------------------------------------------------------------

wal_level = replica
fsync = on
synchronous_commit = on
full_page_writes = on
wal_log_hints = on
wal_compression = on
wal_buffers = 16MB

# - Checkpoints -

checkpoint_timeout = 10min
checkpoint_completion_target = 0.9
max_wal_size = 8GB
min_wal_size = 2GB

# - Archiving -

archive_mode = on
archive_command = 'pgbackrest --stanza=tsp-main archive-push %p'
archive_timeout = 5min

#------------------------------------------------------------------------------
# REPLICATION
#------------------------------------------------------------------------------

# - Sending Servers -

max_wal_senders = 10
max_replication_slots = 10
wal_keep_size = 4GB
max_slot_wal_keep_size = 120GB
wal_sender_timeout = 60s

# - Primary Server -

synchronous_standby_names = ''          # async, both standbys
vacuum_defer_cleanup_age = 50000        # reporting reads on pgprd02 were being cancelled, 2023-05

# - Standby Servers -

promote_trigger_file = '/var/lib/postgresql/promote_me'     # used by failover_to_pgprd02.sh
hot_standby = on
max_standby_archive_delay = 300s
max_standby_streaming_delay = 300s
hot_standby_feedback = off

#------------------------------------------------------------------------------
# QUERY TUNING
#------------------------------------------------------------------------------

random_page_cost = 1.1                  # NVMe
effective_cache_size = 48GB             # 64 GB box
default_statistics_target = 200
jit = off                               # route costing report went from 2s to 9s with it on

#------------------------------------------------------------------------------
# REPORTING AND LOGGING
#------------------------------------------------------------------------------

log_destination = 'stderr'
logging_collector = off                 # Debian default, log goes to /var/log/postgresql

log_min_duration_statement = 2000
log_checkpoints = on
log_connections = off
log_disconnections = off
log_lock_waits = on
log_temp_files = 64MB
log_autovacuum_min_duration = 30s
log_line_prefix = '%m [%p] %q%u@%d %a '
log_timezone = 'America/Los_Angeles'

#------------------------------------------------------------------------------
# PROCESS TITLE
#------------------------------------------------------------------------------

cluster_name = '14/main'

#------------------------------------------------------------------------------
# STATISTICS
#------------------------------------------------------------------------------

track_io_timing = on
track_functions = pl
track_activity_query_size = 4096
stats_temp_directory = '/var/run/postgresql/14-main.pg_stat_tmp'

#------------------------------------------------------------------------------
# AUTOVACUUM
#------------------------------------------------------------------------------

autovacuum = on
autovacuum_max_workers = 4
autovacuum_naptime = 30s
autovacuum_vacuum_scale_factor = 0.05
autovacuum_analyze_scale_factor = 0.02
autovacuum_vacuum_cost_delay = 2ms

#------------------------------------------------------------------------------
# CLIENT CONNECTION DEFAULTS
#------------------------------------------------------------------------------

idle_in_transaction_session_timeout = 30min
datestyle = 'iso, mdy'
timezone = 'America/Los_Angeles'
lc_messages = 'en_US.UTF-8'
lc_monetary = 'en_US.UTF-8'
lc_numeric = 'en_US.UTF-8'
lc_time = 'en_US.UTF-8'
default_text_search_config = 'pg_catalog.english'

shared_preload_libraries = 'pg_stat_statements,pg_cron'

#------------------------------------------------------------------------------
# CUSTOMIZED OPTIONS
#------------------------------------------------------------------------------

cron.database_name = 'tsp_ops'
cron.timezone = 'America/Los_Angeles'
cron.max_running_jobs = 5
pg_stat_statements.max = 10000
pg_stat_statements.track = all

include_dir = 'conf.d'                  # empty on both hosts
```
