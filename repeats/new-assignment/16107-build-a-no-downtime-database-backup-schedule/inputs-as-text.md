# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DBS-07\_Backup\_and\_Read\_Routing\_Standard\_Rev4.docx

[Open the file](inputs/DBS-07_Backup_and_Read_Routing_Standard_Rev4.docx) · Word document, 39 KB

| Document      | Effective        | Prepared by                           | Approved by              |
|---------------|------------------|---------------------------------------|--------------------------|
| DBS-07 Rev. 4 | February 2, 2026 | Leilani Drummond, Infrastructure Lead | Margaret West, President |

#### 1. Scope

This standard covers full and log backups of the HangarLog databases and the routing of read-only sessions across availability group HLAG01 (listener HLPROD; nodes GSO-SQL01, GSO-SQL02 and GSO-SQL03). HangarLog must accept sign-offs at all hours. No backup may place it in read-only mode or take it offline.

#### 2. Frequency

| Tier | Full backup | Log backup       | Retention on BK01 |
|------|-------------|------------------|-------------------|
| 1    | Daily       | Every 15 minutes | 14 days           |
| 2    | Daily       | Every 30 minutes | 14 days           |
| 3    | Weekly      | Every 60 minutes | 35 days           |

Log backups keep to their interval at all times, including while full backups run. Databases in the SIMPLE recovery model have no log backups.

#### 3. Where backups run

3.1 Full and log backups of HLAG01 databases run on the secondaries. The primary is used only if both secondaries are out of service.

3.2 A secondary carries no listener read-only sessions while it runs full backups. The other secondary carries them all. The two secondaries therefore never run full backups at the same time.

3.3 Outside the full backup windows, read-only sessions are shared evenly between the two secondaries.

3.4 If one secondary is out of service, the other runs all Tier 1 full backups in its own window, and all log backups. Tier 2 and Tier 3 full backups assigned to the missing node wait until it returns. Read-only sessions are then shared evenly between the primary and the remaining secondary, and go to the primary alone while that secondary runs its full backups.

3.5 Each node runs one full backup at a time.

#### 4. Limits

| Measure                                            | GSO-SQL01                              | GSO-SQL02     | GSO-SQL03     |
|----------------------------------------------------|----------------------------------------|---------------|---------------|
| Rated read-only sessions, hourly peak              | 900 (rule 3.4 only, or as a secondary) | 900           | 640           |
| Commit latency on the primary during a full backup | 10 ms average                          | 10 ms average | 10 ms average |
| Redo delay on the node during a full backup        | 60 seconds                             | 60 seconds    | 60 seconds    |

4.1 Session ratings come from the December 2025 load test, with pages loading in under 2 seconds at the 95th percentile. GSO-SQL03 was rated with the BI extract running.

4.2 Plan against the highest hourly peak in the latest four weeks of the session log, for weekdays and for weekend days.

4.3 Allow 15 minutes for sessions to leave a node before its first full backup starts, and 15 minutes for them to return after its last one ends. Both fall inside the hours when the other node can carry every session.

4.4 Windows must hold the full backups at present sizes and with six months of growth.

#### 5. Other jobs

5.1 No full backup of a HangarLog database runs during the BK01 off-site copy or the BK01 clean-up. Log backups may.

5.2 No full backup runs on a node during CHECKDB or the BI extract on that node.

5.3 A node running CHECKDB is never the only node carrying read-only sessions.

#### 6. Script conventions

6.1 Objects are kept in DBAUtil, in schema bkp. DBAUtil is local to each node and is not in the availability group.

6.2 Job names start with "HL Backup - ". The job owner is sa. Failures are e-mailed to operator DBA On Call.

6.3 Backups use COMPRESSION and CHECKSUM and are written to \\GSO-BK01\sqlbackup\HLAG01\\database\>\FULL or \LOG. File names take the form \<database\>\_\<FULL or LOG\>\_\<yyyymmdd_hhmmss\>\_\<node\>\_\<file n of n\>, with extension .bak or .trn. Databases outside the group use the node name in place of HLAG01.

6.4 Every backup and every routing change is recorded with its start, finish and result.

6.5 Deployment scripts can be run again without harm.

#### Revision history

| Rev. | Date             | Change                                                                                     |
|------|------------------|--------------------------------------------------------------------------------------------|
| 2    | June 14, 2022    | Log interval for Tier 1 cut from 30 to 15 minutes                                          |
| 3    | March 3, 2024    | Closed document years moved to Tier 3                                                      |
| 4    | February 2, 2026 | Backups moved to secondaries; section 3 and limits in section 4 added after December tests |

## HLAG01\_availability\_group.sql

[Open the file](inputs/HLAG01_availability_group.sql) · SQL code, 2 KB

