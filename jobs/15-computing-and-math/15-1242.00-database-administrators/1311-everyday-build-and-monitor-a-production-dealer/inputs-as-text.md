# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ACFS-DB-07\_build\_standard\_revD.docx

[Open the file](inputs/ACFS-DB-07_build_standard_revD.docx) · Word document, 39 KB

ACFS-DB-07, revision D, 14 September 2026. Owner: Maxine Brown. Applies to every BurnRate dealer database built on or after ACFS-SQL03.

#### 1. Names

- Database: BR\_ followed by the dealer code in capitals. Example: BR_SASCO.

- Logical file name: database name, underscore, file tag, underscore, two digits. The tags are PRIMARY, DATA, INDEX, HIST, DOC and LOG. Example: BR_SASCO_DATA_01.

- Physical file name: the logical name plus .mdf for the primary file, .ndf for the others and .ldf for the log.

- First full backup: database name, \_FULL\_, then yyyymmdd_hhmm, then .bak.

#### 2. Where files go

| Filegroup | Folder       | Files                                                                       |
|-----------|--------------|-----------------------------------------------------------------------------|
| PRIMARY   | D:\SQLData\\ | One. System objects and Query Store only, so it is not sized from the load. |
| FG_DATA   | D:\SQLData\\ | See section 3                                                               |
| FG_INDEX  | D:\SQLData\\ | See section 3                                                               |
| FG_HIST   | H:\SQLData\\ | See section 3                                                               |
| FG_DOC    | H:\SQLData\\ | See section 3                                                               |
| Log       | L:\SQLLog\\  | One, always                                                                 |

#### 3. Sizes

Size each filegroup for 36 months from the trial load, so that no file has to grow in normal running. 1 GB is 1,024 MB throughout.

1.  Take the used pages (8 KB each) of every index from the trial load, under the filegroup the index sits in.

2.  Project the rows of each table to month 36: trial rows plus three years of new rows. Where the table has a keep period, use the smaller of that figure and the rows the keep period holds (new rows a year x months kept / 12).

3.  Scale the used pages of each index by projected rows / trial rows, and add up by filegroup.

4.  Divide the filegroup total by 0.80, which leaves the filegroup 20 percent empty at month 36.

5.  No data file starts larger than 64 GB. Use the fewest equal files that meet this, and round each file up to a whole GB.

| File                       | Initial size                                                                                                          | Growth   | Maximum size           |
|----------------------------|-----------------------------------------------------------------------------------------------------------------------|----------|------------------------|
| PRIMARY                    | 4 GB                                                                                                                  | 1,024 MB | 150 percent of initial |
| FG_DATA, FG_INDEX, FG_HIST | From the steps above                                                                                                  | 1,024 MB | 150 percent of initial |
| FG_DOC                     | From the steps above                                                                                                  | 2,048 MB | 150 percent of initial |
| Log                        | 25 percent of the month-36 used size of FG_DATA and FG_INDEX together, rounded up to a whole GB, and never under 8 GB | 1,024 MB | Four times initial     |

Growth is never a percentage. A filegroup with more than one file grows all its files together. After the build every volume used must still have at least 25 percent free.

#### 4. Options

Write each option in the script even where it matches the default. Do not rely on model. Compatibility level, collation, isolation, statistics and MAXDOP come from the requirements sheet for the BurnRate release. The rest are:

| Option                               | Setting                                                                                                                                       |
|--------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| Recovery model                       | FULL                                                                                                                                          |
| Page verify                          | CHECKSUM                                                                                                                                      |
| Auto close, auto shrink              | OFF                                                                                                                                           |
| Target recovery time                 | 60 seconds                                                                                                                                    |
| Delayed durability                   | DISABLED                                                                                                                                      |
| Trustworthy, cross-database chaining | OFF                                                                                                                                           |
| Default filegroup                    | FG_DATA                                                                                                                                       |
| Database owner                       | sa                                                                                                                                            |
| Query Store                          | ON, read-write; capture AUTO; 2,048 MB; keep 30 days; 60-minute interval; flush every 15 minutes; size-based cleanup AUTO; wait statistics ON |

#### 5. First backup

The create script ends with a full backup to B:\SQLBackup\\ with compression and checksum, and then checks that the backup can be read. Until that backup exists the log backup job has nothing to build on.

#### 6. Monitoring

- A server gets its monitoring before its first dealer goes live. What to watch, how often and the limits are in the current watch list.

- All monitoring objects live in the DBAdmin database, in a schema named mon. Nothing is added to the dealer databases.

- Limits are rows in a table, so one can be changed without touching code. A limit can be overridden for one database.

- Collection covers every user database it finds at run time, DBAdmin included. Adding a dealer must not need an edit.

- Agent jobs are named "ACFS Mon - " plus what they do, are owned by sa, and sit in job category "ACFS Monitoring". Agent alerts are named the same way.

- Rows older than the keep period are deleted at least once a day.

#### 7. Scripts

- Plain T-SQL, run with sqlcmd -E -b. No passwords. Written by hand, not scripted out of Management Studio.

- Header: change number, server, what the script does, the order it runs in, author and date.

- A create script shows its sizing figures in a comment, by filegroup: trial GB, month-36 GB, file size. It stops before changing anything if it is on the wrong server or the database already exists.

- A monitoring script can be run again on the same server without errors, duplicates or loss of collected history.

- A check script changes nothing. It returns one row per item: item, expected, actual, PASS or FAIL.

## ACFS-SQL03\_inventory\_20261113.txt

[Open the file](inputs/ACFS-SQL03_inventory_20261113.txt) · text, 6 KB

