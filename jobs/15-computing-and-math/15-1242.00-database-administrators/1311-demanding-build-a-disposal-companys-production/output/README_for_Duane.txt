BISTPG01 / swdprod: build, schedule, monitor, restore
=====================================================
Tested start to finish on PostgreSQL 16 set up like yours (SQL_ASCII cluster, stock
postgresql.conf with conf.d), including a restore. Nothing needs editing.

1. BUILD  (about a minute; all as OS user postgres on BISTPG01)
---------------------------------------------------------------
Copy this whole folder to /opt/swddb on BISTPG01 and on BISTADM01, readable by the users that
run cron. If it came by email or through Windows, the scripts have lost their "may run" mark, so
on both machines:   chmod +x /opt/swddb/*/*.sh      Then, on BISTPG01 as root:

   cp /opt/swddb/build/00_swdprod.conf /pgdata/16/data/conf.d/
   chown postgres:postgres /pgdata/16/data/conf.d/00_swdprod.conf
   systemctl restart postgresql-16

and as postgres:

   cd /opt/swddb
   psql -d postgres -f build/01_create_database.sql
   psql -d swdprod  -f build/02_tables.sql
   psql -d swdprod  -f build/03_sites_and_tags.sql       Robert's tag list, inside the file
   psql -d swdprod  -f build/04_partitions.sql
   psql -d swdprod  -f build/05_housekeeping.sql
   psql -d swdprod  -f monitoring/06_monitoring.sql
   psql -d swdprod  -f build/07_check_build.sql          every line should say PASS

Each script stops at its first error. 02 to 06 undo themselves if they fail, so fix and rerun that
one. To start over:  dropdb swdprod  and begin again at 01.

2. STRAIGHT AFTER THE BUILD, BEFORE SEPTEMBER 1
-----------------------------------------------
a) TAKE A FULL BACKUP. Your job runs Saturdays and September 1 is a Tuesday. Until a full backup
   exists, the files going to the NAS cannot be restored. The morning email nags until there is one.
b) Network access. Stock pg_hba.conf only lets this server in. You will need lines like
      host  swdprod  ticket_app,dispatch_app   10.20.4.0/24    scram-sha-256
      host  swdprod  rpt_office                10.20.4.0/24    scram-sha-256
      host  swdprod  gateway_ingest            10.60.0.0/16    scram-sha-256
      host  swdprod  monitor                   <BISTADM01>/32  scram-sha-256
   Addresses are read off the pilot's session list; please check them. Then: SELECT pg_reload_conf();
c) ONE GATEWAY TEST, with Robert, by August 7, using one that is not live yet. Version 16 stores passwords as
   SCRAM; the pilot (13) used MD5. The SiteLink firmware is old enough that it may only know MD5.
   If it cannot log in: SET password_encryption='md5'; reset gateway_ingest's password in that
   same session; and use md5 in that one pg_hba line.
d) Who can read and write what is yours to set. The least each login needs:
      GRANT SELECT (tag_id, reading_ts), INSERT ON telemetry_reading TO gateway_ingest;
      GRANT USAGE ON SEQUENCE telemetry_reading_reading_id_seq TO gateway_ingest;
      GRANT SELECT ON run_ticket, well_site, customer, driver TO dispatch_app;
      GRANT SELECT, INSERT, UPDATE, DELETE ON dispatch_queue TO dispatch_app;
      GRANT USAGE ON SEQUENCE dispatch_queue_queue_id_seq TO dispatch_app;
      GRANT SELECT ON ALL TABLES IN SCHEMA public TO ticket_app, rpt_office;
      GRANT INSERT, UPDATE ON customer, hauler, driver, run_ticket, invoice, invoice_line,
            alarm_event, ticket_photo TO ticket_app;
      GRANT USAGE ON ALL SEQUENCES IN SCHEMA public TO ticket_app;
   The gateway does need that SELECT: its ON CONFLICT will not run without it.
   Grants on telemetry_reading and ticket_photo cover every month. The monitor login is done.
e) The Excel PC (10.20.4.31). In its PostgreSQL ODBC data source, Datasource options, untick
   "Use Declare/Fetch". In DBeaver on 10.20.4.44, set the connection to Auto-commit.
f) Cron: scheduled/crontab_BISTPG01.txt and monitoring/crontab_BISTADM01.txt. monitor's .pgpass
   on BISTADM01 must match host BISTPG01, database swdprod. Try  monitoring/morning_email.sh now
g) WAL and backups on the NAS are yours to clear out. Keep at least the last two good full backups
   and every WAL file since the older of them. By 2029 one full backup is about 780 GB, so
   three of them, photos and WAL come to a little over 3 TB of your 6.
h) Time the Saturday backup now and then. It has from 22:00 until the NAS reboots at 2:00, which
   by 2029 means about 55 MB/s.

3. WHAT RUNS BY ITSELF
----------------------
BISTPG01   nightly.sh 3:30 Central: photos to NAS, old readings cleared, photo trim above 85% disk,
           contract count, monthly index repack, Sunday tidy. Log: /var/lib/pgsql/swddb_nightly.log
           disk_sample.sh every 5 min
BISTADM01  monitor.sh every 5 min (texts), ticket_copy.sh every 5 min, morning_email.sh 6:00 Central
june_2026_replay.csv is what these rules would have sent on the pilot's June readings.
All alarm levels are in one table:   SELECT * FROM dba.alarm_rule;
To change one:   UPDATE dba.alarm_rule SET level = 70 WHERE rule = 'copies_stopped';
Contract position any time:   SELECT * FROM dba.contract_month ORDER BY month DESC, pct_held;
Find an archived photo:   SELECT file_path FROM dba.photo_archive WHERE ticket_no = 'BWD-26-012345';

4. PLEASE LEAVE BEHIND ON THE PILOT
-----------------------------------
The Monday restart, the Wednesday REINDEX and the May autovacuum settings. Your log shows vacuum
running every 15 seconds and finding 1.1 million rows "dead but not yet removable, oldest xmin
658888529". That number belongs to one session: pid 2391, rpt_office, psqlODBC, 10.20.4.31, a
cursor opened Monday 7:41 and never closed. Vacuum may not remove anything newer than the oldest
open snapshot, however often it runs. June 16-21, with no such session, the dead rows stayed under
1,000 all week on the same settings. (The DBeaver session is open too, but holds no snapshot.)
On BISTPG01 the server closes such a session after 10 minutes. To see one by hand:
   SELECT pid, usename, client_addr, state, xact_start FROM pg_stat_activity
   WHERE backend_xmin IS NOT NULL ORDER BY xact_start;
Three of the pilot's settings no longer exist in 16 and would stop it starting: stats_temp_directory,
vacuum_cleanup_index_scale_factor, vacuum_defer_cleanup_age.

5. IF THE NAS STOPS TAKING FILES
--------------------------------
Nothing stops. WAL collects on /pgwal at about 4.5 GB a day with all 56 sites, so 32 GB lasts
about six days: longer than a Friday-to-Tuesday weekend, if it was not already behind. You get a text at 60
minutes and another at 22 GB. Fix the NAS or push_wal.sh and it catches up alone. Never delete
anything in /pgwal, and never point archive_command at something that says yes without copying.

6. RESTORE  (please rehearse once in August, on any machine with the space)
---------------------------------------------------------------------------
   1. Unpack the latest full backup into an empty data directory (conf.d comes with it).
   2. Add to postgresql.conf:   restore_command = 'cp /mnt/nas/<your WAL folder>/%f %p'
      and turn archiving off for the rehearsal: archive_mode = off
   3. touch recovery.signal in the data directory, start PostgreSQL, wait for
      "database system is ready to accept connections".
   4. For tickets newer than the last WAL file, copy ticket_copies/tickets_latest.csv from BISTADM01
      and, from the folder it is in:  psql -d swdprod -f /opt/swddb/monitoring/ticket_restore.sql
Bringing back about 780 GB takes 2 to 3 hours at full gigabit speed, plus replay of up to a week of WAL.

7. TAGS  (Robert sends the line, anyone with the postgres login runs it)
------------------------------------------------------------------------
   SELECT dba.add_tag(1823, 'FR01', 'PMP_AMPS', 'Pump motor current (new sensor)', 'A', 5);
   SELECT dba.retire_tag(1034, '2026-10-15');            last day it was used
   SELECT dba.site_goes_live('HE56', '2026-12-01');      first full day, one of the ten planned sites
add_tag decides 90 days or 36 months from the point code; anything it does not recognise is kept 36.
