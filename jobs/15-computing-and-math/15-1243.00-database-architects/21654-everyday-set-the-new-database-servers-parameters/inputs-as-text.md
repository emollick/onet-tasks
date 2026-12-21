# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT-DB-04\_PostgreSQL\_Parameter\_Standard\_rev3.docx

[Open the file](inputs/IT-DB-04_PostgreSQL_Parameter_Standard_rev3.docx) · Word document, 40 KB

| Document    | IT-DB-04, revision 3                                     |
|-------------|----------------------------------------------------------|
| Effective   | 11 August 2025                                           |
| Written by  | Bruce Tucker, contract DBA                               |
| Approved by | Anna Hollis, Lab Systems Manager                         |
| Applies to  | Every production PostgreSQL server, version 14 and later |

#### 1. How we set parameters

Values are worked out from the host and from our own measurements, then written down. They are worked out again whenever the hardware changes, or when a limit in this document is being hit.

- Server settings go in one file, conf.d/20-krh-params.conf. We do not use ALTER SYSTEM, and we leave the packaged postgresql.conf alone.

- Role and table settings go in one SQL script that can be run again without harm.

- Every value we set has a line on the parameter sheet: parameter, scope, old value, new value, how it was worked out, and whether it needs a restart or a reload. The sheet is an Excel workbook with the arithmetic live in the cells, so the next person can change an input and see what moves.

- A setting that carries over from the old server unchanged still goes in the file. Settings left at the PostgreSQL default do not need a line.

#### 2. Connections

max_connections covers the sum of the pool ceilings of every live client, plus 20 percent, plus superuser_reserved_connections (we keep 5). Round up to the next 10.

#### 3. Memory

Start from the total that free reports. Take off 4 GB for the operating system and whatever else runs on the host. What is left is the PostgreSQL memory, and it is divided like this:

| **Share**        | **Rule**                                                                                                                                                   |
|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| shared_buffers   | 25 percent, rounded down to a whole GB. Use huge pages on any host with 64 GB or more.                                                                     |
| File cache floor | 40 percent stays free for the kernel file cache. effective_cache_size is shared_buffers plus this floor, rounded down to a whole GB.                       |
| Maintenance      | maintenance_work_mem is 2 GB on hosts with 64 GB or more, and we allow for two such sessions at once. Add autovacuum_work_mem for every autovacuum worker. |
| Query memory     | Everything that remains. The worst case below has to fit inside it.                                                                                        |

Worst case for query memory: processes x 2 sort or hash steps x work_mem x hash_mem_multiplier (we leave that at 2.0). Processes means every connection at its pool ceiling. Parallel workers count as extra reporting processes.

work_mem is set at two levels. The server value serves OLTP and admin logins, and reporting roles get their own. For each, take the largest temp file written by any statement that runs every day. An in-memory sort needs about 2.5 times the size of its file on disk. Round up to the next power of two in MB. Weekly and monthly jobs are allowed to spill.

#### 4. WAL and checkpoints

- checkpoint_timeout is 15 minutes, checkpoint_completion_target 0.9.

- Checkpoints should start on the clock, never because WAL ran out. Size max_wal_size for the busiest 15 minutes on record plus 25 percent, allowing for the point at which PostgreSQL really starts a WAL-driven checkpoint. Round up to the next 4 GB. min_wal_size is a quarter of max_wal_size.

- A standby that uses a slot must be able to drop out for 4 hours in our busiest stretch and still catch up. Cap the slot at that much WAL, rounded up to the next 4 GB.

- max_wal_size and the slot cap together stay under half of the WAL volume.

- synchronous_commit stays on. Test results are records of account.

#### 5. Parallel query

One parallel worker for every two physical cores, at most 4 for one query, and at most 4 for one maintenance command. Parallel query is for the reporting roles. The server default is 0, so OLTP statements never use it.

#### 6. Autovacuum

- Server-wide, vacuum starts at 500 dead rows plus 2 percent of the table, and analyze at 250 changed rows plus 1 percent.

- No table gathers more than 500,000 dead rows before vacuum starts, or 250,000 changed rows before analyze. Any table big enough to pass the vacuum limit under the server-wide rule gets fixed thresholds of its own, with the scale factors at 0.

- Those same tables are also vacuumed on inserts about once a week, so that index-only scans keep working. Set a fixed insert threshold from the average weekly inserts.

- The two queue tables, instrument_queue and notify_outbox, are vacuumed and analyzed about every 10 minutes during lab hours (5 am to 10 pm, seven days). Set a fixed threshold from the dead rows they make, rounded to two figures. Treat all of their traffic as falling in lab hours.

- One autovacuum worker for every four physical cores. autovacuum_work_mem must hold the dead row list at the largest trigger point on the server, and is never under 256 MB.

- Leave autovacuum_vacuum_cost_delay at 2 ms. Set the cost limit so that all workers together can dirty pages at no more than 10 percent of the measured 8 kB random write rate of the data volume. Round to the nearest 50.

#### 7. Planner and disk

Planner costs and effective_io_concurrency follow the type of storage the data volume is on. Take the figures from the PostgreSQL manual and common practice, and note the reason on the sheet.

#### 8. Fixed house values

These are the same on every server and are not calculated.

| **Parameter**                       | **Value**           |
|-------------------------------------|---------------------|
| shared_preload_libraries            | pg_stat_statements  |
| track_io_timing                     | on                  |
| log_checkpoints                     | on                  |
| log_lock_waits                      | on                  |
| log_temp_files                      | 10 MB               |
| log_autovacuum_min_duration         | 1 min               |
| log_min_duration_statement          | 1 s                 |
| idle_in_transaction_session_timeout | 10 min              |
| password_encryption                 | scram-sha-256       |
| timezone, log_timezone              | America/Los_Angeles |

#### Revision history

| **Rev** | **Date**    | **By**    | **Change**                                                      |
|---------|-------------|-----------|-----------------------------------------------------------------|
| 1       | 3 Oct 2022  | B. Tucker | First issue                                                     |
| 2       | 19 Feb 2024 | B. Tucker | Added parallel query and the queue tables                       |
| 3       | 11 Aug 2025 | B. Tucker | Slot cap added for standby servers. Autovacuum limits rewritten |

## db01\_pg\_settings.csv

[Open the file](inputs/db01_pg_settings.csv) · CSV table, 30 KB

