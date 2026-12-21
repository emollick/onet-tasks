# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## icdb01.conf

[Open the file](output/icdb01.conf) · CONF file, 1 KB

```
# icdb01.conf - rfidtrack settings for icdb01 (primary). REQ-20814, change of Sun 30 Aug 2026.
# Goes in conf.d. Calculations: REQ-20814_parameter_workbook.xlsx, same names.
# These lines do nothing until the old ALTER SYSTEM values are reset (change record, step 6).

# Memory
shared_buffers = 32GB                     # was 8GB
huge_pages = on                           # was try. Needs vm.nr_hugepages = 16950 first
effective_cache_size = 88GB               # was 24GB. Planner hint, allocates nothing
work_mem = 8MB                            # same value, moved here from postgresql.auto.conf
maintenance_work_mem = 512MB              # same value, moved here from postgresql.auto.conf
autovacuum_work_mem = 64MB                # was -1 (512MB for each worker)

# Sessions and locks. icdb02 must never be lower than icdb01 on these three
max_connections = 450                     # was 900
max_locks_per_transaction = 576           # was 64
max_worker_processes = 13                 # was 8

# WAL and checkpoints
checkpoint_timeout = 10min                # was 5min
max_wal_size = 10GB                       # was 4GB. Also the cap on crash recovery time
max_slot_wal_keep_size = 68GB             # was -1 (no limit)

# Autovacuum
autovacuum_vacuum_scale_factor = 0.05     # was 0.2
autovacuum_vacuum_cost_delay = 2ms        # was 20ms
autovacuum_vacuum_cost_limit = 280        # was -1 (200). 57 MB/s ceiling, all workers together
```

## icdb02.conf

[Open the file](output/icdb02.conf) · CONF file, 2 KB

```
# icdb02.conf - rfidtrack settings for icdb02 (hot standby). REQ-20814, change of Sun 30 Aug 2026.
# Goes in conf.d. Calculations: REQ-20814_parameter_workbook.xlsx, same names.
# These lines do nothing until the old ALTER SYSTEM values are reset (change record, step 3).
# Sized so that icdb02 can carry the whole production load, month-end close included.

# Memory
shared_buffers = 24GB                     # was 8GB. Not 32GB: see workbook, Memory
huge_pages = on                           # was try. Needs vm.nr_hugepages = 12750 first
effective_cache_size = 56GB               # was 24GB. Planner hint, allocates nothing
work_mem = 8MB                            # same value, moved here from postgresql.auto.conf
maintenance_work_mem = 512MB              # same value, moved here from postgresql.auto.conf
autovacuum_work_mem = 64MB                # was -1 (512MB for each worker)

# Sessions and locks. icdb02 must never be lower than icdb01 on these three
max_connections = 450                     # was 900
max_locks_per_transaction = 576           # was 64
max_worker_processes = 13                 # was 8

# WAL and checkpoints
checkpoint_timeout = 10min                # was 5min
max_wal_size = 10GB                       # was 4GB
max_slot_wal_keep_size = 68GB             # was -1. Used only if icdb02 becomes the primary

# Autovacuum. Used only if icdb02 becomes the primary
autovacuum_vacuum_scale_factor = 0.05     # was 0.2
autovacuum_vacuum_cost_delay = 2ms        # was 20ms
autovacuum_vacuum_cost_limit = 280        # was -1 (200)

# Standby only: the loss report no longer holds back vacuum on icdb01, and is not cancelled
hot_standby_feedback = off                # was on
max_standby_streaming_delay = 4h          # was 30s
max_standby_archive_delay = 4h            # was 30s
```

## REQ-20814\_change\_record.docx

[Open the file](output/REQ-20814_change_record.docx) · Word document, 43 KB

REQ-20814 \| Sunday 30 August 2026, 01:00 to 03:00 \| Carried out by Arjun Olson \| Standard: ITS-DB-07 rev D

We are resizing the tracking database for four plants. icdb01 is stopped once, for a restart, inside the 10 minutes the standard allows. icdb02 is restarted twice. The calculations are in REQ-20814_parameter_workbook.xlsx.

**Dispatch board (Gabriel).** On staging, with the larger cache alone, the slow end of board loads (95th percentile) went from 842 ms to 561 ms. Its sort also stops spilling to disk, and vacuum can work through shift start again.

**Loss report (Elizabeth Kelley).** It must start at 00:30 instead of 05:22, from Monday 31 August and no later than Friday 4 September. Once Rock Hill's history is loaded on 5 and 6 September, its longest run would land about 08:45. From 00:30 it lands before 04:00. Nothing in this change cancels it.

**Month-end close (Wanda).** It gets 12 parallel workers instead of 8. Step 1 asked for four last month and got two. Some time should come off, but the close has never been replayed on staging, so there is no figure to promise.

#### What changes and why

[TABLE]

#### What we are not taking from Tagwell

The guide should not be pasted in. Its checkpoint completion target, vacuum delay and scale factor match ours. Four of its lines would also be silently ignored because of old ALTER SYSTEM values on both servers, and a fifth because of a database-level setting.

| **Tagwell value**                         | **Why not**                                                                                                              |
|-------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| **synchronous_commit off**                | An acknowledged scan could be lost in a crash (3.2).                                                                     |
| **30 min checkpoints, 64 GB WAL**         | Crash recovery of about 21 minutes against a limit of 10 (3.1).                                                          |
| **work_mem 128MB, 50 GB buffers**         | With every pool busy: 190 GB committed against a ceiling of 60 (2.4).                                                    |
| **max_connections 200**                   | We can reach 417. Scans and board loads would be refused.                                                                |
| **Vacuum cost limit 2000, 8 workers**     | Allows 410 MB/s of writes against 60 (5.2), on the SAN the PLC historians share.                                         |
| **hot_standby_feedback on**               | It is the cause of the 42% dead rows (5.1).                                                                              |
| **autovacuum_freeze_max_age 1.5 billion** | We need about 5 years to reach the default. The higher limit only removes safety.                                        |
| **random_page_cost 1.1**                  | Not yet. Probably right for our storage, but it changes query plans, and the close and loss report are untested with it. |

#### Where we miss the standard (7.4, for Dakota White to sign)

| **Rule**                               | **By how much**                                                                                                                                               | **What is done about it**                                                                                                                                                  |
|----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **4.2 icdb02 down for 4 hours**        | 68 GB of WAL covers 2 h 04 min from the worst start, Monday 06:00. Short by 55 GB. Outages that start from 03:00 to 09:00, Monday to Friday, can run past it. | icdb02 fetches the rest from the pgBackRest archive, with no rebuild. Meeting 4.1 and 4.2 together needs a pg_wal disk of about 170 GB: ask for it in the Q1 2027 refresh. |
| **4.1 pg_wal under 80% in every case** | If WAL archiving stops, no setting limits pg_wal: 80% in about 2 hours at the busiest hour, full in 2.7.                                                      | Alert when archiving has failed for 10 minutes, and when pg_wal passes 30%.                                                                                                |
| **3.2 No acknowledged scan lost**      | Met for a crash or power loss. Not if icdb01 and its disks are lost for good: icdb02 can be a moment behind (148 MB at worst in July).                        | Accept. Waiting for icdb02 on each scan would stop the plants whenever icdb02 is down.                                                                                     |

**Met, but thin:** 3.1, crash recovery. At the forecast busiest hour the worst case is 9 min 57 s, on pessimistic assumptions (9 min 0 s on the staging figures as measured). Rock Hill traffic has never been replayed, so Jack repeats the power-off test at 1.5 times the staging load before 5 October.

Signed (Dakota White): \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### After the change

| **When**                            | **Who**           | **What**                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|-------------------------------------|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **By Mon 31 Aug, latest Fri 4 Sep** | Dakota, Elizabeth | Loss report starts at 00:30 (03:00 on a maintenance Sunday). **Until it moves,** icdb02 holds back changes while the report runs. If icdb01 failed around 08:00 on a Monday, icdb02 could need about 50 minutes to catch up before it took over. After 6 Sep its pg_wal would also pass 80%. **If it cannot move by 4 Sep:** set hot_standby_feedback = on in icdb02.conf and reload. Dead rows then climb every morning as they do now (5.1 missed). |
| **Mon 31 Aug**                      | Arjun             | First busy morning: item table dead rows under 10%, loss report landed by 08:30, board checked at 06:00. Evening: month-end close with 12 workers.                                                                                                                                                                                                                                                                                                    |
| **Before Sat 5 Sep**                | Arjun             | Both alerts above are live before the Rock Hill history load.                                                                                                                                                                                                                                                                                                                                                                                         |
| **Before Mon 5 Oct**                | Jack              | Power-off test at 1.5 times load. Close and loss report replayed with random_page_cost 1.1.                                                                                                                                                                                                                                                                                                                                                           |

#### If icdb02 is down longer than its slot covers