```
ACFS-SQL03 inventory
Taken Fri 13 Nov 2026 16:42 Eastern by T. Lee after final patching.
Read straight off the server with sqlcmd, plus Get-Volume for the disks.

== 1. SERVERPROPERTY =====================================================
property                   value
-------------------------  ------------------------------------
ServerName                 ACFS-SQL03
InstanceName               NULL (default instance)
Edition                    Standard Edition (64-bit)
ProductVersion             16.0.4215.2
ProductLevel               RTM, CU21 (same build as ACFS-SQL01)
Collation                  SQL_Latin1_General_CP1_CI_AS
InstanceDefaultDataPath    D:\SQLData\
InstanceDefaultLogPath     L:\SQLLog\
InstanceDefaultBackupPath  B:\SQLBackup\
IsHadrEnabled              0
IsClustered                0

OS Windows Server 2022 Standard, VM, 8 vCPU (1 socket), 64 GB RAM

== 2. sys.dm_server_services ==============================================
servicename                     startup_type  status   instant_file_initialization
------------------------------  ------------  -------  ---------------------------
SQL Server (MSSQLSERVER)        Automatic     Running  Y
SQL Server Agent (MSSQLSERVER)  Automatic     Running  N

== 3. sp_configure (changed from default, all in effect) ==================
name                            run_value
------------------------------  ---------
Agent XPs                       1
backup checksum default         1
backup compression default      1
cost threshold for parallelism  50
Database Mail XPs               1
max degree of parallelism       8
max server memory (MB)          54000
min server memory (MB)          8192
optimize for ad hoc workloads   1
remote admin connections        1
show advanced options           1

== 4. Get-Volume (NTFS) ===================================================
drive  label      size_GB  free_GB  alloc_unit  use
-----  ---------  -------  -------  ----------  -----------------------------------------------------
C:     OS         120      71       4K          Windows, SQL binaries
D:     SQLDATA    200      189      64K         working data and indexes (NVMe)
H:     SQLHIST    400      399      64K         history and documents (SSD)
L:     SQLLOG     60       57       64K         transaction logs (NVMe)
T:     TEMPDB     80       13       64K         tempdb only (NVMe)
B:     SQLBACKUP  800      798      64K         local backups, 3 nights kept, copied off site nightly

Folders already created, service account has full control:
  D:\SQLData\   H:\SQLData\   L:\SQLLog\   T:\TempDB\   B:\SQLBackup\

== 5. sys.databases =======================================================
database_id  name     compat  recovery_model  owner  state
-----------  -------  ------  --------------  -----  ------
1            master   160     SIMPLE          sa     ONLINE
2            tempdb   160     SIMPLE          sa     ONLINE
3            model    160     FULL            sa     ONLINE
4            msdb     160     SIMPLE          sa     ONLINE
5            DBAdmin  160     SIMPLE          sa     ONLINE

No dealer databases on this server yet. DBAdmin is empty: no user schemas,
tables or procedures.

== 6. sys.master_files (user databases and tempdb) ========================
database  logical_name  physical_name              type  size_MB  growth
--------  ------------  -------------------------  ----  -------  -------
DBAdmin   DBAdmin       D:\SQLData\DBAdmin.mdf     ROWS  10240    1024 MB
DBAdmin   DBAdmin_log   L:\SQLLog\DBAdmin_log.ldf  LOG   2048     512 MB
tempdb    tempdev       T:\TempDB\tempdb1.mdf      ROWS  7168     1024 MB
tempdb    temp2         T:\TempDB\tempdb2.ndf      ROWS  7168     1024 MB
tempdb    temp3         T:\TempDB\tempdb3.ndf      ROWS  7168     1024 MB
tempdb    temp4         T:\TempDB\tempdb4.ndf      ROWS  7168     1024 MB
tempdb    temp5         T:\TempDB\tempdb5.ndf      ROWS  7168     1024 MB
tempdb    temp6         T:\TempDB\tempdb6.ndf      ROWS  7168     1024 MB
tempdb    temp7         T:\TempDB\tempdb7.ndf      ROWS  7168     1024 MB
tempdb    temp8         T:\TempDB\tempdb8.ndf      ROWS  7168     1024 MB
tempdb    templog       T:\TempDB\templog.ldf      LOG   10240    1024 MB

== 7. Database Mail and Agent operators ===================================
mail_profile  is_default  last_test
------------  ----------  ---------------------
ACFS Alerts   yes         2026-11-13 15:58 sent

operator     enabled  email_address
-----------  -------  -------------------------------
DBA Weekday  1        dba@ashcreekfuelsys.com
DBA OnCall   1        oncall-page@ashcreekfuelsys.com

Agent mail is switched on and uses ACFS Alerts. oncall-page goes to the phone
of whoever is on call, so it wakes people.

== 8. msdb.dbo.sysjobs ====================================================
job                      enabled  schedule           covers
-----------------------  -------  -----------------  -----------------------------------
ACFS Backup - Full       1        daily 23:00        every online database except tempdb
ACFS Backup - Log        1        every 15 min       every online database not in SIMPLE
ACFS CheckDB             1        Sunday 03:00       every online database except tempdb
ACFS Index and Stats     1        Wed and Sun 02:15  every online user database
syspolicy_purge_history  1        daily 02:00        -

The four ACFS jobs read sys.databases each time they run, so a new database is
picked up without a change. Agent alerts (msdb.dbo.sysalerts): none.
```

## ACFS\_watch\_list\_rev3.xlsx

[Open the file](inputs/ACFS_watch_list_rev3.xlsx) · Excel workbook, 7 KB

**Sheet: Watch list**

| ACFS production SQL Server watch list |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Rev 3, 9 Nov 2026, Maxine Brown. Applies to each production server. Goes with ACFS-DB-07 section 6. |   |   |   |   |   |   |   |
| No. | Watch | Sample every | Record | Warn when | Page when | Keep | Notes |
| M01 | Space inside data files | 1 hour | Database, file, filegroup, size, used and free MB, maximum size | Less than 15% of the file is free | Less than 8% of the file is free | 25 months | Every data file of every user database |
| M02 | Space on volumes | 1 hour | Drive, total and free GB | Less than 20% free | Less than 10% free | 25 months | Every volume that holds a database file. tempdb's T: is filled on purpose: record it, no alert |
| M03 | Transaction log use | 5 minutes | Database, log size, percent used, what is holding the log | More than 60% used | More than 80% used | 90 days | Every user database |
| M04 | Blocking | 1 minute | Blocked session, session at the head of the chain, database, wait type and time, both statements, host and program | Blocked longer than 30 seconds | Blocked longer than 120 seconds | 90 days | Store only when something is blocked |
| M05 | Disk response | 15 minutes | Per file: reads, writes, average ms per read and per write over the 15 minutes | Data file reads average over 20 ms, or log file writes over 5 ms | - | 90 days | For the interval, not since startup. Alert only if the file had at least 500 of that kind of I/O in the interval |
| M06 | Waits | 15 minutes | Top 20 wait types: time, count, signal time over the 15 minutes | - | - | 90 days | For the interval. Leave out the idle background waits |
| M07 | Memory pressure | 5 minutes | Page life expectancy, memory grants pending | Page life under 3,000 s, or any grant pending, three samples running | - | 90 days | No alert in the first hour after a restart |
| M08 | Heaviest queries | Daily 05:30 | Previous calendar day, each database: top 25 by total duration and top 25 by logical reads, with runs, averages, query text and plan id | - | - | 90 days | Every user database that has Query Store on |
| M09 | Backup age | 15 minutes | Database, last full and last log backup | - | Last full over 26 hours old, or last log over 30 minutes old | 90 days | Log age only where the recovery model calls for log backups. A database under an hour old gets a pass |
| M10 | Engine errors | As they happen | SQL Server error log and Agent alert history | - | Any read, write or page corruption error, including a read that worked on retry; log full; filegroup full; any severity 19 to 25 | - | Use Agent alerts. No more than one page per alert in 15 minutes |
| Warn goes by email to operator DBA Weekday. Page goes to operator DBA OnCall. |   |   |   |   |   |   |   |
| The same condition on the same object is not sent again for 60 minutes (M10 has its own rule). |   |   |   |   |   |   |   |
| If one of the monitoring jobs itself fails, DBA Weekday gets the Agent failure mail. |   |   |   |   |   |   |   |