| name | setting | unit | category | context | source | boot\_val |
|---|---|---|---|---|---|---|
| DateStyle | ISO, MDY |   | Client Connection Defaults / Locale and Formatting | user | configuration file | ISO, MDY |
| IntervalStyle | postgres |   | Client Connection Defaults / Locale and Formatting | user | default | postgres |
| TimeZone | America/Los\_Angeles |   | Client Connection Defaults / Locale and Formatting | user | configuration file | GMT |
| allow\_in\_place\_tablespaces | off |   | Developer Options | superuser | default | off |
| allow\_system\_table\_mods | off |   | Developer Options | superuser | default | off |
| application\_name | psql |   | Reporting and Logging / What to Log | user | client |   |
| archive\_cleanup\_command |   |   | Write-Ahead Log / Archive Recovery | sighup | default |   |
| archive\_command | pgbackrest --stanza=krhlab archive-push %p |   | Write-Ahead Log / Archiving | sighup | configuration file |   |
| archive\_library |   |   | Write-Ahead Log / Archiving | sighup | default |   |
| archive\_mode | on |   | Write-Ahead Log / Archiving | postmaster | configuration file | off |
| archive\_timeout | 0 | s | Write-Ahead Log / Archiving | sighup | default | 0 |
| array\_nulls | on |   | Version and Platform Compatibility / Previous PostgreSQL Versions | user | default | on |
| authentication\_timeout | 60 | s | Connections and Authentication / Authentication | sighup | default | 60 |
| autovacuum | on |   | Autovacuum | sighup | default | on |
| autovacuum\_analyze\_scale\_factor | 0.1 |   | Autovacuum | sighup | default | 0.1 |
| autovacuum\_analyze\_threshold | 50 |   | Autovacuum | sighup | default | 50 |
| autovacuum\_freeze\_max\_age | 200000000 |   | Autovacuum | postmaster | default | 200000000 |
| autovacuum\_max\_workers | 3 |   | Autovacuum | postmaster | default | 3 |
| autovacuum\_multixact\_freeze\_max\_age | 400000000 |   | Autovacuum | postmaster | default | 400000000 |
| autovacuum\_naptime | 60 | s | Autovacuum | sighup | default | 60 |
| autovacuum\_vacuum\_cost\_delay | 2 | ms | Autovacuum | sighup | default | 2 |
| autovacuum\_vacuum\_cost\_limit | -1 |   | Autovacuum | sighup | default | -1 |
| autovacuum\_vacuum\_insert\_scale\_factor | 0.2 |   | Autovacuum | sighup | default | 0.2 |
| autovacuum\_vacuum\_insert\_threshold | 1000 |   | Autovacuum | sighup | default | 1000 |
| autovacuum\_vacuum\_scale\_factor | 0.2 |   | Autovacuum | sighup | default | 0.2 |
| autovacuum\_vacuum\_threshold | 50 |   | Autovacuum | sighup | default | 50 |
| autovacuum\_work\_mem | -1 | kB | Resource Usage / Memory | sighup | default | -1 |
| backend\_flush\_after | 0 | 8kB | Resource Usage / Asynchronous Behavior | user | default | 0 |
| backslash\_quote | safe\_encoding |   | Version and Platform Compatibility / Previous PostgreSQL Versions | user | default | safe\_encoding |
| backtrace\_functions |   |   | Developer Options | superuser | default |   |
| bgwriter\_delay | 200 | ms | Resource Usage / Background Writer | sighup | default | 200 |
| bgwriter\_flush\_after | 64 | 8kB | Resource Usage / Background Writer | sighup | default | 64 |
| bgwriter\_lru\_maxpages | 100 |   | Resource Usage / Background Writer | sighup | default | 100 |
| bgwriter\_lru\_multiplier | 2 |   | Resource Usage / Background Writer | sighup | default | 2 |
| block\_size | 8192 |   | Preset Options | internal | default | 8192 |
| bonjour | off |   | Connections and Authentication / Connection Settings | postmaster | default | off |
| bonjour\_name |   |   | Connections and Authentication / Connection Settings | postmaster | default |   |
| bytea\_output | hex |   | Client Connection Defaults / Statement Behavior | user | default | hex |
| check\_function\_bodies | on |   | Client Connection Defaults / Statement Behavior | user | default | on |
| checkpoint\_completion\_target | 0.9 |   | Write-Ahead Log / Checkpoints | sighup | default | 0.9 |
| checkpoint\_flush\_after | 32 | 8kB | Write-Ahead Log / Checkpoints | sighup | default | 32 |
| checkpoint\_timeout | 300 | s | Write-Ahead Log / Checkpoints | sighup | default | 300 |
| checkpoint\_warning | 30 | s | Write-Ahead Log / Checkpoints | sighup | default | 30 |
| client\_connection\_check\_interval | 0 | ms | Connections and Authentication / TCP Settings | user | default | 0 |
| client\_encoding | UTF8 |   | Client Connection Defaults / Locale and Formatting | user | default | SQL\_ASCII |
| client\_min\_messages | notice |   | Client Connection Defaults / Statement Behavior | user | default | notice |
| cluster\_name | 16/main |   | Reporting and Logging / Process Title | postmaster | configuration file |   |
| commit\_delay | 0 |   | Write-Ahead Log / Settings | superuser | default | 0 |
| commit\_siblings | 5 |   | Write-Ahead Log / Settings | user | default | 5 |
| compute\_query\_id | auto |   | Statistics / Monitoring | superuser | default | auto |
| config\_file | /etc/postgresql/16/main/postgresql.conf |   | File Locations | postmaster | override |   |
| constraint\_exclusion | partition |   | Query Tuning / Other Planner Options | user | default | partition |
| cpu\_index\_tuple\_cost | 0.005 |   | Query Tuning / Planner Cost Constants | user | default | 0.005 |
| cpu\_operator\_cost | 0.0025 |   | Query Tuning / Planner Cost Constants | user | default | 0.0025 |
| cpu\_tuple\_cost | 0.01 |   | Query Tuning / Planner Cost Constants | user | default | 0.01 |
| createrole\_self\_grant |   |   | Client Connection Defaults / Statement Behavior | user | default |   |
| cursor\_tuple\_fraction | 0.1 |   | Query Tuning / Other Planner Options | user | default | 0.1 |
| data\_checksums | on |   | Preset Options | internal | default | off |
| data\_directory | /var/lib/postgresql/16/main |   | File Locations | postmaster | override |   |

… (310 more rows in the original file)

## db01\_table\_stats.csv

[Open the file](inputs/db01_table_stats.csv) · CSV table, 5 KB

