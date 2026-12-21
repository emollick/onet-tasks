# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PG17\_Upgrade\_Runbook\_CHG-2026-044.docx

[Open the file](output/PG17_Upgrade_Runbook_CHG-2026-044.docx) · Word document, 70 KB

Order and warehouse databases: pgprd01, pgprd02 and pgdr01

| **Change**   | **Window (Tier 1)**                     | **Change lead**        | **Second administrator** | **Change Board**              |
|--------------|-----------------------------------------|------------------------|--------------------------|-------------------------------|
| CHG-2026-044 | Saturday 22 August 2026, 16:00 to 22:00 | Jordan Rios, ext. 4117 | Brian Mendez, ext. 4112  | Tuesday 18 August 2026, 10:00 |

| **The evening in six times** |                                                                                   |
|------------------------------|-----------------------------------------------------------------------------------|
| 16:00                        | Applications stop                                                                 |
| 18:59                        | Go / no-go                                                                        |
| 19:04                        | Point of no return (step S11)                                                     |
| 20:24                        | Planned release, with the 25 per cent included. 96 minutes are left in the window |
| 20:40                        | Last moment for a "go". Later than this, the release would fall after 22:00       |
| 21:00                        | Last moment to begin the backout. It takes 59 minutes                             |

###### Contents

1\. What is changing, and what the Board decides 2

2\. Timetable for Saturday 22 August 3

3\. People and notices 4

4\. Before the day 5

5\. Steps in the window 10

6\. Backout 17

7\. Release conditions 21

8\. After the change 22

Appendix A. Text of the changed objects, scripts and files 27

Appendix B. Values for pgdr01 30

Appendix C. Record of the change 31

#### 1. What is changing, and what the Board decides

The production PostgreSQL servers go from 14.22 to 17.10. Version 14 leaves support in November 2026. pgprd01 is upgraded in place with pg_upgrade. The on-site standby pgprd02 is then built new from it, in the same window. The off-site standby pgdr01 is rebuilt on Sunday 23 August.

| **System**               | **Who is affected**                                  | **Out of service**                   |
|--------------------------|------------------------------------------------------|--------------------------------------|
| Order desk               | Order desk and sales staff                           | Saturday 16:00 to 20:24              |
| Customer portal, EDI     | Hotels, hospitals, retail customers                  | Saturday 16:00 to 20:24              |
| Warehouse scanners       | Night warehouse                                      | Saturday 16:00 to 20:24              |
| Finance extract, reports | Finance, report readers on pgprd02                   | Saturday 16:00 to 20:24              |
| Off-site standby         | No users. No off-site copy on 17 until it is rebuilt | Saturday 16:50 to Sunday about 13:30 |

##### What users should notice

- **Saturday purge.** The cleanup after it ran 348 to 382 minutes in the baseline because it read the indexes of the snapshot table three times. With the new memory setting it reads them once. The trial on 17 August (P1) gives the first measured time.

- **Lot lookups and order recall.** Both ask for a list of lots, items or orders at once. Version 17 searches an index for such a list in fewer steps, and twice the memory is now given to the cache. The rehearsal did not measure this. We shall know on Monday 24 August (F6).

##### Decisions asked of the Board on 18 August

1.  **Exception to IT-PR-04, 8.2.** The disks of pgprd02 and pgdr01 cannot hold both versions (463 GB used, 284 GB free). The version 14 data on pgprd02 must be deleted in step S11, and on pgdr01 on Sunday, not seven days after release. The packages on all servers, and the version 14 files on pgprd01, stay until 31 August.

2.  **Point of no return.** It is step S11, planned for 19:04. Until then version 14 waits intact on pgprd02. Winona Carter and Helen Rice must be reachable by telephone from 18:45 to 20:45 to give spoken approval.

3.  **Backout without an on-site standby.** If we back out after step S7, version 14 returns on pgprd02 alone, and pgprd01 rejoins as standby about an hour later. IT-PR-04, 7.1 asks for a standby before release of a new version. This plan reads it as not applying to a backout. The Board is asked to confirm.

##### What has been tried, and what has not

**On staging, at full size (24 and 25 July):** pg_upgrade, statistics, the pgprd02 rebuild and the backup steps. The timings in this plan come from there. The applications were tested on 17.10 from 28 to 31 July.

**On small test databases only:** the new postgresql.conf, the corrected objects and scripts, and the database and backup commands of steps P3 to P8, S2 to S15, both backouts and the follow-up. They worked on 17.10 and 14.23 (14.22 was not to be had). The package installation, the huge page setting, the application services and pgbouncer could not be tried there. Step P1 tries the configuration, the objects and the memory setting on staging, at full size, the day before the Board meets.

#### 2. Timetable for Saturday 22 August