```
/****** Object:  AvailabilityGroup [HLAG01]    Script Date: 2/9/2026 2:20:44 PM ******/
-- Scripted from GSO-SQL01 (primary)
USE [master]
GO
CREATE AVAILABILITY GROUP [HLAG01]
WITH (AUTOMATED_BACKUP_PREFERENCE = PRIMARY,
DB_FAILOVER = ON,
DTC_SUPPORT = NONE,
REQUIRED_SYNCHRONIZED_SECONDARIES_TO_COMMIT = 0)
FOR DATABASE [HL_Audit],
    [HL_Audit_Arch],
    [HL_Compliance],
    [HL_Core],
    [HL_Docs_2020],
    [HL_Docs_2021],
    [HL_Docs_2022],
    [HL_Docs_2023],
    [HL_Docs_2024],
    [HL_Docs_2025],
    [HL_Docs_2026],
    [HL_Docs_PRE2020],
    [HL_Identity],
    [HL_Legacy_V3],
    [HL_Messaging],
    [HL_Parts],
    [HL_Report],
    [HL_Sign],
    [HL_T_BlueRidge],
    [HL_T_Catawba],
    [HL_T_Sandhills],
    [HL_T_Tidewater]
REPLICA ON
N'GSO-SQL01' WITH (
    ENDPOINT_URL = N'TCP://GSO-SQL01.lindley.local:5022',
    FAILOVER_MODE = AUTOMATIC, AVAILABILITY_MODE = SYNCHRONOUS_COMMIT,
    SEEDING_MODE = MANUAL, SESSION_TIMEOUT = 10, BACKUP_PRIORITY = 50,
    PRIMARY_ROLE(ALLOW_CONNECTIONS = ALL, READ_ONLY_ROUTING_LIST = (N'GSO-SQL02',N'GSO-SQL03')),
    SECONDARY_ROLE(ALLOW_CONNECTIONS = READ_ONLY, READ_ONLY_ROUTING_URL = N'TCP://GSO-SQL01.lindley.local:1433')),
N'GSO-SQL02' WITH (
    ENDPOINT_URL = N'TCP://GSO-SQL02.lindley.local:5022',
    FAILOVER_MODE = AUTOMATIC, AVAILABILITY_MODE = SYNCHRONOUS_COMMIT,
    SEEDING_MODE = MANUAL, SESSION_TIMEOUT = 10, BACKUP_PRIORITY = 50,
    PRIMARY_ROLE(ALLOW_CONNECTIONS = ALL, READ_ONLY_ROUTING_LIST = (N'GSO-SQL01',N'GSO-SQL03')),
    SECONDARY_ROLE(ALLOW_CONNECTIONS = READ_ONLY, READ_ONLY_ROUTING_URL = N'TCP://GSO-SQL02.lindley.local:1433')),
N'GSO-SQL03' WITH (
    ENDPOINT_URL = N'TCP://GSO-SQL03.lindley.local:5022',
    FAILOVER_MODE = MANUAL, AVAILABILITY_MODE = ASYNCHRONOUS_COMMIT,
    SEEDING_MODE = MANUAL, SESSION_TIMEOUT = 10, BACKUP_PRIORITY = 50,
    PRIMARY_ROLE(ALLOW_CONNECTIONS = ALL, READ_ONLY_ROUTING_LIST = (N'GSO-SQL02',N'GSO-SQL01')),
    SECONDARY_ROLE(ALLOW_CONNECTIONS = READ_ONLY, READ_ONLY_ROUTING_URL = N'TCP://GSO-SQL03.lindley.local:1433'));
GO
ALTER AVAILABILITY GROUP [HLAG01]
ADD LISTENER N'HLPROD' (
WITH IP ((N'10.20.8.40', N'255.255.255.0')), PORT = 1433);
GO
```

## HLAG01\_inventory.xlsx

[Open the file](inputs/HLAG01_inventory.xlsx) · Excel workbook, 11 KB

**Sheet: Databases**

| HangarLog databases |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Sizes as of Sunday 8 February 2026. Data used is what a full backup reads. |   |   |   |   |   |   |   |   |
| Database | Where | DBS-07 tier | Recovery model | Data used (GB) | Growth (GB per month) | Log written (GB per day) | Contents | Notes |
| HL\_Core | HLAG01 | 1 | FULL | 418 | 9 | 31 | Aircraft, work orders, task cards | Primary application database |
| HL\_Sign | HLAG01 | 1 | FULL | 74 | 3 | 9 | Electronic sign-off records | Part 145 / 121 signature evidence |
| HL\_Compliance | HLAG01 | 1 | FULL | 186 | 5 | 7 | AD/SB status, due lists | AD/SB feed import writes here |
| HL\_Parts | HLAG01 | 1 | FULL | 238 | 4 | 8 | Parts, shelf life, 8130-3 index |   |
| HL\_Identity | HLAG01 | 1 | FULL | 12 | 0.3 | 1 | Users, roles, certificate numbers |   |
| HL\_Docs\_2026 | HLAG01 | 1 | FULL | 88 | 64 | 3 | Scanned task cards, current year | Opened 2 Jan 2026. Growth is the 2025 monthly average |
| HL\_Docs\_2025 | HLAG01 | 2 | FULL | 752 | 4 | 1 | Scanned task cards, 2025 | Late cards still being filed. Stays Tier 2 through 2026 |
| HL\_Audit | HLAG01 | 2 | FULL | 264 | 11 | 12 | Application audit trail |   |
| HL\_Report | HLAG01 | 2 | FULL | 196 | 6 | 5 | Report snapshots | Read by BI extract |
| HL\_Messaging | HLAG01 | 2 | FULL | 41 | 2 | 3 | Notifications, shift handover notes |   |
| HL\_T\_BlueRidge | HLAG01 | 2 | FULL | 83 | 3 | 2 | Dedicated client: Blue Ridge Rotor Support |   |
| HL\_T\_Sandhills | HLAG01 | 2 | FULL | 58 | 2 | 2 | Dedicated client: Sandhills Regional Air |   |
| HL\_T\_Tidewater | HLAG01 | 2 | FULL | 37 | 1 | 1 | Dedicated client: Tidewater Turbine |   |
| HL\_T\_Catawba | HLAG01 | 2 | FULL | 29 | 1 | 1 | Dedicated client: Catawba Avionics | Formerly HL\_T\_CVA |
| HL\_Docs\_2024 | HLAG01 | 3 | FULL | 806 | 0 | 0.1 | Scanned task cards, 2024 | Closed year |
| HL\_Docs\_2023 | HLAG01 | 3 | FULL | 745 | 0 | 0.1 | Scanned task cards, 2023 | Closed year. Used for the December stripe tests |
| HL\_Docs\_2022 | HLAG01 | 3 | FULL | 612 | 0 | 0.1 | Scanned task cards, 2022 | Closed year |
| HL\_Docs\_2021 | HLAG01 | 3 | FULL | 498 | 0 | 0.1 | Scanned task cards, 2021 | Closed year |
| HL\_Docs\_2020 | HLAG01 | 3 | FULL | 344 | 0 | 0.1 | Scanned task cards, 2020 | Closed year |
| HL\_Docs\_PRE2020 | HLAG01 | 3 | FULL | 411 | 0 | 0.1 | Scanned task cards, 2009 to 2019 | Merged from 11 yearly databases, Sept 2021 |
| HL\_Audit\_Arch | HLAG01 | 3 | FULL | 286 | 0 | 0.1 | Audit trail over 2 years old | Yearly roll-in done 10 Jan 2026 |
| HL\_Legacy\_V3 | HLAG01 | 3 | FULL | 127 | 0 | 0.1 | HangarLog V3 records | Look-up only |
| HL\_Training | GSO-SQL03 only | 3 | SIMPLE | 52 | 0 |   | Client training copy | Not in the availability group. Reloaded each quarter |
| HL\_Conv\_2018 | GSO-SQL01 only |   | SIMPLE | 96 | 0 |   | V2 to V3 conversion | OFFLINE since 2021. Last full held permanently off site. No backups taken |