Start icdb02 and leave it. It reads the missing WAL from the archive, then goes back to streaming by itself. On icdb01, step 4 should then show streaming and reserved. If the slot still says lost after a day, stop PostgreSQL on icdb02, run these two lines on icdb01 (set up the shell with the first two lines of step 1), and start icdb02 again:

> \$P -c "select pg_drop_replication_slot('icdb02_slot')"
>
> \$P -c "select pg_create_physical_replication_slot('icdb02_slot', true)"

The archive has to hold the whole gap. Arjun confirms how many days it keeps before 30 August. The catch-up from the archive was tried on two test servers.

#### Left alone, or outside this change

- **Close work_mem stays at 64 MB.** It would need about 290 MB to keep its large joins in memory, and icdb02 has room for about 84. About 63% of step 1 is reading partitions, which work_mem does not touch.

- **The item table stays 5.4 GB.** These settings stop it growing on dead rows. Making the file smaller means rewriting the table, which needs its own request.

- **icdb01 processor load.** The busiest reading in July was 70% with three plants. In proportion to reads, that is about 91% at full Rock Hill volume. No setting adds cores. Watch it from Monday 21 September.

- **checkpoint_completion_target, synchronous_commit, wal_compression, jit, effective_io_concurrency** and the other values checked and kept are on the Settings sheet of the workbook, with reasons.

#### Steps for the night

**Before Sunday:** put each conf file in /root/req on its own server. Check Saturday's backup finished and none is running at 01:00. **On the night:** one root shell per server, steps in this order. Tried in full, rollback included, on two small PostgreSQL 16 test servers, without real huge pages.

[TABLE]

**Huge pages short (steps 2 and 5):** echo 3 \> /proc/sys/vm/drop_caches then echo 1 \> /proc/sys/vm/compact_memory

**A restart fails with "could not map anonymous shared memory":** sysctl -w vm.nr_hugepages=17400 (13200 on icdb02) then systemctl start \$S

[TABLE]

## REQ-20814\_parameter\_workbook.xlsx

[Open the file](output/REQ-20814_parameter_workbook.xlsx) · Excel workbook, 183 KB

**Sheet: Start here**

| REQ-20814: parameter workbook for icdb01 and icdb02 |   |   |   |   |
|---|---|---|---|---|
| rfidtrack, PostgreSQL 16. Change of Sun 30 Aug 2026. Standard: ITS-DB-07 rev D. |   |   |   |   |
| How to use it |   |   |   |   |
| Yellow cells on Settings are the values in the two conf files and the change record. Blue cells on Inputs are facts from the folder. |   |   |   |   |
| Change either and everything else follows. "CHECK" on Settings means the calculation no longer gives the value we set. |   |   |   |   |
| Good ones to try: shared\_buffers on icdb02 to 32, checkpoint\_timeout to 30 with max\_wal\_size 64, app nodes to 4, the Rock Hill share to 0.4. |   |   |   |   |
| Against the standard |   |   |   |   |
| Rule | Result | Limit | Status | Detail |
| 2.4  Commit, icdb01 | 0.6122 | 0.85 | meets | Spare under the ceiling: 12.9 GiB |
| 2.4, 2.5  Commit, icdb02 after a takeover | 0.8034 | 0.85 | meets | With the close and the loss report running. Spare: 2.0 GiB |
| 2.4  Huge pages reserved | 70 | 0 | meets | Pages to spare on the tighter host |
| 2.3  Sessions fit in max\_connections | 420 | 450 | meets | Also checks that icdb02 is not below icdb01 |
| 2.1  Lock table holds the close | 250123 | 274752 | meets | Four plants, six sessions, 12 workers |
| 3.1  Crash recovery (s) | 597.322 | 600 | meets, thin | Pessimistic on purpose. 540 s if the fixed parts do not grow, 486 s at today's volume |
| 3.2  Acknowledged scan never lost | on | on | partly | Met for a crash or power loss. Not if icdb01 and its disks are gone for good: icdb02 is asynchronous |
| 3.3  Scan commit p95 on staging (ms) | 13.3 | 15 | meets | Three plants. Estimate for the forecast busiest hour: 14.3 ms |
| 4.1  pg\_wal, standby dead | 0.8 | 0.8 | meets | icdb01 |
| 4.1  pg\_wal, archiving stopped (h to 80%) | 2.0784 | no setting | DOES NOT MEET | No setting limits this. Needs an alert |
| 4.1  pg\_wal on icdb02, loss report started 00:30 | 0.1567 | 0.8 | meets | Full volume. At today's volume and the 05:22 start it reaches 77% |
| 4.1  Same, if the report still starts 05:22 | 1.1529 | 0.8 | DOES NOT MEET | Full volume. Why the report has to move. It would also land at 08:45 on its longest run, not by 08:30 |
| 4.2  Standby outage covered (h) | 2.0742 | 4 | DOES NOT MEET | Worst start time. Short by 55 GB. 84% of start times are covered |
| 5.1  Dead rows, busiest hour | 0.0676 | 0.1 | meets | Was 42% at worst in July |
| 5.1  Dead rows, end of the close | 0.0935 | 0.1 | meets | Four plants |
| 5.1  Dead rows, worst of the other large tables | 0.0792 | 0.1 | meets | End of the close. cart\_location is the highest |
| 5.2  Vacuum writes (MB/s) | 57.344 | 60 | meets | All workers together. A VACUUM or REINDEX typed by hand is not limited by this |
| Settings that no longer match their calculation | 0 |   |   |   |
| GB in this workbook is 2^30 bytes unless a line says otherwise. |   |   |   |   |

**Sheet: Settings**