| **Step** | **What**                                                         | **Who**             | **Base (min)** | **Planned (min)** | **Start** | **End**   | **Start no later than** |
|----------|------------------------------------------------------------------|---------------------|----------------|-------------------|-----------|-----------|-------------------------|
| S1       | Stop the applications                                            | B. Mendez           | 12             | 15                | 16:00     | 16:15     | 17:36                   |
| S2       | Differential backup of version 14                                | B. Mendez           | 21             | 27                | 16:15     | 16:42     | 17:51                   |
| S3       | Drop the two objects that block the upgrade                      | B. Mendez           | 2\*            | 3                 | 16:42     | 16:45     | 18:18                   |
| S4       | Stop version 14 everywhere, compare positions                    | B. Mendez           | 4              | 5                 | 16:45     | 16:50     | 18:21                   |
| S5       | Run pg_upgrade on pgprd01                                        | B. Mendez           | 6              | 8                 | 16:50     | 16:58     | 18:26                   |
| S6       | New configuration and kernel memory on pgprd01                   | B. Mendez           | 4\*            | 5                 | 16:58     | 17:03     | 18:34                   |
| S7       | Start 17, update extensions, load corrected objects              | B. Mendez           | 7              | 9                 | 17:03     | 17:12     | 18:39                   |
| S8       | Rebuild the statistics, all three passes                         | B. Mendez           | 45             | 57                | 17:12     | 18:09     | 18:48                   |
| S9       | Application checks                                               | S. Kelly and others | 40             | 50                | 18:09     | 18:59     | 19:45                   |
| S10      | GO / NO-GO                                                       | W. Carter, H. Rice  | 4\*            | 5                 | 18:59     | 19:04     | 20:35                   |
| S11      | POINT OF NO RETURN: delete 14 on pgprd02                         | B. Mendez           | 2\*            | 3                 | 19:04     | 19:07     | 20:40                   |
| S12      | Move the backup stanza to 17 and check it                        | B. Mendez           | 3              | 4                 | 19:07     | 19:11     | 20:43                   |
| S13      | Build the standby on pgprd02                                     | B. Mendez           | 38             | 48                | 19:11     | 19:59     | 20:47                   |
| S14      | Start the standby, confirm it has caught up                      | B. Mendez           | 4              | 5                 | 19:59     | 20:04     | 21:35                   |
| S15      | Start the full backup, turn the jobs on                          | B. Mendez           | 2\*            | 3                 | 20:04     | 20:07     | 21:40                   |
| S16      | Start the applications                                           | B. Mendez           | 13             | 17                | 20:07     | 20:24     | 21:43                   |
| S17      | Release                                                          | J. Rios             |                |                   | 20:24     |           | 22:00                   |
|          | Full backup of 17, in the background beside S15 to S17 and after |                     | 72             | 90, not added     | 20:04     | 21:34     |                         |
|          | **Total**                                                        |                     | **207**        | **264**           | **16:00** | **20:24** |                         |

**How the times were worked out.** Base times come from the July rehearsal, the failover exercise of 14 March and the June patching. Each is raised by 25 per cent (IT-PR-04, 5.1) and rounded up to a whole minute. The five marked \* have no earlier figure. They are allowances, to be timed on staging in P1.

**"Start no later than"** is the planned start plus the 96 minutes of room. A step begun by that time still allows release by 22:00. If a step runs over, look there first.

**Scheduled jobs that fall in the window** are held beforehand (P8): the price refresh every 15 minutes, the metrics every 5 minutes, the 17:30 snapshot purge, the 22:30 differential backup and the Sunday 01:00 full backup. The purge is run by hand on Sunday (F4). The full backup begun in S15 takes the place of the Sunday one.

#### 3. People and notices

| **Name**       | **Ext.** | **Part on the evening**                                                                                                  | **Needed**                      |
|----------------|----------|--------------------------------------------------------------------------------------------------------------------------|---------------------------------|
| Jordan Rios    | 4117     | Change lead. Reads each result, calls the go / no-go, gives word for notices                                             | 15:30 to release                |
| Brian Mendez   | 4112     | At the keyboard for all steps. If the lead is absent, carries on from this runbook and calls Winona Carter for decisions | 15:30 to release                |
| Winona Carter  | 4100     | Go / no-go and point of no return                                                                                        | 18:45 to 20:45, by telephone    |
| Helen Rice     | 4010     | Go / no-go and point of no return                                                                                        | 18:45 to 20:45, by telephone    |
| Edward Hicks   | 4310     | Scanner check, two handhelds. Tells the night crew                                                                       | 18:00 to 19:00, then at release |
| Michelle Ryan  | 4230     | Order desk check. Tells sales staff                                                                                      | 18:15 to 19:00, then at release |
| Svetlana Kelly | 4120     | EDI and portal checks                                                                                                    | 18:30 to 19:00                  |
| Agnieszka Cook | 4050     | Finance extract check                                                                                                    | 18:45 to 19:00                  |
| Timothy George | 4101     | Notices, status page, tickets                                                                                            | 16:00, go / no-go, release      |

##### Notices

| **When**                        | **To**                                              | **By**                          | **Text**                                                                                                                                                                          |
|---------------------------------|-----------------------------------------------------|---------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Friday 14 August                | All department managers                             | T. George                       | Order desk, portal, scanners, EDI, finance extract and reports are stopped on Saturday 22 August from 16:00 to 22:00 for a database upgrade. We expect to be back by about 20:30. |
| Friday 21 August, 10:00         | Order desk, night warehouse, finance, EDI customers | T. George                       | Reminder: the systems stop tomorrow at 16:00. Finish and save orders before then. EDI files sent during the stop are processed afterward.                                         |
| Saturday 22 August, 16:00       | Same, and the status page                           | T. George, on word from J. Rios | The upgrade has begun. Order systems are stopped. Expected back by about 20:30, at the latest 22:00.                                                                              |
| Saturday, on a backout decision | Same, and the status page                           | T. George, on word from J. Rios | The upgrade has been stopped and the previous version is being put back. Expected back by \[time\].                                                                               |
| Saturday, at release (20:24)    | Same, and the status page                           | T. George, on word from J. Rios | The systems are open again. Report anything slow or wrong to the service desk, ext. 4101.                                                                                         |