**Sheet: Nodes**

| Nodes and routing |   |   |   |
|---|---|---|---|
| Greensboro colocation suite, one rack. SQL01 and SQL02 are identical hosts and either may be primary. |   |   |   |
| Item | GSO-SQL01 | GSO-SQL02 | GSO-SQL03 |
| Usual role | Primary | Secondary | Secondary |
| Commit mode | Synchronous | Synchronous | Asynchronous |
| Failover | Automatic | Automatic | Manual |
| Cores / memory | 16 / 512 GB | 16 / 512 GB | 12 / 384 GB |
| SQL Server | 2019 Enterprise, CU32 | 2019 Enterprise, CU32 | 2019 Enterprise, CU32 |
| Read-only sessions now | None | All listener read-only sessions | None. BI extract connects directly |
| Linked servers (RPC Out on) | GSO-SQL02, GSO-SQL03 | GSO-SQL01, GSO-SQL03 | GSO-SQL01, GSO-SQL02 |
| Agent service account | LINDLEY\\svc-sqlagent | LINDLEY\\svc-sqlagent | LINDLEY\\svc-sqlagent |
| Account rights | sysadmin on all three nodes; modify on \\\\GSO-BK01\\sqlbackup | same | same |
| DBAUtil database | Yes, local | Yes, local | Yes, local |
| Application read pool |   |   |   |
| Server=tcp:HLPROD,1433;Database=HL\_Core;ApplicationIntent=ReadOnly;MultiSubnetFailover=True;Load Balance Timeout=600 |   |   |   |
| When a node was taken off the routing list in the December tests, its last read-only session was gone after 12 minutes. |   |   |   |

**Sheet: Jobs**

| Scheduled jobs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Run times are averages for January 2026, in hours and minutes. |   |   |   |   |   |   |
| Job | Runs on | Days | Start | Run time | Status | Notes |
| HL Nightly Full Backup | Primary | Daily | 00:30 | 2:05 Mon to Sat, 5:17 Sun | To be replaced | Puts HangarLog in read-only mode while it runs |
| HL Log Backup 15 Min | Primary | Daily | Every 15 min | Under 1 min | To be replaced | Skips while HangarLog is in read-only mode |
| HL Training Weekly Full | GSO-SQL03 | Sunday | 03:00 | 0:08 | To be replaced | HL\_Training only |
| System DB Backup | Each node | Daily | 22:30 | 0:02 | Fixed | master, msdb, DBAUtil. Stays as it is |
| HL BI Extract | GSO-SQL03 | Daily | 04:30 | 1:08 (longest 1:12) | Fixed | Feeds client dashboards by 06:00 |
| HL AD/SB Feed Import | Primary | Daily | 06:00 | 0:09 | Fixed |   |
| HL Statistics Update | Primary | Daily | 19:30 | 0:14 | Fixed |   |
| HL Index Maintenance | Primary | Sunday | 15:00 | 1:50 (longest 2:05) | Fixed |   |
| HL CHECKDB SQL02 | GSO-SQL02 | Saturday | 10:30 | 4:10 (longest 4:25) | Fixed | All HLAG01 databases |
| HL CHECKDB SQL03 | GSO-SQL03 | Sunday | 14:00 | 5:05 (longest 5:20) | Fixed | All HLAG01 databases and HL\_Training |
| BK01 off-site copy | GSO-BK01 | Daily | 13:00 | 4:05 (longest 4:20) | Fixed | Copies everything written since the last run |
| BK01 clean-up | GSO-BK01 | Wednesday | 18:00 | 3:30 (longest 3:40) | Fixed | Removes backups past retention |

