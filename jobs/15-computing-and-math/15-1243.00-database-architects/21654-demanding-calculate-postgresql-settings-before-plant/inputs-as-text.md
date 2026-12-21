# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ITS-DB-07\_database\_parameter\_standard\_revD.docx

[Open the file](inputs/ITS-DB-07_database_parameter_standard_revD.docx) · Word document, 39 KB

Applies to the RFID tracking database (rfidtrack) on icdb01 and icdb02. Approved by Dakota White, IT Operations Manager.

#### 1. Why we have this

The plants stop when the tracking database stops. Soil sort can run on reader buffers for about twelve minutes. After that, carts back up to the dock and somebody calls Gabriel. This standard says what the settings have to achieve. It leaves the values to whoever is doing the calculation.

#### 2. What to size for

2.1 Size for full forecast volume, including any plant with a signed go-live date.

2.2 Throughput is sized on the busiest normal production hour on record, not on an average. One-off maintenance is not normal production.

2.3 Memory is sized with every PgBouncer pool and every direct service at its ceiling, all busy at once, each session running the heaviest statement on file for its role.

2.4 On that basis, committed memory on the host (database and everything else) stays at or under 85% of the kernel commit limit. Huge pages are used for shared memory on database hosts with 64 GB or more.

2.5 icdb02 has to be able to take over the whole production load, month-end close included. It may run slower. It may not run out of memory.

#### 3. Recovery

3.1 After a crash or power loss at any moment, icdb01 accepts connections within 10 minutes of the PostgreSQL service starting. No exceptions for busy hours.

3.2 A scan that has been acknowledged to a reader is never lost.

3.3 95th percentile scan commit time is 15 ms or better on the staging replay.

#### 4. WAL volume

4.1 The pg_wal file system stays at or below 80% full in every foreseeable case, a dead standby included.

4.2 icdb02 may be down for up to 4 hours, at any time of day, and catch up without a rebuild. WAL for this is held on icdb01 by the replication slot.

#### 5. Table upkeep

5.1 On tables over one million rows, dead rows stay under 10% of live rows at all times of day.

5.2 Background maintenance (vacuum included) writes no more than 60 MB/s in total to the data LUN while any plant is running. The SAN is shared with the plant PLC historians.

#### 6. Operating system baseline

6.1 vm.overcommit_memory, vm.overcommit_ratio and swap belong to the server hardening baseline (ITS-SEC-02) and are not changed for a database request. Huge page reservation is the database team's to set.

6.2 RAM and disk allocations are fixed until the host refresh in Q1 2027.

#### 7. Making the change

7.1 Maintenance window is Sunday 01:00 to 03:00. icdb01 may be stopped for no more than 10 minutes in total inside it. icdb02 may be restarted as needed.

7.2 Our settings are kept as one file per host under conf.d, so that they can be read and compared. Role and database settings are listed in the change record.

7.3 Every value changed has a written calculation or a measurement behind it. "The vendor says so" is neither.

7.4 If a requirement in this standard cannot be met, the change record says which one, by how much and what is done about it. Dakota White signs those.

#### 8. Revisions

| Rev | Date        | Change                                                                                          |
|-----|-------------|-------------------------------------------------------------------------------------------------|
| A   | 14 Feb 2024 | First issue, two plants                                                                         |
| B   | 9 Oct 2024  | Hickory added                                                                                   |
| C   | 3 Nov 2025  | PgBouncer added in front of the app nodes. 2.3 reworded                                         |
| D   | 12 May 2026 | 4.1 and 4.2 added after the full disk on 2 April. 5.2 added at the request of plant engineering |

## TrackSuite7\_PostgreSQL\_tuning\_guide.pdf

