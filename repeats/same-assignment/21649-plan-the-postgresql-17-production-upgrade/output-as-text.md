# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG-2026-044\_PostgreSQL17\_Upgrade\_Runbook.docx

[Open the file](output/CHG-2026-044_PostgreSQL17_Upgrade_Runbook.docx) · Word document, 70 KB

Order and warehouse databases: pgprd01, pgprd02 and pgdr01. For the Change Board, Tuesday, August 18, 2026, 10:00.

| **Change**               | CHG-2026-044. PostgreSQL 14.22 to 17.10. Tier 1, under IT-PR-04 rev. 5                       |
|--------------------------|----------------------------------------------------------------------------------------------|
| **Window**               | Saturday, August 22, 2026, 16:00 to 22:00                                                    |
| **Planned release**      | **20:15**, with 25 per cent added to every duration. 105 minutes in hand                     |
| **Go / no-go**           | 18:51. The latest "go" that still releases by 22:00 is **20:45**                             |
| **Backout**              | Start pgprd02, untouched on 14.22. Must begin by **21:00**. Not possible after step 9 begins |
| **Change lead**          | Jordan Rios, Database Administrator, ext. 4117                                               |
| **Second administrator** | Brian Mendez, Systems Administrator, ext. 4112                                               |
| **Approve go / no-go**   | Winona Carter, ext. 4100, and Helen Rice, ext. 4010                                          |

###### Contents