| schemaname | relname | reloptions | n\_live\_tup | n\_dead\_tup | n\_tup\_ins | n\_tup\_upd | n\_tup\_del | n\_tup\_hot\_upd | last\_autovacuum | autovacuum\_count | last\_autoanalyze | autoanalyze\_count | heap\_bytes | index\_bytes | total\_bytes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lab | sample\_result |   | 311846210 | 250120 | 8214377 | 238914 | 11206 | 144559 |   | 0 |   | 0 | 22237806592 | 16216571904 | 38459940864 |
| lab | audit\_log |   | 96417308 | 0 | 7906542 | 0 | 0 | 0 |   | 0 |   | 0 | 21378113536 | 3107602432 | 24491065344 |
| lab | sample\_event |   | 148203955 | 0 | 5391120 | 0 | 0 | 0 |   | 0 |   | 0 | 12961964032 | 6627164160 | 19592372224 |
| lab | milk\_sample |   | 52388140 | 4110225 | 1369063 | 4107311 | 2914 | 2839017 |   | 0 | 2026-01-24 13:59:51-08 | 1 | 10517315584 | 6450487296 | 16970432512 |
| lab | cow\_test\_day |   | 51902877 | 2732972 | 1362448 | 2731095 | 1877 | 2200453 |   | 0 |   | 0 | 8833630208 | 4029882368 | 12865724416 |
| lab | lactation | {fillfactor=85} | 14622815 | 444371 | 187340 | 41386902 | 2051 | 37105554 | 2026-03-07 03:48:50-08 | 14 | 2026-03-06 18:22:01-08 | 28 | 4100268032 | 950812672 | 5052112896 |
| lab | invoice\_line |   | 26310492 | 43528 | 1014936 | 40218 | 3310 | 21513 |   | 0 |   | 0 | 3334045696 | 1571373056 | 4906254336 |
| lab | cow | {fillfactor=90} | 6218449 | 242102 | 171226 | 5207744 | 9318 | 4488911 | 2026-03-01 06:14:18-08 | 4 | 2026-03-02 07:10:12-08 | 8 | 1918500864 | 894386176 | 2813370368 |
| lab | preg\_test |   | 7903114 | 493578 | 246710 | 493066 | 512 | 326837 |   | 0 |   | 0 | 1224138752 | 676159488 | 1900609536 |
| lab | calibration\_point |   | 9814276 | 0 | 318500 | 0 | 0 | 0 |   | 0 |   | 0 | 653910016 | 394600448 | 1048674304 |
| lab | bulk\_tank\_test |   | 3317052 | 121966 | 118604 | 121870 | 96 | 77389 |   | 0 |   | 0 | 537182208 | 259244032 | 796565504 |
| lab | cow\_rank |   | 1712036 | 337581 | 0 | 10268840 | 0 | 0 | 2026-03-05 16:50:19-08 | 29 | 2026-03-07 03:42:00-08 | 59 | 241737728 | 113721344 | 355524608 |
| lab | invoice |   | 1104277 | 120659 | 40163 | 120571 | 88 | 87357 |   | 0 | 2026-03-01 22:47:17-08 | 1 | 240615424 | 101138432 | 341819392 |
| lab | report\_job |   | 642818 | 97895 | 188420 | 564930 | 176033 | 442139 | 2026-02-25 05:44:31-08 | 5 | 2026-03-04 16:15:04-08 | 14 | 170188800 | 68689920 | 238927872 |
| lab | sample\_rerun |   | 1188350 | 71992 | 36417 | 71992 | 0 | 49724 |   | 0 |   | 0 | 122527744 | 74555392 | 197115904 |
| lab | report\_file |   | 598106 | 48568 | 181977 | 0 | 168240 | 0 | 2026-03-05 04:21:52-08 | 1 | 2026-03-07 04:04:02-08 | 5 | 112623616 | 44621824 | 157278208 |
| lab | sync\_session |   | 304118 | 15837 | 96811 | 289702 | 91377 | 217161 | 2026-02-26 08:08:31-08 | 6 | 2026-03-06 02:35:44-08 | 15 | 68001792 | 20938752 | 88965120 |
| lab | calibration\_run |   | 411906 | 26190 | 13104 | 26190 | 0 | 21142 |   | 0 |   | 0 | 62046208 | 25739264 | 87801856 |
| lab | herd\_note |   | 86213 | 651 | 2108 | 611 | 40 | 361 |   | 0 |   | 0 | 35356672 | 5373952 | 40747008 |
| lab | portal\_login |   | 211490 | 23665 | 68204 | 0 | 66013 | 0 | 2026-02-20 08:07:29-08 | 1 | 2026-03-03 05:32:39-08 | 6 | 23314432 | 11542528 | 34865152 |
| lab | reagent\_lot |   | 9122 | 65 | 301 | 1940 | 0 | 1522 | 2026-02-13 06:45:09-08 | 1 | 2026-03-07 03:22:28-08 | 2 | 1556480 | 524288 | 2088960 |
| lab | instrument\_queue | {fillfactor=70} | 2874 | 418 | 1387116 | 12528402 | 1387290 | 10631071 | 2026-03-07 05:57:14-08 | 20712 | 2026-03-07 05:58:41-08 | 45355 | 1032192 | 311296 | 1351680 |
| lab | pickup\_route\_stop |   | 6077 | 976 | 84 | 2211 | 31 | 1544 | 2026-02-08 05:20:17-08 | 1 | 2026-02-23 20:17:25-08 | 3 | 876544 | 393216 | 1277952 |
| lab | herd |   | 1284 | 136 | 6 | 91870 | 0 | 81980 | 2026-03-07 03:41:19-08 | 299 | 2026-03-07 05:45:44-08 | 515 | 794624 | 262144 | 1064960 |
| lab | producer |   | 1102 | 89 | 5 | 4416 | 0 | 3487 | 2026-03-05 07:38:13-08 | 16 | 2026-03-05 06:45:54-08 | 27 | 843776 | 212992 | 1064960 |
| lab | notify\_outbox | {fillfactor=70} | 812 | 137 | 583174 | 1166290 | 583201 | 953892 | 2026-03-07 05:53:17-08 | 7659 | 2026-03-07 05:56:32-08 | 17779 | 286720 | 98304 | 393216 |
| lab | app\_user |   | 171 | 75 | 3 | 60277 | 1 | 55986 | 2026-03-07 04:48:09-08 | 715 | 2026-03-07 04:36:34-08 | 898 | 81920 | 57344 | 147456 |
| lab | price\_schedule |   | 446 | 9 | 22 | 9 | 0 | 4 |   | 0 |   | 0 | 65536 | 57344 | 131072 |
| lab | instrument | {fillfactor=70} | 14 | 31 | 0 | 117936 | 0 | 112616 | 2026-03-07 05:26:09-08 | 1786 | 2026-03-07 05:24:56-08 | 1720 | 24576 | 57344 | 90112 |
| lab | lab\_employee |   | 58 | 15 | 2 | 14 | 1 | 5 |   | 0 |   | 0 | 24576 | 40960 | 73728 |
| lab | component\_code |   | 11 | 0 | 0 | 0 | 0 | 0 |   | 0 |   | 0 | 8192 | 40960 | 57344 |
| lab | stg\_instrument\_import |   | 0 | 0 | 1391044 | 0 | 0 | 0 |   | 0 |   | 0 | 0 | 8192 | 8192 |