## BR\_LORDSHIP\_trial\_load\_sizes\_20261112.csv

[Open the file](inputs/BR_LORDSHIP_trial_load_sizes_20261112.csv) · CSV table, 5 KB

| schema\_name | table\_name | index\_id | index\_name | index\_type | filegroup\_name | data\_compression | row\_count | in\_row\_used\_pages | lob\_used\_pages | used\_pages | reserved\_pages | used\_mb |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ref | SchemaVersion | 1 | PK\_SchemaVersion | CLUSTERED | FG\_DATA | NONE | 1 | 3 | 0 | 3 | 16 | 0.0 |
| ref | ZipZone | 1 | PK\_ZipZone | CLUSTERED | FG\_DATA | NONE | 412 | 7 | 0 | 7 | 16 | 0.1 |
| ref | TaxRate | 1 | PK\_TaxRate | CLUSTERED | FG\_DATA | NONE | 38 | 2 | 0 | 2 | 40 | 0.0 |
| ref | DegreeDay | 1 | PK\_DegreeDay | CLUSTERED | FG\_DATA | NONE | 9855 | 63 | 0 | 63 | 88 | 0.5 |
| ops | Truck | 1 | PK\_Truck | CLUSTERED | FG\_DATA | NONE | 31 | 2 | 0 | 2 | 40 | 0.0 |
| ops | Driver | 1 | PK\_Driver | CLUSTERED | FG\_DATA | NONE | 87 | 4 | 0 | 4 | 8 | 0.0 |
| cust | Account | 1 | PK\_Account | CLUSTERED | FG\_DATA | NONE | 21480 | 3592 | 0 | 3592 | 3624 | 28.1 |
| cust | Account | 2 | UX\_Account\_AccountNo | NONCLUSTERED | FG\_INDEX | NONE | 21480 | 102 | 0 | 102 | 112 | 0.8 |
| cust | Account | 3 | IX\_Account\_Name | NONCLUSTERED | FG\_INDEX | NONE | 21480 | 271 | 0 | 271 | 280 | 2.1 |
| cust | Account | 4 | IX\_Account\_Zip | NONCLUSTERED | FG\_INDEX | NONE | 21480 | 69 | 0 | 69 | 80 | 0.5 |
| cust | Tank | 1 | PK\_Tank | CLUSTERED | FG\_DATA | NONE | 24310 | 1285 | 0 | 1285 | 1304 | 10.0 |
| cust | Tank | 2 | IX\_Tank\_Account | NONCLUSTERED | FG\_INDEX | NONE | 24310 | 71 | 0 | 71 | 112 | 0.6 |
| cust | Tank | 3 | IX\_Tank\_Monitor | NONCLUSTERED | FG\_INDEX | NONE | 24310 | 109 | 0 | 109 | 120 | 0.9 |
| cust | PricePlan | 1 | PK\_PricePlan | CLUSTERED | FG\_DATA | NONE | 39600 | 994 | 0 | 994 | 1000 | 7.8 |
| cust | PricePlan | 2 | IX\_PricePlan\_Account | NONCLUSTERED | FG\_INDEX | NONE | 39600 | 114 | 0 | 114 | 136 | 0.9 |
| ops | Delivery | 1 | PK\_Delivery | CLUSTERED | FG\_DATA | NONE | 1104600 | 58368 | 0 | 58368 | 58384 | 456.0 |
| ops | Delivery | 2 | UX\_Delivery\_Ticket | NONCLUSTERED | FG\_INDEX | NONE | 1104600 | 4823 | 0 | 4823 | 4832 | 37.7 |
| ops | Delivery | 3 | IX\_Delivery\_Tank\_Date | NONCLUSTERED | FG\_INDEX | NONE | 1104600 | 5088 | 0 | 5088 | 5112 | 39.8 |
| ops | Delivery | 4 | IX\_Delivery\_Account\_Date | NONCLUSTERED | FG\_INDEX | NONE | 1104600 | 6521 | 0 | 6521 | 6528 | 50.9 |
| ops | DeliveryLine | 1 | PK\_DeliveryLine | CLUSTERED | FG\_DATA | NONE | 1690300 | 28271 | 0 | 28271 | 28296 | 220.9 |
| ops | DeliveryLine | 2 | IX\_DeliveryLine\_Delivery | NONCLUSTERED | FG\_INDEX | NONE | 1690300 | 6923 | 0 | 6923 | 6960 | 54.1 |
| ops | DeliveryForecast | 1 | PK\_DeliveryForecast | CLUSTERED | FG\_DATA | NONE | 6184200 | 68174 | 0 | 68174 | 68216 | 532.6 |
| ops | DeliveryForecast | 2 | IX\_DeliveryForecast\_Date | NONCLUSTERED | FG\_INDEX | NONE | 6184200 | 27695 | 0 | 27695 | 27736 | 216.4 |
| ops | RouteStop | 1 | PK\_RouteStop | CLUSTERED | FG\_DATA | NONE | 1322700 | 24577 | 0 | 24577 | 24616 | 192.0 |
| ops | RouteStop | 2 | IX\_RouteStop\_Date\_Truck | NONCLUSTERED | FG\_INDEX | NONE | 1322700 | 5090 | 0 | 5090 | 5128 | 39.8 |
| ops | ServiceCall | 1 | PK\_ServiceCall | CLUSTERED | FG\_DATA | NONE | 268400 | 44898 | 0 | 44898 | 44920 | 350.8 |
| ops | ServiceCall | 2 | UX\_ServiceCall\_CallNo | NONCLUSTERED | FG\_INDEX | NONE | 268400 | 1035 | 0 | 1035 | 1080 | 8.1 |
| ops | ServiceCall | 3 | IX\_ServiceCall\_Account | NONCLUSTERED | FG\_INDEX | NONE | 268400 | 964 | 0 | 964 | 992 | 7.5 |
| ops | ServicePart | 1 | PK\_ServicePart | CLUSTERED | FG\_DATA | NONE | 711900 | 12533 | 0 | 12533 | 12552 | 97.9 |
| ops | ServicePart | 2 | IX\_ServicePart\_Call | NONCLUSTERED | FG\_INDEX | NONE | 711900 | 1824 | 0 | 1824 | 1840 | 14.2 |
| fin | Invoice | 1 | PK\_Invoice | CLUSTERED | FG\_DATA | NONE | 1521800 | 49246 | 0 | 49246 | 49288 | 384.7 |
| fin | Invoice | 2 | UX\_Invoice\_InvoiceNo | NONCLUSTERED | FG\_INDEX | NONE | 1521800 | 6643 | 0 | 6643 | 6680 | 51.9 |
| fin | Invoice | 3 | IX\_Invoice\_Account\_Date | NONCLUSTERED | FG\_INDEX | NONE | 1521800 | 8584 | 0 | 8584 | 8608 | 67.1 |
| fin | InvoiceLine | 1 | PK\_InvoiceLine | CLUSTERED | FG\_DATA | NONE | 4103600 | 77720 | 0 | 77720 | 77744 | 607.2 |
| fin | InvoiceLine | 2 | IX\_InvoiceLine\_Invoice | NONCLUSTERED | FG\_INDEX | NONE | 4103600 | 23144 | 0 | 23144 | 23152 | 180.8 |
| fin | Payment | 1 | PK\_Payment | CLUSTERED | FG\_DATA | NONE | 1893500 | 43174 | 0 | 43174 | 43208 | 337.3 |
| fin | Payment | 2 | IX\_Payment\_Account | NONCLUSTERED | FG\_INDEX | NONE | 1893500 | 8265 | 0 | 8265 | 8280 | 64.6 |
| fin | Payment | 3 | IX\_Payment\_Batch | NONCLUSTERED | FG\_INDEX | NONE | 1893500 | 8264 | 0 | 8264 | 8280 | 64.6 |
| fin | ArLedger | 1 | PK\_ArLedger | CLUSTERED | FG\_DATA | NONE | 6807200 | 105108 | 0 | 105108 | 105136 | 821.2 |
| fin | ArLedger | 2 | IX\_ArLedger\_Account | NONCLUSTERED | FG\_INDEX | NONE | 6807200 | 48774 | 0 | 48774 | 48784 | 381.0 |
| hist | TankReading | 1 | PK\_TankReading | CLUSTERED | FG\_HIST | PAGE | 22914600 | 85199 | 0 | 85199 | 85240 | 665.6 |
| hist | TankReading | 2 | IX\_TankReading\_ReadAt | NONCLUSTERED | FG\_HIST | PAGE | 22914600 | 49909 | 0 | 49909 | 49936 | 389.9 |
| hist | TruckPing | 1 | PK\_TruckPing | CLUSTERED | FG\_HIST | PAGE | 13102900 | 53667 | 0 | 53667 | 53696 | 419.3 |
| hist | AuditLog | 1 | PK\_AuditLog | CLUSTERED | FG\_HIST | PAGE | 8117300 | 156729 | 0 | 156729 | 156768 | 1224.4 |
| hist | AuditLog | 2 | IX\_AuditLog\_Table\_Key | NONCLUSTERED | FG\_HIST | PAGE | 8117300 | 41579 | 0 | 41579 | 41616 | 324.8 |
| hist | KFactorHistory | 1 | PK\_KFactorHistory | CLUSTERED | FG\_HIST | PAGE | 1098200 | 5350 | 0 | 5350 | 5360 | 41.8 |
| hist | KFactorHistory | 2 | IX\_KFactorHistory\_Tank | NONCLUSTERED | FG\_HIST | PAGE | 1098200 | 2393 | 0 | 2393 | 2424 | 18.7 |
| doc | DocumentMeta | 1 | PK\_DocumentMeta | CLUSTERED | FG\_DATA | NONE | 438900 | 12241 | 0 | 12241 | 12248 | 95.6 |
| doc | DocumentMeta | 2 | IX\_DocumentMeta\_Account | NONCLUSTERED | FG\_INDEX | NONE | 438900 | 2591 | 0 | 2591 | 2616 | 20.2 |
| doc | DocumentMeta | 3 | IX\_DocumentMeta\_Ref | NONCLUSTERED | FG\_INDEX | NONE | 438900 | 1800 | 0 | 1800 | 1824 | 14.1 |
| doc | DocumentImage | 1 | PK\_DocumentImage | CLUSTERED | FG\_DOC | NONE | 438900 | 3392 | 9412790 | 9416182 | 9416208 | 73563.9 |

