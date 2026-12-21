# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 20-krh-params.conf

[Open the file](output/20-krh-params.conf) · CONF file, 4 KB

```
# =============================================================================
# 20-krh-params.conf    krh-db02, PostgreSQL 16
# Goes in: /etc/postgresql/16/main/conf.d/    (owner postgres, mode 0644)
#
# Worked out under IT-DB-04 rev 3. The "S" numbers are sections of that standard.
# The arithmetic for every line is in db02_parameter_sheet.xlsx.
# Role and table settings are in db02_role_table_settings.sql, run after the restore.
#
# BEFORE YOU RESTART: huge_pages is "on", so PostgreSQL will not start until the
# kernel has the pages set aside. Set this first:
#     echo 'vm.nr_hugepages = 15800' | sudo tee /etc/sysctl.d/60-krh-hugepages.conf
#     sudo sysctl --system
#     grep HugePages_Total /proc/meminfo        # must say 15800; if it is lower, reboot
#
# This file is for db02 only. Do not copy it to db01 when db01 becomes the
# standby: 30GB of shared_buffers will not fit in a 32 GB machine.
# =============================================================================


# --- Connections (S2) --------------------------------------------------------
listen_addresses = '*'                      # from db01; the stock value is localhost only
port = 5432                                 # from db01
max_connections = 140                       # pool ceilings 112, + 20%, + 5 reserved
superuser_reserved_connections = 5          # from db01


# --- Memory (S3) -------------------------------------------------------------
shared_buffers = 30GB                       # 25% of 121 GB
huge_pages = on                             # needs vm.nr_hugepages = 15800, see top
effective_cache_size = 78GB                 # shared_buffers + 40% cache floor
maintenance_work_mem = 2GB
autovacuum_work_mem = 256MB                 # the floor; the dead row list needs about 3 MB
work_mem = 16MB                             # OLTP and admin; reporting roles get 256MB in the .sql
hash_mem_multiplier = 2.0


# --- WAL and checkpoints (S4) ------------------------------------------------
wal_level = replica                         # from db01
synchronous_commit = on
checkpoint_timeout = 15min
checkpoint_completion_target = 0.9
max_wal_size = 16GB                         # busiest 15 min 5.80 GB, + 25%, x 1.9
min_wal_size = 4GB
max_slot_wal_keep_size = 48GB               # busiest 4 hours 45.6 GB (1 March)

# Carried over from db01. pgBackRest must have a working stanza for db02 before
# the first big load, or WAL will pile up on /pgwal.
archive_mode = on
archive_command = 'pgbackrest --stanza=krhlab archive-push %p'


# --- Parallel query (S5) -----------------------------------------------------
max_worker_processes = 10                   # 8 parallel + 2, so that all 8 can be used
max_parallel_workers = 8                    # 16 physical cores / 2
max_parallel_workers_per_gather = 0         # reporting roles get 4 in the .sql
max_parallel_maintenance_workers = 4


# --- Autovacuum (S6) ---------------------------------------------------------
autovacuum_max_workers = 4                  # 16 physical cores / 4
autovacuum_vacuum_threshold = 500
autovacuum_vacuum_scale_factor = 0.02
autovacuum_analyze_threshold = 250
autovacuum_analyze_scale_factor = 0.01
autovacuum_vacuum_cost_delay = 2ms
autovacuum_vacuum_cost_limit = 800          # 10% of 201k write IOPS, all workers together


# --- Planner and disk (S7): mirrored NVMe ------------------------------------
random_page_cost = 1.1
effective_io_concurrency = 200


# --- House values (S8) -------------------------------------------------------
shared_preload_libraries = 'pg_stat_statements'
track_io_timing = on
log_checkpoints = on
log_lock_waits = on
log_temp_files = 10MB
log_autovacuum_min_duration = 1min
log_min_duration_statement = 1s
idle_in_transaction_session_timeout = 10min
password_encryption = 'scram-sha-256'
timezone = 'America/Los_Angeles'
log_timezone = 'America/Los_Angeles'


# --- Other settings carried over from db01 unchanged (S1) --------------------
pg_stat_statements.max = 10000
pg_stat_statements.track = top
log_destination = 'stderr'
log_line_prefix = '%m [%p] %q%u@%d '
ssl = on
ssl_cert_file = '/etc/ssl/certs/ssl-cert-snakeoil.pem'
ssl_key_file = '/etc/ssl/private/ssl-cert-snakeoil.key'
```

## db02\_parameter\_sheet.xlsx

[Open the file](output/db02_parameter_sheet.xlsx) · Excel workbook, 171 KB

**Sheet: Parameters**

