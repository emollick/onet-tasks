# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW\_what\_each\_of\_you\_needs.eml

[Open the file](inputs/FW_what_each_of_you_needs.eml) · email, 5 KB

```
From: Lisa Andrews <lisa.andrews@lambertspointpool.com>
To: Ingrid Allen <ingrid.allen@lambertspointpool.com>
Date: Mon, 09 Nov 2026 08:12:40 -0500
Subject: FW: RE: Saturday 21 November - what does each of you need from the database change?

Ingrid, replies from everyone, so you don't have to chase them. Newest at the top.

Lisa

-----Original Message-----
From: Scott Sims
Sent: Friday, November 6, 2026 4:41 PM
To: Lisa Andrews
Cc: Patricia Estrada; Alice Ruiz; Tyler Perry
Subject: RE: Saturday 21 November - what does each of you need from the database change?

The utilization pack goes out at 5:30 Monday morning off lpdb02. It is the only thing I run on a schedule.
Alice reads it at the 7:00 so it can't be missing and it can't be wrong. Faults by code and repairs by job
are the two pages she always goes to. It took eleven minutes last Monday.

Nothing of mine runs over the weekend. If the numbers come from some other server that week I don't care,
as long as they include everything up to Sunday midnight.

Scott

-----Original Message-----
From: Tyler Perry
Sent: Friday, November 6, 2026 2:05 PM
To: Lisa Andrews
Cc: Patricia Estrada; Alice Ruiz; Scott Sims
Subject: RE: Saturday 21 November - what does each of you need from the database change?

EDI can queue. Files sit in the inbound folder while the loader is down and go in by themselves when it starts.
The terminals send their Sunday 322s at 4:00 AM and they chase us if there's no 997 back by 5:00, so I'd like the
loader up by then.

Things people use: the loader checks every file against what we've already had, all day long. The help desk's
"find EDI by unit" screen is weekdays, nobody is in on Sunday. The segment search by reference number is me, a few
times a week when a partner argues. I can live without that one for a day or two.

You asked if anything odd happened with EDI since the summer. Only the Sunday in August. Loader fell over in the
middle of batch 88213 (Norfolk 322, 412 moves, sent 10:38 PM on the 9th). On Monday morning I had the terminal send
the same file again, it came in as batch 88227 and all 412 moves posted. I checked them against their gate log one
by one. So we have everything and 88213 is dead. Please nobody go looking for it and post it again, we'd be billing
412 moves twice.

Tyler

-----Original Message-----
From: Patricia Estrada
Sent: Friday, November 6, 2026 11:20 AM
To: Lisa Andrews
Cc: Alice Ruiz; Tyler Perry; Scott Sims
Subject: RE: Saturday 21 November - what does each of you need from the database change?

November closes on schedule. December 1: invoices posted by 7:30, statements at 8:00, ACH file at 10:00, I upload
it to the bank before noon. December 2: reconciliation, and I sign the close by end of day.

I want the old system there to go back to until I have signed, with everything in it. I am not retyping ten days of
receipts. Also every unit that is out on a customer has to accrue a day for every day, including that weekend. In
2024 we lost a night and it took me until February to bill it.

Invoice search by unit I use on weekdays for disputes.

Patricia

-----Original Message-----
From: Alice Ruiz
Sent: Friday, November 6, 2026 9:02 AM
To: Lisa Andrews
Cc: Patricia Estrada; Tyler Perry; Scott Sims
Subject: RE: Saturday 21 November - what does each of you need from the database change?

Saturday night is fine. The last gate closes at 9:00 PM Saturday, all gates are dark Sunday, first trucks are at
5:00 AM Monday. It is Thanksgiving week and Monday and Tuesday will be the two busiest days of the month, so if
this goes badly we'll all remember it.

What I want out of it is the lane board. It used to come up instantly. Since about the middle of August it takes
four or five seconds every time a clerk opens it, and with a line of trucks that's the whole morning. Everybody
tells me the new version fixes it. If it doesn't, I'd like to know that now and not on the 23rd.

Alice

-----Original Message-----
From: Lisa Andrews
Sent: Thursday, November 5, 2026 5:15 PM
To: Alice Ruiz; Patricia Estrada; Tyler Perry; Scott Sims
Subject: Saturday 21 November - what does each of you need from the database change?

All,

We're moving poolops to PostgreSQL 17 on the new servers overnight on Saturday the 21st, 10:00 PM to 4:00 AM
Sunday. Please tell me by Friday: what do you need up first, what can wait, and what would hurt.

Lisa
```

## ITS-07\_database\_change\_standard\_rev4.docx

[Open the file](inputs/ITS-07_database_change_standard_rev4.docx) · Word document, 38 KB

#### ITS-07 Production Database Change Standard

Owner: Lisa Andrews, IT Manager. Approved: Alice Ruiz, Director of Operations. Applies to poolops and every host that serves it.

##### 1 What counts as a change

1.1 Version changes of the database server, host moves, changes to tables, indexes or server settings, and restores. Routine jobs do not count.

1.2 Work that takes no lock a user would notice and can be undone in minutes may be done on a weekday with a log entry. Everything else needs a window and a written plan.

##### 2 Windows

2.1 The standard window is Saturday 22:00 to Sunday 04:00. No change may hold YardLine down for longer than six hours in total.

2.2 At the end of the window either the new system or the old one is in service. "Nearly done" is not a state.

2.3 The plan states a go/no-go time. The return to the old system, if it is needed before users are let back on, has to finish inside the same window, counted from the go/no-go time.

2.4 The plan carries at least 30 minutes of unallocated time ahead of the go/no-go time. Times are taken from a rehearsal where one exists, and adjusted for anything that has changed since.

##### 3 Going back after users are on

3.1 For a version change or host move, the old system stays available until the business owner signs off. For poolops the business owner is Patricia Estrada, and sign-off follows the first month-end close run on the new system.

3.2 Until sign-off it must be possible to return to the old system within 60 minutes, keeping every interchange receipt, invoice, hold, EDI transaction and damage photo entered since the change. A receipt is a legal document and a photo is the evidence for it. Neither may be lost.

3.3 The plan says who decides to go back and what would make them do it.

##### 4 Protection

4.1 A full backup of the new system is complete and verified before users are let back on.

4.2 A standby is in service within 24 hours of users being let back on.

4.3 Passwords and keys do not appear in plans, scripts or logs.

##### 5 What users will notice

5.1 Any function that will be missing, slower or different when users are let back on is listed in the plan with the person it affects and the time it returns. That person is told before the window, not after.

5.2 No function may return wrong or incomplete answers. If it cannot be right it is switched off.

##### 6 Runbooks

6.1 The person who writes a change does not run it. A runbook is written for the on-call operator, who knows Linux and can sign in to psql but is not a DBA.

6.2 Steps are numbered and each has one command or script, the host and account it runs on, what a good result looks like, and what to do if that is not what appears.

6.3 Scripts are handed over ready to run. They stop at the first error, refuse to run on the wrong host, and can be run twice without harm or say that they cannot.

6.4 The operator does not edit scripts during a window.

##### 7 After

7.1 The log is brought up to date the same day. Lessons go to the IT Manager within a week.

| Rev | Date     | Change                                     |
|-----|----------|--------------------------------------------|
| 1   | Feb 2019 | First issue                                |
| 2   | Aug 2022 | Six-hour limit added                       |
| 3   | Apr 2024 | Photos added to 3.2 after the Rukert claim |
| 4   | May 2026 | 2.4 and 5.2 added                          |

## dba\_change\_log.txt

[Open the file](inputs/dba_change_log.txt) · text, 5 KB

```
poolops DBA LOG
Started by R. Hussain. Newest at the bottom. One entry per thing done to the database or the hosts under it.
RH = Ruben Hussain   TP = Tyler Perry (EDI)   AT = Andre Turner   LA = Lisa Andrews

2021-11-08 RH  PostgreSQL 12 goes out of shape on the old VM. Agreed with LA: new metal, PG 14.
2021-12-14 RH  lpdb01 and lpdb02 racked. CentOS 7.9 because the YardLine installer of the day wanted it.
2022-01-04 RH  initdb on lpdb01 with checksums and 64 MB WAL segments (the 16 MB ones were churning).
2022-01-22 RH  Cutover 12.6 -> 14.1 by dump and restore, 140 GB, 4 h 10. All indexes built by pg_restore. Clean.
2022-01-24 RH  lpdb02 streaming from lpdb01, slot lpdb02.
2022-02-07 RH  Accrual run picked a terrible hash join. ALTER ROLE billing_batch SET enable_hashjoin=off as a stopgap until stats are sorted.
2022-02-19 RH  Minor update 14.1 -> 14.2, both hosts, restart 40 s.
2022-03-12 RH  gate_event partitioned by year. 2022 onward only, older rows stayed in the archive DB.
2022-04-02 RH  CREATE INDEX CONCURRENTLY ix_work_order_equip_id. M&R screen 9 s -> 40 ms.
2022-04-23 RH  CREATE INDEX CONCURRENTLY ix_geofence_visit_loc for the terminal dwell report.
2022-05-06 TP  New partner: Portsmouth terminal. 322 and 315.
2022-05-14 RH  invoice_line bloated after the rate correction. REINDEX INDEX CONCURRENTLY invoice_line_pkey, then ix_invoice_line_charge. No downtime, very pleased with that.
2022-05-28 RH  CREATE INDEX CONCURRENTLY ix_interchange_recv_ts.
2022-06-04 RH  CREATE INDEX CONCURRENTLY ix_raw_segment_ref (TP wants to search segments by reference). 2 h 50.
2022-06-21 RH  Disk 71 %. Purge job for raw_segment set to 400 days.
2022-07-09 RH  Minor update 14.2 -> 14.4, both hosts. Read the notes afterwards, nothing for us to configure.
2022-08-27 RH  CREATE INDEX CONCURRENTLY ix_accrual_day_unbilled.
2022-09-17 RH  Telematics carrier switched to 10-minute pings. Table will be big. ping partitioned by quarter.
2022-11-12 RH  Scott's Monday pack cancelled again by recovery conflicts. vacuum_defer_cleanup_age = 100000.
2022-11-30 RH  Month end clean.
2023-01-21 RH  Minor update 14.4 -> 14.6.
2023-03-18 RH  Outage window for the switch replacement. Used it to REINDEX TABLE mnr.work_order (plain, gate closed). 6 min.
2023-04-15 RH  btree_gist and the exclusion constraint on equipment_hold. Two holds on one unit at the same time can no longer happen.
2023-05-20 RH  ref.rate_lookup_cache made UNLOGGED. Nobody needs it in WAL, it rebuilds in two seconds. It does not exist on lpdb02, reports must not use it.
2023-06-10 RH  Bank account numbers encrypted in the database at the bank's request. billing.set_bank_acct / get_bank_acct. Key is a role setting on billing_batch.
2023-08-19 RH  Minor update 14.6 -> 14.9.
2023-10-07 RH  YardLine 8.2. Adds job_registry.
2024-02-10 RH  REINDEX INDEX ix_interchange_recv_ts during the February outage, 4x bloated. Plain, not concurrent.
2024-03-09 RH  Added the privilege snapshot job for the cyber insurance people. Weekly, keeps the ACLs.
2024-04-13 RH  Photo upload from the gate tablets live. Stored as large objects, YardLine does not give us a choice.
2024-06-15 RH  Minor update 14.9 -> 14.12.
2024-07-20 RH  CREATE INDEX CONCURRENTLY ix_device_event_fault, for Scott. Never used on lpdb01, do not drop it.
2024-08-31 RH  Minor update 14.12 -> 14.13.
2024-11-23 RH  norm_unit and ix_equipment_unit_norm. Clerks type unit numbers six different ways.
2025-01-18 RH  Switched gate_event to monthly partitions from January 2026. Job 5 makes next month's on the 25th.
2025-02-11 RH  postgresql.conf tidied. Same file on both hosts.
2025-05-17 RH  find_by_unit and ix_interchange_units for the help desk.
2025-08-02 RH  YardLine 8.4. EDI loader now commits the file queue and the database together (two-phase).
2025-12-20 RH  ping partitions made through the end of 2026. 2024 partitions dropped.
2026-02-14 RH  Insurer audit. audit.row_change pulled by key for 11 invoices. First time anyone has asked.
2026-03-28 RH  Power work in the rack, both hosts down 25 min, clean.
2026-06-13 RH  Approved by LA: lpdb03 and lpdb04, Rocky 9, PG 17 with it. PG 14 leaves community support on 12 November 2026.
2026-08-08 RH  Reset all statistics on both hosts, to get a clean quarter of numbers before the upgrade.
2026-08-10 TP  Loader died Sunday night during the 22:40 Norfolk 322 file, batch 88213, network blip. Restarted it. See mail.
2026-08-27 AT  Gate supervisors say the lane board is slow. Looked at CPU and disk on lpdb01, both fine. Parked until the new servers.
2026-09-19 RH  /var/lib/pgsql at 78 %.
2026-10-09 AT  lpdb03 and lpdb04 built.
2026-10-17 RH  Rehearsal on lpdb03, 16 to 18 October. Timings in rehearsal_lpdb03_2026-10.xlsx.
2026-10-23 RH  Last day in this job. I am over at the yard systems group and will not have database access from Monday.
2026-11-03 AT  lpdb03 and lpdb04 re-imaged with /pgdata on reflink XFS.
2026-11-06 AT  Inventory taken from both hosts for the upgrade.
```