#### 4. Before the day

None of this stops or slows a running Tier 1 service (IT-PR-04, 2.2). P1 is on staging. Database changes for the applications are frozen from Wednesday 19 August until release. By Monday 17 August, S. Kelly tells J. Rios of any made since 24 July, because the rehearsal copy did not have them.

##### How to read the commands

- Each block names the host and the account. **your account** is your own administrator account with sudo. **postgres** means after sudo -iu postgres. **pgbackrest** means after sudo -iu pgbackrest.

- Where a block names more than one host, run it on each in the order given.

- Run everything on the database and backup hosts inside tmux new -s chg044, so that a lost connection does not stop the work.

- A backslash at the end of a line means the command goes on in the next line. Copy both.

- If a result is not as described, stop and tell Jordan before you go on.

##### P1 Try the new file and the corrected objects on staging

| **When:** Monday 17 August | **Who:** B. Mendez, J. Rios | Confirmed by: the results below, reported to the Board on Tuesday |
|----------------------------|-----------------------------|-------------------------------------------------------------------|

Copy the new postgresql.conf and the files of Appendix A to \~/chg044 on both staging hosts first. While you work, time the actions that steps S3, S6, S11 and S15 need and give Jordan the figures. They replace the allowances in section 2.

**pgstg01 and pgstg02** as your account

cd /etc/postgresql/17/main

sudo cp -p postgresql.conf postgresql.conf.rehearsal

sudo install -o postgres -g postgres -m 644 \~/chg044/postgresql.conf postgresql.conf

sudo tee conf.d/99-staging.conf \<\<'END'

ssl_cert_file = '/etc/ssl/certs/ssl-cert-snakeoil.pem'

ssl_key_file = '/etc/ssl/private/ssl-cert-snakeoil.key'

archive_command = '/bin/true'

END

sudo sed -i.chg044 's/^vm\\nr_hugepages.\*/vm.nr_hugepages = 17200/' \\

/etc/sysctl.d/30-postgresql.conf

sudo systemctl stop postgresql@17-main

sudo sysctl -p /etc/sysctl.d/30-postgresql.conf

sudo systemctl start postgresql@17-main

sudo -iu postgres psql -c "SHOW huge_pages_status" -c "SHOW shared_buffers"

**Expect:** Both servers start. huge_pages_status is on, shared_buffers is 32GB. archive_command is set to /bin/true so that staging cannot write to the production stanza.

**pgstg01** as postgres

psql -d tsp_ops -f \~/chg044/v17_objects.sql

psql -d tsp_ops -c "REFRESH MATERIALIZED VIEW CONCURRENTLY sales.mv_net_price"

psql -d tsp_ops -c "SELECT jobid, status, count(\*), max(start_time) FROM cron.job_run_details

WHERE start_time \> '2026-07-25' GROUP BY 1, 2 ORDER BY 1, 2"

**Expect:** The two views, the function and the refresh succeed. The last line of the file fails with "pg_repack already exists": staging has had it since the rehearsal. In the job list, only job 1 (the refresh) has failures, and none after today. If job 4 or 7 has failed, tell Jordan before the Board meets.

**pgstg01** as postgres

psql -d tsp_ops -c "CALL warehouse.purge_snapshots(40)"

\# when autovacuum has finished with the table:

grep -A20 'automatic vacuum of table "tsp_ops.warehouse.inventory_snapshot"' \\

/var/log/postgresql/postgresql-17-main.log \| grep -E 'automatic\|elapsed'

**Expect:** Removes about a week of rows, as a Saturday purge does. The last entry says "index scans: 1". Give Jordan the elapsed time for the Board. Production takes 348 to 382 minutes with 3 index scans.

**pgstg02** as postgres

bash \~/chg044/failover_to_pgprd02.sh

**Expect:** Prints "pgprd02 is now primary" (the text is fixed, the server is pgstg02). This breaks the staging pair on purpose. Rebuild pgstg02 as in the rehearsal afterward.

##### P2 Change Board

| **When:** Tuesday 18 August, 10:00 | **Who:** J. Rios | Confirmed by: the three decisions of section 1, in the minutes |
|------------------------------------|------------------|----------------------------------------------------------------|

The runbook must be with the Board members by Friday 14 August (IT-PR-04, 3.1: five working days before the window). Jordan brings the purge time from P1.

##### P3 Install version 17 beside version 14

| **When:** Wednesday 19 August | **Who:** B. Mendez | Confirmed by: pg_lsclusters on each host |
|-------------------------------|--------------------|------------------------------------------|

Do pgprd02 and pgdr01 only after pgprd01 is clean.

**pgprd01, then pgprd02, then pgdr01** as your account

sudo apt-get update

apt-get -s install postgresql-17=17.10-1.pgdg22.04+1 postgresql-17-cron postgresql-17-repack \\

\| grep -E '^(Inst\|Remv)'

**Expect:** No line begins with Remv and no line names postgresql-14. If either appears, stop and call Jordan: the install would restart production.

**Same host** as your account

sudo env NEEDRESTART_MODE=l apt-get install -y postgresql-17=17.10-1.pgdg22.04+1 \\

postgresql-17-cron postgresql-17-repack

sudo systemctl stop postgresql@17-main

pg_lsclusters