| krh-db02 parameter sheet |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| PostgreSQL 16, database herdlab. Values set under IT-DB-04 rev 3. New values are live: change a yellow cell on another sheet and the New value here moves. |   |   |   |   |   |   |   |
| Prepared by: |   | Date: |   |   | Approved by:                                                          Date: |   |   |
| Live values that differ from the files as issued: 0. Any that differ turn red. |   |   |   |   |   |   |   |
| Parameter | Scope | Old value (db01) | New value (live) | As issued in file | How it was worked out | Takes effect | Standard |
| Host setting (set by hand before the restart) |   |   |   |   |   |   |   |
| vm.nr\_hugepages | Host | not recorded | 15800 | 15800 | 15,700 pages for 30GB of shared\_buffers and the rest of shared memory, with at least 50 spare, up to the next 100 | At once; before restart | 3 |
| Server: Connections |   |   |   |   |   |   |   |
| listen\_addresses | Server | \* | \* | \* | Carried over from db01. The stock value listens on localhost only | Restart | 1 |
| port | Server | 5432 | 5432 | 5432 | Carried over from db01 | Restart | 1 |
| max\_connections | Server | 400 | 140 | 140 | Pool ceilings 112 x 1.2 + 5 reserved = 139.4, up to the next 10 | Restart | 2 |
| superuser\_reserved\_connections | Server | 5 | 5 | 5 | Standard keeps 5. Same as db01 | Restart | 2 |
| Server: Memory |   |   |   |   |   |   |   |
| shared\_buffers | Server | 4GB | 30GB | 30GB | 25% of 121 GB (125 - 4), rounded down | Restart | 3 |
| huge\_pages | Server | off | on | on | Standard calls for huge pages at 64 GB or more. "on" rather than "try": a wrong page count then stops the start with an error instead of being skipped quietly | Restart | 3 |
| effective\_cache\_size | Server | 4GB | 78GB | 78GB | 30 GB + 40% of 121 GB (48.4), rounded down | Reload | 3 |
| maintenance\_work\_mem | Server | 256MB | 2GB | 2GB | Standard, for hosts with 64 GB or more | Reload | 3 |
| autovacuum\_work\_mem | Server | -1 (so 256MB) | 256MB | 256MB | Largest trigger, 500,000 rows x 6 bytes, needs 2.9 MB. The 256 MB floor decides it | Reload | 6 |
| work\_mem | Server | 4MB | 16MB | 16MB | Largest daily OLTP temp file 5.9 MB x 2.5 = 14.8, up to the next power of two | Reload | 3 |
| hash\_mem\_multiplier | Server | 2 | 2.0 | 2.0 | Standard leaves it at 2.0 | Reload | 3 |
| Server: WAL and checkpoints |   |   |   |   |   |   |   |
| wal\_level | Server | replica | replica | replica | Carried over from db01. The standby needs it | Restart | 1 |
| synchronous\_commit | Server | on | on | on | Standard: test results are records of account | Reload | 4 |
| checkpoint\_timeout | Server | 5min | 15min | 15min | Standard | Reload | 4 |
| checkpoint\_completion\_target | Server | 0.9 | 0.9 | 0.9 | Standard | Reload | 4 |
| max\_wal\_size | Server | 1GB | 16GB | 16GB | Busiest 15 minutes 5.80 GB x 1.25 x 1.9 = 13.78, up to the next 4 GB | Reload | 4 |
| min\_wal\_size | Server | 80MB | 4GB | 4GB | A quarter of max\_wal\_size | Reload | 4 |
| max\_slot\_wal\_keep\_size | Server | -1 (no limit) | 48GB | 48GB | Busiest 4 hours 45.6 GB, up to the next 4 GB. With max\_wal\_size, 64 GB of the 100 allowed | Reload | 4 |
| archive\_mode | Server | on | on | on | Carried over from db01. See Notes, 2 | Restart | 1 |
| archive\_command | Server | pgbackrest --stanza=krhlab archive-push %p | pgbackrest --stanza=krhlab archive-push %p | pgbackrest --stanza=krhlab archive-push %p | Carried over from db01. See Notes, 2 | Reload | 1 |
| Server: Parallel query |   |   |   |   |   |   |   |
| max\_worker\_processes | Server | 8 | 10 | 10 | 8 parallel workers + 2. Not in the standard; without it only 7 of the 8 could run | Restart | 5 |
| max\_parallel\_workers | Server | 8 | 8 | 8 | 16 physical cores / 2 | Reload | 5 |
| max\_parallel\_workers\_per\_gather | Server | 0 | 0 | 0 | Standard: off for everyone except the reporting roles | Reload | 5 |
| max\_parallel\_maintenance\_workers | Server | 2 | 4 | 4 | Standard: at most 4 for one command | Reload | 5 |
| Server: Autovacuum |   |   |   |   |   |   |   |
| autovacuum\_max\_workers | Server | 3 | 4 | 4 | 16 physical cores / 4 | Restart | 6 |
| autovacuum\_vacuum\_threshold | Server | 50 | 500 | 500 | Standard | Reload | 6 |
| autovacuum\_vacuum\_scale\_factor | Server | 0.2 | 0.02 | 0.02 | Standard: 2 percent | Reload | 6 |
| autovacuum\_analyze\_threshold | Server | 50 | 250 | 250 | Standard | Reload | 6 |
| autovacuum\_analyze\_scale\_factor | Server | 0.1 | 0.01 | 0.01 | Standard: 1 percent | Reload | 6 |
| autovacuum\_vacuum\_cost\_delay | Server | 2ms | 2ms | 2ms | Standard leaves it at 2 ms | Reload | 6 |
| autovacuum\_vacuum\_cost\_limit | Server | -1 (so 200) | 800 | 800 | 10% of 201,000 = 20,100 pages/s x cost 20 / 500 rounds/s = 804, nearest 50. Shared by all workers | Reload | 6 |
| Server: Planner and disk |   |   |   |   |   |   |   |
| random\_page\_cost | Server | 4 | 1.1 | 1.1 | NVMe: a random read costs about the same as a sequential one | Reload | 7 |
| effective\_io\_concurrency | Server | 1 | 200 | 200 | NVMe: the manual suggests "in the hundreds"; 200 is the usual figure | Reload | 7 |
| Server: House values |   |   |   |   |   |   |   |
| shared\_preload\_libraries | Server | pg\_stat\_statements | pg\_stat\_statements | pg\_stat\_statements | House value | Restart | 8 |
| track\_io\_timing | Server | on | on | on | House value | Reload | 8 |
| log\_checkpoints | Server | on | on | on | House value | Reload | 8 |
| log\_lock\_waits | Server | off | on | on | House value | Reload | 8 |
| log\_temp\_files | Server | 0 (all) | 10MB | 10MB | House value | Reload | 8 |
| log\_autovacuum\_min\_duration | Server | 10min | 1min | 1min | House value | Reload | 8 |
| log\_min\_duration\_statement | Server | 1s | 1s | 1s | House value | Reload | 8 |
| idle\_in\_transaction\_session\_timeout | Server | 0 (off) | 10min | 10min | House value | Reload | 8 |
| password\_encryption | Server | scram-sha-256 | scram-sha-256 | scram-sha-256 | House value | Reload | 8 |
| timezone | Server | America/Los\_Angeles | America/Los\_Angeles | America/Los\_Angeles | House value | Reload | 8 |
| log\_timezone | Server | America/Los\_Angeles | America/Los\_Angeles | America/Los\_Angeles | House value | Reload | 8 |
| Server: Other settings carried over |   |   |   |   |   |   |   |
| pg\_stat\_statements.max | Server | 10000 | 10000 | 10000 | Carried over from db01 | Restart | 1 |