## BurnRate\_8.4.2\_database\_requirements.txt

[Open the file](inputs/BurnRate_8.4.2_database_requirements.txt) · text, 2 KB

```
BurnRate 8.4.2 - what the database has to look like
D. Johnson, 10 Nov 2026

1. Version
   SQL Server 2019 or 2022, Standard is fine.
   8.4 is tested at compatibility level 150. It is NOT tested at 160; two
   dispatch board queries changed plan badly there. 160 comes with 8.6.
   Leave the legacy cardinality estimator off.

2. Collation
   SQL_Latin1_General_CP1_CI_AS.

3. Isolation
   Read committed snapshot ON. The dispatch board reads all day while the
   drivers' tablets post tickets, and it locks up without it.
   Snapshot isolation is not used. Leave it off.

4. Parallelism
   MAXDOP 4 set on the database, not on the server. One dealer's route run
   should not take all eight cores.

5. Statistics
   Auto create and auto update ON, and update them asynchronously.

6. Filegroups
   The schema script puts things in these and nowhere else:
      FG_DATA    working tables (clustered indexes). Must be the default filegroup.
      FG_INDEX   nonclustered indexes on the working tables
      FG_HIST    tank readings, truck pings, audit log, K-factor history,
                 with their own indexes. Page compressed.
      FG_DOC     scanned tickets and service sheets
   PRIMARY stays empty apart from what SQL Server keeps there.

7. Loading
   The converter commits every 5,000 rows and runs with the database in FULL
   recovery. The log backup job keeps up with it; we proved that in staging
   with the trial load.

8. Nightly purge
   The BurnRate service does it at 01:30 in small batches. Nothing to
   schedule on the SQL side.
```

## BurnRate\_8.4.2\_schema.sql

[Open the file](inputs/BurnRate_8.4.2_schema.sql) · SQL code, 21 KB