**Expect:** 14 main is online on 5432 as before. 17 main is down, on 5433. NEEDRESTART_MODE=l keeps Ubuntu from restarting version 14 on its own.

**Same host** as postgres

pg_dropcluster 17 main

pg_createcluster --start-conf=manual --locale en_US.UTF-8 17 main -- --data-checksums

cat \>\> /etc/postgresql/17/main/postgresql.conf \<\<'END'

shared_preload_libraries = 'pg_stat_statements,pg_cron'

cron.database_name = 'tsp_ops'

END

pg_lsclusters

**Expect:** The packaged cluster has no checksums, so it is replaced. "Data page checksums are enabled." 17 main is down, port 5433. "manual" keeps it down after a reboot. Version 14 is not touched.

##### P4 Put the files in place and check them

| **When:** Wednesday 19 August | **Who:** B. Mendez | Confirmed by: equal checksums, memory figures as below |
|-------------------------------|--------------------|--------------------------------------------------------|

Create \~/chg044 in your own account on each host. Put into it the new postgresql.conf and the nine files of Appendix A, under the names given there.

**pgprd01, pgprd02 and pgdr01** as your account

sudo install -d -o postgres -g postgres /var/lib/postgresql/chg044

sudo install -o postgres -g postgres -m 644 \~/chg044/\* /var/lib/postgresql/chg044/

cd /etc/postgresql/17/main

sudo install -o postgres -g postgres -m 644 \~/chg044/postgresql.conf postgresql.conf.chg044

sudo cp -p /etc/postgresql/14/main/pg_hba.conf pg_hba.conf

cksum /var/lib/postgresql/chg044/\*

**Expect:** The cksum list is the same on all three hosts. Version 17 keeps its packaged postgresql.conf for pg_upgrade, as in the rehearsal. Ours waits beside it as postgresql.conf.chg044.

**pgdr01** as your account

cd /etc/postgresql/17/main

sudo install -o postgres -g postgres -m 644 \~/chg044/10-pgdr01.conf conf.d/10-pgdr01.conf

ssh pgprd01 cat /etc/postgresql/14/main/postgresql.conf \\

\| diff - /etc/postgresql/14/main/postgresql.conf

**Expect:** We have no copy of the pgdr01 file, so this comparison matters. Differences in memory settings are expected. Any other difference (certificate paths, for example) goes into 10-pgdr01.conf, after Jordan has seen it.

**pgprd01, pgprd02 and pgdr01** as postgres

grep -vE '^(#\|\$)' /var/lib/postgresql/14/main/postgresql.auto.conf

diff /etc/postgresql/14/main/environment /etc/postgresql/17/main/environment

diff /etc/postgresql/14/main/pg_ctl.conf /etc/postgresql/17/main/pg_ctl.conf

/usr/lib/postgresql/17/bin/postgres -C shared_memory_size_in_huge_pages \\

-D /var/lib/postgresql/17/main \\

-c config_file=/etc/postgresql/17/main/postgresql.conf.chg044

**Expect:** pgprd01: nothing from the first three commands. Standbys: primary_conninfo and primary_slot_name only. pg_upgrade does not carry postgresql.auto.conf over, so anything else found there must be added to the new file by Jordan. Last command: about 16,796 on pgprd01 and pgprd02 (must be below 17,200), about 8,416 on pgdr01 (must be below 8,600). An error here means a fault in the file.

**pgprd01 and pgprd02** as your account

sudo grep -rnE 'postgresql/14\|14/main\|14-main' /etc/cron\* /etc/logrotate.d /etc/systemd/system \\

/opt/dba /var/spool/cron 2\>/dev/null

**Expect:** Only the two crontab lines already corrected in Appendix A (pgbadger and vacuumdb). Anything else must be corrected before Saturday.

##### P5 Remove adminpack, run the upgrade check

| **When:** Thursday 20 August | **Who:** B. Mendez | Confirmed by: "Clusters are compatible" |
|------------------------------|--------------------|-----------------------------------------|

adminpack came with pgAdmin years ago, is not used, and does not exist for 17.

**pgprd01** as postgres

psql -d postgres -c "DROP EXTENSION adminpack"

cd /var/lib/postgresql

bash chg044/upg.sh --check

**Expect:** "\*Clusters are compatible\*". Version 14 keeps running during this check. It does not find the fault in dba.v_checkpoint_stats. Step S3 deals with that.

##### P6 Check standbys, backups and connections

| **When:** Thursday 20 August | **Who:** B. Mendez | Confirmed by: the results below |
|------------------------------|--------------------|---------------------------------|

Any one of these out of order is a reason not to start on Saturday.

**pgprd01** as postgres

psql -x -c "SELECT client_addr, state,

pg_wal_lsn_diff(pg_current_wal_lsn(), replay_lsn) AS bytes_behind FROM pg_stat_replication"

psql -c "SELECT slot_name, active, wal_status FROM pg_replication_slots"

psql -d tsp_ops -c "SELECT jobid, schedule, command, active FROM cron.job ORDER BY jobid"

psql -d tsp_ops -c "\dp dba.v\_\*" \\

-c "SELECT to_regclass('sales.price_tier'), to_regclass('sales.customer')"

psql -d tsp_reporting -c "\des+"

df -h /var/lib/postgresql

**Expect:** Both standbys streaming. Slots pgprd02 and pgdr01 active. Jobs 1, 2, 4 and 7, all active. Both tables are found under sales, neither is blank. Note any access privileges shown for the two views: they must be granted again after S7. Note the host of any foreign server: it matters in a backout. At least 250 GB available.