## halyard\_yardline\_8.4\_database\_support\_letter.pdf

[Open the file](inputs/halyard_yardline_8.4_database_support_letter.pdf) · PDF, 4 KB

```
Halyard Terminal Systems, Inc.
1417 Thames Street, Baltimore, MD 21231    Support desk reference HTS-26-11830
October 28, 2026
Lisa Andrews
Lamberts Point Equipment Pool, LLC
Norfolk, VA
Re: YardLine 8.4.2 and your move to PostgreSQL 17
Lisa,
You asked for our position in writing. YardLine 8.4.2, which you run, is supported as follows.
PostgreSQL server
YardLine 8.4.2
Note
13
Supported
Ends with our release 8.5
14, 15, 16, 17
Supported
Minor release under 12 months old
18
Not supported
Planned for 8.6, no date
How the database gets there
We support a production database that was brought to its version by pg_upgrade or by pg_dump and
pg_restore. We do not support a production database that was filled in whole or in part by logical replication,
whoever set it up, and will ask for a rebuild before we take a ticket on one. What you feed out of your
production database to other systems is your own business and does not affect support.
What YardLine and the EDI loader expect of the server
UTF8 encoding and the collation the database was created with. TimeZone America/New_York.
max_prepared_transactions of 10 or more on any server the EDI loader writes to. At least 200 connections.
Extensions btree_gist, citext, lo, pg_trgm and pgcrypto. No other extension is ours.
Our driver is pgjdbc 42.7 and signs in with SCRAM. We do not set planner options and do not mind which
ones you set.
What is ours and what is yours
The tables in gate, ops, ref, mnr, edi and billing were created from our scripts or agreed with us. You may
add indexes, functions, jobs and schemas. You may change a column type only on tables or columns
YardLine does not read. YardLine reads ops.job_registry.handler as plain text and never writes it. It does not
read anything in audit or telem. The statement export, the ACH file, unit number clean-up and the rate cache
were written by your own staff.
The night
Our acceptance script takes 45 minutes on a warm server. It signs in as a clerk, makes a reservation, gates
a test unit in and out of lane 99 with a photo, posts and voids an invoice and checks the results. It writes to
the database and leaves its rows behind, marked TEST. Nancy Brown will be on the phone from 22:00 on
November 21 and will run it with your operator.
Nancy Brown
Customer Engineering
nancy.brown@halyardterminal.com
```

## host\_jobs\_and\_scripts.txt

[Open the file](inputs/host_jobs_and_scripts.txt) · text, 6 KB

```
Everything that runs from cron or by hand against poolops and is NOT inside pg_cron.
Collected 2026-11-05, A. Turner. Server clocks and crontabs are all Eastern.

==========================================================================================
lpdb01: crontab -l -u postgres
==========================================================================================
0 1 * * *     /opt/lp/bin/base_backup.sh            >> /var/log/lp/base_backup.log 2>&1
0 2 * * 0     /usr/pgsql-14/bin/vacuumlo -l 1000 poolops >> /var/log/lp/vacuumlo.log 2>&1
0 8 1 * *     /opt/lp/bin/statements_export.sh      >> /var/log/lp/statements.log 2>&1
0 10 1 * *    /opt/lp/bin/ach_export.sh             >> /var/log/lp/ach.log 2>&1
30 6 * * 1    /opt/lp/bin/top_sql.sh | mail -s "poolops top SQL" dba@lambertspointpool.com

==========================================================================================
lpdb02: crontab -l -u postgres
==========================================================================================
30 5 * * 1    /opt/lp/bin/utilization_pack.sh       >> /var/log/lp/utilization.log 2>&1

==========================================================================================
lpdb01:/opt/lp/bin/base_backup.sh
==========================================================================================
#!/bin/bash
# nightly physical backup to the NAS. RH 2022-01
set -u
D=/backup/lpdb01/$(date +%F)
PGDATA=/var/lib/pgsql/14/data
mkdir -p $D
psql -X -qAt -c "select pg_start_backup('nightly', true)" postgres || exit 1
rsync -a --exclude=pg_wal --exclude=postmaster.pid $PGDATA/ $D/
psql -X -qAt -c "select pg_stop_backup()" postgres
rsync -a $PGDATA/pg_wal/ $D/pg_wal/
find /backup/lpdb01 -maxdepth 1 -type d -mtime +14 -exec rm -rf {} +
echo "$(date) done $D"

==========================================================================================
lpdb01:/opt/lp/bin/statements_export.sh
==========================================================================================
#!/bin/bash
# customer statements for the month just ended, picked up by the mail house at 09:00
M=$(date -d "$(date +%Y-%m-01) -1 month" +%F)
OUT=/srv/export/statements/$M.csv
psql -X -q --csv -U billing_batch -h localhost poolops > $OUT <<SQL
BEGIN;
\o /dev/null
SELECT billing.open_statement('$M');
\o
FETCH ALL FROM c_stmt;
COMMIT;
SQL
wc -l $OUT

==========================================================================================
lpdb01:/opt/lp/bin/ach_export.sh
==========================================================================================
#!/bin/bash
# ACH debit file for the bank. Patricia uploads it by noon on the 1st.
M=$(date -d "$(date +%Y-%m-01) -1 month" +%F)
psql -X -q --csv -U billing_batch -h localhost -c "select * from billing.ach_batch('$M')" poolops > /srv/export/ach/$M.csv
wc -l /srv/export/ach/$M.csv

==========================================================================================
lpdb01:/opt/lp/bin/top_sql.sh
==========================================================================================
#!/bin/bash
psql -X -d poolops <<'SQL'
select left(query,120) as query, calls, round(total_exec_time) as ms,
       round((blk_read_time+blk_write_time)::numeric) as io_ms
  from pg_stat_statements order by total_exec_time desc limit 25;
SQL

==========================================================================================
lpdb02:/opt/lp/bin/failover.sh      (run by hand by whoever is on call)
==========================================================================================
#!/bin/bash
# lpdb01 is dead: make lpdb02 the primary and point the application at it
touch /var/lib/pgsql/failover.trigger
sleep 15
psql -X -Atc "select case when pg_is_in_recovery() then 'STILL STANDBY' else 'PRIMARY' end"
ssh lpapp01 "sudo sed -i 's/host=10.20.4.11/host=10.20.4.12/' /etc/pgbouncer/pgbouncer.ini && sudo systemctl reload pgbouncer"

==========================================================================================
lpdb02:/opt/lp/bin/utilization_pack.sh      (Monday utilization pack, owner Scott Sims)
==========================================================================================
#!/bin/bash
# six queries, all on the standby so the gate does not feel it
for q in util_by_unit dwell_by_terminal faults_by_code repairs_by_job invoiced_by_unit days_out; do
  psql -X -q --csv -U rpt_ro -h localhost -f /opt/lp/sql/$q.sql poolops > /srv/export/util/$q.csv
done
/opt/lp/bin/mailpack.py /srv/export/util scott.sims@lambertspointpool.com alice.ruiz@lambertspointpool.com

==========================================================================================
lpmon01:/etc/nagios/lp/check_pg.sql      (every 5 minutes, on both hosts)
==========================================================================================
\set QUIET 1
\t on
\a
select 'conn='      || count(*) from pg_stat_activity;
select 'ckpt_timed=' || checkpoints_timed || ' ckpt_req=' || checkpoints_req || ' buf_backend=' || buffers_backend
  from pg_stat_bgwriter;
select 'lag_s='     || coalesce(extract(epoch from now() - pg_last_xact_replay_timestamp())::int, 0);
select 'db_gb='     || pg_database_size('poolops')/1024/1024/1024;

==========================================================================================
lpapp01:/etc/pgbouncer/pgbouncer.ini      (the part that matters)
==========================================================================================
[databases]
poolops = host=10.20.4.11 port=5432 dbname=poolops

[pgbouncer]
listen_port = 6432
auth_type = scram-sha-256
auth_file = /etc/pgbouncer/userlist.txt
pool_mode = session
default_pool_size = 120

==========================================================================================
How things are stopped and started
==========================================================================================
YardLine      lpapp01   sudo systemctl stop yardline / start yardline
EDI loader    lpedi01   sudo systemctl stop ediload  / start ediload     (files queue in /srv/edi/in while it is down)
Telematics    lpapp01   sudo systemctl stop telemd   / start telemd      (the carrier holds pings for 24 h and resends)
PostgreSQL    lpdb01/02 sudo systemctl stop postgresql-14
```

## index\_usage\_lpdb02\_2026-11-06.csv

[Open the file](inputs/index_usage_lpdb02_2026-11-06.csv) · CSV table, 8 KB

| schemaname | relname | indexrelname | idx\_scan |
|---|---|---|---|
| audit | privilege\_snapshot | privilege\_snapshot\_pkey | 8 |
| audit | row\_change | ix\_row\_change\_key | 0 |
| audit | row\_change | ix\_row\_change\_tab | 0 |
| audit | row\_change | row\_change\_pkey | 4522 |
| billing | accrual\_day | ix\_accrual\_day\_unbilled | 576 |
| billing | accrual\_day | ix\_accrual\_day\_unit | 96377 |
| billing | accrual\_day | ux\_accrual\_day | 34 |
| billing | dispute | dispute\_dispute\_no\_key | 0 |
| billing | dispute | dispute\_pkey | 202 |
| billing | invoice | invoice\_pkey | 442 |
| billing | invoice | ix\_invoice\_cust\_date | 57 |
| billing | invoice | ix\_invoice\_po\_lower | 0 |
| billing | invoice | ux\_invoice\_no | 2204 |
| billing | invoice\_line | invoice\_line\_pkey | 0 |
| billing | invoice\_line | ix\_invoice\_line\_charge | 61377 |
| billing | invoice\_line | ix\_invoice\_line\_invoice | 3 |
| billing | invoice\_line | ix\_invoice\_line\_tsv | 0 |
| billing | invoice\_line | ix\_invoice\_line\_unit | 131902 |
| billing | mv\_unit\_days | ux\_mv\_unit\_days | 88210 |
| edi | ack | ack\_pkey | 4 |
| edi | ack | ix\_ack\_ctl | 0 |
| edi | ack | ix\_ack\_partner\_ts | 304 |
| edi | interchange | interchange\_pkey | 1371 |
| edi | interchange | ix\_interchange\_recv\_ts | 0 |
| edi | interchange | ix\_interchange\_sha | 0 |
| edi | interchange | ix\_interchange\_units | 0 |
| edi | interchange | ux\_interchange\_ctl | 0 |
| edi | partner | partner\_pkey | 2934 |
| edi | partner | ux\_partner\_isa | 0 |
| edi | raw\_segment | ix\_raw\_segment\_intchg | 7 |
| edi | raw\_segment | ix\_raw\_segment\_ref | 0 |
| edi | raw\_segment | ix\_raw\_segment\_tag\_day | 0 |
| gate | driver | driver\_pkey | 849 |
| gate | driver | ix\_driver\_carrier | 310 |
| gate | driver | ix\_driver\_name\_trgm | 0 |
| gate | driver | ux\_driver\_lic | 0 |
| gate | gate\_event\_2022 | gate\_event\_2022\_customer\_id\_event\_ts\_idx | 4913 |
| gate | gate\_event\_2022 | gate\_event\_2022\_driver\_id\_event\_ts\_idx | 1130 |
| gate | gate\_event\_2022 | gate\_event\_2022\_pkey | 26640 |
| gate | gate\_event\_2022 | gate\_event\_2022\_unit\_no\_event\_ts\_idx | 42525 |
| gate | gate\_event\_2023 | gate\_event\_2023\_customer\_id\_event\_ts\_idx | 4654 |
| gate | gate\_event\_2023 | gate\_event\_2023\_driver\_id\_event\_ts\_idx | 1110 |
| gate | gate\_event\_2023 | gate\_event\_2023\_pkey | 14425 |
| gate | gate\_event\_2023 | gate\_event\_2023\_unit\_no\_event\_ts\_idx | 60718 |
| gate | gate\_event\_2024 | gate\_event\_2024\_customer\_id\_event\_ts\_idx | 4886 |
| gate | gate\_event\_2024 | gate\_event\_2024\_driver\_id\_event\_ts\_idx | 715 |
| gate | gate\_event\_2024 | gate\_event\_2024\_pkey | 11429 |
| gate | gate\_event\_2024 | gate\_event\_2024\_unit\_no\_event\_ts\_idx | 63867 |
| gate | gate\_event\_2025 | gate\_event\_2025\_customer\_id\_event\_ts\_idx | 5226 |
| gate | gate\_event\_2025 | gate\_event\_2025\_driver\_id\_event\_ts\_idx | 1104 |
| gate | gate\_event\_2025 | gate\_event\_2025\_pkey | 14793 |
| gate | gate\_event\_2025 | gate\_event\_2025\_unit\_no\_event\_ts\_idx | 29417 |
| gate | gate\_event\_2026\_01 | gate\_event\_2026\_01\_customer\_id\_event\_ts\_idx | 5722 |
| gate | gate\_event\_2026\_01 | gate\_event\_2026\_01\_driver\_id\_event\_ts\_idx | 1001 |
| gate | gate\_event\_2026\_01 | gate\_event\_2026\_01\_pkey | 20889 |
| gate | gate\_event\_2026\_01 | gate\_event\_2026\_01\_unit\_no\_event\_ts\_idx | 72231 |
| gate | gate\_event\_2026\_02 | gate\_event\_2026\_02\_customer\_id\_event\_ts\_idx | 5248 |
| gate | gate\_event\_2026\_02 | gate\_event\_2026\_02\_driver\_id\_event\_ts\_idx | 734 |
| gate | gate\_event\_2026\_02 | gate\_event\_2026\_02\_pkey | 26310 |