… (more columns in the original file)

## db01\_tempfiles\_20260221-20260306.log

[Open the file](inputs/db01_tempfiles_20260221-20260306.log) · log, 159 KB

```
2026-02-21 04:17:11.644 PST [29284] report_svc@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp29284.0", size 31670272
2026-02-21 04:17:11.644 PST [29284] report_svc@herdlab STATEMENT:  SELECT t.*, l.lact_no, l.dim, l.proj_305_milk FROM lab.cow_test_day t JOIN lab.lactation l USING (cow_id) WHERE t.herd_id = ANY($1) AND t.test_date > $2 ORDER BY t.herd_id, t.pen, t.ear_tag, t.test_date DESC
2026-02-21 04:18:54.788 PST [50469] report_svc@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp50469.0", size 38731776
2026-02-21 04:18:54.788 PST [50469] report_svc@herdlab STATEMENT:  SELECT t.*, l.lact_no, l.dim, l.proj_305_milk FROM lab.cow_test_day t JOIN lab.lactation l USING (cow_id) WHERE t.herd_id = ANY($1) AND t.test_date > $2 ORDER BY t.herd_id, t.pen, t.ear_tag, t.test_date DESC
2026-02-21 04:19:57.883 PST [3429] report_svc@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp3429.0", size 42696704
2026-02-21 04:19:57.883 PST [3429] report_svc@herdlab STATEMENT:  SELECT t.*, l.lact_no, l.dim, l.proj_305_milk FROM lab.cow_test_day t JOIN lab.lactation l USING (cow_id) WHERE t.herd_id = ANY($1) AND t.test_date > $2 ORDER BY t.herd_id, t.pen, t.ear_tag, t.test_date DESC
2026-02-21 04:22:51.265 PST [27389] report_svc@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp27389.0", size 44670976
2026-02-21 04:22:51.265 PST [27389] report_svc@herdlab STATEMENT:  SELECT t.*, l.lact_no, l.dim, l.proj_305_milk FROM lab.cow_test_day t JOIN lab.lactation l USING (cow_id) WHERE t.herd_id = ANY($1) AND t.test_date > $2 ORDER BY t.herd_id, t.pen, t.ear_tag, t.test_date DESC
2026-02-21 04:24:06.532 PST [55962] report_svc@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp55962.2", size 39026688
2026-02-21 04:24:06.532 PST [55962] report_svc@herdlab STATEMENT:  SELECT t.*, l.lact_no, l.dim, l.proj_305_milk FROM lab.cow_test_day t JOIN lab.lactation l USING (cow_id) WHERE t.herd_id = ANY($1) AND t.test_date > $2 ORDER BY t.herd_id, t.pen, t.ear_tag, t.test_date DESC
2026-02-21 04:39:51.842 PST [30308] report_svc@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp30308.8", size 29147136
2026-02-21 04:39:51.842 PST [30308] report_svc@herdlab STATEMENT:  SELECT t.*, l.lact_no, l.dim, l.proj_305_milk FROM lab.cow_test_day t JOIN lab.lactation l USING (cow_id) WHERE t.herd_id = ANY($1) AND t.test_date > $2 ORDER BY t.herd_id, t.pen, t.ear_tag, t.test_date DESC
2026-02-21 04:59:10.215 PST [2231] report_svc@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp2231.2", size 95870976
2026-02-21 04:59:10.215 PST [2231] report_svc@herdlab STATEMENT:  SELECT t.herd_id, t.cow_id, t.ear_tag, t.scc, t.linear_score, t.milk_lbs, l.dim FROM lab.cow_test_day t JOIN lab.lactation l USING (cow_id) WHERE t.test_date >= $1 ORDER BY t.herd_id, t.scc DESC, t.cow_id
2026-02-21 06:15:55.216 PST [56538] portal@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp56538.5", size 5578752
2026-02-21 06:15:55.216 PST [56538] portal@herdlab STATEMENT:  SELECT c.ear_tag, c.barn_name, t.test_date, t.milk_lbs, t.fat_pct, t.prot_pct, t.scc FROM lab.cow_test_day t JOIN lab.cow c USING (cow_id) WHERE c.herd_id = $1 AND t.test_date >= $2 ORDER BY t.test_date DESC, t.scc DESC
2026-02-21 06:31:44.648 PST [53143] field_sync@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp53143.0", size 4915200
2026-02-21 06:31:44.648 PST [53143] field_sync@herdlab STATEMENT:  SELECT c.cow_id, c.ear_tag, c.status, l.lact_no, l.fresh_date, l.dim FROM lab.cow c JOIN lab.lactation l USING (cow_id) WHERE c.herd_id = ANY($1) ORDER BY c.herd_id, c.ear_tag
2026-02-21 07:15:33.925 PST [62162] lims_app@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp62162.5", size 4505600
2026-02-21 07:15:33.925 PST [62162] lims_app@herdlab STATEMENT:  SELECT s.sample_id, s.barcode, s.rack_no, s.rack_pos, h.herd_code, s.status, s.received_at FROM lab.milk_sample s JOIN lab.herd h USING (herd_id) WHERE s.received_at >= $1 AND s.status = ANY($2) ORDER BY h.route_no, h.herd_code, s.barcode
2026-02-21 08:17:00.098 PST [58772] lims_app@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp58772.8", size 4554752
2026-02-21 08:17:00.098 PST [58772] lims_app@herdlab STATEMENT:  SELECT s.sample_id, s.barcode, s.rack_no, s.rack_pos, h.herd_code, s.status, s.received_at FROM lab.milk_sample s JOIN lab.herd h USING (herd_id) WHERE s.received_at >= $1 AND s.status = ANY($2) ORDER BY h.route_no, h.herd_code, s.barcode
2026-02-21 08:28:52.793 PST [9585] field_sync@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp9585.3", size 4784128
2026-02-21 08:28:52.793 PST [9585] field_sync@herdlab STATEMENT:  SELECT c.cow_id, c.ear_tag, c.status, l.lact_no, l.fresh_date, l.dim FROM lab.cow c JOIN lab.lactation l USING (cow_id) WHERE c.herd_id = ANY($1) ORDER BY c.herd_id, c.ear_tag
2026-02-21 09:29:52.424 PST [2759] bi_reader@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp2759.1", size 62685184
2026-02-21 09:29:52.424 PST [2759] bi_reader@herdlab STATEMENT:  SELECT date_trunc('week', r.run_at) AS wk, r.instrument_id, r.component_code, r.value_num FROM lab.sample_result r WHERE r.run_at >= $1 ORDER BY 1, 2, 3
2026-02-21 09:54:26.094 PST [12150] instr_loader@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp12150.0", size 4988928
2026-02-21 09:54:26.094 PST [12150] instr_loader@herdlab STATEMENT:  INSERT INTO lab.sample_result (sample_id, component_code, value_num, instrument_id, run_at) SELECT DISTINCT ON (i.barcode, i.component_code) s.sample_id, i.component_code, i.value_num, i.instrument_id, i.run_at FROM lab.stg_instrument_import i JOIN lab.milk_sample s USING (barcode) ORDER BY i.barcode, i.component_code, i.run_at DESC
2026-02-21 10:51:28.545 PST [22951] bi_reader@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp22951.2", size 38232064
2026-02-21 10:51:28.545 PST [22951] bi_reader@herdlab STATEMENT:  SELECT e.sample_id, e.event_code, e.event_at, e.employee_id FROM lab.sample_event e WHERE e.event_at >= $1 ORDER BY e.sample_id, e.event_at
2026-02-21 13:00:51.822 PST [57611] report_svc@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp57611.0", size 93601792
2026-02-21 13:00:51.822 PST [57611] report_svc@herdlab STATEMENT:  SELECT t.herd_id, t.cow_id, t.ear_tag, t.scc, t.linear_score, t.milk_lbs, l.dim FROM lab.cow_test_day t JOIN lab.lactation l USING (cow_id) WHERE t.test_date >= $1 ORDER BY t.herd_id, t.scc DESC, t.cow_id
2026-02-21 14:13:30.621 PST [58051] bi_reader@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp58051.1", size 64184320
2026-02-21 14:13:30.621 PST [58051] bi_reader@herdlab STATEMENT:  SELECT date_trunc('week', r.run_at) AS wk, r.instrument_id, r.component_code, r.value_num FROM lab.sample_result r WHERE r.run_at >= $1 ORDER BY 1, 2, 3
2026-02-21 14:51:07.328 PST [61991] portal@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp61991.1", size 4726784
2026-02-21 14:51:07.328 PST [61991] portal@herdlab STATEMENT:  SELECT c.ear_tag, c.barn_name, t.test_date, t.milk_lbs, t.fat_pct, t.prot_pct, t.scc FROM lab.cow_test_day t JOIN lab.cow c USING (cow_id) WHERE c.herd_id = $1 AND t.test_date >= $2 ORDER BY t.test_date DESC, t.scc DESC
2026-02-21 16:30:36.787 PST [59580] instr_loader@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp59580.1", size 4972544
2026-02-21 16:30:36.787 PST [59580] instr_loader@herdlab STATEMENT:  INSERT INTO lab.sample_result (sample_id, component_code, value_num, instrument_id, run_at) SELECT DISTINCT ON (i.barcode, i.component_code) s.sample_id, i.component_code, i.value_num, i.instrument_id, i.run_at FROM lab.stg_instrument_import i JOIN lab.milk_sample s USING (barcode) ORDER BY i.barcode, i.component_code, i.run_at DESC
2026-02-21 16:44:17.082 PST [52322] portal@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp52322.2", size 4833280
2026-02-21 16:44:17.082 PST [52322] portal@herdlab STATEMENT:  SELECT c.ear_tag, c.barn_name, t.test_date, t.milk_lbs, t.fat_pct, t.prot_pct, t.scc FROM lab.cow_test_day t JOIN lab.cow c USING (cow_id) WHERE c.herd_id = $1 AND t.test_date >= $2 ORDER BY t.test_date DESC, t.scc DESC
2026-02-21 18:17:22.677 PST [56853] lims_app@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp56853.8", size 4579328
2026-02-21 18:17:22.677 PST [56853] lims_app@herdlab STATEMENT:  SELECT s.sample_id, s.barcode, s.rack_no, s.rack_pos, h.herd_code, s.status, s.received_at FROM lab.milk_sample s JOIN lab.herd h USING (herd_id) WHERE s.received_at >= $1 AND s.status = ANY($2) ORDER BY h.route_no, h.herd_code, s.barcode
2026-02-21 20:22:29.051 PST [26137] portal@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp26137.1", size 5562368
2026-02-21 20:22:29.051 PST [26137] portal@herdlab STATEMENT:  SELECT c.ear_tag, c.barn_name, t.test_date, t.milk_lbs, t.fat_pct, t.prot_pct, t.scc FROM lab.cow_test_day t JOIN lab.cow c USING (cow_id) WHERE c.herd_id = $1 AND t.test_date >= $2 ORDER BY t.test_date DESC, t.scc DESC
2026-02-21 20:38:21.323 PST [45162] instr_loader@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp45162.8", size 5496832
2026-02-21 20:38:21.323 PST [45162] instr_loader@herdlab STATEMENT:  INSERT INTO lab.sample_result (sample_id, component_code, value_num, instrument_id, run_at) SELECT DISTINCT ON (i.barcode, i.component_code) s.sample_id, i.component_code, i.value_num, i.instrument_id, i.run_at FROM lab.stg_instrument_import i JOIN lab.milk_sample s USING (barcode) ORDER BY i.barcode, i.component_code, i.run_at DESC
2026-02-22 04:09:35.063 PST [17734] report_svc@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp17734.2", size 25083904
2026-02-22 04:09:35.063 PST [17734] report_svc@herdlab STATEMENT:  SELECT t.*, l.lact_no, l.dim, l.proj_305_milk FROM lab.cow_test_day t JOIN lab.lactation l USING (cow_id) WHERE t.herd_id = ANY($1) AND t.test_date > $2 ORDER BY t.herd_id, t.pen, t.ear_tag, t.test_date DESC
2026-02-22 04:10:19.195 PST [60743] report_svc@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp60743.3", size 24322048
2026-02-22 04:10:19.195 PST [60743] report_svc@herdlab STATEMENT:  SELECT t.*, l.lact_no, l.dim, l.proj_305_milk FROM lab.cow_test_day t JOIN lab.lactation l USING (cow_id) WHERE t.herd_id = ANY($1) AND t.test_date > $2 ORDER BY t.herd_id, t.pen, t.ear_tag, t.test_date DESC
2026-02-22 04:16:54.293 PST [6264] report_svc@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp6264.3", size 30580736
2026-02-22 04:16:54.293 PST [6264] report_svc@herdlab STATEMENT:  SELECT t.*, l.lact_no, l.dim, l.proj_305_milk FROM lab.cow_test_day t JOIN lab.lactation l USING (cow_id) WHERE t.herd_id = ANY($1) AND t.test_date > $2 ORDER BY t.herd_id, t.pen, t.ear_tag, t.test_date DESC
2026-02-22 04:23:54.677 PST [43285] report_svc@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp43285.0", size 23240704
2026-02-22 04:23:54.677 PST [43285] report_svc@herdlab STATEMENT:  SELECT t.*, l.lact_no, l.dim, l.proj_305_milk FROM lab.cow_test_day t JOIN lab.lactation l USING (cow_id) WHERE t.herd_id = ANY($1) AND t.test_date > $2 ORDER BY t.herd_id, t.pen, t.ear_tag, t.test_date DESC
2026-02-22 04:53:52.611 PST [30681] report_svc@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp30681.0", size 22364160
2026-02-22 04:53:52.611 PST [30681] report_svc@herdlab STATEMENT:  SELECT t.*, l.lact_no, l.dim, l.proj_305_milk FROM lab.cow_test_day t JOIN lab.lactation l USING (cow_id) WHERE t.herd_id = ANY($1) AND t.test_date > $2 ORDER BY t.herd_id, t.pen, t.ear_tag, t.test_date DESC
2026-02-22 05:01:31.939 PST [52729] report_svc@herdlab LOG:  temporary file: path "base/pgsql_tmp/pgsql_tmp52729.5", size 94068736
2026-02-22 05:01:31.939 PST [52729] report_svc@herdlab STATEMENT:  SELECT t.herd_id, t.cow_id, t.ear_tag, t.scc, t.linear_score, t.milk_lbs, l.dim FROM lab.cow_test_day t JOIN lab.lactation l USING (cow_id) WHERE t.test_date >= $1 ORDER BY t.herd_id, t.scc DESC, t.cow_id

… (the rest is in the original file)
```