… (63 more rows in the original file)

**Sheet: Notes**

| Notes |   |   |
|---|---|---|
| Open points |   |   |
| 1 | Jasper and the 4 GB | The standard takes off 4 GB "for the operating system and whatever else runs on the host". On db02 that is Jasper at up to 8 GB, plus about 1 GB of small services, plus the system. The files follow the standard as written. It is safe: if everything peaks at once the file cache drops to about 47 GB … |
| 2 | pgBackRest before the first load | archive\_mode and archive\_command carry over from db01 and go live at the first restart. Until pgBackRest on db02 can archive, WAL is kept on /pgwal and nothing caps it. One load of herdlab (121 GB with indexes) could write about that much WAL; two would overfill the 200 GB volume and stop the … |
| 3 | db01 needs its own file as standby | Do not copy 20-krh-params.conf to db01: 30GB of shared\_buffers will not fit in 32 GB. Its memory values must be worked out for that host. max\_connections must be at least 140 and max\_worker\_processes at least 10 there, or the standby will not start. It should also run the same Ubuntu release as … |
| 4 | Role settings on db01 | The files from db01 do not show settings made on individual roles. If there are any, the restore brings them over and they override the .conf. The .sql lists all role settings at the end; only report\_svc and bi\_reader should appear. |
| Install order |   |   |
| 1 | Huge pages | Set vm.nr\_hugepages = 15800 in /etc/sysctl.d/60-krh-hugepages.conf, run "sudo sysctl --system", and check HugePages\_Total in /proc/meminfo. If it is lower, reboot. |
| 2 | Settings file | Copy 20-krh-params.conf to /etc/postgresql/16/main/conf.d/ and stop PostgreSQL. |
| 3 | Check the page count | While it is stopped: sudo -u postgres /usr/lib/postgresql/16/bin/postgres -D /var/lib/postgresql/16/main -c config\_file=/etc/postgresql/16/main/postgresql.conf -C shared\_memory\_size\_in\_huge\_pages. Expect about 15,700. It must be 15,800 or less. |
| 4 | Start and check | Start PostgreSQL. This should return no rows: SELECT name, setting, error FROM pg\_file\_settings WHERE NOT applied AND sourcefile LIKE '%20-krh%'; |
| 5 | Restore | Confirm pgBackRest first (open point 2). Then restore roles and data. |
| 6 | Role and table script | sudo -u postgres psql -f db02\_role\_table\_settings.sql. It ends by listing 2 roles and 8 tables. |
| 7 | Statistics | A dump does not carry planner statistics in version 16. Run "sudo -u postgres vacuumdb --analyze --jobs=4 herdlab" before letting users in. |
| How the standard was read |   |   |
| 1 | Insert thresholds | The standard gives no rounding for these. They are rounded to the nearest 1,000. |
| 2 | Queue tables | The standard asks for one threshold, from dead rows, for both vacuum and analyze. Inserts also count toward analyze, so analyze runs about every 9 minutes on instrument\_queue and 8 on notify\_outbox. |
| 3 | max\_worker\_processes | The only setting here that is neither in the standard nor carried over. See Calculation, Parallel query. |
| 4 | WAL measurements | db01 checkpoints far more often than db02 will, and each checkpoint adds WAL. db02 should write less for the same work, so the WAL sizes lean to the safe side. |
| 5 | Left to the packaged postgresql.conf | These are set on db01 by the Ubuntu package or when the cluster was created. They describe the host, so they are not in our file: data\_directory, hba\_file, ident\_file, external\_pid\_file, cluster\_name, unix\_socket\_directories, dynamic\_shared\_memory\_type, DateStyle, lc\_messages, lc\_monetary, … |
| How it was tested |   |   |
| 1 | Settings file | Loaded on PostgreSQL 16.15 with 30GB of shared\_buffers. Every line was accepted. huge\_pages = on was not tested with real pages, because the test machine is too small; step 3 of the install order covers that. |
| 2 | Script | Run twice against an empty copy of the 32 tables and the login roles. Both runs gave the same result, and the fillfactor settings were kept. |

**Sheet: Calculation**

