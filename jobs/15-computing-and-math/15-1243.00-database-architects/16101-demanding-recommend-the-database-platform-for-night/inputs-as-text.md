# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BlueSlate\_integration\_plan\_v6.docx

[Open the file](inputs/BlueSlate_integration_plan_v6.docx) · Word document, 38 KB

Working version 6, 10 February 2026. Bryan Guerrero, integration lead. Circulation: Luis, Janice, Ngozi, Terry.

#### 1. Where we are

The purchase of Blue Slate Wine & Craft (Harrisonburg) closed on January 5. Until cutover they run on their own system. On Monday, April 20, 2026 all Blue Slate orders, inventory and routes move onto RouteOps and their old system goes read-only. Terry's team will have had the Harrisonburg warehouse scanners live for two weeks by then.

#### 2. What comes over

| Measure             | Chickahominy today   | Blue Slate adds | After cutover        |
|---------------------|----------------------|-----------------|----------------------|
| Employees           | 312                  | 64              | 376                  |
| Retail accounts     | 5,240                | 1,460           | 6,700                |
| Handheld devices    | 96                   | 41              | 137                  |
| SKUs                | 3,900                | 5,150           | 8,600 (some overlap) |
| Warehouses / depots | Richmond, Chesapeake | Harrisonburg    | 3                    |
| Cases, 2025         | 12.8 M               | 1.5 M           | 14.3 M               |

Blue Slate is small in cases but not in paperwork. Wine shops and restaurants order by the bottle and the mixed six-pack. Daily order counts and lines for both companies are in order_lines_2025.xlsx.

#### 3. Order cutoff and night work

Today our cutoff is 6:00 p.m. and Night Release starts at 6:15. Blue Slate's restaurant accounts order after lunch service and their contract with the Shenandoah restaurant group guarantees a 6:45 p.m. cutoff through December 2028. We will not split the run, so from April 20 Night Release starts at 7:00 p.m. for everybody.

Harrisonburg becomes a third depot in the route solver. Terry wants the solver left at its present setting for the first season so that drivers are not learning new territories and worse routes together. He is open to looking at it again after Thanksgiving.

The pickers' start stays at 9:30 p.m. in all three warehouses. That is in the Teamsters agreement for Richmond and Chesapeake, and trucks have to be loaded by 4:30 a.m.

#### 4. Volume outlook

We are planning on 3% growth a year in order lines for the combined book, compounding from 2025 actuals, through 2028. No further acquisitions are assumed. Device count is expected to stay at 137.

#### 5. Morning

Blue Slate reps will use the same handhelds and do the same full sync. Reps come online between 5:30 and 6:45. First customer calls are at 7:15, so everyone needs to be synced by 7:00.

#### 6. Dates

| Date              | Milestone                          | Owner  |
|-------------------|------------------------------------|--------|
| March 2           | Account and SKU mapping signed off | Bryan  |
| March 22          | Mock cutover 1                     | Caleb  |
| March 29          | Ashburn failover exercise          | Marvin |
| April 6           | Harrisonburg scanners live         | Terry  |
| April 12          | Mock cutover 2                     | Caleb  |
| April 20          | Cutover                            | Bryan  |
| May 18 to 22      | Memorial Day week, first big week  | Terry  |
| November 23 to 25 | Thanksgiving week                  | Terry  |

#### 7. Open points

- Excise filing for wine moves to RouteOps in the May period. Janice to confirm with the state.

- Harrisonburg label printers are a different model. Template work is under way.

- Database capacity. Ngozi has this.

## ByrdStreet\_BST-4471\_platform\_options.pdf