## db01\_wal\_snapshots.csv

[Open the file](inputs/db01_wal_snapshots.csv) · CSV table, 108 KB

| snap\_ts | current\_wal\_lsn | checkpoints\_timed | checkpoints\_req | buffers\_checkpoint | buffers\_clean | maxwritten\_clean | buffers\_backend |
|---|---|---|---|---|---|---|---|
| 2026-02-21 00:00:01-08 | 2E7/4A1C0D38 | 25811 | 61377 | 208114906 | 9120344 | 84210 | 51330871 |
| 2026-02-21 00:15:01-08 | 2E7/4E6F8328 | 25814 | 61377 | 208116806 | 9120502 | 84210 | 51331451 |
| 2026-02-21 00:30:01-08 | 2E7/51307CD8 | 25817 | 61377 | 208118158 | 9120614 | 84211 | 51331864 |
| 2026-02-21 00:45:01-08 | 2E7/554435B8 | 25820 | 61377 | 208120121 | 9120777 | 84211 | 51332463 |
| 2026-02-21 01:00:01-08 | 2E7/57942060 | 25823 | 61377 | 208121165 | 9120864 | 84211 | 51332782 |
| 2026-02-21 01:15:01-08 | 2E7/5BA4E390 | 25826 | 61377 | 208122959 | 9121013 | 84211 | 51333330 |
| 2026-02-21 01:30:01-08 | 2E7/DEC78200 | 25826 | 61381 | 208187416 | 9126384 | 84228 | 51353025 |
| 2026-02-21 01:45:01-08 | 2E8/674530D0 | 25826 | 61385 | 208245427 | 9131218 | 84246 | 51370750 |
| 2026-02-21 02:00:01-08 | 2E8/E5F2B378 | 25826 | 61389 | 208307486 | 9136389 | 84262 | 51389712 |
| 2026-02-21 02:15:01-08 | 2E9/64642498 | 25826 | 61393 | 208362172 | 9140946 | 84278 | 51406421 |
| 2026-02-21 02:30:01-08 | 2E9/BFEC6438 | 25827 | 61395 | 208403096 | 9144356 | 84290 | 51418925 |
| 2026-02-21 02:45:01-08 | 2EA/20751260 | 25828 | 61397 | 208445653 | 9147902 | 84302 | 51431928 |
| 2026-02-21 03:00:01-08 | 2EA/A027DFB8 | 25828 | 61401 | 208506453 | 9152968 | 84319 | 51450505 |
| 2026-02-21 03:15:01-08 | 2EB/27BA06D0 | 25828 | 61405 | 208578620 | 9158981 | 84337 | 51472556 |
| 2026-02-21 03:30:01-08 | 2EB/492FA938 | 25831 | 61405 | 208597365 | 9160543 | 84341 | 51478283 |
| 2026-02-21 03:45:01-08 | 2EB/6E3F9760 | 25834 | 61405 | 208618093 | 9162270 | 84345 | 51484616 |
| 2026-02-21 04:00:01-08 | 2EB/91811ED8 | 25837 | 61405 | 208635664 | 9163734 | 84349 | 51489985 |
| 2026-02-21 04:15:01-08 | 2EB/95DD5A88 | 25840 | 61405 | 208637698 | 9163903 | 84349 | 51490606 |
| 2026-02-21 04:30:01-08 | 2EB/98BD9D28 | 25843 | 61405 | 208638886 | 9164002 | 84349 | 51490969 |
| 2026-02-21 04:45:01-08 | 2EB/9B8F89B0 | 25846 | 61405 | 208640068 | 9164100 | 84349 | 51491330 |
| 2026-02-21 05:00:01-08 | 2EB/9F254670 | 25849 | 61405 | 208641813 | 9164245 | 84349 | 51491863 |
| 2026-02-21 05:15:01-08 | 2EB/AC36E698 | 25852 | 61405 | 208647929 | 9164754 | 84349 | 51493731 |
| 2026-02-21 05:30:01-08 | 2EB/B629DFB0 | 25855 | 61405 | 208652447 | 9165130 | 84349 | 51495111 |
| 2026-02-21 05:45:01-08 | 2EB/C19478D0 | 25858 | 61405 | 208658749 | 9165655 | 84349 | 51497036 |
| 2026-02-21 06:00:01-08 | 2EB/D179DE70 | 25861 | 61405 | 208667312 | 9166368 | 84349 | 51499652 |
| 2026-02-21 06:15:01-08 | 2EB/DC054F58 | 25864 | 61405 | 208672718 | 9166818 | 84349 | 51501303 |
| 2026-02-21 06:30:01-08 | 2EB/E755DFF8 | 25867 | 61405 | 208678868 | 9167330 | 84350 | 51503182 |
| 2026-02-21 06:45:01-08 | 2EB/F41B63D0 | 25870 | 61405 | 208685065 | 9167846 | 84350 | 51505075 |
| 2026-02-21 07:00:01-08 | 2EC/417ADE0 | 25873 | 61405 | 208692162 | 9168437 | 84351 | 51507243 |
| 2026-02-21 07:15:01-08 | 2EC/148DA510 | 25876 | 61405 | 208700494 | 9169131 | 84351 | 51509789 |
| 2026-02-21 07:30:01-08 | 2EC/256CE7B0 | 25879 | 61405 | 208709048 | 9169843 | 84351 | 51512402 |
| 2026-02-21 07:45:01-08 | 2EC/30C87F60 | 25882 | 61405 | 208713963 | 9170252 | 84351 | 51513903 |
| 2026-02-21 08:00:01-08 | 2EC/3C83B168 | 25885 | 61405 | 208719753 | 9170734 | 84352 | 51515672 |
| 2026-02-21 08:15:01-08 | 2EC/487970A8 | 25888 | 61405 | 208726135 | 9171265 | 84352 | 51517622 |
| 2026-02-21 08:30:01-08 | 2EC/579B8618 | 25891 | 61405 | 208733645 | 9171890 | 84352 | 51519916 |
| 2026-02-21 08:45:01-08 | 2EC/650B08F8 | 25894 | 61405 | 208740525 | 9172463 | 84352 | 51522018 |
| 2026-02-21 09:00:01-08 | 2EC/6F3FA8B0 | 25897 | 61405 | 208745975 | 9172917 | 84352 | 51523683 |
| 2026-02-21 09:15:01-08 | 2EC/7CEF39E0 | 25900 | 61405 | 208753157 | 9173515 | 84352 | 51525877 |
| 2026-02-21 09:30:01-08 | 2EC/8CD69428 | 25903 | 61405 | 208760744 | 9174147 | 84352 | 51528195 |
| 2026-02-21 09:45:01-08 | 2EC/9725DFE0 | 25906 | 61405 | 208766064 | 9174590 | 84352 | 51529820 |
| 2026-02-21 10:00:01-08 | 2EC/A56C3470 | 25909 | 61405 | 208773937 | 9175246 | 84352 | 51532225 |
| 2026-02-21 10:15:01-08 | 2EC/B2C69A58 | 25912 | 61405 | 208779978 | 9175749 | 84352 | 51534071 |
| 2026-02-21 10:30:01-08 | 2EC/BFE06B98 | 25915 | 61405 | 208787095 | 9176342 | 84352 | 51536245 |
| 2026-02-21 10:45:01-08 | 2EC/CADCF350 | 25918 | 61405 | 208792510 | 9176793 | 84352 | 51537899 |
| 2026-02-21 11:00:01-08 | 2EC/D8DB4E50 | 25921 | 61405 | 208799484 | 9177374 | 84352 | 51540030 |
| 2026-02-21 11:15:01-08 | 2EC/E5D1ACF0 | 25924 | 61405 | 208806057 | 9177921 | 84352 | 51542038 |
| 2026-02-21 11:30:01-08 | 2EC/EE8AAA48 | 25927 | 61405 | 208810399 | 9178282 | 84352 | 51543364 |
| 2026-02-21 11:45:01-08 | 2EC/FCAD9750 | 25930 | 61405 | 208817545 | 9178877 | 84352 | 51545547 |
| 2026-02-21 12:00:01-08 | 2ED/6BC6E70 | 25933 | 61405 | 208822952 | 9179327 | 84352 | 51547199 |
| 2026-02-21 12:15:01-08 | 2ED/12171EB8 | 25936 | 61405 | 208829046 | 9179834 | 84352 | 51549061 |
| 2026-02-21 12:30:01-08 | 2ED/1C4747A8 | 25939 | 61405 | 208833427 | 9180199 | 84353 | 51550399 |
| 2026-02-21 12:45:01-08 | 2ED/28D3CA60 | 25942 | 61405 | 208838797 | 9180646 | 84353 | 51552039 |
| 2026-02-21 13:00:01-08 | 2ED/30564860 | 25945 | 61405 | 208842972 | 9180993 | 84353 | 51553314 |
| 2026-02-21 13:15:01-08 | 2ED/3C8171C8 | 25948 | 61405 | 208849475 | 9181534 | 84353 | 51555301 |
| 2026-02-21 13:30:01-08 | 2ED/43E3A528 | 25951 | 61405 | 208853561 | 9181874 | 84353 | 51556549 |
| 2026-02-21 13:45:01-08 | 2ED/4DC12100 | 25954 | 61405 | 208857741 | 9182222 | 84353 | 51557826 |
| 2026-02-21 14:00:01-08 | 2ED/5A04B150 | 25957 | 61405 | 208863450 | 9182697 | 84353 | 51559570 |
| 2026-02-21 14:15:01-08 | 2ED/661DF6A8 | 25960 | 61405 | 208868582 | 9183124 | 84353 | 51561138 |
| 2026-02-21 14:30:01-08 | 2ED/6BD98530 | 25963 | 61405 | 208870965 | 9183322 | 84353 | 51561866 |