| Calculation |   |   |   |   |
|---|---|---|---|---|
| Yellow cells are inputs: measurements, and figures fixed by the standard. Everything else is a formula. Green cells feed the Parameters sheet. |   |   |   |   |
| Host | Value |   | Unit | Where it comes from |
| Memory total | 125 |   | GB | free -h, db02\_hostinfo.txt |
| Physical cores | 16 |   |   | lscpu: 1 socket x 16 cores. The 32 is threads and is not used |
| WAL volume | 200 |   | GB | lsblk: /pgwal on md2 |
| 8 kB random write rate, data volume | 201000 |   | IOPS | fio rw8k on md1 |
| Huge page size | 2048 |   | kB | /proc/meminfo |
| Connections (S2) | Value |   | Unit | Where it comes from |
| Sum of live pool ceilings | 112 |   |   | Connections sheet |
| Headroom | 0.2 |   |   | S2 |
| superuser\_reserved\_connections | 5 |   |   | S2 |
| Pools + headroom + reserved | 139.4 |   |   |   |
| max\_connections | 140 |   |   | Rounded up to the next 10 |
| Parallel query (S5) | Value |   | Unit | Where it comes from |
| max\_parallel\_workers | 8 |   |   | One for every two physical cores |
| max\_worker\_processes | 10 |   |   | Not in the standard. The stock 8 is shared with a built-in background process, which would leave 7 parallel workers. 1 for that, 1 spare |
| Per query, reporting roles | 4 |   |   | S5: at most 4 |
| max\_parallel\_maintenance\_workers | 4 |   |   | S5: at most 4 |
| Autovacuum, server-wide (S6) | Value |   | Unit | Where it comes from |
| Vacuum threshold | 500 |   | rows | S6 |
| Vacuum scale factor | 0.02 |   |   | S6 |
| Analyze threshold | 250 |   | rows | S6 |
| Analyze scale factor | 0.01 |   |   | S6 |
| Most dead rows before vacuum | 500000 |   | rows | S6 |
| Most changed rows before analyze | 250000 |   | rows | S6 |
| Live rows at which the server-wide rule passes the limit | 24975000 |   | rows | The analyze limit is reached at the same size |
| autovacuum\_max\_workers | 4 |   |   | One for every four physical cores |
| Largest trigger point on the server | 500000 |   | rows | Tables sheet, column G |
| Dead row list at that point | 2.861 |   | MB | PostgreSQL 16 keeps 6 bytes for each dead row |
| Least allowed | 256 |   | MB | S6 |
| autovacuum\_work\_mem | 256 |   | MB | The floor decides it |
| Cost delay | 2 |   | ms | S6 |
| Share of the write rate | 0.1 |   |   | S6 |
| Cost of dirtying one page | 20 |   |   | vacuum\_cost\_page\_dirty, stock value on both servers |
| Pages a second allowed | 20100 |   | pages/s |   |
| Cost limit before rounding | 804 |   |   | Pages a second x cost, spread over 500 rounds a second. The limit is shared by all workers, so it is not multiplied by 4 |
| autovacuum\_vacuum\_cost\_limit | 800 |   |   | To the nearest 50 |
| Memory (S3) | As issued | If Jasper is counted | Unit | Where it comes from |
| Taken off for the system and other software | 4 | 13 | GB | S3 fixes this at 4 GB. The second column is 4 for the system + 8 for Jasper + 1 for the small services. See Notes, 1 |
| PostgreSQL memory | 121 | 112 | GB |   |
| shared\_buffers | 30 | 28 | GB | 25 percent, rounded down |
| File cache floor | 48.4 | 44.8 | GB | 40 percent |
| effective\_cache\_size | 78 | 72 | GB | shared\_buffers + floor, rounded down |
| maintenance\_work\_mem | 2 | 2 | GB | S3, host has 64 GB or more |
| Maintenance share | 5 | 5 | GB | Two maintenance sessions + every autovacuum worker |
| Query memory available | 37.6 | 34.2 | GB | Everything that remains |
| hash\_mem\_multiplier | 2 | 2 |   | S3: left at 2.0 |
| work\_mem, OLTP and admin | 16 | 16 | MB | Temp files sheet |
| work\_mem, reporting roles | 256 | 256 | MB | Temp files sheet |
| Worst case, OLTP and admin | 6 | 6 | GB | 96 connections x 2 steps x work\_mem x 2.0 |
| Worst case, reporting | 24 | 24 | GB | 16 connections + 8 parallel workers, x 2 steps x work\_mem x 2.0 |
| Worst case, total | 30 | 30 | GB |   |
| Fits? | Yes, 7.6 GB spare | Yes, 4.2 GB spare |   | The standard requires this |
| Really needed by the system and other software | 13 | 13 | GB | Jasper's docker limit is 8 GB; Homer puts the small services at 1 GB |
| File cache left if everything peaks at once | 47 | 49 | GB | Total - shared\_buffers - maintenance - queries - system and other software. Compare with the floor above |
| Huge pages | As issued | If Jasper is counted | Unit | Where it comes from |
| Pages for shared\_buffers | 15360 | 14336 | pages |   |
| Pages for everything else in shared memory | 340 | 320 | pages | Measured: PostgreSQL 16 was run with this .conf and asked for shared\_memory\_size\_in\_huge\_pages. 28GB gave 14,656 and 30GB gave 15,700. The same test on db01's settings gives 2,116, which is what db01 reports |
| Pages PostgreSQL asks for | 15700 | 14656 | pages |   |

… (27 more rows in the original file)

**Sheet: Connections**