**pgbak01** as pgbackrest

grep -E '^pg\[0-9\]' /etc/pgbackrest/pgbackrest.conf

pgbackrest --stanza=tsp-main check

pgbackrest --stanza=tsp-main info

**Expect:** One database host: pg1-host=pgprd01, pg1-path=/var/lib/postgresql/14/main. The check passes. The last full backup is Sunday 16 August, with a differential for each night since.

**pgbnc01 and pgbnc02** as your account

sudo grep -n 'host=' /etc/pgbouncer/pgbouncer.ini

**Expect:** tsp_ops and tsp_edi: host=pgprd01. tsp_reporting: host=pgprd02.

##### P7 Reminder notice, and attendance

| **When:** Friday 21 August, 10:00 | **Who:** T. George, J. Rios | Confirmed by: a reply from each person in section 3 |
|-----------------------------------|-----------------------------|-----------------------------------------------------|

T. George sends the notice of section 3. J. Rios confirms that everyone in section 3 will be there or at the telephone, and that Thursday night's backup completed.

##### P8 Hold the scheduled jobs

| **When:** Saturday 22 August, 15:50 | **Who:** B. Mendez | Confirmed by: the job lists below |
|-------------------------------------|--------------------|-----------------------------------|

From here until step S15 the price list on the order screen is not refreshed. The applications stop ten minutes later.

**pgbak01** as pgbackrest

crontab -l \> \~/crontab.chg044

sed 's/^\\\[0-9\]\\/#HELD \1/' \~/crontab.chg044 \| crontab -

crontab -l

**Expect:** Both backup lines begin with \#HELD. Otherwise the 22:30 differential and the 01:00 full would run into the full backup of step S15.

**pgprd01** as postgres

psql -d tsp_ops \\

-c "SELECT jobid, cron.alter_job(job_id := jobid, active := false) FROM cron.job" \\

-c "SELECT jobid, active FROM cron.job"

crontab -l \> \~/chg044/crontab.before

echo '# CHG-2026-044: jobs held' \| crontab -

**Expect:** Four jobs, all with active = f. This stops the 17:30 snapshot purge, which would otherwise start in the middle of step S8.

**pgprd02** as postgres

crontab -l \> \~/chg044/crontab.before

echo '# CHG-2026-044: jobs held' \| crontab -

**Expect:** No output.

#### 5. Steps in the window

Write the actual start and end of each step on the record page (Appendix C) as you go.

| **If it goes wrong in**        | **Then**                                                |
|--------------------------------|---------------------------------------------------------|
| S1 to S6, before 17 is started | Backout 1: version 14 on pgprd01                        |
| S7 to S10, after 17 is started | Backout 2: version 14 on pgprd02                        |
| S11 or later                   | No planned backout. Repair 17. See the end of section 6 |

##### S1 Stop the applications

| **Who:** B. Mendez | **Start:** 16:00 | **Planned:** 15 min | **Start no later than:** 17:36 |
|--------------------|------------------|---------------------|--------------------------------|

J. Rios has T. George send the start notice. Then stop the applications one after another, in this order.

| **Order** | **Host**              | **Command, as your account**                                                                    | **Expect**         | **Min** |
|-----------|-----------------------|-------------------------------------------------------------------------------------------------|--------------------|---------|
| 1         | web01, then web02     | sudo systemctl stop portal.service && systemctl is-active portal.service                        | inactive           | 1       |
| 2         | edi01                 | sudo systemctl stop edigw.service && systemctl is-active edigw.service                          | inactive           | 2       |
| 3         | app01, then app02     | sudo systemctl stop orddesk.service && systemctl is-active orddesk.service                      | inactive           | 3       |
| 4         | wms01                 | sudo systemctl stop wmsd.service && systemctl is-active wmsd.service                            | inactive           | 3       |
| 5         | app02                 | sudo systemctl stop finextract.timer && systemctl is-active finextract.timer finextract.service | inactive, inactive | 1       |
| 6         | pgbnc01, then pgbnc02 | sudo systemctl stop pgbouncer.service && systemctl is-active pgbouncer.service                  | inactive           | 2       |

If finextract.service shows active, let it finish before you stop pgbouncer.

**pgprd01, then pgprd02** as postgres

psql -c "SELECT pid, usename, application_name, client_addr, state FROM pg_stat_activity

WHERE backend_type = 'client backend' AND pid \<\> pg_backend_pid()"

**Expect:** (0 rows). If a session is left, find its owner. End it with SELECT pg_terminate_backend(pid) when Jordan agrees.

**pgprd01** as postgres

/opt/dba/bin/pg_metrics.sh && /opt/dba/bin/stmt_snapshot.sh && echo saved

**Expect:** saved. This keeps the last version 14 figures. Both sets of counters start from zero on 17.

##### S2 Differential backup of version 14

| **Who:** B. Mendez | **Start:** 16:15 | **Planned:** 27 min | **Start no later than:** 17:51 |
|--------------------|------------------|---------------------|--------------------------------|

This is the backup of version 14 that IT-PR-04, 6.3 asks for. It must begin after S1 is complete and finish before S3.

**pgbak01** as pgbackrest

pgbackrest --stanza=tsp-main --type=diff --start-fast --log-level-console=info backup

pgbackrest --stanza=tsp-main info \| tail -6

**Expect:** "backup command end: completed successfully". The last entry is a diff backup whose start time is later than the end of S1. Write its label on the record page.