… (104 more rows in the original file)

## indexes\_lpdb01\_2026-11-06.csv

[Open the file](inputs/indexes_lpdb01_2026-11-06.csv) · CSV table, 29 KB

| schemaname | relname | indexrelname | parent\_index | amname | indisunique | contype | size\_bytes | size\_pretty | idx\_scan | indexdef |
|---|---|---|---|---|---|---|---|---|---|---|
| audit | privilege\_snapshot | privilege\_snapshot\_pkey |   | btree | t | p | 122880 | 120 kB | 68166 | CREATE UNIQUE INDEX privilege\_snapshot\_pkey ON audit.privilege\_snapshot USING btree (snap\_id) |
| audit | row\_change | ix\_row\_change\_key |   | btree | f |   | 5297070080 | 5052 MB | 0 | CREATE INDEX ix\_row\_change\_key ON audit.row\_change USING btree (row\_key, changed\_at) |
| audit | row\_change | ix\_row\_change\_tab |   | btree | f |   | 3532431360 | 3369 MB | 96 | CREATE INDEX ix\_row\_change\_tab ON audit.row\_change USING btree (table\_name, changed\_at) |
| audit | row\_change | row\_change\_pkey |   | btree | t | p | 2115436544 | 2017 MB | 12053 | CREATE UNIQUE INDEX row\_change\_pkey ON audit.row\_change USING btree (change\_id) |
| billing | accrual\_day | ix\_accrual\_day\_unbilled |   | btree | f |   | 687382528 | 656 MB | 333262 | CREATE INDEX ix\_accrual\_day\_unbilled ON billing.accrual\_day USING btree (customer\_id, accrual\_date) WHERE (invoice\_id IS NULL) |
| billing | accrual\_day | ix\_accrual\_day\_unit |   | btree | f |   | 1145659392 | 1093 MB | 6402118 | CREATE INDEX ix\_accrual\_day\_unit ON billing.accrual\_day USING btree (unit\_no, accrual\_date) |
| billing | accrual\_day | ux\_accrual\_day |   | btree | t |   | 793567232 | 757 MB | 272714 | CREATE UNIQUE INDEX ux\_accrual\_day ON billing.accrual\_day USING btree (equip\_id, accrual\_date, customer\_id) |
| billing | dispute | dispute\_dispute\_no\_key |   | btree | t | u | 450560 | 440 kB | 11802 | CREATE UNIQUE INDEX dispute\_dispute\_no\_key ON billing.dispute USING btree (dispute\_no) |
| billing | dispute | dispute\_pkey |   | btree | t | p | 204800 | 200 kB | 1149965 | CREATE UNIQUE INDEX dispute\_pkey ON billing.dispute USING btree (dispute\_id) |
| billing | invoice | invoice\_pkey |   | btree | t | p | 14147584 | 13 MB | 1714879 | CREATE UNIQUE INDEX invoice\_pkey ON billing.invoice USING btree (invoice\_id) |
| billing | invoice | ix\_invoice\_cust\_date |   | btree | f |   | 18628608 | 18 MB | 2738691 | CREATE INDEX ix\_invoice\_cust\_date ON billing.invoice USING btree (customer\_id, invoice\_date) |
| billing | invoice | ix\_invoice\_po\_lower |   | btree | f |   | 30449664 | 29 MB | 88 | CREATE INDEX ix\_invoice\_po\_lower ON billing.invoice USING btree (lower(po\_ref)) |
| billing | invoice | ux\_invoice\_no |   | btree | t |   | 30547968 | 29 MB | 64110 | CREATE UNIQUE INDEX ux\_invoice\_no ON billing.invoice USING btree (invoice\_no) |
| billing | invoice\_line | invoice\_line\_pkey |   | btree | t | p | 853622784 | 814 MB | 204118 | CREATE UNIQUE INDEX invoice\_line\_pkey ON billing.invoice\_line USING btree (line\_id) |
| billing | invoice\_line | ix\_invoice\_line\_charge |   | btree | f |   | 1108410368 | 1057 MB | 22104 | CREATE INDEX ix\_invoice\_line\_charge ON billing.invoice\_line USING btree (charge\_type\_id, charge\_date) |
| billing | invoice\_line | ix\_invoice\_line\_invoice |   | btree | f |   | 873979904 | 833 MB | 11032 | CREATE INDEX ix\_invoice\_line\_invoice ON billing.invoice\_line USING btree (invoice\_id) |
| billing | invoice\_line | ix\_invoice\_line\_tsv |   | gin | f |   | 3308322816 | 3155 MB | 7318 | CREATE INDEX ix\_invoice\_line\_tsv ON billing.invoice\_line USING gin (search\_tsv) |
| billing | invoice\_line | ix\_invoice\_line\_unit |   | btree | f |   | 1939644416 | 1850 MB | 611 | CREATE INDEX ix\_invoice\_line\_unit ON billing.invoice\_line USING btree (unit\_no, charge\_date) |
| billing | mv\_unit\_days | ux\_mv\_unit\_days |   | btree | t |   | 51421184 | 49 MB | 1604 | CREATE UNIQUE INDEX ux\_mv\_unit\_days ON billing.mv\_unit\_days USING btree (unit\_no, month, customer\_id) |
| edi | ack | ack\_pkey |   | btree | t | p | 153550848 | 146 MB | 1074221 | CREATE UNIQUE INDEX ack\_pkey ON edi.ack USING btree (ack\_id) |
| edi | ack | ix\_ack\_ctl |   | btree | f |   | 340606976 | 325 MB | 44310092 | CREATE INDEX ix\_ack\_ctl ON edi.ack USING btree (control\_no, partner\_id) |
| edi | ack | ix\_ack\_partner\_ts |   | btree | f |   | 209698816 | 200 MB | 618433 | CREATE INDEX ix\_ack\_partner\_ts ON edi.ack USING btree (partner\_id, acked\_at) |
| edi | interchange | interchange\_pkey |   | btree | t | p | 159260672 | 152 MB | 5107 | CREATE UNIQUE INDEX interchange\_pkey ON edi.interchange USING btree (interchange\_id) |
| edi | interchange | ix\_interchange\_recv\_ts |   | btree | f |   | 161857536 | 154 MB | 402377 | CREATE INDEX ix\_interchange\_recv\_ts ON edi.interchange USING btree (received\_at) |
| edi | interchange | ix\_interchange\_sha |   | btree | f |   | 457981952 | 437 MB | 7004211 | CREATE INDEX ix\_interchange\_sha ON edi.interchange USING btree (file\_sha) |
| edi | interchange | ix\_interchange\_units |   | gin | f |   | 3296886784 | 3144 MB | 1906 | CREATE INDEX ix\_interchange\_units ON edi.interchange USING gin (unit\_list) |
| edi | interchange | ux\_interchange\_ctl |   | btree | t |   | 565755904 | 540 MB | 0 | CREATE UNIQUE INDEX ux\_interchange\_ctl ON edi.interchange USING btree (sender\_id, receiver\_id, control\_no, doc\_type) |
| edi | partner | partner\_pkey |   | btree | t | p | 16384 | 16 kB | 4125 | CREATE UNIQUE INDEX partner\_pkey ON edi.partner USING btree (partner\_id) |
| edi | partner | ux\_partner\_isa |   | btree | t |   | 16384 | 16 kB | 6995004 | CREATE UNIQUE INDEX ux\_partner\_isa ON edi.partner USING btree (isa\_id COLLATE "en\_US") |
| edi | raw\_segment | ix\_raw\_segment\_intchg |   | btree | f |   | 11052154880 | 10 GB | 2777541 | CREATE INDEX ix\_raw\_segment\_intchg ON edi.raw\_segment USING btree (interchange\_id, seg\_no) |
| edi | raw\_segment | ix\_raw\_segment\_ref |   | btree | f |   | 20729298944 | 19 GB | 212 | CREATE INDEX ix\_raw\_segment\_ref ON edi.raw\_segment USING btree (seg\_tag, ref\_val) |
| edi | raw\_segment | ix\_raw\_segment\_tag\_day |   | btree | f |   | 11277549568 | 11 GB | 14006 | CREATE INDEX ix\_raw\_segment\_tag\_day ON edi.raw\_segment USING btree (seg\_tag COLLATE "C", loaded\_at) |
| gate | driver | driver\_pkey |   | btree | t | p | 1966080 | 1920 kB | 1101115 | CREATE UNIQUE INDEX driver\_pkey ON gate.driver USING btree (driver\_id) |
| gate | driver | ix\_driver\_carrier |   | btree | f |   | 1941504 | 1896 kB | 0 | CREATE INDEX ix\_driver\_carrier ON gate.driver USING btree (motor\_carrier) |
| gate | driver | ix\_driver\_name\_trgm |   | gin | f |   | 17104896 | 16 MB | 88402 | CREATE INDEX ix\_driver\_name\_trgm ON gate.driver USING gin (full\_name gin\_trgm\_ops) |
| gate | driver | ux\_driver\_lic |   | btree | t |   | 4505600 | 4400 kB | 6011438 | CREATE UNIQUE INDEX ux\_driver\_lic ON gate.driver USING btree (lic\_state, lic\_no) |
| gate | gate\_event\_2022 | gate\_event\_2022\_customer\_id\_event\_ts\_idx | ix\_gate\_event\_cust | btree | f |   | 59039744 | 56 MB | 10710 | CREATE INDEX gate\_event\_2022\_customer\_id\_event\_ts\_idx ON gate.gate\_event\_2022 USING btree (customer\_id, event\_ts) |
| gate | gate\_event\_2022 | gate\_event\_2022\_driver\_id\_event\_ts\_idx | ix\_gate\_event\_driver | btree | f |   | 62070784 | 59 MB | 2038 | CREATE INDEX gate\_event\_2022\_driver\_id\_event\_ts\_idx ON gate.gate\_event\_2022 USING btree (driver\_id, event\_ts) |
| gate | gate\_event\_2022 | gate\_event\_2022\_pkey | gate\_event\_pkey | btree | t | p | 99246080 | 95 MB | 58079 | CREATE UNIQUE INDEX gate\_event\_2022\_pkey ON gate.gate\_event\_2022 USING btree (eir\_no, event\_ts) |
| gate | gate\_event\_2022 | gate\_event\_2022\_unit\_no\_event\_ts\_idx | ix\_gate\_event\_unit | btree | f |   | 104284160 | 99 MB | 128140 | CREATE INDEX gate\_event\_2022\_unit\_no\_event\_ts\_idx ON gate.gate\_event\_2022 USING btree (unit\_no, event\_ts) |
| gate | gate\_event\_2023 | gate\_event\_2023\_customer\_id\_event\_ts\_idx | ix\_gate\_event\_cust | btree | f |   | 64135168 | 61 MB | 13204 | CREATE INDEX gate\_event\_2023\_customer\_id\_event\_ts\_idx ON gate.gate\_event\_2023 USING btree (customer\_id, event\_ts) |
| gate | gate\_event\_2023 | gate\_event\_2023\_driver\_id\_event\_ts\_idx | ix\_gate\_event\_driver | btree | f |   | 64241664 | 61 MB | 2094 | CREATE INDEX gate\_event\_2023\_driver\_id\_event\_ts\_idx ON gate.gate\_event\_2023 USING btree (driver\_id, event\_ts) |
| gate | gate\_event\_2023 | gate\_event\_2023\_pkey | gate\_event\_pkey | btree | t | p | 108740608 | 104 MB | 61484 | CREATE UNIQUE INDEX gate\_event\_2023\_pkey ON gate.gate\_event\_2023 USING btree (eir\_no, event\_ts) |
| gate | gate\_event\_2023 | gate\_event\_2023\_unit\_no\_event\_ts\_idx | ix\_gate\_event\_unit | btree | f |   | 110510080 | 105 MB | 133904 | CREATE INDEX gate\_event\_2023\_unit\_no\_event\_ts\_idx ON gate.gate\_event\_2023 USING btree (unit\_no, event\_ts) |
| gate | gate\_event\_2024 | gate\_event\_2024\_customer\_id\_event\_ts\_idx | ix\_gate\_event\_cust | btree | f |   | 66248704 | 63 MB | 12132 | CREATE INDEX gate\_event\_2024\_customer\_id\_event\_ts\_idx ON gate.gate\_event\_2024 USING btree (customer\_id, event\_ts) |
| gate | gate\_event\_2024 | gate\_event\_2024\_driver\_id\_event\_ts\_idx | ix\_gate\_event\_driver | btree | f |   | 66076672 | 63 MB | 2393 | CREATE INDEX gate\_event\_2024\_driver\_id\_event\_ts\_idx ON gate.gate\_event\_2024 USING btree (driver\_id, event\_ts) |
| gate | gate\_event\_2024 | gate\_event\_2024\_pkey | gate\_event\_pkey | btree | t | p | 111763456 | 107 MB | 43667 | CREATE UNIQUE INDEX gate\_event\_2024\_pkey ON gate.gate\_event\_2024 USING btree (eir\_no, event\_ts) |
| gate | gate\_event\_2024 | gate\_event\_2024\_unit\_no\_event\_ts\_idx | ix\_gate\_event\_unit | btree | f |   | 107479040 | 102 MB | 153405 | CREATE INDEX gate\_event\_2024\_unit\_no\_event\_ts\_idx ON gate.gate\_event\_2024 USING btree (unit\_no, event\_ts) |
| gate | gate\_event\_2025 | gate\_event\_2025\_customer\_id\_event\_ts\_idx | ix\_gate\_event\_cust | btree | f |   | 66076672 | 63 MB | 12225 | CREATE INDEX gate\_event\_2025\_customer\_id\_event\_ts\_idx ON gate.gate\_event\_2025 USING btree (customer\_id, event\_ts) |
| gate | gate\_event\_2025 | gate\_event\_2025\_driver\_id\_event\_ts\_idx | ix\_gate\_event\_driver | btree | f |   | 65355776 | 62 MB | 2438 | CREATE INDEX gate\_event\_2025\_driver\_id\_event\_ts\_idx ON gate.gate\_event\_2025 USING btree (driver\_id, event\_ts) |
| gate | gate\_event\_2025 | gate\_event\_2025\_pkey | gate\_event\_pkey | btree | t | p | 107388928 | 102 MB | 57350 | CREATE UNIQUE INDEX gate\_event\_2025\_pkey ON gate.gate\_event\_2025 USING btree (eir\_no, event\_ts) |
| gate | gate\_event\_2025 | gate\_event\_2025\_unit\_no\_event\_ts\_idx | ix\_gate\_event\_unit | btree | f |   | 109469696 | 104 MB | 133461 | CREATE INDEX gate\_event\_2025\_unit\_no\_event\_ts\_idx ON gate.gate\_event\_2025 USING btree (unit\_no, event\_ts) |
| gate | gate\_event\_2026\_01 | gate\_event\_2026\_01\_customer\_id\_event\_ts\_idx | ix\_gate\_event\_cust | btree | f |   | 5283840 | 5160 kB | 10279 | CREATE INDEX gate\_event\_2026\_01\_customer\_id\_event\_ts\_idx ON gate.gate\_event\_2026\_01 USING btree (customer\_id, event\_ts) |
| gate | gate\_event\_2026\_01 | gate\_event\_2026\_01\_driver\_id\_event\_ts\_idx | ix\_gate\_event\_driver | btree | f |   | 5226496 | 5104 kB | 2759 | CREATE INDEX gate\_event\_2026\_01\_driver\_id\_event\_ts\_idx ON gate.gate\_event\_2026\_01 USING btree (driver\_id, event\_ts) |
| gate | gate\_event\_2026\_01 | gate\_event\_2026\_01\_pkey | gate\_event\_pkey | btree | t | p | 8749056 | 8544 kB | 45561 | CREATE UNIQUE INDEX gate\_event\_2026\_01\_pkey ON gate.gate\_event\_2026\_01 USING btree (eir\_no, event\_ts) |
| gate | gate\_event\_2026\_01 | gate\_event\_2026\_01\_unit\_no\_event\_ts\_idx | ix\_gate\_event\_unit | btree | f |   | 8413184 | 8216 kB | 132765 | CREATE INDEX gate\_event\_2026\_01\_unit\_no\_event\_ts\_idx ON gate.gate\_event\_2026\_01 USING btree (unit\_no, event\_ts) |
| gate | gate\_event\_2026\_02 | gate\_event\_2026\_02\_customer\_id\_event\_ts\_idx | ix\_gate\_event\_cust | btree | f |   | 5029888 | 4912 kB | 13383 | CREATE INDEX gate\_event\_2026\_02\_customer\_id\_event\_ts\_idx ON gate.gate\_event\_2026\_02 USING btree (customer\_id, event\_ts) |
| gate | gate\_event\_2026\_02 | gate\_event\_2026\_02\_driver\_id\_event\_ts\_idx | ix\_gate\_event\_driver | btree | f |   | 5120000 | 5000 kB | 2504 | CREATE INDEX gate\_event\_2026\_02\_driver\_id\_event\_ts\_idx ON gate.gate\_event\_2026\_02 USING btree (driver\_id, event\_ts) |
| gate | gate\_event\_2026\_02 | gate\_event\_2026\_02\_pkey | gate\_event\_pkey | btree | t | p | 8437760 | 8240 kB | 61525 | CREATE UNIQUE INDEX gate\_event\_2026\_02\_pkey ON gate.gate\_event\_2026\_02 USING btree (eir\_no, event\_ts) |