| Connections |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From Joe Choi's list, updated 6 March 2026. Pool sizes do not change with the move. Only connections that PostgreSQL itself sees are counted. |   |   |   |   |   |   |   |
| # | Client | Login role | Goes through | Type | Pool ceiling | Peak seen | Counted? |
| 1 | LIMS web app | lims\_app | direct, HikariCP | OLTP | 30 | 22 | Yes |
| 2 | LIMS background workers | lims\_app | direct, HikariCP | OLTP | 10 | 10 | Yes |
| 3 | Instrument loader | instr\_loader | direct | OLTP | 14 | 14 | Yes |
| 4 | Producer portal | portal | pgBouncer, transaction mode | OLTP | 24 | 17 | Yes, at 24. The 600 is the browser side of pgBouncer |
| 5 | Field tablet sync | field\_sync | pgBouncer, transaction mode | OLTP | 10 | 6 | Yes, at 10. The 80 is the tablet side of pgBouncer |
| 6 | Billing export to Sage | billing\_if | direct | OLTP | 2 | 2 | Yes |
| 7 | Report scheduler (Jasper) | report\_svc | direct | Reporting | 8 | 8 | Yes |
| 8 | Metabase | bi\_reader | direct | Reporting | 8 | 5 | Yes |
| 9 | Admin logins | named users | direct | Admin | 3 | 2 | Yes |
| 10 | Monitoring | monitor | direct | Admin | 1 | 1 | Yes |
| 11 | pgBackRest | backup | local socket | Admin | 1 | 1 | Yes |
| 12 | Standby (old db01) | replicator | streaming, slot db01\_slot | Replication |   |   | No. Uses a WAL sender, not a normal connection |
| 13 | PalmSync | palmsync | - | Retired |   |   | No. Switched off October 2025, login dropped |
| 14 | Nightly cron SQL jobs | jobs | local socket | Admin | 1 | 1 | Yes |
|   | Total |   |   |   | 112 | 89 |   |
|   | of which Reporting |   |   |   | 16 |   |   |
|   | of which OLTP and Admin |   |   |   | 96 |   |   |

**Sheet: Temp files**

| Temp files and work\_mem |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| db01\_tempfiles log, 21 February to 6 March 2026 (14 days, 398 temp files). A statement counts toward work\_mem only if it ran on every one of the 14 days. |   |   |   |   |   |   |   |
| Role | Statement | Files | Days seen | Largest file (bytes) | Largest (MB) | Group | Counts? |
| report\_svc | Herd SCC list: cow\_test\_day with lactation, by herd and SCC | 28 | 14 | 101605376 | 96.8984 | Reporting | Daily |
| bi\_reader | Weekly results by instrument: sample\_result | 50 | 14 | 85090304 | 81.1484 | Reporting | Daily |
| bi\_reader | Sample events: sample\_event by sample and time | 25 | 14 | 61890560 | 59.0234 | Reporting | Daily |
| report\_svc | Cow test-day listing: cow\_test\_day with lactation, by herd, pen, ear tag | 93 | 14 | 45678592 | 43.5625 | Reporting | Daily |
| report\_svc | Weekly cow\_test\_day extract, by date and herd (Sundays) | 2 | 2 | 432283648 | 412.258 | Reporting | May spill |
| report\_svc | Monthly genetics extract: cow\_test\_day with cow and lactation (1 March) | 1 | 1 | 2006335488 | 1913.39 | Reporting | May spill |
| lims\_app | Worklist: milk\_sample with herd | 81 | 14 | 6217728 | 5.9297 | OLTP | Daily |
| portal | Producer portal cow history: cow\_test\_day with cow | 55 | 14 | 5865472 | 5.5938 | OLTP | Daily |
| instr\_loader | Instrument load into sample\_result | 38 | 14 | 5537792 | 5.2812 | OLTP | Daily |
| field\_sync | Tablet cow list: cow with lactation | 22 | 14 | 5120000 | 4.8828 | OLTP | Daily |
| billing\_if | Monthly billing export: invoice\_line with invoice | 3 | 2 | 62513152 | 59.6172 | OLTP | May spill |
|   | Days in the log |   | 14 |   |   |   |   |
|   | Memory needed per byte on disk for an in-memory sort (S3) |   | 2.5 |   |   |   |   |
| Group |   |   |   | Largest daily (MB) | x 2.5 (MB) | work\_mem (MB) |   |
| OLTP | OLTP and admin logins: the server value |   |   | 5.9297 | 14.8242 | 16 |   |
| Reporting | report\_svc and bi\_reader: set on the role |   |   | 96.8984 | 242.246 | 256 |   |

**Sheet: Tables**