… (1,284 more rows in the original file)

## db02\_hostinfo.txt

[Open the file](inputs/db02_hostinfo.txt) · text, 4 KB

```
krh-db02 host info
collected Mon 2026-03-09 by hparker   (my notes start with ##)

hparker@krh-db02:~$ hostnamectl | grep -E "hostname|Operating|Kernel|Hardware"
 Static hostname: krh-db02
Operating System: Ubuntu 24.04.4 LTS
          Kernel: Linux 6.8.0-101-generic
  Hardware Vendor: Dell Inc.
   Hardware Model: PowerEdge R7615

hparker@krh-db02:~$ lscpu | head -20
Architecture:             x86_64
  CPU op-mode(s):         32-bit, 64-bit
CPU(s):                   32
  On-line CPU(s) list:    0-31
Vendor ID:                AuthenticAMD
  Model name:             AMD EPYC 9124 16-Core Processor
    Thread(s) per core:   2
    Core(s) per socket:   16
    Socket(s):            1
NUMA:
  NUMA node(s):           1

hparker@krh-db02:~$ free -h
               total        used        free      shared  buff/cache   available
Mem:           125Gi       2.1Gi       121Gi       3.0Mi       2.4Gi       123Gi
Swap:          8.0Gi          0B       8.0Gi

## 128 GB fitted (8 x 16). For comparison db01 is 8 cores, 32 GB, two SATA SSDs.

hparker@krh-db02:~$ lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
NAME           SIZE TYPE  MOUNTPOINT
nvme0n1        2.9T disk
└─md1          2.9T raid1 /var/lib/postgresql
nvme1n1        2.9T disk
└─md1          2.9T raid1 /var/lib/postgresql
nvme2n1      447.1G disk
├─nvme2n1p1      1G part  /boot/efi
├─nvme2n1p2    238G part
│ └─md0      237.9G raid1 /
└─nvme2n1p3  200.1G part
  └─md2        200G raid1 /pgwal
nvme3n1      447.1G disk
├─nvme3n1p1      1G part
├─nvme3n1p2    238G part
│ └─md0      237.9G raid1 /
└─nvme3n1p3  200.1G part
  └─md2        200G raid1 /pgwal

## pg_wal is a symlink to /pgwal/16-main. Nothing else goes on /pgwal.

hparker@krh-db02:~$ pg_lsclusters
Ver Cluster Port Status Owner    Data directory              Log file
16  main    5432 online postgres /var/lib/postgresql/16/main /var/log/postgresql/postgresql-16-main.log

hparker@krh-db02:~$ psql -Atc "select version()"
PostgreSQL 16.11 (Ubuntu 16.11-1.pgdg24.04+1) on x86_64-pc-linux-gnu, compiled by gcc (Ubuntu 13.3.0-6ubuntu2~24.04) 13.3.0, 64-bit

## Same minor version as db01. Cluster is empty, stock postgresql.conf, checksums on.
## include_dir = 'conf.d' is already in there and conf.d is empty.

hparker@krh-db02:~$ sysctl vm.nr_hugepages vm.overcommit_memory vm.swappiness
vm.nr_hugepages = 0
vm.overcommit_memory = 0
vm.swappiness = 60

hparker@krh-db02:~$ grep -i hugepagesize /proc/meminfo
Hugepagesize:       2048 kB

## WHAT ELSE LIVES ON THIS BOX
##   JasperReports Server, in docker, mem_limit 8g (moves over from app01)
##   pgBouncer, pgBackRest, node_exporter, Wazuh agent - call it 1 GB for the lot

## DISK TESTS, data volume (md1), run before the cluster was created
hparker@krh-db02:~$ sudo fio --name=rr8k --directory=/var/lib/postgresql/fio --rw=randread --bs=8k --direct=1 --ioengine=libaio --iodepth=32 --numjobs=8 --size=20G --runtime=60 --time_based --group_reporting
rr8k: (groupid=0, jobs=8): err= 0: pid=41877: Thu Mar  5 14:12:40 2026
  read: IOPS=612k, BW=4781MiB/s (5013MB/s)(280GiB/60001msec)
    clat (usec): min=58, max=4102, avg=417.21, stdev=96.40

hparker@krh-db02:~$ sudo fio --name=rw8k --directory=/var/lib/postgresql/fio --rw=randwrite --bs=8k --direct=1 --ioengine=libaio --iodepth=32 --numjobs=8 --size=20G --runtime=60 --time_based --group_reporting
rw8k: (groupid=0, jobs=8): err= 0: pid=41932: Thu Mar  5 14:15:02 2026
  write: IOPS=201k, BW=1570MiB/s (1646MB/s)(92.0GiB/60003msec); 0 zone resets
    clat (usec): min=21, max=9874, avg=1270.66, stdev=388.12

hparker@krh-db02:~$ sudo fio --name=sr1m --directory=/var/lib/postgresql/fio --rw=read --bs=1M --direct=1 --ioengine=libaio --iodepth=16 --numjobs=1 --size=20G --runtime=60 --time_based --group_reporting
sr1m: (groupid=0, jobs=1): err= 0: pid=41990: Thu Mar  5 14:17:29 2026
  read: IOPS=6391, BW=6391MiB/s (6702MB/s)(374GiB/60003msec)

## single-threaded, queue depth 1, 8k random read: 11.9k IOPS, avg 83 usec
## old db01 SATA pair, same 8k random read / write test: 71k / 24k IOPS
```