| Settings: what each host runs now, what goes in, and what the calculation says |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells drive every other sheet. Change one and watch "OK?" here and the standard check on the first sheet. |   |   |   |   |   |   |   |   |   |   |   |   |
| Parameter | Unit | icdb01 now | icdb01 set | icdb01 calculated | icdb02 now | icdb02 set | icdb02 calculated | OK? | Action | Where it is set | Rule | Why, and where the calculation is |
| Memory |   |   |   |   |   |   |   |   |   |   |   |   |
| shared\_buffers | GB | 8 | 32 | 32 | 8 | 24 | 24 | OK | change | conf.d file | 2.4, 2.5 | Smallest size within 0.2 ms of the best p95 on staging is 32 GB. icdb02 goes to 24 GB: at 32 GB it fails the 85% rule in a takeover. Memory, section D. |
| huge\_pages |   | try | on | on | try | on | on | OK | change | conf.d file | 2.4 | "on" refuses to start if pages are short. "try" would start quietly with ordinary pages and break the commit ceiling. |
| vm.nr\_hugepages | pages | 0 | 16950 | 16950 | 0 | 12750 | 12750 | OK | change | /etc/sysctl.d | 2.4 | Memory, section A. Measured with PostgreSQL 16 and our settings, plus 0.5%, rounded up to 50. |
| effective\_cache\_size | GB | 24 | 88 | 88 | 24 | 56 | 56 | OK | change | conf.d file |   | Planner hint. shared\_buffers plus the RAM left over for page cache with everything at its ceiling. Memory, section C. |
| work\_mem | MB | 8 | 8 | 8 | 8 | 8 | 8 | OK | leave value, move | conf.d file (reset auto.conf) | 2.3 | Heaviest sort or hash outside the board and the close is under 1 MB. Nothing to gain from more, and 375 pooled sessions would multiply it. |
| work\_mem for webapp | MB | 8 | 32 | 32 | 8 | 32 | 32 | OK | change | ALTER ROLE webapp IN DATABASE | 2.3 | The dispatch board sort spills 11.8 MB to disk. Memory, section E. |
| work\_mem for billing\_batch | MB | 64 | 64 | 64 | 64 | 64 | 64 | OK | leave | ALTER ROLE (already there) | 2.3, 2.5 | To keep each hash in one batch it would need about 290 MB, and icdb02 has room for less than 100. Anything in between still spills. Memory, section E. |
| hash\_mem\_multiplier | x | 2 | 2 | 2 | 2 | 2 | 2 | OK | leave | default | 2.3 | Counted as 2 in every hash on the Memory sheet. |
| maintenance\_work\_mem | MB | 512 | 512 | 512 | 512 | 512 | 512 | OK | leave value, move | conf.d file (reset auto.conf) | 2.4 | The largest index on file is 477 MB with its free space (textile\_item last\_seen, 61,034 pages), so the rows to sort for it fit in 512 MB. More would not be used. |
| autovacuum\_work\_mem | MB | -1 | 64 | 64 | -1 | 64 | 64 | OK | change | conf.d file | 2.4 | -1 hands each worker maintenance\_work\_mem. 64 MB holds 11 million dead row pointers, 14 times the 10% limit. Vacuum, section D. |
| Sessions and locks (icdb02 must be at or above icdb01) |   |   |   |   |   |   |   |   |   |   |   |   |
| max\_connections |   | 900 | 450 | 450 | 900 | 450 | 450 | OK | change | conf.d file | 2.3 | 417 sessions with every pool and service at its ceiling, plus 3 reserved. Connections and locks, section A. |
| max\_locks\_per\_transaction |   | 64 | 576 | 576 | 64 | 576 | 576 | OK | change | conf.d file | 2.1 | The close holds 41,195 locks today, about 51,000 after Rock Hill. Halving max\_connections without this would leave room for about 30,200 and the close would fail. Section C. |
| max\_worker\_processes |   | 8 | 13 | 13 | 8 | 13 | 13 | OK | change | conf.d file |   | 12 workers for the close plus the replication launcher, which always holds one. |
| max\_parallel\_workers for billing\_batch |   | 8 | 12 | 12 | 8 | 12 | 12 | OK | change | ALTER ROLE billing\_batch | 2.5 | Step 1 of the close planned 4 workers and got 2. 12 is what icdb02 has cores for. All other roles stay at 8. |
| WAL and checkpoints |   |   |   |   |   |   |   |   |   |   |   |   |
| checkpoint\_timeout | min | 5 | 10 | 10 | 5 | 10 | 10 | OK | change | conf.d file | 3.1, 3.3 | Shortest interval tested that meets 15 ms. 15 min and longer need more WAL than 10 minutes of recovery allows. Volume and WAL, section C. |
| max\_wal\_size | GB | 4 | 10 | 10 | 4 | 10 | 10 | OK | change | conf.d file (reset auto.conf) | 3.1 | The most WAL that can be replayed inside 10 minutes. This is what makes 3.1 hold in any hour, a REINDEX included. Volume and WAL, section D. |
| checkpoint\_completion\_target |   | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | 0.9 | OK | leave | default | 3.1, 3.3 | Every staging run used 0.9. |
| max\_slot\_wal\_keep\_size | GB | -1 | 68 | 68 | -1 | 68 | 68 | OK | change | conf.d file | 4.1, 4.2 | 80% of pg\_wal, less max\_wal\_size, less 2 GB. Today there is no limit. pg\_wal and outage, section A. |
| synchronous\_commit |   | on | on | on | on | on | on | OK | leave | default | 3.2 | off can lose the last scans after a crash. With 10-minute checkpoints we meet 15 ms without it. |
| wal\_compression |   | lz4 | lz4 | lz4 | lz4 | lz4 | lz4 | OK | leave | postgresql.conf |   | Already on, and on in every staging run. |
| Autovacuum |   |   |   |   |   |   |   |   |   |   |   |   |
| autovacuum\_vacuum\_scale\_factor |   | 0.2 | 0.05 | 0.05 | 0.2 | 0.05 | 0.05 | OK | change | conf.d file | 5.1 | Highest value that stays under 10% dead at the end of a four-plant month-end close. Applies to every table over a million rows. Vacuum, section B. |
| autovacuum\_vacuum\_cost\_delay | ms | 20 | 2 | 2 | 20 | 2 | 2 | OK | change | conf.d file (reset auto.conf) | 5.2 | Back to the default. The cost limit below does the limiting. |
| autovacuum\_vacuum\_cost\_limit |   | -1 | 280 | 280 | -1 | 280 | 280 | OK | change | conf.d file | 5.2 | Holds all workers together under 60 MB/s. Tagwell's 2000 would allow about 410. Vacuum, section A. |
| autovacuum\_max\_workers |   | 3 | 3 | 3 | 3 | 3 | 3 | OK | leave | default | 5.2 | The write budget is shared, so more workers only make each one slower, and each adds memory. Vacuum, section C. |
| autovacuum\_freeze\_max\_age | M XIDs | 200 | 200 | 200 | 200 | 200 | 200 | OK | leave | default |   | We use about 84,000 transaction IDs a day. 200 million lasts about 5 years. Vacuum, section E. |
| Standby |   |   |   |   |   |   |   |   |   |   |   |   |
| hot\_standby\_feedback |   | off | off | off | on | off | off | OK | change icdb02 | conf.d file, icdb02 | 5.1 | The loss report on icdb02 stops vacuum on icdb01 from 05:22 to about 08:00 every day. Loss report and Vacuum, section F. |
| max\_standby\_streaming\_delay | h | 30 s | 30 s | 30 s | 30 s | 4 | 4 | OK | change icdb02 | conf.d file, icdb02 |   | Without feedback, a 30-second limit would cancel the report. Longest run with Rock Hill, rounded up. |
| max\_standby\_archive\_delay | h | 30 s | 30 s | 30 s | 30 s | 4 | 4 | OK | change icdb02 | conf.d file, icdb02 |   | Same reason, for when icdb02 is catching up from the archive. |
| Planner and I/O, left alone |   |   |   |   |   |   |   |   |   |   |   |   |
| random\_page\_cost |   | 4 | 4 | 4 | 4 | 4 | 4 | OK | leave | ALTER DATABASE (already there) | 7.3 | The database setting wins over any conf file, so a conf line would do nothing. fio says 1.1 is about right for this storage, but it can change query plans and neither the close nor the loss report has been replayed with it. Reloadable at any time, so it does not need this window. |
| effective\_io\_concurrency |   | 1 | 1 | 1 | 1 | 1 | 1 | OK | leave | default | 7.3 | Only bitmap heap scans use it in version 16, and none of the heaviest statements has one. If ever needed the ceiling is 62,400 IOPS x 0.5 ms = 31, not 200. |
| jit |   | on | on | on | on | on | on | OK | leave | default | 7.3 | The board costs 71,244, about 88,000 with Rock Hill, under the 100,000 where jit starts. The close costs 52 million and its plan shows no JIT section, so it looks inactive here anyway. |

**Sheet: Inputs**

| Inputs: facts taken from the folder |   |   |   |
|---|---|---|---|
| Blue = typed in from a source file. Change them here only. |   |   |   |
| Input | Value | Unit | Source |
| Hosts |   |   |   |
| icdb01 MemTotal | 131476312 | kB | host\_facts\_icdb01\_icdb02.txt |
| icdb02 MemTotal | 98712604 | kB | host\_facts\_icdb01\_icdb02.txt |
| Swap, each host | 8388604 | kB | host\_facts\_icdb01\_icdb02.txt |
| vm.overcommit\_ratio (mode 2) | 0.5 |   | host\_facts\_icdb01\_icdb02.txt. Not ours to change (6.1) |
| Huge page size | 2048 | kB | host\_facts\_icdb01\_icdb02.txt |
| Not PostgreSQL, icdb01 | 5.6 | GiB | host\_facts\_icdb01\_icdb02.txt, busiest point of Mon 3 Aug |
| Not PostgreSQL, icdb02 as standby | 3.4 | GiB | host\_facts\_icdb01\_icdb02.txt |
| Not PostgreSQL, icdb02 after a takeover | 5.6 | GiB | Assumed: pgBackRest and the rest of icdb01's work move with the role |
| Backend private memory, normal | 9 | MB | host\_facts\_icdb01\_icdb02.txt, smaps |
| Backend private memory, billing\_batch and its workers, today | 180 | MB | host\_facts\_icdb01\_icdb02.txt, smaps. They hold every partition open |
| pg\_wal file system | 100 | GB | host\_facts\_icdb01\_icdb02.txt, df. Same size on both hosts. No free space in vg\_wal |
| Limits from ITS-DB-07 rev D |   |   |   |
| Commit ceiling | 0.85 |   | 2.4 |
| Crash recovery limit | 600 | s | 3.1 |
| Scan commit p95 limit | 15 | ms | 3.3 |
| pg\_wal fill limit | 0.8 |   | 4.1 |
| Standby outage to cover | 4 | h | 4.2 |
| Dead rows limit | 0.1 |   | 5.1 |
| Maintenance writes to the data LUN | 60 | MB/s | 5.2. Read as 60,000,000 bytes/s, the stricter reading |
| Growth |   |   |   |
| textile\_item rows today | 6214830 | rows | icdb01\_table\_stats\_2026-08-05.csv |
| Rock Hill tagged pieces | 1480000 | rows | rock\_hill\_onboarding\_rev6.xlsx, Volumes |
| Growth in pieces | 1.2381 | x | Used for anything that scans items or history |
| Raw reads per piece pass | 3.2 |   | rock\_hill\_onboarding\_rev6.xlsx, Volumes. No de-dupe at the reader |
| Share of Rock Hill full volume to plan for | 1 |   | 2.1. Ramp is 40% wk of 14 Sep, 70% wk of 21 Sep, 100% from 5 Oct |
| Day partitions per table | 731 | days | icdb01\_table\_stats\_2026-08-05.csv, 13 Aug 2024 to 13 Aug 2026 |
| Plants today | 3 |   |   |
| Plants after Rock Hill | 4 |   |   |
| Indexes on scan\_event / piece\_pass, together | 12 |   | Table stats: 8 and 4 |
| Sessions |   |   |   |
| App nodes after Wed 2 Sep | 3 |   | Cutover plan: icapp03 is a clone with the same ini |
| pool\_size rfid\_scan | 40 |   | pgbouncer.ini. Pools are per user and database, SHOW POOLS confirms it |
| pool\_size rfid\_web (webapp and cust\_portal each get one) | 25 |   | pgbouncer.ini. Pools are per user and database, SHOW POOLS confirms it |
| pool\_size rfid\_route | 15 |   | pgbouncer.ini. Pools are per user and database, SHOW POOLS confirms it |
| reserve\_pool\_size, added to each pool | 5 |   | pgbouncer.ini. In use on 5 Aug: rfid\_scan had 45 server sessions |
| Direct: label\_print after Rock Hill | 24 |   | rock\_hill\_onboarding\_rev6.xlsx, Connections |
| Direct: billing\_batch | 6 |   | rock\_hill\_onboarding\_rev6.xlsx, Connections |
| Direct: edi\_sync | 2 |   | rock\_hill\_onboarding\_rev6.xlsx, Connections |
| Direct: pgBackRest | 2 |   | rock\_hill\_onboarding\_rev6.xlsx, Connections |
| Direct: pgmonitor | 3 |   | rock\_hill\_onboarding\_rev6.xlsx, Connections |
| Direct: Admin, Jack, vendor support | 5 |   | rock\_hill\_onboarding\_rev6.xlsx, Connections |
| report\_ro sessions on icdb02 in a takeover | 2 |   | Assumed: the loss report plus one more. One was seen |
| Staging crash test, 22 Jul (run C2) |   |   |   |
| WAL replayed | 5712 | MB | staging\_replay\_july.xlsx, Crash test: redo 6B2/1D4C0A60 to 6B3/824C0A60 |
| Redo time | 248.35 | s | Same log, "redo done" |
| File sync before redo | 38.1 | s | Same log, 10:44:11.2 to 10:44:49.3 |
| End-of-recovery checkpoint | 56.55 | s | Same log |
| Redo rate | 22.9998 | MB/s |   |
| Month-end close |   |   |   |
| Reads during the close, 31 Jul 18:02 to 20:53 | 255725 | reads | icdb01\_metrics\_5min.csv, scan\_event\_ins |
| Relations locked during the close, peak | 41195 |   | icdb01\_metrics\_5min.csv, 31 Jul |
| Relations locked outside the close, peak | 1071 |   | icdb01\_metrics\_5min.csv |
| Vacuum log, 3 to 5 Aug, textile\_item |   |   |   |
| Buffer hits per lap | 1536164 | pages | icdb01\_autovacuum\_aug03-05.log, largest of the 15 full laps |
| Buffer misses per lap | 369102 | pages | icdb01\_autovacuum\_aug03-05.log, largest of the 15 full laps |
| Pages dirtied per lap | 441159 | pages | icdb01\_autovacuum\_aug03-05.log, largest of the 15 full laps |