**Sheet: Stripe tests**

| Full backup tests, December 2025 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| HL\_Docs\_2023, COPY\_ONLY, COMPRESSION, CHECKSUM, to \\\\GSO-BK01\\sqlbackup. Node off the routing list, one backup at a time. |   |   |   |   |   |   |
| Date | Node | Backup files | Data read (GB) | Minutes | Commit latency on primary (ms, average) | Redo delay on the node (seconds, longest) |
| 2025-12-09 | GSO-SQL02 | 1 | 745 | 105 | 3.1 | 2 |
| 2025-12-10 | GSO-SQL02 | 2 | 745 | 60 | 4.8 | 3 |
| 2025-12-11 | GSO-SQL02 | 4 | 745 | 42 | 7.9 | 6 |
| 2025-12-12 | GSO-SQL02 | 8 | 745 | 37 | 21.4 | 11 |
| 2025-12-16 | GSO-SQL03 | 1 | 745 | 113 | 2.8 | 12 |
| 2025-12-17 | GSO-SQL03 | 2 | 745 | 62 | 2.9 | 38 |
| 2025-12-18 | GSO-SQL03 | 4 | 745 | 48 | 3 | 214 |
| 2025-12-19 | GSO-SQL03 | 8 | 745 | 46 | 3.1 | 390 |

## backup\_history\_2026-01-26\_to\_2026-02-08.csv

[Open the file](inputs/backup_history_2026-01-26_to_2026-02-08.csv) · CSV table, 17 KB