[Open the file](inputs/ByrdStreet_BST-4471_platform_options.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Byrd Street Technologies
BST-4471 | Prices valid to 2 April 2026
Page 1
Database platform options for Chickahominy Beverage
Proposal BST-4471, 16 February 2026, valid 45 days. Prepared for Marvin Morris and Caleb Bradley by Jamal
Contreras, solutions engineer, Byrd Street Technologies, Richmond, VA
We priced three ways to replace the platform under SQLPROD01. All three were tested with the RouteOps
replay kit on our bench; run data is in the CSV sent with this proposal. The kit replays each step with data
already in memory and the log discarded, so it compares processors only.
Option 1. Large hosts with SQL Server Enterprise
Two hosts, each with one 64-core Xeon Platinum 8592+ and 768 GB. Each delivers close to three times the total
throughput of one of your present hosts. Enterprise removes the memory and processor ceilings of Standard
edition, so SQL Server can use the whole machine and keep most of RouteOps in memory. Storage stays on
the HS4200. This is the platform most of our customers grow into.
Item
Qty
Unit
Extended
Host, 1x Platinum 8592+, 768 GB, 2x 25 GbE, 16 Gb FC
2
$46,900
$93,800
Hardware support, 3 years 24x7
2
$5,680
$11,360
vSphere subscription, 3 years prepaid, per core
128
$450
$57,600
SQL Server 2022 Enterprise, 2-core pack
8
$15,123
$120,984
Software Assurance, Enterprise, 2-core pack, per year
8
$3,781
$30,248 a year
Installation and migration
1
$11,200
$11,200
Option 2. Fast-clock hosts with local NVMe
Two hosts, each with one 16-core EPYC 9175F (up to 5.0 GHz) and 384 GB. As designed, the databases move
off the HS4200 onto mirrored NVMe inside each host and are kept in step with Basic Availability Groups, which
Standard edition includes. Log writes on this NVMe measured 0.10 ms on our bench. The two hosts can both go
in Richmond, or one in Richmond and one in Ashburn. Your present SQL Server Standard licenses carry over.
Item
Qty
Unit
Extended
Host, 1x EPYC 9175F, 384 GB, 2x 25 GbE, boot drives
2
$24,850
$49,700
NVMe kit, 4x 3.2 TB mixed use, per host
2
$7,360
$14,720
Hardware support, 3 years 24x7
2
$2,980
$5,960
vSphere subscription, 3 years prepaid, per core
32
$450
$14,400
Installation and migration
1
$8,900
$8,900
Total as designed
$93,680
Optional: dual-port 16 Gb FC adapter, to use your existing array
2
$1,610
$3,220
Line items can be ordered separately. Support and installation prices do not change if the NVMe kit is left out.
Option 3. SQL Server on Azure
SQL Server 2022 Standard on an E16bds_v5 VM in East US 2, Premium SSD v2, with an asynchronous copy in
Central US. RouteOps application servers move too. Measured log write 1.15 ms, data read 1.9 ms. A second,
synchronous copy for zero data loss can be added in another zone; we have not priced it.

--- page 2 of 2 ---
Byrd Street Technologies
BST-4471 | Prices valid to 2 April 2026
Page 2
Item
Price
Migration project, one time
$38,000
Azure compute, storage and SQL, 3-year reserved
$7,480 a month
ExpressRoute circuit and port
$1,150 a month
Memory only
Marvin asked for a price to take SQLPROD01's present hosts from 512 GB to 1 TB each so the VM can be
given 512 GB. Two kits, installed: $11,400.
Terms
Lead time: Option 1, 8 to 9 weeks. Option 2, 6 to 7 weeks. Memory, 2 weeks. All from purchase order. Prices
exclude sales tax. Not included in Options 1 and 2: Windows Server licenses for the new hosts, rack, power and
cabling. Customer to confirm license coverage.
```

## Corvane\_CVQ-26-01188\_flash\_array.pdf

[Open the file](inputs/Corvane_CVQ-26-01188_flash_array.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Corvane Storage
CVQ-26-01188 | Confidential to customer
Page 1
FlashLine F40 proposal and test results
Prepared for Marvin Morris, Chickahominy Beverage Co. Quote CVQ-26-01188, 11 February 2026.
Promotional price valid for orders signed by 27 February 2026.
Benjamin Lawson, Account Executive, Corvane Storage, Glen Allen, VA
Summary
Your wait statistics show more than half of all database wait time is spent reading from disk, at an average of
over 21 ms. Your HS4200 is a hybrid array from 2019. We restored your 4 February backup in our lab, replayed
that night's order file, and finished the database steps 45% faster on FlashLine F40 with no change to
RouteOps.
Night Release step
Production, 4 Feb (min)
FlashLine F40 lab (min)
Change
10 Import/close orders
7.5
5.2
-31%
20 Allocate
68.2
39.3
-42%
30 Price and excise
46.5
22.4
-52%
50 Pick release
23.8
12.7
-47%
Database steps
145.9
79.5
-45%
Step 40 was not run, as it does not use the database server.
Latency measured in the lab
Measure
HS4200 production
F40 lab
Average log write
4.02 ms
0.35 ms
Average data read during Night Release
6.2 ms
0.5 ms
Average data read since restart
21.7 ms
0.6 ms
Commercial
Item
Part
Qty
Price
FlashLine F40, 46 TB effective, 16/32 Gb FC, 3 years 24x7 support
included
CV-F40-46
1
$148,900 promotional (list
$186,125)
Installation and data migration
CV-PS-MIG
1
$12,500
Optional: FlashLine F20 replication partner, 3 years support included
CV-F20-23
1
$61,300
Optional: Synchronous and periodic replication software
CV-REPL
1
Included with F20
Delivery is 10 to 12 weeks from signed order. Prices exclude sales tax. FlashLine arrays replicate to FlashLine
arrays only.

--- page 2 of 2 ---
Corvane Storage
CVQ-26-01188 | Confidential to customer
Page 2
Appendix A. Test environment
Component
Lab configuration
Host
2x Intel Xeon Gold 6254, 512 GB, matched to customer production host
Virtual machine
vSphere 8.0 U3, 16 vCPU (2 sockets x 8 cores), 192 GB, no other guests
SQL Server
2019 Standard CU32, max server memory 180,224 MB, 16 schedulers online
Database
RouteOps and OrderHub restored from 5 Feb full backup. FULL recovery, RCSI on, delayed
durability disabled
Storage
One FlashLine F40. Separate volumes for data, log and tempdb. Replication license not installed
Workload
Order file of 4 February 2026, 49,806 lines. PRICE_WORKERS = 8
Passes
One warm-up and three measured. Spread between measured passes under 1.5%
Appendix B. Synthetic test
Profile
Queue depth
IOPS
Avg latency
8 KB random read
32
412,000
0.31 ms
8 KB random read
128
688,000
0.74 ms
64 KB sequential read
16
61,400
0.52 ms
4 KB sequential write
1
8,900
0.11 ms
60 KB sequential write
1
3,250
0.30 ms
Appendix C. Growth
The F40 can be expanded in place to 184 TB effective. Data reduction is guaranteed at 3:1 for SQL Server
workloads that are not encrypted at the database level.
```

## IT-STD-014\_continuity\_standard.pdf

[Open the file](inputs/IT-STD-014_continuity_standard.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Chickahominy Beverage Co.
IT-STD-014 rev 3 | Internal
Page 1
IT Continuity and Recovery Standard
Document IT-STD-014, revision 3. Approved by L. Freeman (COO) and J. Gray (CFO), 12 August 2024. Next
review August 2026. Owner: N. Lucas.
1. Purpose and scope
This standard sets how much data the company may lose, and how long it may be without a system, when
equipment or a whole site fails. It applies to systems run from the Commerce Road data room and to the
recovery cage in Ashburn. It is reviewed with the external auditors each year. Exceptions need both signatures
above.
2. Recovery objectives
System / database
Tier
Max data loss, site
failure (RPO)
Back in service, site
failure (RTO)
Single server failure
OrderHub (accepted retailer orders,
handheld payments)
1
Zero
2 hours
Automatic, within 15
minutes, in Richmond
RouteOps (inventory, pricing, night
release, routes, excise)
1
15 minutes
4 hours
Automatic, within 15
minutes, in Richmond
Route solver (RTE-APP01)
2
24 hours
4 hours
Automatic, within 30
minutes
Finance / GL
2
4 hours
8 hours
Next business day
File shares, label templates
3
24 hours
24 hours
Next business day
Test and training
4
Rebuild
5 days
None
2.1. OrderHub is set at zero because an accepted order is the only record we have of what the retailer asked for.
RouteOps work after the last recovery point can be rebuilt from OrderHub and from the scanners.
2.2. Both columns apply at the same time. A copy in Ashburn does not stand in for surviving a server failure in
Richmond, and the reverse.
3. Operating from Ashburn
When running from Ashburn the night release completion target relaxes to 11:30 p.m. Dispatch will stagger
departures. No other service target changes.
4. Testing
Ashburn failover is exercised twice a year (March and September). The September 2025 exercise brought
OrderHub up in 1 h 12 min and RouteOps in 1 h 31 min. Server failure is tested each quarter by powering off
one Richmond host; the last test (14 November 2025) restarted SQLPROD01 in 4 min 20 s.
5. Records
Backups are kept 35 days on site and 13 months in the Ashburn vault. Restores are sampled monthly by the
database administrator.

--- page 2 of 2 ---
Chickahominy Beverage Co.
IT-STD-014 rev 3 | Internal
Page 2
Revision history
Rev
Date
Change
1
03/2019
First issue, all Tier 1 systems zero loss
2
06/2021
Ashburn cage replaces Roanoke
3
08/2024
Tier 1 split: RouteOps moved from zero to 15 minutes; section 2.2 added at auditors' request
```

## RouteOps\_8.4\_support\_matrix.pdf

[Open the file](inputs/RouteOps_8.4_support_matrix.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Stavewright Software
RO84-PSM issue 11 | Customer distribution
Page 1
RouteOps 8.4 Platform and Support Matrix
Stavewright Software, document RO84-PSM, issue 11, 14 January 2026. Configurations not listed here are
outside standard support.
1. Database platform
Platform
Status
Notes
SQL Server 2019 (CU20 or later)
Supported
Standard or Enterprise
SQL Server 2022 (CU10 or later)
Supported
Standard or Enterprise. Compatibility level 150
SQL Server 2025
Not certified
Planned with RouteOps 9.0, first half 2027
SQL Server on Azure VM
Supported
Same versions as above. Application tier must be in the
same region
Azure SQL Database, Azure SQL Managed
Instance
Not supported
PostgreSQL, Oracle
Not supported
1.1. RouteOps and OrderHub must be on the same SQL Server instance. Night Release and order entry use
cross-database transactions.
1.2. Either database may be given its own volumes. Data and log files may be moved with the application
stopped.
2. Database options
Option
Requirement
READ_COMMITTED_SNAPSHOT
ON
DELAYED_DURABILITY
DISABLED. ALLOWED and FORCED are not supported on either database
Recovery model
FULL in production
Memory-optimized tables
Not supported for RouteOps objects
Page compression
Supported, optional
Added indexes
Permitted with prefix ZZ_. Changes to supplied procedures void support
TDE
Supported

--- page 2 of 2 ---
Stavewright Software
RO84-PSM issue 11 | Customer distribution
Page 2
3. Night Release
Step
How it runs
Settings
10 Import/close
orders
One session
None
20 Allocate
One session. Works through lines in code-date and fair-share
order, so a later line depends on every earlier one. Each
reservation, lot hold and ledger entry is its own commit
None. Commit behavior is fixed
30 Price and excise
Work is divided evenly among PRICE_WORKERS sessions.
Scales with workers as long as each has a processor to run on
PRICE_WORKERS 1 to 8
40 Route solve
Runs on the application server (RTE-APP01). Depots are solved
one after another. The solver always uses its full time limit, then
keeps the best plan found. Load and write-back add about a minute
per depot
ROUTE_MAX_SOLVE_MIN 8 to
20 per depot. Below 12, expect 1
to 2% more route miles
50 Pick release
One session. Waves are issued in load order
None
3.1. Steps run in order and do not overlap. A failed run restarts from the last completed step. Allocation may be
reversed and run again from OrderHub up to the time pick release starts.
3.2. One Night Release run covers every depot in the company. Fair-share allocation of scarce items across
accounts needs all orders to be present when step 20 begins.
4. Availability and recovery
Supported: hypervisor restart, failover cluster instances, availability groups, and storage replication. If the two
databases are recovered to different points in time, run the OrderHub reconciliation utility (roh_reconcile) before
opening the system to users. It reports and re-queues orders that OrderHub holds and RouteOps does not.
5. Mobile client
RouteOps Mobile 8.4 supports up to 400 devices for each instance. A full morning sync issues 50,000 to 60,000
small calls for each device. Device count, not order volume, drives the morning load.
6. Current site settings on file (customer 2217)
PRICE_WORKERS = 8. ROUTE_MAX_SOLVE_MIN = 12. Depots: RIC, CHE. Last reviewed with C. Bradley 9
October 2025.
```

## SQLPROD01\_diag\_pack\_2026-02-05.xlsx

[Open the file](inputs/SQLPROD01_diag_pack_2026-02-05.xlsx) · Excel workbook, 56 KB

**Sheet: ServerConfig**

| property | value |
|---|---|
| ServerName | SQLPROD01 |
| Edition | Standard Edition (64-bit) |
| ProductVersion | 15.0.4430.1 |
| ProductUpdateLevel | CU32 |
| OS | Windows Server 2022 Standard (VM, VMware) |
| sqlserver\_start\_time | 2026-01-11 05:10:44 |
| cpu\_count (sys.dm\_os\_sys\_info) | 16 |
| hyperthread\_ratio | 1 |
| physical\_memory\_mb | 196608 |
| max server memory (MB) | 180224 |
| sql\_memory\_model\_desc | LOCK\_PAGES |
| MAXDOP | 4 |
| cost threshold for parallelism | 50 |
| optimize for ad hoc workloads | 1 |
| backup compression default | 1 |
| tempdb data files | 4 |
| affinity mask | 0 (auto) |
| IsHadrEnabled | 0 |
| IsClustered | 0 |
| RouteOps: recovery / RCSI / delayed durability | FULL / ON / DISABLED |
| OrderHub: recovery / RCSI / delayed durability | FULL / ON / DISABLED |
| Windows power plan (guest) / host BIOS | High performance / Maximum performance |

**Sheet: dm\_os\_schedulers**

| captured | parent\_node\_id | scheduler\_id | cpu\_id | status | is\_online | is\_idle | current\_tasks\_count | runnable\_tasks\_count | work\_queue\_count |
|---|---|---|---|---|---|---|---|---|---|
| 2026-02-04 06:20 | 0 | 0 | 0 | VISIBLE ONLINE | 1 | 0 | 25 | 9 | 0 |
| 2026-02-04 06:20 | 0 | 1 | 1 | VISIBLE ONLINE | 1 | 0 | 25 | 11 | 0 |
| 2026-02-04 06:20 | 0 | 2 | 2 | VISIBLE ONLINE | 1 | 0 | 19 | 8 | 0 |
| 2026-02-04 06:20 | 0 | 3 | 3 | VISIBLE ONLINE | 1 | 0 | 25 | 10 | 0 |
| 2026-02-04 06:20 | 0 | 4 | 4 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 06:20 | 0 | 5 | 5 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 06:20 | 0 | 6 | 6 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 06:20 | 0 | 7 | 7 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 06:20 | 0 | 8 | 8 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 06:20 | 0 | 9 | 9 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 06:20 | 0 | 10 | 10 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 06:20 | 0 | 11 | 11 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 06:20 | 0 | 12 | 12 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 06:20 | 0 | 13 | 13 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 06:20 | 0 | 14 | 14 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 06:20 | 0 | 15 | 15 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 06:20 | 64 | 1048576 | 0 | VISIBLE ONLINE (DAC) | 1 | 1 | 1 | 0 | 0 |
| 2026-02-04 20:00 | 0 | 0 | 0 | VISIBLE ONLINE | 1 | 0 | 11 | 1 | 0 |
| 2026-02-04 20:00 | 0 | 1 | 1 | VISIBLE ONLINE | 1 | 0 | 9 | 1 | 0 |
| 2026-02-04 20:00 | 0 | 2 | 2 | VISIBLE ONLINE | 1 | 0 | 9 | 1 | 0 |
| 2026-02-04 20:00 | 0 | 3 | 3 | VISIBLE ONLINE | 1 | 0 | 12 | 1 | 0 |
| 2026-02-04 20:00 | 0 | 4 | 4 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 20:00 | 0 | 5 | 5 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 20:00 | 0 | 6 | 6 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 20:00 | 0 | 7 | 7 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 20:00 | 0 | 8 | 8 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 20:00 | 0 | 9 | 9 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 20:00 | 0 | 10 | 10 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 20:00 | 0 | 11 | 11 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 20:00 | 0 | 12 | 12 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 20:00 | 0 | 13 | 13 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 20:00 | 0 | 14 | 14 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 20:00 | 0 | 15 | 15 | VISIBLE OFFLINE | 0 | 1 | 0 | 0 | 0 |
| 2026-02-04 20:00 | 64 | 1048576 | 0 | VISIBLE ONLINE (DAC) | 1 | 1 | 1 | 0 | 0 |

**Sheet: Waits since restart**

| sys.dm\_os\_wait\_stats, benign waits filtered, 2026-02-05 12:00 (instance up since 2026-01-11 05:10) |   |   |   |   |   |
|---|---|---|---|---|---|
| wait\_type | waiting\_tasks\_count | wait\_time\_ms | signal\_wait\_time\_ms | pct\_of\_waits | avg\_wait\_ms |
| PAGEIOLATCH\_SH | 182865796 | 3967057764 | 79234824 | 57.7 | 21.69 |
| SOS\_SCHEDULER\_YIELD | 212671293 | 1564842914 | 1561461780 | 22.8 | 7.36 |
| CXPACKET | 23681044 | 414977144 | 8289012 | 6 | 17.52 |
| WRITELOG | 64017425 | 279830375 | 5288494 | 4.1 | 4.37 |
| BACKUPIO | 12324141 | 258806964 | 5174968 | 3.8 | 21 |
| PAGEIOLATCH\_EX | 5999582 | 155989134 | 3118426 | 2.3 | 26 |
| BACKUPTHREAD | 609609 | 115825819 | 2315568 | 1.7 | 190 |
| LATCH\_EX | 5599441 | 41163848 | 820862 | 0.6 | 7.35 |
| LCK\_M\_U | 914914 | 31413817 | 620853 | 0.5 | 34.34 |
| ASYNC\_IO\_COMPLETION | 93148 | 28875958 | 576593 | 0.4 | 310 |
| PAGELATCH\_EX | 9587580 | 6709899 | 132734 | 0.1 | 0.7 |
| ASYNC\_NETWORK\_IO | 4072411 | 5687470 | 99107 | 0.1 | 1.4 |
| LCK\_M\_S | 85402 | 768625 | 0 | 0 | 9 |
| MEMORY\_ALLOCATION\_EXT | 30605749 | 288970 | 0 | 0 | 0.01 |

**Sheet: Waits 15min**

| Same DMV collected every 15 min by Agent job. Values are the raw cumulative counters. |   |   |   |   |
|---|---|---|---|---|
| captured | wait\_type | waiting\_tasks\_count | wait\_time\_ms | signal\_wait\_time\_ms |
| 2026-02-04 12:00 | PAGEIOLATCH\_SH | 175910456 | 3816354894 | 76224825 |
| 2026-02-04 12:00 | PAGEIOLATCH\_EX | 5768713 | 149986540 | 2998421 |
| 2026-02-04 12:00 | SOS\_SCHEDULER\_YIELD | 201042476 | 1478543045 | 1475348047 |
| 2026-02-04 12:00 | CXPACKET | 22669305 | 397217515 | 7934282 |
| 2026-02-04 12:00 | BACKUPIO | 11802418 | 247850781 | 4955892 |
| 2026-02-04 12:00 | BACKUPTHREAD | 583596 | 110883349 | 2216758 |
| 2026-02-04 12:00 | WRITELOG | 61310160 | 268018060 | 5065317 |
| 2026-02-04 12:00 | ASYNC\_IO\_COMPLETION | 89198 | 27651458 | 552138 |
| 2026-02-04 12:00 | LCK\_M\_S | 81785 | 736072 | 0 |
| 2026-02-04 12:00 | LCK\_M\_U | 876005 | 30077867 | 594444 |
| 2026-02-04 12:00 | PAGELATCH\_EX | 9167080 | 6415607 | 126915 |
| 2026-02-04 12:00 | ASYNC\_NETWORK\_IO | 3899638 | 5446178 | 94915 |
| 2026-02-04 12:00 | MEMORY\_ALLOCATION\_EXT | 29309049 | 276724 | 0 |
| 2026-02-04 12:00 | LATCH\_EX | 5362109 | 39420430 | 786106 |
| 2026-02-04 12:15 | PAGEIOLATCH\_SH | 175954959 | 3816626355 | 76230247 |
| 2026-02-04 12:15 | PAGEIOLATCH\_EX | 5768713 | 149986540 | 2998421 |
| 2026-02-04 12:15 | SOS\_SCHEDULER\_YIELD | 201120549 | 1478582077 | 1475386684 |
| 2026-02-04 12:15 | CXPACKET | 22679524 | 397289048 | 7935705 |
| 2026-02-04 12:15 | BACKUPIO | 11802418 | 247850781 | 4955892 |
| 2026-02-04 12:15 | BACKUPTHREAD | 583596 | 110883349 | 2216758 |
| 2026-02-04 12:15 | WRITELOG | 61336248 | 268123710 | 5067423 |
| 2026-02-04 12:15 | ASYNC\_IO\_COMPLETION | 89198 | 27651458 | 552138 |
| 2026-02-04 12:15 | LCK\_M\_S | 81824 | 736423 | 0 |
| 2026-02-04 12:15 | LCK\_M\_U | 876429 | 30090587 | 594693 |
| 2026-02-04 12:15 | PAGELATCH\_EX | 9167080 | 6415607 | 126915 |
| 2026-02-04 12:15 | ASYNC\_NETWORK\_IO | 3901438 | 5448693 | 94958 |
| 2026-02-04 12:15 | MEMORY\_ALLOCATION\_EXT | 29322828 | 276854 | 0 |
| 2026-02-04 12:15 | LATCH\_EX | 5362109 | 39420430 | 786106 |
| 2026-02-04 12:30 | PAGEIOLATCH\_SH | 175998149 | 3816889807 | 76235509 |
| 2026-02-04 12:30 | PAGEIOLATCH\_EX | 5768713 | 149986540 | 2998421 |
| 2026-02-04 12:30 | SOS\_SCHEDULER\_YIELD | 201198565 | 1478621082 | 1475425293 |
| 2026-02-04 12:30 | CXPACKET | 22689714 | 397360378 | 7937125 |
| 2026-02-04 12:30 | BACKUPIO | 11802418 | 247850781 | 4955892 |
| 2026-02-04 12:30 | BACKUPTHREAD | 583596 | 110883349 | 2216758 |
| 2026-02-04 12:30 | WRITELOG | 61362000 | 268227997 | 5069499 |
| 2026-02-04 12:30 | ASYNC\_IO\_COMPLETION | 89198 | 27651458 | 552138 |
| 2026-02-04 12:30 | LCK\_M\_S | 81864 | 736783 | 0 |
| 2026-02-04 12:30 | LCK\_M\_U | 876878 | 30104057 | 594956 |
| 2026-02-04 12:30 | PAGELATCH\_EX | 9167080 | 6415607 | 126915 |
| 2026-02-04 12:30 | ASYNC\_NETWORK\_IO | 3903234 | 5451202 | 95001 |
| 2026-02-04 12:30 | MEMORY\_ALLOCATION\_EXT | 29336408 | 276986 | 0 |
| 2026-02-04 12:30 | LATCH\_EX | 5362109 | 39420430 | 786106 |
| 2026-02-04 12:45 | PAGEIOLATCH\_SH | 176042804 | 3817162197 | 76240949 |
| 2026-02-04 12:45 | PAGEIOLATCH\_EX | 5768713 | 149986540 | 2998421 |
| 2026-02-04 12:45 | SOS\_SCHEDULER\_YIELD | 201276781 | 1478660187 | 1475464002 |
| 2026-02-04 12:45 | CXPACKET | 22700105 | 397433115 | 7938571 |
| 2026-02-04 12:45 | BACKUPIO | 11802418 | 247850781 | 4955892 |
| 2026-02-04 12:45 | BACKUPTHREAD | 583596 | 110883349 | 2216758 |
| 2026-02-04 12:45 | WRITELOG | 61388770 | 268336407 | 5071660 |
| 2026-02-04 12:45 | ASYNC\_IO\_COMPLETION | 89198 | 27651458 | 552138 |
| 2026-02-04 12:45 | LCK\_M\_S | 81903 | 737134 | 0 |
| 2026-02-04 12:45 | LCK\_M\_U | 877318 | 30117257 | 595213 |
| 2026-02-04 12:45 | PAGELATCH\_EX | 9167080 | 6415607 | 126915 |
| 2026-02-04 12:45 | ASYNC\_NETWORK\_IO | 3905086 | 5453787 | 95045 |
| 2026-02-04 12:45 | MEMORY\_ALLOCATION\_EXT | 29350159 | 277117 | 0 |
| 2026-02-04 12:45 | LATCH\_EX | 5362109 | 39420430 | 786106 |
| 2026-02-04 13:00 | PAGEIOLATCH\_SH | 176085849 | 3817424765 | 76246193 |
| 2026-02-04 13:00 | PAGEIOLATCH\_EX | 5768713 | 149986540 | 2998421 |

… (1,300 more rows in the original file)

**Sheet: NR session capture**

| Night Release 2026-02-04 (49,806 lines). dm\_exec\_sessions + dm\_exec\_session\_wait\_stats read at the end of each step. One commit = one WRITELOG wait. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| step | session\_id | elapsed\_ms | cpu\_time\_ms | wait\_type | waiting\_tasks\_count | wait\_time\_ms | signal\_wait\_time\_ms |
| 10 Import/close orders | 87 | 448000 | 298836 | WRITELOG | 49 | 196 | 2 |
| 10 Import/close orders | 87 | 448000 | 298836 | PAGEIOLATCH\_SH | 24099 | 147923 | 1195 |
| 10 Import/close orders | 87 | 448000 | 298836 | SOS\_SCHEDULER\_YIELD | 71151 | 328 | 328 |
| 20 Allocate | 91 | 4093000 | 2191464 | WRITELOG | 448254 | 1801981 | 26895 |
| 20 Allocate | 91 | 4093000 | 2191464 | PAGEIOLATCH\_SH | 16066 | 98615 | 796 |
| 20 Allocate | 91 | 4093000 | 2191464 | SOS\_SCHEDULER\_YIELD | 521777 | 2410 | 2410 |
| 30 Price &amp; excise | 101 | 2787000 | 1336092 | SOS\_SCHEDULER\_YIELD | 325876 | 1441808 | 1441308 |
| 30 Price &amp; excise | 101 | 2787000 | 1336092 | WRITELOG | 1557 | 6280 | 90 |
| 30 Price &amp; excise | 101 | 2787000 | 1336092 | PAGEIOLATCH\_SH | 398 | 2480 | 20 |
| 30 Price &amp; excise | 102 | 2787000 | 1368265 | SOS\_SCHEDULER\_YIELD | 333723 | 1409635 | 1409135 |
| 30 Price &amp; excise | 102 | 2787000 | 1368265 | WRITELOG | 1557 | 6280 | 90 |
| 30 Price &amp; excise | 102 | 2787000 | 1368265 | PAGEIOLATCH\_SH | 398 | 2480 | 20 |
| 30 Price &amp; excise | 103 | 2787000 | 1329099 | SOS\_SCHEDULER\_YIELD | 324170 | 1448801 | 1448301 |
| 30 Price &amp; excise | 103 | 2787000 | 1329099 | WRITELOG | 1557 | 6280 | 90 |
| 30 Price &amp; excise | 103 | 2787000 | 1329099 | PAGEIOLATCH\_SH | 398 | 2480 | 20 |
| 30 Price &amp; excise | 104 | 2787000 | 1346382 | SOS\_SCHEDULER\_YIELD | 328385 | 1431518 | 1431018 |
| 30 Price &amp; excise | 104 | 2787000 | 1346382 | WRITELOG | 1557 | 6280 | 90 |
| 30 Price &amp; excise | 104 | 2787000 | 1346382 | PAGEIOLATCH\_SH | 398 | 2480 | 20 |
| 30 Price &amp; excise | 105 | 2787000 | 1356433 | SOS\_SCHEDULER\_YIELD | 330837 | 1421467 | 1420967 |
| 30 Price &amp; excise | 105 | 2787000 | 1356433 | WRITELOG | 1557 | 6280 | 90 |
| 30 Price &amp; excise | 105 | 2787000 | 1356433 | PAGEIOLATCH\_SH | 398 | 2480 | 20 |
| 30 Price &amp; excise | 106 | 2787000 | 1319196 | SOS\_SCHEDULER\_YIELD | 321755 | 1458704 | 1458204 |
| 30 Price &amp; excise | 106 | 2787000 | 1319196 | WRITELOG | 1557 | 6280 | 90 |
| 30 Price &amp; excise | 106 | 2787000 | 1319196 | PAGEIOLATCH\_SH | 398 | 2480 | 20 |
| 30 Price &amp; excise | 107 | 2787000 | 1352722 | SOS\_SCHEDULER\_YIELD | 329932 | 1425178 | 1424678 |
| 30 Price &amp; excise | 107 | 2787000 | 1352722 | WRITELOG | 1557 | 6280 | 90 |
| 30 Price &amp; excise | 107 | 2787000 | 1352722 | PAGEIOLATCH\_SH | 398 | 2480 | 20 |
| 30 Price &amp; excise | 108 | 2787000 | 1349901 | SOS\_SCHEDULER\_YIELD | 329244 | 1427999 | 1427499 |
| 30 Price &amp; excise | 108 | 2787000 | 1349901 | WRITELOG | 1557 | 6280 | 90 |
| 30 Price &amp; excise | 108 | 2787000 | 1349901 | PAGEIOLATCH\_SH | 398 | 2480 | 20 |
| 40 Route solve | 98 | 1581000 | 5310 | ASYNC\_NETWORK\_IO | 2212 | 3904 | 70 |
| 40 Route solve | 98 | 1581000 | 5310 | (sleeping - no request) |   |   |   |
| 50 Pick release | 94 | 1428000 | 697284 | WRITELOG | 169340 | 680746 | 10160 |
| 50 Pick release | 94 | 1428000 | 697284 | PAGEIOLATCH\_SH | 8033 | 49307 | 398 |
| 50 Pick release | 94 | 1428000 | 697284 | SOS\_SCHEDULER\_YIELD | 166020 | 767 | 767 |

**Sheet: File stats**

| sys.dm\_io\_virtual\_file\_stats, counters cumulative since restart |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| captured | database | file | drive | size\_gb | num\_of\_reads | io\_stall\_read\_ms | num\_of\_writes | io\_stall\_write\_ms | avg\_read\_ms | avg\_write\_ms |
| 2026-02-04 18:15 | RouteOps | RouteOps\_data1 | D: | 745 | 61200000 | 1707480000 | 9100000 | 111930000 | 27.9 | 12.3 |
| 2026-02-04 18:15 | RouteOps | RouteOps\_data2 | D: | 668 | 54800000 | 1485080000 | 8400000 | 101640000 | 27.1 | 12.1 |
| 2026-02-04 18:15 | RouteOps | RouteOps\_log | L: | 180 | 600000 | 4860000 | 24100000 | 110859999 | 8.1 | 4.6 |
| 2026-02-04 18:15 | OrderHub | OrderHub\_data | D: | 84 | 2200000 | 25080000 | 1100000 | 6710000 | 11.4 | 6.1 |
| 2026-02-04 18:15 | OrderHub | OrderHub\_log | L: | 24 | 50000 | 260000 | 6200000 | 25234000 | 5.2 | 4.1 |
| 2026-02-04 18:15 | tempdb | temp1-4 | T: | 96 | 7400000 | 72520000 | 8000000 | 70400000 | 9.8 | 8.8 |
| 2026-02-04 18:15 | tempdb | templog | T: | 16 | 10000 | 40000 | 1200000 | 5040000 | 4 | 4.2 |
| 2026-02-04 21:15 | RouteOps | RouteOps\_data1 | D: | 745 | 61213100 | 1707561220 | 9191000 | 112330400 | 27.9 | 12.2 |
| 2026-02-04 21:15 | RouteOps | RouteOps\_data2 | D: | 668 | 54811800 | 1485153160 | 8484000 | 102009600 | 27.1 | 12 |
| 2026-02-04 21:15 | RouteOps | RouteOps\_log | L: | 180 | 600310 | 4860496 | 24732154 | 113401259 | 8.1 | 4.6 |
| 2026-02-04 21:15 | OrderHub | OrderHub\_data | D: | 84 | 2202600 | 25095340 | 1100900 | 6713870 | 11.4 | 6.1 |
| 2026-02-04 21:15 | OrderHub | OrderHub\_log | L: | 24 | 50020 | 260040 | 6205200 | 25254956 | 5.2 | 4.1 |
| 2026-02-04 21:15 | tempdb | temp1-4 | T: | 96 | 7421000 | 72622900 | 8052000 | 70618400 | 9.8 | 8.8 |
| 2026-02-04 21:15 | tempdb | templog | T: | 16 | 10010 | 40020 | 1203900 | 5055600 | 4 | 4.2 |

**Sheet: QueryStore 0530-0800**

| Query Store runtime stats rolled up by object, interval 2026-02-04 05:30-08:00, both databases |   |   |   |   |
|---|---|---|---|---|
| object | executions | avg\_cpu\_ms | avg\_duration\_ms | total\_cpu\_sec |
| usp\_SyncDownRoute | 427843 | 19.4 | 64.2 | 8300 |
| usp\_PriceBookDelta | 134334 | 44.1 | 161.8 | 5924 |
| usp\_AcctBalanceByRoute | 329371 | 12.6 | 42.8 | 4150 |
| usp\_OnHandByCodeDate | 370193 | 8.9 | 30.6 | 3295 |
| usp\_PlanogramPull | 103653 | 21.7 | 71.8 | 2249 |
| usp\_PutOrderDraft | 800336 | 1.9 | 6.6 | 1521 |
| usp\_OrderLineValidate | 1548800 | 0.9 | 3.3 | 1394 |
| usp\_KegDepositBalance | 148800 | 6.6 | 21.9 | 982 |
| usp\_ARHoldCheck | 294171 | 2.8 | 10.3 | 824 |
| usp\_PromoEligibility | 45852 | 15.2 | 52.1 | 697 |
| usp\_DeviceHeartbeat | 950400 | 0.3 | 1 | 285 |
| (all other statements) | 200167 | 10.288 | 34.98 | 2059 |

**Sheet: Handheld sync**

| RouteOps Mobile full morning sync, Wed 2026-02-04, 96 devices. Last device finished 07:43. |   |   |   |   |
|---|---|---|---|---|
| interval\_start | devices\_started | devices\_finished | still\_running\_at\_end | median\_minutes\_of\_finished |
| 2026-02-04 05:30 | 15 | 0 | 15 |   |
| 2026-02-04 05:45 | 19 | 1 | 33 | 17 |
| 2026-02-04 06:00 | 19 | 4 | 48 | 29 |
| 2026-02-04 06:15 | 17 | 8 | 57 | 38 |
| 2026-02-04 06:30 | 15 | 12 | 60 | 46 |
| 2026-02-04 06:45 | 11 | 14 | 57 | 51 |
| 2026-02-04 07:00 | 0 | 17 | 40 | 54 |
| 2026-02-04 07:15 | 0 | 19 | 21 | 55 |
| 2026-02-04 07:30 | 0 | 21 | 0 | 52 |

## byrdstreet\_lab\_replay\_runs.csv

[Open the file](inputs/byrdstreet_lab_replay_runs.csv) · CSV table, 7 KB

| run\_id | platform | cpu | step | pass | lines\_replayed | sessions | cpu\_time\_ms | elapsed\_ms | note |
|---|---|---|---|---|---|---|---|---|---|
| BST-2601 | REF | 2x Xeon Gold 6254 (18c) | 10 Import/close orders | 1 | 20000 | 1 | 126963 | 172092 | cold cache |
| BST-2602 | REF | 2x Xeon Gold 6254 (18c) | 10 Import/close orders | 2 | 20000 | 1 | 118893 | 120075 |   |
| BST-2603 | REF | 2x Xeon Gold 6254 (18c) | 10 Import/close orders | 3 | 20000 | 1 | 119402 | 120168 |   |
| BST-2604 | REF | 2x Xeon Gold 6254 (18c) | 10 Import/close orders | 4 | 20000 | 1 | 120157 | 121301 |   |
| BST-2605 | REF | 2x Xeon Gold 6254 (18c) | 10 Import/close orders | 5 | 20000 | 1 | 120402 | 121208 |   |
| BST-2606 | REF | 2x Xeon Gold 6254 (18c) | 20 Allocate | 1 | 20000 | 1 | 939894 | 1269734 | cold cache |
| BST-2607 | REF | 2x Xeon Gold 6254 (18c) | 20 Allocate | 2 | 20000 | 1 | 873873 | 877732 |   |
| BST-2608 | REF | 2x Xeon Gold 6254 (18c) | 20 Allocate | 3 | 20000 | 1 | 883157 | 887239 |   |
| BST-2609 | REF | 2x Xeon Gold 6254 (18c) | 20 Allocate | 4 | 20000 | 1 | 884233 | 888230 |   |
| BST-2610 | REF | 2x Xeon Gold 6254 (18c) | 20 Allocate | 5 | 20000 | 1 | 883321 | 887079 |   |
| BST-2611 | REF | 2x Xeon Gold 6254 (18c) | 30 Price &amp; excise | 1 | 20000 | 8 | 4597658 | 776341 | cold cache |
| BST-2612 | REF | 2x Xeon Gold 6254 (18c) | 30 Price &amp; excise | 2 | 20000 | 8 | 4349999 | 546272 |   |
| BST-2613 | REF | 2x Xeon Gold 6254 (18c) | 30 Price &amp; excise | 3 | 20000 | 8 | 4273215 | 536871 |   |
| BST-2614 | REF | 2x Xeon Gold 6254 (18c) | 30 Price &amp; excise | 4 | 20000 | 8 | 4351889 | 546520 |   |
| BST-2615 | REF | 2x Xeon Gold 6254 (18c) | 30 Price &amp; excise | 5 | 20000 | 8 | 4367456 | 548353 |   |
| BST-2616 | REF | 2x Xeon Gold 6254 (18c) | 50 Pick release | 1 | 20000 | 1 | 292341 | 395216 | cold cache |
| BST-2617 | REF | 2x Xeon Gold 6254 (18c) | 50 Pick release | 2 | 20000 | 1 | 277974 | 279645 |   |
| BST-2618 | REF | 2x Xeon Gold 6254 (18c) | 50 Pick release | 3 | 20000 | 1 | 279690 | 281623 |   |
| BST-2619 | REF | 2x Xeon Gold 6254 (18c) | 50 Pick release | 4 | 20000 | 1 | 280715 | 282412 |   |
| BST-2620 | REF | 2x Xeon Gold 6254 (18c) | 50 Pick release | 5 | 20000 | 1 | 278945 | 280795 |   |
| BST-2621 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 10 Import/close orders | 1 | 20000 | 1 | 104011 | 140875 | cold cache |
| BST-2622 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 10 Import/close orders | 2 | 20000 | 1 | 98597 | 99552 |   |
| BST-2623 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 10 Import/close orders | 3 | 20000 | 1 | 97767 | 98812 |   |
| BST-2624 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 10 Import/close orders | 4 | 20000 | 1 | 98104 | 99021 |   |
| BST-2625 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 10 Import/close orders | 5 | 20000 | 1 | 98280 | 99148 |   |
| BST-2626 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 20 Allocate | 1 | 20000 | 1 | 777497 | 1050126 | cold cache |
| BST-2627 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 20 Allocate | 2 | 20000 | 1 | 724680 | 728431 |   |
| BST-2628 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 20 Allocate | 3 | 20000 | 1 | 725330 | 728681 |   |
| BST-2629 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 20 Allocate | 4 | 20000 | 1 | 725578 | 729005 |   |
| BST-2630 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 20 Allocate | 5 | 20000 | 1 | 729119 | 732752 |   |
| BST-2631 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 30 Price &amp; excise | 1 | 20000 | 8 | 3798236 | 641464 | cold cache |
| BST-2632 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 30 Price &amp; excise | 2 | 20000 | 8 | 3583293 | 450140 |   |
| BST-2633 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 30 Price &amp; excise | 3 | 20000 | 8 | 3562083 | 447647 |   |
| BST-2634 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 30 Price &amp; excise | 4 | 20000 | 8 | 3561703 | 447357 |   |
| BST-2635 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 30 Price &amp; excise | 5 | 20000 | 8 | 3591717 | 451629 |   |
| BST-2636 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 50 Pick release | 1 | 20000 | 1 | 245539 | 331936 | cold cache |
| BST-2637 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 50 Pick release | 2 | 20000 | 1 | 233059 | 234570 |   |
| BST-2638 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 50 Pick release | 3 | 20000 | 1 | 229913 | 231120 |   |
| BST-2639 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 50 Pick release | 4 | 20000 | 1 | 231939 | 233273 |   |
| BST-2640 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 50 Pick release | 5 | 20000 | 1 | 232818 | 234286 |   |
| BST-2641 | OPT2 | 1x EPYC 9175F (16c) | 10 Import/close orders | 1 | 20000 | 1 | 72700 | 98962 | cold cache |
| BST-2642 | OPT2 | 1x EPYC 9175F (16c) | 10 Import/close orders | 2 | 20000 | 1 | 68569 | 69338 |   |
| BST-2643 | OPT2 | 1x EPYC 9175F (16c) | 10 Import/close orders | 3 | 20000 | 1 | 69304 | 70148 |   |
| BST-2644 | OPT2 | 1x EPYC 9175F (16c) | 10 Import/close orders | 4 | 20000 | 1 | 68648 | 69307 |   |
| BST-2645 | OPT2 | 1x EPYC 9175F (16c) | 10 Import/close orders | 5 | 20000 | 1 | 69023 | 70048 |   |
| BST-2646 | OPT2 | 1x EPYC 9175F (16c) | 20 Allocate | 1 | 20000 | 1 | 535763 | 724061 | cold cache |
| BST-2647 | OPT2 | 1x EPYC 9175F (16c) | 20 Allocate | 2 | 20000 | 1 | 501415 | 504116 |   |
| BST-2648 | OPT2 | 1x EPYC 9175F (16c) | 20 Allocate | 3 | 20000 | 1 | 499405 | 502050 |   |
| BST-2649 | OPT2 | 1x EPYC 9175F (16c) | 20 Allocate | 4 | 20000 | 1 | 504954 | 507441 |   |
| BST-2650 | OPT2 | 1x EPYC 9175F (16c) | 20 Allocate | 5 | 20000 | 1 | 505138 | 507989 |   |
| BST-2651 | OPT2 | 1x EPYC 9175F (16c) | 30 Price &amp; excise | 1 | 20000 | 8 | 2639750 | 446234 | cold cache |
| BST-2652 | OPT2 | 1x EPYC 9175F (16c) | 30 Price &amp; excise | 2 | 20000 | 8 | 2466131 | 310222 |   |
| BST-2653 | OPT2 | 1x EPYC 9175F (16c) | 30 Price &amp; excise | 3 | 20000 | 8 | 2485274 | 312275 |   |
| BST-2654 | OPT2 | 1x EPYC 9175F (16c) | 30 Price &amp; excise | 4 | 20000 | 8 | 2475854 | 311075 |   |
| BST-2655 | OPT2 | 1x EPYC 9175F (16c) | 30 Price &amp; excise | 5 | 20000 | 8 | 2506662 | 315429 |   |
| BST-2656 | OPT2 | 1x EPYC 9175F (16c) | 50 Pick release | 1 | 20000 | 1 | 168629 | 228371 | cold cache |
| BST-2657 | OPT2 | 1x EPYC 9175F (16c) | 50 Pick release | 2 | 20000 | 1 | 160150 | 161662 |   |
| BST-2658 | OPT2 | 1x EPYC 9175F (16c) | 50 Pick release | 3 | 20000 | 1 | 159265 | 160603 |   |
| BST-2659 | OPT2 | 1x EPYC 9175F (16c) | 50 Pick release | 4 | 20000 | 1 | 159383 | 160594 |   |

… (21 more rows in the original file)

## infra\_notes\_mmorris.txt

[Open the file](inputs/infra_notes_mmorris.txt) · text, 3 KB

```
infra notes for the sqlprod01 review -- M. Morris, updated 2/17/2026
====================================================================

HOSTS
  RIC-ESX01  2x Xeon Gold 6254 (18c, 3.1 base / 4.0 turbo)  512 GB  bought 11/2019   FC 16Gb
  RIC-ESX02  same
  ASH-ESX01  same spec, Ashburn cage (colo), runs nothing but DR copies + vault
  ESXi 8.0 U3 on all three. HA on in Richmond, restarts on the other host. DRS partially automated.
  41 VMs in Richmond. Host CPU average 22%, highest hour 37%. Nothing is short of CPU ready-time wise
  (SQLPROD01 %RDY under 0.4 all of Jan).

SQLPROD01.vmx (the bits that matter)
  displayName = "SQLPROD01"
  guestOS = "windows2019srvNext-64"
  virtualHW.version = "19"
  numvcpus = "16"
  cpuid.coresPerSocket = "1"
  memSize = "196608"
  sched.mem.pin = "TRUE"
  sched.cpu.latencySensitivity = "normal"
  scsi0.virtualDev = "lsisas1068"      (C:)
  scsi1.virtualDev = "pvscsi"          (D: L: T:)
  note: went from 4 to 16 vCPU 8/2022 when the handhelds rolled out. Same .vmx is used for the Ashburn copy.

HALDEN HS4200 (RIC)  hybrid, 16Gb FC, bought 11/2019. Support paid through 3/31/2029.
  hs> show capacity
    usable 38.0 TB   used 29.4 TB   free 8.6 TB
  hs> show rcg
    RCG-SQL01    mode=SYNC    partner=ASH-HS4200   state=in-sync
        vol SQL01-OS      200 GB
        vol SQL01-DATA    2.0 TB    (D:)
        vol SQL01-LOG     400 GB    (L:)
        vol SQL01-TEMP    250 GB    (T:)
    RCG-GENERAL  mode=PERIODIC 15 min  partner=ASH-HS4200   state=ok   (everything else)
  hs> help rcg
    A volume belongs to one group. Mode is set for the group: SYNC or PERIODIC (5 to 1440 min).
    Write order is kept across all volumes inside one group, not between groups.
    PERIODIC: worst case lag at the partner is two periods. Mode can be changed online.
  hs> show latency host-write vol=SQL01-LOG window=18:00-21:30 days=7
    total 4.02 ms    local commit 0.92 ms    remote ack 3.10 ms
  hs> show latency host-write vol=SQL01-LOG window=01:00-03:00 days=7
    total 7.1 ms     local commit 3.9 ms     remote ack 3.2 ms

ASHBURN CIRCUIT  10 Gb wave, provider route is the long way round via Fredericksburg and Manassas
  ping ric-hs4200 -> ash-hs4200  count 1000   min/avg/max/mdev = 2.81/2.94/3.60/0.09 ms, 0% loss
  utilization peak 11% (01:00-03:00, index jobs)
  contract through 12/2028, no faster path on offer

OTHER
  - RTE-APP01 (route solver) 8 vCPU, sits at 100% on 4 of them the whole time it solves. Solver license is 4 threads.
  - Rack has 11U free, power ok for two 1U or 2U boxes. 8 spare FC ports on the switches, 16Gb optics in the drawer.
  - Corvane wants the FC ports too, fine either way.
  - SQL VM goes down for about 10 min for any .vmx edit. Sunday 6-10 am is the standing window.
```

## license\_register\_2026.xlsx

[Open the file](inputs/license_register_2026.xlsx) · Excel workbook, 7 KB

**Sheet: Entitlements**

| Product | Metric | Qty | Assigned to | Software Assurance / term | Paid per year | Notes |
|---|---|---|---|---|---|---|
| SQL Server 2019 Standard | Core (8 x 2-core pack) | 16 | SQLPROD01 (VM, 16 vCPU) | SA active to 2026-06-30 | 7888 | Budgeted every year. DR copy covered under SA |
| SQL Server 2019 Developer | n/a | n/a | SQLTEST01, SQLDEV02 | n/a | 0 |   |
| Windows Server 2022 Datacenter | Core | 72 | RIC-ESX01, RIC-ESX02 (36 each) | No SA | 0 | Hosts stay in service for the other VMs |
| Windows Server 2022 Datacenter | Core | 36 | ASH-ESX01 | No SA | 0 |   |
| VMware vSphere subscription | Core | 108 | RIC-ESX01, RIC-ESX02, ASH-ESX01 | Term to 2028-11-30 | 16200 | All 108 in use |
| RouteOps 8.4 | Site + 400 devices | 1 | Chickahominy | Maint. to 2026-12-31 | 61400 | Blue Slate added by amendment 3 |
| Halden HS4200 support | Array | 2 | RIC, ASH | Paid to 2029-03-31 | 0 | Prepaid 11/2023 |

**Sheet: Price list Feb 2026**

| Item | Unit | Price (USD) | Source |
|---|---|---|---|
| Windows Server 2025 Datacenter, 16-core | License | 6771 | CSP price sheet 2/3/26, perpetual |
| Windows Server 2025 Standard, 16-core | License | 1176 | CSP price sheet 2/3/26, perpetual |
| SQL Server 2022 Standard, 2-core pack | License | 3945 | Same |
| SQL Server Standard SA, 2-core pack | Year | 986 | Renewal quote, SA desk |
| SQL Server 2022 Enterprise, 2-core pack | License | 15123 | Same |
| Windows Server CAL | n/a | 0 | Already covered, 400 user CALs |

## nightrelease\_job\_history.csv

[Open the file](inputs/nightrelease_job_history.csv) · CSV table, 46 KB

| order\_date | job\_run\_id | step | start\_time | end\_time | status | order\_lines | stops | note |
|---|---|---|---|---|---|---|---|---|
| 2025-10-01 | 41808 | 10 Import/close orders | 2025-10-01 18:15:03 | 2025-10-01 18:21:19 | Succeeded | 42061 | 2116 |   |
| 2025-10-01 | 41808 | 20 Allocate | 2025-10-01 18:21:20 | 2025-10-01 19:18:16 | Succeeded | 42061 | 2116 |   |
| 2025-10-01 | 41808 | 30 Price &amp; excise | 2025-10-01 19:18:17 | 2025-10-01 19:57:42 | Succeeded | 42061 | 2116 |   |
| 2025-10-01 | 41808 | 40 Route solve | 2025-10-01 19:57:43 | 2025-10-01 20:23:45 | Succeeded | 42061 | 2116 |   |
| 2025-10-01 | 41808 | 50 Pick release | 2025-10-01 20:23:46 | 2025-10-01 20:44:04 | Succeeded | 42061 | 2116 |   |
| 2025-10-02 | 41809 | 10 Import/close orders | 2025-10-02 18:15:02 | 2025-10-02 18:21:19 | Succeeded | 41473 | 2134 |   |
| 2025-10-02 | 41809 | 20 Allocate | 2025-10-02 18:21:20 | 2025-10-02 19:17:49 | Succeeded | 41473 | 2134 |   |
| 2025-10-02 | 41809 | 30 Price &amp; excise | 2025-10-02 19:17:50 | 2025-10-02 19:57:09 | Succeeded | 41473 | 2134 |   |
| 2025-10-02 | 41809 | 40 Route solve | 2025-10-02 19:57:10 | 2025-10-02 20:23:06 | Succeeded | 41473 | 2134 |   |
| 2025-10-02 | 41809 | 50 Pick release | 2025-10-02 20:23:07 | 2025-10-02 20:42:36 | Succeeded | 41473 | 2134 |   |
| 2025-10-03 | 41810 | 10 Import/close orders | 2025-10-03 18:15:02 | 2025-10-03 18:19:34 | Succeeded | 30384 | 1527 |   |
| 2025-10-03 | 41810 | 20 Allocate | 2025-10-03 18:19:35 | 2025-10-03 19:01:29 | Succeeded | 30384 | 1527 |   |
| 2025-10-03 | 41810 | 30 Price &amp; excise | 2025-10-03 19:01:30 | 2025-10-03 19:30:27 | Succeeded | 30384 | 1527 |   |
| 2025-10-03 | 41810 | 40 Route solve | 2025-10-03 19:30:28 | 2025-10-03 19:56:29 | Succeeded | 30384 | 1527 |   |
| 2025-10-03 | 41810 | 50 Pick release | 2025-10-03 19:56:30 | 2025-10-03 20:11:06 | Succeeded | 30384 | 1527 |   |
| 2025-10-06 | 41811 | 10 Import/close orders | 2025-10-06 18:15:04 | 2025-10-06 18:21:12 | Succeeded | 40567 | 2102 |   |
| 2025-10-06 | 41811 | 20 Allocate | 2025-10-06 18:21:13 | 2025-10-06 19:17:14 | Succeeded | 40567 | 2102 |   |
| 2025-10-06 | 41811 | 30 Price &amp; excise | 2025-10-06 19:17:15 | 2025-10-06 19:55:15 | Succeeded | 40567 | 2102 |   |
| 2025-10-06 | 41811 | 40 Route solve | 2025-10-06 19:55:16 | 2025-10-06 20:21:30 | Succeeded | 40567 | 2102 |   |
| 2025-10-06 | 41811 | 50 Pick release | 2025-10-06 20:21:31 | 2025-10-06 20:40:53 | Succeeded | 40567 | 2102 |   |
| 2025-10-07 | 41812 | 10 Import/close orders | 2025-10-07 18:15:05 | 2025-10-07 18:20:59 | Succeeded | 39471 | 1968 |   |
| 2025-10-07 | 41812 | 20 Allocate | 2025-10-07 18:21:00 | 2025-10-07 19:15:45 | Succeeded | 39471 | 1968 |   |
| 2025-10-07 | 41812 | 30 Price &amp; excise | 2025-10-07 19:15:46 | 2025-10-07 19:52:05 | Succeeded | 39471 | 1968 |   |
| 2025-10-07 | 41812 | 40 Route solve | 2025-10-07 19:52:06 | 2025-10-07 20:18:08 | Succeeded | 39471 | 1968 |   |
| 2025-10-07 | 41812 | 50 Pick release | 2025-10-07 20:18:09 | 2025-10-07 20:36:44 | Succeeded | 39471 | 1968 |   |
| 2025-10-08 | 41813 | 10 Import/close orders | 2025-10-08 18:15:01 | 2025-10-08 18:21:11 | Succeeded | 41519 | 2066 |   |
| 2025-10-08 | 41813 | 20 Allocate | 2025-10-08 18:21:12 | 2025-10-08 19:18:05 | Succeeded | 41519 | 2066 |   |
| 2025-10-08 | 41813 | 30 Price &amp; excise | 2025-10-08 19:18:06 | 2025-10-08 19:57:12 | Succeeded | 41519 | 2066 |   |
| 2025-10-08 | 41813 | 40 Route solve | 2025-10-08 19:57:13 | 2025-10-08 20:23:11 | Succeeded | 41519 | 2066 |   |
| 2025-10-08 | 41813 | 50 Pick release | 2025-10-08 20:23:12 | 2025-10-08 20:43:21 | Succeeded | 41519 | 2066 |   |
| 2025-10-09 | 41814 | 10 Import/close orders | 2025-10-09 18:15:04 | 2025-10-09 18:21:15 | Succeeded | 40793 | 1993 |   |
| 2025-10-09 | 41814 | 20 Allocate | 2025-10-09 18:21:16 | 2025-10-09 19:18:18 | Succeeded | 40793 | 1993 |   |
| 2025-10-09 | 41814 | 30 Price &amp; excise | 2025-10-09 19:18:19 | 2025-10-09 19:56:16 | Succeeded | 40793 | 1993 |   |
| 2025-10-09 | 41814 | 40 Route solve | 2025-10-09 19:56:17 | 2025-10-09 20:22:36 | Succeeded | 40793 | 1993 |   |
| 2025-10-09 | 41814 | 50 Pick release | 2025-10-09 20:22:37 | 2025-10-09 20:42:05 | Succeeded | 40793 | 1993 |   |
| 2025-10-10 | 41815 | 10 Import/close orders | 2025-10-10 18:15:04 | 2025-10-10 18:19:41 | Succeeded | 31002 | 1523 |   |
| 2025-10-10 | 41815 | 20 Allocate | 2025-10-10 18:19:42 | 2025-10-10 19:02:03 | Succeeded | 31002 | 1523 |   |
| 2025-10-10 | 41815 | 30 Price &amp; excise | 2025-10-10 19:02:04 | 2025-10-10 19:31:03 | Succeeded | 31002 | 1523 |   |
| 2025-10-10 | 41815 | 40 Route solve | 2025-10-10 19:31:04 | 2025-10-10 19:57:05 | Succeeded | 31002 | 1523 |   |
| 2025-10-10 | 41815 | 50 Pick release | 2025-10-10 19:57:06 | 2025-10-10 20:12:10 | Succeeded | 31002 | 1523 |   |
| 2025-10-13 | 41816 | 10 Import/close orders | 2025-10-13 18:15:05 | 2025-10-13 18:21:28 | Succeeded | 41881 | 2137 |   |
| 2025-10-13 | 41816 | 20 Allocate | 2025-10-13 18:21:29 | 2025-10-13 19:18:29 | Succeeded | 41881 | 2137 |   |
| 2025-10-13 | 41816 | 30 Price &amp; excise | 2025-10-13 19:18:30 | 2025-10-13 19:57:10 | Succeeded | 41881 | 2137 |   |
| 2025-10-13 | 41816 | 40 Route solve | 2025-10-13 19:57:11 | 2025-10-13 20:23:19 | Succeeded | 41881 | 2137 |   |
| 2025-10-13 | 41816 | 50 Pick release | 2025-10-13 20:23:20 | 2025-10-13 20:43:10 | Succeeded | 41881 | 2137 |   |
| 2025-10-14 | 41817 | 10 Import/close orders | 2025-10-14 18:15:01 | 2025-10-14 18:20:52 | Succeeded | 39261 | 2053 |   |
| 2025-10-14 | 41817 | 20 Allocate | 2025-10-14 18:20:53 | 2025-10-14 19:15:25 | Succeeded | 39261 | 2053 |   |
| 2025-10-14 | 41817 | 30 Price &amp; excise | 2025-10-14 19:15:26 | 2025-10-14 19:52:15 | Succeeded | 39261 | 2053 |   |
| 2025-10-14 | 41817 | 40 Route solve | 2025-10-14 19:52:16 | 2025-10-14 20:18:11 | Succeeded | 39261 | 2053 |   |
| 2025-10-14 | 41817 | 50 Pick release | 2025-10-14 20:18:12 | 2025-10-14 20:37:17 | Succeeded | 39261 | 2053 |   |
| 2025-10-15 | 41818 | 10 Import/close orders | 2025-10-15 18:15:04 | 2025-10-15 18:21:55 | Succeeded | 45082 | 2289 |   |
| 2025-10-15 | 41818 | 20 Allocate | 2025-10-15 18:21:56 | 2025-10-15 19:23:31 | Succeeded | 45082 | 2289 |   |
| 2025-10-15 | 41818 | 30 Price &amp; excise | 2025-10-15 19:23:32 | 2025-10-15 20:05:27 | Succeeded | 45082 | 2289 |   |
| 2025-10-15 | 41818 | 40 Route solve | 2025-10-15 20:05:28 | 2025-10-15 20:31:24 | Succeeded | 45082 | 2289 |   |
| 2025-10-15 | 41818 | 50 Pick release | 2025-10-15 20:31:25 | 2025-10-15 20:52:59 | Succeeded | 45082 | 2289 |   |
| 2025-10-16 | 41819 | 10 Import/close orders | 2025-10-16 18:15:03 | 2025-10-16 18:21:18 | Succeeded | 41619 | 1994 |   |
| 2025-10-16 | 41819 | 20 Allocate | 2025-10-16 18:21:19 | 2025-10-16 19:18:36 | Succeeded | 41619 | 1994 |   |
| 2025-10-16 | 41819 | 30 Price &amp; excise | 2025-10-16 19:18:37 | 2025-10-16 19:57:47 | Succeeded | 41619 | 1994 |   |
| 2025-10-16 | 41819 | 40 Route solve | 2025-10-16 19:57:48 | 2025-10-16 20:23:38 | Succeeded | 41619 | 1994 |   |

… (432 more rows in the original file)

## order\_lines\_2025.xlsx

[Open the file](inputs/order_lines_2025.xlsx) · Excel workbook, 23 KB

**Sheet: Chickahominy 2025**

| RouteOps nightly order totals by order date, calendar 2025. Order days Mon-Fri, delivered next delivery day. |   |   |   |   |   |
|---|---|---|---|---|---|
| order\_date | dow | orders | lines | cases | stops |
| 2025-01-02 | Thu | 1938 | 34544 | 42717 | 1647 |
| 2025-01-03 | Fri | 1673 | 28977 | 35808 | 1433 |
| 2025-01-06 | Mon | 2184 | 36945 | 45150 | 1872 |
| 2025-01-07 | Tue | 2074 | 34718 | 41082 | 1767 |
| 2025-01-08 | Wed | 2089 | 35562 | 40206 | 1818 |
| 2025-01-09 | Thu | 2165 | 36886 | 43631 | 1883 |
| 2025-01-10 | Fri | 1574 | 28017 | 33224 | 1357 |
| 2025-01-13 | Mon | 2007 | 35100 | 41708 | 1740 |
| 2025-01-14 | Tue | 2039 | 33932 | 39829 | 1767 |
| 2025-01-15 | Wed | 2162 | 36585 | 47434 | 1820 |
| 2025-01-16 | Thu | 2189 | 37250 | 45970 | 1914 |
| 2025-01-17 | Fri | 1620 | 28350 | 33885 | 1364 |
| 2025-01-20 | Mon | 2103 | 36492 | 42831 | 1831 |
| 2025-01-21 | Tue | 2000 | 34529 | 41342 | 1729 |
| 2025-01-22 | Wed | 2224 | 38519 | 46638 | 1932 |
| 2025-01-23 | Thu | 2046 | 36074 | 43008 | 1772 |
| 2025-01-24 | Fri | 1569 | 27700 | 35016 | 1337 |
| 2025-01-27 | Mon | 2199 | 35664 | 43437 | 1915 |
| 2025-01-28 | Tue | 1982 | 35673 | 41613 | 1703 |
| 2025-01-29 | Wed | 2013 | 35578 | 40629 | 1740 |
| 2025-01-30 | Thu | 2008 | 35046 | 42486 | 1745 |
| 2025-01-31 | Fri | 1547 | 26356 | 34028 | 1325 |
| 2025-02-03 | Mon | 2108 | 34089 | 42283 | 1790 |
| 2025-02-04 | Tue | 2180 | 36570 | 43395 | 1883 |
| 2025-02-05 | Wed | 2051 | 35187 | 39247 | 1772 |
| 2025-02-06 | Thu | 1984 | 37045 | 45247 | 1720 |
| 2025-02-07 | Fri | 1576 | 27401 | 34762 | 1358 |
| 2025-02-10 | Mon | 2075 | 36208 | 43694 | 1797 |
| 2025-02-11 | Tue | 2040 | 33579 | 40690 | 1759 |
| 2025-02-12 | Wed | 2129 | 39238 | 45870 | 1800 |
| 2025-02-13 | Thu | 2152 | 37209 | 43487 | 1854 |
| 2025-02-14 | Fri | 1564 | 27298 | 33905 | 1350 |
| 2025-02-17 | Mon | 2313 | 39694 | 49082 | 2035 |
| 2025-02-18 | Tue | 1941 | 33460 | 40361 | 1686 |
| 2025-02-19 | Wed | 2068 | 37067 | 41924 | 1732 |
| 2025-02-20 | Thu | 2239 | 40114 | 46911 | 1930 |
| 2025-02-21 | Fri | 1647 | 28717 | 35286 | 1412 |
| 2025-02-24 | Mon | 2247 | 38038 | 47742 | 1960 |
| 2025-02-25 | Tue | 2267 | 37195 | 43139 | 1960 |
| 2025-02-26 | Wed | 2146 | 35871 | 42376 | 1824 |
| 2025-02-27 | Thu | 2003 | 35369 | 44105 | 1734 |
| 2025-02-28 | Fri | 1711 | 29430 | 37461 | 1451 |
| 2025-03-03 | Mon | 2068 | 37878 | 43681 | 1788 |
| 2025-03-04 | Tue | 2219 | 37731 | 45095 | 1857 |
| 2025-03-05 | Wed | 2408 | 41829 | 48820 | 2017 |
| 2025-03-06 | Thu | 2362 | 38764 | 46731 | 2020 |
| 2025-03-07 | Fri | 1684 | 30105 | 35717 | 1455 |
| 2025-03-10 | Mon | 2391 | 37406 | 44784 | 2084 |
| 2025-03-11 | Tue | 2239 | 40710 | 51164 | 1910 |
| 2025-03-12 | Wed | 2243 | 38455 | 49335 | 1945 |
| 2025-03-13 | Thu | 2137 | 37920 | 46101 | 1848 |
| 2025-03-14 | Fri | 1641 | 29892 | 35425 | 1385 |
| 2025-03-17 | Mon | 2456 | 41679 | 51611 | 2131 |
| 2025-03-18 | Tue | 2093 | 37185 | 44210 | 1827 |
| 2025-03-19 | Wed | 2228 | 38987 | 45397 | 1941 |
| 2025-03-20 | Thu | 2471 | 42752 | 50407 | 2135 |
| 2025-03-21 | Fri | 1733 | 29186 | 35313 | 1516 |
| 2025-03-24 | Mon | 2381 | 42635 | 52387 | 2025 |

… (197 more rows in the original file)

**Sheet: Blue Slate 2025**

| Blue Slate Wine &amp; Craft - export from their system, by order date, sent by their bookkeeper 1/22. One invoice line = one order line. |   |   |   |   |
|---|---|---|---|---|
| Order Dt | Invoices | Inv Lines | Cases | Accts Served |
| 2025-01-02 | 294 | 7853 | 4886 | 263 |
| 2025-01-03 | 199 | 5484 | 3129 | 175 |
| 2025-01-06 | 297 | 7703 | 4680 | 270 |
| 2025-01-07 | 287 | 7442 | 4081 | 262 |
| 2025-01-08 | 276 | 7505 | 4383 | 249 |
| 2025-01-09 | 280 | 7634 | 4319 | 251 |
| 2025-01-10 | 205 | 5531 | 3274 | 186 |
| 2025-01-13 | 274 | 7357 | 4130 | 248 |
| 2025-01-14 | 261 | 7139 | 4327 | 235 |
| 2025-01-15 | 284 | 7417 | 4182 | 253 |
| 2025-01-16 | 280 | 7510 | 4402 | 247 |
| 2025-01-17 | 229 | 6202 | 3468 | 205 |
| 2025-01-20 | 253 | 6608 | 3839 | 230 |
| 2025-01-21 | 302 | 7952 | 4586 | 270 |
| 2025-01-22 | 275 | 7643 | 4322 | 244 |
| 2025-01-23 | 318 | 8031 | 4665 | 287 |
| 2025-01-24 | 190 | 5052 | 2817 | 169 |
| 2025-01-27 | 295 | 7721 | 4475 | 267 |
| 2025-01-28 | 299 | 7596 | 4489 | 270 |
| 2025-01-29 | 287 | 7787 | 4394 | 261 |
| 2025-01-30 | 307 | 8135 | 4807 | 282 |
| 2025-01-31 | 218 | 5582 | 3208 | 196 |
| 2025-02-03 | 340 | 8851 | 5510 | 304 |
| 2025-02-04 | 293 | 7885 | 4577 | 268 |
| 2025-02-05 | 336 | 8836 | 5323 | 308 |
| 2025-02-06 | 318 | 8342 | 4887 | 285 |
| 2025-02-07 | 217 | 5928 | 3635 | 195 |
| 2025-02-10 | 344 | 8754 | 5041 | 310 |
| 2025-02-11 | 329 | 8939 | 5281 | 294 |
| 2025-02-12 | 304 | 8163 | 4801 | 274 |
| 2025-02-13 | 337 | 8750 | 4901 | 306 |
| 2025-02-14 | 228 | 6086 | 3684 | 205 |
| 2025-02-17 | 299 | 8143 | 4942 | 269 |
| 2025-02-18 | 300 | 7729 | 4577 | 264 |
| 2025-02-19 | 353 | 9131 | 5074 | 317 |
| 2025-02-20 | 323 | 8338 | 4949 | 286 |
| 2025-02-21 | 232 | 6383 | 3815 | 212 |
| 2025-02-24 | 309 | 7910 | 4659 | 280 |
| 2025-02-25 | 317 | 8150 | 4668 | 288 |
| 2025-02-26 | 301 | 7747 | 4449 | 270 |
| 2025-02-27 | 290 | 7786 | 4284 | 260 |
| 2025-02-28 | 295 | 7689 | 4691 | 267 |
| 2025-03-03 | 370 | 9184 | 5114 | 329 |
| 2025-03-04 | 328 | 9094 | 5432 | 296 |
| 2025-03-05 | 353 | 9055 | 5213 | 313 |
| 2025-03-06 | 314 | 8559 | 4843 | 282 |
| 2025-03-07 | 266 | 7257 | 4359 | 237 |
| 2025-03-10 | 338 | 9028 | 5353 | 308 |
| 2025-03-11 | 303 | 8071 | 4914 | 272 |
| 2025-03-12 | 370 | 9509 | 5624 | 333 |
| 2025-03-13 | 339 | 8953 | 5308 | 307 |
| 2025-03-14 | 224 | 6089 | 3543 | 205 |
| 2025-03-17 | 354 | 9194 | 5434 | 323 |
| 2025-03-18 | 341 | 8869 | 5298 | 309 |
| 2025-03-19 | 343 | 8931 | 5329 | 310 |
| 2025-03-20 | 350 | 9239 | 5479 | 316 |
| 2025-03-21 | 277 | 7102 | 4089 | 250 |
| 2025-03-24 | 350 | 8977 | 5238 | 310 |

… (197 more rows in the original file)

## perfmon\_SQLPROD01\_20260204-0206.csv

[Open the file](inputs/perfmon_SQLPROD01_20260204-0206.csv) · CSV table, 442 KB

| (PDH-CSV 4.0) (Eastern Standard Time)(300) | \\\\SQLPROD01\\Processor(\_Total)\\% Processor Time | \\\\SQLPROD01\\System\\Processor Queue Length | \\\\SQLPROD01\\LogicalDisk(D:)\\Avg. Disk sec/Read | \\\\SQLPROD01\\LogicalDisk(D:)\\Avg. Disk sec/Write | \\\\SQLPROD01\\LogicalDisk(L:)\\Avg. Disk sec/Write | \\\\SQLPROD01\\SQLServer:Databases(\_Total)\\Log Flushes/sec | \\\\SQLPROD01\\SQLServer:SQL Statistics\\Batch Requests/sec | \\\\SQLPROD01\\SQLServer:Buffer Manager\\Page life expectancy | \\\\SQLPROD01\\SQLServer:Buffer Manager\\Page reads/sec | \\\\SQLPROD01\\SQLServer:Memory Manager\\Database Cache Memory (KB) | \\\\SQLPROD01\\SQLServer:Memory Manager\\Total Server Memory (KB) | \\\\SQLPROD01\\Memory\\Available MBytes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 02/04/2026 00:00:00.000 | 4.48 | 0 | 0.02523 | 0.01078 | 0.00687 | 7.1 | 34.9 | 5260 | 38969.8 | 133816609 | 149725599 | 21901 |
| 02/04/2026 00:01:00.000 | 5.59 | 0 | 0.02300 | 0.01073 | 0.00599 | 7.8 | 38.2 | 5320 | 38405.3 | 133733910 | 149821321 | 21929 |
| 02/04/2026 00:02:00.000 | 4.44 | 0 | 0.02693 | 0.01117 | 0.00599 | 7.2 | 39.1 | 5380 | 39482.1 | 133756265 | 149708202 | 21684 |
| 02/04/2026 00:03:00.000 | 4.46 | 0 | 0.01714 | 0.01105 | 0.00697 | 8.8 | 34.2 | 5440 | 38557.9 | 133680826 | 149608671 | 21832 |
| 02/04/2026 00:04:00.000 | 5.36 | 0 | 0.02240 | 0.01106 | 0.00724 | 7.3 | 31.9 | 5500 | 39311.6 | 133642872 | 149769852 | 21979 |
| 02/04/2026 00:05:00.000 | 5.33 | 0 | 0.02485 | 0.00972 | 0.00687 | 9.1 | 35.5 | 5560 | 42485.2 | 133809032 | 149690669 | 21846 |
| 02/04/2026 00:06:00.000 | 4.86 | 0 | 0.02339 | 0.01194 | 0.00651 | 8.3 | 32.9 | 5620 | 37367.7 | 133793861 | 149960821 | 21865 |
| 02/04/2026 00:07:00.000 | 5.57 | 0 | 0.02271 | 0.01102 | 0.00632 | 8.3 | 35.9 | 5680 | 42778.8 | 133740635 | 149776474 | 21816 |
| 02/04/2026 00:08:00.000 | 5.03 | 0 | 0.02094 | 0.01121 | 0.00621 | 7.1 | 38.1 | 5740 | 33185.4 | 133890081 | 149767931 | 21865 |
| 02/04/2026 00:09:00.000 | 5.76 | 0 | 0.02250 | 0.01183 | 0.00652 | 8.3 | 34.7 | 5800 | 41540.3 | 133727290 | 149586599 | 21880 |
| 02/04/2026 00:10:00.000 | 6.20 | 0 | 0.02125 | 0.01107 | 0.00602 | 8.3 | 34.2 | 5860 | 42581.6 | 133868619 | 149789719 | 21809 |
| 02/04/2026 00:11:00.000 | 4.97 | 0 | 0.02014 | 0.01124 | 0.00606 | 8.5 | 32.0 | 5920 | 33547.3 | 133816624 | 149911478 | 21789 |
| 02/04/2026 00:12:00.000 | 5.25 | 0 | 0.01962 | 0.01102 | 0.00643 | 8.4 | 31.5 | 5980 | 38631.3 | 133808388 | 149815150 | 21913 |
| 02/04/2026 00:13:00.000 | 5.48 | 0 | 0.02191 | 0.01219 | 0.00588 | 8.5 | 30.5 | 6040 | 33433.5 | 133776678 | 149709759 | 21871 |
| 02/04/2026 00:14:00.000 | 4.86 | 0 | 0.02108 | 0.01014 | 0.00646 | 9.1 | 36.1 | 6100 | 38608.0 | 133579126 | 149640087 | 21798 |
| 02/04/2026 00:15:00.000 | 5.18 | 0 | 0.02090 | 0.01240 | 0.00571 | 7.3 | 36.8 | 6160 | 37931.0 | 133676206 | 149619400 | 21822 |
| 02/04/2026 00:16:00.000 | 5.68 | 0 | 0.02049 | 0.01121 | 0.00638 | 8.1 | 35.7 | 6220 | 41217.0 | 133624977 | 149920535 | 21779 |
| 02/04/2026 00:17:00.000 | 5.41 | 0 | 0.02164 | 0.01048 | 0.00648 | 8.6 | 39.8 | 6280 | 42227.9 | 133822561 | 149885391 | 21778 |
| 02/04/2026 00:18:00.000 | 5.40 | 0 | 0.02030 | 0.01024 | 0.00638 | 7.6 | 36.7 | 6340 | 39279.6 | 133670486 | 149960526 | 21910 |
| 02/04/2026 00:19:00.000 | 5.71 | 0 | 0.01919 | 0.01083 | 0.00664 | 8.6 | 33.8 | 6400 | 34993.8 | 133706224 | 149730586 | 21897 |
| 02/04/2026 00:20:00.000 | 5.51 | 0 | 0.01964 | 0.00982 | 0.00561 | 7.8 | 33.0 | 6460 | 36872.1 | 133709308 | 149702759 | 21786 |
| 02/04/2026 00:21:00.000 | 4.92 | 0 | 0.02353 | 0.01061 | 0.00611 | 8.3 | 31.7 | 6520 | 35689.3 | 133653528 | 149840082 | 21946 |
| 02/04/2026 00:22:00.000 | 4.90 | 0 | 0.01898 | 0.01233 | 0.00725 | 8.1 | 33.7 | 6580 | 36862.9 | 133537024 | 149871050 | 21737 |
| 02/04/2026 00:23:00.000 | 5.70 | 0 | 0.01778 | 0.01338 | 0.00693 | 7.1 | 35.9 | 6640 | 37626.0 | 133620602 | 149849944 | 21978 |
| 02/04/2026 00:24:00.000 | 4.93 | 0 | 0.01948 | 0.01102 | 0.00603 | 8.1 | 34.9 | 6700 | 38875.6 | 133743726 | 149635310 | 21876 |
| 02/04/2026 00:25:00.000 | 4.86 | 0 | 0.01990 | 0.01154 | 0.00650 | 7.1 | 34.7 | 6760 | 40141.2 | 133703312 | 149656361 | 21855 |
| 02/04/2026 00:26:00.000 | 4.67 | 0 | 0.02131 | 0.01163 | 0.00561 | 9.3 | 28.5 | 6820 | 37500.5 | 133700401 | 149835156 | 21772 |
| 02/04/2026 00:27:00.000 | 5.45 | 0 | 0.02327 | 0.01126 | 0.00642 | 7.8 | 37.7 | 6880 | 40640.0 | 133655281 | 149720247 | 21853 |
| 02/04/2026 00:28:00.000 | 4.61 | 0 | 0.02263 | 0.00993 | 0.00658 | 7.6 | 35.6 | 6940 | 41944.5 | 133736422 | 149705989 | 21837 |
| 02/04/2026 00:29:00.000 | 4.67 | 0 | 0.02369 | 0.01012 | 0.00591 | 7.7 | 35.8 | 7000 | 38085.5 | 133705762 | 149838282 | 21740 |
| 02/04/2026 00:30:00.000 | 4.88 | 0 | 0.02341 | 0.01129 | 0.00683 | 8.7 | 35.1 | 7060 | 36198.9 | 133714811 | 149810296 | 21819 |
| 02/04/2026 00:31:00.000 | 5.13 | 0 | 0.02060 | 0.01084 | 0.00549 | 8.1 | 36.9 | 7120 | 42531.6 | 133807843 | 149832278 | 21785 |
| 02/04/2026 00:32:00.000 | 4.99 | 0 | 0.02048 | 0.01092 | 0.00704 | 7.6 | 37.5 | 7180 | 40181.2 | 133585064 | 149815276 | 21990 |
| 02/04/2026 00:33:00.000 | 5.51 | 0 | 0.01954 | 0.01190 | 0.00610 | 8.0 | 36.7 | 7240 | 37805.3 | 133809265 | 149767736 | 21779 |
| 02/04/2026 00:34:00.000 | 5.04 | 0 | 0.01624 | 0.01037 | 0.00719 | 8.1 | 38.3 | 7300 | 35318.3 | 133634856 | 149940921 | 21907 |
| 02/04/2026 00:35:00.000 | 4.19 | 0 | 0.01933 | 0.01211 | 0.00521 | 8.0 | 33.5 | 7360 | 33725.3 | 133808341 | 150006530 | 21724 |
| 02/04/2026 00:36:00.000 | 4.82 | 0 | 0.02303 | 0.00822 | 0.00585 | 6.9 | 29.6 | 7420 | 35769.9 | 133689959 | 149736590 | 21775 |
| 02/04/2026 00:37:00.000 | 5.20 | 0 | 0.02228 | 0.01206 | 0.00618 | 8.2 | 38.3 | 7480 | 38824.4 | 133621007 | 149582741 | 21834 |
| 02/04/2026 00:38:00.000 | 4.73 | 0 | 0.02253 | 0.01133 | 0.00672 | 8.3 | 38.4 | 7540 | 32026.4 | 133860638 | 149580749 | 21925 |
| 02/04/2026 00:39:00.000 | 4.72 | 0 | 0.02353 | 0.00982 | 0.00672 | 8.2 | 32.1 | 7600 | 35784.8 | 133681737 | 149737462 | 21864 |
| 02/04/2026 00:40:00.000 | 1.40 | 0 | 0.00586 | 0.00388 | 0.00416 | 5.8 | 33.0 | 7660 | 22.5 | 133734903 | 149699058 | 21851 |
| 02/04/2026 00:41:00.000 | 1.40 | 0 | 0.00634 | 0.00395 | 0.00399 | 5.9 | 31.7 | 7720 | 27.4 | 133715811 | 150124965 | 22020 |
| 02/04/2026 00:42:00.000 | 1.40 | 0 | 0.00538 | 0.00419 | 0.00392 | 5.8 | 32.2 | 7780 | 24.6 | 133824720 | 149774322 | 21779 |
| 02/04/2026 00:43:00.000 | 1.40 | 0 | 0.00608 | 0.00433 | 0.00407 | 4.8 | 35.1 | 7840 | 25.7 | 133709804 | 150011386 | 21722 |
| 02/04/2026 00:44:00.000 | 1.40 | 0 | 0.00558 | 0.00399 | 0.00403 | 6.5 | 37.5 | 7900 | 22.7 | 133563044 | 149874159 | 21849 |
| 02/04/2026 00:45:00.000 | 1.40 | 0 | 0.00634 | 0.00399 | 0.00393 | 5.8 | 34.6 | 7960 | 24.7 | 133677010 | 149692975 | 21878 |
| 02/04/2026 00:46:00.000 | 1.40 | 0 | 0.00491 | 0.00383 | 0.00404 | 5.3 | 33.2 | 8020 | 23.8 | 133650527 | 149938454 | 21857 |
| 02/04/2026 00:47:00.000 | 1.40 | 0 | 0.00542 | 0.00423 | 0.00413 | 6.4 | 33.5 | 8080 | 24.7 | 133698059 | 149642668 | 21996 |
| 02/04/2026 00:48:00.000 | 1.40 | 0 | 0.00569 | 0.00408 | 0.00401 | 5.7 | 44.4 | 8140 | 23.4 | 133592437 | 149856970 | 21809 |
| 02/04/2026 00:49:00.000 | 1.40 | 0 | 0.00569 | 0.00402 | 0.00391 | 6.0 | 38.8 | 8200 | 23.2 | 133639068 | 149717848 | 21924 |
| 02/04/2026 00:50:00.000 | 1.40 | 0 | 0.00501 | 0.00385 | 0.00394 | 5.5 | 37.9 | 8260 | 29.6 | 133651276 | 149814321 | 21945 |
| 02/04/2026 00:51:00.000 | 1.40 | 0 | 0.00509 | 0.00375 | 0.00406 | 6.5 | 32.7 | 8320 | 24.1 | 133823339 | 149687357 | 21949 |
| 02/04/2026 00:52:00.000 | 1.40 | 0 | 0.00595 | 0.00400 | 0.00408 | 6.2 | 33.2 | 8380 | 21.5 | 133745919 | 149917930 | 21758 |
| 02/04/2026 00:53:00.000 | 1.40 | 0 | 0.00560 | 0.00391 | 0.00393 | 6.0 | 32.1 | 8440 | 24.3 | 133695751 | 149809777 | 21896 |
| 02/04/2026 00:54:00.000 | 1.40 | 0 | 0.00587 | 0.00422 | 0.00411 | 6.5 | 35.7 | 8500 | 22.4 | 133685447 | 149842223 | 21886 |
| 02/04/2026 00:55:00.000 | 1.40 | 0 | 0.00554 | 0.00391 | 0.00408 | 6.1 | 31.8 | 8560 | 24.5 | 133673059 | 149707340 | 21693 |
| 02/04/2026 00:56:00.000 | 1.40 | 0 | 0.00537 | 0.00394 | 0.00410 | 5.4 | 38.8 | 8620 | 26.1 | 133658317 | 149870781 | 21835 |
| 02/04/2026 00:57:00.000 | 1.40 | 0 | 0.00558 | 0.00431 | 0.00396 | 6.1 | 32.5 | 8680 | 24.3 | 133871598 | 150001282 | 21634 |
| 02/04/2026 00:58:00.000 | 1.40 | 0 | 0.00593 | 0.00408 | 0.00395 | 5.2 | 34.5 | 8740 | 27.4 | 133811648 | 149947338 | 21852 |

… (4,261 more rows in the original file)