… (10 more rows in the original file)

**Sheet: Volume and WAL**

| Volume, checkpoints, crash recovery |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Answers: how much WAL at full four-plant volume, how far apart checkpoints can be, how long icdb01 takes to come back. |   |   |   |   |   |   |   |
| A. Busiest normal hour (rules 2.1, 2.2) |   |   |   |   |   |   |   |
| Busiest hour so far, reads | 905482 |   |   |   |   |   |   |
| which hour | 2026-07-27 06:00 |   |   |   |   |   |   |
| Busiest hour with Rock Hill, reads | 1177482 |   |   |   |   |   |   |
| which hour | 2026-07-27 06:00 |   |   |   |   |   |   |
| Reads in the staging hour (Tue 14 Jul 06:00) | 766541 |   |   |   |   |   |   |
| Forecast busiest hour against the staging hour | 1.5361 |   |   |   |   |   |   |
| B. WAL per hour from the staging runs (staging\_replay\_july.xlsx). shared\_buffers runs at 10 min are on the Memory sheet |   |   |   |   |   |   |   |
| Run | Timeout (min) | WAL in the hour (GB) | Full-page share | Scan commit p95 (ms) | WAL that is not full pages (GB) |   |   |
| C1 | 5 | 27 | 0.67 | 21.4 | 8.91 |   |   |
| C2 | 10 | 20 | 0.56 | 13.3 | 8.8 |   |   |
| C3 | 15 | 17 | 0.48 | 12.4 | 8.84 |   |   |
| C4 | 20 | 15.2 | 0.42 | 12.1 | 8.816 |   |   |
| C5 (Tagwell) | 30 | 13.3 | 0.34 | 11.8 | 8.778 |   |   |
| Column F is the same 8.8 GB in every run, so the interval only changes the full-page part. Both parts scale with reads. |   |   |   |   |   |   |   |
| C. Which checkpoint interval works at the forecast busiest hour |   |   |   |   |   |   |   |
| Timeout (min) | WAL in the hour (GB) | of which extra vacuum laps | max\_wal\_size needed to stay on the timer (GB) | Recovery if not capped (s) | p95 on staging (ms) | p95 rule 3.3 | Recovery rule 3.1, not capped |
| 5 | 44.433 | 2.9584 | 7.0352 | 435.268 | 21.4 | fails | meets |
| 10 | 33.6803 | 2.9584 | 10.6654 | 633.695 | 13.3 | meets | needs the cap |
| 15 | 29.0721 | 2.9584 | 13.8092 | 805.534 | 12.4 | meets | needs the cap |
| 20 | 26.3071 | 2.9584 | 16.6611 | 961.42 | 12.1 | meets | needs the cap |
| 30 | 23.3885 | 2.9584 | 22.2191 | 1265.22 | 11.8 | meets | needs the cap |
| Shortest tested interval that meets 3.3 | 10 | min |   |   |   |   |   |
| Worst case is a crash just before a checkpoint finishes: timeout x (1 + completion target) of WAL to replay. |   |   |   |   |   |   |   |
| D. max\_wal\_size as the cap on recovery (rule 3.1) |   |   |   |   |   |   |   |
| Files today (tables + indexes) | 30890 | psql capture, pg\_class: 4,433 + 26,457 |   |   |   |   |   |
| Files Rock Hill adds | 10234 | One partition of each table per day, with indexes |   |   |   |   |   |
| File sync before redo, scaled for the files (s) | 50.7227 | Measured 38.1 s on staging |   |   |   |   |   |
| Most WAL that replays inside the limit (GB) | 10.049 | Redo rate and end checkpoint both scale with WAL |   |   |   |   |   |
| max\_wal\_size, whole GB, rounded down | 10 |   |   |   |   |   |   |
| WAL to replay, worst case, with the setting in force (GB) | 10 |   |   |   |   |   |   |
| file sync (s) | 50.7227 |   |   |   |   |   |   |
| redo (s) | 445.221 |   |   |   |   |   |   |
| end-of-recovery checkpoint (s) | 101.378 |   |   |   |   |   |   |
| Recovery time, worst case (s) | 597.322 | Limit 600. Thin, and deliberately pessimistic in the two lines above |   |   |   |   |   |
| Same, if file sync and end checkpoint do not grow (s) | 539.871 | Staging times used as measured |   |   |   |   |   |
| Before Rock Hill, today's busiest hour (s) | 486.405 |   |   |   |   |   |   |
| Tagwell: 30 min and 64 GB (s) | 1265.22 |   |   |   |   |   |   |
| E. Checkpoint spacing in the busiest hour with the cap |   |   |   |   |   |   |   |
| WAL per read at the chosen interval (GB per million) | 26.0912 | Straight line between tested intervals |   |   |   |   |   |
| Extra vacuum laps from the new scale factor (laps per million reads) | 1.7946 | One lap per s x rows dead rows. Today's laps are already in the staging WAL |   |   |   |   |   |
| WAL they add (GB per read) | 0 | Upper bound: log is from 3.5-minute checkpoints, so it has more full pages than we will see |   |   |   |   |   |
| WAL per read, all in (GB) | 0 |   |   |   |   |   |   |
| WAL in the forecast busiest hour (GB) | 33.6803 |   |   |   |   |   |   |
| Checkpoint spacing in that hour (min) | 9.3761 | Below the timeout means the cap starts it a little early |   |   |   |   |   |
| p95 at that spacing, straight line between C1 and C2 (ms) | 14.3108 | Estimate. Rock Hill volume has not been replayed |   |   |   |   |   |
| Reads per hour up to which checkpoints stay on the timer | 1,104,016.10 |   |   |   |   |   |   |
| Hours in the five weeks that would go over it | 9 | Out of 863 |   |   |   |   |   |

**Sheet: Memory**