| Table activity and autovacuum triggers |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| db01\_table\_stats.csv, 6 December 2025 to 7 March 2026. Tables marked "own" pass the vacuum limit under the server-wide rule and get fixed thresholds. |   |   |   |   |   |   |   |   |   |
| The insert threshold is the weekly average to the nearest 1,000. Dead rows made = updated + deleted. db01 bears that out: instrument\_queue was vacuumed 20,712 times, once for every 672 updates and deletes, against a db01 trigger of 625. |   |   |   |   |   |   |   |   |   |
| Table | Live rows | Inserted | Updated | Deleted | Server-wide vacuum trigger | Trigger as set | Rule | Inserts a week | Insert threshold |
| sample\_result | 311846210 | 8214377 | 238914 | 11206 | 6,237,424.20 | 500000 | own | 631875 | 632000 |
| audit\_log | 96417308 | 7906542 | 0 | 0 | 1,928,846.16 | 500000 | own | 608196 | 608000 |
| sample\_event | 148203955 | 5391120 | 0 | 0 | 2,964,579.10 | 500000 | own | 414702 | 415000 |
| milk\_sample | 52388140 | 1369063 | 4107311 | 2914 | 1,048,262.80 | 500000 | own | 105313 | 105000 |
| cow\_test\_day | 51902877 | 1362448 | 2731095 | 1877 | 1,038,557.54 | 500000 | own | 104804 | 105000 |
| lactation | 14622815 | 187340 | 41386902 | 2051 | 292956 | 292956 | server | 14410.8 |   |
| invoice\_line | 26310492 | 1014936 | 40218 | 3310 | 526710 | 500000 | own | 78072 | 78000 |
| cow | 6218449 | 171226 | 5207744 | 9318 | 124869 | 124869 | server | 13171.2 |   |
| preg\_test | 7903114 | 246710 | 493066 | 512 | 158562 | 158562 | server | 18977.7 |   |
| calibration\_point | 9814276 | 318500 | 0 | 0 | 196786 | 196786 | server | 24500 |   |
| bulk\_tank\_test | 3317052 | 118604 | 121870 | 96 | 66841 | 66841 | server | 9123.38 |   |
| cow\_rank | 1712036 | 0 | 10268840 | 0 | 34740.7 | 34740.7 | server | 0 |   |
| invoice | 1104277 | 40163 | 120571 | 88 | 22585.5 | 22585.5 | server | 3089.46 |   |
| report\_job | 642818 | 188420 | 564930 | 176033 | 13356.4 | 13356.4 | server | 14493.8 |   |
| sample\_rerun | 1188350 | 36417 | 71992 | 0 | 24267 | 24267 | server | 2801.31 |   |
| report\_file | 598106 | 181977 | 0 | 168240 | 12462.1 | 12462.1 | server | 13998.2 |   |
| sync\_session | 304118 | 96811 | 289702 | 91377 | 6582.36 | 6582.36 | server | 7447 |   |
| calibration\_run | 411906 | 13104 | 26190 | 0 | 8738.12 | 8738.12 | server | 1008 |   |
| herd\_note | 86213 | 2108 | 611 | 40 | 2224.26 | 2224.26 | server | 162.154 |   |
| portal\_login | 211490 | 68204 | 0 | 66013 | 4729.8 | 4729.8 | server | 5246.46 |   |
| reagent\_lot | 9122 | 301 | 1940 | 0 | 682.44 | 682.44 | server | 23.1538 |   |
| instrument\_queue | 2874 | 1387116 | 12528402 | 1387290 | 557.48 | 1500 | queue | 106701 |   |
| pickup\_route\_stop | 6077 | 84 | 2211 | 31 | 621.54 | 621.54 | server | 6.4615 |   |
| herd | 1284 | 6 | 91870 | 0 | 525.68 | 525.68 | server | 0.4615 |   |
| producer | 1102 | 5 | 4416 | 0 | 522.04 | 522.04 | server | 0.3846 |   |
| notify\_outbox | 812 | 583174 | 1166290 | 583201 | 516.24 | 190 | queue | 44859.5 |   |
| app\_user | 171 | 3 | 60277 | 1 | 503.42 | 503.42 | server | 0.2308 |   |
| price\_schedule | 446 | 22 | 9 | 0 | 508.92 | 508.92 | server | 1.6923 |   |
| instrument | 14 | 0 | 117936 | 0 | 500.28 | 500.28 | server | 0 |   |
| lab\_employee | 58 | 2 | 14 | 1 | 501.16 | 501.16 | server | 0.1538 |   |
| component\_code | 11 | 0 | 0 | 0 | 500.22 | 500.22 | server | 0 |   |
| stg\_instrument\_import | 0 | 1391044 | 0 | 0 | 500 | 500 | server | 107003 |   |

**Sheet: WAL**