```
/* ---------------------------------------------------------------------------
   BurnRate 8.4.2   schema build
   Ash Creek Fuel Systems LLC
   File    : BurnRate_8.4.2_schema.sql
   Author  : D. Johnson
   Date    : 2026-11-10

   Builds all tables and indexes in an EMPTY dealer database.
   The database and its filegroups must already be there. This script does
   not create either one and stops if a filegroup is missing.

   sqlcmd -S ACFS-SQL03 -E -b -v DbName="BR_LORDSHIP" -i BurnRate_8.4.2_schema.sql
   --------------------------------------------------------------------------- */
:on error exit
USE [$(DbName)];
GO
SET ANSI_NULLS, QUOTED_IDENTIFIER, ANSI_PADDING, ANSI_WARNINGS, ARITHABORT, CONCAT_NULL_YIELDS_NULL ON;
SET NUMERIC_ROUNDABORT OFF;
SET NOCOUNT ON;
GO
IF (SELECT COUNT(*) FROM sys.filegroups WHERE name IN (N'FG_DATA', N'FG_INDEX', N'FG_HIST', N'FG_DOC')) <> 4
    THROW 50001, 'BurnRate build: one or more of FG_DATA, FG_INDEX, FG_HIST, FG_DOC is missing.', 1;
IF EXISTS (SELECT 1 FROM sys.tables WHERE is_ms_shipped = 0)
    THROW 50002, 'BurnRate build: database is not empty.', 1;
GO

CREATE SCHEMA [ref] AUTHORIZATION [dbo];
GO
CREATE SCHEMA [ops] AUTHORIZATION [dbo];
GO
CREATE SCHEMA [cust] AUTHORIZATION [dbo];
GO
CREATE SCHEMA [fin] AUTHORIZATION [dbo];
GO
CREATE SCHEMA [hist] AUTHORIZATION [dbo];
GO
CREATE SCHEMA [doc] AUTHORIZATION [dbo];
GO

-- ref.SchemaVersion
CREATE TABLE ref.SchemaVersion (
    VersionNo  varchar(12)               NOT NULL,
    AppliedAt  datetime2(0)              NOT NULL,
    AppliedBy  varchar(60)               NOT NULL,
    CONSTRAINT PK_SchemaVersion PRIMARY KEY CLUSTERED (VersionNo) ON [FG_DATA]
) ON [FG_DATA];
GO

-- ref.ZipZone
CREATE TABLE ref.ZipZone (
    ZipZoneId   int IDENTITY(1,1)         NOT NULL,
    ZipCode     char(5)                   NOT NULL,
    ZoneCode    varchar(8)                NOT NULL,
    Town        varchar(40)               NOT NULL,
    BranchCode  char(2)                   NOT NULL,
    CONSTRAINT PK_ZipZone PRIMARY KEY CLUSTERED (ZipZoneId) ON [FG_DATA]
) ON [FG_DATA];
GO

-- ref.TaxRate
CREATE TABLE ref.TaxRate (
    TaxRateId      int IDENTITY(1,1)         NOT NULL,
    TaxCode        varchar(10)               NOT NULL,
    EffectiveFrom  date                      NOT NULL,
    RatePct        decimal(7,4)              NOT NULL,
    CONSTRAINT PK_TaxRate PRIMARY KEY CLUSTERED (TaxRateId) ON [FG_DATA]
) ON [FG_DATA];
GO

-- ref.DegreeDay
CREATE TABLE ref.DegreeDay (
    StationCode  char(4)                   NOT NULL,
    ReadingDate  date                      NOT NULL,
    HighF        smallint                  NOT NULL,
    LowF         smallint                  NOT NULL,
    DegreeDays   decimal(5,1)              NOT NULL,
    IsEstimated  bit                       NOT NULL,
    CONSTRAINT PK_DegreeDay PRIMARY KEY CLUSTERED (StationCode, ReadingDate) ON [FG_DATA]
) ON [FG_DATA];
GO

-- ops.Truck
CREATE TABLE ops.Truck (
    TruckId      int IDENTITY(1,1)         NOT NULL,
    UnitNo       varchar(10)               NOT NULL,
    BranchCode   char(2)                   NOT NULL,
    CapacityGal  int                       NOT NULL,
    MeterSerial  varchar(30)               NOT NULL,
    IsActive     bit                       NOT NULL,
    CONSTRAINT PK_Truck PRIMARY KEY CLUSTERED (TruckId) ON [FG_DATA]
) ON [FG_DATA];
GO

-- ops.Driver
CREATE TABLE ops.Driver (
    DriverId    int IDENTITY(1,1)         NOT NULL,
    FullName    nvarchar(80)              NOT NULL,
    BranchCode  char(2)                   NOT NULL,
    CdlExpires  date                      NOT NULL,
    IsActive    bit                       NOT NULL,
    CONSTRAINT PK_Driver PRIMARY KEY CLUSTERED (DriverId) ON [FG_DATA]
) ON [FG_DATA];
GO

-- cust.Account
CREATE TABLE cust.Account (
    AccountId     int IDENTITY(1,1)         NOT NULL,
    AccountNo     varchar(12)               NOT NULL,
    BranchCode    char(2)                   NOT NULL,
    DisplayName   nvarchar(120)             NOT NULL,
    ServiceAddr1  nvarchar(100)             NOT NULL,
    ServiceAddr2  nvarchar(60)              NULL,
    ZipCode       char(5)                   NOT NULL,
    Phone1        varchar(20)               NULL,
    Email         varchar(120)              NULL,
    StatusCode    char(1)                   NOT NULL,
    CreditCode    char(2)                   NOT NULL,
    Notes         nvarchar(1000)            NULL,
    OpenedOn      date                      NOT NULL,
    RowVer        rowversion                NOT NULL,
    CONSTRAINT PK_Account PRIMARY KEY CLUSTERED (AccountId) ON [FG_DATA]
) ON [FG_DATA];
CREATE UNIQUE NONCLUSTERED INDEX UX_Account_AccountNo ON cust.Account (AccountNo) ON [FG_INDEX];
CREATE NONCLUSTERED INDEX IX_Account_Name ON cust.Account (DisplayName) INCLUDE (AccountNo, StatusCode) ON [FG_INDEX];
CREATE NONCLUSTERED INDEX IX_Account_Zip ON cust.Account (ZipCode, StatusCode) ON [FG_INDEX];
GO

-- cust.Tank
CREATE TABLE cust.Tank (
    TankId          int IDENTITY(1,1)         NOT NULL,
    AccountId       int                       NOT NULL,
    TankNo          tinyint                   NOT NULL,
    ProductCode     varchar(6)                NOT NULL,
    CapacityGal     smallint                  NOT NULL,
    KFactor         decimal(7,3)              NOT NULL,
    HotWaterGalDay  decimal(5,2)              NOT NULL,
    MonitorSerial   varchar(20)               NULL,
    Location        nvarchar(200)             NULL,
    InstalledOn     date                      NULL,
    RowVer          rowversion                NOT NULL,
    CONSTRAINT PK_Tank PRIMARY KEY CLUSTERED (TankId) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_Tank_Account ON cust.Tank (AccountId, TankNo) ON [FG_INDEX];
CREATE NONCLUSTERED INDEX IX_Tank_Monitor ON cust.Tank (MonitorSerial) INCLUDE (TankId) ON [FG_INDEX];
GO

-- cust.PricePlan
CREATE TABLE cust.PricePlan (
    PricePlanId        int IDENTITY(1,1)         NOT NULL,
    AccountId          int                       NOT NULL,
    PlanCode           varchar(8)                NOT NULL,
    SeasonYear         smallint                  NOT NULL,
    CapPrice           decimal(9,4)              NULL,
    FixedPrice         decimal(9,4)              NULL,
    GallonsContracted  int                       NOT NULL,
    StartsOn           date                      NOT NULL,
    EndsOn             date                      NOT NULL,
    CONSTRAINT PK_PricePlan PRIMARY KEY CLUSTERED (PricePlanId) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_PricePlan_Account ON cust.PricePlan (AccountId, SeasonYear) ON [FG_INDEX];
GO

-- ops.Delivery
CREATE TABLE ops.Delivery (
    DeliveryId   bigint IDENTITY(1,1)      NOT NULL,
    TankId       int                       NOT NULL,
    AccountId    int                       NOT NULL,
    TruckId      int                       NOT NULL,
    DriverId     int                       NOT NULL,
    TicketNo     varchar(14)               NOT NULL,
    DeliveredAt  datetime2(0)              NOT NULL,
    Gallons      decimal(8,1)              NOT NULL,
    PriceGal     decimal(9,4)              NOT NULL,
    StickBefore  decimal(5,1)              NULL,
    StickAfter   decimal(5,1)              NULL,
    StatusCode   char(1)                   NOT NULL,
    DriverNote   nvarchar(400)             NULL,
    RowVer       rowversion                NOT NULL,
    CONSTRAINT PK_Delivery PRIMARY KEY CLUSTERED (DeliveryId) ON [FG_DATA]
) ON [FG_DATA];
CREATE UNIQUE NONCLUSTERED INDEX UX_Delivery_Ticket ON ops.Delivery (TicketNo) ON [FG_INDEX];
CREATE NONCLUSTERED INDEX IX_Delivery_Tank_Date ON ops.Delivery (TankId, DeliveredAt) INCLUDE (Gallons) ON [FG_INDEX];
CREATE NONCLUSTERED INDEX IX_Delivery_Account_Date ON ops.Delivery (AccountId, DeliveredAt) INCLUDE (Gallons, PriceGal, StatusCode) ON [FG_INDEX];
GO

-- ops.DeliveryLine
CREATE TABLE ops.DeliveryLine (
    DeliveryLineId  bigint IDENTITY(1,1)      NOT NULL,
    DeliveryId      bigint                    NOT NULL,
    ItemCode        varchar(12)               NOT NULL,
    Qty             decimal(10,2)             NOT NULL,
    UnitPrice       decimal(9,4)              NOT NULL,
    TaxCode         varchar(10)               NOT NULL,
    LineAmt         decimal(11,2)             NOT NULL,
    Memo            nvarchar(100)             NULL,
    CONSTRAINT PK_DeliveryLine PRIMARY KEY CLUSTERED (DeliveryLineId) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_DeliveryLine_Delivery ON ops.DeliveryLine (DeliveryId) INCLUDE (LineAmt) ON [FG_INDEX];
GO

-- ops.DeliveryForecast
CREATE TABLE ops.DeliveryForecast (
    TankId          int                       NOT NULL,
    ForecastDate    date                      NOT NULL,
    DegreeDaysUsed  decimal(7,1)              NOT NULL,
    GallonsBurned   decimal(8,1)              NOT NULL,
    GallonsLeft     decimal(8,1)              NOT NULL,
    KFactorUsed     decimal(7,3)              NOT NULL,
    DaysToReserve   smallint                  NOT NULL,
    Priority        tinyint                   NOT NULL,
    CalcAt          datetime2(0)              NOT NULL,
    RunId           int                       NOT NULL,
    CONSTRAINT PK_DeliveryForecast PRIMARY KEY CLUSTERED (TankId, ForecastDate) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_DeliveryForecast_Date ON ops.DeliveryForecast (ForecastDate, Priority) INCLUDE (TankId, GallonsLeft, DaysToReserve) ON [FG_INDEX];
GO

-- ops.RouteStop
CREATE TABLE ops.RouteStop (
    RouteStopId  bigint IDENTITY(1,1)      NOT NULL,
    RouteDate    date                      NOT NULL,
    TruckId      int                       NOT NULL,
    StopSeq      smallint                  NOT NULL,
    TankId       int                       NOT NULL,
    DeliveryId   bigint                    NULL,
    PlannedGal   decimal(8,1)              NOT NULL,
    EtaAt        datetime2(0)              NULL,
    SkipReason   varchar(40)               NULL,
    CONSTRAINT PK_RouteStop PRIMARY KEY CLUSTERED (RouteStopId) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_RouteStop_Date_Truck ON ops.RouteStop (RouteDate, TruckId, StopSeq) ON [FG_INDEX];
GO

-- ops.ServiceCall
CREATE TABLE ops.ServiceCall (
    ServiceCallId  int IDENTITY(1,1)         NOT NULL,
    AccountId      int                       NOT NULL,
    CallNo         varchar(12)               NOT NULL,
    OpenedAt       datetime2(0)              NOT NULL,
    ClosedAt       datetime2(0)              NULL,
    TechId         int                       NULL,
    ProblemCode    varchar(8)                NOT NULL,
    Complaint      nvarchar(500)             NULL,
    WorkDone       nvarchar(1500)            NULL,
    StatusCode     char(1)                   NOT NULL,
    RowVer         rowversion                NOT NULL,
    CONSTRAINT PK_ServiceCall PRIMARY KEY CLUSTERED (ServiceCallId) ON [FG_DATA]
) ON [FG_DATA];
CREATE UNIQUE NONCLUSTERED INDEX UX_ServiceCall_CallNo ON ops.ServiceCall (CallNo) ON [FG_INDEX];
CREATE NONCLUSTERED INDEX IX_ServiceCall_Account ON ops.ServiceCall (AccountId, OpenedAt) INCLUDE (StatusCode) ON [FG_INDEX];
GO

-- ops.ServicePart
CREATE TABLE ops.ServicePart (
    ServicePartId  int IDENTITY(1,1)         NOT NULL,
    ServiceCallId  int                       NOT NULL,
    PartNo         varchar(24)               NOT NULL,
    Descr          nvarchar(60)              NOT NULL,
    Qty            decimal(8,2)              NOT NULL,
    UnitPrice      decimal(9,4)              NOT NULL,
    CONSTRAINT PK_ServicePart PRIMARY KEY CLUSTERED (ServicePartId) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_ServicePart_Call ON ops.ServicePart (ServiceCallId) ON [FG_INDEX];
GO

-- fin.Invoice
CREATE TABLE fin.Invoice (
    InvoiceId    bigint IDENTITY(1,1)      NOT NULL,
    AccountId    int                       NOT NULL,
    InvoiceNo    varchar(14)               NOT NULL,
    InvoiceDate  date                      NOT NULL,
    DueDate      date                      NOT NULL,
    SourceCode   char(1)                   NOT NULL,
    SourceId     bigint                    NOT NULL,
    SubTotal     decimal(11,2)             NOT NULL,
    TaxAmt       decimal(9,2)              NOT NULL,
    TotalAmt     decimal(11,2)             NOT NULL,
    OpenAmt      decimal(11,2)             NOT NULL,
    Memo         nvarchar(200)             NULL,
    RowVer       rowversion                NOT NULL,
    CONSTRAINT PK_Invoice PRIMARY KEY CLUSTERED (InvoiceId) ON [FG_DATA]
) ON [FG_DATA];
CREATE UNIQUE NONCLUSTERED INDEX UX_Invoice_InvoiceNo ON fin.Invoice (InvoiceNo) ON [FG_INDEX];
CREATE NONCLUSTERED INDEX IX_Invoice_Account_Date ON fin.Invoice (AccountId, InvoiceDate) INCLUDE (TotalAmt, OpenAmt) ON [FG_INDEX];
GO

-- fin.InvoiceLine
CREATE TABLE fin.InvoiceLine (
    InvoiceLineId  bigint IDENTITY(1,1)      NOT NULL,
    InvoiceId      bigint                    NOT NULL,
    GlCode         varchar(12)               NOT NULL,
    Descr          nvarchar(60)              NOT NULL,
    Qty            decimal(10,2)             NOT NULL,
    UnitPrice      decimal(9,4)              NOT NULL,
    LineAmt        decimal(11,2)             NOT NULL,
    CONSTRAINT PK_InvoiceLine PRIMARY KEY CLUSTERED (InvoiceLineId) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_InvoiceLine_Invoice ON fin.InvoiceLine (InvoiceId) INCLUDE (GlCode, LineAmt) ON [FG_INDEX];
GO

-- fin.Payment
CREATE TABLE fin.Payment (
    PaymentId   bigint IDENTITY(1,1)      NOT NULL,
    AccountId   int                       NOT NULL,
    ReceivedOn  date                      NOT NULL,
    MethodCode  varchar(4)                NOT NULL,
    Amount      decimal(11,2)             NOT NULL,
    BatchNo     varchar(14)               NOT NULL,
    CheckNo     varchar(20)               NULL,
    PostedAt    datetime2(0)              NOT NULL,
    Memo        nvarchar(100)             NULL,
    CONSTRAINT PK_Payment PRIMARY KEY CLUSTERED (PaymentId) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_Payment_Account ON fin.Payment (AccountId, ReceivedOn) INCLUDE (Amount) ON [FG_INDEX];
CREATE NONCLUSTERED INDEX IX_Payment_Batch ON fin.Payment (BatchNo) ON [FG_INDEX];
GO

-- fin.ArLedger
CREATE TABLE fin.ArLedger (
    ArLedgerId   bigint IDENTITY(1,1)      NOT NULL,
    AccountId    int                       NOT NULL,
    PostedAt     datetime2(0)              NOT NULL,
    EntryType    char(2)                   NOT NULL,
    RefId        bigint                    NOT NULL,
    Debit        decimal(11,2)             NOT NULL,
    Credit       decimal(11,2)             NOT NULL,
    Balance      decimal(11,2)             NOT NULL,
    AgingBucket  tinyint                   NOT NULL,
    Memo         nvarchar(60)              NULL,
    CONSTRAINT PK_ArLedger PRIMARY KEY CLUSTERED (ArLedgerId) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_ArLedger_Account ON fin.ArLedger (AccountId, PostedAt) INCLUDE (Debit, Credit, Balance) ON [FG_INDEX];
GO

-- hist.TankReading
CREATE TABLE hist.TankReading (
    TankId     int                       NOT NULL,
    ReadAt     datetime2(0)              NOT NULL,
    LevelPct   decimal(5,2)              NOT NULL,
    TempF      smallint                  NOT NULL,
    BatteryMv  smallint                  NOT NULL,
    SignalDb   smallint                  NOT NULL,
    AlarmCode  tinyint                   NOT NULL,
    CONSTRAINT PK_TankReading PRIMARY KEY CLUSTERED (TankId, ReadAt) WITH (DATA_COMPRESSION = PAGE) ON [FG_HIST]
) ON [FG_HIST];
CREATE NONCLUSTERED INDEX IX_TankReading_ReadAt ON hist.TankReading (ReadAt, AlarmCode) WITH (DATA_COMPRESSION = PAGE) ON [FG_HIST];
GO

-- hist.TruckPing
CREATE TABLE hist.TruckPing (
    TruckId   int                       NOT NULL,
    PingAt    datetime2(0)              NOT NULL,
    Lat       decimal(9,6)              NOT NULL,
    Lon       decimal(9,6)              NOT NULL,
    SpeedMph  tinyint                   NOT NULL,
    PtoOn     bit                       NOT NULL,
    CONSTRAINT PK_TruckPing PRIMARY KEY CLUSTERED (TruckId, PingAt) WITH (DATA_COMPRESSION = PAGE) ON [FG_HIST]
) ON [FG_HIST];
GO

-- hist.AuditLog
CREATE TABLE hist.AuditLog (
    AuditId     bigint                    NOT NULL,
    ChangedAt   datetime2(3)              NOT NULL,
    ChangedBy   varchar(60)               NOT NULL,
    TableName   varchar(60)               NOT NULL,
    KeyValue    varchar(40)               NOT NULL,
    ActionCode  char(1)                   NOT NULL,
    OldValues   nvarchar(1000)            NULL,
    NewValues   nvarchar(1000)            NULL,
    CONSTRAINT PK_AuditLog PRIMARY KEY CLUSTERED (AuditId) WITH (DATA_COMPRESSION = PAGE) ON [FG_HIST]
) ON [FG_HIST];
CREATE NONCLUSTERED INDEX IX_AuditLog_Table_Key ON hist.AuditLog (TableName, KeyValue, ChangedAt) WITH (DATA_COMPRESSION = PAGE) ON [FG_HIST];
GO

-- hist.KFactorHistory
CREATE TABLE hist.KFactorHistory (
    KFactorHistoryId  bigint IDENTITY(1,1)      NOT NULL,
    TankId            int                       NOT NULL,
    ChangedOn         date                      NOT NULL,
    OldK              decimal(7,3)              NOT NULL,
    NewK              decimal(7,3)              NOT NULL,
    DeliveryId        bigint                    NULL,
    CONSTRAINT PK_KFactorHistory PRIMARY KEY CLUSTERED (KFactorHistoryId) WITH (DATA_COMPRESSION = PAGE) ON [FG_HIST]
) ON [FG_HIST];
CREATE NONCLUSTERED INDEX IX_KFactorHistory_Tank ON hist.KFactorHistory (TankId, ChangedOn) WITH (DATA_COMPRESSION = PAGE) ON [FG_HIST];
GO

-- doc.DocumentMeta
CREATE TABLE doc.DocumentMeta (
    DocumentId  bigint                    NOT NULL,
    AccountId   int                       NOT NULL,
    DocType     varchar(8)                NOT NULL,
    RefId       bigint                    NOT NULL,
    FileName    nvarchar(80)              NOT NULL,
    CapturedAt  datetime2(0)              NOT NULL,
    SizeBytes   int                       NOT NULL,
    Sha256      binary(32)                NOT NULL,
    CONSTRAINT PK_DocumentMeta PRIMARY KEY CLUSTERED (DocumentId) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_DocumentMeta_Account ON doc.DocumentMeta (AccountId, DocType, CapturedAt) INCLUDE (RefId) ON [FG_INDEX];
CREATE NONCLUSTERED INDEX IX_DocumentMeta_Ref ON doc.DocumentMeta (DocType, RefId) ON [FG_INDEX];
GO

-- doc.DocumentImage
CREATE TABLE doc.DocumentImage (
    DocumentId   bigint                    NOT NULL,
    ContentType  varchar(40)               NOT NULL,
    Content      varbinary(max)            NOT NULL,
    CONSTRAINT PK_DocumentImage PRIMARY KEY CLUSTERED (DocumentId) ON [FG_DOC]
) ON [FG_DOC] TEXTIMAGE_ON [FG_DOC];
GO

-- foreign keys
ALTER TABLE cust.Tank WITH CHECK ADD CONSTRAINT FK_Tank_Account FOREIGN KEY (AccountId) REFERENCES cust.Account (AccountId);
ALTER TABLE cust.PricePlan WITH CHECK ADD CONSTRAINT FK_PricePlan_Account FOREIGN KEY (AccountId) REFERENCES cust.Account (AccountId);
ALTER TABLE ops.Delivery WITH CHECK ADD CONSTRAINT FK_Delivery_Tank FOREIGN KEY (TankId) REFERENCES cust.Tank (TankId);
ALTER TABLE ops.Delivery WITH CHECK ADD CONSTRAINT FK_Delivery_Truck FOREIGN KEY (TruckId) REFERENCES ops.Truck (TruckId);
ALTER TABLE ops.Delivery WITH CHECK ADD CONSTRAINT FK_Delivery_Driver FOREIGN KEY (DriverId) REFERENCES ops.Driver (DriverId);
ALTER TABLE ops.DeliveryLine WITH CHECK ADD CONSTRAINT FK_DeliveryLine_Delivery FOREIGN KEY (DeliveryId) REFERENCES ops.Delivery (DeliveryId);
ALTER TABLE ops.ServiceCall WITH CHECK ADD CONSTRAINT FK_ServiceCall_Account FOREIGN KEY (AccountId) REFERENCES cust.Account (AccountId);
ALTER TABLE ops.ServicePart WITH CHECK ADD CONSTRAINT FK_ServicePart_ServiceCall FOREIGN KEY (ServiceCallId) REFERENCES ops.ServiceCall (ServiceCallId);
ALTER TABLE fin.Invoice WITH CHECK ADD CONSTRAINT FK_Invoice_Account FOREIGN KEY (AccountId) REFERENCES cust.Account (AccountId);
ALTER TABLE fin.InvoiceLine WITH CHECK ADD CONSTRAINT FK_InvoiceLine_Invoice FOREIGN KEY (InvoiceId) REFERENCES fin.Invoice (InvoiceId);
ALTER TABLE fin.Payment WITH CHECK ADD CONSTRAINT FK_Payment_Account FOREIGN KEY (AccountId) REFERENCES cust.Account (AccountId);
ALTER TABLE fin.ArLedger WITH CHECK ADD CONSTRAINT FK_ArLedger_Account FOREIGN KEY (AccountId) REFERENCES cust.Account (AccountId);
ALTER TABLE doc.DocumentImage WITH CHECK ADD CONSTRAINT FK_DocumentImage_DocumentMeta FOREIGN KEY (DocumentId) REFERENCES doc.DocumentMeta (DocumentId);
GO

INSERT ref.SchemaVersion (VersionNo, AppliedAt, AppliedBy) VALUES ('8.4.2', SYSDATETIME(), ORIGINAL_LOGIN());
GO
PRINT 'BurnRate 8.4.2 schema build finished in ' + DB_NAME() + '.';
GO
```