| Memory with every pool and service at its ceiling |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Rules 2.3, 2.4 and 2.5. Memory is the ceiling a setting allows, not what a quiet day uses. |   |   |   |   |   |   |   |   |   |
| A. Huge pages and the commit limit |   |   |   |   |   |   |   |   |   |
|   | icdb01 | icdb02 |   |   |   |   |   |   |   |
| shared\_buffers (GB) | 32 | 24 |   |   |   |   |   |   |   |
| Sessions allowed at first start | 450 | 900 | icdb02 first starts with 900 (change record, step 3) |   |   |   |   |   |   |
| Shared memory needed (2 MB pages) | 16816 | 12680 |   |   |   |   |   |   |   |
| vm.nr\_hugepages, +0.5%, rounded up to 50 | 16950 | 12750 |   |   |   |   |   |   |   |
| Reserved (GiB) | 33.1055 | 24.9023 |   |   |   |   |   |   |   |
| Commit limit after the reservation (GiB) | 54.1401 | 42.6187 | (RAM - huge pages) x 50% + swap. Huge pages are outside the commit count, and they also lower the limit. |   |   |   |   |   |   |
| 85% of it (GiB) | 46.019 | 36.2259 |   |   |   |   |   |   |   |
| B. Committed memory, everything busy at once (MB) |   |   |   |   |   |   |   |   |   |
| Role | Sessions | Private MB | Sorts in plan | Hashes in plan | work\_mem | MB each | MB total, ours | work\_mem Tagwell | MB total, Tagwell |
| scan\_gw | 135 | 9 | 1 | 0 | 8 | 17 | 2295 | 128 | 18495 |
| webapp (dispatch board) | 90 | 9 | 1 | 1 | 32 | 105 | 9450 | 128 | 35370 |
| cust\_portal | 90 | 9 | 1 | 1 | 8 | 33 | 2970 | 128 | 35370 |
| route\_app | 60 | 9 | 1 | 1 | 8 | 33 | 1980 | 128 | 23580 |
| label\_print | 24 | 9 | 1 | 0 | 8 | 17 | 408 | 128 | 3288 |
| edi\_sync, backup, pgmonitor, admin | 12 | 9 | 1 | 0 | 8 | 17 | 204 | 128 | 1644 |
| billing\_batch sessions | 6 | 240 | 1 | 2 | 64 | 560 | 3360 | 64 | 3360 |
| billing\_batch parallel workers | 12 | 240 | 1 | 2 | 64 | 560 | 6720 | 64 | 4480 |
| Autovacuum workers | 3 | 9 |   |   | 64 | 73 | 219 | 1024 | 8264 |
| One index build by an admin | 1 |   |   |   | 512 | 512 | 512 | 2048 | 2048 |
| Background processes | 10 | 9 |   |   |   | 9 | 90 |   | 90 |
| PostgreSQL, all roles (MB) | 417 |   |   |   |   |   | 28208 |   | 135989 |
| Sorts count 1 x work\_mem, hashes 2 x. Nodes are from heaviest\_statements\_by\_role.txt. Billing private memory grows with the partitions, 180 to 240 MB. |   |   |   |   |   |   |   |   |   |
| C. Against the limit (GiB) |   |   |   |   |   |   |   |   |   |
|   | icdb01 | icdb02 after takeover |   |   |   | Tagwell, icdb01 |   |   |   |
| PostgreSQL | 27.5469 | 27.5469 |   |   |   | 132.802 |   |   |   |
| report\_ro on icdb02, plan not on file: billing shape | 0 | 1.0938 |   |   |   |   |   |   |   |
| Not PostgreSQL | 5.6 | 5.6 |   |   |   | 5.6 |   |   |   |
| Shared memory outside huge pages | 0 | 0 |   |   |   | 51.2051 | Tagwell says huge\_pages = try and reserves none, so 50 GB of shared\_buffers counts here |   |   |
| Committed | 33.1469 | 34.2406 |   |   |   | 189.607 |   |   |   |
| 85% of the commit limit | 46.019 | 36.2259 |   |   |   | 60.0889 |   |   |   |
| Spare | 12.8722 | 1.9852 |   |   |   | -129.518 |   |   |   |
| Share of the full commit limit | 0.6122 | 0.8034 |   |   |   | 2.6821 |   |   |   |
| effective\_cache\_size, rounded down to 8 GB | 88 | 56 |   |   |   |   |   |   |   |
| D. shared\_buffers: what fits, what helps |   |   |   |   |   |   |   |   |   |
| shared\_buffers (GB) | 2 MB pages, measured | p95 (ms) | Dispatch board p95 (ms) | Data reads (MB/s) | 85% limit icdb01 | Fits icdb01 | 85% limit icdb02 | Fits icdb02 |   |
| 8 | 4258 | 19.6 | 842 | 141 | 56.5195 | yes | 43.1985 | yes |   |
| 16 | 8444 | 15.8 | 655 | 74 | 53.0332 | yes | 39.7122 | yes |   |
| 24 | 12622 | 13.9 | 588 | 39 | 49.5469 | yes | 36.2259 | yes |   |
| 32 | 16816 | 13.3 | 561 | 23 | 46.019 | yes | 32.698 | no |   |
| 40 | 20994 | 13.2 | 558 | 20 | 42.5742 | yes | 29.2117 | no |   |
| 48 | 25172 | 13.4 | 560 | 18 | 39.0879 | yes | 25.7254 | no |   |
| 50 | 26217 |   |   |   | 38.2163 | yes | 24.8538 | no |   |
| Smallest size within 0.2 ms of the best p95 | 32 |   |   |   |   |   |   |   |   |
| Calculated: icdb01 / icdb02 | 32 | 24 |   |   |   |   |   |   |   |
| Pages: PostgreSQL 16 asked for shared\_memory\_size\_in\_huge\_pages with these settings. For today's settings it gives 4,221, the same as pg\_settings on both hosts. |   |   |   |   |   |   |   |   |   |
| E. work\_mem where it matters |   |   |   |   |   |   |   |   |   |
| Dispatch board sort, on disk today (MB) | 11.5234 | heaviest\_statements\_by\_role.txt |   |   |   |   |   |   |   |
| In-memory size / on-disk size for the same rows | 1.97 | Measured: 182,417 rows of this shape sorted in PostgreSQL 16, 17,546 kB in memory against 8,928 kB on disk |   |   |   |   |   |   |   |
| Needed with Rock Hill (MB) | 28.1072 |   |   |   |   |   |   |   |   |
| work\_mem for webapp, rounded up to 8 | 32 |   |   |   |   |   |   |   |   |
| Largest sort or hash in the other interactive roles (MB) | 0.3 | cust\_portal hash, 297 kB |   |   |   |   |   |   |   |
| Close: hash size today, 4 batches of 117.7 MB (MB) | 459.898 | textile\_item hash in step 1 |   |   |   |   |   |   |   |
| work\_mem for one batch with Rock Hill (MB) | 284.709 |   |   |   |   |   |   |   |   |
| work\_mem icdb02 has room for (MB) | 84.3288 | Spare spread over every billing process and report |   |   |   |   |   |   |   |
| Share of step 1 spent reading partitions | 0.6269 | work\_mem does not touch this part. More workers do |   |   |   |   |   |   |   |

**Sheet: Connections and locks**

| Sessions, worker processes and the lock table |   |   |   |   |
|---|---|---|---|---|
| A. Sessions at the ceiling |   |   |   |   |
|   | Per node | Nodes | Sessions |   |
| scan\_gw: pool + reserve | 45 | 3 | 135 |   |
| webapp | 30 | 3 | 90 |   |
| cust\_portal | 30 | 3 | 90 |   |
| route\_app | 20 | 3 | 60 |   |
| Direct to 5432 (label, billing, EDI, backup, monitoring, admin) |   |   | 42 |   |
| All sessions |   |   | 417 |   |
| superuser\_reserved\_connections |   |   | 3 |   |
| max\_connections: +5%, rounded up to 50 |   |   | 450 |   |
| Tagwell's 200: sessions refused |   |   | 220 | The walsender has its own slot (max\_wal\_senders) and is not counted. |
| B. Lock table size |   |   |   |   |
|   | Today | 450 sessions, 64 locks | As set |   |
| max\_connections | 900 | 450 | 450 |   |
| max\_worker\_processes | 8 | 8 | 13 |   |
| autovacuum workers + launcher | 4 | 4 | 4 |   |
| max\_wal\_senders | 10 | 10 | 10 |   |
| max\_locks\_per\_transaction | 64 | 64 | 576 |   |
| Room for locked objects | 59008 | 30208 | 274752 |   |
| Room for holders (2 per object) | 118016 | 60416 | 549504 |   |
| C. What a 24-month look-back locks |   |   |   |   |
|   | Today | After Rock Hill |   |   |
| Table roots and their indexes | 14 | 14 |   |   |
| Day level: tables and their indexes | 10234 | 10234 |   |   |
| Plant partitions and their indexes | 30702 | 40936 |   |   |
| One session, all partitions | 40950 | 51184 | Measured peak 41,195, less ordinary traffic. The count matches. |   |
| Everything else, scaled for app nodes | 1071 | 1606.5 |   |   |
| Locked objects at the peak | 42021 | 52790.5 |   |   |
| Holders: six billing sessions all holding the lot |   | 307104 |   |   |
| 12 workers, each table partition and one index |   | 140352 |   |   |
| loss report after a takeover |   | 51184 |   |   |
| everything else |   | 1606.5 |   |   |
| Holders, total |   | 500246 |   |   |
| max\_locks\_per\_transaction: enough for both, rounded up to 64 |   | 576 |   |   |
| Sat 5 Sep: locks if every Rock Hill partition is made in one transaction |   | 20468 | Fits |   |