… (104 more rows in the original file)

## lpdb01\_inventory\_2026-11-06.txt

[Open the file](inputs/lpdb01_inventory_2026-11-06.txt) · text, 15 KB

```
[postgres@lpdb01 ~]$ date; hostname; cat /etc/redhat-release; rpm -q glibc openssl
Fri Nov  6 14:22:07 EST 2026
lpdb01.lppool.lan
CentOS Linux release 7.9.2009 (Core)
glibc-2.17-326.el7_9.3.x86_64
openssl-1.0.2k-26.el7_9.x86_64

[postgres@lpdb01 ~]$ free -g | head -2; lscpu | egrep '^(CPU\(s\)|Model name)'
              total        used        free      shared  buff/cache   available
Mem:             31           3           0           8          27          18
CPU(s):                8
Model name:            Intel(R) Xeon(R) CPU E5-2623 v4 @ 2.60GHz

[postgres@lpdb01 ~]$ psql -X poolops
psql (14.13)
Type "help" for help.

poolops=# select version();
                                                 version
---------------------------------------------------------------------------------------------------------
 PostgreSQL 14.13 on x86_64-pc-linux-gnu, compiled by gcc (GCC) 4.8.5 20150623 (Red Hat 4.8.5-44), 64-bit
(1 row)

poolops=# \l+ poolops
   Name  |     Owner     | Encoding |   Collate   |    Ctype    |  Size  | Tablespace
---------+---------------+----------+-------------+-------------+--------+------------
 poolops | poolops_owner | UTF8     | en_US.UTF-8 | en_US.UTF-8 | 893 GB | pg_default
(1 row)

poolops=# \dx
        Name        | Version |   Schema   |                              Description
--------------------+---------+------------+------------------------------------------------------------------------
 adminpack          | 2.1     | pg_catalog | administrative functions for PostgreSQL
 btree_gist         | 1.6     | public     | support for indexing common datatypes in GiST
 citext             | 1.6     | public     | data type for case-insensitive character strings
 lo                 | 1.1     | public     | Large Object maintenance
 pg_cron            | 1.4     | public     | Job scheduler for PostgreSQL
 pg_stat_statements | 1.9     | public     | track planning and execution statistics of all SQL statements executed
 pg_trgm            | 1.6     | public     | text similarity measurement and index searching based on trigrams
 pgcrypto           | 1.3     | public     | cryptographic functions
 plpgsql            | 1.0     | pg_catalog | PL/pgSQL procedural language
(9 rows)

poolops=# \drds
      Role     | Database |                           Settings
---------------+----------+--------------------------------------------------------------
 billing_batch | poolops  | poolops.bank_key=(16 chars, removed from this listing)
 billing_batch |          | enable_hashjoin=off
 rpt_ro        |          | statement_timeout=20min
               | poolops  | search_path=ops, gate, ref, billing, edi, mnr, telem, public
(4 rows)

poolops=# select schemaname||'.'||relname as table, pg_size_pretty(pg_table_size(relid)) as table_size, pg_size_pretty(pg_indexes_size(relid)) as index_size, n_live_tup, n_dead_tup, last_autovacuum::timestamp(0) from pg_stat_user_tables where schemaname <> 'cron' order by pg_total_relation_size(relid) desc;
          table           | table_size | index_size | n_live_tup | n_dead_tup |   last_autovacuum
--------------------------+------------+------------+------------+------------+---------------------
 edi.raw_segment          |      61 GB |      40 GB |  362550817 |   80214660 | 2026-11-05 16:49:56
 telem.device_event       |      57 GB |      44 GB |  371904112 |          0 | 2026-11-04 21:43:39
 telem.geofence_visit     |      13 GB |      18 GB |  184310556 |    9412806 | 2026-11-04 18:44:10
 telem.ping_2026q3        |      19 GB |      11 GB |  223537884 |          0 |
 telem.ping_2026q2        |      19 GB |      11 GB |  220659258 |          0 |
 telem.ping_2025q4        |      19 GB |      11 GB |  218859896 |          0 |
 telem.ping_2026q1        |      18 GB |      11 GB |  215124911 |          0 |
 telem.ping_2025q3        |      19 GB |      11 GB |  217224140 |          0 |
 telem.ping_2025q2        |      18 GB |      11 GB |  213969791 |          0 |
 telem.ping_2025q1        |      18 GB |      10 GB |  208451955 |          0 |
 audit.row_change         |      18 GB |      10 GB |   92417660 |          0 | 2026-11-04 00:11:31
 billing.invoice_line     |    5496 MB |    7709 MB |   37912408 |     330248 | 2026-10-29 16:36:35
 telem.ping_2026q4        |    7936 MB |    4627 MB |   90455141 |          0 | 2026-10-29 23:07:40
 ops.move_history         |    2301 MB |    4147 MB |   24618903 |     206595 | 2026-10-29 17:57:46
 edi.interchange          |    1601 MB |    4427 MB |    7114602 |     698114 | 2026-10-29 22:53:49
 gate.lane_status         |    5745 MB |    0 bytes |         38 |   61904377 | 2026-11-06 14:20:51
 billing.accrual_day      |    1789 MB |    2505 MB |   22871330 |    1040277 | 2026-11-05 12:17:57
 mnr.repair_line          |     541 MB |     601 MB |    5904233 |       6872 | 2026-10-29 17:25:24
 edi.ack                  |     440 MB |     671 MB |    6988215 |      51796 | 2026-11-02 11:47:37
 gate.gate_event_2024     |     311 MB |     335 MB |    2204310 |          0 |
 gate.gate_event_2025     |     310 MB |     332 MB |    2198077 |          0 |
 gate.gate_event_2023     |     302 MB |     332 MB |    2140850 |          0 |
 gate.gate_event_2022     |     284 MB |     310 MB |    2011400 |          0 |
 mnr.damage_photo         |     273 MB |     281 MB |    3108390 |          0 | 2026-11-04 07:55:11
 ops.equipment            |     402 MB |    8040 kB |      18944 |    1188206 | 2026-11-06 14:19:12
 mnr.work_order           |     168 MB |     225 MB |    1338506 |      15902 | 2026-11-05 02:05:04
 gate.reservation         |     163 MB |     169 MB |    1204771 |     402118 | 2026-11-06 11:02:40
 billing.invoice          |      69 MB |      89 MB |     611290 |       1386 | 2026-11-04 11:15:04
 gate.gate_event_2026_05  |      28 MB |      30 MB |     194871 |          0 |
 gate.gate_event_2026_10  |      27 MB |      30 MB |     192405 |        351 | 2026-11-05 07:34:13
 gate.gate_event_2026_08  |      27 MB |      29 MB |     191774 |          0 |
 gate.gate_event_2026_04  |      27 MB |      29 MB |     190433 |          0 |
 gate.gate_event_2026_06  |      27 MB |      29 MB |     189660 |          0 |
 gate.gate_event_2026_09  |      26 MB |      29 MB |     186390 |          0 |
 gate.gate_event_2026_03  |      27 MB |      28 MB |     188020 |          0 |
 gate.gate_event_2026_07  |      26 MB |      28 MB |     183902 |          0 |
 gate.gate_event_2026_01  |      24 MB |      26 MB |     171204 |          0 |
 gate.gate_event_2026_02  |      24 MB |      26 MB |     166918 |          0 |
 gate.driver              |    8944 kB |      24 MB |      88140 |       1138 | 2026-11-05 23:55:42
 ref.rate_lookup_cache    |    8104 kB |    7376 kB |     148220 |          0 | 2026-11-05 02:38:44
 gate.gate_event_2026_11  |    5544 kB |    5992 kB |      38112 |        393 | 2026-11-02 23:06:39
 ops.unit_alias           |    5136 kB |    2960 kB |      61208 |        542 | 2026-11-05 20:08:35
 ops.equipment_hold       |    2456 kB |    2976 kB |      21377 |        407 | 2026-10-29 14:38:15
 billing.dispute          |    1928 kB |     640 kB |       9412 |         40 | 2026-11-04 12:15:45
 audit.privilege_snapshot |    1128 kB |     120 kB |       5508 |         47 | 2026-11-05 09:17:25
 ref.rate                 |     288 kB |     272 kB |       3986 |          4 | 2026-11-04 06:57:22
 ref.customer             |      64 kB |      48 kB |        412 |          0 |
 ref.location             | 8192 bytes |      48 kB |         64 |          0 |
 ref.customer_bank        |      32 kB |      16 kB |        388 |          0 |
 ref.charge_type          | 8192 bytes |      32 kB |         47 |          0 |
 edi.partner              | 8192 bytes |      32 kB |         31 |          0 |
 ref.holiday              | 8192 bytes |      16 kB |         61 |          0 |
 ops.job_registry         | 8192 bytes |      16 kB |          9 |          0 |
(53 rows)

poolops=# select count(*) as large_objects, pg_size_pretty(pg_total_relation_size('pg_largeobject')) from pg_largeobject_metadata;
 large_objects | pg_size_pretty
---------------+----------------
       3108442 | 372 GB
(1 row)

poolops=# select * from pg_prepared_xacts;
 transaction |      gid      |            prepared           |   owner    | database
-------------+---------------+-------------------------------+------------+----------
  1904466218 | edi-322-88213 | 2026-08-09 22:41:16.083114-04 | edi_loader | poolops
(1 row)

poolops=# select datname, age(datfrozenxid) from pg_database order by 2 desc;
  datname  |    age
-----------+-----------
 poolops   | 168204551
 template1 | 112938204
 postgres  | 112938204
 template0 | 112938204
(4 rows)

poolops=# select usename, client_addr, application_name, state, sync_state, replay_lag from pg_stat_replication;
  usename   | client_addr | application_name |   state   | sync_state |    replay_lag
------------+-------------+------------------+-----------+------------+-----------------
 replicator | 10.20.4.12  | lpdb02           | streaming | async      | 00:00:00.004113
(1 row)

poolops=# select slot_name, slot_type, active from pg_replication_slots;
 slot_name | slot_type | active
-----------+-----------+--------
 lpdb02    | physical  | t
(1 row)

poolops=# select jobid, schedule, command, active from cron.job order by jobid;
 jobid |      schedule      |                           command                           | active
-------+--------------------+-------------------------------------------------------------+--------
     1 | */10 * * * *       | select gate.expire_reservations()                           | t
     2 | 15 5 * * *         | select billing.accrue_day(current_date - 1)                 | t
     3 | 30 6 * * *         | select edi.purge_raw_segments()                             | t
     4 | 30 8 * * *         | refresh materialized view concurrently billing.mv_unit_days | t
     5 | 10 8 25 * *        | select gate.make_month_partition()                          | t
     6 | 20 8 15 3,6,9,12 * | select telem.make_quarter_partition()                       | t
     7 | 0 11 * * 1         | select audit.snapshot_privileges()                          | t
(7 rows)

poolops=# select jobid, max(start_time)::timestamptz(0) as last_start, (array_agg(status order by start_time desc))[1] as status from cron.job_run_details group by 1 order by 1;
 jobid |       last_start       |   status
-------+------------------------+-----------
     1 | 2026-11-06 14:20:00-05 | succeeded
     2 | 2026-11-06 00:15:00-05 | succeeded
     3 | 2026-11-06 01:30:00-05 | succeeded
     4 | 2026-11-06 03:30:00-05 | succeeded
     5 | 2026-10-25 04:10:00-04 | succeeded
     6 | 2026-09-15 04:20:00-04 | succeeded
     7 | 2026-11-02 06:00:00-05 | succeeded
(7 rows)

poolops=# select left(query,86) as query, calls, round(mean_exec_time::numeric,1) as mean_ms, round((total_exec_time/3600000)::numeric,1) as total_h from pg_stat_statements order by total_exec_time desc limit 10;
                                         query                                          |   calls   | mean_ms | total_h
----------------------------------------------------------------------------------------+-----------+---------+---------
 select * from gate.v_lane_board where location_id = $1                                 |     88204 |  4118.6 |   100.9
 INSERT INTO telem.ping(device_sn, ping_ts, lat, lon, speed_mph, heading, batt_mv) VALU | 131884020 |     0.4 |    14.7
 UPDATE gate.lane_status SET state = $1, updated_at = now() WHERE location_id = $2 AND  |  11204118 |     3.1 |     9.6
 select * from ops.find_unit($1)                                                        |   1204330 |    11.2 |     3.7
 SELECT g.* FROM gate.gate_event g WHERE g.unit_no = $1 AND g.event_ts > $2 ORDER BY g. |    902114 |     9.6 |     2.4
 select billing.accrue_day(current_date - $1)                                           |        90 | 71204.5 |     1.8
 refresh materialized view concurrently billing.mv_unit_days                            |        90 | 52610.0 |     1.3
 INSERT INTO edi.raw_segment(interchange_id, seg_no, seg_tag, ref_val, body) SELECT * F |    232410 |    18.8 |     1.2
 select edi.purge_raw_segments()                                                        |        90 | 41802.7 |     1.0
 SELECT lo_get($1)                                                                      |   1118204 |     2.2 |     0.7
(10 rows)

poolops=# select stats_reset from pg_stat_database where datname='poolops';
          stats_reset
-------------------------------
 2026-08-08 20:14:55.120881-04
(1 row)

poolops=# \q
[postgres@lpdb01 ~]$ /usr/pgsql-14/bin/pg_controldata /var/lib/pgsql/14/data | egrep -v -i 'checkpoint|redo|oldest|next'
pg_control version number:            1300
Catalog version number:               202107181
Database system identifier:           7056120884417905132
Database cluster state:               in production
pg_control last modified:             Fri 06 Nov 2026 02:21:40 PM EST
Fake LSN counter for unlogged rels:   0/3E8
Minimum recovery ending location:     0/0
Min recovery ending loc's timeline:   0
Backup start location:                0/0
Backup end location:                  0/0
End-of-backup record required:        no
wal_level setting:                    replica
wal_log_hints setting:                off
max_connections setting:              250
max_worker_processes setting:         8
max_wal_senders setting:              10
max_prepared_xacts setting:           20
max_locks_per_xact setting:           64
track_commit_timestamp setting:       off
Maximum data alignment:               8
Database block size:                  8192
Blocks per segment of large relation: 131072
WAL block size:                       8192
Bytes per WAL segment:                67108864
Maximum length of identifiers:        64
Maximum columns in an index:          32
Maximum size of a TOAST chunk:        1996
Size of a large-object chunk:         2048
Date/time type storage:               64-bit integers
Float8 argument passing:              by value
Data page checksum version:           1

[postgres@lpdb01 ~]$ grep -v '^#' /var/lib/pgsql/14/data/pg_hba.conf | grep .
local   all             postgres                                peer
local   all             all                                     scram-sha-256
host    poolops         yardline_app    10.20.4.30/32           scram-sha-256
host    poolops         edi_loader      10.20.4.31/32           scram-sha-256
host    poolops         billing_batch   10.20.4.0/24            scram-sha-256
host    poolops         rpt_ro          10.20.4.0/24            scram-sha-256
host    all             nagios          10.20.4.50/32           scram-sha-256
host    replication     replicator      10.20.4.0/24            scram-sha-256

[postgres@lpdb02 ~]$ psql -X -Atc "select pg_is_in_recovery(), stats_reset from pg_stat_database where datname='poolops'" poolops
t|2026-08-08 20:31:12.664012-04
```