| server\_name | database\_name | backup\_type | is\_copy\_only | backup\_start\_date | backup\_finish\_date | backup\_size\_gb | compressed\_size\_gb | file\_count |
|---|---|---|---|---|---|---|---|---|
| GSO-SQL01 | HL\_Compliance | FULL | 0 | 2026-01-26 00:30:24 | 2026-01-26 00:39:32 | 183.8 | 50.9 | 8 |
| GSO-SQL01 | HL\_Core | FULL | 0 | 2026-01-26 00:39:36 | 2026-01-26 01:00:01 | 414.1 | 122.4 | 8 |
| GSO-SQL01 | HL\_Docs\_2026 | FULL | 0 | 2026-01-26 01:00:02 | 2026-01-26 01:03:08 | 60.3 | 55.0 | 8 |
| GSO-SQL01 | HL\_Identity | FULL | 0 | 2026-01-26 01:03:10 | 2026-01-26 01:03:46 | 11.9 | 4.6 | 8 |
| GSO-SQL01 | HL\_Parts | FULL | 0 | 2026-01-26 01:03:50 | 2026-01-26 01:15:29 | 236.3 | 62.4 | 8 |
| GSO-SQL01 | HL\_Sign | FULL | 0 | 2026-01-26 01:15:31 | 2026-01-26 01:19:05 | 72.7 | 25.2 | 8 |
| GSO-SQL01 | HL\_Audit | FULL | 0 | 2026-01-26 01:19:09 | 2026-01-26 01:32:07 | 259.2 | 63.4 | 8 |
| GSO-SQL01 | HL\_Docs\_2025 | FULL | 0 | 2026-01-26 01:32:08 | 2026-01-26 02:09:01 | 750.3 | 680.3 | 8 |
| GSO-SQL01 | HL\_Messaging | FULL | 0 | 2026-01-26 02:09:04 | 2026-01-26 02:11:05 | 40.1 | 13.4 | 8 |
| GSO-SQL01 | HL\_Report | FULL | 0 | 2026-01-26 02:11:09 | 2026-01-26 02:20:54 | 193.4 | 49.4 | 8 |
| GSO-SQL01 | HL\_T\_BlueRidge | FULL | 0 | 2026-01-26 02:20:55 | 2026-01-26 02:25:02 | 81.7 | 26.3 | 8 |
| GSO-SQL01 | HL\_T\_Catawba | FULL | 0 | 2026-01-26 02:25:04 | 2026-01-26 02:26:31 | 28.6 | 8.6 | 8 |
| GSO-SQL01 | HL\_T\_Sandhills | FULL | 0 | 2026-01-26 02:26:35 | 2026-01-26 02:29:30 | 57.1 | 17.8 | 8 |
| GSO-SQL01 | HL\_T\_Tidewater | FULL | 0 | 2026-01-26 02:29:33 | 2026-01-26 02:31:22 | 36.6 | 11.4 | 8 |
| GSO-SQL01 | HL\_Compliance | FULL | 0 | 2026-01-27 00:30:29 | 2026-01-27 00:39:47 | 184.0 | 50.9 | 8 |
| GSO-SQL01 | HL\_Core | FULL | 0 | 2026-01-27 00:39:49 | 2026-01-27 01:01:07 | 414.4 | 121.6 | 8 |
| GSO-SQL01 | HL\_Docs\_2026 | FULL | 0 | 2026-01-27 01:01:11 | 2026-01-27 01:04:23 | 62.4 | 56.9 | 8 |
| GSO-SQL01 | HL\_Identity | FULL | 0 | 2026-01-27 01:04:26 | 2026-01-27 01:05:02 | 11.9 | 4.6 | 8 |
| GSO-SQL01 | HL\_Parts | FULL | 0 | 2026-01-27 01:05:04 | 2026-01-27 01:17:06 | 236.4 | 61.9 | 8 |
| GSO-SQL01 | HL\_Sign | FULL | 0 | 2026-01-27 01:17:09 | 2026-01-27 01:20:48 | 72.8 | 25.1 | 8 |
| GSO-SQL01 | HL\_Audit | FULL | 0 | 2026-01-27 01:20:51 | 2026-01-27 01:34:03 | 259.6 | 63.4 | 8 |
| GSO-SQL01 | HL\_Docs\_2025 | FULL | 0 | 2026-01-27 01:34:05 | 2026-01-27 02:12:42 | 750.4 | 682.0 | 8 |
| GSO-SQL01 | HL\_Messaging | FULL | 0 | 2026-01-27 02:12:45 | 2026-01-27 02:14:47 | 40.2 | 13.4 | 8 |
| GSO-SQL01 | HL\_Report | FULL | 0 | 2026-01-27 02:14:50 | 2026-01-27 02:24:24 | 193.6 | 49.9 | 8 |
| GSO-SQL01 | HL\_T\_BlueRidge | FULL | 0 | 2026-01-27 02:24:27 | 2026-01-27 02:28:38 | 81.8 | 26.3 | 8 |
| GSO-SQL01 | HL\_T\_Catawba | FULL | 0 | 2026-01-27 02:28:41 | 2026-01-27 02:30:09 | 28.6 | 8.6 | 8 |
| GSO-SQL01 | HL\_T\_Sandhills | FULL | 0 | 2026-01-27 02:30:10 | 2026-01-27 02:33:07 | 57.2 | 17.9 | 8 |
| GSO-SQL01 | HL\_T\_Tidewater | FULL | 0 | 2026-01-27 02:33:10 | 2026-01-27 02:35:02 | 36.6 | 11.4 | 8 |
| GSO-SQL01 | HL\_Compliance | FULL | 0 | 2026-01-28 00:30:25 | 2026-01-28 00:39:41 | 184.2 | 51.4 | 8 |
| GSO-SQL01 | HL\_Core | FULL | 0 | 2026-01-28 00:39:43 | 2026-01-28 01:01:02 | 414.7 | 122.2 | 8 |
| GSO-SQL01 | HL\_Docs\_2026 | FULL | 0 | 2026-01-28 01:01:05 | 2026-01-28 01:04:22 | 64.5 | 58.9 | 8 |
| GSO-SQL01 | HL\_Identity | FULL | 0 | 2026-01-28 01:04:23 | 2026-01-28 01:04:59 | 11.9 | 4.6 | 8 |
| GSO-SQL01 | HL\_Parts | FULL | 0 | 2026-01-28 01:05:02 | 2026-01-28 01:16:47 | 236.5 | 62.2 | 8 |
| GSO-SQL01 | HL\_Sign | FULL | 0 | 2026-01-28 01:16:48 | 2026-01-28 01:20:29 | 72.9 | 25.2 | 8 |
| GSO-SQL01 | HL\_Audit | FULL | 0 | 2026-01-28 01:20:33 | 2026-01-28 01:33:28 | 260.0 | 63.5 | 8 |
| GSO-SQL01 | HL\_Docs\_2025 | FULL | 0 | 2026-01-28 01:33:32 | 2026-01-28 02:10:53 | 750.5 | 679.2 | 8 |
| GSO-SQL01 | HL\_Messaging | FULL | 0 | 2026-01-28 02:10:57 | 2026-01-28 02:12:57 | 40.3 | 13.4 | 8 |
| GSO-SQL01 | HL\_Report | FULL | 0 | 2026-01-28 02:13:00 | 2026-01-28 02:22:46 | 193.8 | 49.8 | 8 |
| GSO-SQL01 | HL\_T\_BlueRidge | FULL | 0 | 2026-01-28 02:22:49 | 2026-01-28 02:26:53 | 81.9 | 26.4 | 8 |
| GSO-SQL01 | HL\_T\_Catawba | FULL | 0 | 2026-01-28 02:26:55 | 2026-01-28 02:28:22 | 28.6 | 8.7 | 8 |
| GSO-SQL01 | HL\_T\_Sandhills | FULL | 0 | 2026-01-28 02:28:23 | 2026-01-28 02:31:13 | 57.3 | 17.9 | 8 |
| GSO-SQL01 | HL\_T\_Tidewater | FULL | 0 | 2026-01-28 02:31:14 | 2026-01-28 02:33:07 | 36.6 | 11.4 | 8 |
| GSO-SQL01 | HL\_Compliance | FULL | 0 | 2026-01-29 00:30:31 | 2026-01-29 00:39:52 | 184.3 | 51.0 | 8 |
| GSO-SQL01 | HL\_Core | FULL | 0 | 2026-01-29 00:39:53 | 2026-01-29 01:01:01 | 415.0 | 122.4 | 8 |
| GSO-SQL01 | HL\_Docs\_2026 | FULL | 0 | 2026-01-29 01:01:04 | 2026-01-29 01:04:24 | 66.7 | 60.5 | 8 |
| GSO-SQL01 | HL\_Identity | FULL | 0 | 2026-01-29 01:04:27 | 2026-01-29 01:05:03 | 11.9 | 4.6 | 8 |
| GSO-SQL01 | HL\_Parts | FULL | 0 | 2026-01-29 01:05:04 | 2026-01-29 01:16:45 | 236.7 | 62.4 | 8 |
| GSO-SQL01 | HL\_Sign | FULL | 0 | 2026-01-29 01:16:48 | 2026-01-29 01:20:23 | 73.0 | 25.2 | 8 |
| GSO-SQL01 | HL\_Audit | FULL | 0 | 2026-01-29 01:20:26 | 2026-01-29 01:33:22 | 260.3 | 63.7 | 8 |
| GSO-SQL01 | HL\_Docs\_2025 | FULL | 0 | 2026-01-29 01:33:23 | 2026-01-29 02:10:55 | 750.7 | 683.1 | 8 |
| GSO-SQL01 | HL\_Messaging | FULL | 0 | 2026-01-29 02:10:58 | 2026-01-29 02:13:00 | 40.3 | 13.5 | 8 |
| GSO-SQL01 | HL\_Report | FULL | 0 | 2026-01-29 02:13:01 | 2026-01-29 02:22:39 | 194.0 | 49.8 | 8 |
| GSO-SQL01 | HL\_T\_BlueRidge | FULL | 0 | 2026-01-29 02:22:42 | 2026-01-29 02:26:52 | 82.0 | 26.6 | 8 |
| GSO-SQL01 | HL\_T\_Catawba | FULL | 0 | 2026-01-29 02:26:55 | 2026-01-29 02:28:23 | 28.7 | 8.7 | 8 |
| GSO-SQL01 | HL\_T\_Sandhills | FULL | 0 | 2026-01-29 02:28:27 | 2026-01-29 02:31:20 | 57.3 | 18.0 | 8 |
| GSO-SQL01 | HL\_T\_Tidewater | FULL | 0 | 2026-01-29 02:31:23 | 2026-01-29 02:33:16 | 36.7 | 11.5 | 8 |
| GSO-SQL01 | HL\_Compliance | FULL | 0 | 2026-01-30 00:30:35 | 2026-01-30 00:39:53 | 184.5 | 51.4 | 8 |
| GSO-SQL01 | HL\_Core | FULL | 0 | 2026-01-30 00:39:55 | 2026-01-30 01:00:17 | 415.3 | 121.6 | 8 |
| GSO-SQL01 | HL\_Docs\_2026 | FULL | 0 | 2026-01-30 01:00:20 | 2026-01-30 01:03:50 | 68.8 | 62.2 | 8 |