**Sheet: pg\_wal and outage**

| pg\_wal disk and a dead standby |   |   |
|---|---|---|
| Rules 4.1 and 4.2 |   |   |
| A. How much the slot may hold (rule 4.1) |   |   |
| 80% of the file system (GB) | 80 |   |
| max\_wal\_size, checkpoint WAL on top of the slot (GB) | 10 | WAL written between two checkpoint ends, plus recycled files waiting. The slot limit is only enforced when a checkpoint ends |
| Allowance for archive status files and timing (GB) | 2 | Judgement |
| max\_slot\_wal\_keep\_size (GB) | 68 |   |
| pg\_wal at worst with the standby dead | 0.8 | Limit 80% |
| B. How long an outage that covers (rule 4.2) |   |   |
| Worst 4 hours at full volume (GB of WAL) | 122.582 | Monday 05:00 to 09:00 |
| Short by (GB) | 54.5816 |   |
| Hours covered, worst start time | 2.0742 |   |
| in hours and minutes | 02:04 |   |
| Short by (hours) | 1.9258 |   |
| Start times out of all hours that are covered for 4 h | 0.8395 |   |
| pg\_wal size that would meet both rules (GB) | 170 | For the host refresh in Q1 2027 (6.2) |
| Same 4 hours at today's volume, three plants (GB) | 94.5271 | Already over the limit before Rock Hill |
| C. What happens past that point |   |   |
| icdb01 drops the slot's WAL at the next checkpoint and carries on. icdb02 gets the missing WAL from the pgBackRest archive through its restore\_command, then goes back to streaming. No rebuild, as long as the archive is complete. Tried on two PostgreSQL 16 test servers: the slot was "lost", the … |   |   |
| D. What no setting covers: the archive stops |   |   |
| Time to 80% full in the busiest hour if archiving fails (h) | 2.0784 | PostgreSQL keeps every unarchived file. max\_slot\_wal\_keep\_size does not apply to it |
| Time to a full disk (h) | 2.6722 | At that point icdb01 stops |

**Sheet: Vacuum**

| Vacuum: dead rows and write rate |   |   |   |
|---|---|---|---|
| Rules 5.1 and 5.2 |   |   |   |
| A. Write budget (rule 5.2) |   |   |   |
|   | Ours | Tagwell | Note |
| autovacuum\_vacuum\_cost\_delay (ms) | 2 | 2 |   |
| Highest cost limit under 60 MB/s | 292.969 |   | Every page dirtied costs 20 points and is 8,192 bytes |
| autovacuum\_vacuum\_cost\_limit, rounded down to 20 | 280 | 2000 |   |
| Most it can write, all workers together (MB/s) | 57.344 | 409.6 | Today: 200 points every 20 ms, 4 MB/s. One vacuum of textile\_item takes 20 to 27 minutes |
| B. Dead rows on textile\_item (rule 5.1) |   |   |   |
| textile\_item rows with Rock Hill | 7694830 |   |   |
| 10% of that | 769483 |   |   |
| Cost of one lap (points) | 14050364 |   | Today this accounts for 1,243 of the 1,352 s of the lap that ended Mon 3 Aug 05:52 |
| Lap time with all three workers sharing the budget (s) | 354.079 |   | Alone it is about a third of this |
| Rows that die while we wait and while it runs, busiest hour | 135436 |   | 60 s is autovacuum\_naptime |
| Reads during a four-plant close | 334863 |   | 31 Jul, stretched for 24% more history, plus Rock Hill Wed 18:00 on. The close holds one snapshot throughout |
| Highest scale factor, busiest hour | 0.0824 |   |   |
| Highest scale factor, month-end close | 0.0565 |   | The tighter one |
| autovacuum\_vacuum\_scale\_factor, rounded down to 0.01 | 0.05 |   |   |
| Peak dead rows in the busiest hour | 0.0676 |   |   |
| Peak dead rows at the end of the close | 0.0935 |   |   |
| Peak dead rows measured today | 0.4242 |   | 2,636,025 on Mon 6 Jul 08:30. Over 10% in 60% of all samples in the file |
| C. Are three workers enough? |   |   |   |
| textile\_item laps in the busiest hour | 3.0604 |   |   |
| Budget used by those laps | 0.0853 |   | The rest is for the other tables |
| D. autovacuum\_work\_mem |   |   |   |
| Memory for the dead row list at the 10% limit (MB) | 4.403 |   | 6 bytes per dead row in version 16 |
| Set, in steps of 64 MB | 64 |   |   |
| E. Transaction IDs |   |   |   |
| Used per day | 83740.7 |   | Vacuum cutoffs in the log, Mon 3 Aug 00:19 to Wed 5 Aug 22:40 |
| Years to reach 200 million with Rock Hill | 5.2848 |   |   |
| F. The loss report is what stops vacuum today |   |   |   |
| Morning | Vacuum cutoff stuck at XID | Laps that removed nothing | Evidence |
| Mon 3 Aug | 1206661369 | 5 |   |
| Tue 4 Aug | 1206749059 | 5 |   |
| Wed 5 Aug | 1206827321 | 5 | icdb02 reported backend\_xmin 1206827321 at 06:44 that morning, from the loss report started 05:22 |
| G. Other tables over a million rows (rule 5.1) |   |   |   |
| Table | Rows | Dead rows per textile\_item read | Peak dead rows, end of a four-plant close |
| cart\_location | 1286637 | 0.1123 | 0.0792 |
| delivery\_ticket | 1011872 | 0.0029 | 0.051 |
| delivery\_ticket\_line | 11870976 | 0.038 | 0.0511 |
| garment\_wear\_count | 4102877 | 0.0895 | 0.0573 |
| item\_assignment | 5987412 | 0.0113 | 0.0506 |
| route\_stop\_event | 9477264 | 0.0077 | 0.0503 |
| wash\_load | 2911806 | 0.0132 | 0.0515 |
| Updates plus deletes against those on textile\_item, icdb01\_table\_stats\_2026-08-05.csv. Day partitions are insert-only and have no dead rows. |   |   |   |

**Sheet: Loss report**

| Loss report on icdb02: landing time and WAL that piles up while it runs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| With hot\_standby\_feedback off, icdb02 pauses replay while the report reads. WAL keeps arriving and waits in /pgwal on icdb02. |   |   |   |   |   |   |   |   |
| Worst run, on the busiest Monday (27 Jul) | Today, three plants | Mon 7 Sep: history loaded, not live | Wk of 14 Sep, 40% | Wk of 21 Sep, 70% | Full volume, 05:22 | Full volume, start 00:30 |   |   |
| Share of Rock Hill volume | 0 | 0 | 0.4 | 0.7 | 1 | 1 |   |   |
| Report starts | 05:22 | 05:22 | 05:22 | 05:22 | 05:22 | 00:30 |   |   |
| Longest run (s) | 9860 | 12208.1 | 12208.1 | 12208.1 | 12208.1 | 12208.1 |   |   |
| Lands, longest run | 08:06 | 08:45 | 08:45 | 08:45 | 08:45 | 03:53 |   |   |
| Lands, average run | 07:43 | 08:17 | 08:17 | 08:17 | 08:17 | 03:25 |   |   |
| In by 08:30 on the longest run? | yes | no | no | no | no | yes |   |   |
| WAL that arrives while it runs (GB) | 67.456 | 80.6721 | 90.518 | 97.9025 | 105.287 | 5.6729 |   |   |
| /pgwal on icdb02 at the end of it | 0.7746 | 0.9067 | 1.0052 | 1.079 | 1.1529 | 0.1567 |   |   |
| Under 80%? | yes | no | no | no | no | yes |   |   |
| Time to replay that before icdb02 could take over (min) | 50.0547 | 59.8615 | 67.1676 | 72.6471 | 78.1267 | 4.2095 |   |   |
| max\_standby\_streaming\_delay: longest run, whole hours | 4 |   |   |   |   |   |   |   |
| Hour of the day: share of it the report is running | Today, three plants | Mon 7 Sep: history loaded, not live | Wk of 14 Sep, 40% | Wk of 21 Sep, 70% | Full volume, 05:22 | Full volume, start 00:30 | Reads today | Rock Hill reads |
| 0 | 0 | 0 | 0 | 0 | 0 | 0.5 | 44922 | 1920 |
| 1 | 0 | 0 | 0 | 0 | 0 | 1 | 35300 | 1600 |
| 2 | 0 | 0 | 0 | 0 | 0 | 1 | 35252 | 1600 |
| 3 | 0 | 0 | 0 | 0 | 0 | 0.8911 | 109674 | 3840 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 | 625211 | 20800 |
| 5 | 0.6333 | 0.6333 | 0.6333 | 0.6333 | 0.6333 | 0 | 853094 | 150400 |
| 6 | 1 | 1 | 1 | 1 | 1 | 0 | 905482 | 272000 |
| 7 | 1 | 1 | 1 | 1 | 1 | 0 | 837745 | 289600 |
| 8 | 0.1056 | 0.7578 | 0.7578 | 0.7578 | 0.7578 | 0 | 708394 | 268800 |
| 9 | 0 | 0 | 0 | 0 | 0 | 0 | 520915 | 220800 |
| 10 | 0 | 0 | 0 | 0 | 0 | 0 | 387357 | 169600 |
| 11 | 0 | 0 | 0 | 0 | 0 | 0 | 322944 | 120000 |
| 12 | 0 | 0 | 0 | 0 | 0 | 0 | 278988 | 89600 |
| 13 | 0 | 0 | 0 | 0 | 0 | 0 | 249888 | 60800 |
| 14 | 0 | 0 | 0 | 0 | 0 | 0 | 217982 | 44800 |
| 15 | 0 | 0 | 0 | 0 | 0 | 0 | 181330 | 30400 |
| 16 | 0 | 0 | 0 | 0 | 0 | 0 | 154841 | 19200 |
| 17 | 0 | 0 | 0 | 0 | 0 | 0 | 128075 | 12800 |
| 18 | 0 | 0 | 0 | 0 | 0 | 0 | 110331 | 8000 |
| 19 | 0 | 0 | 0 | 0 | 0 | 0 | 90793 | 6400 |
| 20 | 0 | 0 | 0 | 0 | 0 | 0 | 81119 | 4800 |
| 21 | 0 | 0 | 0 | 0 | 0 | 0 | 75319 | 3840 |
| 22 | 0 | 0 | 0 | 0 | 0 | 0 | 65197 | 3200 |
| 23 | 0 | 0 | 0 | 0 | 0 | 0 | 54382 | 2560 |