[Open the file](inputs/TrackSuite7_PostgreSQL_tuning_guide.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Tagwell Systems  |  TrackSuite 7 PostgreSQL Tuning Guide  |  TS7-DBG-004  |  March 2026
Page 1
TrackSuite 7
PostgreSQL Tuning Guide for RFID tracking workloads
This guide gives starting values for TrackSuite 7 on PostgreSQL 14 to 17. The values come from our hosted
customers and from lab tests with eight portals. They assume a dedicated database server with at least 64 GB of
memory, SSD storage and a connection pooler. Customers running other software on the same host, or with their
own recovery targets, should adjust them.
1. Recommended values
Parameter
Value
Why
shared_buffers
40% of RAM
Keeps the item table and current-day partitions in
memory.
effective_cache_size
75% of RAM
Planner hint. Allocates nothing.
work_mem
128MB
The dispatch board and loss report sort and hash
large sets. Lower values cause temporary files.
maintenance_work_mem
2GB
Faster index builds.
huge_pages
try
Uses huge pages where the host offers them.
max_connections
200 with a pooler, 900
without
Each TrackSuite app node opens up to 300
sessions when no pooler is used.
checkpoint_timeout
30min
Fewer full-page images, less WAL.
max_wal_size
64GB
Prevents requested checkpoints during shift start.
checkpoint_completion_target
0.9
Spreads checkpoint writes.
synchronous_commit
off
Cuts scan commit time by more than half on
slower storage.
autovacuum_max_workers
8
More tables vacuumed at the same time.
autovacuum_vacuum_cost_limit
2000
Lets vacuum keep up with reader traffic.
autovacuum_vacuum_cost_delay
2ms
autovacuum_vacuum_scale_factor
0.05
TrackSuite updates each item on every read.
autovacuum_freeze_max_age
1500000000
Avoids anti-wraparound vacuums in the busy
season.
random_page_cost
1.1
SSD or flash SAN.
effective_io_concurrency
200
SSD or flash SAN.
jit
off
TrackSuite statements are short.
2. Notes on partitioning
TrackSuite 7 partitions scan_event and piece_pass by day, then by plant. New day partitions are created
seven days ahead by the housekeeping job. We support 13 to 36 months of online history. Statements that look
back by tag rather than by date read every partition that is online.
3. Notes on the connection pooler
PgBouncer in transaction mode is supported from TrackSuite 7.2. One PgBouncer runs on each application node.
Session-level SET statements are not carried between transactions, so TrackSuite does not issue any. The label

--- page 2 of 2 ---
Tagwell Systems  |  TrackSuite 7 PostgreSQL Tuning Guide  |  TS7-DBG-004  |  March 2026
Page 2
print service keeps prepared statements open and is not supported through the pooler.
4. Standby servers
Reports may be run on a hot standby. Set hot_standby_feedback = on there so that reports are not
cancelled by vacuum on the primary.
5. Support
Tagwell Support will ask for the output of pg_settings and a week of logs before looking at a performance case.
Values different from section 1 do not affect support entitlement.
```

## heaviest\_statements\_by\_role.txt

[Open the file](inputs/heaviest_statements_by_role.txt) · text, 9 KB

```
Heaviest statement on file for each role
EXPLAIN (ANALYZE, BUFFERS) taken with auto_explain on icdb01. Jack Yang, updated 4 Aug 2026.
One statement per role, the one with the most memory or temp use. SELECT lists and casts shortened.


=====================================================================================
billing_batch     month-end close, step 1, loss and replacement look-back (24 months)
                  the other five sessions price contract lines for the month and are lighter
Fri 31 Jul 2026 18:02 - 20:53
=====================================================================================
Finalize GroupAggregate  (cost=41187220.14..52210934.71 rows=8104400 width=58) (actual time=8114092.551..10241877.204 rows=1207733 loops=1)
  Group Key: ia.customer_id, ti.item_type_id, ia.contract_id
  Buffers: shared hit=81204417 read=37720914, temp read=2207184 written=2209310
  ->  Gather Merge  (cost=41187220.14..51825975.71 rows=32417600 width=58) (actual time=8114090.118..10238301.660 rows=3404219 loops=1)
        Workers Planned: 4
        Workers Launched: 2
        ->  Partial GroupAggregate  (cost=41186220.08..47963793.29 rows=8104400 width=58) (actual time=8109377.820..9988214.023 rows=1134740 loops=3)
              Group Key: ia.customer_id, ti.item_type_id, ia.contract_id
              ->  Sort  (cost=41186220.08..41277120.41 rows=36360132 width=34) (actual time=8109310.442..8901224.917 rows=24118210 loops=3)
                    Sort Key: ia.customer_id, ti.item_type_id, ia.contract_id, pp.epc
                    Sort Method: external merge  Disk: 1084216kB
                    Worker 0:  Sort Method: external merge  Disk: 1071848kB
                    Worker 1:  Sort Method: external merge  Disk: 1069304kB
                    ->  Hash Join  (cost=412877.65..33100244.97 rows=36360132 width=34) (actual time=20177.314..7641180.265 rows=24118210 loops=3)
                          Hash Cond: (pp.epc = ia.epc)
                          ->  Hash Join  (cost=213820.40..30880127.12 rows=37011204 width=26) (actual time=10088.107..6920457.551 rows=24480932 loops=3)
                                Hash Cond: (pp.epc = ti.epc)
                                ->  Parallel Append  (cost=0.00..27912004.60 rows=37203360 width=12) (actual time=0.214..6420448.102 rows=24702118 loops=3)
                                      ->  Parallel Seq Scan on piece_pass_20260727_p1 pp_2101  (cost=0.00..15177.18 rows=35210 width=12) (actual time=0.031..814.208 rows=30114 loops=2)
                                            Filter: ((stage = 5) AND (NOT returned))
                                      ->  Parallel Seq Scan on piece_pass_20260720_p1 pp_2080  (cost=0.00..14802.40 rows=33940 width=12) (actual time=0.029..790.771 rows=28870 loops=2)
                                            Filter: ((stage = 5) AND (NOT returned))
                                      [ 2,191 more partition scans, Subplans Removed: 0 ]
                                ->  Hash  (cost=113824.30..113824.30 rows=6214830 width=24) (actual time=10064.551..10064.553 rows=6214830 loops=3)
                                      Buckets: 4194304  Batches: 4  Memory Usage: 117734kB
                                      ->  Seq Scan on textile_item ti  (cost=0.00..113824.30 rows=6214830 width=24) (actual time=0.011..4710.992 rows=6214830 loops=3)
                          ->  Hash  (cost=109311.12..109311.12 rows=5987412 width=24) (actual time=9660.118..9660.120 rows=5987412 loops=3)
                                Buckets: 4194304  Batches: 4  Memory Usage: 114625kB
                                ->  Seq Scan on item_assignment ia  (cost=0.00..109311.12 rows=5987412 width=24) (actual time=0.010..4480.306 rows=5987412 loops=3)
  SubPlan 1
    ->  Index Scan using scan_event_epc_ts_idx on scan_event se  (last seen before charge, all 24 months, parameter $1 = pp.epc)
          [ 2,193 partition index scans, Subplans Removed: 0 ]
Planning Time: 4120.338 ms
Execution Time: 10242331.840 ms


=====================================================================================
webapp            dispatch board, all plants (Gabriel's screen, plus every shift lead)
Mon 3 Aug 2026 06:22
=====================================================================================
Sort  (cost=71244.18..71699.18 rows=182000 width=49) (actual time=792.140..838.277 rows=182417 loops=1)
  Sort Key: r.route_seq, cl.cart_id, cl.last_seen DESC
  Sort Method: external merge  Disk: 11800kB
  Buffers: shared hit=24118 read=3307, temp read=1475 written=1478
  ->  Hash Join  (cost=2914.40..49802.77 rows=182000 width=49) (actual time=31.442..511.208 rows=182417 loops=1)
        Hash Cond: (cl.route_stop_id = r.route_stop_id)
        ->  Seq Scan on cart_location cl  (cost=0.00..44190.00 rows=182000 width=37) (actual time=0.020..322.501 rows=182417 loops=1)
              Filter: (status <> 'IDLE'::text)
              Rows Removed by Filter: 1104220
        ->  Hash  (cost=2104.40..2104.40 rows=64800 width=24) (actual time=30.901..30.902 rows=64800 loops=1)
              Buckets: 65536  Batches: 1  Memory Usage: 4098kB
              ->  Seq Scan on route_stop r  (cost=0.00..2104.40 rows=64800 width=24) (actual time=0.009..12.644 rows=64800 loops=1)
Planning Time: 0.611 ms
Execution Time: 849.902 ms


=====================================================================================
cust_portal       customer inventory summary
Mon 3 Aug 2026 10:07
=====================================================================================
Sort  (cost=8840.12..8841.62 rows=600 width=44) (actual time=61.270..61.301 rows=588 loops=1)
  Sort Key: t.description
  Sort Method: quicksort  Memory: 71kB
  Buffers: shared hit=9120
  ->  HashAggregate  (cost=8806.43..8812.43 rows=600 width=44) (actual time=60.811..60.920 rows=588 loops=1)
        Group Key: t.item_type_id, t.description
        Batches: 1  Memory Usage: 297kB
        ->  Index Scan using textile_item_customer_idx on textile_item ti  (cost=0.43..8604.50 rows=26924 width=36) (actual time=0.031..44.117 rows=27102 loops=1)
              Index Cond: (customer_id = 20417)
Planning Time: 0.402 ms
Execution Time: 61.388 ms


=====================================================================================
route_app         driver stop list with expected pieces
Tue 4 Aug 2026 05:48
=====================================================================================
Sort  (cost=1920.37..1921.12 rows=300 width=71) (actual time=18.114..18.131 rows=284 loops=1)
  Sort Key: s.stop_seq
  Sort Method: quicksort  Memory: 64kB
  Buffers: shared hit=2207
  ->  Hash Join  (cost=410.22..1908.03 rows=300 width=71) (actual time=4.207..17.940 rows=284 loops=1)
        Hash Cond: (d.route_stop_id = s.route_stop_id)
        ->  Index Scan using delivery_ticket_line_route_date_idx on delivery_ticket_line d  (cost=0.44..1488.10 rows=3610 width=29) (actual time=0.022..12.006 rows=3544 loops=1)
              Index Cond: ((route_id = 61) AND (delivery_date = '2026-08-04'::date))
        ->  Hash  (cost=406.10..406.10 rows=295 width=50) (actual time=4.101..4.102 rows=295 loops=1)
              Buckets: 1024  Batches: 1  Memory Usage: 34kB
              ->  Index Scan using route_stop_route_idx on route_stop s  (cost=0.29..406.10 rows=295 width=50) (actual time=0.018..3.990 rows=295 loops=1)
Planning Time: 0.533 ms
Execution Time: 18.210 ms


=====================================================================================
scan_gw           read batch, insert plus item update
Mon 3 Aug 2026 06:40
=====================================================================================
Update on textile_item ti  (cost=58.91..311.30 rows=0 width=0) (actual time=3.884..3.886 rows=0 loops=1)
  Buffers: shared hit=1207 read=9 dirtied=61
  CTE reads
    ->  Insert on scan_event  (cost=0.00..1.25 rows=100 width=48) (actual time=0.044..1.702 rows=100 loops=1)
          ->  Values Scan on "*VALUES*"  (cost=0.00..1.25 rows=100 width=48) (actual time=0.002..0.061 rows=100 loops=1)
  ->  Nested Loop  (cost=57.66..310.05 rows=100 width=38) (actual time=1.840..2.410 rows=100 loops=1)
        ->  Unique  (cost=57.23..57.73 rows=100 width=24) (actual time=1.790..1.822 rows=100 loops=1)
              ->  Sort  (cost=57.23..57.48 rows=100 width=24) (actual time=1.788..1.796 rows=100 loops=1)
                    Sort Key: reads.epc, reads.ts DESC
                    Sort Method: quicksort  Memory: 30kB
                    ->  CTE Scan on reads  (cost=0.00..2.00 rows=100 width=24) (actual time=0.046..1.744 rows=100 loops=1)
        ->  Index Scan using textile_item_epc_key on textile_item ti  (cost=0.43..2.52 rows=1 width=38) (actual time=0.005..0.005 rows=1 loops=100)
              Index Cond: (epc = reads.epc)
Planning Time: 0.288 ms
Execution Time: 3.970 ms


=====================================================================================
label_print, edi_sync, backup, pgmonitor, admin
=====================================================================================
Single-row index lookups, COPY, or catalog queries. No sort or hash over 1 MB seen on any of them.
```

## host\_facts\_icdb01\_icdb02.txt

[Open the file](inputs/host_facts_icdb01_icdb02.txt) · text, 3 KB

```
Host facts for the parameter work
Collected by Arjun Olson, Wed 5 Aug 2026, about 14:20

==================================================================== icdb01 (primary)
$ hostnamectl | grep -E "Operating|Kernel|Virtual"
  Virtualization: vmware
Operating System: Red Hat Enterprise Linux 9.6 (Plow)
          Kernel: Linux 5.14.0-570.12.1.el9_6.x86_64
$ nproc
16
$ grep -E "MemTotal|SwapTotal|SwapFree|CommitLimit|HugePages|Hugepagesize|PageTables" /proc/meminfo
MemTotal:       131476312 kB
SwapTotal:        8388604 kB
SwapFree:         8388604 kB
PageTables:       4912208 kB
CommitLimit:     74126760 kB
HugePages_Total:       0
HugePages_Free:        0
HugePages_Rsvd:        0
HugePages_Surp:        0
Hugepagesize:       2048 kB
$ sysctl vm.overcommit_memory vm.overcommit_ratio vm.overcommit_kbytes vm.nr_hugepages vm.swappiness
vm.overcommit_memory = 2
vm.overcommit_ratio = 50
vm.overcommit_kbytes = 0
vm.nr_hugepages = 0
vm.swappiness = 10
$ df -h /pgdata /pgwal /pgtemp
Filesystem                     Size  Used Avail Use% Mounted on
/dev/mapper/vg_data-pgdata     4.0T  2.6T  1.5T  65% /pgdata
/dev/mapper/vg_wal-pgwal       100G  4.9G   96G   5% /pgwal
/dev/mapper/vg_data-pgtemp     400G  3.1G  397G   1% /pgtemp
$ vgs
  VG      #PV #LV #SN Attr   VSize    VFree
  vg_data   1   2   0 wz--n-   4.40t       0
  vg_root   1   4   0 wz--n- <79.00g   4.00m
  vg_wal    1   1   0 wz--n- <100.00g      0

Everything on the box that is not PostgreSQL (pgBackRest, monitoring agent, EDR, systemd and
friends), committed memory added up from /proc/*/status and smaps at the busiest point of
Mon 3 Aug:  5.6 GiB

PostgreSQL backends, private memory excluding sorts and hashes, measured from smaps:
  pooled and direct service backends          about 9 MB each
  billing_batch backends and their workers    about 180 MB each (they have every partition open)

==================================================================== icdb02 (hot standby)
$ nproc
12
$ grep -E "MemTotal|SwapTotal|SwapFree|CommitLimit|HugePages_Total|Hugepagesize" /proc/meminfo
MemTotal:        98712604 kB
SwapTotal:        8388604 kB
SwapFree:         8388604 kB
CommitLimit:     57744904 kB
HugePages_Total:       0
Hugepagesize:       2048 kB
$ sysctl vm.overcommit_memory vm.overcommit_ratio vm.nr_hugepages
vm.overcommit_memory = 2
vm.overcommit_ratio = 50
vm.nr_hugepages = 0
$ df -h /pgdata /pgwal
Filesystem                     Size  Used Avail Use% Mounted on
/dev/mapper/vg_data-pgdata     4.0T  2.6T  1.5T  65% /pgdata
/dev/mapper/vg_wal-pgwal       100G  4.7G   96G   5% /pgwal

Not PostgreSQL, same method:  3.4 GiB

==================================================================== storage
Data LUNs are on the flash tier of the shared SAN. fio from icdb01, 8k random read, qd 32:
  62,400 IOPS, 0.5 ms average. 8k random write, qd 32: 31,900 IOPS, 1.0 ms average.

==================================================================== change calendar, database hosts, July
  Wed  8 Jul  06:10-07:00  monitoring server patched, no samples
  Sun 19 Jul  01:10-02:52  REINDEX CONCURRENTLY of the epc indexes on textile_item and July scan_event partitions
  Wed 22 Jul  10:43        icdb-stg power-off test (Jack)
  Fri 31 Jul  18:02-20:53  month-end close
```

## icdb01\_autovacuum\_aug03-05.log

[Open the file](inputs/icdb01_autovacuum_aug03-05.log) · log, 59 KB

```
2026-08-03 00:19:11.156 EDT [55109] LOG:  automatic vacuum of table "rfidtrack.public.wash_load": index scans: 1
	pages: 0 removed, 52518 remain, 27609 scanned (52.57% of total)
	tuples: 71701 removed, 2906329 remain, 31 are dead but not yet removable
	removable cutoff: 1206646501, which was 350 XIDs old when operation ended
	frozen: 12 pages from table (0.02% of total) had 372 tuples frozen
	index scan needed: 15755 pages from table (30.00% of total) had 71701 dead item identifiers removed
	avg read rate: 0.543 MB/s, avg write rate: 0.872 MB/s
	buffer usage: 63598 hits, 4986 misses, 8008 dirtied
	WAL usage: 12812 records, 4612 full page images, 20729816 bytes
	system usage: CPU: user: 1.51 s, system: 0.86 s, elapsed: 71.74 s
2026-08-03 00:29:22.611 EDT [49811] LOG:  automatic vacuum of table "rfidtrack.public.delivery_ticket_line": index scans: 1
	pages: 0 removed, 247309 remain, 191281 scanned (77.34% of total)
	tuples: 464146 removed, 11865762 remain, 1847 are dead but not yet removable
	removable cutoff: 1206646521, which was 350 XIDs old when operation ended
	frozen: 12 pages from table (0.00% of total) had 372 tuples frozen
	index scan needed: 74192 pages from table (30.00% of total) had 464146 dead item identifiers removed
	avg read rate: 0.267 MB/s, avg write rate: 1.100 MB/s
	buffer usage: 396427 hits, 19191 misses, 79138 dirtied
	WAL usage: 126620 records, 45583 full page images, 204871160 bytes
	system usage: CPU: user: 11.81 s, system: 6.75 s, elapsed: 562.31 s
2026-08-03 00:40:46.022 EDT [55549] LOG:  automatic vacuum of table "rfidtrack.public.textile_item": index scans: 1
	pages: 0 removed, 691204 remain, 691204 scanned (100.00% of total)
	tuples: 1243139 removed, 6235305 remain, 20168 are dead but not yet removable
	removable cutoff: 1206646463, which was 252 XIDs old when operation ended
	frozen: 32 pages from table (0.00% of total) had 992 tuples frozen
	index scan needed: 566787 pages from table (82.00% of total) had 1243139 dead item identifiers removed
	index "textile_item_pkey": pages: 41210 in total, 164 newly deleted, 453 currently deleted, 453 reusable
	index "textile_item_epc_key": pages: 52877 in total, 211 newly deleted, 581 currently deleted, 581 reusable
	index "textile_item_last_seen_idx": pages: 61034 in total, 244 newly deleted, 671 currently deleted, 671 reusable
	index "textile_item_location_idx": pages: 58120 in total, 232 newly deleted, 639 currently deleted, 639 reusable
	index "textile_item_customer_idx": pages: 38466 in total, 153 newly deleted, 423 currently deleted, 423 reusable
	avg read rate: 1.523 MB/s, avg write rate: 1.913 MB/s
	buffer usage: 1380953 hits, 313203 misses, 393396 dirtied
	WAL usage: 826131 records, 297407 full page images, 1336679958 bytes
	system usage: CPU: user: 33.75 s, system: 19.28 s, elapsed: 1606.94 s
2026-08-03 04:03:56.485 EDT [57295] LOG:  automatic vacuum of table "rfidtrack.public.delivery_ticket_line": index scans: 1
	pages: 0 removed, 247309 remain, 165895 scanned (67.08% of total)
	tuples: 434260 removed, 11865628 remain, 901 are dead but not yet removable
	removable cutoff: 1206649221, which was 417 XIDs old when operation ended
	frozen: 12 pages from table (0.00% of total) had 372 tuples frozen
	index scan needed: 74192 pages from table (30.00% of total) had 434260 dead item identifiers removed
	avg read rate: 1.071 MB/s, avg write rate: 2.691 MB/s
	buffer usage: 375961 hits, 32413 misses, 81438 dirtied
	WAL usage: 130300 records, 46908 full page images, 210825400 bytes
	system usage: CPU: user: 4.97 s, system: 2.84 s, elapsed: 236.43 s
2026-08-03 05:52:32.629 EDT [32575] LOG:  automatic vacuum of table "rfidtrack.public.textile_item": index scans: 1
	pages: 0 removed, 691204 remain, 691204 scanned (100.00% of total)
	tuples: 1146599 removed, 6632813 remain, 418040 are dead but not yet removable
	removable cutoff: 1206661369, which was 5257 XIDs old when operation ended
	frozen: 20 pages from table (0.00% of total) had 620 tuples frozen
	index scan needed: 566787 pages from table (82.00% of total) had 1146599 dead item identifiers removed
	index "textile_item_pkey": pages: 41210 in total, 164 newly deleted, 453 currently deleted, 453 reusable
	index "textile_item_epc_key": pages: 52877 in total, 211 newly deleted, 581 currently deleted, 581 reusable
	index "textile_item_last_seen_idx": pages: 61034 in total, 244 newly deleted, 671 currently deleted, 671 reusable
	index "textile_item_location_idx": pages: 58120 in total, 232 newly deleted, 639 currently deleted, 639 reusable
	index "textile_item_customer_idx": pages: 38466 in total, 153 newly deleted, 423 currently deleted, 423 reusable
	avg read rate: 1.803 MB/s, avg write rate: 2.272 MB/s
	buffer usage: 1449183 hits, 312002 misses, 393165 dirtied
	WAL usage: 825646 records, 297232 full page images, 1335895228 bytes
	system usage: CPU: user: 28.40 s, system: 16.23 s, elapsed: 1352.18 s
2026-08-03 06:11:08.073 EDT [56610] LOG:  automatic vacuum of table "rfidtrack.public.route_stop_event": index scans: 1
	pages: 0 removed, 197440 remain, 145339 scanned (73.61% of total)
	tuples: 15785 removed, 9737494 remain, 263091 are dead but not yet removable
	removable cutoff: 1206661369, which was 8724 XIDs old when operation ended
	frozen: 12 pages from table (0.01% of total) had 372 tuples frozen
	index scan needed: 59232 pages from table (30.00% of total) had 15785 dead item identifiers removed
	avg read rate: 1.087 MB/s, avg write rate: 2.552 MB/s
	buffer usage: 363337 hits, 26256 misses, 61654 dirtied
	WAL usage: 98646 records, 35512 full page images, 159609228 bytes
	system usage: CPU: user: 3.96 s, system: 2.26 s, elapsed: 188.73 s
2026-08-03 07:00:33.382 EDT [45132] LOG:  automatic vacuum of table "rfidtrack.public.textile_item": index scans: 0
	pages: 0 removed, 691204 remain, 648927 scanned (93.88% of total)
	tuples: 0 removed, 7613916 remain, 1399889 are dead but not yet removable
	removable cutoff: 1206661369, which was 18014 XIDs old when operation ended
	frozen: 11 pages from table (0.00% of total) had 341 tuples frozen
	index scan not needed: 0 pages from table (0.00% of total) had 0 dead item identifiers removed
	avg read rate: 4.030 MB/s, avg write rate: 1.235 MB/s
	buffer usage: 877919 hits, 295678 misses, 90584 dirtied
	WAL usage: 190226 records, 68481 full page images, 307785668 bytes
	system usage: CPU: user: 12.04 s, system: 6.88 s, elapsed: 573.24 s
2026-08-03 07:11:11.001 EDT [22145] LOG:  automatic vacuum of table "rfidtrack.public.textile_item": index scans: 0
	pages: 0 removed, 691204 remain, 643788 scanned (93.14% of total)
	tuples: 0 removed, 7767118 remain, 1552953 are dead but not yet removable
	removable cutoff: 1206661369, which was 20010 XIDs old when operation ended
	frozen: 1 pages from table (0.00% of total) had 31 tuples frozen
	index scan not needed: 0 pages from table (0.00% of total) had 0 dead item identifiers removed
	avg read rate: 4.004 MB/s, avg write rate: 1.251 MB/s
	buffer usage: 930617 hits, 313184 misses, 97809 dirtied
	WAL usage: 205398 records, 73943 full page images, 332333964 bytes
	system usage: CPU: user: 12.83 s, system: 7.33 s, elapsed: 611.03 s
2026-08-03 07:22:15.651 EDT [53011] LOG:  automatic vacuum of table "rfidtrack.public.textile_item": index scans: 0
	pages: 0 removed, 691204 remain, 641451 scanned (92.80% of total)
	tuples: 0 removed, 7923403 remain, 1707675 are dead but not yet removable
	removable cutoff: 1206661369, which was 22015 XIDs old when operation ended
	frozen: 7 pages from table (0.00% of total) had 217 tuples frozen
	index scan not needed: 0 pages from table (0.00% of total) had 0 dead item identifiers removed
	avg read rate: 4.007 MB/s, avg write rate: 1.267 MB/s
	buffer usage: 910289 hits, 315845 misses, 99885 dirtied
	WAL usage: 209758 records, 75512 full page images, 339388443 bytes
	system usage: CPU: user: 12.93 s, system: 7.39 s, elapsed: 615.88 s
2026-08-03 07:23:15.743 EDT [20120] LOG:  automatic vacuum of table "rfidtrack.public.scan_event_20260803_p1": index scans: 0
	pages: 0 removed, 19403 remain, 3792 scanned (19.54% of total)
	tuples: 0 removed, 1203019 remain, 0 are dead but not yet removable
	removable cutoff: 1206661369, which was 22199 XIDs old when operation ended
	frozen: 1516 pages from table (7.81% of total) had 46996 tuples frozen
	index scan not needed: 0 pages from table (0.00% of total) had 0 dead item identifiers removed
	avg read rate: 0.326 MB/s, avg write rate: 0.883 MB/s
	buffer usage: 9079 hits, 628 misses, 1698 dirtied
	WAL usage: 2716 records, 977 full page images, 4394488 bytes
	system usage: CPU: user: 0.32 s, system: 0.18 s, elapsed: 15.03 s
2026-08-03 07:39:59.262 EDT [62864] LOG:  automatic vacuum of table "rfidtrack.public.textile_item": index scans: 0
	pages: 0 removed, 691204 remain, 642222 scanned (92.91% of total)
	tuples: 0 removed, 8165541 remain, 1951103 are dead but not yet removable
	removable cutoff: 1206661369, which was 25180 XIDs old when operation ended
	frozen: 17 pages from table (0.00% of total) had 527 tuples frozen
	index scan not needed: 0 pages from table (0.00% of total) had 0 dead item identifiers removed
	avg read rate: 2.453 MB/s, avg write rate: 0.746 MB/s
	buffer usage: 955106 hits, 320208 misses, 97433 dirtied
	WAL usage: 204609 records, 73659 full page images, 331057361 bytes
	system usage: CPU: user: 21.42 s, system: 12.24 s, elapsed: 1019.77 s
2026-08-03 07:44:35.344 EDT [57785] LOG:  automatic vacuum of table "rfidtrack.public.delivery_ticket_line": index scans: 1
	pages: 0 removed, 247309 remain, 160787 scanned (65.01% of total)
	tuples: 18915 removed, 12185463 remain, 315302 are dead but not yet removable
	removable cutoff: 1206661369, which was 26118 XIDs old when operation ended
	frozen: 12 pages from table (0.00% of total) had 372 tuples frozen
	index scan needed: 74192 pages from table (30.00% of total) had 18915 dead item identifiers removed
	avg read rate: 0.453 MB/s, avg write rate: 1.308 MB/s
	buffer usage: 393628 hits, 22922 misses, 66207 dirtied
	WAL usage: 105931 records, 38135 full page images, 171396357 bytes
	system usage: CPU: user: 8.30 s, system: 4.74 s, elapsed: 395.33 s
2026-08-03 07:50:28.843 EDT [25092] LOG:  automatic vacuum of table "rfidtrack.public.textile_item": index scans: 0
	pages: 0 removed, 691204 remain, 641711 scanned (92.84% of total)
	tuples: 0 removed, 8324935 remain, 2109390 are dead but not yet removable
	removable cutoff: 1206661369, which was 27227 XIDs old when operation ended
	frozen: 31 pages from table (0.00% of total) had 961 tuples frozen
	index scan not needed: 0 pages from table (0.00% of total) had 0 dead item identifiers removed
	avg read rate: 3.897 MB/s, avg write rate: 1.152 MB/s
	buffer usage: 907802 hits, 313669 misses, 92686 dirtied
	WAL usage: 194640 records, 70070 full page images, 314927520 bytes
	system usage: CPU: user: 13.20 s, system: 7.55 s, elapsed: 628.80 s
2026-08-03 08:08:15.398 EDT [62408] LOG:  automatic vacuum of table "rfidtrack.public.piece_pass_20260803_p2": index scans: 0
	pages: 0 removed, 18582 remain, 6325 scanned (34.04% of total)
	tuples: 0 removed, 1152145 remain, 0 are dead but not yet removable
	removable cutoff: 1206691720, which was 350 XIDs old when operation ended
	frozen: 2530 pages from table (13.62% of total) had 78430 tuples frozen
	index scan not needed: 0 pages from table (0.00% of total) had 0 dead item identifiers removed
	avg read rate: 0.480 MB/s, avg write rate: 1.301 MB/s
	buffer usage: 15256 hits, 959 misses, 2599 dirtied
	WAL usage: 4158 records, 1496 full page images, 6727643 bytes
	system usage: CPU: user: 0.33 s, system: 0.19 s, elapsed: 15.60 s
2026-08-03 08:14:59.492 EDT [49298] LOG:  automatic vacuum of table "rfidtrack.public.textile_item": index scans: 1
	pages: 0 removed, 691204 remain, 691204 scanned (100.00% of total)
	tuples: 2109390 removed, 6521445 remain, 306809 are dead but not yet removable
	removable cutoff: 1206688791, which was 3833 XIDs old when operation ended

… (the rest is in the original file)
```

## icdb01\_metrics\_5min.csv

[Open the file](inputs/icdb01_metrics_5min.csv) · CSV table, 1.0 MB

| sample\_ts | wal\_insert\_lsn | ckpt\_timed | ckpt\_req | scan\_event\_ins | backends\_total | backends\_active | temp\_bytes | oldest\_snapshot\_s | textile\_item\_dead | locked\_relations | pg\_wal\_mb | standby\_lag\_mb | cpu\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-07-01 00:00:03 | 4A1/3C0F2A88 | 48211 | 391877 | 5118402117 | 218 | 6 | 88300094673992 | 16 | 600000 | 465 | 3949 | 31 | 7.5 |
| 2026-07-01 00:05:01 | 4A1/475FB389 | 48212 | 391877 | 5118405348 | 216 | 10 | 88300199542717 | 24 | 603231 | 441 | 4126 | 15 | 12.4 |
| 2026-07-01 00:10:03 | 4A1/52CA1C46 | 48213 | 391877 | 5118408614 | 218 | 3 | 88300309700812 | 23 | 606497 | 441 | 4243 | 6 | 10.1 |
| 2026-07-01 00:15:02 | 4A1/5DF18466 | 48214 | 391877 | 5118411782 | 215 | 4 | 88300439806405 | 33 | 609665 | 474 | 3940 | 13 | 7.0 |
| 2026-07-01 00:20:02 | 4A1/691418C2 | 48215 | 391877 | 5118414974 | 216 | 3 | 88300535673289 | 26 | 612857 | 520 | 4081 | 30 | 5.4 |
| 2026-07-01 00:25:01 | 4A1/745842B0 | 48216 | 391877 | 5118418172 | 219 | 6 | 88300635532605 | 20 | 616055 | 438 | 4394 | 10 | 8.8 |
| 2026-07-01 00:30:03 | 4A1/7FC56C8D | 48217 | 391877 | 5118421404 | 217 | 1 | 88300710211692 | 2 | 619287 | 461 | 3927 | 29 | 7.7 |
| 2026-07-01 00:35:01 | 4A1/8B3CA877 | 48218 | 391877 | 5118424667 | 218 | 3 | 88300820065125 | 24 | 622550 | 473 | 3969 | 21 | 10.2 |
| 2026-07-01 00:40:01 | 4A1/96622FD7 | 48219 | 391877 | 5118427888 | 209 | 1 | 88300896918148 | 22 | 625771 | 379 | 3981 | 9 | 10.1 |
| 2026-07-01 00:45:02 | 4A1/A20686F0 | 48220 | 391877 | 5118431209 | 217 | 3 | 88300982631212 | 33 | 629092 | 429 | 4081 | 17 | 8.3 |
| 2026-07-01 00:50:01 | 4A1/ADB038AE | 48221 | 391877 | 5118434583 | 221 | 7 | 88301099064898 | 11 | 632466 | 431 | 3982 | 3 | 11.2 |
| 2026-07-01 00:55:03 | 4A1/B950F4BA | 48222 | 391877 | 5118437908 | 215 | 1 | 88301219588009 | 11 | 635791 | 434 | 4155 | 3 | 7.4 |
| 2026-07-01 01:00:02 | 4A1/C4FC3331 | 48223 | 391877 | 5118441226 | 216 | 1 | 88301295676362 | 25 | 639109 | 474 | 4393 | 21 | 3.5 |
| 2026-07-01 01:05:02 | 4A1/CE4E686A | 48224 | 391877 | 5118443825 | 213 | 5 | 88301372730886 | 4 | 641708 | 480 | 3862 | 15 | 2.8 |
| 2026-07-01 01:10:01 | 4A1/D7924C15 | 48225 | 391877 | 5118446361 | 216 | 1 | 88301461040037 | 19 | 644244 | 424 | 4423 | 29 | 2.0 |
| 2026-07-01 01:15:03 | 4A1/E0CD245A | 48226 | 391877 | 5118448899 | 211 | 6 | 88301522524340 | 14 | 646782 | 416 | 4070 | 21 | 14.5 |
| 2026-07-01 01:20:01 | 4A1/EA33DF79 | 48227 | 391877 | 5118451482 | 221 | 5 | 88301612614710 | 30 | 649365 | 404 | 4433 | 11 | 8.8 |
| 2026-07-01 01:25:03 | 4A1/F389CE93 | 48228 | 391877 | 5118454029 | 218 | 8 | 88301672416634 | 36 | 651912 | 460 | 4000 | 4 | 2.8 |
| 2026-07-01 01:30:03 | 4A1/FCF4DFED | 48229 | 391877 | 5118456594 | 222 | 2 | 88301742188929 | 3 | 654477 | 313 | 3889 | 8 | 7.0 |
| 2026-07-01 01:35:01 | 4A2/05D55960 | 48230 | 391877 | 5118459027 | 211 | 2 | 88301821773660 | 17 | 656910 | 375 | 4278 | 16 | 7.8 |
| 2026-07-01 01:40:01 | 4A2/0EFD720E | 48231 | 391877 | 5118461554 | 222 | 5 | 88301910639041 | 15 | 659437 | 458 | 4097 | 44 | 8.0 |
| 2026-07-01 01:45:03 | 4A2/184AA3CE | 48232 | 391877 | 5118464088 | 216 | 6 | 88302008234547 | 16 | 661971 | 424 | 4095 | 5 | 6.6 |
| 2026-07-01 01:50:03 | 4A2/21CB7E57 | 48233 | 391877 | 5118466716 | 217 | 1 | 88302073620632 | 11 | 664599 | 423 | 4095 | 5 | 2.0 |
| 2026-07-01 01:55:01 | 4A2/2B408834 | 48234 | 391877 | 5118469340 | 224 | 3 | 88302159742695 | 10 | 667223 | 433 | 4529 | 20 | 3.0 |
| 2026-07-01 02:00:03 | 4A2/349DD4AC | 48235 | 391877 | 5118471904 | 216 | 4 | 88302223025477 | 22 | 669787 | 420 | 4068 | 4 | 10.5 |
| 2026-07-01 02:05:02 | 4A2/3E34E2BD | 48236 | 391877 | 5118474569 | 217 | 3 | 88302316489049 | 5 | 672452 | 415 | 4000 | 6 | 5.5 |
| 2026-07-01 02:10:03 | 4A2/47F4A7FD | 48237 | 391877 | 5118477271 | 221 | 5 | 88302419666060 | 9 | 675154 | 427 | 4154 | 13 | 6.5 |
| 2026-07-01 02:15:02 | 4A2/519D280C | 48238 | 391877 | 5118479977 | 218 | 9 | 88302496814062 | 28 | 677860 | 425 | 4234 | 6 | 8.9 |
| 2026-07-01 02:20:03 | 4A2/5B54FE60 | 48239 | 391877 | 5118482669 | 222 | 3 | 88302560532209 | 17 | 680552 | 517 | 3938 | 15 | 10.9 |
| 2026-07-01 02:25:01 | 4A2/6510F90B | 48240 | 391877 | 5118485369 | 216 | 1 | 88302652884348 | 7 | 683252 | 430 | 4141 | 15 | 6.5 |
| 2026-07-01 02:30:02 | 4A2/6EB29A9C | 48241 | 391877 | 5118488028 | 216 | 1 | 88302723755973 | 2 | 685911 | 421 | 4028 | 8 | 4.1 |
| 2026-07-01 02:35:03 | 4A2/77D77457 | 48242 | 391877 | 5118490556 | 215 | 8 | 88302798302912 | 26 | 688439 | 456 | 4092 | 2 | 9.0 |
| 2026-07-01 02:40:03 | 4A2/8154155E | 48243 | 391877 | 5118493159 | 218 | 3 | 88302893281137 | 14 | 691042 | 392 | 4139 | 8 | 4.8 |
| 2026-07-01 02:45:03 | 4A2/8AE92D7A | 48244 | 391877 | 5118495826 | 215 | 1 | 88302976504969 | 11 | 693709 | 463 | 4359 | 19 | 3.5 |
| 2026-07-01 02:50:03 | 4A2/94610E76 | 48245 | 391877 | 5118498446 | 211 | 1 | 88303046399930 | 13 | 696329 | 405 | 4246 | 7 | 3.7 |
| 2026-07-01 02:55:03 | 4A2/9DF25179 | 48246 | 391877 | 5118501098 | 214 | 1 | 88303157958756 | 22 | 698981 | 422 | 3909 | 5 | 9.4 |
| 2026-07-01 03:00:03 | 4A2/A79D34CD | 48247 | 391877 | 5118503758 | 216 | 4 | 88303400847782 | 18 | 701641 | 441 | 4310 | 11 | 9.6 |
| 2026-07-01 03:05:03 | 4A2/C1EC988F | 48248 | 391877 | 5118511851 | 220 | 7 | 88303596263840 | 17 | 709734 | 490 | 4371 | 17 | 13.8 |
| 2026-07-01 03:10:01 | 4A2/DB700D2B | 48249 | 391877 | 5118519813 | 216 | 8 | 88303767051829 | 8 | 717696 | 524 | 3878 | 28 | 9.8 |
| 2026-07-01 03:15:01 | 4A2/F52B9773 | 48250 | 391877 | 5118527816 | 218 | 7 | 88304018296952 | 4 | 725699 | 455 | 4125 | 9 | 15.0 |
| 2026-07-01 03:20:01 | 4A3/0E9FC618 | 48251 | 391877 | 5118535788 | 219 | 12 | 88304224821308 | 22 | 733671 | 433 | 4051 | 15 | 10.3 |
| 2026-07-01 03:25:03 | 4A3/288DBC1E | 48252 | 391877 | 5118543832 | 221 | 8 | 88304481708061 | 17 | 741715 | 479 | 4491 | 14 | 15.5 |
| 2026-07-01 03:30:03 | 4A3/4102D2A7 | 48253 | 391877 | 5118551547 | 216 | 8 | 88304675651003 | 38 | 749430 | 469 | 4330 | 12 | 10.3 |
| 2026-07-01 03:35:01 | 4A3/5A2E759C | 48254 | 391877 | 5118559304 | 218 | 5 | 88304926301361 | 10 | 757187 | 498 | 4057 | 10 | 12.9 |
| 2026-07-01 03:40:01 | 4A3/73055A86 | 48255 | 391877 | 5118567020 | 223 | 6 | 88305164969962 | 34 | 764903 | 485 | 4076 | 9 | 11.6 |
| 2026-07-01 03:45:01 | 4A3/8B87E458 | 48256 | 391877 | 5118574766 | 220 | 8 | 88305355217427 | 28 | 772649 | 467 | 4051 | 14 | 7.9 |
| 2026-07-01 03:50:03 | 4A3/A4818B94 | 48257 | 391877 | 5118582467 | 216 | 10 | 88305602386830 | 25 | 780350 | 512 | 4428 | 11 | 9.2 |
| 2026-07-01 03:55:03 | 4A3/BCF6749B | 48258 | 391877 | 5118590115 | 219 | 13 | 88305873928915 | 3 | 787998 | 467 | 4082 | 6 | 9.1 |
| 2026-07-01 04:00:02 | 4A3/D5D87C87 | 48259 | 391877 | 5118597868 | 236 | 34 | 88307332995457 | 28 | 795751 | 819 | 4397 | 54 | 44.9 |
| 2026-07-01 04:05:02 | 4A4/62972AE8 | 48259 | 391878 | 5118643902 | 234 | 29 | 88308649759079 | 15 | 841785 | 741 | 4514 | 87 | 43.4 |
| 2026-07-01 04:10:03 | 4A4/ECE25398 | 48259 | 391879 | 5118689337 | 233 | 34 | 88310122231455 | 0 | 887220 | 688 | 4275 | 52 | 38.7 |
| 2026-07-01 04:15:01 | 4A5/767DEC4F | 48259 | 391880 | 5118734613 | 233 | 38 | 88311314828587 | 13 | 932496 | 787 | 4269 | 74 | 36.7 |
| 2026-07-01 04:20:02 | 4A6/0142C6CB | 48259 | 391881 | 5118780348 | 238 | 36 | 88312853038130 | 35 | 978231 | 691 | 4354 | 51 | 43.1 |
| 2026-07-01 04:25:03 | 4A6/9096C987 | 48259 | 391882 | 5118827657 | 235 | 40 | 88314096886894 | 3 | 1025540 | 727 | 4276 | 47 | 43.4 |
| 2026-07-01 04:30:03 | 4A7/1A775143 | 48259 | 391883 | 5118872992 | 242 | 38 | 88315416607705 | 14 | 1070875 | 676 | 4628 | 48 | 37.8 |
| 2026-07-01 04:35:01 | 4A7/A75DEB2D | 48259 | 391884 | 5118919587 | 237 | 40 | 88316692769189 | 8 | 1117470 | 754 | 4476 | 56 | 38.1 |
| 2026-07-01 04:40:02 | 4A8/34549DFB | 48259 | 391885 | 5118965925 | 237 | 40 | 88318213211243 | 15 | 1163808 | 778 | 4675 | 60 | 46.8 |
| 2026-07-01 04:45:01 | 4A8/BE8CB69B | 48259 | 391886 | 5119011127 | 233 | 34 | 88319621674131 | 17 | 1209010 | 740 | 4523 | 38 | 38.2 |
| 2026-07-01 04:50:02 | 4A9/492700AF | 48259 | 391887 | 5119056739 | 236 | 37 | 88320881390895 | 21 | 1254622 | 742 | 4731 | 39 | 44.2 |

… (10,299 more rows in the original file)

## icdb01\_table\_stats\_2026-08-05.csv

[Open the file](inputs/icdb01_table_stats_2026-08-05.csv) · CSV table, 438 KB

| schemaname | relname | partition\_of | n\_indexes | n\_live\_tup | n\_dead\_tup | n\_tup\_ins | n\_tup\_upd | n\_tup\_del | n\_tup\_hot\_upd | heap\_mb | index\_mb | last\_autovacuum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| public | app\_role |   | 2 | 52 | 2 | 84 | 194 | 5 | 92 | 0.02 | 0.02 | 2026-07-22 09:17 |
| public | app\_user |   | 2 | 14221 | 727 | 26740 | 6170 | 1422 | 4315 | 1.64 | 0.7 | 2026-07-15 08:33 |
| public | app\_user\_role |   | 1 | 33035 | 2652 | 47950 | 135094 | 3303 | 45785 | 3.79 | 1.6 | 2026-07-24 11:40 |
| public | audit\_login |   | 2 | 679 | 45 | 831 | 2447 | 67 | 46 | 0.09 | 0.05 | 2026-07-03 17:10 |
| public | cart |   | 2 | 18422 | 911 | 1204 | 30114002 | 0 | 28801177 | 9.1 | 2.2 | 2026-08-05 14:02 |
| public | cart\_location |   | 3 | 1286637 | 60211 | 88120455 | 61204471 | 87101200 | 40112904 | 180.2 | 120.7 | 2026-08-05 12:40 |
| public | chemical\_dose |   | 1 | 29407 | 578 | 33879 | 138579 | 2940 | 54486 | 3.38 | 1.42 | 2026-07-19 06:37 |
| public | customer |   | 3 | 2241 | 12 | 2611 | 40211 | 0 | 38112 | 1.4 | 0.6 | 2026-07-30 09:14 |
| public | customer\_contract |   | 3 | 9018 | 40 | 12044 | 61044 | 0 | 40217 | 3.2 | 1.1 | 2026-08-01 18:40 |
| public | delivery\_ticket |   | 3 | 1011872 | 8120 | 1911203 | 3822406 | 0 | 2901140 | 160.2 | 88.0 | 2026-08-04 20:12 |
| public | delivery\_ticket\_line |   | 4 | 11870976 | 210448 | 40122087 | 22108114 | 28120442 | 9122044 | 1932.1 | 1410.0 | 2026-08-05 01:20 |
| public | driver |   | 3 | 3726 | 129 | 5506 | 1978 | 372 | 4279 | 0.44 | 0.2 | 2026-07-20 21:38 |
| public | edi\_error |   | 3 | 409 | 25 | 579 | 455 | 40 | 371 | 0.06 | 0.04 | 2026-07-28 02:36 |
| public | edi\_message |   | 1 | 662 | 37 | 691 | 3934 | 66 | 440 | 0.09 | 0.05 | 2026-07-23 08:16 |
| public | edi\_partner |   | 1 | 65 | 5 | 116 | 128 | 6 | 84 | 0.02 | 0.02 | 2026-07-08 16:18 |
| public | garment\_wear\_count |   | 2 | 4102877 | 290114 | 5011203 | 118220411 | 0 | 96220145 | 610.4 | 220.9 | 2026-08-05 10:11 |
| public | hold\_tag |   | 1 | 597 | 37 | 615 | 1456 | 59 | 226 | 0.08 | 0.05 | 2026-07-03 16:29 |
| public | holiday |   | 3 | 815 | 55 | 1591 | 4680 | 81 | 1434 | 0.1 | 0.06 | 2026-07-01 08:37 |
| public | hospital\_unit |   | 1 | 41 | 0 | 49 | 126 | 4 | 80 | 0.01 | 0.02 | 2026-07-01 20:04 |
| public | invoice\_stage |   | 1 | 58464 | 3558 | 63355 | 161382 | 5846 | 83424 | 6.7 | 2.81 | 2026-07-29 19:52 |
| public | invoice\_stage\_line |   | 3 | 64269 | 3051 | 96084 | 117639 | 6426 | 109785 | 7.37 | 3.08 | 2026-07-05 04:55 |
| public | item\_assignment |   | 3 | 5987412 | 41220 | 9120334 | 14922018 | 0 | 6901233 | 512.0 | 402.1 | 2026-08-04 22:15 |
| public | item\_type |   | 2 | 9000 | 0 | 9000 | 1204 | 0 | 1100 | 1.9 | 0.5 | 2026-06-11 13:22 |
| public | job\_run |   | 2 | 529 | 7 | 707 | 1514 | 52 | 223 | 0.07 | 0.05 | 2026-07-15 13:27 |
| public | label\_job |   | 4 | 7 | 0 | 9 | 6 | 0 | 2 | 0.01 | 0.02 | 2026-07-05 03:30 |
| public | label\_template |   | 3 | 9 | 0 | 13 | 9 | 0 | 12 | 0.01 | 0.02 | 2026-07-09 17:19 |
| public | linen\_par\_level |   | 1 | 8 | 0 | 8 | 18 | 0 | 7 | 0.01 | 0.02 | 2026-07-20 00:35 |
| public | loss\_charge |   | 4 | 230 | 20 | 241 | 1065 | 23 | 355 | 0.04 | 0.03 | 2026-07-23 13:14 |
| public | loss\_charge\_line |   | 4 | 87590 | 2796 | 148771 | 496012 | 8759 | 8134 | 10.03 | 4.2 | 2026-07-29 07:03 |
| public | par\_level\_change |   | 2 | 12537 | 852 | 22586 | 47121 | 1253 | 843 | 1.44 | 0.62 | 2026-07-06 20:59 |
| public | piece\_pass\_20240813\_p1 | piece\_pass\_20240813 | 4 | 554932 | 0 | 554932 | 0 | 0 | 0 | 47.1 | 82.0 | 2024-08-13 10:02 |
| public | piece\_pass\_20240813\_p2 | piece\_pass\_20240813 | 4 | 463556 | 0 | 463556 | 0 | 0 | 0 | 39.4 | 68.5 | 2024-08-13 21:12 |
| public | piece\_pass\_20240813\_p3 | piece\_pass\_20240813 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 | 0.0 |   |
| public | piece\_pass\_20240814\_p1 | piece\_pass\_20240814 | 4 | 614655 | 0 | 614655 | 0 | 0 | 0 | 52.2 | 90.9 | 2024-08-14 20:29 |
| public | piece\_pass\_20240814\_p2 | piece\_pass\_20240814 | 4 | 485296 | 0 | 485296 | 0 | 0 | 0 | 41.2 | 71.7 | 2024-08-14 18:18 |
| public | piece\_pass\_20240814\_p3 | piece\_pass\_20240814 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 | 0.0 |   |
| public | piece\_pass\_20240815\_p1 | piece\_pass\_20240815 | 4 | 601355 | 0 | 601355 | 0 | 0 | 0 | 51.1 | 88.9 | 2024-08-15 12:45 |
| public | piece\_pass\_20240815\_p2 | piece\_pass\_20240815 | 4 | 475142 | 0 | 475142 | 0 | 0 | 0 | 40.3 | 70.2 | 2024-08-15 22:01 |
| public | piece\_pass\_20240815\_p3 | piece\_pass\_20240815 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 | 0.0 |   |
| public | piece\_pass\_20240816\_p1 | piece\_pass\_20240816 | 4 | 636243 | 0 | 636243 | 0 | 0 | 0 | 54.0 | 94.0 | 2024-08-16 14:23 |
| public | piece\_pass\_20240816\_p2 | piece\_pass\_20240816 | 4 | 525844 | 0 | 525844 | 0 | 0 | 0 | 44.7 | 77.7 | 2024-08-16 22:27 |
| public | piece\_pass\_20240816\_p3 | piece\_pass\_20240816 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 | 0.0 |   |
| public | piece\_pass\_20240817\_p1 | piece\_pass\_20240817 | 4 | 313105 | 0 | 313105 | 0 | 0 | 0 | 26.6 | 46.3 | 2024-08-17 14:33 |
| public | piece\_pass\_20240817\_p2 | piece\_pass\_20240817 | 4 | 245146 | 0 | 245146 | 0 | 0 | 0 | 20.8 | 36.2 | 2024-08-17 19:14 |
| public | piece\_pass\_20240817\_p3 | piece\_pass\_20240817 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 | 0.0 |   |
| public | piece\_pass\_20240818\_p1 | piece\_pass\_20240818 | 4 | 83006 | 0 | 83006 | 0 | 0 | 0 | 7.0 | 12.3 | 2024-08-18 11:54 |
| public | piece\_pass\_20240818\_p2 | piece\_pass\_20240818 | 4 | 67355 | 0 | 67355 | 0 | 0 | 0 | 5.7 | 10.0 | 2024-08-18 20:51 |
| public | piece\_pass\_20240818\_p3 | piece\_pass\_20240818 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 | 0.0 |   |
| public | piece\_pass\_20240819\_p1 | piece\_pass\_20240819 | 4 | 674848 | 0 | 674848 | 0 | 0 | 0 | 57.3 | 99.8 | 2024-08-19 20:10 |
| public | piece\_pass\_20240819\_p2 | piece\_pass\_20240819 | 4 | 542672 | 0 | 542672 | 0 | 0 | 0 | 46.1 | 80.2 | 2024-08-19 16:19 |
| public | piece\_pass\_20240819\_p3 | piece\_pass\_20240819 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 | 0.0 |   |
| public | piece\_pass\_20240820\_p1 | piece\_pass\_20240820 | 4 | 575345 | 0 | 575345 | 0 | 0 | 0 | 48.9 | 85.0 | 2024-08-20 10:57 |
| public | piece\_pass\_20240820\_p2 | piece\_pass\_20240820 | 4 | 481335 | 0 | 481335 | 0 | 0 | 0 | 40.9 | 71.2 | 2024-08-20 09:39 |
| public | piece\_pass\_20240820\_p3 | piece\_pass\_20240820 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 | 0.0 |   |
| public | piece\_pass\_20240821\_p1 | piece\_pass\_20240821 | 4 | 595447 | 0 | 595447 | 0 | 0 | 0 | 50.6 | 88.0 | 2024-08-21 19:13 |
| public | piece\_pass\_20240821\_p2 | piece\_pass\_20240821 | 4 | 455329 | 0 | 455329 | 0 | 0 | 0 | 38.7 | 67.3 | 2024-08-21 10:06 |
| public | piece\_pass\_20240821\_p3 | piece\_pass\_20240821 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 | 0.0 |   |
| public | piece\_pass\_20240822\_p1 | piece\_pass\_20240822 | 4 | 612270 | 0 | 612270 | 0 | 0 | 0 | 52.0 | 90.5 | 2024-08-22 20:12 |
| public | piece\_pass\_20240822\_p2 | piece\_pass\_20240822 | 4 | 513127 | 0 | 513127 | 0 | 0 | 0 | 43.6 | 75.9 | 2024-08-22 10:31 |

… (4,374 more rows in the original file)

## pg\_settings\_both\_hosts\_2026-08-05.csv

[Open the file](inputs/pg_settings_both_hosts_2026-08-05.csv) · CSV table, 77 KB

| host | name | setting | unit | category | context | source | boot\_val | reset\_val | sourcefile | sourceline | pending\_restart |
|---|---|---|---|---|---|---|---|---|---|---|---|
| icdb01 | DateStyle | ISO, MDY |   | Client Connection Defaults / Locale and Formatting | user | configuration file | ISO, MDY | ISO, MDY | /pgdata/16/data/postgresql.conf | 720 | f |
| icdb01 | IntervalStyle | postgres |   | Client Connection Defaults / Locale and Formatting | user | default | postgres | postgres |   |   | f |
| icdb01 | TimeZone | America/New\_York |   | Client Connection Defaults / Locale and Formatting | user | configuration file | GMT | America/New\_York | /pgdata/16/data/postgresql.conf | 865 | f |
| icdb01 | allow\_in\_place\_tablespaces | off |   | Developer Options | superuser | default | off | off |   |   | f |
| icdb01 | allow\_system\_table\_mods | off |   | Developer Options | superuser | default | off | off |   |   | f |
| icdb01 | application\_name | psql |   | Reporting and Logging / What to Log | user | client |   | psql |   |   | f |
| icdb01 | archive\_cleanup\_command |   |   | Write-Ahead Log / Archive Recovery | sighup | default |   |   |   |   | f |
| icdb01 | archive\_command | pgbackrest --stanza=rfidtrack archive-push %p |   | Write-Ahead Log / Archiving | sighup | configuration file |   | pgbackrest --stanza=rfidtrack archive-push %p | /pgdata/16/data/postgresql.conf | 842 | f |
| icdb01 | archive\_library |   |   | Write-Ahead Log / Archiving | sighup | default |   |   |   |   | f |
| icdb01 | archive\_mode | on |   | Write-Ahead Log / Archiving | postmaster | configuration file | off | on | /pgdata/16/data/postgresql.conf | 841 | f |
| icdb01 | archive\_timeout | 60 | s | Write-Ahead Log / Archiving | sighup | configuration file | 0 | 60 | /pgdata/16/data/postgresql.conf | 843 | f |
| icdb01 | array\_nulls | on |   | Version and Platform Compatibility / Previous PostgreSQL Versions | user | default | on | on |   |   | f |
| icdb01 | authentication\_timeout | 60 | s | Connections and Authentication / Authentication | sighup | default | 60 | 60 |   |   | f |
| icdb01 | auto\_explain.log\_analyze | on |   | Customized Options | superuser | configuration file | off | on | /pgdata/16/data/postgresql.conf | 860 | f |
| icdb01 | auto\_explain.log\_buffers | on |   | Customized Options | superuser | configuration file | off | on | /pgdata/16/data/postgresql.conf | 861 | f |
| icdb01 | auto\_explain.log\_format | text |   | Customized Options | superuser | default | text | text |   |   | f |
| icdb01 | auto\_explain.log\_level | log |   | Customized Options | superuser | default | log | log |   |   | f |
| icdb01 | auto\_explain.log\_min\_duration | 10000 | ms | Customized Options | superuser | configuration file | -1 | 10000 | /pgdata/16/data/postgresql.conf | 859 | f |
| icdb01 | auto\_explain.log\_nested\_statements | off |   | Customized Options | superuser | default | off | off |   |   | f |
| icdb01 | auto\_explain.log\_parameter\_max\_length | -1 | B | Customized Options | superuser | default | -1 | -1 |   |   | f |
| icdb01 | auto\_explain.log\_settings | off |   | Customized Options | superuser | default | off | off |   |   | f |
| icdb01 | auto\_explain.log\_timing | on |   | Customized Options | superuser | default | on | on |   |   | f |
| icdb01 | auto\_explain.log\_triggers | off |   | Customized Options | superuser | default | off | off |   |   | f |
| icdb01 | auto\_explain.log\_verbose | off |   | Customized Options | superuser | default | off | off |   |   | f |
| icdb01 | auto\_explain.log\_wal | off |   | Customized Options | superuser | default | off | off |   |   | f |
| icdb01 | auto\_explain.sample\_rate | 1 |   | Customized Options | superuser | default | 1 | 1 |   |   | f |
| icdb01 | autovacuum | on |   | Autovacuum | sighup | default | on | on |   |   | f |
| icdb01 | autovacuum\_analyze\_scale\_factor | 0.1 |   | Autovacuum | sighup | default | 0.1 | 0.1 |   |   | f |
| icdb01 | autovacuum\_analyze\_threshold | 50 |   | Autovacuum | sighup | default | 50 | 50 |   |   | f |
| icdb01 | autovacuum\_freeze\_max\_age | 200000000 |   | Autovacuum | postmaster | default | 200000000 | 200000000 |   |   | f |
| icdb01 | autovacuum\_max\_workers | 3 |   | Autovacuum | postmaster | default | 3 | 3 |   |   | f |
| icdb01 | autovacuum\_multixact\_freeze\_max\_age | 400000000 |   | Autovacuum | postmaster | default | 400000000 | 400000000 |   |   | f |
| icdb01 | autovacuum\_naptime | 60 | s | Autovacuum | sighup | default | 60 | 60 |   |   | f |
| icdb01 | autovacuum\_vacuum\_cost\_delay | 20 | ms | Autovacuum | sighup | configuration file | 2 | 20 | /pgdata/16/data/postgresql.auto.conf | 6 | f |
| icdb01 | autovacuum\_vacuum\_cost\_limit | -1 |   | Autovacuum | sighup | default | -1 | -1 |   |   | f |
| icdb01 | autovacuum\_vacuum\_insert\_scale\_factor | 0.2 |   | Autovacuum | sighup | default | 0.2 | 0.2 |   |   | f |
| icdb01 | autovacuum\_vacuum\_insert\_threshold | 1000 |   | Autovacuum | sighup | default | 1000 | 1000 |   |   | f |
| icdb01 | autovacuum\_vacuum\_scale\_factor | 0.2 |   | Autovacuum | sighup | default | 0.2 | 0.2 |   |   | f |
| icdb01 | autovacuum\_vacuum\_threshold | 50 |   | Autovacuum | sighup | default | 50 | 50 |   |   | f |
| icdb01 | autovacuum\_work\_mem | -1 | kB | Resource Usage / Memory | sighup | default | -1 | -1 |   |   | f |
| icdb01 | backend\_flush\_after | 0 | 8kB | Resource Usage / Asynchronous Behavior | user | default | 0 | 0 |   |   | f |
| icdb01 | backslash\_quote | safe\_encoding |   | Version and Platform Compatibility / Previous PostgreSQL Versions | user | default | safe\_encoding | safe\_encoding |   |   | f |
| icdb01 | backtrace\_functions |   |   | Developer Options | superuser | default |   |   |   |   | f |
| icdb01 | bgwriter\_delay | 200 | ms | Resource Usage / Background Writer | sighup | default | 200 | 200 |   |   | f |
| icdb01 | bgwriter\_flush\_after | 64 | 8kB | Resource Usage / Background Writer | sighup | default | 64 | 64 |   |   | f |
| icdb01 | bgwriter\_lru\_maxpages | 100 |   | Resource Usage / Background Writer | sighup | default | 100 | 100 |   |   | f |
| icdb01 | bgwriter\_lru\_multiplier | 2 |   | Resource Usage / Background Writer | sighup | default | 2 | 2 |   |   | f |
| icdb01 | block\_size | 8192 |   | Preset Options | internal | default | 8192 | 8192 |   |   | f |
| icdb01 | bonjour | off |   | Connections and Authentication / Connection Settings | postmaster | default | off | off |   |   | f |
| icdb01 | bonjour\_name |   |   | Connections and Authentication / Connection Settings | postmaster | default |   |   |   |   | f |
| icdb01 | bytea\_output | hex |   | Client Connection Defaults / Statement Behavior | user | default | hex | hex |   |   | f |
| icdb01 | check\_function\_bodies | on |   | Client Connection Defaults / Statement Behavior | user | default | on | on |   |   | f |
| icdb01 | checkpoint\_completion\_target | 0.9 |   | Write-Ahead Log / Checkpoints | sighup | default | 0.9 | 0.9 |   |   | f |
| icdb01 | checkpoint\_flush\_after | 32 | 8kB | Write-Ahead Log / Checkpoints | sighup | default | 32 | 32 |   |   | f |
| icdb01 | checkpoint\_timeout | 300 | s | Write-Ahead Log / Checkpoints | sighup | default | 300 | 300 |   |   | f |
| icdb01 | checkpoint\_warning | 30 | s | Write-Ahead Log / Checkpoints | sighup | default | 30 | 30 |   |   | f |
| icdb01 | client\_connection\_check\_interval | 0 | ms | Connections and Authentication / TCP Settings | user | default | 0 | 0 |   |   | f |
| icdb01 | client\_encoding | UTF8 |   | Client Connection Defaults / Locale and Formatting | user | default | SQL\_ASCII | UTF8 |   |   | f |
| icdb01 | client\_min\_messages | notice |   | Client Connection Defaults / Statement Behavior | user | default | notice | notice |   |   | f |

… (705 more rows in the original file)

## pgbouncer.ini

[Open the file](inputs/pgbouncer.ini) · INI file, 1 KB

```
;; /etc/pgbouncer/pgbouncer.ini
;; Same file on icapp01 and icapp02. Managed by hand, sorry. Arjun, 11 Mar 2026
;; PgBouncer 1.23.1

[databases]
; scan gateway
rfid_scan  = host=icdb01.irwincreektextile.com port=5432 dbname=rfidtrack pool_size=40
; plant web app and customer portal
rfid_web   = host=icdb01.irwincreektextile.com port=5432 dbname=rfidtrack pool_size=25
; driver handhelds
rfid_route = host=icdb01.irwincreektextile.com port=5432 dbname=rfidtrack pool_size=15

[pgbouncer]
listen_addr = 0.0.0.0
listen_port = 6432
auth_type = scram-sha-256
auth_file = /etc/pgbouncer/userlist.txt
pool_mode = transaction
max_client_conn = 1500
default_pool_size = 20
min_pool_size = 10
reserve_pool_size = 5
reserve_pool_timeout = 3
;max_db_connections = 0
;max_user_connections = 0
server_idle_timeout = 600
server_lifetime = 3600
query_wait_timeout = 30
max_prepared_statements = 200
ignore_startup_parameters = extra_float_digits
admin_users = pgb_admin
stats_users = pgmonitor
logfile = /var/log/pgbouncer/pgbouncer.log
pidfile = /run/pgbouncer/pgbouncer.pid
;; 30 Jul 2026: pool sizes agreed with Lars and Jack for four plants. Leave them alone. AO
```

## psql\_captures\_2026-08-05.txt

[Open the file](inputs/psql_captures_2026-08-05.txt) · text, 4 KB

```
-- icdb01, database rfidtrack, 5 Aug 2026 14:41 EDT, Arjun

rfidtrack=# \drds
                              List of settings
     Role      | Database  |                   Settings
---------------+-----------+-----------------------------------------------
 billing_batch |           | work_mem=64MB                                +
               |           | statement_timeout=0
 pgmonitor     |           | statement_timeout=10s
 report_ro     |           | statement_timeout=0
 route_app     | rfidtrack | statement_timeout=20s
 webapp        | rfidtrack | statement_timeout=60s
               | rfidtrack | max_parallel_workers_per_gather=4            +
               |           | random_page_cost=4
(6 rows)

rfidtrack=# select slot_name, slot_type, active, restart_lsn, wal_status, safe_wal_size from pg_replication_slots;
  slot_name  | slot_type | active |  restart_lsn  | wal_status | safe_wal_size
-------------+-----------+--------+---------------+------------+---------------
 icdb02_slot | physical  | t      | D3E/F6A9ED94  | reserved   |
(1 row)

rfidtrack=# select relkind, count(*) from pg_class where relnamespace='public'::regnamespace group by 1 order by 2 desc;
 relkind | count
---------+-------
 i       | 26457
 r       |  4433
 I       |  8784
 p       |  1464
 S       |    31
 v       |    12
(6 rows)

rfidtrack=# select usename, count(*), count(*) filter (where state='active') active from pg_stat_activity where backend_type='client backend' group by 1 order by 2 desc;
   usename   | count | active
-------------+-------+--------
 scan_gw     |    80 |      7
 webapp      |    50 |      3
 cust_portal |    50 |      1
 route_app   |    30 |      1
 label_print |    18 |      0
 pgmonitor   |     3 |      1
 edi_sync    |     2 |      0
 postgres    |     1 |      1
(8 rows)


-- PgBouncer admin console, icapp01, 5 Aug 2026 06:31 EDT

pgbouncer=# SHOW POOLS;
  database  |    user     | cl_active | cl_waiting | sv_active | sv_idle | sv_used | maxwait | pool_mode
------------+-------------+-----------+------------+-----------+---------+---------+---------+-------------
 rfid_route | route_app   |       214 |          0 |         9 |       6 |       0 |       0 | transaction
 rfid_scan  | scan_gw     |       288 |          4 |        44 |       1 |       0 |       0 | transaction
 rfid_web   | cust_portal |        61 |          0 |         3 |      22 |       0 |       0 | transaction
 rfid_web   | webapp      |       173 |          0 |        21 |       4 |       0 |       0 | transaction
(4 rows)


-- icdb02, database rfidtrack, 5 Aug 2026 06:44 EDT, Arjun
-- (grabbed this because the fans were loud)

rfidtrack=# select pid, usename, xact_start::timestamp(0), now()-xact_start as running, backend_xmin, left(query,78) from pg_stat_activity where state='active' and usename<>'postgres';
  pid   |  usename  |     xact_start      |     running     | backend_xmin |                                     left
--------+-----------+---------------------+-----------------+--------------+--------------------------------------------------------------------------------
 188214 | report_ro | 2026-08-05 05:22:04 | 01:21:11.318022 | 1206827321 | /* textile_loss_daily  data through midnight  ekelley 08:30 */ with moves as (
(1 row)

-- icdb01, same minute

rfidtrack=# select application_name, state, sync_state, backend_xmin, age(backend_xmin), replay_lag from pg_stat_replication;
 application_name |   state   | sync_state | backend_xmin |   age   |   replay_lag
------------------+-----------+------------+--------------+---------+-----------------
 icdb02           | streaming | async      | 1206827321 |   13293 | 00:00:00.041127
(1 row)
```

## rock\_hill\_onboarding\_rev6.xlsx

[Open the file](inputs/rock_hill_onboarding_rev6.xlsx) · Excel workbook, 10 KB

**Sheet: Volumes**

| Rock Hill plant (RH4) - IT onboarding workbook |   |   |   |   |   |
|---|---|---|---|---|---|
| Owner: Charles Montgomery, plant manager   \|   rev 6, 31 July 2026   \|   Plant codes: CLT1 = 1, GAS2 = 2, HIC3 = 3, RH4 = 4 |   |   |   |   |   |
| Measure | CLT1 | GAS2 | HIC3 | RH4 (full volume) | Comment |
| Tagged pieces in circulation | 2784112 | 1902406 | 1528312 | 1480000 | RH4 pieces are being chipped now, about 60% done |
| Active customers | 1012 | 688 | 541 | 497 | Two hospital groups make up 38% of RH4 pounds |
| Routes | 41 | 29 | 22 | 20 |   |
| Portals (readers) | 22 | 16 | 14 | 14 | Same portal model as GAS2 |
| Raw reads per piece pass | 3.2 | 3.2 | 3.2 | 3.2 | Measured at GAS2 acceptance, same firmware at RH4 |
| Shift start (floor) | 04:00 | 04:00 | 04:30 | 05:00 |   |
| Billing sessions at month end | shared | shared | shared | shared | One company-wide close, no extra sessions for RH4 |
| Ramp: week of 14 Sep 40% of volume, week of 21 Sep 70%, full volume from Mon 5 Oct. |   |   |   |   |   |
| A read lands in scan\_event whether or not the piece was seen a second earlier by the same antenna. No de-dupe at the reader, Lars asked twice. |   |   |   |   |   |

**Sheet: Hourly profile**

| RH4 expected PIECE PASSES per hour at full volume (thousands) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From the Rock Hill conveyor PLC counts, Mar-May 2026, smoothed. Not raw reads. |   |   |   |   |   |   |   |
| Hour starting | Mon | Tue | Wed | Thu | Fri | Sat | Sun |
| 00:00 | 0.6 | 0.5 | 0.5 | 0.5 | 0.6 | 0.2 | 0 |
| 01:00 | 0.5 | 0.4 | 0.4 | 0.4 | 0.5 | 0.2 | 0 |
| 02:00 | 0.5 | 0.4 | 0.4 | 0.4 | 0.5 | 0.2 | 0 |
| 03:00 | 1.2 | 1 | 1 | 1 | 1.1 | 0.5 | 0.1 |
| 04:00 | 6.5 | 5.6 | 5.5 | 5.7 | 6.2 | 2.7 | 0.4 |
| 05:00 | 47 | 40.4 | 39.5 | 40.9 | 44.6 | 19.3 | 2.8 |
| 06:00 | 85 | 73.1 | 71.4 | 74 | 80.8 | 34.9 | 5.1 |
| 07:00 | 90.5 | 77.8 | 76 | 78.7 | 86 | 37.1 | 5.4 |
| 08:00 | 84 | 72.2 | 70.6 | 73.1 | 79.8 | 34.4 | 5 |
| 09:00 | 69 | 59.3 | 58 | 60 | 65.5 | 28.3 | 4.1 |
| 10:00 | 53 | 45.6 | 44.5 | 46.1 | 50.3 | 21.7 | 3.2 |
| 11:00 | 37.5 | 32.2 | 31.5 | 32.6 | 35.6 | 15.4 | 2.2 |
| 12:00 | 28 | 24.1 | 23.5 | 24.4 | 26.6 | 11.5 | 1.7 |
| 13:00 | 19 | 16.3 | 16 | 16.5 | 18.1 | 7.8 | 1.1 |
| 14:00 | 14 | 12 | 11.8 | 12.2 | 13.3 | 5.7 | 0.8 |
| 15:00 | 9.5 | 8.2 | 8 | 8.3 | 9 | 3.9 | 0.6 |
| 16:00 | 6 | 5.2 | 5 | 5.2 | 5.7 | 2.5 | 0.4 |
| 17:00 | 4 | 3.4 | 3.4 | 3.5 | 3.8 | 1.6 | 0.2 |
| 18:00 | 2.5 | 2.1 | 2.1 | 2.2 | 2.4 | 1 | 0.1 |
| 19:00 | 2 | 1.7 | 1.7 | 1.7 | 1.9 | 0.8 | 0.1 |
| 20:00 | 1.5 | 1.3 | 1.3 | 1.3 | 1.4 | 0.6 | 0.1 |
| 21:00 | 1.2 | 1 | 1 | 1 | 1.1 | 0.5 | 0.1 |
| 22:00 | 1 | 0.9 | 0.8 | 0.9 | 0.9 | 0.4 | 0.1 |
| 23:00 | 0.8 | 0.7 | 0.7 | 0.7 | 0.8 | 0.3 | 0 |
| Day total | 564.8 | 485.4 | 474.6 | 491.3 | 536.5 | 231.5 | 33.6 |

**Sheet: Connections**

| What talks to the database, and how (Arjun, 30 July) |   |   |   |   |   |
|---|---|---|---|---|---|
| Service | DB user | Path | Max sessions | After Rock Hill | Comment |
| Portal scan gateway | scan\_gw | PgBouncer, database rfid\_scan | see ini | see ini | On each app node |
| Plant web app (dispatch board, search) | webapp | PgBouncer, database rfid\_web | see ini | see ini | On each app node |
| Customer portal | cust\_portal | PgBouncer, database rfid\_web | see ini | see ini | On each app node |
| Driver handhelds | route\_app | PgBouncer, database rfid\_route | see ini | see ini | On each app node |
| Label print stations | label\_print | Straight to 5432 | 18 | 24 | 6 per plant, holds its session open all day |
| Month-end close | billing\_batch | Straight to 5432 | 6 | 6 | Six parallel sessions, Wanda starts them |
| EDI sync | edi\_sync | Straight to 5432 | 2 | 2 |   |
| pgBackRest | backup | Straight to 5432 | 2 | 2 |   |
| Monitoring | pgmonitor | Straight to 5432 | 3 | 3 |   |
| Admin psql, Jack, vendor support | various | Straight to 5432 | 5 | 5 | Ceiling by agreement |
| Streaming replication | replicator | Walsender | 1 | 1 | icdb02 |

**Sheet: Cutover plan**

| When | What | Who |
|---|---|---|
| Sun 30 Aug 01:00-03:00 | Database parameter change, icdb01 and icdb02 | Arjun Olson |
| Wed 2 Sep | icapp03 built as a clone of icapp02 (same PgBouncer ini, same gateway version) and added to rotation | Arjun Olson |
| Sat 5 - Sun 6 Sep | RH4 sub-partitions created under every existing day, then 24 months of Rock Hill history loaded into them so loss billing has its look-back | Jack Yang |
| Thu 10 Sep | Portal test with two carts of scrubs | Lars Cox |
| Mon 14 Sep | RH4 live | Charles Montgomery |
| Wed 30 Sep 18:00 | First month-end close with four plants | Wanda Ramos |
| Mon 5 Oct | Full volume | Charles Montgomery |

## staging\_replay\_july.xlsx

[Open the file](inputs/staging_replay_july.xlsx) · Excel workbook, 9 KB

**Sheet: Checkpoint runs**

| icdb-stg replay, week of 20 July 2026 (Jack Yang) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Captured traffic: Tue 14 July 2026, 06:00-07:00, all three plants, replayed at 1.0x. Same CPU, same SAN tier as icdb01. shared\_buffers 32GB, wal\_compression lz4, checkpoint\_completion\_target 0.9 in every run. |   |   |   |   |   |   |   |
| Run | checkpoint\_timeout | max\_wal\_size | Checkpoint spacing seen | WAL written in the hour (GB) | Full-page images, % of WAL | Scan commit p95 (ms) | Remark |
| C0 | 5 min | 4GB | 3.5 min, all requested | 36.4 | 76 | 31.2 | Production values. WAL matches production for the same hour |
| C1 | 5 min | 64GB | 5 min, timed | 27 | 67 | 21.4 |   |
| C2 | 10 min | 64GB | 10 min, timed | 20 | 56 | 13.3 |   |
| C3 | 15 min | 64GB | 15 min, timed | 17 | 48 | 12.4 |   |
| C4 | 20 min | 64GB | 20 min, timed | 15.2 | 42 | 12.1 |   |
| C5 | 30 min | 64GB | 30 min, timed | 13.3 | 34 | 11.8 | Vendor value |
| GB here is 2^30 bytes, from pg\_current\_wal\_lsn() differences. |   |   |   |   |   |   |   |

**Sheet: shared\_buffers runs**

| Same replay, checkpoint\_timeout 10 min, huge pages on |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Run | shared\_buffers | Buffer hit % | Scan commit p95 (ms) | Dispatch board p95 (ms) | Data LUN reads (MB/s) | Remark |
| B1 | 8GB | 93.8 | 19.6 | 842 | 141 | Production value |
| B2 | 16GB | 96.9 | 15.8 | 655 | 74 |   |
| B3 | 24GB | 98.4 | 13.9 | 588 | 39 |   |
| B4 | 32GB | 99.1 | 13.3 | 561 | 23 |   |
| B5 | 40GB | 99.2 | 13.2 | 558 | 20 |   |
| B6 | 48GB | 99.3 | 13.4 | 560 | 18 |   |

**Sheet: Crash test**

- Pulled the plug on C2 (virtual power off) during the replay, Wed 22 July. Log from icdb-stg.
- 2026-07-22 10:20:00.112 EDT \[2207\] LOG:  checkpoint starting: time
- 2026-07-22 10:29:00.874 EDT \[2207\] LOG:  checkpoint complete: wrote 1204418 buffers (28.7%); 0 WAL file(s) added, 0 removed, 214 recycled; write=539.611 s, sync=0.702 s, total=540.762 s; sync files=1391, longest=0.061 s, average=0.001 s; distance=3409102 kB, estimate=3498220 kB; lsn=6B2/DD5A1B28, redo lsn=6B2/1D4C0A60
- 2026-07-22 10:30:00.101 EDT \[2207\] LOG:  checkpoint starting: time
- (host powered off 10:36:45, powered on 10:43)
- 2026-07-22 10:44:11.204 EDT \[1811\] LOG:  starting PostgreSQL 16.14 on x86\_64-pc-linux-gnu, compiled by gcc (GCC) 11.5.0, 64-bit
- 2026-07-22 10:44:11.294 EDT \[1818\] LOG:  database system was interrupted; last known up at 2026-07-22 10:29:00 EDT
- 2026-07-22 10:44:21.304 EDT \[1818\] LOG:  syncing data directory (fsync), elapsed time: 10.00 s, current path: ./base/16412/918824
- 2026-07-22 10:44:31.304 EDT \[1818\] LOG:  syncing data directory (fsync), elapsed time: 20.00 s, current path: ./base/16412/934410
- 2026-07-22 10:44:41.304 EDT \[1818\] LOG:  syncing data directory (fsync), elapsed time: 30.00 s, current path: ./base/16412/951207
- 2026-07-22 10:44:49.304 EDT \[1818\] LOG:  database system was not properly shut down; automatic recovery in progress
- 2026-07-22 10:44:49.304 EDT \[1818\] LOG:  redo starts at 6B2/1D4C0A60
- 2026-07-22 10:48:57.651 EDT \[1818\] LOG:  invalid record length at 6B3/824C0A60: expected at least 24, got 0
- 2026-07-22 10:48:57.651 EDT \[1818\] LOG:  redo done at 6B3/824C0A08 system usage: CPU: user: 121.40 s, system: 38.77 s, elapsed: 248.35 s
- 2026-07-22 10:48:57.701 EDT \[1816\] LOG:  checkpoint starting: end-of-recovery immediate wait
- 2026-07-22 10:49:54.251 EDT \[1816\] LOG:  checkpoint complete: wrote 1397711 buffers (33.3%); 0 WAL file(s) added, 0 removed, 357 recycled; write=54.902 s, sync=1.310 s, total=56.550 s; sync files=1402, longest=0.088 s, average=0.001 s; distance=5849088 kB, estimate=5849088 kB; lsn=6B3/824C0A60, redo lsn=6B3/824C0A60
- 2026-07-22 10:49:54.281 EDT \[1811\] LOG:  database system is ready to accept connections

**Sheet: Notes**

- Rock Hill traffic was not part of any run, there is no capture for it yet.
- The month-end close was not replayed.
- Staging had 60 connections open, so nothing here says anything about production connection counts or memory.
- C5 repeated with shared\_buffers 48GB, no difference worth writing down.
- synchronous\_commit stayed on throughout.