##### S3 Drop the two objects that block the upgrade

| **Who:** B. Mendez | **Start:** 16:42 | **Planned:** 3 min | **Start no later than:** 18:18 |
|--------------------|------------------|--------------------|--------------------------------|

dba.v_checkpoint_stats reads columns that 17 no longer has. pg_upgrade fails on it, although its own check does not say so. pg_repack has to be created new for 17.

**pgprd01** as postgres

psql -d tsp_ops -c "DROP VIEW dba.v_checkpoint_stats" -c "DROP EXTENSION pg_repack" \\

-c "CHECKPOINT"

psql -x -c "SELECT client_addr, state,

pg_wal_lsn_diff(pg_current_wal_lsn(), replay_lsn) AS bytes_behind FROM pg_stat_replication"

**Expect:** DROP VIEW, DROP EXTENSION, CHECKPOINT. Two standbys, both streaming, bytes_behind 0. Do not go on until both show 0. The drops also reach the standbys, so a backout has to put these objects back.

##### S4 Stop version 14 everywhere, compare positions

| **Who:** B. Mendez | **Start:** 16:45 | **Planned:** 5 min | **Start no later than:** 18:21 |
|--------------------|------------------|--------------------|--------------------------------|

pgprd02 is our way back. It is good only if it stopped at the same point as pgprd01.

**pgprd01 first** as your account

sudo systemctl stop postgresql@14-main && pg_lsclusters

**Expect:** 14 main is down.

**pgprd02, then pgdr01** as your account

sudo systemctl stop postgresql@14-main && pg_lsclusters

**Expect:** 14 main is down on each. Always the primary before the standbys.

**pgprd01, pgprd02 and pgdr01** as postgres

/usr/lib/postgresql/14/bin/pg_controldata /var/lib/postgresql/14/main \\

\| grep -E 'cluster state\|Latest checkpoint loc'

**Expect:** pgprd01: "shut down". Standbys: "shut down in recovery". The latest checkpoint location is the same on all three. Write it on the record page. If pgprd02 differs, the fallback is not good: start 14 on pgprd01 and pgprd02, let them catch up, and repeat S4.

##### S5 Run pg_upgrade on pgprd01

| **Who:** B. Mendez | **Start:** 16:50 | **Planned:** 8 min | **Start no later than:** 18:26 |
|--------------------|------------------|--------------------|--------------------------------|

This runs on the packaged 17 configuration, exactly as rehearsed. Our own file comes in the next step.

**pgprd01** as postgres

cd /var/lib/postgresql

bash chg044/upg.sh --check \| tail -1

**Expect:** \*Clusters are compatible\*

**pgprd01** as postgres

bash chg044/upg.sh

**Expect:** "Upgrade Complete". The notice about extension updates is expected. Do not run delete_old_cluster.sh. If it stops with \*failure\*, version 14 is not damaged. Read the log it names. Before a second try, build 17/main again with the last block of P3. If the second try cannot begin by 18:26, go to Backout 1.

##### S6 New configuration and kernel memory on pgprd01

| **Who:** B. Mendez | **Start:** 16:58 | **Planned:** 5 min | **Start no later than:** 18:34 |
|--------------------|------------------|--------------------|--------------------------------|

32 GB of shared memory needs 16,796 huge pages of 2 MB. 8,600 are set today. With too few, version 17 still starts, but without huge pages, and 17 GB of memory stands idle.

**pgprd01** as your account

echo disabled \| sudo tee /etc/postgresql/14/main/start.conf

sudo systemctl daemon-reload

cd /etc/postgresql/17/main

sudo cp -p postgresql.conf postgresql.conf.packaged

sudo cp -p postgresql.conf.chg044 postgresql.conf

**Expect:** disabled. Version 14 can no longer be started here by mistake. Version 17 stays on manual until S7.

**pgprd01** as your account

sudo sed -i.chg044 's/^vm\\nr_hugepages.\*/vm.nr_hugepages = 17200/' \\

/etc/sysctl.d/30-postgresql.conf

sudo sysctl -p /etc/sysctl.d/30-postgresql.conf

grep -E 'HugePages\_(Total\|Free)' /proc/meminfo

**Expect:** HugePages_Total: 17200. If it is lower, memory is fragmented. Run the next block.

**pgprd01 (only if the total is below 17200)** as your account

sync

echo 3 \| sudo tee /proc/sys/vm/drop_caches

echo 1 \| sudo tee /proc/sys/vm/compact_memory

sudo sysctl -p /etc/sysctl.d/30-postgresql.conf

grep HugePages_Total /proc/meminfo

**Expect:** 17200. If it is still below 16,796, reboot pgprd01 now and look again. No database starts by itself at this point, and the 96 minutes of room allow it.

##### S7 Start 17, update extensions, load corrected objects

| **Who:** B. Mendez | **Start:** 17:03 | **Planned:** 9 min | **Start no later than:** 18:39 |
|--------------------|------------------|--------------------|--------------------------------|

Two of the corrections go in here: the price function, without which the prices on the order screen stay frozen, and the two monitoring views.

**pgprd01** as your account

sudo systemctl start postgresql@17-main

echo auto \| sudo tee /etc/postgresql/17/main/start.conf

sudo systemctl daemon-reload

pg_lsclusters

**Expect:** auto. 17 main is online on 5432, 14 main is down. From here, 14 on pgprd01 can never be started again (the two versions share files). The fallback is now pgprd02.