**Sheet: Tagwell values**

| Tagwell guide TS7-DBG-004, value by value |   |   |   |   |   |
|---|---|---|---|---|---|
| Parameter | Tagwell | Ours, icdb01 | Ours, icdb02 | Verdict | Reason |
| shared\_buffers | 40% of RAM (50 GB) | 32 GB | 24 GB | no | Staging gained nothing past 32 GB. 50 GB without reserved huge pages is most of the commit limit on its own. |
| effective\_cache\_size | 75% of RAM | 88 GB | 56 GB | close | Similar result, worked out from what is really left over. |
| work\_mem | 128MB | 8 MB | 8 MB | no | With every pool busy the database and host would commit 190 GiB against a ceiling of 60. Only the dispatch board needs more, and it gets 32 MB by role. |
| maintenance\_work\_mem | 2GB | 512 MB | 512 MB | no | Our largest index fits in 512 MB. Version 16 vacuum cannot use more than 1 GB. |
| huge\_pages | try | on | on | part | We want it to fail loudly, and Tagwell does not mention reserving the pages. |
| max\_connections | 200 with a pooler | 450 | 450 | no | Three nodes and the direct services reach 417 sessions. 200 would refuse 220 of them. |
| checkpoint\_timeout | 30min | 10 min | 10 min | no | Worst crash recovery would be 21.1 minutes against a limit of 10. |
| max\_wal\_size | 64GB | 10 GB | 10 GB | no | Takes the cap off recovery time. With the slot limit it also would not fit in 80% of a 100 GB pg\_wal. |
| checkpoint\_completion\_target | 0.9 | 0.9 | 0.9 | yes | Already the value. |
| synchronous\_commit | off | on | on | no | Breaks 3.2: a scan could be acknowledged and then lost in a crash. |
| autovacuum\_max\_workers | 8 | 3 | 3 | no | The budget is shared, so eight workers do not vacuum faster. Up to 8 GB more memory. |
| autovacuum\_vacuum\_cost\_limit | 2000 | 280 | 280 | no | Allows 410 MB/s of writes against a limit of 60 (the SAN is shared with the plant PLC historians). |
| autovacuum\_vacuum\_cost\_delay | 2ms | 2 ms | 2 ms | yes | Taken. Needs the old 20 ms reset in postgresql.auto.conf. |
| autovacuum\_vacuum\_scale\_factor | 0.05 | 0.05 | 0.05 | yes | Same number, and our own calculation gives it. |
| autovacuum\_freeze\_max\_age | 1500000000 | 200000000 | 200000000 | no | We would take about 5 years to reach the default. 1.5 billion leaves little before the 1.6 billion emergency mode. |
| random\_page\_cost | 1.1 | 4 | 4 | not yet | Probably right for this storage. Changes query plans, and the close and the loss report have not been tested with it. A conf line would be ignored: the database setting wins. |
| effective\_io\_concurrency | 200 | 1 | 1 | no | Nothing on file uses it. Our storage tops out at about 31. |
| jit | off | on | on | no change | Looks inactive here already. Nothing to gain. |
| hot\_standby\_feedback (section 4) | on | off | off | no | This is what lets dead rows on the item table climb to 42%. |
| Pasted in as it stands, five of these lines would be ignored: work\_mem, maintenance\_work\_mem, max\_wal\_size and autovacuum\_vacuum\_cost\_delay are overridden by postgresql.auto.conf, and random\_page\_cost by the database setting. |   |   |   |   |   |

**Sheet: Assumptions**

| Assumptions, and what would change if they are wrong |   |   |
|---|---|---|
| # | Assumed | If it is wrong |
| 1 | Paths and names: data directory /pgdata/16/data (from pg\_settings), settings folder /pgdata/16/data/conf.d, service postgresql-16, Red Hat package paths. The steps check the first three before touching anything. | Use the real names in the same commands. |
| 2 | icapp03 has exactly the same pools as the other two nodes (cutover plan), so three nodes at full reserve. | Each further node adds 125 sessions. |
| 3 | WAL and dead rows scale with reads. In the metrics WAL per read is the same in quiet and busy hours, and dead rows equal reads. | Rock Hill has never been replayed. Check the first full-volume Monday, 5 Oct. |
| 4 | The end-of-recovery checkpoint grows with the WAL replayed, and the file sync with the number of files. Staging only gives one point for each. | If they do not grow, recovery is about a minute quicker than shown. |
| 5 | Redo on icdb01 runs at the staging rate. Same CPU and SAN tier (Jack). | Slower redo breaks 3.1. Repeat the power-off test before 5 Oct with staging traffic at 1.5x. |
| 6 | The loss report, the close and their partitions grow in step with pieces, 24%. Jack loads 24 months of Rock Hill history on 5 and 6 Sep, so the report grows from 7 Sep, before go-live. | If the report scans only recent days it grows later and less. |
| 7 | report\_ro has no statement on file. In a takeover we count two sessions shaped like the close. | Jack can pull the real plan from the icdb02 log (auto\_explain is on there). |
| 8 | The month-end close counts as normal production. The REINDEX on 19 Jul does not. | Counting the REINDEX would only raise WAL. The 10 GB cap holds recovery in that case too. |
| 9 | After a takeover icdb02 carries icdb01's non-PostgreSQL load too, 5.6 GiB instead of 3.4. | If not, icdb02 has 2.2 GiB more spare. |
| 10 | 60 MB/s is meant as decimal megabytes. | If binary, the cost limit could be 300. |
| 11 | The pgBackRest archive keeps at least several days of WAL. Retention is not in the folder. | Without it, a standby outage longer than the slot covers means a rebuild. |
| 12 | CPU: the busiest sample was 70% on icdb01 with three plants. Scaled by reads, about 91% at full volume, and more than icdb02's 12 cores have. No setting here adds cores. | Rule 2.5 lets icdb02 run slower. Watch icdb01 from 21 Sep. |

**Sheet: Hourly data**