## lpdb01\_postgresql.conf

[Open the file](inputs/lpdb01_postgresql.conf) · CONF file, 2 KB

```
# ---------------------------------------------------------------------------
# lpdb01 /var/lib/pgsql/14/data/postgresql.conf
# Copied to lpdb02 by hand after every change. If you change one, change both.
# R. Hussain, last edit 2025-02-11
# ---------------------------------------------------------------------------

# FILES
hba_file = '/var/lib/pgsql/14/data/pg_hba.conf'
ident_file = '/var/lib/pgsql/14/data/pg_ident.conf'

# CONNECTIONS
listen_addresses = '*'
port = 5432
max_connections = 250                   # pgbouncer on lpapp01 holds 120, reports and people use the rest
superuser_reserved_connections = 3
password_encryption = scram-sha-256

# MEMORY (32 GB box)
shared_buffers = 8GB
effective_cache_size = 22GB
work_mem = 32MB
maintenance_work_mem = 1GB
huge_pages = try
max_prepared_transactions = 20          # EDI loader, do not set to 0

# DISK AND PLANNER (SAS array)
random_page_cost = 4.0
effective_io_concurrency = 2
stats_temp_directory = '/run/pg_stats_tmp'

# WAL
wal_level = replica
max_wal_size = 4GB
min_wal_size = 1GB
checkpoint_timeout = 10min
checkpoint_completion_target = 0.9
wal_compression = on
max_wal_senders = 10
max_replication_slots = 10
wal_keep_size = 8GB
archive_mode = off

# STANDBY (read on lpdb02, harmless on lpdb01)
hot_standby = on
max_standby_streaming_delay = 120s
promote_trigger_file = '/var/lib/pgsql/failover.trigger'
vacuum_defer_cleanup_age = 100000       # 2022-11: Monday reports on lpdb02 were being cancelled

# AUTOVACUUM
autovacuum = on
autovacuum_max_workers = 4
autovacuum_vacuum_cost_limit = 1000
autovacuum_vacuum_scale_factor = 0.05
autovacuum_analyze_scale_factor = 0.02
old_snapshot_threshold = -1

# LIBRARIES
shared_preload_libraries = 'pg_stat_statements,pg_cron'
cron.database_name = 'poolops'
pg_stat_statements.max = 5000
pg_stat_statements.track = top
track_io_timing = on

# LOCALE AND TIME
timezone = 'America/New_York'
log_timezone = 'America/New_York'
datestyle = 'iso, mdy'
lc_messages = 'en_US.UTF-8'
lc_monetary = 'en_US.UTF-8'
lc_numeric = 'en_US.UTF-8'
lc_time = 'en_US.UTF-8'
default_text_search_config = 'pg_catalog.english'

# LOGGING
logging_collector = on
log_directory = 'log'
log_filename = 'postgresql-%a.log'
log_truncate_on_rotation = on
log_rotation_age = 1d
log_rotation_size = 0
log_line_prefix = '%m [%p] %u@%d %a '
log_min_duration_statement = 2000
log_checkpoints = on
log_lock_waits = on
log_autovacuum_min_duration = 60s
```