## Lordship\_new\_dealer\_sheet.xlsx

[Open the file](inputs/Lordship_new_dealer_sheet.xlsx) · Excel workbook, 8 KB

**Sheet: Dealer profile**

| New dealer sheet: Lordship Fuel &amp; Burner Service |   |
|---|---|
| Dealer | Lordship Fuel &amp; Burner Service, Inc. |
| Dealer code | LORDSHIP |
| Dealer contact | Alan Alvarado, general manager |
| Branches | Stratford (01), Bridgeport (02), Milford (03) |
| Active accounts | 14600 |
| Active tanks | 17100 |
| Tanks with a monitor | 3900 |
| Delivery trucks on the road | 22 |
| Deliveries a year | 96000 |
| Service calls a year | 24000 |
| System being replaced | On-premises server in the Stratford office, support ends 30 Nov 2026 |
| Trial load | 12 Nov 2026, complete history, staging server ACFS-STG01 |
| Final load | Weekend of 21-22 Nov 2026 |
| Goes live | Monday 30 Nov 2026 |
| Filled in by | Rosa Young, dealer onboarding, 13 Nov 2026 |

**Sheet: Rows by table**

| Expected new rows a year, by table |   |   |   |   |
|---|---|---|---|---|
| Agreed with Lordship and D. Johnson 13 Nov 2026. "Keep" is how long BurnRate holds the rows before its nightly purge; blank means never purged. |   |   |   |   |
| Table | Rows in trial load | New rows a year | Keep (months) | Basis |
| ref.SchemaVersion | 1 | 0 |   | One row per release; ignore |
| ref.ZipZone | 412 | 0 |   | Static |
| ref.TaxRate | 38 | 0 |   | Static |
| ref.DegreeDay | 9855 | 730 |   | 2 weather stations x 365 days |
| ops.Truck | 31 | 2 |   | 22 on the road, rest retired units |
| ops.Driver | 87 | 8 |   | Includes seasonal drivers |
| cust.Account | 21480 | 900 |   | 14,600 active now; new accounts per year, inactive never deleted |
| cust.Tank | 24310 | 950 |   | 17,100 active tanks now |
| cust.PricePlan | 39600 | 6400 |   | Cap and fixed-price contracts each season |
| ops.Delivery | 1104600 | 96000 |   | 96,000 drops a year, three branches |
| ops.DeliveryLine | 1690300 | 147000 |   | About 1.5 lines per drop |
| ops.DeliveryForecast | 6184200 | 6241500 | 24 | 17,100 tanks x 365 days; purged nightly |
| ops.RouteStop | 1322700 | 118000 |   | Drops plus skipped stops |
| ops.ServiceCall | 268400 | 24000 |   | No-heats, tune-ups and installs |
| ops.ServicePart | 711900 | 63000 |   | About 2.6 parts per call |
| fin.Invoice | 1521800 | 134000 |   | Deliveries, service and contracts |
| fin.InvoiceLine | 4103600 | 362000 |   | About 2.7 lines per invoice |
| fin.Payment | 1893500 | 171000 |   | Budget-plan accounts pay monthly |
| fin.ArLedger | 6807200 | 610000 |   | Every posting; never purged |
| hist.TankReading | 22914600 | 34164000 | 24 | 3,900 tank monitors x 24 a day x 365; purged nightly |
| hist.TruckPing | 13102900 | 13780800 | 13 | 22 trucks x 4 a minute x 9 hours x 290 days; purged nightly |
| hist.AuditLog | 8117300 | 2100000 | 84 | 7-year keep for the state weights-and-measures file |
| hist.KFactorHistory | 1098200 | 96000 |   | One per delivery |
| doc.DocumentMeta | 438900 | 120000 |   | 96,000 tickets + 24,000 service sheets |
| doc.DocumentImage | 438900 | 120000 |   | Same count as DocumentMeta; scans average 170 KB |