| Hourly totals from icdb01\_metrics\_5min.csv, with Rock Hill added |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per clock hour, 1 Jul to 5 Aug. Counters read at the 5-minute samples and interpolated to the hour. |   |   |   |   |   |   |   |   |   |   |   |
| Hour start | Weekday | Hour | WAL measured (GB) | Reads measured | Counted? | Rock Hill reads | Forecast reads | Forecast WAL (GB) | WAL, 4 h from here (GB) | Hours the slot covers (max 4) | Not counted: Sun 19 Jul 01:00 and 02:00, one-off REINDEX (rule 2.2). |
| 2026-07-01 | 3 | 0 | 2.138 | 39087 | yes | 1600 | 40687 | 1.1638 | 5.8083 | 4 |   |
| 2026-07-01 01:00 | 3 | 1 | 1.744 | 30675 | yes | 1280 | 31955 | 0.914 | 20.9652 | 4 |   |
| 2026-07-01 02:00 | 3 | 2 | 1.797 | 31853 | yes | 1280 | 33133 | 0.9477 | 44.6518 | 4 |   |
| 2026-07-01 03:00 | 3 | 3 | 4.721 | 94085 | yes | 3200 | 97285 | 2.7827 | 72.3373 | 3.8485 |   |
| 2026-07-01 04:00 | 3 | 4 | 26.241 | 552980 | yes | 17600 | 570580 | 16.3207 | 98.1789 | 2.9457 |   |
| 2026-07-01 05:00 | 3 | 5 | 34.941 | 733650 | yes | 126400 | 860050 | 24.6006 | 105.957 | 2.5159 |   |
| 2026-07-01 06:00 | 3 | 6 | 36.664 | 772554 | yes | 228480 | 1001034 | 28.6333 | 98.855 | 2.4458 |   |
| 2026-07-01 07:00 | 3 | 7 | 35.85 | 757520 | yes | 243200 | 1000720 | 28.6243 | 83.3908 | 2.873 |   |
| 2026-07-01 08:00 | 3 | 8 | 29.321 | 616569 | yes | 225920 | 842489 | 24.0983 | 65.2303 | 4 |   |
| 2026-07-01 09:00 | 3 | 9 | 20.384 | 426177 | yes | 185600 | 611777 | 17.4991 | 49.7728 | 4 |   |
| 2026-07-01 10:00 | 3 | 10 | 15.278 | 317999 | yes | 142400 | 460399 | 13.1691 | 39.9759 | 4 |   |
| 2026-07-01 11:00 | 3 | 11 | 12.751 | 265019 | yes | 100800 | 365819 | 10.4638 | 33.2578 | 4 |   |
| 2026-07-01 12:00 | 3 | 12 | 11.016 | 226888 | yes | 75200 | 302088 | 8.6408 | 28.0604 | 4 |   |
| 2026-07-01 13:00 | 3 | 13 | 10.582 | 218071 | yes | 51200 | 269271 | 7.7021 | 23.6945 | 4 |   |
| 2026-07-01 14:00 | 3 | 14 | 9.159 | 187771 | yes | 37760 | 225531 | 6.451 | 19.3478 | 4 |   |
| 2026-07-01 15:00 | 3 | 15 | 7.771 | 158515 | yes | 25600 | 184115 | 5.2664 | 15.6876 | 4 |   |
| 2026-07-01 16:00 | 3 | 16 | 6.59 | 133456 | yes | 16000 | 149456 | 4.275 | 12.7561 | 4 |   |
| 2026-07-01 17:00 | 3 | 17 | 5.307 | 106427 | yes | 10880 | 117307 | 3.3554 | 10.6036 | 4 |   |
| 2026-07-01 18:00 | 3 | 18 | 4.562 | 90849 | yes | 6720 | 97569 | 2.7908 | 9.149 | 4 |   |
| 2026-07-01 19:00 | 3 | 19 | 3.883 | 76189 | yes | 5440 | 81629 | 2.3349 | 7.9901 | 4 |   |
| 2026-07-01 20:00 | 3 | 20 | 3.587 | 70042 | yes | 4160 | 74202 | 2.1225 | 7.0564 | 4 |   |
| 2026-07-01 21:00 | 3 | 21 | 3.272 | 63252 | yes | 3200 | 66452 | 1.9008 | 6.1059 | 4 |   |
| 2026-07-01 22:00 | 3 | 22 | 2.871 | 54494 | yes | 2560 | 57054 | 1.632 | 5.1295 | 4 |   |
| 2026-07-01 23:00 | 3 | 23 | 2.498 | 46749 | yes | 2240 | 48989 | 1.4013 | 4.417 | 4 |   |
| 2026-07-02 | 4 | 0 | 2.145 | 39372 | yes | 1600 | 40972 | 1.172 | 5.8715 | 4 |   |
| 2026-07-02 01:00 | 4 | 1 | 1.757 | 31034 | yes | 1280 | 32314 | 0.9243 | 21.2853 | 4 |   |
| 2026-07-02 02:00 | 4 | 2 | 1.752 | 30867 | yes | 1280 | 32147 | 0.9195 | 45.3879 | 4 |   |
| 2026-07-02 03:00 | 4 | 3 | 4.844 | 96639 | yes | 3200 | 99839 | 2.8558 | 73.8931 | 3.7997 |   |
| 2026-07-02 04:00 | 4 | 4 | 26.699 | 561604 | yes | 18240 | 579844 | 16.5857 | 99.5922 | 2.8968 |   |
| 2026-07-02 05:00 | 4 | 5 | 35.349 | 744075 | yes | 130880 | 874955 | 25.027 | 108.39 | 2.4745 |   |
| 2026-07-02 06:00 | 4 | 6 | 37.55 | 791903 | yes | 236800 | 1028703 | 29.4247 | 101.782 | 2.3948 |   |
| 2026-07-02 07:00 | 4 | 7 | 35.327 | 746452 | yes | 251840 | 998292 | 28.5548 | 86.0485 | 2.7634 |   |
| 2026-07-02 08:00 | 4 | 8 | 31.027 | 653511 | yes | 233920 | 887431 | 25.3838 | 68.6478 | 3.9419 |   |
| 2026-07-02 09:00 | 4 | 9 | 21.545 | 451913 | yes | 192000 | 643913 | 18.4183 | 52.2554 | 4 |   |
| 2026-07-02 10:00 | 4 | 10 | 15.856 | 331145 | yes | 147520 | 478665 | 13.6916 | 41.8083 | 4 |   |
| 2026-07-02 11:00 | 4 | 11 | 13.739 | 285633 | yes | 104320 | 389953 | 11.1541 | 34.683 | 4 |   |
| 2026-07-02 12:00 | 4 | 12 | 11.466 | 236263 | yes | 78080 | 314343 | 8.9914 | 28.7885 | 4 |   |
| 2026-07-02 13:00 | 4 | 13 | 10.977 | 225880 | yes | 52800 | 278680 | 7.9713 | 24.0674 | 4 |   |
| 2026-07-02 14:00 | 4 | 14 | 9.243 | 190519 | yes | 39040 | 229559 | 6.5662 | 19.6511 | 4 |   |
| 2026-07-02 15:00 | 4 | 15 | 7.694 | 157317 | yes | 26560 | 183877 | 5.2596 | 16.0639 | 4 |   |
| 2026-07-02 16:00 | 4 | 16 | 6.541 | 132654 | yes | 16640 | 149294 | 4.2704 | 13.308 | 4 |   |
| 2026-07-02 17:00 | 4 | 17 | 5.615 | 113083 | yes | 11200 | 124283 | 3.555 | 11.198 | 4 |   |
| 2026-07-02 18:00 | 4 | 18 | 4.881 | 97109 | yes | 7040 | 104149 | 2.979 | 9.5315 | 4 |   |
| 2026-07-02 19:00 | 4 | 19 | 4.167 | 82090 | yes | 5440 | 87530 | 2.5037 | 8.2684 | 4 |   |
| 2026-07-02 20:00 | 4 | 20 | 3.662 | 71365 | yes | 4160 | 75525 | 2.1603 | 7.2161 | 4 |   |
| 2026-07-02 21:00 | 4 | 21 | 3.251 | 62823 | yes | 3200 | 66023 | 1.8885 | 5.8034 | 4 |   |
| 2026-07-02 22:00 | 4 | 22 | 2.987 | 57111 | yes | 2880 | 59991 | 1.716 | 4.5126 | 4 |   |
| 2026-07-02 23:00 | 4 | 23 | 2.589 | 48501 | yes | 2240 | 50741 | 1.4514 | 3.3713 | 4 |   |
| 2026-07-03 | 5 | 0 | 1.443 | 24214 | yes | 1920 | 26134 | 0.7475 | 3.5672 | 4 |   |
| 2026-07-03 01:00 | 5 | 1 | 1.211 | 19298 | yes | 1600 | 20898 | 0.5978 | 13.2338 | 4 |   |
| 2026-07-03 02:00 | 5 | 2 | 1.17 | 18490 | yes | 1600 | 20090 | 0.5746 | 29.5087 | 4 |   |
| 2026-07-03 03:00 | 5 | 3 | 2.838 | 54068 | yes | 3520 | 57588 | 1.6472 | 50.0068 | 4 |   |
| 2026-07-03 04:00 | 5 | 4 | 16.505 | 344244 | yes | 19840 | 364084 | 10.4142 | 69.2802 | 3.9388 |   |
| 2026-07-03 05:00 | 5 | 5 | 21.26 | 447157 | yes | 142720 | 589877 | 16.8727 | 76.5871 | 3.5154 |   |
| 2026-07-03 06:00 | 5 | 6 | 22.769 | 478154 | yes | 258560 | 736714 | 21.0727 | 73.1022 | 3.6189 |   |
| 2026-07-03 07:00 | 5 | 7 | 21.736 | 456197 | yes | 275200 | 731397 | 20.9207 | 62.357 | 4 |   |
| 2026-07-03 08:00 | 5 | 8 | 17.44 | 364177 | yes | 255360 | 619537 | 17.7211 | 49.4831 | 4 |   |

… (806 more rows in the original file)

… (1 more sheets in the original file: Rock Hill profile)