## lpdb03\_lpdb04\_build\_sheet.txt

[Open the file](inputs/lpdb03_lpdb04_build_sheet.txt) · text, 4 KB

```
LAMBERTS POINT EQUIPMENT POOL - SERVER BUILD SHEET
Hosts: lpdb03 (to be primary), lpdb04 (to be standby). Identical hardware, same rack, PO 26-0418.
Built 2026-10-09, re-imaged after the October rehearsal. Sheet updated 2026-11-03 by Andre Turner.

Addresses
  lpdb01   10.20.4.11   primary today
  lpdb02   10.20.4.12   standby today, report reads
  lpdb03   10.20.4.13   new
  lpdb04   10.20.4.14   new
  lpapp01  10.20.4.30   YardLine application, pgbouncer 1.23 on 6432
  lpedi01  10.20.4.31   EDI loader (connects straight to the database, port 5432, host set in /etc/ediload/ediload.ini)
  lpbak01  10.20.4.40   backup NAS, NFS export mounted at /backup on all four database hosts, 14 TB free
  lpmon01  10.20.4.50   Nagios

All database hosts are on the same 10 Gb switch. lpdb01 and lpdb02 have 10 Gb cards but the SAS array
tops out well before the network does.

State on 2026-11-03: operating system and packages installed, /pgdata empty, no PostgreSQL cluster
initialised on either host. postgres has passwordless ssh between all four hosts. The replicator password
is in ~postgres/.pgpass on all four.

----------------------------------------------------------------------------------------------------------
[root@lpdb03 ~]# cat /etc/rocky-release; uname -r; rpm -q glibc glibc-langpack-en openssl-libs
Rocky Linux release 9.7 (Blue Onyx)
5.14.0-611.5.1.el9_7.x86_64
glibc-2.34-231.el9_7.2.x86_64
glibc-langpack-en-2.34-231.el9_7.2.x86_64
openssl-libs-3.5.1-4.el9_7.x86_64

[root@lpdb03 ~]# lscpu | egrep '^(CPU\(s\)|Thread|Core|Socket|Model name)'
CPU(s):                  16
Model name:              Intel(R) Xeon(R) Silver 4509Y
Thread(s) per core:      2
Core(s) per socket:      8
Socket(s):               1

[root@lpdb03 ~]# free -g | head -2
               total        used        free      shared  buff/cache   available
Mem:             125           2         122           0           1         123

[root@lpdb03 ~]# df -hT /pgdata /backup /
Filesystem                  Type  Size  Used Avail Use% Mounted on
/dev/mapper/vg_pg-pgdata    xfs   1.6T   12G  1.6T   1% /pgdata
lpbak01:/export/dbbackup    nfs4   22T  8.1T   14T  37% /backup
/dev/mapper/rl-root         xfs    70G  6.2G   64G   9% /

[root@lpdb03 ~]# xfs_info /pgdata | egrep 'meta-data|crc|reflink|^data'
meta-data=/dev/mapper/vg_pg-pgdata isize=512    agcount=32, agsize=13107200 blks
         =                       crc=1        finobt=1, sparse=1, rmapbt=0
         =                       reflink=1    bigtime=1 inobtcount=1 nrext64=0
data     =                       bsize=4096   blocks=419430400, imaxpct=5

[root@lpdb03 ~]# dnf list installed | egrep 'postgresql|pg_cron'
postgresql14.x86_64                14.24-1PGDG.rhel9        @lp-mirror-pgdg14
postgresql14-contrib.x86_64        14.24-1PGDG.rhel9        @lp-mirror-pgdg14
postgresql14-libs.x86_64           14.24-1PGDG.rhel9        @lp-mirror-pgdg14
postgresql14-server.x86_64         14.24-1PGDG.rhel9        @lp-mirror-pgdg14
pg_cron_14.x86_64                  1.6.7-1PGDG.rhel9        @lp-mirror-pgdg14
postgresql17.x86_64                17.11-1PGDG.rhel9        @lp-mirror-pgdg17
postgresql17-contrib.x86_64        17.11-1PGDG.rhel9        @lp-mirror-pgdg17
postgresql17-libs.x86_64           17.11-1PGDG.rhel9        @lp-mirror-pgdg17
postgresql17-server.x86_64         17.11-1PGDG.rhel9        @lp-mirror-pgdg17
pg_cron_17.x86_64                  1.6.7-1PGDG.rhel9        @lp-mirror-pgdg17

lpdb04: same output apart from host name.

Mirror notes
  lp-mirror was last synced 2026-11-02. It carries el9 builds of 14 and 17 only.
  There are no el7 builds of 17 anywhere. PGDG stopped building for el7 before 16.

Accounts
  postgres (uid 26) on all four. The on-call operator signs in as himself and uses sudo -iu postgres.
  Operator for the change: Andre Turner.
```

## poolops\_schema\_2026-11-06.sql

[Open the file](inputs/poolops_schema_2026-11-06.sql) · SQL code, 122 KB