… (155 more rows in the original file)

## current\_backup\_jobs.sql

[Open the file](inputs/current_backup_jobs.sql) · SQL code, 6 KB

```
/* ---------------------------------------------------------------------
   HangarLog backup jobs now in production
   Scripted 2/9/2026 from GSO-SQL01. Jobs 1 and 2 exist on all three nodes
   and exit unless the node is primary. Job 3 exists on GSO-SQL03 only.

   2019-08-11  JR   first version (SQL01 standalone)
   2021-10-02  CM   availability group; primary check added
   2024-03-09  CM   Tier 3 on Sundays only
   --------------------------------------------------------------------- */

-- Run log, already present in DBAUtil on each node:
--   dbo.JobLog (JobLogID int identity, NodeName sysname, JobName sysname,
--               DatabaseName sysname null, StartedAt datetime2(0),
--               FinishedAt datetime2(0) null, Result varchar(20) null,
--               Detail nvarchar(2000) null)

USE DBAUtil;
GO
CREATE OR ALTER PROCEDURE dbo.usp_NightlyFull
AS
BEGIN
    SET NOCOUNT ON;

    IF ISNULL(sys.fn_hadr_is_primary_replica(N'HL_Core'), 0) <> 1
        RETURN;

    DECLARE @db sysname, @dir nvarchar(400), @stamp char(15),
            @sql nvarchar(max), @i int, @id int;

    -- Technicians can look at cards but cannot sign off from here on
    EXEC HL_Core.app.SetServiceMode @Mode = N'READONLY', @Reason = N'Nightly backup';

    BEGIN TRY
        DECLARE c CURSOR LOCAL FAST_FORWARD FOR
            SELECT d.name
            FROM sys.databases AS d
            LEFT JOIN dbo.Tier3List AS t ON t.DatabaseName = d.name
            WHERE d.replica_id IS NOT NULL
              AND (t.DatabaseName IS NULL OR DATENAME(weekday, GETDATE()) = N'Sunday')
            ORDER BY CASE WHEN t.DatabaseName IS NULL THEN 0 ELSE 1 END, d.name;
        OPEN c;
        FETCH NEXT FROM c INTO @db;
        WHILE @@FETCH_STATUS = 0
        BEGIN
            SET @dir   = N'\\GSO-BK01\sqlbackup\HLAG01\' + @db + N'\FULL';
            SET @stamp = FORMAT(GETDATE(), 'yyyyMMdd_HHmmss');
            EXEC master.dbo.xp_create_subdir @dir;

            SET @sql = N'BACKUP DATABASE ' + QUOTENAME(@db) + N' TO ';
            SET @i = 1;
            WHILE @i <= 8
            BEGIN
                SET @sql += CASE WHEN @i > 1 THEN N', ' ELSE N'' END
                          + N'DISK = N''' + @dir + N'\' + @db + N'_FULL_' + @stamp + N'_'
                          + @@SERVERNAME + N'_' + CAST(@i AS nvarchar(2)) + N'of8.bak''';
                SET @i += 1;
            END;
            SET @sql += N' WITH COMPRESSION, CHECKSUM, INIT, STATS = 10;';

            INSERT dbo.JobLog (NodeName, JobName, DatabaseName, StartedAt)
            VALUES (@@SERVERNAME, N'HL Nightly Full Backup', @db, SYSDATETIME());
            SET @id = SCOPE_IDENTITY();

            EXEC sys.sp_executesql @sql;

            UPDATE dbo.JobLog SET FinishedAt = SYSDATETIME(), Result = 'OK'
            WHERE JobLogID = @id;

            FETCH NEXT FROM c INTO @db;
        END;
        CLOSE c; DEALLOCATE c;
    END TRY
    BEGIN CATCH
        UPDATE dbo.JobLog SET FinishedAt = SYSDATETIME(), Result = 'FAILED', Detail = ERROR_MESSAGE()
        WHERE JobLogID = @id;
        EXEC HL_Core.app.SetServiceMode @Mode = N'NORMAL', @Reason = N'Nightly backup failed';
        THROW;
    END CATCH;

    EXEC HL_Core.app.SetServiceMode @Mode = N'NORMAL', @Reason = N'Nightly backup done';
END;
GO

CREATE OR ALTER PROCEDURE dbo.usp_LogBackup15
AS
BEGIN
    SET NOCOUNT ON;
    IF ISNULL(sys.fn_hadr_is_primary_replica(N'HL_Core'), 0) <> 1 RETURN;
    IF EXISTS (SELECT 1 FROM HL_Core.app.ServiceMode WHERE CurrentMode = N'READONLY') RETURN;

    DECLARE @db sysname, @dir nvarchar(400), @file nvarchar(600);
    DECLARE c CURSOR LOCAL FAST_FORWARD FOR
        SELECT name FROM sys.databases
        WHERE replica_id IS NOT NULL AND recovery_model_desc = N'FULL';
    OPEN c;
    FETCH NEXT FROM c INTO @db;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        SET @dir  = N'\\GSO-BK01\sqlbackup\HLAG01\' + @db + N'\LOG';
        SET @file = @dir + N'\' + @db + N'_LOG_' + FORMAT(GETDATE(), 'yyyyMMdd_HHmmss')
                  + N'_' + @@SERVERNAME + N'_1of1.trn';
        EXEC master.dbo.xp_create_subdir @dir;
        BACKUP LOG @db TO DISK = @file WITH COMPRESSION, CHECKSUM, INIT;
        FETCH NEXT FROM c INTO @db;
    END;
    CLOSE c; DEALLOCATE c;
END;
GO

USE msdb;
GO
-- 1. Nightly full
EXEC dbo.sp_add_job @job_name = N'HL Nightly Full Backup', @enabled = 1,
     @owner_login_name = N'sa', @notify_level_email = 2,
     @notify_email_operator_name = N'DBA On Call';
EXEC dbo.sp_add_jobstep @job_name = N'HL Nightly Full Backup', @step_name = N'Run',
     @subsystem = N'TSQL', @database_name = N'DBAUtil',
     @command = N'EXEC dbo.usp_NightlyFull;';
EXEC dbo.sp_add_jobschedule @job_name = N'HL Nightly Full Backup', @name = N'Daily 0030',
     @freq_type = 4, @freq_interval = 1, @active_start_time = 3000;
EXEC dbo.sp_add_jobserver @job_name = N'HL Nightly Full Backup';
GO
-- 2. Log backups
EXEC dbo.sp_add_job @job_name = N'HL Log Backup 15 Min', @enabled = 1,
     @owner_login_name = N'sa', @notify_level_email = 2,
     @notify_email_operator_name = N'DBA On Call';
EXEC dbo.sp_add_jobstep @job_name = N'HL Log Backup 15 Min', @step_name = N'Run',
     @subsystem = N'TSQL', @database_name = N'DBAUtil',
     @command = N'EXEC dbo.usp_LogBackup15;';
EXEC dbo.sp_add_jobschedule @job_name = N'HL Log Backup 15 Min', @name = N'Every 15 min',
     @freq_type = 4, @freq_interval = 1, @freq_subday_type = 4, @freq_subday_interval = 15,
     @active_start_time = 0;
EXEC dbo.sp_add_jobserver @job_name = N'HL Log Backup 15 Min';
GO
-- 3. Training copy, GSO-SQL03 only
IF @@SERVERNAME = N'GSO-SQL03'
BEGIN
    EXEC dbo.sp_add_job @job_name = N'HL Training Weekly Full', @enabled = 1,
         @owner_login_name = N'sa', @notify_level_email = 2,
         @notify_email_operator_name = N'DBA On Call';
    EXEC dbo.sp_add_jobstep @job_name = N'HL Training Weekly Full', @step_name = N'Run',
         @subsystem = N'TSQL', @database_name = N'master',
         @command = N'DECLARE @f nvarchar(400) = N''\\GSO-BK01\sqlbackup\GSO-SQL03\HL_Training\FULL\HL_Training_FULL_''
    + FORMAT(GETDATE(), ''yyyyMMdd_HHmmss'') + N''_GSO-SQL03_1of1.bak'';
BACKUP DATABASE HL_Training TO DISK = @f WITH COMPRESSION, CHECKSUM, INIT;';
    EXEC dbo.sp_add_jobschedule @job_name = N'HL Training Weekly Full', @name = N'Sunday 0300',
         @freq_type = 8, @freq_interval = 1, @freq_recurrence_factor = 1, @active_start_time = 30000;
    EXEC dbo.sp_add_jobserver @job_name = N'HL Training Weekly Full';
END;
GO
```