| WAL generated on db01 |   |   |   |   |   |
|---|---|---|---|---|---|
| db01\_wal\_snapshots.csv, 21 February to 7 March 2026. Only the first rows print. GB here means 1,024 MB, as PostgreSQL counts it. |   |   |   |   |   |
| Busiest 15 minutes (GB) |   | 5.8037 | Month end, 1 March. Two snapshots are missing |   |   |
| ending at |   | 2026-03-01 03:00 | on the evening of 25 February. It was a quiet |   |   |
| Busiest 4 hours (GB) |   | 45.6276 | night and windows that cross the gap are blank. |   |   |
| ending at |   | 2026-03-01 04:45 |   |   |   |
| Snapshot (PST) | WAL position | Position in bytes | Minutes since last | GB since last | GB in last 4 hours |
| 2026-02-21 | 2E7/4A1C0D38 | 3192404053304 |   |   |   |
| 2026-02-21 00:15 | 2E7/4E6F8328 | 3192476631848 | 15 | 0.0676 |   |
| 2026-02-21 00:30 | 2E7/51307CD8 | 3192522833112 | 15 | 0.043 |   |
| 2026-02-21 00:45 | 2E7/554435B8 | 3192591234488 | 15 | 0.0637 |   |
| 2026-02-21 01:00 | 2E7/57942060 | 3192630026336 | 15 | 0.0361 |   |
| 2026-02-21 01:15 | 2E7/5BA4E390 | 3192698233744 | 15 | 0.0635 |   |
| 2026-02-21 01:30 | 2E7/DEC78200 | 3194898317824 | 15 | 2.049 |   |
| 2026-02-21 01:45 | 2E8/674530D0 | 3197188255952 | 15 | 2.1327 |   |
| 2026-02-21 02:00 | 2E8/E5F2B378 | 3199313556344 | 15 | 1.9793 |   |
| 2026-02-21 02:15 | 2E9/64642498 | 3201434920088 | 15 | 1.9757 |   |
| 2026-02-21 02:30 | 2E9/BFEC6438 | 3202970575928 | 15 | 1.4302 |   |
| 2026-02-21 02:45 | 2EA/20751260 | 3204590146144 | 15 | 1.5083 |   |
| 2026-02-21 03:00 | 2EA/A027DFB8 | 3206732570552 | 15 | 1.9953 |   |
| 2026-02-21 03:15 | 2EB/27BA06D0 | 3209007072976 | 15 | 2.1183 |   |
| 2026-02-21 03:30 | 2EB/492FA938 | 3209568430392 | 15 | 0.5228 |   |
| 2026-02-21 03:45 | 2EB/6E3F9760 | 3210190231392 | 15 | 0.5791 |   |
| 2026-02-21 04:00 | 2EB/91811ED8 | 3210781728472 | 15 | 0.5509 | 17.1155 |
| 2026-02-21 04:15 | 2EB/95DD5A88 | 3210854881928 | 15 | 0.0681 | 17.1161 |
| 2026-02-21 04:30 | 2EB/98BD9D28 | 3210903133480 | 15 | 0.0449 | 17.118 |
| 2026-02-21 04:45 | 2EB/9B8F89B0 | 3210950445488 | 15 | 0.0441 | 17.0983 |
| 2026-02-21 05:00 | 2EB/9F254670 | 3211010590320 | 15 | 0.056 | 17.1182 |
| 2026-02-21 05:15 | 2EB/AC36E698 | 3211229849240 | 15 | 0.2042 | 17.2589 |
| 2026-02-21 05:30 | 2EB/B629DFB0 | 3211396767664 | 15 | 0.1555 | 15.3654 |
| 2026-02-21 05:45 | 2EB/C19478D0 | 3211588303056 | 15 | 0.1784 | 13.4111 |
| 2026-02-21 06:00 | 2EB/D179DE70 | 3211854995056 | 15 | 0.2484 | 11.6801 |
| 2026-02-21 06:15 | 2EB/DC054F58 | 3212031905624 | 15 | 0.1648 | 9.8692 |
| 2026-02-21 06:30 | 2EB/E755DFF8 | 3212221734904 | 15 | 0.1768 | 8.6158 |
| 2026-02-21 06:45 | 2EB/F41B63D0 | 3212436005840 | 15 | 0.1996 | 7.307 |
| 2026-02-21 07:00 | 2EC/417ADE0 | 3212704198112 | 15 | 0.2498 | 5.5615 |
| 2026-02-21 07:15 | 2EC/148DA510 | 3212980364560 | 15 | 0.2572 | 3.7004 |
| 2026-02-21 07:30 | 2EC/256CE7B0 | 3213263431600 | 15 | 0.2636 | 3.4412 |
| 2026-02-21 07:45 | 2EC/30C87F60 | 3213453983584 | 15 | 0.1775 | 3.0396 |
| 2026-02-21 08:00 | 2EC/3C83B168 | 3213650801000 | 15 | 0.1833 | 2.672 |
| 2026-02-21 08:15 | 2EC/487970A8 | 3213851455656 | 15 | 0.1869 | 2.7908 |
| 2026-02-21 08:30 | 2EC/579B8618 | 3214105347608 | 15 | 0.2365 | 2.9823 |
| 2026-02-21 08:45 | 2EC/650B08F8 | 3214330759416 | 15 | 0.2099 | 3.1482 |
| 2026-02-21 09:00 | 2EC/6F3FA8B0 | 3214501980336 | 15 | 0.1595 | 3.2516 |
| 2026-02-21 09:15 | 2EC/7CEF39E0 | 3214731590112 | 15 | 0.2138 | 3.2613 |
| 2026-02-21 09:30 | 2EC/8CD69428 | 3214998410280 | 15 | 0.2485 | 3.3543 |
| 2026-02-21 09:45 | 2EC/9725DFE0 | 3215171379168 | 15 | 0.1611 | 3.337 |
| 2026-02-21 10:00 | 2EC/A56C3470 | 3215410869360 | 15 | 0.223 | 3.3117 |
| 2026-02-21 10:15 | 2EC/B2C69A58 | 3215634897496 | 15 | 0.2086 | 3.3555 |
| 2026-02-21 10:30 | 2EC/BFE06B98 | 3215854693272 | 15 | 0.2047 | 3.3835 |
| 2026-02-21 10:45 | 2EC/CADCF350 | 3216039015248 | 15 | 0.1717 | 3.3556 |
| 2026-02-21 11:00 | 2EC/D8DB4E50 | 3216273788496 | 15 | 0.2186 | 3.3244 |
| 2026-02-21 11:15 | 2EC/E5D1ACF0 | 3216491261168 | 15 | 0.2025 | 3.2698 |
| 2026-02-21 11:30 | 2EC/EE8AAA48 | 3216637602376 | 15 | 0.1363 | 3.1424 |
| 2026-02-21 11:45 | 2EC/FCAD9750 | 3216874772304 | 15 | 0.2209 | 3.1859 |
| 2026-02-21 12:00 | 2ED/6BC6E70 | 3217043517040 | 15 | 0.1572 | 3.1597 |
| 2026-02-21 12:15 | 2ED/12171EB8 | 3217234009784 | 15 | 0.1774 | 3.1502 |
| 2026-02-21 12:30 | 2ED/1C4747A8 | 3217404938152 | 15 | 0.1592 | 3.073 |
| 2026-02-21 12:45 | 2ED/28D3CA60 | 3217615473248 | 15 | 0.1961 | 3.0591 |
| 2026-02-21 13:00 | 2ED/30564860 | 3217741465696 | 15 | 0.1173 | 3.017 |

… (1,290 more rows in the original file)

## db02\_role\_table\_settings.sql

[Open the file](output/db02_role_table_settings.sql) · SQL code, 5 KB