```
--
-- PostgreSQL database dump
--

-- Dumped from database version 14.13
-- Dumped by pg_dump version 14.13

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
-- Name: audit; Type: SCHEMA; Schema: -; Owner: poolops_owner
--

CREATE SCHEMA audit;


ALTER SCHEMA audit OWNER TO poolops_owner;

--
-- Name: billing; Type: SCHEMA; Schema: -; Owner: poolops_owner
--

CREATE SCHEMA billing;


ALTER SCHEMA billing OWNER TO poolops_owner;

--
-- Name: edi; Type: SCHEMA; Schema: -; Owner: poolops_owner
--

CREATE SCHEMA edi;


ALTER SCHEMA edi OWNER TO poolops_owner;

--
-- Name: gate; Type: SCHEMA; Schema: -; Owner: poolops_owner
--

CREATE SCHEMA gate;


ALTER SCHEMA gate OWNER TO poolops_owner;

--
-- Name: mnr; Type: SCHEMA; Schema: -; Owner: poolops_owner
--

CREATE SCHEMA mnr;


ALTER SCHEMA mnr OWNER TO poolops_owner;

--
-- Name: ops; Type: SCHEMA; Schema: -; Owner: poolops_owner
--

CREATE SCHEMA ops;


ALTER SCHEMA ops OWNER TO poolops_owner;

--
-- Name: ref; Type: SCHEMA; Schema: -; Owner: poolops_owner
--

CREATE SCHEMA ref;


ALTER SCHEMA ref OWNER TO poolops_owner;

--
-- Name: telem; Type: SCHEMA; Schema: -; Owner: poolops_owner
--

CREATE SCHEMA telem;


ALTER SCHEMA telem OWNER TO poolops_owner;

--
-- Name: adminpack; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS adminpack WITH SCHEMA pg_catalog;


--
-- Name: EXTENSION adminpack; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION adminpack IS 'administrative functions for PostgreSQL';


--
-- Name: btree_gist; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS btree_gist WITH SCHEMA public;


--
-- Name: EXTENSION btree_gist; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION btree_gist IS 'support for indexing common datatypes in GiST';


--
-- Name: citext; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS citext WITH SCHEMA public;


--
-- Name: EXTENSION citext; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION citext IS 'data type for case-insensitive character strings';


--
-- Name: lo; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS lo WITH SCHEMA public;


--
-- Name: EXTENSION lo; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION lo IS 'Large Object maintenance';


--
-- Name: pg_cron; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS pg_cron WITH SCHEMA public;


--
-- Name: EXTENSION pg_cron; Type: COMMENT; Schema: -; Owner:
--

COMMENT ON EXTENSION pg_cron IS 'Job scheduler for PostgreSQL';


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
-- Name: equip_status; Type: TYPE; Schema: ops; Owner: postgres
--

CREATE TYPE ops.equip_status AS ENUM (
    'AVAILABLE',
    'OUT_GATED',
    'ON_HOLD',
    'SHOP',
    'OFF_HIRE',
    'LOST'
);


ALTER TYPE ops.equip_status OWNER TO postgres;

--
-- Name: move_kind; Type: TYPE; Schema: ops; Owner: postgres
--

CREATE TYPE ops.move_kind AS ENUM (
    'IN',
    'OUT',
    'REPO',
    'SHOP',
    'XFER'
);


ALTER TYPE ops.move_kind OWNER TO postgres;

--
-- Name: scac_t; Type: DOMAIN; Schema: ref; Owner: postgres
--

CREATE DOMAIN ref.scac_t AS character varying(4) COLLATE pg_catalog."C";


ALTER DOMAIN ref.scac_t OWNER TO postgres;

--
-- Name: unit_no_t; Type: DOMAIN; Schema: ref; Owner: postgres
--

CREATE DOMAIN ref.unit_no_t AS character varying(11)
	CONSTRAINT unit_no_t_check CHECK (((VALUE)::text ~ '^[A-Z]{4}[0-9]{6,7}$'::text));


ALTER DOMAIN ref.unit_no_t OWNER TO postgres;

--
-- Name: log_row(); Type: FUNCTION; Schema: audit; Owner: poolops_owner
--

CREATE FUNCTION audit.log_row() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  INSERT INTO audit.row_change(table_name, row_key, op, old_row) VALUES (TG_TABLE_NAME, coalesce(to_jsonb(OLD)->>TG_ARGV[0],'?'), left(TG_OP,1)::"char", to_jsonb(OLD));
  RETURN NULL;
END $$;


ALTER FUNCTION audit.log_row() OWNER TO poolops_owner;

--
-- Name: snapshot_privileges(); Type: FUNCTION; Schema: audit; Owner: poolops_owner
--

CREATE FUNCTION audit.snapshot_privileges() RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE n bigint;
BEGIN
  INSERT INTO audit.privilege_snapshot(schema_name, object_name, kind, acl)
  SELECT s.nspname, c.relname, c.relkind, c.relacl FROM pg_class c JOIN pg_namespace s ON s.oid = c.relnamespace
   WHERE s.nspname IN ('ref','ops','gate','telem','billing','edi','mnr') AND c.relacl IS NOT NULL;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION audit.snapshot_privileges() OWNER TO poolops_owner;

--
-- Name: accrue_day(date); Type: FUNCTION; Schema: billing; Owner: poolops_owner
--

CREATE FUNCTION billing.accrue_day(p_day date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE n bigint;
BEGIN
  INSERT INTO billing.accrual_day(customer_id, equip_id, unit_no, accrual_date, daily_rate, billable)
  SELECT m.customer_id, e.equip_id, e.unit_no, p_day, coalesce(k.daily_rate, 0), coalesce(k.daily_rate, 0) > 0
    FROM ops.equipment e
    CROSS JOIN LATERAL (SELECT h.customer_id, h.kind FROM ops.move_history h
                         WHERE h.unit_no = e.unit_no AND h.move_ts < p_day + 1 ORDER BY h.move_ts DESC LIMIT 1) m
    LEFT JOIN ref.rate_lookup_cache k ON k.customer_id = m.customer_id AND k.equip_type = e.equip_type AND k.as_of = p_day
   WHERE m.kind = 'OUT' AND m.customer_id IS NOT NULL
  ON CONFLICT (equip_id, accrual_date, customer_id) DO NOTHING;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION billing.accrue_day(p_day date) OWNER TO poolops_owner;

--
-- Name: ach_batch(date); Type: FUNCTION; Schema: billing; Owner: poolops_owner
--

CREATE FUNCTION billing.ach_batch(p_month date) RETURNS TABLE(customer_id integer, scac text, aba_no text, acct_no text, amount numeric)
    LANGUAGE sql STABLE
    AS $$
  SELECT c.customer_id, c.scac::text, b.aba_no::text, billing.get_bank_acct(c.customer_id), sum(i.total)
    FROM billing.invoice i JOIN ref.customer c USING (customer_id) JOIN ref.customer_bank b USING (customer_id)
   WHERE i.invoice_date >= p_month AND i.invoice_date < p_month + interval '1 month' AND i.status = 'POSTED'
   GROUP BY 1,2,3 ORDER BY 2 $$;


ALTER FUNCTION billing.ach_batch(p_month date) OWNER TO poolops_owner;

--
-- Name: get_bank_acct(integer); Type: FUNCTION; Schema: billing; Owner: poolops_owner
--

CREATE FUNCTION billing.get_bank_acct(p_customer integer) RETURNS text
    LANGUAGE sql STABLE SECURITY DEFINER
    AS $$
  SELECT convert_from(public.decrypt(acct_enc, convert_to(current_setting('poolops.bank_key'),'UTF8'), 'bf'), 'UTF8') FROM ref.customer_bank WHERE customer_id = p_customer $$;


ALTER FUNCTION billing.get_bank_acct(p_customer integer) OWNER TO poolops_owner;

--
-- Name: open_statement(date); Type: FUNCTION; Schema: billing; Owner: poolops_owner
--

CREATE FUNCTION billing.open_statement(p_month date) RETURNS refcursor
    LANGUAGE plpgsql
    AS $$
DECLARE
  c_stmt CURSOR (m date) FOR
    SELECT c.scac, i.invoice_no, i.invoice_date, i.due_date, i.po_ref, i.total
      FROM billing.invoice i JOIN ref.customer c USING (customer_id)
     WHERE i.invoice_date >= m AND i.invoice_date < m + interval '1 month'
     ORDER BY c.scac, i.invoice_no;
BEGIN
  OPEN c_stmt(p_month);
  RETURN c_stmt;
END $$;


ALTER FUNCTION billing.open_statement(p_month date) OWNER TO poolops_owner;

--
-- Name: set_bank_acct(integer, text, text); Type: FUNCTION; Schema: billing; Owner: poolops_owner
--

CREATE FUNCTION billing.set_bank_acct(p_customer integer, p_aba text, p_acct text) RETURNS void
    LANGUAGE sql
    AS $$
  INSERT INTO ref.customer_bank(customer_id, aba_no, acct_enc)
  VALUES (p_customer, p_aba, public.encrypt(convert_to(p_acct,'UTF8'), convert_to(current_setting('poolops.bank_key'),'UTF8'), 'bf'))
  ON CONFLICT (customer_id) DO UPDATE SET aba_no = EXCLUDED.aba_no, acct_enc = EXCLUDED.acct_enc, updated_at = now() $$;


ALTER FUNCTION billing.set_bank_acct(p_customer integer, p_aba text, p_acct text) OWNER TO poolops_owner;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: interchange; Type: TABLE; Schema: edi; Owner: poolops_owner
--

CREATE TABLE edi.interchange (
    interchange_id bigint NOT NULL,
    sender_id character varying(15) NOT NULL,
    receiver_id character varying(15) NOT NULL,
    control_no character varying(9) NOT NULL,
    doc_type character varying(3) NOT NULL,
    received_at timestamp with time zone DEFAULT now() NOT NULL,
    unit_list text[],
    file_sha bytea,
    status text DEFAULT 'NEW'::text NOT NULL
);


ALTER TABLE edi.interchange OWNER TO poolops_owner;

--
-- Name: find_by_unit(text); Type: FUNCTION; Schema: edi; Owner: poolops_owner
--

CREATE FUNCTION edi.find_by_unit(p_unit text) RETURNS SETOF edi.interchange
    LANGUAGE sql STABLE
    AS $$ SELECT * FROM edi.interchange WHERE unit_list @> ARRAY[p_unit] ORDER BY received_at DESC $$;


ALTER FUNCTION edi.find_by_unit(p_unit text) OWNER TO poolops_owner;

--
-- Name: purge_raw_segments(interval); Type: FUNCTION; Schema: edi; Owner: poolops_owner
--

CREATE FUNCTION edi.purge_raw_segments(p_keep interval DEFAULT '400 days'::interval) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE n bigint;
BEGIN
  DELETE FROM edi.raw_segment WHERE loaded_at < now() - p_keep;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION edi.purge_raw_segments(p_keep interval) OWNER TO poolops_owner;

--
-- Name: expire_reservations(); Type: FUNCTION; Schema: gate; Owner: poolops_owner
--

CREATE FUNCTION gate.expire_reservations() RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE n int;
BEGIN
  DELETE FROM gate.reservation WHERE used_at IS NULL AND expires_at < now() - interval '2 days';
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION gate.expire_reservations() OWNER TO poolops_owner;

--
-- Name: log_move(); Type: FUNCTION; Schema: gate; Owner: poolops_owner
--

CREATE FUNCTION gate.log_move() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  INSERT INTO ops.move_history(unit_no, move_ts, kind, to_location_id, customer_id, eir_no)
  VALUES (NEW.unit_no, NEW.event_ts, CASE NEW.direction WHEN 'I' THEN 'IN'::ops.move_kind ELSE 'OUT'::ops.move_kind END, NEW.location_id, NEW.customer_id, NEW.eir_no)
  ON CONFLICT (unit_no, move_ts, kind) DO NOTHING;
  UPDATE ops.equipment SET status = CASE NEW.direction WHEN 'I' THEN 'AVAILABLE'::ops.equip_status ELSE 'OUT_GATED'::ops.equip_status END,
         last_location_id = NEW.location_id WHERE unit_no = NEW.unit_no;
  RETURN NEW;
END $$;


ALTER FUNCTION gate.log_move() OWNER TO poolops_owner;

--
-- Name: make_month_partition(date); Type: FUNCTION; Schema: gate; Owner: poolops_owner
--

CREATE FUNCTION gate.make_month_partition(p_month date DEFAULT ((date_trunc('month'::text, now()) + '1 mon'::interval))::date) RETURNS text
    LANGUAGE plpgsql
    AS $$
DECLARE t text := 'gate_event_' || to_char(p_month, 'YYYY_MM');
BEGIN
  EXECUTE format('CREATE TABLE IF NOT EXISTS gate.%I PARTITION OF gate.gate_event FOR VALUES FROM (%L) TO (%L)', t, p_month, (p_month + interval '1 month')::date);
  EXECUTE format('GRANT SELECT, INSERT, UPDATE ON gate.%I TO yardline_app, edi_loader', t);
  RETURN t;
END $$;


ALTER FUNCTION gate.make_month_partition(p_month date) OWNER TO poolops_owner;

--
-- Name: next_eir(integer); Type: FUNCTION; Schema: gate; Owner: poolops_owner
--

CREATE FUNCTION gate.next_eir(p_location integer) RETURNS text
    LANGUAGE sql
    AS $$ SELECT to_char(p_location,'FM000') || '-' || to_char(nextval('gate.eir_no_seq'),'FM000000000') $$;


ALTER FUNCTION gate.next_eir(p_location integer) OWNER TO poolops_owner;

--
-- Name: touch_lane(); Type: FUNCTION; Schema: gate; Owner: poolops_owner
--

CREATE FUNCTION gate.touch_lane() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  UPDATE gate.lane_status SET current_eir = NEW.eir_no, state = 'BUSY', truck_at = NEW.event_ts, updated_at = now()
   WHERE location_id = NEW.location_id AND lane_no = NEW.lane_no;
  RETURN NEW;
END $$;


ALTER FUNCTION gate.touch_lane() OWNER TO poolops_owner;

--
-- Name: device_for(text); Type: FUNCTION; Schema: ops; Owner: poolops_owner
--

CREATE FUNCTION ops.device_for(p_unit text) RETURNS text
    LANGUAGE sql STABLE
    AS $$ SELECT device_sn FROM ops.equipment WHERE unit_no = p_unit $$;


ALTER FUNCTION ops.device_for(p_unit text) OWNER TO poolops_owner;

--
-- Name: equipment; Type: TABLE; Schema: ops; Owner: poolops_owner
--

CREATE TABLE ops.equipment (
    equip_id bigint NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    plate_state character(2),
    plate_no character varying(10),
    vin character varying(17) COLLATE pg_catalog."C",
    equip_type character varying(4) NOT NULL,
    status ops.equip_status DEFAULT 'AVAILABLE'::ops.equip_status NOT NULL,
    last_location_id integer,
    device_sn text,
    attrs jsonb DEFAULT '{}'::jsonb NOT NULL,
    in_service date,
    retired_at timestamp with time zone
);


ALTER TABLE ops.equipment OWNER TO poolops_owner;

--
-- Name: find_unit(text); Type: FUNCTION; Schema: ops; Owner: poolops_owner
--

CREATE FUNCTION ops.find_unit(p text) RETURNS SETOF ops.equipment
    LANGUAGE sql STABLE
    AS $$ SELECT * FROM ops.equipment WHERE ops.norm_unit(unit_no::text) = ops.norm_unit(p) $$;


ALTER FUNCTION ops.find_unit(p text) OWNER TO poolops_owner;

--
-- Name: norm_unit(text); Type: FUNCTION; Schema: ops; Owner: poolops_owner
--

CREATE FUNCTION ops.norm_unit(p text) RETURNS text
    LANGUAGE plpgsql IMMUTABLE
    AS $$
BEGIN
  -- "LPTZ 123456-7", "lptz1234567" and "LPTZ123456" all have to land on the same key
  RETURN strip_check_digit(upper(regexp_replace(p, '[^A-Za-z0-9]', '', 'g')));
END $$;


ALTER FUNCTION ops.norm_unit(p text) OWNER TO poolops_owner;

--
-- Name: strip_check_digit(text); Type: FUNCTION; Schema: ops; Owner: poolops_owner
--

CREATE FUNCTION ops.strip_check_digit(p text) RETURNS text
    LANGUAGE sql IMMUTABLE
    AS $_$ SELECT CASE WHEN p ~ '^[A-Z]{4}[0-9]{7}$' THEN left(p,10) ELSE p END $_$;


ALTER FUNCTION ops.strip_check_digit(p text) OWNER TO poolops_owner;

--
-- Name: free_days(integer, date); Type: FUNCTION; Schema: ref; Owner: poolops_owner
--

CREATE FUNCTION ref.free_days(p_customer integer, p_on date) RETURNS integer
    LANGUAGE plpgsql STABLE
    AS $$
DECLARE v int;
BEGIN
  SELECT coalesce(max(r.free_days), c.free_days) INTO v
    FROM customer c LEFT JOIN rate r ON r.customer_id = c.customer_id AND r.effective @> p_on
   WHERE c.customer_id = p_customer GROUP BY c.free_days;
  RETURN coalesce(v, 0);
END $$;


ALTER FUNCTION ref.free_days(p_customer integer, p_on date) OWNER TO poolops_owner;

--
-- Name: rebuild_rate_cache(date, date); Type: FUNCTION; Schema: ref; Owner: poolops_owner
--

CREATE FUNCTION ref.rebuild_rate_cache(p_from date DEFAULT (CURRENT_DATE - 45), p_to date DEFAULT (CURRENT_DATE + 45)) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE n bigint;
BEGIN
  -- called by the YardLine rate screen on save. Cache rows are never written any other way.
  TRUNCATE ref.rate_lookup_cache;
  INSERT INTO ref.rate_lookup_cache
  SELECT r.customer_id, r.equip_type, d::date, r.daily_rate, r.free_days
    FROM ref.rate r CROSS JOIN generate_series(p_from, p_to, interval '1 day') d
   WHERE r.effective @> d::date;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION ref.rebuild_rate_cache(p_from date, p_to date) OWNER TO poolops_owner;

--
-- Name: make_quarter_partition(date); Type: FUNCTION; Schema: telem; Owner: poolops_owner
--

CREATE FUNCTION telem.make_quarter_partition(p_start date DEFAULT ((date_trunc('quarter'::text, now()) + '3 mons'::interval))::date) RETURNS text
    LANGUAGE plpgsql
    AS $$
DECLARE t text := 'ping_' || to_char(p_start, 'YYYY"q"Q');
BEGIN
  EXECUTE format('CREATE TABLE IF NOT EXISTS telem.%I PARTITION OF telem.ping FOR VALUES FROM (%L) TO (%L)', t, p_start, (p_start + interval '3 months')::date);
  RETURN t;
END $$;


ALTER FUNCTION telem.make_quarter_partition(p_start date) OWNER TO poolops_owner;

--
-- Name: privilege_snapshot; Type: TABLE; Schema: audit; Owner: poolops_owner
--

CREATE TABLE audit.privilege_snapshot (
    snap_id bigint NOT NULL,
    taken_at timestamp with time zone DEFAULT now() NOT NULL,
    schema_name name NOT NULL,
    object_name name NOT NULL,
    kind "char" NOT NULL,
    acl aclitem[]
);


ALTER TABLE audit.privilege_snapshot OWNER TO poolops_owner;

--
-- Name: privilege_snapshot_snap_id_seq; Type: SEQUENCE; Schema: audit; Owner: poolops_owner
--

ALTER TABLE audit.privilege_snapshot ALTER COLUMN snap_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME audit.privilege_snapshot_snap_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: row_change; Type: TABLE; Schema: audit; Owner: poolops_owner
--

CREATE TABLE audit.row_change (
    change_id bigint NOT NULL,
    table_name name NOT NULL,
    row_key text NOT NULL,
    op "char" NOT NULL,
    changed_by name DEFAULT CURRENT_USER NOT NULL,
    changed_at timestamp with time zone DEFAULT now() NOT NULL,
    old_row jsonb
);


ALTER TABLE audit.row_change OWNER TO poolops_owner;

--
-- Name: row_change_change_id_seq; Type: SEQUENCE; Schema: audit; Owner: poolops_owner
--

ALTER TABLE audit.row_change ALTER COLUMN change_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME audit.row_change_change_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: accrual_day; Type: TABLE; Schema: billing; Owner: poolops_owner
--

CREATE TABLE billing.accrual_day (
    customer_id integer NOT NULL,
    equip_id bigint NOT NULL,
    unit_no ref.unit_no_t NOT NULL,
    accrual_date date NOT NULL,
    daily_rate numeric(9,2) NOT NULL,
    billable boolean DEFAULT true NOT NULL,
    invoice_id bigint
);


ALTER TABLE billing.accrual_day OWNER TO poolops_owner;

--
-- Name: dispute; Type: TABLE; Schema: billing; Owner: poolops_owner
--

CREATE TABLE billing.dispute (
    dispute_id integer NOT NULL,
    dispute_no character varying(12) NOT NULL,
    invoice_id bigint NOT NULL,
    opened_at timestamp with time zone DEFAULT now() NOT NULL,
    reason_code text,
    resolution text,
    closed_at timestamp with time zone
);


ALTER TABLE billing.dispute OWNER TO poolops_owner;

--
-- Name: dispute_dispute_id_seq; Type: SEQUENCE; Schema: billing; Owner: poolops_owner
--

ALTER TABLE billing.dispute ALTER COLUMN dispute_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME billing.dispute_dispute_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: invoice; Type: TABLE; Schema: billing; Owner: poolops_owner
--

CREATE TABLE billing.invoice (
    invoice_id bigint NOT NULL,
    invoice_no character varying(14) NOT NULL,
    customer_id integer NOT NULL,

… (the rest is in the original file)
```

