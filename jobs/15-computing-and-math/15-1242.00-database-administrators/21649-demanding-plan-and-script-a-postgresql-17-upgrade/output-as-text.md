# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## index\_worklist.csv

[Open the file](output/index_worklist.csv) · CSV table, 31 KB

| schema | table | index | size\_mb | action | when | est\_minutes | method | scans\_lpdb01 | scans\_lpdb02 | reason |
|---|---|---|---|---|---|---|---|---|---|---|
| audit | privilege\_snapshot | privilege\_snapshot\_pkey | 0.1 | leave | n/a | 0 | none | 68166 | 8 | Keys are numbers, dates or timestamps only. |
| audit | row\_change | ix\_row\_change\_key | 5051.7 | rebuild | after | 16.0 | drop in window, create concurrently | 0 | 0 | The order of the text in row\_key can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. Used once, for the February insurer audit. Dropped in the window so that it cannot give a wrong answer. Plain build 10.7 min, x1.5 for CONCURRENTLY. |
| audit | row\_change | ix\_row\_change\_tab | 3368.8 | leave | n/a | 0 | none | 96 | 0 | Key is of type name, which is always in C order. |
| audit | row\_change | row\_change\_pkey | 2017.4 | leave | n/a | 0 | none | 12053 | 4522 | Keys are numbers, dates or timestamps only. |
| billing | accrual\_day | ix\_accrual\_day\_unbilled | 655.5 | leave | n/a | 0 | none | 333262 | 576 | Keys are numbers, dates or timestamps only. Built CONCURRENTLY after 14.4, so sound. |
| billing | accrual\_day | ix\_accrual\_day\_unit | 1092.6 | rebuild | in the window | 2.3 | reindex | 6402118 | 96377 | The order of the text in unit\_no can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. |
| billing | accrual\_day | ux\_accrual\_day | 756.8 | leave | n/a | 0 | none | 272714 | 34 | Keys are numbers, dates or timestamps only. |
| billing | dispute | dispute\_dispute\_no\_key | 0.4 | rebuild | in the window | 0.1 | reindex | 11802 | 0 | The order of the text in dispute\_no can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. Enforces uniqueness, so it has to be right before anyone writes. |
| billing | dispute | dispute\_pkey | 0.2 | leave | n/a | 0 | none | 1149965 | 202 | Keys are numbers, dates or timestamps only. |
| billing | invoice | invoice\_pkey | 13.5 | leave | n/a | 0 | none | 1714879 | 442 | Keys are numbers, dates or timestamps only. |
| billing | invoice | ix\_invoice\_cust\_date | 17.8 | leave | n/a | 0 | none | 2738691 | 57 | Keys are numbers, dates or timestamps only. |
| billing | invoice | ix\_invoice\_po\_lower | 29.0 | rebuild | in the window | 0.1 | reindex | 88 | 0 | The order of the text expression can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. |
| billing | invoice | ux\_invoice\_no | 29.1 | rebuild | in the window | 0.1 | reindex | 64110 | 2204 | The order of the text in invoice\_no can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. Enforces uniqueness, so it has to be right before anyone writes. |
| billing | invoice\_line | invoice\_line\_pkey | 814.1 | rebuild | before | 4 | reindex-concurrently on lpdb01 | 204118 | 0 | Not text. Rebuilt CONCURRENTLY on 14 May 2022 under 14.2, before the fix in 14.4; such an index can be missing rows. Never rebuilt since. Minutes are for lpdb01 and are an estimate. |
| billing | invoice\_line | ix\_invoice\_line\_charge | 1057.1 | rebuild | before | 4 | reindex-concurrently on lpdb01 | 22104 | 61377 | Not text. Rebuilt CONCURRENTLY on 14 May 2022 under 14.2, before the fix in 14.4; such an index can be missing rows. Never rebuilt since. Minutes are for lpdb01 and are an estimate. |
| billing | invoice\_line | ix\_invoice\_line\_invoice | 833.5 | leave | n/a | 0 | none | 11032 | 3 | Keys are numbers, dates or timestamps only. |
| billing | invoice\_line | ix\_invoice\_line\_tsv | 3155.1 | leave | n/a | 0 | none | 7318 | 0 | Full-text GIN: words are compared byte by byte, not by the server locale. |
| billing | invoice\_line | ix\_invoice\_line\_unit | 1849.8 | rebuild | in the window | 3.9 | reindex | 611 | 131902 | The order of the text in unit\_no can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. |
| billing | mv\_unit\_days | ux\_mv\_unit\_days | 49.0 | rebuild | in the window | 0.1 | reindex | 1604 | 88210 | The order of the text in unit\_no can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. Ruben's 0 minutes is for an empty view, so this is sized from Friday's 49 MB. |
| edi | ack | ack\_pkey | 146.4 | leave | n/a | 0 | none | 1074221 | 4 | Keys are numbers, dates or timestamps only. |
| edi | ack | ix\_ack\_ctl | 324.8 | rebuild | in the window | 0.7 | reindex | 44310092 | 0 | The order of the text in control\_no can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. |
| edi | ack | ix\_ack\_partner\_ts | 200.0 | leave | n/a | 0 | none | 618433 | 304 | Keys are numbers, dates or timestamps only. |
| edi | interchange | interchange\_pkey | 151.9 | leave | n/a | 0 | none | 5107 | 1371 | Keys are numbers, dates or timestamps only. |
| edi | interchange | ix\_interchange\_recv\_ts | 154.4 | leave | n/a | 0 | none | 402377 | 0 | Timestamp key. It was built CONCURRENTLY under 14.2, but the plain REINDEX of 10 Feb 2024 already replaced it. |
| edi | interchange | ix\_interchange\_sha | 436.8 | leave | n/a | 0 | none | 7004211 | 0 | Binary key, compared byte by byte. |
| edi | interchange | ix\_interchange\_units | 3144.2 | rebuild | after | 33.6 | drop in window, create concurrently | 1906 | 0 | GIN over a text array: its entries are kept in text order, which can change with glibc. Only the help desk's 'find EDI by unit' uses it, weekdays. Dropped in the window so that it cannot give a wrong answer. Plain build 22.4 min, x1.5 for CONCURRENTLY. |
| edi | interchange | ux\_interchange\_ctl | 539.5 | rebuild | in the window | 1.1 | reindex | 0 | 0 | The order of the text in sender\_id and receiver\_id and control\_no and doc\_type can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. Enforces uniqueness, so it has to be right before anyone writes. |
| edi | partner | partner\_pkey | 0.0 | leave | n/a | 0 | none | 4125 | 2934 | Keys are numbers, dates or timestamps only. |
| edi | partner | ux\_partner\_isa | 0.0 | rebuild | in the window | 0.1 | reindex | 6995004 | 0 | The column is COLLATE "C" but this index is declared COLLATE "en\_US", so its order can change with glibc. The loader looks partners up here. Enforces uniqueness, so it has to be right before anyone writes. |
| edi | raw\_segment | ix\_raw\_segment\_intchg | 10540.2 | leave | n/a | 0 | none | 2777541 | 7 | Keys are numbers, dates or timestamps only. |
| edi | raw\_segment | ix\_raw\_segment\_ref | 19769.0 | rebuild | after | 66.6 | drop in window, create concurrently | 212 | 0 | The order of the text in seg\_tag and ref\_val can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. Also built CONCURRENTLY under 14.2. Only Tyler's segment search uses it. Dropped in the window so that it cannot give a wrong answer. Plain build 44.4 min, … |
| edi | raw\_segment | ix\_raw\_segment\_tag\_day | 10755.1 | leave | n/a | 0 | none | 14006 | 0 | Text key, but the index is declared COLLATE "C". |
| gate | driver | driver\_pkey | 1.9 | leave | n/a | 0 | none | 1101115 | 849 | Keys are numbers, dates or timestamps only. |
| gate | driver | ix\_driver\_carrier | 1.9 | leave | n/a | 0 | none | 0 | 310 | Text key, but the column is declared COLLATE "C". |
| gate | driver | ix\_driver\_name\_trgm | 16.3 | leave | n/a | 0 | none | 88402 | 0 | Trigram GIN: stores trigram codes as integers, no text order. |
| gate | driver | ux\_driver\_lic | 4.3 | rebuild | in the window | 0.1 | reindex | 6011438 | 0 | The order of the text in lic\_state and lic\_no can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. Enforces uniqueness, so it has to be right before anyone writes. |
| gate | gate\_event\_2022 | gate\_event\_2022\_customer\_id\_event\_ts\_idx | 56.3 | leave | n/a | 0 | none | 10710 | 4913 | Keys are numbers, dates or timestamps only. |
| gate | gate\_event\_2022 | gate\_event\_2022\_driver\_id\_event\_ts\_idx | 59.2 | leave | n/a | 0 | none | 2038 | 1130 | Keys are numbers, dates or timestamps only. |
| gate | gate\_event\_2022 | gate\_event\_2022\_pkey | 94.6 | rebuild | in the window | 0.2 | reindex | 58079 | 26640 | The order of the text in eir\_no can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. Enforces uniqueness, so it has to be right before anyone writes. |
| gate | gate\_event\_2022 | gate\_event\_2022\_unit\_no\_event\_ts\_idx | 99.5 | rebuild | in the window | 0.2 | reindex | 128140 | 42525 | The order of the text in unit\_no can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. |
| gate | gate\_event\_2023 | gate\_event\_2023\_customer\_id\_event\_ts\_idx | 61.2 | leave | n/a | 0 | none | 13204 | 4654 | Keys are numbers, dates or timestamps only. |
| gate | gate\_event\_2023 | gate\_event\_2023\_driver\_id\_event\_ts\_idx | 61.3 | leave | n/a | 0 | none | 2094 | 1110 | Keys are numbers, dates or timestamps only. |
| gate | gate\_event\_2023 | gate\_event\_2023\_pkey | 103.7 | rebuild | in the window | 0.2 | reindex | 61484 | 14425 | The order of the text in eir\_no can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. Enforces uniqueness, so it has to be right before anyone writes. |
| gate | gate\_event\_2023 | gate\_event\_2023\_unit\_no\_event\_ts\_idx | 105.4 | rebuild | in the window | 0.2 | reindex | 133904 | 60718 | The order of the text in unit\_no can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. |
| gate | gate\_event\_2024 | gate\_event\_2024\_customer\_id\_event\_ts\_idx | 63.2 | leave | n/a | 0 | none | 12132 | 4886 | Keys are numbers, dates or timestamps only. |
| gate | gate\_event\_2024 | gate\_event\_2024\_driver\_id\_event\_ts\_idx | 63.0 | leave | n/a | 0 | none | 2393 | 715 | Keys are numbers, dates or timestamps only. |
| gate | gate\_event\_2024 | gate\_event\_2024\_pkey | 106.6 | rebuild | in the window | 0.2 | reindex | 43667 | 11429 | The order of the text in eir\_no can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. Enforces uniqueness, so it has to be right before anyone writes. |
| gate | gate\_event\_2024 | gate\_event\_2024\_unit\_no\_event\_ts\_idx | 102.5 | rebuild | in the window | 0.2 | reindex | 153405 | 63867 | The order of the text in unit\_no can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. |
| gate | gate\_event\_2025 | gate\_event\_2025\_customer\_id\_event\_ts\_idx | 63.0 | leave | n/a | 0 | none | 12225 | 5226 | Keys are numbers, dates or timestamps only. |
| gate | gate\_event\_2025 | gate\_event\_2025\_driver\_id\_event\_ts\_idx | 62.3 | leave | n/a | 0 | none | 2438 | 1104 | Keys are numbers, dates or timestamps only. |
| gate | gate\_event\_2025 | gate\_event\_2025\_pkey | 102.4 | rebuild | in the window | 0.2 | reindex | 57350 | 14793 | The order of the text in eir\_no can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. Enforces uniqueness, so it has to be right before anyone writes. |
| gate | gate\_event\_2025 | gate\_event\_2025\_unit\_no\_event\_ts\_idx | 104.4 | rebuild | in the window | 0.2 | reindex | 133461 | 29417 | The order of the text in unit\_no can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. |
| gate | gate\_event\_2026\_01 | gate\_event\_2026\_01\_customer\_id\_event\_ts\_idx | 5.0 | leave | n/a | 0 | none | 10279 | 5722 | Keys are numbers, dates or timestamps only. |
| gate | gate\_event\_2026\_01 | gate\_event\_2026\_01\_driver\_id\_event\_ts\_idx | 5.0 | leave | n/a | 0 | none | 2759 | 1001 | Keys are numbers, dates or timestamps only. |
| gate | gate\_event\_2026\_01 | gate\_event\_2026\_01\_pkey | 8.3 | rebuild | in the window | 0.1 | reindex | 45561 | 20889 | The order of the text in eir\_no can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. Enforces uniqueness, so it has to be right before anyone writes. |
| gate | gate\_event\_2026\_01 | gate\_event\_2026\_01\_unit\_no\_event\_ts\_idx | 8.0 | rebuild | in the window | 0.1 | reindex | 132765 | 72231 | The order of the text in unit\_no can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. |
| gate | gate\_event\_2026\_02 | gate\_event\_2026\_02\_customer\_id\_event\_ts\_idx | 4.8 | leave | n/a | 0 | none | 13383 | 5248 | Keys are numbers, dates or timestamps only. |
| gate | gate\_event\_2026\_02 | gate\_event\_2026\_02\_driver\_id\_event\_ts\_idx | 4.9 | leave | n/a | 0 | none | 2504 | 734 | Keys are numbers, dates or timestamps only. |
| gate | gate\_event\_2026\_02 | gate\_event\_2026\_02\_pkey | 8.0 | rebuild | in the window | 0.1 | reindex | 61525 | 26310 | The order of the text in eir\_no can change between glibc 2.17 and 2.34; left alone this index can miss or misplace rows on lpdb03. Enforces uniqueness, so it has to be right before anyone writes. |