1\. Summary for the Change Board [1](#summary-for-the-change-board)

2\. Schedule for the evening [3](#schedule-for-the-evening)

3\. Work before the day [4](#work-before-the-day)

4\. Steps in the window [7](#steps-in-the-window)

5\. Backout [13](#backout)

6\. After release [16](#after-release)

7\. Notices [18](#notices)

8\. Record page [19](#record-page)

Appendix A. Corrected objects and scripts [20](#appendix-a.-corrected-objects-and-scripts)

Appendix B. Settings by server [23](#appendix-b.-settings-by-server)

#### 1. Summary for the Change Board

##### What is changing, and why

The production PostgreSQL servers move from 14.22 to 17.10. Version 14 leaves support in November. The night warehouse and the order desk also want relief from slow lot lookups, slow order recall and the Saturday purge, whose cleanup takes about six hours and runs past midnight.

pgprd01 is upgraded in place. pgprd02 stays stopped on 14.22 until the applications have been checked on 17, because it is our way back. It is then rebuilt from pgprd01 before release. pgdr01 in Sacramento follows on Sunday.

##### Who is affected

| **Service**              | **From 16:00 until release**                    | **People**                                            |
|--------------------------|-------------------------------------------------|-------------------------------------------------------|
| Order desk               | No order entry or recall                        | Order desk and sales staff (Michelle Ryan)            |
| Warehouse scanners       | No picking, loading or lot trace on handhelds   | Night warehouse (Edward Hicks)                        |
| Customer portal, EDI     | Closed. No orders in, no acknowledgments out    | Hospital, hotel and retail customers (Svetlana Kelly) |
| Finance extract, reports | No extract. No reports from pgprd02             | Finance (Agnieszka Cook), report readers              |
| Off-site standby         | No Sacramento copy of 17 until Sunday afternoon | None directly                                         |

##### What to expect afterward

- **Lot lookups and order recall.** Both look up long lists of IDs, which 17 reads from an index in fewer passes. The new settings also use the memory added in May and reduce the forced checkpoints that cluster between 23:00 and 05:00, when the scanner tickets came in. The rehearsal did not time these statements, so the proof is the comparison on Monday, August 24.

- **Saturday purge.** Its cleanup now passes over the indexes three times because it runs out of working memory. With the new setting it should need one pass. A clear improvement is likely, but there is no measured time yet. The staging trial on August 17 will give one.

##### What the Board is asked to accept

1.  **Approval of this runbook** for August 22.

2.  **An exception to IT-PR-04, 8.2, for pgprd02 and pgdr01.** The rule keeps the old version's files for seven days. Each volume has 284 GB free and version 17 needs about 431 GB, so the 14.22 files on these two servers must be deleted before the rebuild: pgprd02 in step 9, pgdr01 on Sunday. The final 14.22 backup stays on pgbak01 until about September 13. pgprd01 follows the rule.

3.  **The reading of 7.1 for a backout.** If we back out, users return to 14.22 on pgprd02 without an on-site standby. pgprd01 is rebuilt as the standby that same evening, after users are back. The plan reads 7.1 as applying to the release of the new version only.

4.  **The August 22 purge moves to Sunday, August 23, 14:30.** At its usual 17:30 it would run in the middle of the upgrade.

##### What has not been rehearsed

| **Gap**                                                                                                                                            | **How it is closed**                                                                                                               |
|----------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| The rehearsal used the packaged 17 settings. Our own new postgresql.conf has never run on 17.                                                      | Staging trial, Monday, August 17. Result reported to the Board on the 18th. If it fails, the change does not go ahead on the 22nd. |
| The rehearsal built statistics at the packaged sampling level of 100. Ours is 200, which reads about twice as much. The 45 minutes would not hold. | Step 6 builds them at 100, as rehearsed. They are rebuilt at 200 on Sunday, before the first business day.                         |
| The backout was not run end to end. Its parts were timed in the March 14 failover exercise and in this rehearsal.                                  | The backout is planned at 59 minutes and the decision comes about two hours before its latest start.                               |

##### Who to call

| **Name**       | **Part**                  | **Ext.** | **Name**       | **Part**              | **Ext.** |
|----------------|---------------------------|----------|----------------|-----------------------|----------|
| Winona Carter  | Approves go / no-go       | 4100     | Svetlana Kelly | Portal, EDI checks    | 4120     |
| Helen Rice     | Approves go / no-go       | 4010     | Michelle Ryan  | Order desk check      | 4230     |
| Jordan Rios    | Change lead               | 4117     | Edward Hicks   | Scanner check         | 4310     |
| Brian Mendez   | Hosts, pgbouncer, backups | 4112     | Agnieszka Cook | Finance extract check | 4050     |
| Timothy George | Notices and status page   | 4101     |                |                       |          |

#### 2. Schedule for the evening

Durations are from the July rehearsal, the June patching and the last four Saturday backups. Planned minutes are those plus 25 per cent, rounded up to the minute. Step 8 is the one exception: 10 minutes set aside for the decision. Step 12 runs beside the others and is not added.

| **Step** | **Start** | **What**                                                | **Who**                               | **Timed (min)** | **Plan (min)** | **Confirmed by**                                                                  |
|----------|-----------|---------------------------------------------------------|---------------------------------------|-----------------|----------------|-----------------------------------------------------------------------------------|
| 1        | 16:00     | Stop the applications, pause the jobs                   | Brian                                 | 12              | 15             | All units inactive, no client sessions on pgprd01                                 |
| 2        | 16:15     | Final 14.22 backup                                      | Brian                                 | 21              | 27             | pgbackrest info lists it, started after step 1 ended, status ok                   |
| 3        | 16:42     | Stop 14 on all three servers, set huge pages on pgprd01 | Brian                                 | 4               | 5              | Latest checkpoint location is the same on all three                               |
| 4        | 16:47     | Upgrade pgprd01 to 17.10                                | Brian                                 | 6               | 8              | "Upgrade Complete"                                                                |
| 5        | 16:55     | Start 17, update extensions, put back the views         | Jordan                                | 7               | 9              | Version 17.10, no configuration errors, both metric scripts run                   |
| 6        | 17:04     | Build statistics, refresh net prices                    | Jordan                                | 45              | 57             | No table without statistics. Refresh succeeds                                     |
| 7        | 18:01     | Application checks                                      | Svetlana, Michelle, Edward, Agnieszka | 40              | 50             | All five checks passed and initialled                                             |
| 8        | 18:51     | **GO / NO-GO**                                          | Winona and Helen                      | \-              | 10             | Spoken approval of both, time recorded                                            |
| 9        | 19:01     | **POINT OF NO RETURN. Rebuild pgprd02 on 17**           | Brian                                 | 38              | 48             | pg_basebackup reaches 100% and returns without error                              |
| 10       | 19:49     | Start pgprd02, let it catch up                          | Brian                                 | 4               | 5              | Streaming, less than 16 MB behind, twice a minute apart                           |
| 11       | 19:54     | Move pgBackRest to 17 and check it                      | Brian                                 | 3               | 4              | stanza-upgrade and check both complete                                            |
| 12       | 19:58     | Start the full 17 backup (runs in the background)       | Brian                                 | 72              | \(90\)         | Log shows the backup has started                                                  |
| 13       | 19:58     | Start the applications, resume the jobs                 | Brian, Jordan (jobs)                  | 13              | 17             | All units active, three cron jobs active                                          |
| 14       | 20:15     | **RELEASE**                                             | Jordan                                | \-              | \-             | The three conditions of IT-PR-04, 7.1                                             |
|          |           | **Total to release, without step 12**                   |                                       | **193**         | **255**        | 193 rehearsed minutes become 255 with 25 per cent, rounding and the 10 for step 8 |

##### Limits for the change lead

| **Time** | **Limit**                                                                                                       |
|----------|-----------------------------------------------------------------------------------------------------------------|
| 19:15    | Last start for backout C, a full restore of 14.22 onto pgprd01. This is the reserve, if pgprd02 will not start. |
| 20:45    | Last "go". Steps 9, 10, 11 and 13 need 74 minutes. If approval has not been given by now, back out.             |
| 21:00    | Last start for backout A or B. Backout B needs 59 minutes.                                                      |
| 22:00    | Portal and EDI must be open.                                                                                    |

#### 3. Work before the day

**How to read the commands in this runbook.** "Admin" is your own login, which has sudo. "Postgres" is a shell opened with sudo -iu postgres. Run anything longer than a minute inside tmux, so a dropped connection does not stop it. systemctl start postgresql@... returns without an error even when PostgreSQL fails to start, so always read the pg_lsclusters line that follows it. Settings and scripts for this change live in /opt/dba/chg044.

| **Item** | **When**              | **What**                                                                              | **Who**           |
|----------|-----------------------|---------------------------------------------------------------------------------------|-------------------|
| P1       | Fri, August 14        | Runbook to the Change Board (five working days, 3.1). Notice 1 to department managers | Winona, Timothy   |
| P2       | Mon, August 17, 09:00 | Staging trial of the new settings and objects                                         | Jordan, Brian     |
| P3       | Tue, August 18, 10:00 | Change Board meets. Result of P2 is reported                                          | Jordan            |
| P4       | Wed, August 19, 19:00 | Install 17 beside 14 on the three servers, with the new settings                      | Brian             |
| P5       | Wed, August 19, 20:00 | Correct net_price() and drop two extensions on 14                                     | Jordan            |
| P6       | Thu, August 20, 19:00 | pg_upgrade --check against the running pgprd01                                        | Brian             |
| P7       | Fri, August 21, 10:00 | Notice 2. Order desk prints the price sheet for the check                             | Timothy, Michelle |
| P8       | Sat, August 22, 14:30 | Readiness check                                                                       | Jordan, Brian     |

Nothing in P4 to P6 stops or slows 14 (IT-PR-04, 2.2).

##### P2. Staging trial

pgstg01 and pgstg02 were left on 17.10 after the rehearsal and have the same memory and disks as production.

On **pgstg01, then pgstg02** as **admin**. Put the attached file and Appendix A files A.1, A.2, A.3, A.7 and A.8 in /opt/dba/chg044 first. If staging has no pgprd.crt, add ssl = off to 90-staging.conf

cd /etc/postgresql/17/main

sudo cp -p postgresql.conf /opt/dba/chg044/postgresql.conf.rehearsal

sudo install -o postgres -g postgres -m 0644 /opt/dba/chg044/postgresql.conf postgresql.conf

echo "archive_command = '/bin/true'" \| sudo tee conf.d/90-staging.conf

sudo systemctl stop postgresql@17-main

sudo bash /opt/dba/chg044/hugepages.sh 17100

sudo systemctl start postgresql@17-main; pg_lsclusters

**Expect:** HugePages_Total: 17100, then 17 main 5432 online. 90-staging.conf keeps staging from writing to the production backup repository.

On **pgstg01** as **postgres**

psql -XAt -c "SHOW huge_pages_status" -c "SHOW shared_buffers"

psql -X -c "SELECT name, error FROM pg_file_settings WHERE error IS NOT NULL"

psql -f /opt/dba/chg044/a1_net_price.sql

psql -f /opt/dba/chg044/a2_dba_views.sql

psql -d tsp_ops -c "REFRESH MATERIALIZED VIEW CONCURRENTLY sales.mv_net_price"

/opt/dba/bin/pg_metrics.sh && /opt/dba/bin/stmt_snapshot.sh && echo both scripts ok

psql -d tsp_ops -x -c "SELECT \* FROM dba.v_checkpoint_stats"

psql -d tsp_ops -c "SELECT jobid, status, start_time, end_time FROM cron.job_run_details

WHERE jobid IN (4, 7) ORDER BY start_time DESC LIMIT 10"

**Expect:** on and 32GB, no error rows, a successful refresh, both scripts ok. Jobs 4 (purge) and 7 (route costing) show succeeded on 17.

Look for any other materialized view or index that calls one of our own functions. Run in tsp_ops, tsp_edi and tsp_reporting. Version 17 runs these with a restricted search path, so each such function must name its tables with the schema.

SELECT 'matview' AS kind, matviewname AS name, definition FROM pg_matviews

UNION ALL

SELECT 'index', indexrelid::regclass::text, pg_get_indexdef(indexrelid)

FROM pg_index WHERE indexprs IS NOT NULL OR indpred IS NOT NULL;

**Expect:** only mv_net_price, and indexes on plain columns or built-in functions. Correct anything else the way A.1 does, and test it here.

Time the purge with the new settings. Forty days removes about one week of rows, if the Saturday job has kept running on staging.

time psql -d tsp_ops -c "CALL warehouse.purge_snapshots(40)"

grep -A8 'vacuum of table "tsp_ops.warehouse.inventory_snapshot"' \\

/var/log/postgresql/postgresql-17-main.log

**Expect:** some hours later, index scans: 1 and an elapsed time to compare with today's 348 to 382 minutes.

On **pgstg02** as **postgres**. Try the new failover script, then rebuild pgstg02 as in the rehearsal

bash /opt/dba/chg044/failover_to_pgprd02.sh

**Expect:** "pgprd02 is now primary". Svetlana's team then repeats a short order desk and scanner check on pgstg01, since they signed off on the packaged settings.

##### P4. Install 17 beside 14

On **pgprd01, pgprd02 and pgdr01, one at a time** as **admin**

sudo install -d -o postgres -g postgres -m 0755 /opt/dba/chg044

echo 'create_main_cluster = false' \| sudo tee -a /etc/postgresql-common/createcluster.conf

sudo apt-get update

sudo apt-get install -s postgresql-17=17.10-1.pgdg22.04+1 postgresql-17-cron \\

postgresql-17-repack \| grep -E '^(Inst\|Remv)'

**Expect:** only new packages, and at most postgresql-common, postgresql-client-common and libpq5 upgraded. **Stop if any line names a postgresql-14 package.** The second command keeps the package from starting an unwanted server, as it did on staging.

sudo env NEEDRESTART_MODE=l apt-get install -y postgresql-17=17.10-1.pgdg22.04+1 \\

postgresql-17-cron postgresql-17-repack

sudo -u postgres pg_createcluster --locale=en_US.UTF-8 --encoding=UTF8 \\

--start-conf=manual 17 main -- --data-checksums

pg_lsclusters

**Expect:** "Data page checksums are enabled", then 14 main 5432 online and 17 main 5433 down. NEEDRESTART_MODE=l stops Ubuntu from restarting running services after the install.

Copy the attached postgresql.conf and the Appendix A files to /opt/dba/chg044, owned by postgres. Then, on the same server:

cd /etc/postgresql/17/main

sudo install -o postgres -g postgres -m 0644 /opt/dba/chg044/postgresql.conf postgresql.conf

sudo cp -p /etc/postgresql/14/main/pg_hba.conf /etc/postgresql/14/main/pg_ident.conf .

grep -n '/14/' \*.conf

**Expect:** no output from grep. Our pg_hba.conf differs from the packaged one. Without this copy the applications and the standbys cannot connect.

On **pgprd01 only** as **admin**. This holds back archiving until pgBackRest has been moved to 17. Step 11 removes it

echo "archive_command = ''" \| sudo tee /etc/postgresql/17/main/conf.d/99-chg044-window.conf

On **pgdr01 only** as **admin**. Text in Appendix B

sudo install -o postgres -g postgres -m 0644 /opt/dba/chg044/10-pgdr01.conf \\

/etc/postgresql/17/main/conf.d/10-pgdr01.conf

On **each of the three** as **postgres**. Proves that 17 accepts the file, and shows the huge pages it needs

/usr/lib/postgresql/17/bin/postgres -C shared_memory_size_in_huge_pages \\

-c config_file=/etc/postgresql/17/main/postgresql.conf

**Expect:** one number and no error. About 16,800 on pgprd01 and pgprd02 (must be 17,100 or less), about 8,400 on pgdr01 (must be 8,600 or less). If it is higher, raise vm.nr_hugepages in steps 3 and 9 to match.

##### P5. Correct net_price() and drop two extensions, on 14

The corrected function behaves the same on 14, so it goes in early and is carried over by the upgrade. adminpack does not exist in 17 and nobody uses it. pg_repack must be dropped and created again when the version moves. Do not run pg_repack between now and release.

On **pgprd01** as **postgres**

psql -d tsp_ops -c "SELECT relnamespace::regnamespace AS schema, relname FROM pg_class

WHERE oid IN (to_regclass('price_tier'), to_regclass('customer'))"

**Expect:** sales for both. The inventory does not say where customer lives. If it is in another schema, change sales.customer in A.1 to match before going on.

psql -d tsp_ops -c "SELECT count(\*), sum(net_price) FROM sales.mv_net_price"

psql -f /opt/dba/chg044/a1_net_price.sql

psql -d tsp_ops -c "REFRESH MATERIALIZED VIEW CONCURRENTLY sales.mv_net_price"

psql -d tsp_ops -c "SELECT count(\*), sum(net_price) FROM sales.mv_net_price"

psql -d tsp_ops -c "SET search_path = pg_catalog, pg_temp" \\

-c "SELECT sales.net_price(item_id, customer_id, CURRENT_DATE)

FROM sales.mv_net_price LIMIT 1"

psql -d postgres -c "DROP EXTENSION adminpack"

psql -d tsp_ops -c "DROP EXTENSION pg_repack"

**Expect:** the same count and sum before and after (unless a price changed in between), one price from the restricted search path that 17 uses, and DROP EXTENSION twice.

On **pgprd01, and again on pgprd02** as **postgres**. Save the 14 views for a backout, and look for settings kept outside the file

pg_dump -d tsp_ops --schema-only -t dba.v_checkpoint_stats -t dba.v_statement_io \\

-f /opt/dba/chg044/old14_views.sql

grep GRANT /opt/dba/chg044/old14_views.sql

psql -c "SELECT name, setting FROM pg_settings WHERE sourcefile LIKE '%postgresql.auto.conf'"

**Expect:** copy any GRANT lines to the end of A.2 in /opt/dba/chg044. The last query should list only primary_conninfo and primary_slot_name. Any other setting was made with ALTER SYSTEM and is not carried to 17. Decide whether it belongs in the new file.

##### P6. Check the upgrade against the running server

On **pgprd01** as **postgres**. It reads only. 14 stays up

bash /opt/dba/chg044/upg.sh --check

pg_lsclusters

**Expect:** "Performing Consistency Checks on Old Live Server", every line ok, and \*Clusters are compatible\*. 14 still online, 17 down. The check does not catch the old dba view. Step 3 drops it.

##### P8. Readiness, Saturday 14:30

On **pgprd01** as **postgres**

psql -X -f /opt/dba/chg044/repl.sql

df -h /var/lib/postgresql; ls -l /opt/dba/chg044

**Expect:** slots pgprd02 and pgdr01 both streaming and less than 16 MB behind. At least 250 GB free. Files A.1 to A.8 present.

On **pgbak01** as **pgbackrest**

pgbackrest --stanza=tsp-main info

grep -nE '^pg\[0-9\]+-(host\|path)' /etc/pgbackrest/pgbackrest.conf

**Expect:** status ok, last night's differential listed, database version 14. pg1-path=/var/lib/postgresql/14/main and pg1-host=pgprd01.

On **ordchk01** as **admin**. Confirm that every host can be reached

for h in web01 web02 edi01 app01 app02 wms01 pgbnc01 pgbnc02 pgprd01 pgprd02 pgdr01 pgbak01

do ssh \$h hostname -s; done

Confirm by phone that Winona, Helen, the four people doing checks and Timothy can be reached until 22:00. **Do not start if** a standby is not streaming, the last backup failed, P2 or P6 did not pass, or either approver cannot be reached.

#### 4. Steps in the window

Write the actual times on the record page (section 8) as you go. Brian can run every step alone if Jordan is not available. The change lead's decisions then pass to him.

##### Step 1. Stop the applications, pause the jobs

| **Who** | **Planned start** | **Planned duration**    | **Confirmed by**                                  |
|---------|-------------------|-------------------------|---------------------------------------------------|
| Brian   | 16:00             | 15 min (12 timed + 25%) | All units inactive, no client sessions on pgprd01 |

Jordan tells Timothy to send notice 3 (start of window). Then, in this order:

On **ordchk01** as **admin**

for h in web01 web02; do ssh -t \$h sudo systemctl stop portal.service; done

ssh -t edi01 sudo systemctl stop edigw.service

for h in app01 app02; do ssh -t \$h sudo systemctl stop orddesk.service; done

ssh -t wms01 sudo systemctl stop wmsd.service

ssh -t app02 sudo systemctl stop finextract.timer

for h in pgbnc01 pgbnc02; do ssh -t \$h sudo systemctl stop pgbouncer.service; done

On **pgprd01** as **postgres**. Pause the database jobs, the purge among them, and the crontab

psql -d tsp_ops -c "UPDATE cron.job SET active = false"

crontab -l \> /opt/dba/chg044/crontab.before && crontab -r

psql -X -c "SELECT pid, datname, usename, application_name, client_addr, state

FROM pg_stat_activity

WHERE backend_type = 'client backend' AND pid \<\> pg_backend_pid()"

**Expect:** UPDATE 4, then no rows. If a session remains, find its owner. A net price refresh ends by itself within seconds.

On **pgprd02** as **postgres**

crontab -l \> /opt/dba/chg044/crontab.before && crontab -r

On **pgbak01** as **pgbackrest**. Keeps tonight's 22:30 and Sunday's 01:00 backups from colliding with ours

crontab -l \> \~/crontab.chg044 && crontab -r

##### Step 2. Final 14.22 backup

| **Who** | **Planned start** | **Planned duration**    | **Confirmed by**                                                |
|---------|-------------------|-------------------------|-----------------------------------------------------------------|
| Brian   | 16:15             | 27 min (21 timed + 25%) | pgbackrest info lists it, started after step 1 ended, status ok |

This is the backup IT-PR-04, 6.3 asks for. Do not start it until step 1 is confirmed.

On **pgbak01** as **pgbackrest**. In tmux

pgbackrest --stanza=tsp-main --type=diff backup

pgbackrest --stanza=tsp-main info

**Expect:** "backup command end: completed successfully". The last entry is today's diff backup, with a start time later than the end of step 1.

**If it fails,** run it once more. No backup, no upgrade: go to backout A.

##### Step 3. Stop 14 on all three servers, set huge pages on pgprd01

| **Who** | **Planned start** | **Planned duration**  | **Confirmed by**                                    |
|---------|-------------------|-----------------------|-----------------------------------------------------|
| Brian   | 16:42             | 5 min (4 timed + 25%) | Latest checkpoint location is the same on all three |

On **pgprd01** as **postgres**. Drop the two views that 17 cannot load. They come back in step 5

psql -d tsp_ops -c "DROP VIEW dba.v_checkpoint_stats" -c "DROP VIEW dba.v_statement_io"

psql -XAt -d tsp_ops -c "SELECT count(\*) FROM pg_extension WHERE extname = 'pg_repack'"

psql -XAt -d postgres -c "SELECT count(\*) FROM pg_extension WHERE extname = 'adminpack'"

psql -X -f /opt/dba/chg044/repl.sql

**Expect:** DROP VIEW twice, 0, 0, and both standbys streaming.

On **pgprd01 first** as **admin**. Primary first, so that the standbys receive its last record

sudo systemctl stop postgresql@14-main; pg_lsclusters

sudo ls /var/lib/postgresql/14/main/pg_wal/archive_status \| grep -c '\\ready\$'

**Expect:** 14 main 5432 down, and 0 WAL files still waiting to be archived.

On **pgprd02, then pgdr01** as **admin**

sudo systemctl stop postgresql@14-main; pg_lsclusters

On **pgprd01, pgprd02 and pgdr01** as **postgres**

/usr/lib/postgresql/14/bin/pg_controldata /var/lib/postgresql/14/main \\

\| grep -E 'cluster state\|Latest checkpoint location'

**Expect:** shut down on pgprd01 and shut down in recovery on the other two. **Latest checkpoint location is identical on all three.** Write it on the record page. If one differs, start 14 again on that standby and on pgprd01, wait for repl.sql to show it streaming, and repeat this step. Do not go on until pgprd02 matches.

On **pgprd01 only** as **admin**. Huge pages for 32 GB of shared buffers. Leave pgprd02 as it is for now

sudo bash /opt/dba/chg044/hugepages.sh 17100

**Expect:** HugePages_Total: 17100. If it is lower, run the command once more, then go on. Step 5 shows whether it was enough.

##### Step 4. Upgrade pgprd01 to 17.10

| **Who** | **Planned start** | **Planned duration**  | **Confirmed by**   |
|---------|-------------------|-----------------------|--------------------|
| Brian   | 16:47             | 8 min (6 timed + 25%) | "Upgrade Complete" |

On **pgprd01** as **postgres**. In tmux

bash /opt/dba/chg044/upg.sh --check \| tail -1

time bash /opt/dba/chg044/upg.sh

**Expect:** \*Clusters are compatible\*, then "Upgrade Complete" after about six minutes. Extension updates are announced. Ignore its advice on vacuumdb (step 6 does it) and on delete_old_cluster.sh (not before September 2).

Never start 14 on pgprd01 again once 17 has been started there. The two share the same files.

**If it stops before the line "Linking user relation files",** 14 on pgprd01 is unharmed. Read the log file it names. If the cause is clear and it is before 18:00, correct it, empty the new cluster and run step 4 once more:

\[ "\$(hostname -s)" = pgprd01 \] && rm -rf /var/lib/postgresql/17/main

/usr/lib/postgresql/17/bin/initdb -D /var/lib/postgresql/17/main --data-checksums \\

--locale=en_US.UTF-8 --encoding=UTF8 --auth-local=peer --auth-host=scram-sha-256

Otherwise go to backout A. **If it stops at or after that line,** go to backout B.

##### Step 5. Start 17, update extensions, put back the views

| **Who** | **Planned start** | **Planned duration**  | **Confirmed by**                                                |
|---------|-------------------|-----------------------|-----------------------------------------------------------------|
| Jordan  | 16:55             | 9 min (7 timed + 25%) | Version 17.10, no configuration errors, both metric scripts run |

On **pgprd01** as **admin**. 14 is barred from starting, and 17 starts with the server from now on

echo disabled \| sudo tee /etc/postgresql/14/main/start.conf

echo auto \| sudo tee /etc/postgresql/17/main/start.conf

sudo systemctl daemon-reload

sudo systemctl start postgresql@17-main; pg_lsclusters

**Expect:** 17 main 5432 online. If it is down, read /var/log/postgresql/postgresql-17-main.log.

On **pgprd01** as **postgres**

cd /var/lib/postgresql

psql -XAt -c "SELECT version()" -c "SHOW huge_pages_status" -c "SHOW data_checksums"

psql -X -c "SELECT name, error FROM pg_file_settings WHERE error IS NOT NULL"

psql -v ON_ERROR_STOP=1 -f update_extensions.sql

psql -d tsp_ops -c "CREATE EXTENSION pg_repack"

psql -f /opt/dba/chg044/a2_dba_views.sql

/opt/dba/bin/pg_metrics.sh && /opt/dba/bin/stmt_snapshot.sh && echo both scripts ok

psql -d tsp_ops -c "\dx" -c "SELECT jobid, active FROM cron.job ORDER BY jobid"

**Expect:** PostgreSQL 17.10, on, on, no error rows, ALTER EXTENSION four times, CREATE VIEW twice, both scripts ok. Versions: btree_gist 1.7, pg_cron 1.6, pg_repack 1.5.2, pg_stat_statements 1.11. All four jobs f.

**If huge_pages_status is off,** stop 17, run hugepages.sh 17100 again as in step 3, and start 17 again. Try once. If it is still off, go on and note it: 17 runs correctly without them, and a restart can be planned later.

The log will repeat "archive_mode enabled, yet archiving is not configured". That is expected until step 11.

##### Step 6. Build statistics, refresh net prices

| **Who** | **Planned start** | **Planned duration**    | **Confirmed by**                              |
|---------|-------------------|-------------------------|-----------------------------------------------|
| Jordan  | 17:04             | 57 min (45 timed + 25%) | No table without statistics. Refresh succeeds |

On **pgprd01** as **postgres**. In tmux. PGOPTIONS keeps this to the sampling level that was rehearsed

time PGOPTIONS='-c default_statistics_target=100' \\

/usr/lib/postgresql/17/bin/vacuumdb --all --analyze-in-stages --jobs=8

psql -XAt -d tsp_ops -c "SELECT count(\*) FROM pg_stat_user_tables WHERE last_analyze IS NULL"

psql -d tsp_ops -c "REFRESH MATERIALIZED VIEW CONCURRENTLY sales.mv_net_price"

**Expect:** in the rehearsal stage 1 ended at 2 minutes, stage 2 at 8 and stage 3 at 45. Then 0 and REFRESH MATERIALIZED VIEW. Do not begin the checks before stage 3 is done. Lookups are slow until then.

**If the refresh reports a missing relation,** the corrected net_price() is not in place. Run A.1 and refresh again. Without it the order desk shows old prices.

##### Step 7. Application checks

| **Who**                               | **Planned start** | **Planned duration**    | **Confirmed by**                      |
|---------------------------------------|-------------------|-------------------------|---------------------------------------|
| Svetlana, Michelle, Edward, Agnieszka | 18:01             | 50 min (40 timed + 25%) | All five checks passed and initialled |

The checks use the check instances on ordchk01 and two handhelds pointed at it, which connect straight to pgprd01. The production applications stay down. Run them in this order. Cancel or reverse every test order afterward, as these are real rows in the production database.

| **Start** | **Check**          | **Who**        | **Plan (min)** | **What passes**                                                                            | **Initials** |
|-----------|--------------------|----------------|----------------|--------------------------------------------------------------------------------------------|--------------|
| 18:01     | Order desk         | Michelle Ryan  | 15             | Enter, price, change and release an order. Prices match the sheet in the order desk binder |              |
| 18:16     | Warehouse scanners | Edward Hicks   | 17.5           | Pick, short and load one order on two handhelds. Lot trace on one lot                      |              |
| 18:33     | EDI gateway        | Svetlana Kelly | 6.25           | Replay one 850. The 855 reaches the test mailbox                                           |              |
| 18:39     | Customer portal    | Svetlana Kelly | 7.5            | Log in as the test account, place and cancel an order                                      |              |
| 18:47     | Finance extract    | Agnieszka Cook | 3.75           | Run the daily extract. The control total agrees                                            |              |

**If a check fails,** Jordan has until the latest "go" to correct it and repeat that check. If it cannot be corrected by then, back out.

##### Step 8. GO / NO-GO

| **Who**          | **Planned start** | **Planned duration** | **Confirmed by**                       |
|------------------|-------------------|----------------------|----------------------------------------|
| Winona and Helen | 18:51             | decision, 10 min     | Spoken approval of both, time recorded |

Jordan puts these questions to Winona and Helen. Every answer must be yes.

| ☐   | Did all five application checks pass?                                                    |
|-----|------------------------------------------------------------------------------------------|
| ☐   | Are steps 1 to 6 confirmed, with the 14.22 backup complete and listed?                   |
| ☐   | Is the PostgreSQL log on pgprd01 free of errors that nobody can explain?                 |
| ☐   | Is pgprd02 still stopped on 14.22, as step 3 left it? pg_lsclusters there shows 14 down. |
| ☐   | Is it 20:45 or earlier?                                                                  |

On **pgprd01** as **postgres**. For the third question

grep -E 'ERROR\|FATAL\|PANIC' /var/log/postgresql/postgresql-17-main.log \| tail -20

**Go:** both approve aloud, and Jordan records the time and the names. Continue with step 9. **No-go:** begin backout B (section 5), no later than 21:00. Jordan tells Timothy to send notice 5.

##### Step 9. POINT OF NO RETURN. Rebuild pgprd02 on 17

| **Who** | **Planned start** | **Planned duration**    | **Confirmed by**                                     |
|---------|-------------------|-------------------------|------------------------------------------------------|
| Brian   | 19:01             | 48 min (38 timed + 25%) | pg_basebackup reaches 100% and returns without error |

**POINT OF NO RETURN.** This step deletes the 14.22 database on pgprd02, and the planned backout with it. Do not begin without the spoken approval of Winona Carter and Helen Rice, recorded with the time (IT-PR-04, 6.2).

On **pgprd02** as **admin**. Check the host name in your prompt before you press Enter

\[ "\$(hostname -s)" = pgprd02 \] && sudo -u postgres rm -rf /var/lib/postgresql/14/main \\

/var/lib/postgresql/17/main

df -h /var/lib/postgresql

echo disabled \| sudo tee /etc/postgresql/14/main/start.conf

echo auto \| sudo tee /etc/postgresql/17/main/start.conf

sudo systemctl daemon-reload

sudo bash /opt/dba/chg044/hugepages.sh 17100

**Expect:** at least 700 GB free, and HugePages_Total: 17100.

On **pgprd02** as **postgres**. In tmux

time /usr/lib/postgresql/17/bin/pg_basebackup -h pgprd01 -U replicator \\

-D /var/lib/postgresql/17/main -X stream -c fast -C -S pgprd02 -R -P

**Expect:** the count climbs to 100% in about 38 minutes and the prompt returns without an error.

**If it fails,** there is time for one full second attempt if it starts by 20:45. Clear the way, then run the command again:

On **pgprd01** as **postgres**

psql -c "SELECT pg_drop_replication_slot('pgprd02')"

On **pgprd02** as **postgres**

\[ "\$(hostname -s)" = pgprd02 \] && rm -rf /var/lib/postgresql/17/main

If the second attempt fails too, call Winona. There is no on-site standby, so 7.1 does not allow release, and a restore of 14.22 (backout C) would end well after 22:00.

##### Step 10. Start pgprd02, let it catch up

| **Who** | **Planned start** | **Planned duration**  | **Confirmed by**                                        |
|---------|-------------------|-----------------------|---------------------------------------------------------|
| Brian   | 19:49             | 5 min (4 timed + 25%) | Streaming, less than 16 MB behind, twice a minute apart |

On **pgprd02** as **admin**

sudo systemctl start postgresql@17-main; pg_lsclusters

sudo -u postgres psql -XAt -c "SELECT pg_is_in_recovery()" -c "SHOW huge_pages_status" \\

-c "SHOW hot_standby_feedback"

**Expect:** 17 main 5432 online,recovery, then t, on, on.

On **pgprd01** as **postgres**. Run twice, a minute apart

psql -X -f /opt/dba/chg044/repl.sql

**Expect:** slot pgprd02, streaming, less than 16 MB behind both times. This meets condition (b) for release.

##### Step 11. Move pgBackRest to 17 and check it

| **Who** | **Planned start** | **Planned duration**  | **Confirmed by**                       |
|---------|-------------------|-----------------------|----------------------------------------|
| Brian   | 19:54             | 4 min (3 timed + 25%) | stanza-upgrade and check both complete |

On **pgprd01, pgprd02 and pgbak01** as **admin**

sudo sed -i.chg044 's#/var/lib/postgresql/14/main#/var/lib/postgresql/17/main#' \\

/etc/pgbackrest/pgbackrest.conf

grep -n 'pg1-path' /etc/pgbackrest/pgbackrest.conf

**Expect:** pg1-path=/var/lib/postgresql/17/main on all three.

On **pgprd01** as **admin**. Turn archiving on

sudo rm /etc/postgresql/17/main/conf.d/99-chg044-window.conf

sudo systemctl reload postgresql@17-main

sudo -u postgres psql -XAt -c "SHOW archive_command"

**Expect:** pgbackrest --stanza=tsp-main archive-push %p.

On **pgbak01** as **pgbackrest**

pgbackrest --stanza=tsp-main stanza-upgrade

pgbackrest --stanza=tsp-main check

**Expect:** both end with "completed successfully". stanza-upgrade is refused if 17 is not running on pgprd01. check fails if archiving is still held back.

##### Step 12. Start the full 17 backup (runs in the background)

| **Who** | **Planned start** | **Planned duration**    | **Confirmed by**                 |
|---------|-------------------|-------------------------|----------------------------------|
| Brian   | 19:58             | 90 min (72 timed + 25%) | Log shows the backup has started |


… (the rest is in the original file)

## postgresql.conf

[Open the file](output/postgresql.conf) · CONF file, 10 KB

```
# -----------------------------
# PostgreSQL configuration file
# -----------------------------
# /etc/postgresql/17/main/postgresql.conf   pgprd01, pgprd02 (kept identical)
# PostgreSQL 17.10. CHG-2026-044, upgrade from 14.22 on 2026-08-22.
#
# Settings still at the packaged default are left out of this file.
# Change notes are inline, newest wording wins.
#
# How to read the notes:
#   CHANGED   value differs from the 14 file
#   ADDED     setting was not in the 14 file
#   REMOVED   setting is gone. It is shown commented out and must stay that way:
#             version 17 does not start if it finds any of these names.
#   no tag    carried forward from the 14 file unchanged
#
# pgdr01 has 64 GB and takes this same file plus a short override in
# conf.d/10-pgdr01.conf. The text of the override is in the runbook, Appendix B.
#
# This file needs vm.nr_hugepages = 17100 (2 MB pages) on pgprd01 and pgprd02,
# in /etc/sysctl.d/30-postgresql.conf. The present 8600 is too small for it.

#------------------------------------------------------------------------------
# FILE LOCATIONS
#------------------------------------------------------------------------------

data_directory = '/var/lib/postgresql/17/main'          # CHANGED path, 14 to 17
hba_file = '/etc/postgresql/17/main/pg_hba.conf'        # CHANGED path, 14 to 17
ident_file = '/etc/postgresql/17/main/pg_ident.conf'    # CHANGED path, 14 to 17
external_pid_file = '/var/run/postgresql/17-main.pid'   # CHANGED path, 14 to 17

#------------------------------------------------------------------------------
# CONNECTIONS AND AUTHENTICATION
#------------------------------------------------------------------------------

listen_addresses = '*'
port = 5432                             # the package creates 17/main on 5433. Applications need 5432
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
# sized for 128 GB, fitted to pgprd01 and pgprd02 on 2026-05-16

shared_buffers = 32GB                   # CHANGED from 16GB. A quarter of 128 GB
huge_pages = try                        # vm.nr_hugepages in /etc/sysctl.d/30-postgresql.conf must be 17100.
                                        #   If too few are free, "try" starts without them and says nothing.
                                        #   Check after a start: SHOW huge_pages_status  (want: on)
temp_buffers = 16MB
work_mem = 32MB                         # CHANGED from 24MB. A modest rise: 300 connections share it, and since
                                        #   version 15 a hash may use twice this (hash_mem_multiplier = 2.0)
maintenance_work_mem = 2GB              # CHANGED from 256MB. The 2022-11 cut was for the 64 GB servers.
                                        #   Used by index builds, reindex and manual vacuum
autovacuum_work_mem = 1GB               # ADDED. Was following maintenance_work_mem at 256MB, which made the
                                        #   cleanup after the Saturday purge pass over the indexes 3 times.
                                        #   Want 1 pass. At most 4 workers x 1GB
vacuum_buffer_usage_limit = 16MB        # ADDED. Version 14 gave vacuum a fixed 256kB of buffers. A larger
                                        #   ring means fewer forced WAL flushes during the purge cleanup
max_stack_depth = 6MB
dynamic_shared_memory_type = posix

# - Disk -

temp_file_limit = 80GB

# - Kernel Resources -

max_files_per_process = 2000

# - Cost-Based Vacuum Delay -

vacuum_cost_limit = 1000                # left alone: it accounts for under half an hour of the
                                        #   six the purge cleanup takes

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
#old_snapshot_threshold = 6h            # REMOVED, gone in 17. The case behind it (CHG-2022-118, a finance
                                        #   session left open over a weekend) is covered by
                                        #   idle_in_transaction_session_timeout = 30min below

#------------------------------------------------------------------------------
# WRITE-AHEAD LOG
#------------------------------------------------------------------------------

wal_level = replica
fsync = on
synchronous_commit = on
full_page_writes = on
wal_log_hints = on
wal_compression = lz4                   # CHANGED from on (= pglz). New choice since 15, less CPU for similar size
wal_buffers = 16MB

# - Checkpoints -

checkpoint_timeout = 10min
checkpoint_completion_target = 0.9
max_wal_size = 32GB                     # CHANGED from 8GB. 59 to 67 checkpoints a week were forced early by WAL
                                        #   volume, mostly 23:00-05:00 and in the purge. Crash recovery may take
                                        #   some minutes longer
min_wal_size = 4GB                      # CHANGED from 2GB. Keeps more WAL files for reuse ahead of the night peak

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
max_slot_wal_keep_size = 120GB          # 120 + 32 GB of WAL at worst still fits the 284 GB free on the volume
wal_sender_timeout = 60s

# - Primary Server -

synchronous_standby_names = ''          # async, both standbys
#vacuum_defer_cleanup_age = 50000       # REMOVED, gone since 16. Replaced by hot_standby_feedback = on below

# - Standby Servers -

#promote_trigger_file = '/var/lib/postgresql/promote_me'    # REMOVED, gone since 16. Touching the file no longer
                                        #   promotes. failover_to_pgprd02.sh now calls pg_promote()
hot_standby = on
max_standby_archive_delay = 300s
max_standby_streaming_delay = 300s
hot_standby_feedback = on               # CHANGED from off. Takes over from vacuum_defer_cleanup_age, so reports on
                                        #   pgprd02 are not cancelled by cleanup. A very long report there now
                                        #   holds back vacuum on pgprd01. Off on pgdr01, which has no readers

#------------------------------------------------------------------------------
# QUERY TUNING
#------------------------------------------------------------------------------

random_page_cost = 1.1                  # NVMe
effective_cache_size = 96GB             # CHANGED from 48GB. Three quarters of 128 GB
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

cluster_name = '17/main'                # CHANGED from 14/main

#------------------------------------------------------------------------------
# STATISTICS
#------------------------------------------------------------------------------

track_io_timing = on
track_functions = pl
track_activity_query_size = 4096
#stats_temp_directory = '/var/run/postgresql/14-main.pg_stat_tmp'   # REMOVED, gone since 15. Statistics are now
                                        #   kept in shared memory. Nothing replaces it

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

idle_in_transaction_session_timeout = 30min     # now also the cover for old_snapshot_threshold. Do not turn off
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

include_dir = 'conf.d'                  # empty on pgprd01 and pgprd02. pgdr01 keeps 10-pgdr01.conf there
```