## rehearsal\_lpdb03\_2026-10.xlsx

[Open the file](inputs/rehearsal_lpdb03_2026-10.xlsx) · Excel workbook, 12 KB

**Sheet: Steps**

| Rehearsal on lpdb03, 16 to 18 October 2026, R. Hussain. Minutes unless it says otherwise. |   |   |   |   |
|---|---|---|---|---|
| Step | When | What | Minutes | Notes |
| S1 | Fri 16 Oct 22:00 | pg\_dump -Fd -j6 from lpdb02 to /backup | 171 | Copy is as of Fri 16 Oct 22:00. |
| S2 | Sat 17 Oct 01:05 | pg\_restore -j8 into a new 17.11 cluster on lpdb03, data only part | 158 |   |
| S3 | Sat 17 Oct 03:43 | pg\_restore -j8, indexes, constraints, triggers, matview | 214 | Ended "errors ignored on restore: 4". restore.err went with the re-image, I did not get to it. |
| S4 | Sat 17 Oct 07:40 | vacuumdb --analyze-in-stages -j8, all three stages | 24 | Nothing else running. |
| S5 | Sat 17 Oct 08:30 on | Every index dropped and built again, one at a time | see Index builds | maintenance\_work\_mem 2GB, max\_parallel\_maintenance\_workers 2, max\_wal\_size 64GB |
| S6 | Sat 17 Oct 17:10 | Two ping primary keys built side by side | no change | Each finished in its one-at-a-time time. |
| S7 | Sat 17 Oct 17:45 | Three ping primary keys built side by side | x 1.6 each | CPU and disk both flat out. Four was worse. |
| S8 | Sun 18 Oct 09:00 | pg\_upgrade 14 -&gt; 17 timing. Made-up 14 cluster on lpdb03 holding 3.1 million small large objects and nothing else | 38 | --link, 8 jobs. Nearly all of it is "Restoring database schemas". --jobs makes no difference with one database. |
| S9 | Sun 18 Oct 10:30 | cp --reflink=always of an 880 GB directory tree on a scratch reflink XFS volume, lpdb03 | 3 |   |
| S10 | Sun 18 Oct 11:00 | pg\_basebackup lpdb01 -&gt; lpdb03, streamed WAL | 97 | Source disks are the limit. Gate did not notice, Sunday. |
| S11 | Sun 18 Oct 13:00 | pg\_basebackup -Fp lpdb03 -&gt; /backup, then pg\_verifybackup | 62 + 9 | Nothing else running. |
| S12 | Sun 18 Oct 14:30 | pg\_basebackup lpdb03 -&gt; lpdb04 | 31 |   |
| S13 | Sun 18 Oct 03:00 | Stop YardLine, loader, telematics. Wait for pgbouncer to drain. Hold jobs | 10 | Done for real in the Sunday outage for the NAS. |
| S14 | Sun 18 Oct 03:10 | Clean stop of lpdb01, check standby has the last WAL | 5 |   |
| S15 | Sun 18 Oct 04:05 | Start lpdb01, pgbouncer back to it, start YardLine, loader, telematics, gate test | 35 | YardLine takes most of this to warm up. |
| S16 | estimate | Promote, clean stop of the promoted 14 | 3 |   |
| S17 | estimate | First start of 17, extension updates, settings check | 5 |   |

**Sheet: Index builds**

| schema | table | index | size\_mb | build\_min | note |
|---|---|---|---|---|---|
| audit | privilege\_snapshot | privilege\_snapshot\_pkey | 0.1 | 0 |   |
| audit | row\_change | ix\_row\_change\_key | 5016.3 | 10.6 |   |
| audit | row\_change | ix\_row\_change\_tab | 3345.2 | 2.3 |   |
| audit | row\_change | row\_change\_pkey | 2003.3 | 1.4 |   |
| billing | accrual\_day | ix\_accrual\_day\_unbilled | 650.9 | 0.5 |   |
| billing | accrual\_day | ix\_accrual\_day\_unit | 1084.9 | 2.3 |   |
| billing | accrual\_day | ux\_accrual\_day | 751.5 | 0.5 |   |
| billing | dispute | dispute\_dispute\_no\_key | 0.4 | 0 |   |
| billing | dispute | dispute\_pkey | 0.2 | 0 |   |
| billing | invoice | invoice\_pkey | 13.4 | 0 |   |
| billing | invoice | ix\_invoice\_cust\_date | 17.6 | 0 |   |
| billing | invoice | ix\_invoice\_po\_lower | 28.8 | 0.1 |   |
| billing | invoice | ux\_invoice\_no | 28.9 | 0.1 |   |
| billing | invoice\_line | invoice\_line\_pkey | 808.4 | 0.6 |   |
| billing | invoice\_line | ix\_invoice\_line\_charge | 1049.7 | 0.7 |   |
| billing | invoice\_line | ix\_invoice\_line\_invoice | 827.7 | 0.6 |   |
| billing | invoice\_line | ix\_invoice\_line\_tsv | 3133 | 17.9 |   |
| billing | invoice\_line | ix\_invoice\_line\_unit | 1836.8 | 3.9 |   |
| billing | mv\_unit\_days | ux\_mv\_unit\_days | 0 | 0 | matview came over empty |
| edi | ack | ack\_pkey | 145.4 | 0.1 |   |
| edi | ack | ix\_ack\_ctl | 322.5 | 0.7 |   |
| edi | ack | ix\_ack\_partner\_ts | 198.6 | 0.1 |   |
| edi | interchange | interchange\_pkey | 150.8 | 0.1 |   |
| edi | interchange | ix\_interchange\_recv\_ts | 153.3 | 0.1 |   |
| edi | interchange | ix\_interchange\_sha | 433.7 | 0.3 |   |
| edi | interchange | ix\_interchange\_units | 3122.1 | 22.1 |   |
| edi | interchange | ux\_interchange\_ctl | 535.8 | 1.1 |   |
| edi | partner | partner\_pkey | 0 | 0 |   |
| edi | partner | ux\_partner\_isa | 0 | 0 |   |
| edi | raw\_segment | ix\_raw\_segment\_intchg | 10466.4 | 7.5 |   |
| edi | raw\_segment | ix\_raw\_segment\_ref | 19630.6 | 43.9 |   |
| edi | raw\_segment | ix\_raw\_segment\_tag\_day | 10679.8 | 7.3 |   |
| gate | driver | driver\_pkey | 1.9 | 0 |   |
| gate | driver | ix\_driver\_carrier | 1.8 | 0 |   |
| gate | driver | ix\_driver\_name\_trgm | 16.2 | 0.1 |   |
| gate | driver | ux\_driver\_lic | 4.3 | 0 |   |
| gate | gate\_event\_2022 | gate\_event\_2022\_customer\_id\_event\_ts\_idx | 55.9 | 0 |   |
| gate | gate\_event\_2022 | gate\_event\_2022\_driver\_id\_event\_ts\_idx | 58.8 | 0 |   |
| gate | gate\_event\_2022 | gate\_event\_2022\_pkey | 94 | 0.2 |   |
| gate | gate\_event\_2022 | gate\_event\_2022\_unit\_no\_event\_ts\_idx | 98.8 | 0.2 |   |
| gate | gate\_event\_2023 | gate\_event\_2023\_customer\_id\_event\_ts\_idx | 60.7 | 0 |   |
| gate | gate\_event\_2023 | gate\_event\_2023\_driver\_id\_event\_ts\_idx | 60.8 | 0 |   |
| gate | gate\_event\_2023 | gate\_event\_2023\_pkey | 103 | 0.2 |   |
| gate | gate\_event\_2023 | gate\_event\_2023\_unit\_no\_event\_ts\_idx | 104.6 | 0.2 |   |
| gate | gate\_event\_2024 | gate\_event\_2024\_customer\_id\_event\_ts\_idx | 62.7 | 0 |   |
| gate | gate\_event\_2024 | gate\_event\_2024\_driver\_id\_event\_ts\_idx | 62.6 | 0 |   |
| gate | gate\_event\_2024 | gate\_event\_2024\_pkey | 105.8 | 0.2 |   |
| gate | gate\_event\_2024 | gate\_event\_2024\_unit\_no\_event\_ts\_idx | 101.8 | 0.2 |   |
| gate | gate\_event\_2025 | gate\_event\_2025\_customer\_id\_event\_ts\_idx | 62.6 | 0 |   |
| gate | gate\_event\_2025 | gate\_event\_2025\_driver\_id\_event\_ts\_idx | 61.9 | 0 |   |
| gate | gate\_event\_2025 | gate\_event\_2025\_pkey | 101.7 | 0.2 |   |
| gate | gate\_event\_2025 | gate\_event\_2025\_unit\_no\_event\_ts\_idx | 103.7 | 0.2 |   |
| gate | gate\_event\_2026\_01 | gate\_event\_2026\_01\_customer\_id\_event\_ts\_idx | 5 | 0 |   |
| gate | gate\_event\_2026\_01 | gate\_event\_2026\_01\_driver\_id\_event\_ts\_idx | 4.9 | 0 |   |
| gate | gate\_event\_2026\_01 | gate\_event\_2026\_01\_pkey | 8.3 | 0 |   |
| gate | gate\_event\_2026\_01 | gate\_event\_2026\_01\_unit\_no\_event\_ts\_idx | 8 | 0 |   |
| gate | gate\_event\_2026\_02 | gate\_event\_2026\_02\_customer\_id\_event\_ts\_idx | 4.8 | 0 |   |
| gate | gate\_event\_2026\_02 | gate\_event\_2026\_02\_driver\_id\_event\_ts\_idx | 4.8 | 0 |   |
| gate | gate\_event\_2026\_02 | gate\_event\_2026\_02\_pkey | 8 | 0 |   |

… (100 more rows in the original file)