```
-- =============================================================================
-- db02_role_table_settings.sql    krh-db02, database herdlab, PostgreSQL 16
--
-- Role and table settings under IT-DB-04 rev 3. The arithmetic for every value
-- is in db02_parameter_sheet.xlsx.
--
-- Run AFTER the restore, as postgres on db02:
--     sudo -u postgres psql -f db02_role_table_settings.sql
--
-- Safe to run again: every statement sets a value, none adds to one. It all goes
-- in as one transaction, so if anything fails, nothing has changed. No restart.
-- The fillfactor settings already on some tables are left as they are.
-- =============================================================================

\set ON_ERROR_STOP on
\connect herdlab

BEGIN;
SET LOCAL lock_timeout = '60s';


-- --- Reporting roles (S3, S5) ------------------------------------------------
-- Largest daily temp file 96.9 MB x 2.5 = 242 MB, so 256MB.
-- Everyone else uses the server values: work_mem 16MB, no parallel query.
-- Sessions that are already open keep the old values until they reconnect.

ALTER ROLE report_svc SET work_mem = '256MB';
ALTER ROLE report_svc SET max_parallel_workers_per_gather = 4;

ALTER ROLE bi_reader  SET work_mem = '256MB';
ALTER ROLE bi_reader  SET max_parallel_workers_per_gather = 4;


-- --- Big tables (S6) ---------------------------------------------------------
-- The six tables that would pass 500,000 dead rows under the server-wide rule
-- (more than 24,975,000 live rows). The insert threshold is the average week's
-- inserts, to the nearest 1,000.

ALTER TABLE lab.sample_result SET (
    autovacuum_vacuum_threshold           = 500000,
    autovacuum_vacuum_scale_factor        = 0,
    autovacuum_analyze_threshold          = 250000,
    autovacuum_analyze_scale_factor       = 0,
    autovacuum_vacuum_insert_threshold    = 632000,
    autovacuum_vacuum_insert_scale_factor = 0
);

ALTER TABLE lab.sample_event SET (
    autovacuum_vacuum_threshold           = 500000,
    autovacuum_vacuum_scale_factor        = 0,
    autovacuum_analyze_threshold          = 250000,
    autovacuum_analyze_scale_factor       = 0,
    autovacuum_vacuum_insert_threshold    = 415000,
    autovacuum_vacuum_insert_scale_factor = 0
);

ALTER TABLE lab.audit_log SET (
    autovacuum_vacuum_threshold           = 500000,
    autovacuum_vacuum_scale_factor        = 0,
    autovacuum_analyze_threshold          = 250000,
    autovacuum_analyze_scale_factor       = 0,
    autovacuum_vacuum_insert_threshold    = 608000,
    autovacuum_vacuum_insert_scale_factor = 0
);

ALTER TABLE lab.milk_sample SET (
    autovacuum_vacuum_threshold           = 500000,
    autovacuum_vacuum_scale_factor        = 0,
    autovacuum_analyze_threshold          = 250000,
    autovacuum_analyze_scale_factor       = 0,
    autovacuum_vacuum_insert_threshold    = 105000,
    autovacuum_vacuum_insert_scale_factor = 0
);

ALTER TABLE lab.cow_test_day SET (
    autovacuum_vacuum_threshold           = 500000,
    autovacuum_vacuum_scale_factor        = 0,
    autovacuum_analyze_threshold          = 250000,
    autovacuum_analyze_scale_factor       = 0,
    autovacuum_vacuum_insert_threshold    = 105000,
    autovacuum_vacuum_insert_scale_factor = 0
);

ALTER TABLE lab.invoice_line SET (
    autovacuum_vacuum_threshold           = 500000,
    autovacuum_vacuum_scale_factor        = 0,
    autovacuum_analyze_threshold          = 250000,
    autovacuum_analyze_scale_factor       = 0,
    autovacuum_vacuum_insert_threshold    = 78000,
    autovacuum_vacuum_insert_scale_factor = 0
);


-- --- Queue tables (S6) -------------------------------------------------------
-- The dead rows each one makes in 10 minutes of lab hours, to two figures.

ALTER TABLE lab.instrument_queue SET (
    autovacuum_vacuum_threshold     = 1500,
    autovacuum_vacuum_scale_factor  = 0,
    autovacuum_analyze_threshold    = 1500,
    autovacuum_analyze_scale_factor = 0
);

ALTER TABLE lab.notify_outbox SET (
    autovacuum_vacuum_threshold     = 190,
    autovacuum_vacuum_scale_factor  = 0,
    autovacuum_analyze_threshold    = 190,
    autovacuum_analyze_scale_factor = 0
);

COMMIT;


-- --- Show what is now in place -----------------------------------------------
-- Role settings: expect 2 rows, report_svc and bi_reader, and nothing else.
-- Any other row came across from db01 in the restore and overrides the .conf.

\echo
\echo 'Role settings (expect report_svc and bi_reader only):'
SELECT coalesce(r.rolname, '(all roles)')     AS role,
       coalesce(d.datname, '(all databases)') AS database,
       array_to_string(s.setconfig, ', ')     AS settings
FROM   pg_db_role_setting s
LEFT   JOIN pg_roles    r ON r.oid = s.setrole
LEFT   JOIN pg_database d ON d.oid = s.setdatabase
ORDER  BY 1, 2;

\echo 'Table autovacuum settings (expect 8 tables):'
SELECT c.oid::regclass AS table_name,
       max(o.option_value) FILTER (WHERE o.option_name = 'autovacuum_vacuum_threshold')        AS vacuum_at,
       max(o.option_value) FILTER (WHERE o.option_name = 'autovacuum_analyze_threshold')       AS analyze_at,
       max(o.option_value) FILTER (WHERE o.option_name = 'autovacuum_vacuum_insert_threshold') AS insert_vacuum_at,
       max(o.option_value) FILTER (WHERE o.option_name = 'fillfactor')                         AS fillfactor
FROM   pg_class c
CROSS  JOIN LATERAL pg_options_to_table(c.reloptions) o
WHERE  c.relkind = 'r'
GROUP  BY c.oid
HAVING bool_or(o.option_name LIKE 'autovacuum%')
ORDER  BY c.reltuples DESC, 1;
```