… (104 more rows in the original file)

## postgresql.conf

[Open the file](output/postgresql.conf) · CONF file, 5 KB

```
# ---------------------------------------------------------------------------
# postgresql.conf for PostgreSQL 17.11, lpdb03 (primary) and lpdb04 (standby)
# 16 CPU threads, 125 GB RAM, /pgdata 1.6 TB XFS. Lives in /pgdata/17/data.
# Same file on both hosts. If you change one, change both.
# 11 November 2026. Replaces the lpdb01 file of 2025-02-11.
#
# Gone, because 17 refuses to start with them:
#   stats_temp_directory       removed in 15   statistics now live in shared memory
#   promote_trigger_file       removed in 16   failover.sh now calls pg_promote()
#   vacuum_defer_cleanup_age   removed in 16   replaced by hot_standby_feedback below
#   old_snapshot_threshold     removed in 17   was -1 (off), nothing replaces it
# Gone, because the files now sit in the data directory, the default: hba_file, ident_file
# ---------------------------------------------------------------------------

# CONNECTIONS
listen_addresses = '*'
port = 5432
max_connections = 250                   # same as today. Halyard asks for at least 200
superuser_reserved_connections = 3
password_encryption = scram-sha-256     # pgjdbc 42.7 and pgbouncer sign in with SCRAM

# MEMORY (125 GB)
shared_buffers = 32GB                   # a quarter of RAM. Was 8GB of 31
effective_cache_size = 90GB
work_mem = 32MB                         # as today, on purpose: change one thing at a time
maintenance_work_mem = 2GB              # what Ruben timed the index builds with
autovacuum_work_mem = 1GB               # 4 workers x 1 GB, not 4 x 2
huge_pages = try
max_prepared_transactions = 20          # EDI loader, do not set to 0. Halyard asks for 10 or more

# WORKERS (16 threads)
max_worker_processes = 24               # parallel query 8, cron jobs 5, replication, spare
max_parallel_workers = 8
max_parallel_workers_per_gather = 2
max_parallel_maintenance_workers = 2    # what Ruben timed. More does not help, CPU and disk were full

# DISK AND PLANNER
# The build sheet does not name the disks. These sit between the old SAS values (4.0 and 2) and SSD values
# (1.1 and 200). Once "lsblk -d -o name,rota" on lpdb03 says 0, go to 1.1 and 200 in a later change.
random_page_cost = 2.0
effective_io_concurrency = 32

# WAL
wal_level = logical                     # needed to feed changes back to lpdb01 until Patricia signs off
max_wal_size = 64GB                     # what Ruben timed the index builds with
min_wal_size = 4GB
checkpoint_timeout = 15min
checkpoint_completion_target = 0.9
wal_compression = lz4                   # was on (pglz). lz4 costs less CPU
max_wal_senders = 10
max_replication_slots = 10
wal_keep_size = 8GB
max_slot_wal_keep_size = 200GB          # if lpdb01 or lpdb04 stops reading, stop saving WAL for it here
                                        # rather than fill /pgdata. watch.sh warns long before
archive_mode = off                      # as today

# STANDBY (read on lpdb04, harmless on lpdb03)
hot_standby = on
hot_standby_feedback = on               # replaces vacuum_defer_cleanup_age: lpdb04 tells lpdb03 which
                                        # rows its reports still need, so Monday's pack is not cancelled
max_standby_streaming_delay = 15min     # was 120s. Feedback does not cover lock conflicts; the pack takes 11 min
sync_replication_slots = on             # keeps a copy of the lpdb01 feed slot on lpdb04, so the way back
                                        # to lpdb01 survives a failover

# AUTOVACUUM
autovacuum = on
autovacuum_max_workers = 4
autovacuum_vacuum_cost_limit = 2000     # was 1000. Faster disks
autovacuum_vacuum_scale_factor = 0.05
autovacuum_analyze_scale_factor = 0.02
autovacuum_freeze_max_age = 400000000   # default 200 million. poolops was at 168 million on 6 Nov and adds
                                        # 1.5 to 2 million a day, so the default would start a full-database
                                        # vacuum in Thanksgiving week. This moves it into 2027

# LIBRARIES
shared_preload_libraries = 'pg_stat_statements,pg_cron'     # pg_upgrade needs these set too
cron.database_name = 'poolops'
cron.timezone = 'GMT'                   # job times in cron.job are GMT: "15 5 * * *" is 00:15 Eastern in
                                        # winter. Do not change this without rewriting the schedules
cron.use_background_workers = on        # jobs start inside the server, so they need no pg_hba.conf line
pg_stat_statements.max = 5000
pg_stat_statements.track = top
track_io_timing = on

# LOCALE AND TIME
timezone = 'America/New_York'           # Halyard requires this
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

## runbook.zip

[Open the file](output/runbook.zip) · ZIP archive, 114 KB

```
sql/pre_upgrade.sql  (1,232 bytes)
sql/checks_17.sql  (3,469 bytes)
sql/post_upgrade.sql  (3,740 bytes)
sql/functions.sql  (4,759 bytes)
sql/photo_load.sql  (1,078 bytes)
sql/compare_rows.sql  (2,270 bytes)
sql/bank_aes.sql  (2,876 bytes)
sql/index_queue.sql  (835 bytes)
sql/fingerprint.sql  (1,252 bytes)
sql/undo_functions.sql  (4,210 bytes)
RUNBOOK.docx  (51,246 bytes)
prep/a11_init_17.sh  (1,448 bytes)
prep/a29_rehearsal_drop.sh  (663 bytes)
prep/a03_end_prepared.sh  (844 bytes)
prep/a01_look.sh  (3,139 bytes)
prep/a06_bank.sh  (906 bytes)
prep/a02_host_setup.sh  (1,766 bytes)
prep/a08_prework_check.sh  (2,480 bytes)
prep/a09_undo.sh  (400 bytes)
prep/a04_lane_board.sh  (1,383 bytes)
prep/a30_check_order.sh  (807 bytes)
prep/a05_functions.sh  (1,324 bytes)
prep/a22_rehearsal_start.sh  (617 bytes)
prep/a07_reindex_three.sh  (995 bytes)
prep/a10_copy_14.sh  (858 bytes)
prep/a21_rehearsal_stop_old.sh  (829 bytes)
prep/a20_rehearsal_make.sh  (1,358 bytes)
prep/a13_reach.sh  (781 bytes)
prep/a12_standby_check.sh  (969 bytes)
back/e03_final_sync.sh  (3,901 bytes)
back/photo_sync.sh  (2,499 bytes)
back/d05_old_open.sh  (1,321 bytes)
back/follow_lpdb04.sh  (966 bytes)
back/feed_lag.sh  (896 bytes)
env/night.env  (550 bytes)
env/rehearsal.env  (519 bytes)
night/b12_checks.sh  (1,667 bytes)
night/b20_feed_on.sh  (2,479 bytes)
night/b09_first_start.sh  (1,271 bytes)
night/b07_upgrade.sh  (1,468 bytes)
night/b16_report.sh  (1,494 bytes)
night/b02_loader_stop.sh  (363 bytes)
night/b10_indexes.sh  (396 bytes)
night/b13_backup.sh  (533 bytes)
night/b03_quiet_old.sh  (2,103 bytes)
night/b11_analyze.sh  (395 bytes)
night/b18_open.sh  (835 bytes)
night/b05_last_wal.sh  (995 bytes)
night/b23_accrue.sh  (1,500 bytes)
night/b06_promote.sh  (1,050 bytes)
night/b17_loader_to.sh  (791 bytes)
night/b14_app_to.sh  (931 bytes)
night/b01_app.sh  (546 bytes)
conf/crontab.lpdb04  (165 bytes)
conf/crontab.lpdb01.fallback  (199 bytes)
conf/postgresql.conf  (5,086 bytes)
conf/crontab.lpdb03  (705 bytes)
conf/pg_hba.conf  (1,419 bytes)
conf/lpdb03_14_overrides.conf  (223 bytes)
conf/postgresql-17.override.conf  (139 bytes)
replace/failover.sh  (1,634 bytes)
replace/base_backup.sh  (961 bytes)
replace/watch.sh  (1,349 bytes)
replace/ach_export.sh  (1,030 bytes)
replace/top_sql.sh  (477 bytes)
replace/utilization_pack.sh  (1,039 bytes)
replace/statements_export.sh  (965 bytes)
replace/check_pg.sql  (971 bytes)
lib/run_indexes.sh  (2,549 bytes)
lib/common.sh  (2,199 bytes)
index_worklist.csv  (31,944 bytes)
after/f01_daily_check.sh  (2,280 bytes)
after/f02_after_signoff.sh  (976 bytes)
sunday/c02_reports_on.sh  (651 bytes)
sunday/c06_pack_trial.sh  (1,179 bytes)
sunday/c05_standby_check.sh  (1,035 bytes)
sunday/c01_indexes.sh  (542 bytes)
sunday/c04_standby.sh  (832 bytes)
```

## upgrade\_plan.docx

[Open the file](output/upgrade_plan.docx) · Word document, 45 KB

To: Lisa Andrews, Alice Ruiz. From: Ingrid Allen. 11 November 2026. Window: Saturday 21 November 22:00 to Sunday 04:00.

#### The short version

- **It fits the window.** YardLine is down from 22:00 and back at about 03:05 on lpdb03. Go/no-go is at **03:00**, with 35 minutes of spare time before it. A no-go has us back on lpdb01 by 03:40.

- **One thing does not fit in six hours:** rebuilding all 72 text indexes, which the move to Rocky 9 makes necessary. 58 are done in the window, 14 on Sunday. Until they are done, telematics and all reports stay off: planned until Sunday 12:15.

- **Alice: no, the new version does not fix the lane board.** The cause is a dead EDI batch from 9 August. We can fix it this Saturday, the 14th, without waiting for the upgrade.

- **We can go back until Patricia has signed November,** within 51 minutes by my estimate, keeping everything entered since the change.

- **The plan depends on a dress rehearsal on 17 and 18 November.** If it is not clean by Friday 20 November, 12:00, I recommend we do not go. The next sensible date is Saturday 5 December, after the November close.

#### What I need you to decide, Lisa

| **\#** | **Decision**                                                                                                                                                                            | **By**            | **My advice**                                                                                                                                                                                                                       |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1      | Open the standard window on **Saturday 14 November, 22:00**, for repairs on lpdb01. About an hour, YardLine stays up. It includes ending batch 88213 for good, which cannot be undone.  | Thu 12 Nov, 12:00 | Yes. Without it the upgrade cannot start: pg_upgrade refuses while that batch hangs. Tyler’s mail of 6 November says the 412 moves are in as batch 88227. Ask him to confirm "roll back 88213" in one line.                         |
| 2      | Telematics and reports off from Saturday 22:00 to about Sunday 12:15.                                                                                                                   | Thu 12 Nov, 12:00 | Yes. Nobody works on Sunday, the carrier holds pings for 24 hours. The other choice is to let people in after 05:00, which ITS-07 does not allow.                                                                                   |
| 3      | Ask Halyard in writing: if we go back **after** users have been on, will they support lpdb01? It will then have been partly filled by logical replication, which their letter excludes. | Wed 18 Nov        | Ask Nancy Brown now. If they insist on a rebuild first, we would run unsupported for a while: a dump and restore takes over nine hours, more than one window. I would still keep this way back. The alternative is losing receipts. |
| 4      | Who decides while I am in the air: go/no-go at 03:00, and any return until 2 December.                                                                                                  | Thu 19 Nov        | You, by phone, with a named deputy. The runbook says so. Phone numbers have to be filled in.                                                                                                                                        |

#### Alice’s question: the lane board

No. The new version reads the same table in the same state and would be just as slow. On Sunday 9 August the EDI loader broke off in the middle of a file and left batch 88213 half-finished inside the database. As long as it hangs there, the database may not clear away old versions of any row. The lane table is updated about 125,000 times a day. It holds 38 lanes and 62 million dead rows, 5.7 GB, and every opening of the board reads through all of it: 4.1 seconds on average.

The repair takes minutes: end the batch, then rewrite the table. It is the first job on Saturday the 14th after the gates close. **On Monday the 16th the board should come up at once again.** Please tell me that morning whether it does. A new check mails us if a batch ever hangs for 15 minutes again.

#### The method, and why not the others

From Sunday the 15th lpdb03 keeps a live copy of lpdb01, still on version 14. On the night we stop lpdb01, separate the copy, and convert it in place with **pg_upgrade**, the tool Halyard supports. lpdb01 is not touched. lpdb04 becomes the standby on Sunday. /pgdata on lpdb03 (1.6 TB) will hold about 1.3 TB at most, the old copy and saved changes included.

| **Other way**                            | **Why not**                                                                                                                         |
|------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| Dump and restore, as Ruben rehearsed     | 171 + 158 + 214 + 24 = **567 minutes, 9 h 27**. The restore alone, 372 minutes, is longer than the window.                          |
| Logical replication into 17, then switch | Shortest outage, but Halyard will not support a production database filled that way. It also does not carry the 3.1 million photos. |
| pg_upgrade on lpdb01 itself              | There is no PostgreSQL 17 for CentOS 7. It would also destroy the old system we need to go back to.                                 |
| Stay on 14 and only change hosts         | Same index work, same outage, and 14 leaves community support tomorrow.                                                             |

**The price of the method.** Rocky 9 sorts text differently from CentOS 7. An index on text that is carried over as it is can miss rows without any warning. index_worklist.csv has the verdict for all 163 indexes: 88 stay, 72 are rebuilt for this reason, and 3 are rebuilt on lpdb01 beforehand because an old fault (versions 14.0 to 14.3) may have left rows out of them.

#### The night

"Ruben" is his measured time from October, or his estimate (e). Where mine differs, the last column says why.

| **Time**  | **What**                                                | **Ruben** | **Mine** | **Why mine is different**                                                                                                     |
|-----------|---------------------------------------------------------|-----------|----------|-------------------------------------------------------------------------------------------------------------------------------|
| 22:00     | Stop YardLine, loader, telematics. Drain, hold the jobs | 10        | 10       |                                                                                                                               |
| 22:10     | Stop lpdb01, check that lpdb03 has its last record      | 5         | 5        |                                                                                                                               |
| 22:15     | Separate the copy, compare counts, stop it              | 3 (e)     | 5        | Counts of receipts, invoices, photos added                                                                                    |
| 22:20     | pg_upgrade 14 to 17                                     | 38        | 44       | +1 for photos added since, +3 to clone the files instead of linking them, +2 for our real tables, which his test did not have |
| 23:04     | First start of 17, extensions, rate cache               | 5 (e)     | 6        | Rate cache and the link back to lpdb01                                                                                        |
| 23:10     | Rebuild 58 indexes, refresh the unit-days view          | none      | 10       | 17 min of single builds, two at a time, plus the view                                                                         |
| 23:20     | Planner statistics                                      | 24        | 25       | Plus the receipts parent table                                                                                                |
| 23:45     | Checks, with trial runs of accrual, statements and ACH  | none      | 5        | Estimate                                                                                                                      |
| 23:50     | Full backup to the NAS, then verify it                  | 62 + 9    | 75       | Database has grown                                                                                                            |
| 01:05     | Start YardLine on 17 and let it warm up                 | 35        | 35       |                                                                                                                               |
| 01:40     | Halyard’s acceptance script, with Nancy Brown           | none      | 45       | Her letter                                                                                                                    |
| 02:25     | **Unallocated**                                         |           | 35       | ITS-07 asks for 30                                                                                                            |
| **03:00** | **Go/no-go: you decide**                                |           |          |                                                                                                                               |
| 03:00     | Loader, jobs, users in. lpdb01 starts following lpdb03  |           | 10       | Tyler needs the loader by 05:00                                                                                               |
| 03:10     | 14 large indexes start, unattended                      |           | 200      |                                                                                                                               |
| 03:30     | Book Saturday’s unit-days                               |           | 2        | Normally runs at 00:15, when the jobs are on hold                                                                             |
| 04:45     | Check that the 997s for the 04:00 files went out        |           | 5        |                                                                                                                               |

If we run late, the first reserve is to warm up YardLine while the backup is still running. That saves up to 35 minutes, and together with the spare time it covers one complete second try of pg_upgrade. Two earlier limits: **go back if pg_upgrade is not finished by 00:10, or if the acceptance script has not started by 02:15.**

#### What cannot be done in six hours

All 72 text indexes together take 374 minutes one after another. Ruben found that two side by side cost nothing extra and three gain nothing, so the best case is about 187 minutes. Doing them all before users come on would push the end of the acceptance test to about 05:20, before any spare time.

So the window takes only what YardLine and the EDI loader need to be right. The other 14, 152 GB, follow from 03:10 on Sunday, about 3 h 20. Eleven are telematics indexes, and telematics and reports stay off until they are done. The last three are removed in the window and built again on Sunday: without them a search is slow but right, with an old one it would be fast and wrong. All 14 should be ready by about 06:30. Andre will have been up all night, so he checks them and switches telematics and reports on at noon.

#### Before the 21st

| **By**                | **What**                                                                                                                                                                                                                                                                       | **Who**         |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| Thu 12 Nov, 12:00     | Decisions 1 and 2. Tyler confirms the rollback of 88213.                                                                                                                                                                                                                       | Lisa, Tyler     |
| Thu 12 and Fri 13 Nov | Package on all hosts. Read-only check that the database still matches what I planned against. lpdb03 and lpdb04 prepared. Two questions to the carrier: does it hold fault events as well as pings, and for a full 24 hours? Halyard gets the text of the functions we change. | Andre, me       |
| Sat 14 Nov, 22:00     | **Repairs on lpdb01:** dead batch, lane board, seven of our database functions, bank numbers re-encrypted, December receipts partition, three indexes.                                                                                                                         | Andre, me       |
| Sun 15 Nov, 09:00     | Copy lpdb01 to lpdb03 (97 minutes in October; the gate did not notice). It is checked every day after that: if it stalls, lpdb01’s disk fills. It was at 78 % in September.                                                                                                    | Andre           |
| Mon 16 Nov            | Alice confirms the lane board.                                                                                                                                                                                                                                                 | Alice           |
| Tue 17 and Wed 18 Nov | **Dress rehearsal** on copies on lpdb03, with the same scripts: upgrade, indexes, backup, Scott’s six queries, the way back.                                                                                                                                                   | Andre           |
| Thu 19 Nov, 12:00     | Rehearsal times to me. I correct this timetable or call it off. The same day you tell the people listed under "Sunday and Monday" below.                                                                                                                                       | Andre, me, Lisa |
| Fri 20 Nov, 12:00     | Last check. Rehearsal copies removed. Halyard’s answer in hand. **Final yes or no to the date.**                                                                                                                                                                               | Lisa            |

#### Going back

**Before users are on (up to 03:00).** lpdb01 has been stopped, not changed. Start it, point YardLine and the loader back at it: 40 minutes, done by 03:40. Nothing is lost, because nobody but Nancy has worked on 17.

**After users are on, until Patricia signs.** Every change on lpdb03 is copied to lpdb01 (within seconds in my tests), and photos every five minutes by a separate script. To go back: stop the applications (10), bring over the last changes, the photos and the number series, and compare both sides (6), then start YardLine on lpdb01 (35). **51 minutes of the 60 that ITS-07 allows.** The 6 is my estimate and the rehearsal has to confirm it. Receipt and invoice numbers carry on where 17 stopped. If the comparison finds a difference, the script stops and we stay on 17.

**Who and why.** Lisa decides and tells Patricia. Reasons: receipts cannot be printed or the gates stand still for 30 minutes with no end in sight; receipts, invoices, holds or photos are wrong or missing; a month-end file cannot be made in time; both new servers are unusable. A slow report or a late pack is not a reason.

The way back ends when Patricia has signed in writing, planned for 2 December. Until then lpdb01 and lpdb02 stay switched on, on a version that no longer gets community fixes.

#### Sunday and Monday: what is missing or different

| **Who**                    | **What**                                                                                                                                                                                | **Until**         |
|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|
| Tyler                      | Loader stopped, files queue in the inbound folder                                                                                                                                       | Sun about 03:05   |
| Tyler                      | Segment search by reference number is very slow. Please do not use it                                                                                                                   | Sun about 07:00   |
| Help desk                  | "Find EDI by unit" is slow but right. Nobody is in                                                                                                                                      | Sun about 07:00   |
| Scott, anyone with reports | **No reports** and no telematics data later than Saturday 22:00. Positions are filled in after that                                                                                     | Sun about 12:15   |
| Scott, Alice               | Pack at 05:30 Monday as always, with everything up to Sunday midnight, but from lpdb04. If a query fails, nothing is sent and we are told, instead of a pack with an empty page         | From Mon 23 Nov   |
| Alice, gates               | Test unit and test receipts marked TEST on lane 99                                                                                                                                      | They stay         |
| Patricia                   | **Every unit that is out gets its day for Saturday and for Sunday.** Saturday is booked by hand at 03:30 and checked unit by unit. Sunday runs by itself at 00:15 Monday                | Checked Mon 04:45 |
| Patricia                   | Halyard’s test invoice is posted and voided. Our statement file lists voided invoices too, so it may appear in the file of 1 December. Andre looks before the mail house comes at 09:00 | 1 December        |
| Patricia                   | Statements and ACH file come from lpdb03. A copy goes to the usual folder on lpdb01                                                                                                     | 1 December        |
| Insurer audit              | Looking up the change history by key is slow. Nobody has asked since February                                                                                                           | Sun about 07:00   |
| IT                         | No standby: the verified backup and the copy on lpdb01 cover that time. ITS-07 allows 24 hours                                                                                          | Sun about 13:00   |

#### What would have gone wrong later

These do not show on the night. I found them by running our functions and scripts on 17, and replacements are in runbook.zip.

- **1 December, ACH file.** The bank numbers are encrypted with a method (Blowfish) that Rocky 9 no longer offers. They are re-encrypted on the 14th with the same key.

- **1 December, statements.** The export relies on behaviour that changed in version 16. The file would have been empty.

- **Unit-days at zero.** The rate table used for accrual arrives on the new server empty. The first night would have been booked at no charge, and running it again would not have repaired it. This is the kind of night Patricia lost in 2024.

- **The nightly unit-days view and the unit number search.** Two functions fail on 17. They are behind two of the four errors in Ruben’s restore. The other two are an extension that 17 no longer has.

- **Backup, failover, Nagios, top-SQL report.** All four scripts use names that 17 does not have.

- **Thanksgiving week.** The database was about 32 million transactions short of starting a heavy clean-up of every table, on my estimate between 23 and 27 November. The new settings move that into 2027.

#### What I have not been able to test

I had no copy of poolops and no PostgreSQL 14. I ran every database and application script from start to finish on a scratch machine, with our schema, made-up rows, versions 12 and 16 standing in for 14, and imitations of ssh, mail, system services and the job scheduler. That included a failed upgrade and second try, both ways back, and the loss of lpdb03. It proves the logic, not the times.

| **Not tested**                                                                                                                          | **Who proves it, and when**                                                                            |
|-----------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| All times with the real 893 GB: pg_upgrade above all, then the backup, the Sunday indexes with people at work, and the way back         | Rehearsal, 17 and 18 November                                                                          |
| That the 88 indexes marked "leave" are right under Rocky 9                                                                              | Rehearsal: a script reads every sorted (btree) index and checks its order                              |
| The scheduled jobs inside the database (pg_cron was only imitated)                                                                      | Rehearsal: jobs run for half an hour on the copy                                                       |
| Scott’s six queries and the mail script. I have not seen them                                                                           | Rehearsal, and again on Sunday at 13:00                                                                |
| The right of billing_batch to read customers and bank accounts. The schema file does not show it, yet the files were made on 1 November | Andre’s first check, 12 November                                                                       |
| YardLine, the loader, telematics and pgbouncer against 17. I have not seen the loader’s settings file                                   | Not before the night. Ask Nancy whether Halyard has a test YardLine we can point at lpdb03 on the 18th |
| Release notes of 14.24 and 17.11 were not in the folder                                                                                 | I read them before the rehearsal                                                                       |
