# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## kc-db1\_PG17\_runbook.docx

[Open the file](output/kc-db1_PG17_runbook.docx) · Word document, 54 KB

Runbook for Caleb Jimenez. Window: Saturday July 18 2026, 9:00 pm, to Sunday July 19, 3:00 am.

Going to plan, you are finished about 12:45 am. If anything goes wrong you can put the old database back, and the times below leave room to do that and still be up by 3:00. You will not need to make a database decision: each step says what you should see, and where to go if you don’t.

##### The night at a glance

| **Plan**     | **Step** | **What happens**                                 | **No later than**                    |
|--------------|----------|--------------------------------------------------|--------------------------------------|
| 8:30 pm      | 1        | Checks, before anyone is affected                |                                      |
| 9:00         | 2, 3     | Alarms, ingest, portal, scheduled jobs off       |                                      |
| 9:15         | 4        | Full backup to the NAS, about 90 min             | done by **11:00 pm**, or call it off |
| 10:45        | 5        | Prove the backup reads back, about 20 min        | done by 11:25                        |
| 11:10        | 6, 7     | Stop 13, run the upgrade                         | done by 11:45                        |
| **11:20**    | **8**    | **Start 17. First one-way door**                 | **11:50 pm**, or back-out A          |
| 11:25        | 9 to 11  | Finish the upgrade, check the data               |                                      |
| 11:50        | 12       | Portal on, test it, decide                       |                                      |
| **Midnight** | **13**   | **Start ingest. Second one-way door**            | **12:30 am**, or back-out B          |
| 12:05 am     | 14       | Scheduled jobs back on                           |                                      |
| 12:30        | 15       | Alarms on, once readings have caught up          | 2:45 am                              |
| 12:45        | 16       | Everything up, tell Lisa                         | 3:00 am                              |
| 4:15         | 17       | Five-minute look before the riders start at 4:30 |                                      |

##### Which way back