**pgprd01** as postgres

cd /var/lib/postgresql

psql -c "SELECT version()" -c "SHOW shared_buffers" -c "SHOW huge_pages_status" \\

-c "SHOW data_checksums"

psql -d tsp_ops -c "DROP VIEW dba.v_statement_io"

psql -v ON_ERROR_STOP=1 -f update_extensions.sql

psql -d tsp_ops -f chg044/v17_objects.sql

**Expect:** 17.10, 32GB, on, on. Then ALTER EXTENSION four times, CREATE VIEW twice, CREATE FUNCTION and CREATE EXTENSION, with no ERROR. If huge_pages_status is off, stop 17, repeat the memory part of S6 and start again.

**pgprd01** as postgres

psql -d tsp_ops -c "REFRESH MATERIALIZED VIEW CONCURRENTLY sales.mv_net_price" \\

-c "SELECT count(\*), count(net_price) FROM sales.mv_net_price"

/opt/dba/bin/pg_metrics.sh && /opt/dba/bin/stmt_snapshot.sh && echo jobs ok

psql -d tsp_ops -c "SELECT \* FROM dba.checkpoint_history ORDER BY sampled_at DESC LIMIT 2"

**Expect:** REFRESH MATERIALIZED VIEW, with row counts above zero. jobs ok. The newest history row has small numbers and no blanks.

**pgprd01** as postgres

grep -E 'ERROR\|FATAL\|PANIC' /var/log/postgresql/postgresql-17-main.log \| tail

**Expect:** Nothing except pgBackRest errors of the form "PostgreSQL working directory ... is not the same as option pg1-path". Those are expected until step S12 and do no harm: 17 keeps its WAL until then.

##### S8 Rebuild the statistics, all three passes

| **Who:** B. Mendez | **Start:** 17:12 | **Planned:** 57 min | **Start no later than:** 18:48 |
|--------------------|------------------|---------------------|--------------------------------|

The order desk was slow in the rehearsal until the last pass had finished, so the checks wait for all three. The first line keeps the statistics at the level used in the rehearsal, so that the 45 minutes hold. Our own setting of 200 could take much longer, and is applied on Sunday (F2).

**pgprd01** as postgres

export PGOPTIONS='-c default_statistics_target=100'

time /usr/lib/postgresql/17/bin/vacuumdb --all --analyze-in-stages --jobs=8

unset PGOPTIONS

**Expect:** Three passes over five databases, ending with "Generating default (full) optimizer statistics". The rehearsal took 45 minutes: pass 1 done at 1m54, pass 2 at 8m07.

##### S9 Application checks

| **Who:** S. Kelly and others | **Start:** 18:09 | **Planned:** 50 min | **Start no later than:** 19:45 |
|------------------------------|------------------|---------------------|--------------------------------|

The check instances on ordchk01 and the two handhelds connect straight to pgprd01:5432. The services of S1 stay stopped. The checks run one after another.

| **Start** | **Check**          | **By**   | **Passed when**                                                                                     | **Min** |
|-----------|--------------------|----------|-----------------------------------------------------------------------------------------------------|---------|
| 18:09     | Warehouse scanners | E. Hicks | One order is picked, shorted and loaded on two handhelds. Lot trace shows one lot                   | 17.5    |
| 18:26     | Order desk         | M. Ryan  | One order is entered, priced, changed and released. Prices match the sheet in the order desk binder | 15      |
| 18:41     | EDI gateway        | S. Kelly | One 850 is replayed and the 855 arrives in the test mailbox                                         | 6.25    |
| 18:47     | Customer portal    | S. Kelly | The test account logs in, places an order and cancels it                                            | 7.5     |
| 18:55     | Finance extract    | A. Cook  | The daily extract runs and its control total agrees                                                 | 3.75    |

**If a price is wrong,** tell Jordan first: the cause is likely the price function of S7. **If one check fails,** it may be repeated as long as the go / no-go can still be held by 20:35.

##### S10 GO / NO-GO

| **Who:** W. Carter, H. Rice | **Start:** 18:59 | **Planned:** 5 min | **Start no later than:** 20:35 |
|-----------------------------|------------------|--------------------|--------------------------------|

J. Rios reads out the list. W. Carter and H. Rice answer by telephone. The names and the time go on the record page.

**Go** only if every line is true:

- All five application checks in S9 have passed.

- S8 ran through all three passes.

- S7 gave no error, and the price refresh succeeded.

- The version 14 backup of S2 completed, and its label is on the record page.

- pgprd02 still holds version 14, stopped, at the same checkpoint location as in S4 (command below).

- It is not later than 20:40.

- Winona Carter and Helen Rice have both said "go".

**pgprd02** as postgres

/usr/lib/postgresql/14/bin/pg_controldata /var/lib/postgresql/14/main \\

\| grep -E 'cluster state\|Latest checkpoint loc'


… (the rest is in the original file)

## postgresql.conf

[Open the file](output/postgresql.conf) · CONF file, 9 KB