## herdlab\_connections.xlsx

[Open the file](inputs/herdlab_connections.xlsx) · Excel workbook, 7 KB

**Sheet: Connections**

| herdlab - who connects to the database |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Kept by Joe Choi. Updated 6 Mar 2026. Pool sizes are what is set in each config and will be the same after the move to db02. |   |   |   |   |   |   |   |   |   |
| # | Client | Login role | Runs on | Goes through | Client side max | Max connections to Postgres | Peak seen, Feb 2026 | Type | Notes |
| 1 | LIMS web app | lims\_app | app01 | direct, HikariCP |   | 30 | 22 | OLTP | Sample receiving, worklists, results review |
| 2 | LIMS background workers | lims\_app | app01 | direct, HikariCP |   | 10 | 10 | OLTP | Lactation recalculation, ranking rebuild, notices |
| 3 | Instrument loader | instr\_loader | lab-gw1 | direct |   | 14 | 14 | OLTP | One connection per analyzer, held open all day |
| 4 | Producer portal | portal | web host | pgBouncer, transaction mode | 600 | 24 | 17 | OLTP | 600 is the browser side. Postgres only ever sees the 24 |
| 5 | Field tablet sync | field\_sync | web host | pgBouncer, transaction mode | 80 | 10 | 6 | OLTP | 26 field techs, mostly 5 to 9 am |
| 6 | Billing export to Sage | billing\_if | app01 | direct |   | 2 | 2 | OLTP | First couple of days of the month, plus corrections |
| 7 | Report scheduler (Jasper) | report\_svc | app01, moving to db02 | direct |   | 8 | 8 | Reporting | 4:00 am batch, then on demand |
| 8 | Metabase | bi\_reader | app02 | direct |   | 8 | 5 | Reporting | Amber and the field managers |
| 9 | Admin logins | named users | VPN | direct |   | 3 | 2 | Admin | Homer, me, contract DBA |
| 10 | Monitoring | monitor | mon01 | direct |   | 1 | 1 | Admin | postgres\_exporter |
| 11 | pgBackRest | backup | db host | local socket |   | 1 | 1 | Admin |   |
| 12 | Standby (old db01) | replicator | db01 | streaming, slot db01\_slot |   |   |   | Replication | New, starts the week after cutover. Uses a wal sender, not a normal connection |
| 13 | PalmSync | palmsync | - | - |   |   |   | Retired | Switched off Oct 2025, login dropped. Keeping the line so nobody asks |
| 14 | Nightly cron SQL jobs | jobs | db host | local socket |   | 1 | 1 | Admin | Run one after another |