| **Where you are**                                   | **Use**                                                                              | **Takes**                 | **Start it by** |
|-----------------------------------------------------|--------------------------------------------------------------------------------------|---------------------------|-----------------|
| 17 has never been started (up to the end of step 7) | **Back-out A** (page [14](#back-out-a-17-has-never-been-started))                    | 10 min, then 40 to reopen | 2:00 am         |
| 17 has been started, ingest has not (steps 8 to 12) | **Back-out B** (page [15](#back-out-b-17-has-been-started-ingest-has-not))           | 1 h 50, then 30 to reopen | **12:30 am**    |
| Ingest has been started (step 13 on)                | No way back tonight. Stay on 17 and use page [17](#trouble-after-ingest-has-started) |                           |                 |

After ingest starts, 17 holds readings that exist nowhere else, so going back would lose them. That is why the portal is tested before ingest is started.

##### Three rules

- **Never start 13 once 17 has been started.** They share the same files after the upgrade and it would wreck both. The only way back from there is back-out B.

- **If what you see doesn’t match, stop and follow the “if not” line.** Don’t improvise a fix or run the upgrade a second time.

- **If you reach a “no later than” time, take the way back**, even if it looks nearly done. Another Saturday costs very little.

**Lisa’s phone:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Ring her for a call-off, a back-out, readings that haven’t caught up, and when you are done. Vikram has no signal from Saturday, so there is nobody technical to ring; every dead end here leads to a way back instead.

#### Prep week: Monday July 13 to Friday July 17

All of this is done in working hours with everything running. Nobody will notice it. Aim to have P1 to P7 done by Wednesday, so that anything odd can be sorted out with everyone in \#database while they are still around.

**How to read the boxes.** Blue is kc-db1, green is kc-app1. Copy one command at a time. A long command wraps on the page but is a single line; where a line ends in \\ the command carries on to the next, so copy them together. Grey text is what comes back, trimmed to the part that matters; dates, sizes and counts will differ a little.

##### P1 Put the files on kc-db1

You have this document, postgresql.conf, a scripts folder and a sql folder. Copy everything except this document into a folder called upgrade17 in /tmp on kc-db1, then:

[TABLE]

##### P2 Save what is there today

[TABLE]

**If not:** that list is the only copy of the schedule once you clear it on Saturday. Don’t go on until the file has all six lines.

##### P3 Install PostGIS for 17

The stations’ map positions need PostGIS. It is on the box for 13 but not for 17, and it would have been the next thing to stop the upgrade. First a dry run:

[TABLE]

**If not:** a few extra Inst lines for libraries are fine. If any line starts Remv, or an Inst line names postgresql-13 or postgresql-common, stop and ask. Otherwise install it for real:

[TABLE]

NEEDRESTART_MODE=l stops Ubuntu offering to restart services. Don’t run apt upgrade on this box this week.

##### P4 Give 17 its settings

17 gets the new postgresql.conf and the same login rules as 13. The manual line stops 17 from starting by itself and fighting 13 for the port if the box reboots this week.

[TABLE]

2097152 is 16 GB counted in 8 kB blocks; it means 17 read the whole file without complaint. **If not:** it names the line it didn’t like. Send that to \#database.

From now on pg_lsclusters shows port 5432 for both. That is expected; only one of them ever runs on it.

##### P5 Start the empty 17 once, beside 13

This uses port 5433 and nothing connects to it. It proves 17 can start with these settings, before the night depends on it.

[TABLE]

The two that matter are the t (PostGIS can be brought up from 3.4.2) and the last 0 (no bad login rules). **If not:** stop 17 with the last command and post the output. Run pg_lsclusters after: 13 online, 17 down.

##### P6 Fix what stopped Vikram’s check

The upgrade refuses to run while a small home-made function, array_accum, exists. The database uses it in one place, a view listing each station’s channels. First see whether any of our programs use it too:

| **Type on kc-app1**                          |
|----------------------------------------------|
| sudo grep -rIl array_accum /srv /opt /etc/kc |
| **You should see**                           |
| (nothing)                                    |

**If it lists a file,** stop and show Vikram before going on. If it lists nothing:

[TABLE]

The script swaps in PostgreSQL’s own version, checks every row comes out the same, and only then removes the old one. **If not:** any ERROR means it changed nothing. If it says lock timeout, just run it again. If a program complains about array_accum later in the week, 1_undo_array_accum.sql, run the same way, puts it back; tell Vikram.

##### P7 Run the upgrade check again

Safe with 13 running; it only looks. Vikram’s check stopped at the first problem, so this is the first time the later ones run.

[TABLE]

**If not:** it says fatal and names a file with the details. Post both in \#database. Saturday does not go ahead until this says “Clusters are compatible”.

##### P8 Ready for Saturday Friday, before Vikram leaves

☐ The staff test login for the portal, out of the office safe sheet. You need it at midnight.

☐ Lisa’s phone number written on page 1, and she knows you may ring as late as 3:00 am.

☐ Riders told: **no alarm texts from 9:00 pm Saturday until about 12:30 am**, 2:45 at the latest.

☐ SSH and sudo work on both machines from where you will be sitting. tmux -V on kc-db1 prints a version.

☐ On kc-db1, df -h /backup shows at least 200G free, and tail -2 /var/log/kc/nightly_dump.log ends in a done line from last night.

☐ Vikram has seen the results of P3 to P7 and says go.

#### Saturday night

##### 1 Checks 8:30 pm, nobody affected yet

Work inside tmux on kc-db1. If your connection drops, the work carries on; log back in and type tmux attach -t upgrade. Keep a second window open to kc-app1.

[TABLE]

Then run the check from P7 once more, exactly as it is there. It must still end \*Clusters are compatible\*. Last, count how many alarm rules have old data on a normal evening, so you know later what “caught up” looks like:

[TABLE]

Write it down. stale_rules tonight: \_\_\_\_\_\_\_\_\_\_\_\_

**If any of this is wrong,** don’t start. Nothing has been touched. Ring Lisa and pick another Saturday.

##### 2 Stop alarms, portal and ingest 9:00 pm

Alarms go first. They also text riders when data goes quiet, so if ingest stopped first every rider would hear about it.

[TABLE]

kc-portal stays running so that it can show the maintenance page. Open https://portal.kannahflow.com and see that it does. The loggers hold their readings from here.

##### 3 Stop the scheduled jobs and the connection pooler 9:05 pm

The nightly dump at 10:30 and the weekly backup at 2:00 would both land in the middle of this.

[TABLE]

**If not:** a row with REFRESH is a job finishing; wait a minute and repeat the last command. Anything else is somebody connected directly. Note the usename, then disconnect it with sudo -u postgres psql -X -c "select pg_terminate_backend(PID)", using the number from the pid column.

##### 4 Take the backup 9:15 pm, about 90 minutes

This is what back-out B restores from. With everything stopped, it holds every reading up to 9:00.

[TABLE]

The percentage climbs by about 11 every ten minutes. The weekly backup takes 87 minutes doing the same job.

**If it fails, or isn’t finished by 11:00 pm:** press Ctrl-C if it is still going, and call it off. 13 is still running and untouched, so go to “Reopening on 13” on page [17](#reopening-on-13).

##### 5 Prove the backup reads back 10:45 pm, about 20 minutes

It prints nothing while it works. (20 minutes is an estimate; nobody has timed this one.)

[TABLE]

**If you don’t get both GOOD lines,** or it is past 11:25 pm: call it off, the same as step 4. Never go past here without a good backup.

##### 6 Record the data and stop 13 11:10 pm

compare.sql writes down counts and fingerprints of the data. You run it again on 17, and the two must match.

[TABLE]

**If not:** if before.txt doesn’t finish with END, run the first command again. If the state isn’t shut down, use back-out A.

##### 7 Run the upgrade 11:15 pm, a few minutes

The same command as P7 without --check. --link makes 17 reuse 13’s files where they are, which is why this takes minutes rather than hours.

[TABLE]

It also prints advice about vacuumdb, update_extensions.sql and delete_old_cluster.sh. Ignore it; the next steps cover what is needed, and **do not run delete_old_cluster.sh**.

**If it stops before Upgrade Complete, for any reason:** back-out A. Don’t run it again, even if the message looks simple to fix.

[TABLE]

##### 8 Start 17 and compare 11:20 pm

First lock 13 so it can’t be started, then let 17 start by itself from now on.

[TABLE]

**If 17 won’t start:** look at sudo tail -30 /var/log/postgresql/postgresql-17-main.log, try the systemctl start line once more, then back-out B.

**If SAME doesn’t appear,** the lines that differ are listed. Lines starting objects, constraints, grants or logins are for Vikram on Monday; carry on, and let the portal test decide. Any other line (size, station, reading and so on) is about the data itself: back-out B.

##### 9 Update the add-ons 11:25 pm

[TABLE]

PostGIS may print some NOTICE or WARNING lines; those are fine. **If you see ERROR:** copy it into a note for Vikram and carry on. 17 works with the old add-on versions, and the portal test will tell you if it matters.

##### 10 Rebuild the planner’s statistics 11:27 pm, 10 to 20 minutes

**Don’t skip this.** 17 starts out knowing nothing about how big the tables are, and without it the portal would crawl. The second command covers the reading table as a whole, which the first leaves out.

[TABLE]

It says “vacuuming” but is only measuring. **If it is still going at 12:10 am,** leave it running, open a second tmux window (Ctrl-B, then C) and start on step 11.

##### 11 Try the busiest job and look for errors 11:45 pm

[TABLE]

**If the refresh gives an error:** back-out B. An ERROR line you already met in step 9 doesn’t count.

##### 12 Turn the portal on and test it 11:50 pm

[TABLE]

[TABLE]

In a browser, at https://portal.kannahflow.com:

☐ Log in with the staff test login.

☐ The station list loads, with the channels listed against each station.

☐ Open two stations belonging to different companies. The graphs draw, and stop at about 9:00 pm.

☐ A flow (acre-feet) report for one company comes up.

**If a page errors:** on kc-app1 run sudo journalctl -u kc-portal -n 40 --no-pager. If it mentions password or pg_hba.conf, repeat the first command in P4 on kc-db1, then sudo systemctl reload postgresql@17-main, and try again. Anything else that is still broken at 12:30 am: back-out B.

[TABLE]

##### 13 Start ingest Midnight

[TABLE]

The loggers now send what they have been holding. Don’t start alarms yet.

##### 14 Put the scheduled jobs back 12:05 am

The three scripts are replaced with the ones for 17, then the schedule you saved in P2 goes back.

[TABLE]

The weekly backup then runs by itself at 2:00 and is the first backup of 17. **If it is already past 2:00 am,** start it by hand and leave it going in tmux: sudo -u postgres /srv/db/bin/kc_weekly_base.sh

##### 15 Alarms, once readings have caught up about 12:30 am

If alarms start too early they will see three-hour-old data and text every rider. Run this every five minutes:

[TABLE]

Go when stale_rules is back to roughly the number you wrote down in step 1 (within ten or so) and newest_reading is within the last few minutes:

[TABLE]

**If it is still well above that at 2:30 am:** ring Lisa. stale_rules is about how many texts will go out. Start alarms at 2:45 regardless; a batch of needless texts is better than riders with no alarms at 4:30.

##### 16 Finish 12:45 am

Reload the portal and see that the graphs now run up to the present. Tell Lisa it is done. Leave tmux with Ctrl-B, then D.

#### Sunday morning

##### 17 Five minutes before the riders 4:15 am

[TABLE]

[TABLE]

Log in to the portal once more and open a station.

**If there is no “done” line for the backup:** give it until 5:00 if it started late, otherwise run sudo -u postgres /srv/db/bin/kc_weekly_base.sh by hand. It matters: until it finishes there is no backup of 17. **If the error count isn’t 0:** run it again without the c to read them, and save them for Vikram. If portal, readings and alarms all work, it can wait.

The 6:15 numbers email goes to Vikram as usual. Leave 13’s files, the upgrade17 folder and the pre17 backup where they are.

#### Back-out A: 17 has never been started

Ten minutes, loses nothing. Can be started as late as 2:00 am.

##### A1 Check that 17 really is down

[TABLE]

If 17 says online, this is the wrong page: use back-out B. If 13 says online, it was never stopped: go straight to “Reopening on 13”.

##### A2 Give 13 its control file back

The upgrade renames one file so that 13 can’t be started by accident.

| **Type on kc-db1**                                             |
|----------------------------------------------------------------|
| sudo ls /var/lib/postgresql/13/main/global/ \| grep pg_control |
| **You should see**                                             |
| pg_control.old or pg_control                                   |

If it says pg_control.old, rename it. If it says pg_control, skip this command.

| **Type on kc-db1**                                                                                      |
|---------------------------------------------------------------------------------------------------------|
| sudo mv /var/lib/postgresql/13/main/global/pg_control.old /var/lib/postgresql/13/main/global/pg_control |

##### A3 Lock 17, start 13

[TABLE]

Now go to “Reopening on 13”. Don’t delete anything, and don’t start 17 or run the upgrade again.

**If 13 won’t start:** look at sudo tail -30 /var/log/postgresql/postgresql-13-main.log and try once more. If it still won’t and it is before 12:30 am, use back-out B from B2.

#### Back-out B: 17 has been started, ingest has not

Puts Saturday’s 9:15 pm backup back. About 1 h 50, then 30 minutes to reopen. **Start by 12:30 am.** Nothing is lost, because nothing new has been let in since the backup. Ring Lisa before you begin.

##### B1 Shut the door and stop 17

[TABLE]

[TABLE]

##### B2 Make room 5 minutes

[TABLE]

| **Type on kc-db1**                                 |
|----------------------------------------------------|
| ls -lh /backup/base/pre17_20260718                 |
| **You should see**                                 |
| -rw------- 1 postgres postgres 79G ... base.tar.gz |

[TABLE]

##### B3 Unpack the backup allow 1 h 40

It prints nothing until the end. In a second tmux window (Ctrl-B, then C) sudo du -sh /var/lib/postgresql/13/main shows it growing towards 224G.

[TABLE]

The last real restore took 1 h 31, in February, onto the old box’s spare drives. These disks should be quicker, but don’t count on it. **If it is 2:20 am and it is still unpacking,** ring Lisa: riders will need to know they may have no portal or alarms at 4:30. Keep going.

##### B4 Start 13 and check it

[TABLE]

**If it isn’t SAME:** reopen anyway and keep restored.txt for Vikram. Then go to “Reopening on 13”.

#### Reopening on 13

For back-out A, back-out B and calling it off. Allow 30 to 40 minutes. The old scripts are still in place, so only the schedule has to go back.

[TABLE]

[TABLE]

Log in to the portal and open a station. Then do **step 15** for the alarms: wait for stale_rules to come back to your number, but start them by 2:50 am whatever it says. Tell Lisa you are up, on 13, and that the upgrade needs another date. If it is past 2:00 am, also run sudo -u postgres /srv/db/bin/kc_weekly_base.sh in tmux.

#### Trouble after ingest has started

You are staying on 17. Nearly everything at this point is a service that needs a restart, not the database.

| **What you see**                                                         | **What to do**                                                                                                                                          |
|--------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| Connection to kc-db1 dropped                                             | Log back in and tmux attach -t upgrade. Nothing was interrupted.                                                                                        |
| kc-ingest, kc-alarms or kc-portal isn’t active, or shows database errors | sudo systemctl restart pgbouncer on kc-db1, then sudo systemctl restart that service on kc-app1. Read it with sudo journalctl -u NAME -n 40 --no-pager. |
| password or pg_hba.conf in an error                                      | First command in P4 again, then sudo systemctl reload postgresql@17-main.                                                                               |
| Portal works but is very slow                                            | Run step 10 again. It is safe at any time.                                                                                                              |

… (the rest is in the original file)

## postgresql.conf

[Open the file](output/postgresql.conf) · CONF file, 4 KB

```
# /etc/postgresql/17/main/postgresql.conf     kc-db1
# PostgreSQL 17 on the PowerEdge T350: 6 cores / 12 threads, 64 GB (62 usable), 2 SATA SSDs in RAID 1
# Replaces the 13 file, which was still sized for the old 4 core / 16 GB / spinning disk box.
# Anything not listed is default. "was" = the value in the 13 file.
#
# Gone, because 17 will not start with them in the file:
#   vacuum_cleanup_index_scale_factor   removed in 14; vacuum now decides this for itself
#   stats_temp_directory                removed in 15; statistics live in shared memory

# --- files
data_directory = '/var/lib/postgresql/17/main'
hba_file = '/etc/postgresql/17/main/pg_hba.conf'
ident_file = '/etc/postgresql/17/main/pg_ident.conf'
external_pid_file = '/var/run/postgresql/17-main.pid'

# --- connections
listen_addresses = 'localhost,10.20.4.11'
port = 5432				# same port as 13 had; pgbouncer points here
max_connections = 200			# unchanged. pgbouncer holds each login to 25, so about 100 in practice
unix_socket_directories = '/var/run/postgresql'
password_encryption = md5		# unchanged on purpose: logins, pg_hba and pgbouncer are all md5.
					# 17 defaults to scram; move all three together, another day
ssl = on
ssl_cert_file = '/etc/ssl/certs/ssl-cert-snakeoil.pem'
ssl_key_file = '/etc/ssl/private/ssl-cert-snakeoil.key'

# --- memory
shared_buffers = 16GB			# was 4GB. 25% of 64
effective_cache_size = 44GB		# was 11GB. planner hint only, allocates nothing
work_mem = 64MB				# was 8MB. per sort or hash, not per connection. The flow reports spill
					# 22 MB a run today. Keep under 100MB while 100 connections are possible
maintenance_work_mem = 2GB		# was 256MB. index builds, manual vacuum
autovacuum_work_mem = 512MB		# was maintenance_work_mem. 3 workers, so 1.5GB at most
dynamic_shared_memory_type = posix

# --- disk / planner
random_page_cost = 1.1			# was 4.0, a spinning disk figure
effective_io_concurrency = 200		# was 2
max_worker_processes = 12		# was 8. one per thread
max_parallel_workers = 6		# was 8 (default). reports never hold more than the 6 real cores
max_parallel_workers_per_gather = 2	# was 0, set when the box had 4 cores

# --- wal / checkpoints
wal_level = replica
checkpoint_timeout = 15min		# was 5min (default)
max_wal_size = 16GB			# was 1GB. the monthly raw_payload prune forced a checkpoint every 25 s
min_wal_size = 2GB			# was 80MB
checkpoint_completion_target = 0.9	# was 0.5
max_wal_senders = 4
archive_mode = off

# --- background writer
# since March the sessions themselves have had to write out 31% of all dirty pages
bgwriter_delay = 100ms			# was 200ms (default)
bgwriter_lru_maxpages = 400		# was 100 (default), and it hit that limit 61,000 times

# --- vacuum
autovacuum = on
autovacuum_max_workers = 3
autovacuum_vacuum_cost_delay = 2ms	# was 20ms. 2ms has been the default since 12
autovacuum_analyze_scale_factor = 0.02	# was 0.1 (default). at 0.1 the current year of reading goes
					# 2 to 3 weeks between analyzes; at 0.02, about 4 days
autovacuum_vacuum_insert_scale_factor = 0.05	# was 0.2 (default). same reason

# --- logging
log_line_prefix = '%m [%p] %q%u@%d '
log_timezone = 'America/Denver'
log_min_duration_statement = 5000
log_checkpoints = on
log_lock_waits = on
log_autovacuum_min_duration = 60000

# --- stats
cluster_name = '17/main'
shared_preload_libraries = 'pg_stat_statements'
pg_stat_statements.max = 5000
pg_stat_statements.track = all
track_io_timing = on

# --- locale
datestyle = 'iso, mdy'
timezone = 'America/Denver'
lc_messages = 'en_US.UTF-8'
lc_monetary = 'en_US.UTF-8'
lc_numeric = 'en_US.UTF-8'
lc_time = 'en_US.UTF-8'
default_text_search_config = 'pg_catalog.english'

include_dir = 'conf.d'
```

## scripts/kc\_dbstat.sh

[Open the file](output/scripts/kc_dbstat.sh) · shell script, 2 KB

```
#!/bin/bash
# kc_dbstat.sh - morning numbers, mailed to Vikram
# cron: postgres @ kc-db1, 06:15 daily
# 2026-07 PostgreSQL 17: psql and log path; checkpoint counters moved to pg_stat_checkpointer
set -uo pipefail

PSQL="/usr/lib/postgresql/17/bin/psql -X -p 5432 -d flowdata"
PGLOG=/var/log/postgresql/postgresql-17-main.log
TO=vikram@kannahflow.com
TMP=$(mktemp)

{
echo "kc-db1 $(date '+%a %F %H:%M')"
echo
$PSQL <<'SQL'
\pset footer off
\echo == size
SELECT pg_size_pretty(pg_database_size('flowdata')) AS flowdata;

\echo == readings last 24h (should be about 1,000,000)
SELECT count(*) AS readings_24h FROM reading WHERE ts > now() - interval '24 hours' AND ts <= now();

\echo == checkpoints and background writer
SELECT c.num_timed AS checkpoints_timed, c.num_requested AS checkpoints_req,
       round(100.0 * c.num_requested / nullif(c.num_timed + c.num_requested, 0), 1) AS pct_req,
       c.buffers_written AS buffers_checkpoint, b.buffers_clean, b.maxwritten_clean,
       c.stats_reset::date AS since
  FROM pg_stat_checkpointer c CROSS JOIN pg_stat_bgwriter b;

\echo == cache hit
SELECT round(100.0 * blks_hit / nullif(blks_hit + blks_read, 0), 1) AS hit_pct,
       temp_files, pg_size_pretty(temp_bytes) AS temp_bytes
  FROM pg_stat_database WHERE datname = 'flowdata';

\echo == top 5 by total time
SELECT calls, round(total_exec_time/1000) AS total_s, round(mean_exec_time) AS mean_ms,
       left(regexp_replace(query, '\s+', ' ', 'g'), 70) AS query
  FROM pg_stat_statements ORDER BY total_exec_time DESC LIMIT 5;
SQL
echo
echo "== errors in the log"
grep -cE 'ERROR|FATAL' "$PGLOG"
echo
df -h /var/lib/postgresql /backup
} > "$TMP" 2>&1

mail -s "kc-db1 $(date +%F)" "$TO" < "$TMP"
rm -f "$TMP"
```

## scripts/kc\_nightly\_dump.sh

[Open the file](output/scripts/kc_nightly_dump.sh) · shell script, 1 KB

```
#!/bin/bash
# kc_nightly_dump.sh - logical dump of flowdata to the NAS
# cron: postgres @ kc-db1, 22:30 every night
# RM 2019-04 / VM 2023-11 moved to new NAS path
# 2026-07 PostgreSQL 17: client programs from 17 (the 13 pg_dump refuses to dump a 17 server)
set -euo pipefail

PGBIN=/usr/lib/postgresql/17/bin
OUT=/backup/nightly
LOG=/var/log/kc/nightly_dump.log
D=$(date +%Y%m%d)
KEEP=14

mountpoint -q /backup || { echo "$(date '+%F %T') NAS not mounted, no dump" >> "$LOG"; exit 1; }

echo "$(date '+%F %T') start flowdata $D" >> "$LOG"

$PGBIN/pg_dumpall -p 5432 --globals-only > "$OUT/globals_$D.sql"
$PGBIN/pg_dump -p 5432 -Fc -Z 5 -f "$OUT/flowdata_$D.dump.part" flowdata
mv "$OUT/flowdata_$D.dump.part" "$OUT/flowdata_$D.dump"

# make sure it at least lists
$PGBIN/pg_restore -l "$OUT/flowdata_$D.dump" > /dev/null

find "$OUT" -name 'flowdata_*.dump' -mtime +$KEEP -delete
find "$OUT" -name 'globals_*.sql'   -mtime +$KEEP -delete

echo "$(date '+%F %T') done  flowdata $D $(du -h "$OUT/flowdata_$D.dump" | cut -f1)" >> "$LOG"
```

## scripts/kc\_weekly\_base.sh

[Open the file](output/scripts/kc_weekly_base.sh) · shell script, 1 KB

```
#!/bin/bash
# kc_weekly_base.sh - physical base backup to the NAS, plus the config dir
# cron: postgres @ kc-db1, Sunday 02:00
# 2026-07 PostgreSQL 17: programs and config dir from 17. Bases up to base_20260712 are 13 and need the
#         13 programs to restore. The pre-upgrade copy is named pre17_* so "keep the last 4" never touches it.
set -euo pipefail

PGBIN=/usr/lib/postgresql/17/bin
CONF=/etc/postgresql/17/main
OUT=/backup/base
LOG=/var/log/kc/weekly_base.log
D=$(date +%Y%m%d)

mountpoint -q /backup || { echo "$(date '+%F %T') NAS not mounted, no base backup" >> "$LOG"; exit 1; }

echo "$(date '+%F %T') start base_$D" >> "$LOG"

$PGBIN/pg_basebackup -p 5432 -D "$OUT/base_$D" -Ft -z -Xs -c fast -l "base_$D"
tar -C "$(dirname "$CONF")" -czf "$OUT/base_$D/etc_postgresql_17_main.tar.gz" main

# keep the last 4
ls -1d "$OUT"/base_2* | sort | head -n -4 | xargs -r rm -rf

echo "$(date '+%F %T') done  base_$D $(du -sh "$OUT/base_$D" | cut -f1)" >> "$LOG"
```

## sql/0\_check\_17.sql

[Open the file](output/sql/0_check_17.sql) · SQL code, 1 KB

```
-- 0_check_17.sql              run on the empty 17 during its test start (port 5433). Reads only.
\pset footer off
SHOW server_version;
SHOW shared_buffers;
SELECT default_version AS postgis_17,
       EXISTS (SELECT 1 FROM pg_extension_update_paths('postgis') p
                WHERE p.source = '3.4.2' AND p.target = a.default_version AND p.path IS NOT NULL) AS can_update_from_3_4_2
  FROM pg_available_extensions a WHERE name = 'postgis';
SELECT count(*) AS login_rules, count(error) AS bad_login_rules FROM pg_hba_file_rules;
```

## sql/1\_prep\_array\_accum.sql

[Open the file](output/sql/1_prep_array_accum.sql) · SQL code, 1 KB

```
-- 1_prep_array_accum.sql      run on PostgreSQL 13, in the week before the upgrade
-- pg_upgrade refuses to run while public.array_accum(anyelement) exists.
-- Only one thing in the database uses it, the view v_station_channels. This points the view at the
-- built-in array_agg (same result), checks the result row by row, then drops the aggregate.
-- All or nothing: if any line fails, nothing is changed. Owner and grants on the view are kept.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL lock_timeout = '5s';

CREATE TEMP TABLE before_change ON COMMIT DROP AS SELECT * FROM public.v_station_channels;

CREATE OR REPLACE VIEW public.v_station_channels AS
 SELECT s.station_id,
    s.station_code,
    s.name,
    s.client_id,
    count(*) AS n_channels,
    array_to_string(array_agg(c.param_code ORDER BY c.param_code), ', '::text) AS channels
   FROM (public.station s
     JOIN public.channel c USING (station_id))
  WHERE (c.active AND (s.retired_on IS NULL))
  GROUP BY s.station_id, s.station_code, s.name, s.client_id;

DO $$
DECLARE n bigint;
BEGIN
  SELECT count(*) INTO n FROM (
    (TABLE before_change EXCEPT ALL TABLE public.v_station_channels)
    UNION ALL
    (TABLE public.v_station_channels EXCEPT ALL TABLE before_change)) d;
  IF n <> 0 THEN
    RAISE EXCEPTION 'view gives % different rows, nothing changed', n;
  END IF;
END $$;

DROP AGGREGATE public.array_accum(anyelement);
COMMIT;
\echo DONE: view changed, array_accum dropped
```

## sql/1\_undo\_array\_accum.sql

[Open the file](output/sql/1_undo_array_accum.sql) · SQL code, 1 KB

```
-- 1_undo_array_accum.sql      PostgreSQL 13 only. Puts array_accum back as it was.
-- Only needed if something outside the database turns out to call array_accum before the upgrade.
-- pg_upgrade will refuse to run again until 1_prep_array_accum.sql has been re-run.
\set ON_ERROR_STOP on
CREATE AGGREGATE public.array_accum(anyelement) (
    SFUNC = array_append,
    STYPE = anyarray,
    INITCOND = '{}'
);
ALTER AGGREGATE public.array_accum(anyelement) OWNER TO kcadmin;
\echo DONE: array_accum is back
```

## sql/2\_after\_upgrade.sql

[Open the file](output/sql/2_after_upgrade.sql) · SQL code, 1 KB

```
-- 2_after_upgrade.sql         run on PostgreSQL 17, once, straight after its first start
\set ON_ERROR_STOP on
-- pg_upgrade carries extensions over at their old version; bring them up to what 17 ships
ALTER EXTENSION postgis UPDATE;
ALTER EXTENSION pg_trgm UPDATE;
ALTER EXTENSION pg_stat_statements UPDATE;

-- array_accum again, in the form 14 and later need, in case anything outside the database calls it
CREATE AGGREGATE public.array_accum(anycompatible) (
    SFUNC = array_append,
    STYPE = anycompatiblearray,
    INITCOND = '{}'
);
ALTER AGGREGATE public.array_accum(anycompatible) OWNER TO kcadmin;

SELECT extname, extversion FROM pg_extension ORDER BY 1;
\echo DONE: extensions updated, array_accum back
```

## sql/compare.sql

[Open the file](output/sql/compare.sql) · SQL code, 3 KB

```
-- compare.sql                 run on 13 just before the upgrade and on 17 just after; the two must match
-- Reads only. Takes a minute or two, nearly all of it on the last line.
\set ON_ERROR_STOP on
\pset format unaligned
\pset tuples_only on
SET extra_float_digits = 1;
SET timezone = 'America/Denver';
SET datestyle = 'ISO, MDY';

-- size in bytes of every table (pg_upgrade --link reuses the same files, so identical to the byte)
SELECT 'size ' || c.relname || ' ' || pg_relation_size(c.oid)
  FROM pg_class c WHERE c.relnamespace = 'public'::regnamespace AND c.relkind IN ('r','m')
   AND NOT EXISTS (SELECT 1 FROM pg_depend d WHERE d.classid = 'pg_class'::regclass AND d.objid = c.oid AND d.deptype = 'e')
 ORDER BY c.relname;

-- how many of each kind of thing (extension objects and array_accum left out)
SELECT 'objects ' || c.relkind::text || ' ' || count(*)
  FROM pg_class c WHERE c.relnamespace = 'public'::regnamespace
   AND NOT EXISTS (SELECT 1 FROM pg_depend d WHERE d.classid = 'pg_class'::regclass AND d.objid = c.oid AND d.deptype = 'e')
 GROUP BY c.relkind ORDER BY c.relkind;
SELECT 'constraints ' || contype::text || ' ' || count(*)
  FROM pg_constraint WHERE connamespace = 'public'::regnamespace AND contype IN ('p','u','f') GROUP BY contype ORDER BY contype;

-- logins with their passwords, and who may do what
SELECT 'logins ' || count(*) || ' ' || md5(string_agg(rolname || ':' || coalesce(rolpassword,''), ',' ORDER BY rolname COLLATE "C"))
  FROM pg_authid WHERE rolcanlogin;
SELECT 'grants ' || count(*) || ' ' || md5(string_agg(g, ',' ORDER BY g COLLATE "C")) FROM (
  SELECT c.relname || ' ' || a.grantee::regrole || ' ' || a.privilege_type AS g
    FROM pg_class c CROSS JOIN LATERAL aclexplode(c.relacl) a
   WHERE c.relnamespace = 'public'::regnamespace AND a.grantee <> 0 AND a.grantee <> c.relowner
     AND a.privilege_type <> 'MAINTAIN') x;

-- contents of the small tables
SELECT 'client '             || count(*) || ' ' || md5(string_agg(t::text, '|' ORDER BY client_id))  FROM client t;
SELECT 'station '            || count(*) || ' ' || md5(string_agg(t::text, '|' ORDER BY station_id)) FROM station t;
SELECT 'channel '            || count(*) || ' ' || md5(string_agg(t::text, '|' ORDER BY channel_id)) FROM channel t;
SELECT 'rating '             || count(*) || ' ' || md5(string_agg(t::text, '|' ORDER BY rating_id))  FROM rating t;
SELECT 'alarm_rule '         || count(*) || ' ' || md5(string_agg(t::text, '|' ORDER BY rule_id))    FROM alarm_rule t;
SELECT 'portal_user_client ' || count(*) || ' ' || md5(string_agg(t::text, '|' ORDER BY user_id, client_id)) FROM portal_user_client t;
SELECT 'auth_user '          || count(*) || ' ' || md5(string_agg(t::text, '|' ORDER BY id))         FROM auth_user t;
SELECT 'v_station_channels ' || count(*) || ' ' || md5(string_agg(t::text, '|' ORDER BY station_id)) FROM v_station_channels t;
SELECT 'alarm_event '        || count(*) || ' last ' || max(event_id)  FROM alarm_event;
SELECT 'raw_payload last '   || max(payload_id) || ' ' || max(received_at) FROM raw_payload;

-- a full read of this year's readings
SELECT 'reading 2026 ' || count(*) || ' last ' || max(ts) FROM reading_y2026;
\qecho END
```

## sql/stale.sql

[Open the file](output/sql/stale.sql) · SQL code, 1 KB

```
-- stale.sql                   how many active alarm rules have data old enough to text a rider right now
-- Reads only. Run before anything is stopped, and again before kc-alarms is started.
\pset footer off
SELECT count(*) FILTER (WHERE x.ts IS NULL OR x.ts < now() - make_interval(mins => r.stale_minutes)) AS stale_rules,
       count(*) AS active_rules,
       to_char(max(x.ts), 'HH24:MI') AS newest_reading
  FROM public.alarm_rule r
  LEFT JOIN LATERAL (SELECT ts FROM public.reading WHERE channel_id = r.channel_id ORDER BY ts DESC LIMIT 1) x ON true
 WHERE r.active;
```