```
# -----------------------------
# PostgreSQL configuration file
# -----------------------------
# /etc/postgresql/17/main/postgresql.conf   pgprd01, pgprd02 (kept identical)
# PostgreSQL 17.10, change CHG-2026-044, in force from 2026-08-22
# Sized for 128 GB RAM, 16 cores, NVMe.
#
# Settings still at the packaged default are left out of this file.
# Lines marked CHANGED, ADDED or REMOVED differ from the version 14 file.
# Every line without such a mark is carried forward as it was.
#
# Needs vm.nr_hugepages = 17200 in /etc/sysctl.d/30-postgresql.conf (was 8600).
#
# pgdr01 has 64 GB. It takes this same file plus conf.d/10-pgdr01.conf, which
# is given in the runbook. Do not start pgdr01 on this file alone.

#------------------------------------------------------------------------------
# FILE LOCATIONS
#------------------------------------------------------------------------------

data_directory = '/var/lib/postgresql/17/main'          # CHANGED: version 17 path
hba_file = '/etc/postgresql/17/main/pg_hba.conf'        # CHANGED: version 17 path
ident_file = '/etc/postgresql/17/main/pg_ident.conf'    # CHANGED: version 17 path
external_pid_file = '/var/run/postgresql/17-main.pid'   # CHANGED: version 17 path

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
# sized for 128 GB, 2026-08

shared_buffers = 32GB                   # CHANGED from 16GB: a quarter of 128 GB
                                        # Cache hit ratio was 98.2 to 98.9 % at 16GB
huge_pages = try                        # vm.nr_hugepages in /etc/sysctl.d/30-postgresql.conf, 17200 for 32GB
                                        # After a start, SHOW huge_pages_status must say "on"
temp_buffers = 16MB
work_mem = 48MB                         # CHANGED from 24MB: doubled with the RAM
                                        # From version 15 a hash may use twice this, before it was once
maintenance_work_mem = 2GB              # CHANGED from 256MB: cut in 2022 on 64 GB, there is room again
                                        # For index builds and manual vacuum
autovacuum_work_mem = 1GB               # ADDED, was -1 (followed maintenance_work_mem at 256MB)
                                        # 256MB held about 45 million dead rows a pass. The Saturday purge
                                        # leaves 117 to 132 million, so every index was read 3 times.
                                        # 1GB does it in one. Upper limit: 4 workers x 1GB
vacuum_buffer_usage_limit = 64MB        # ADDED, default 2MB (256kB before 17): vacuum waits less often
                                        # for WAL to be flushed. Same purge
max_stack_depth = 6MB
dynamic_shared_memory_type = posix

# - Disk -

temp_file_limit = 80GB

# - Kernel Resources -

max_files_per_process = 2000

# - Cost-Based Vacuum Delay -

vacuum_cost_limit = 1000                # kept. Raise only if one index pass is still too slow

# - Background Writer -

bgwriter_delay = 100ms
bgwriter_lru_maxpages = 400
bgwriter_lru_multiplier = 3.0

# - Asynchronous Behavior -

effective_io_concurrency = 200          # NVMe
maintenance_io_concurrency = 100
max_worker_processes = 24               # a standby may not have less than the primary, pgdr01 included
max_parallel_workers_per_gather = 2
max_parallel_maintenance_workers = 4
max_parallel_workers = 12
#old_snapshot_threshold = 6h            # REMOVED: does not exist in 17. A session left open in a
                                        # transaction (CHG-2022-118) is ended after 30 minutes by
                                        # idle_in_transaction_session_timeout below

#------------------------------------------------------------------------------
# WRITE-AHEAD LOG
#------------------------------------------------------------------------------

wal_level = replica
fsync = on
synchronous_commit = on
full_page_writes = on
wal_log_hints = on
wal_compression = lz4                   # CHANGED from on (pglz): same purpose, less CPU. From version 15
wal_buffers = 16MB

# - Checkpoints -

checkpoint_timeout = 10min
checkpoint_completion_target = 0.9
max_wal_size = 32GB                     # CHANGED from 8GB: 59 to 67 checkpoints a week were forced by WAL
                                        # volume, mostly 23:00 to 05:00 and in the purge. At 8GB one is
                                        # forced after about 4 GB of WAL, at 32GB after about 17 GB
min_wal_size = 8GB                      # CHANGED from 2GB: keeps more WAL files for reuse at night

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
#vacuum_defer_cleanup_age = 50000       # REMOVED: gone since 16. Protecting reports on pgprd02 from
                                        # being cancelled passes to hot_standby_feedback below

# - Standby Servers -

#promote_trigger_file = '/var/lib/postgresql/promote_me'
                                        # REMOVED: gone since 16. failover_to_pgprd02.sh now calls
                                        # pg_promote(). New text in the runbook, Appendix A
hot_standby = on
max_standby_archive_delay = 300s
max_standby_streaming_delay = 300s
hot_standby_feedback = on               # CHANGED from off: replaces vacuum_defer_cleanup_age. Acts on a
                                        # standby only. A long report on pgprd02 now holds back cleanup on
                                        # the primary. Off on pgdr01

#------------------------------------------------------------------------------
# QUERY TUNING
#------------------------------------------------------------------------------

random_page_cost = 1.1                  # NVMe
effective_cache_size = 96GB             # CHANGED from 48GB: three quarters of 128 GB. Planner estimate only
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

cluster_name = '17/main'                # CHANGED: version 17 name

#------------------------------------------------------------------------------
# STATISTICS
#------------------------------------------------------------------------------

track_io_timing = on
track_functions = pl
track_activity_query_size = 4096
#stats_temp_directory = '/var/run/postgresql/14-main.pg_stat_tmp'
                                        # REMOVED: gone since 15. Statistics are kept in shared memory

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

include_dir = 'conf.d'                  # empty on pgprd01 and pgprd02. Keep this the last line
```