## read\_sessions\_hourly\_2026-01-12\_to\_2026-02-08.csv

[Open the file](inputs/read_sessions_hourly_2026-01-12_to_2026-02-08.csv) · CSV table, 100 KB

| hour\_start | node | role | listener\_ro\_sessions\_avg | listener\_ro\_sessions\_peak | cpu\_pct\_avg | data\_read\_mb\_s\_avg |
|---|---|---|---|---|---|---|
| 2026-01-12 00:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 43.0 | 257 |
| 2026-01-12 00:00 | GSO-SQL02 | SECONDARY | 1005 | 1117 | 72.0 | 158 |
| 2026-01-12 00:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 4.7 | 13 |
| 2026-01-12 01:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 55.4 | 429 |
| 2026-01-12 01:00 | GSO-SQL02 | SECONDARY | 959 | 1108 | 70.0 | 149 |
| 2026-01-12 01:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 4.0 | 7 |
| 2026-01-12 02:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 43.9 | 300 |
| 2026-01-12 02:00 | GSO-SQL02 | SECONDARY | 882 | 1041 | 64.0 | 141 |
| 2026-01-12 02:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 4.9 | 13 |
| 2026-01-12 03:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 27.6 | 84 |
| 2026-01-12 03:00 | GSO-SQL02 | SECONDARY | 820 | 926 | 58.6 | 134 |
| 2026-01-12 03:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 4.6 | 8 |
| 2026-01-12 04:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 25.6 | 83 |
| 2026-01-12 04:00 | GSO-SQL02 | SECONDARY | 689 | 770 | 51.5 | 123 |
| 2026-01-12 04:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 22.6 | 97 |
| 2026-01-12 05:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 22.1 | 65 |
| 2026-01-12 05:00 | GSO-SQL02 | SECONDARY | 482 | 561 | 38.5 | 87 |
| 2026-01-12 05:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 28.2 | 130 |
| 2026-01-12 06:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 21.2 | 61 |
| 2026-01-12 06:00 | GSO-SQL02 | SECONDARY | 396 | 461 | 32.3 | 83 |
| 2026-01-12 06:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 4.4 | 9 |
| 2026-01-12 07:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 23.2 | 70 |
| 2026-01-12 07:00 | GSO-SQL02 | SECONDARY | 520 | 587 | 40.5 | 99 |
| 2026-01-12 07:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 3.2 | 7 |
| 2026-01-12 08:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 24.2 | 74 |
| 2026-01-12 08:00 | GSO-SQL02 | SECONDARY | 597 | 697 | 44.0 | 104 |
| 2026-01-12 08:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 4.6 | 5 |
| 2026-01-12 09:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 28.5 | 73 |
| 2026-01-12 09:00 | GSO-SQL02 | SECONDARY | 702 | 781 | 50.5 | 119 |
| 2026-01-12 09:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 4.2 | 6 |
| 2026-01-12 10:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 26.6 | 78 |
| 2026-01-12 10:00 | GSO-SQL02 | SECONDARY | 742 | 842 | 52.4 | 119 |
| 2026-01-12 10:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 5.4 | 14 |
| 2026-01-12 11:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 24.6 | 88 |
| 2026-01-12 11:00 | GSO-SQL02 | SECONDARY | 697 | 793 | 49.7 | 121 |
| 2026-01-12 11:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 5.2 | 10 |
| 2026-01-12 12:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 23.6 | 68 |
| 2026-01-12 12:00 | GSO-SQL02 | SECONDARY | 640 | 749 | 45.4 | 105 |
| 2026-01-12 12:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 4.0 | 6 |
| 2026-01-12 13:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 27.7 | 87 |
| 2026-01-12 13:00 | GSO-SQL02 | SECONDARY | 645 | 761 | 49.6 | 117 |
| 2026-01-12 13:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 5.1 | 8 |
| 2026-01-12 14:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 25.8 | 90 |
| 2026-01-12 14:00 | GSO-SQL02 | SECONDARY | 732 | 827 | 54.2 | 122 |
| 2026-01-12 14:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 3.3 | 11 |
| 2026-01-12 15:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 25.5 | 87 |
| 2026-01-12 15:00 | GSO-SQL02 | SECONDARY | 676 | 769 | 49.4 | 121 |
| 2026-01-12 15:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 4.3 | 5 |
| 2026-01-12 16:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 23.2 | 66 |
| 2026-01-12 16:00 | GSO-SQL02 | SECONDARY | 610 | 673 | 45.5 | 103 |
| 2026-01-12 16:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 3.9 | 7 |
| 2026-01-12 17:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 20.4 | 61 |
| 2026-01-12 17:00 | GSO-SQL02 | SECONDARY | 464 | 539 | 33.6 | 80 |
| 2026-01-12 17:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 3.1 | 11 |
| 2026-01-12 18:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 21.0 | 66 |
| 2026-01-12 18:00 | GSO-SQL02 | SECONDARY | 400 | 475 | 32.7 | 70 |
| 2026-01-12 18:00 | GSO-SQL03 | SECONDARY | 0 | 0 | 3.3 | 7 |
| 2026-01-12 19:00 | GSO-SQL01 | PRIMARY | 0 | 0 | 23.9 | 65 |
| 2026-01-12 19:00 | GSO-SQL02 | SECONDARY | 516 | 585 | 37.1 | 95 |

… (1,957 more rows in the original file)
