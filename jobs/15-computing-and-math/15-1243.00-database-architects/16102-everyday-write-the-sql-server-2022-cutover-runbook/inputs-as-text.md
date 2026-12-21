# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## App\_connections\_and\_tests.xlsx

[Open the file](inputs/App_connections_and_tests.xlsx) · Excel workbook, 8 KB

**Sheet: Connections**

| # | application | runs on | databases | login | driver | server name used | where it is set | stop order | start order | smoke test | tester |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | OrderDesk application | SPC-APP11, SPC-APP12 | OrderDesk, PriceBook | SHAWMUT\\svc-orderdesk | .NET SqlClient | orderdb.shawmutprovision.com | web.config | 3 | 3 | Enter, price and save a 10-line order for test customer 990001. Confirmation email arrives. | Melissa Morrison |
| 2 | Customer portal | SPC-WEB05, SPC-WEB06 (DMZ) | OrderDesk, PriceBook | SHAWMUT\\svc-portal, portal\_ro | .NET SqlClient | orderdb.shawmutprovision.com | web.config | 1 | 8 | Log in as test customer, search "romaine", submit a cart | Melissa Morrison |
| 3 | AR and credit module | SPC-APP11 | OrderDesk | SHAWMUT\\svc-orderdesk | .NET SqlClient | orderdb.shawmutprovision.com | web.config, with #1 | 3 | 3 | Post a \$1.00 test payment and see it in GLBridge. Open aging for 990001. | Linda King |
| 4 | DockWMS server | SPC-WMS01 | DockWMS | wms\_app | ODBC Driver 17 | SPC-SQL04 | System DSN "WMSPROD" | 5 | 2 | Release a test wave in the TEST zone. Check a row lands in the CDC change table. | Justin Hudson |
| 5 | RF handheld gateway | SPC-WMS02 | DockWMS | wms\_rf | SQL Native Client 11 | SPC-SQL04 | D:\\RFGate\\gateway.ini, Server= | 4 | 4 | Scan and confirm one pick on a spare handheld | Justin Hudson |
| 6 | RouteTrack | SPC-APP14 | RouteTrack | SHAWMUT\\svc-routetrack | .NET SqlClient | orderdb.shawmutprovision.com | appsettings.json | 6 | 5 | Open Monday's routes, print one manifest with distances | Justin Hudson |
| 7 | Driver app sync | SPC-APP14 | RouteTrack | SHAWMUT\\svc-routetrack | .NET SqlClient | orderdb.shawmutprovision.com | appsettings.json, with #6 | 2 | 6 | Sync one test phone | Justin Hudson |
| 8 | EDI worker and AS2 | SPC-EDI01 | EDIHub, OrderDesk | SHAWMUT\\svc-ediworker, edi\_as2 | .NET SqlClient | orderdb.shawmutprovision.com | worker.config | 7 | 7 | Drop the test 850 in the inbox, see the order in OrderDesk, send the 855 to the test partner | Joe Yoshida |
| 9 | PriceBook admin | SPC-APP12 | PriceBook | SHAWMUT\\svc-pricebook | .NET SqlClient | orderdb.shawmutprovision.com | web.config | 3 | 3 | Open contract 44-0172, change nothing, save | Melissa Morrison |
| 10 | Reporting Services | SPC-RPT01 | ReportStage, OrderDesk | SHAWMUT\\svc-ssrs | .NET SqlClient | SPC-SQL04 | Shared data sources "OrderDesk\_Prod" and "ReportStage\_Prod", in Report Manager | 8 | 9 | Run "Daily Fill Rate" for Friday | Justin Hudson |
| 11 | Linked server LS\_ORDERS on SPC-SQL07 | SPC-SQL07 | OrderDesk | lnk\_finance | Linked server | SPC-SQL04 | On SPC-SQL07 (DBA team) |   |   | SELECT TOP 1 from LS\_ORDERS.OrderDesk.dbo.Customer | Arjun Murray |
| 12 | Linked server LS\_SQL04 on SPC-DW02 | SPC-DW02 | DockWMS (CDC), OrderDesk | lnk\_dw, SHAWMUT\\svc-dwextract | Linked server | SPC-SQL04 | On SPC-DW02 (DBA team). Keep the linked server name, the extract code uses it. |   |   | Run the extract check proc, dbo.usp\_TestSourceLink | Arjun Murray |
| 13 | Power BI gateway | SPC-RPT02 | ReportStage | pbi\_gateway | .NET SqlClient | orderdb.shawmutprovision.com | Gateway data source | 8 | 9 | Refresh "Warehouse Daily" once | Justin Hudson |
| 14 | SQL monitoring | SPC-MON01 | all | SHAWMUT\\svc-sqlmonitor | .NET SqlClient | SPC-SQL04 and SPC-SQL11 | Both servers are already registered |   |   | SQL11 shows green | Arjun Murray |

**Sheet: People**

| name | role | part on the night | phone |
|---|---|---|---|
| Carmen Thibodeaux | Director, Data Platform | Calls go or no-go | 617-555-0141 |
| Arjun Murray | Senior DBA | Runs the scripts, on site | 617-555-0148 |
| Darnell Daniels | Infrastructure manager | DNS, server and storage, on site | 617-555-0163 |
| Justin Hudson | Application support lead | Stops, starts and tests applications, on site | 617-555-0127 |
| Tammy Drummond | VP, Distribution Operations | Operations say on go or no-go, by phone | 617-555-0110 |
| Melissa Morrison | Order desk manager | Tester, remote from 01:30 | 617-555-0119 |
| Linda King | AR manager | Tester, remote from 01:30 | 617-555-0132 |
| Joe Yoshida | EDI coordinator | Tester, remote from 01:30 | 617-555-0155 |
| Debra Mills | Change manager | Gets the status emails, on call | 617-555-0104 |

## DB-STD-07\_Upgrades\_and\_server\_moves.docx

[Open the file](inputs/DB-STD-07_Upgrades_and_server_moves.docx) · Word document, 40 KB

#### 1. When it applies

Any change of SQL Server major version, and any move of production databases to another server. Cumulative updates follow DB-STD-04.

#### 2. The runbook

One Word document, attached to the change record. It contains:

- change number, servers, databases, window and a one-paragraph description of the method

- the people on the night, what each does, and phone numbers

- work to be finished before the window, with owner and date

- the cutover steps, numbered, each with owner, planned start, duration, planned end, the script or action, and how to tell it worked

- the go / no-go point: who calls it, what must be true, the planned time and the latest time

- the rollback steps, in the same form as the cutover steps

- the checks for the first five business days

Scripts are separate .sql files, numbered in the order they run and named in the step that uses them. They say at the top which server they run on. They stop on error and can be run again without harm where that is possible. Passwords are never in a script or the runbook; write where in the vault to find them.

#### 3. Timing and the latest go / no-go

- Durations come from the last full rehearsal. Leave out time lost to a fault that has since been dealt with, and say so.

- Latest go / no-go = end of window, less the rehearsed rollback (through to the last overnight job rerun), less 30 minutes held in reserve.

- Go / no-go is called by the Director, Data Platform, with Distribution Operations and the application support lead.

- Go requires: every database ONLINE and clean in CHECKDB; every smoke test passed, or a failure accepted by its owner; and no key transaction with a p95 more than 20% above the old server.

- Status emails go to the change manager at start, at go / no-go and at close.

#### 4. Instance settings on the new server

| Setting                                                            | Standard                                                                                                                                                                |
|--------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| max server memory                                                  | Physical RAM less the greater of 16 GB or 10%, rounded down to a whole GB                                                                                               |
| max degree of parallelism                                          | 8 on servers with 8 or more cores per NUMA node                                                                                                                         |
| cost threshold for parallelism                                     | 50                                                                                                                                                                      |
| optimize for ad hoc workloads                                      | 1                                                                                                                                                                       |
| backup compression default, backup checksum default                | 1 and 1                                                                                                                                                                 |
| remote admin connections                                           | 1                                                                                                                                                                       |
| xp_cmdshell, Ole Automation Procedures, Ad Hoc Distributed Queries | 0                                                                                                                                                                       |
| CLR                                                                | Enabled only where a database uses it. clr strict security stays on; unsigned assemblies are trusted one by one by hash.                                                |
| tempdb                                                             | 8 equal data files that together take 80% of the tempdb drive, and one log file that takes 10%. Fixed growth 1 GB.                                                      |
| Trace flags                                                        | Review the old list. Carry over those that still do something for the databases being moved. Drop those that do nothing on the new version. Record the reason for each. |
| Error logs kept                                                    | 30                                                                                                                                                                      |
| Database Mail, operator, alerts                                    | As on the old server                                                                                                                                                    |

#### 5. Database settings after the move

- Owner sa. PAGE_VERIFY CHECKSUM. AUTO_CLOSE and AUTO_SHRINK off. TRUSTWORTHY off. Target recovery time 60 seconds.

- File growth fixed: 1 GB for data files, 512 MB for logs.

- Compatibility level stays where it was for at least 14 days. Raising it is a separate change, made from a Query Store baseline.

- Query Store on for every production database from the first minute: READ_WRITE, 4,096 MB, capture mode AUTO.

- Row versioning, CDC, Service Broker, full-text and encryption as on the old server.

#### 6. Logins, linked servers and jobs

- Enabled logins move with the same SID and password. Disabled logins do not move. System logins are not scripted.

- Application logins do not hold sysadmin. An application login that has it on the old server moves without it, as db_owner of its own database.

- Linked servers move only if something uses them.

- Enabled business jobs move, owned by sa and created disabled. Disabled jobs do not move. Maintenance jobs are not copied; the standard set is already part of every new build.

- Overnight business jobs whose start time falls between job shutdown and reopening are run by hand before users return.

#### 7. Opening, and afterwards

- On go, a full backup of every moved database starts on the new server. It must be running before users return, and need not be finished. Log backups start within 15 minutes.

- The old server stays powered on and locked for 14 days, then goes to decommissioning under DB-STD-11.

- For five business days, compare the key transactions and the Query Store regressed queries report with the baseline each morning.

#### Revision history

| Rev | Date              | Change                                                        |
|-----|-------------------|---------------------------------------------------------------|
| 3   | May 14, 2023      | Query Store made mandatory                                    |
| 4   | September 9, 2024 | CLR by hash, TRUSTWORTHY off                                  |
| 5   | February 2, 2026  | 30-minute reserve added to go / no-go; tempdb sizing by drive |

## DMA\_assessment\_SPC-SQL04.csv

[Open the file](inputs/DMA_assessment_SPC-SQL04.csv) · CSV table, 4 KB

| Server | Database | SizeMB | SourceVersion | CompatibilityLevel | TargetPlatform | ChangeCategory | Title | Impact | Recommendation | ImpactedObjects | AssessmentDate |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SPC-SQL04 | RouteTrack | 358400 | SQL Server 2016 | 130 | SQL Server 2022 | BreakingChange | CLR assemblies marked as SAFE or EXTERNAL\_ACCESS are considered UNSAFE | Beginning with SQL Server 2017, clr strict security is on by default and unsigned assemblies do not load. | Sign the assembly, or add it to the trusted list with sys.sp\_add\_trusted\_assembly. | Assembly \[RouteGeo\]; Assembly \[HaversineCalc\] | 2026-06-03 |
| SPC-SQL04 | EDIHub | 176128 | SQL Server 2016 | 120 | SQL Server 2022 | BreakingChange | CLR assemblies marked as SAFE or EXTERNAL\_ACCESS are considered UNSAFE | Beginning with SQL Server 2017, clr strict security is on by default and unsigned assemblies do not load. | Sign the assembly, or add it to the trusted list with sys.sp\_add\_trusted\_assembly. | Assembly \[Shawmut.EdiX12\] | 2026-06-03 |
| SPC-SQL04 | DockWMS | 573440 | SQL Server 2016 | 110 | SQL Server 2022 | BehaviorChange | Changes to implicit conversion between datetime and datetime2 at compatibility level 130 and above | Comparisons of datetime with datetime2 can return different rows. | Test the listed objects before raising the compatibility level. | dbo.usp\_WaveRelease; dbo.usp\_CycleCountClose; dbo.vw\_OpenReceipts | 2026-06-03 |
| SPC-SQL04 | EDIHub | 176128 | SQL Server 2016 | 120 | SQL Server 2022 | BehaviorChange | Changes to implicit conversion between datetime and datetime2 at compatibility level 130 and above | Comparisons of datetime with datetime2 can return different rows. | Test the listed objects before raising the compatibility level. | dbo.usp\_AckMatch | 2026-06-03 |
| SPC-SQL04 | DockWMS | 573440 | SQL Server 2016 | 110 | SQL Server 2022 | BehaviorChange | New cardinality estimator at compatibility level 120 and above | Plans can change for complex queries. | Collect a Query Store baseline before raising the compatibility level. | Database | 2026-06-03 |
| SPC-SQL04 | PriceBook | 103424 | SQL Server 2016 | 130 | SQL Server 2022 | BehaviorChange | Full-Text Search catalogs are upgraded on restore | Catalog is imported, rebuilt or reset according to the server full-text upgrade option. | Choose the upgrade option before restoring. Import is the default. | Full-text catalog \[ItemSearch\] | 2026-06-03 |
| SPC-SQL04 | OrderDesk | 1433600 | SQL Server 2016 | 130 | SQL Server 2022 | Deprecated | Deprecated data types TEXT, IMAGE or NTEXT | Still supported in SQL Server 2022. To be removed in a future version. | Use varchar(max), nvarchar(max) or varbinary(max). | dbo.CustomerNote.NoteText; dbo.OrderComment.Body; dbo.ClaimPhoto.Img | 2026-06-03 |
| SPC-SQL04 | DockWMS | 573440 | SQL Server 2016 | 110 | SQL Server 2022 | Deprecated | SET ROWCOUNT used with INSERT, UPDATE or DELETE | Still supported in SQL Server 2022. To be changed in a future version. | Use TOP. | dbo.usp\_PurgeScanLog; dbo.usp\_PurgeTaskHist | 2026-06-03 |
| SPC-SQL04 | DockWMS | 573440 | SQL Server 2016 | 110 | SQL Server 2022 | Deprecated | Deprecated data types TEXT, IMAGE or NTEXT | Still supported in SQL Server 2022. To be removed in a future version. | Use varchar(max), nvarchar(max) or varbinary(max). | dbo.VendorMsg.MsgBody | 2026-06-03 |
| SPC-SQL04 | OrderDesk | 1433600 | SQL Server 2016 | 130 | SQL Server 2022 | Information | ORDER BY specifies integer ordinal | Ordering by position is fragile if the select list changes. | Use column names. | dbo.usp\_TopCustomers; dbo.usp\_SalesByRep; dbo.usp\_FillRate | 2026-06-03 |
| SPC-SQL04 | OrderDesk | 1433600 | SQL Server 2016 | 130 | SQL Server 2022 | Information | Unqualified join(s) detected | A missing join predicate can return too many rows. | Check that the join is intended. | dbo.usp\_PromoGrid | 2026-06-03 |
| SPC-SQL04 | ReportStage | 733184 | SQL Server 2016 | 130 | SQL Server 2022 | Information | No issues found |   |   |   | 2026-06-03 |

## Rehearsal\_2\_log.xlsx

[Open the file](inputs/Rehearsal_2_log.xlsx) · Excel workbook, 10 KB

**Sheet: Rehearsal 2**

| Rehearsal 2, SPC-SQL04 to SPC-SQL11, Sat June 27, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Start 18:00 was only for rehearsal. Both faults are understood and neither should come up again. Plan on the other times as they stand. |   |   |   |   |   |   |
| step | start | end | minutes | what | who | notes |
| P1 | 2026-06-26 21:00 | 2026-06-27 00:52 | 232 | Regular Friday full backup job on SQL04 (nothing special done) | Agent | \\\\spc-bkp02\\sql04\\SPC-SQL04\\&lt;db&gt;\\FULL\\. OrderDesk is 4 stripes (...\_1.bak to \_4.bak), the rest single files. |
| P2 | 2026-06-27 01:00 | 2026-06-27 07:40 | 400 | Restore the 6 fulls on SQL11, NORECOVERY, files moved per build sheet | Arjun | TDE cert has to be on SQL11 first. DBAdmin is not moved. |
| P3 | 2026-06-27 14:00 | 2026-06-27 14:38 | 38 | Differential of the 5 FULL-recovery databases on SQL04 | Arjun | Based on the Friday full, so they go straight on top of P2 |
| P4 | 2026-06-27 14:40 | 2026-06-27 15:25 | 45 | Restore those differentials, NORECOVERY | Arjun |   |
| P5 | 2026-06-27 17:30 | 2026-06-27 17:42 | 12 | Restore log backups taken since the differential, NORECOVERY | Arjun | From ...\\&lt;db&gt;\\LOG\\, every 15 min |
| 1 | 2026-06-27 18:00 | 2026-06-27 18:20 | 20 | Maintenance page up, stop applications and services in order | Justin |   |
| 2 | 2026-06-27 18:20 | 2026-06-27 18:30 | 10 | Disable Agent jobs on SQL04, check no sessions left | Arjun | Jobs already running are left to finish; log backup job was the last |
| 3a | 2026-06-27 18:30 | 2026-06-27 18:42 | 12 | Last log backup, 5 databases | Arjun | Ordinary log backup today because production was live. On the night it is the tail, WITH NORECOVERY, which also locks SQL04. |
| 3b | 2026-06-27 18:30 | 2026-06-27 18:55 | 25 | ReportStage: last differential | Arjun | SIMPLE recovery, so no log. Runs beside 3a. On the night set it READ\_ONLY first. |
| 4a | 2026-06-27 18:42 | 2026-06-27 18:52 | 10 | Restore remaining logs and the last log, 5 databases | Arjun |   |
| 4b | 2026-06-27 18:55 | 2026-06-27 19:20 | 25 | ReportStage: restore the differential | Arjun |   |
| 5 | 2026-06-27 19:20 | 2026-06-27 19:28 | 8 | Recover all 6 (this is where they upgrade to 2022) | Arjun | DockWMS WITH KEEP\_CDC. PriceBook full-text catalog imported, no rebuild. |
| 6 | 2026-06-27 19:28 | 2026-06-27 19:48 | 20 | Database settings, owners, CDC jobs, Broker, logins check | Arjun | All typed or clicked by hand. Needs to be scripts. wms\_app was db\_owner in DockWMS and no sysadmin, and xp\_cmdshell was off: nothing complained. |
| F1 | 2026-06-27 19:48 | 2026-06-27 20:13 | 25 | FAULT: RouteTrack and EDIHub assemblies would not load (clr strict security) | Arjun | Fixed with sp\_add\_trusted\_assembly, all three. Left strict security on and TRUSTWORTHY off; 850 parse and 810 write both ran. Should be done before the night. |
| 7 | 2026-06-27 20:13 | 2026-06-27 23:20 | 187 | CHECKDB, two streams | Arjun | Stream A: OrderDesk 2h35, EDIHub 20 min, PriceBook 12 min. Stream B: DockWMS 1h05, ReportStage 1h20, RouteTrack 40 min. Clean. |
| 8 | 2026-06-27 23:20 | 2026-06-28 00:30 | 70 | Update all statistics, two streams (IndexOptimize, stats only) | Arjun |   |
| 9 | 2026-06-28 00:30 | 2026-06-28 00:45 | 15 | DNS alias to SQL11, change the hard-coded connections | Darnell, Justin | Test alias used today. Same work. |
| 10 | 2026-06-28 00:45 | 2026-06-28 01:00 | 15 | Start services in order | Justin |   |
| 11 | 2026-06-28 01:00 | 2026-06-28 01:32 | 32 | Smoke tests, first part | Justin + testers |   |
| F2 | 2026-06-28 01:32 | 2026-06-28 01:52 | 20 | FAULT: AR posting failed, LS\_FINANCE could not find provider SQLNCLI11 | Arjun | It does not come with 2022. Recreated LS\_FINANCE, LS\_DW and LS\_ROUTING on MSOLEDBSQL. LS\_AS400 was fine. |
| 11 | 2026-06-28 01:52 | 2026-06-28 02:10 | 18 | Smoke tests, the rest | Justin + testers | All passed |
| 12 | 2026-06-28 02:10 | 2026-06-28 02:50 | 40 | Run the four overnight jobs that were missed, one after the other | Arjun | Full backup of SQL11 started at 02:10 alongside, ended 05:48 |

**Sheet: Rollback test**

| Rollback test, Sun June 28, 2026, on SPC-SQL04T (clone of SQL04) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Only good until users are let in on SQL11. A 2022 database cannot be restored to 2016. |   |   |   |   |   |   |
| step | start | end | minutes | what | who | notes |
| R1 | 2026-06-28 11:00 | 2026-06-28 11:10 | 10 | Maintenance page back, stop applications | Justin |   |
| R2 | 2026-06-28 11:10 | 2026-06-28 11:15 | 5 | Recover the 5 databases on the old server (RESTORE DATABASE ... WITH RECOVERY), ReportStage back to READ\_WRITE | Arjun | Nothing to copy back. Checked Broker and CDC were both on afterwards. |
| R3 | 2026-06-28 11:15 | 2026-06-28 11:30 | 15 | DNS alias and hard-coded connections back | Darnell, Justin |   |
| R4 | 2026-06-28 11:30 | 2026-06-28 11:45 | 15 | Enable jobs on the old server, start services in order | Arjun, Justin |   |
| R5 | 2026-06-28 11:45 | 2026-06-28 12:05 | 20 | Short smoke test | Justin + testers |   |
| R6 | 2026-06-28 12:05 | 2026-06-28 12:45 | 40 | Run the missed overnight jobs on the old server | Arjun | Same four |

**Sheet: Timings**

| Key transaction timings |   |   |   |   |   |
|---|---|---|---|---|---|
| SQL04 figures are Query Store / monitoring for June 1-28. SQL11 figures are from rehearsal 2 replay, same compatibility levels. |   |   |   |   |   |
| key transaction | database | SQL04 June avg ms | SQL04 June p95 ms | SQL11 rehearsal 2 avg ms | SQL11 rehearsal 2 p95 ms |
| Save order (50 lines) | OrderDesk | 640 | 1910 | 290 | 710 |
| Open customer order guide | OrderDesk | 410 | 1240 | 180 | 460 |
| Credit check | OrderDesk | 95 | 260 | 52 | 130 |
| Portal: submit cart | OrderDesk | 720 | 2150 | 330 | 820 |
| AR aging, one customer | OrderDesk | 310 | 880 | 165 | 400 |
| Contract price lookup | PriceBook | 38 | 120 | 21 | 60 |
| Item search | PriceBook | 145 | 390 | 160 | 425 |
| Pick wave release | DockWMS | 5200 | 11800 | 2900 | 6100 |
| RF: confirm pick | DockWMS | 44 | 135 | 27 | 70 |
| Receive PO line | DockWMS | 88 | 240 | 55 | 140 |
| Route manifest | RouteTrack | 1350 | 3600 | 690 | 1650 |
| Parse inbound 850 | EDIHub | 210 | 560 | 130 | 310 |

## SPC-SQL04\_inventory\_2026-06-29.xlsx

[Open the file](inputs/SPC-SQL04_inventory_2026-06-29.xlsx) · Excel workbook, 17 KB

**Sheet: Instance**

| Property | Value |
|---|---|
| Server | SPC-SQL04 (default instance, TCP 1433) |
| Run at | 2026-06-29 09:12 |
| Version | Microsoft SQL Server 2016 (SP3-GDR) 13.0.6435.1 (X64) |
| Edition | Enterprise Edition: Core-based Licensing (64-bit) |
| OS | Windows Server 2016 Standard |
| CPU | 16 vCPU, 2 NUMA nodes |
| Memory | 256 GB |
| Collation | SQL\_Latin1\_General\_CP1\_CI\_AS |
| Authentication | Mixed |
| Clustered / AG | No / none |
| Features in use | Database Engine, Full-Text Search, Agent, Database Mail |
| Startup trace flags | -T1117 -T1118 -T1222 -T2371 -T3226 -T4199 |
| Backup root | \\\\spc-bkp02\\sql04 |
| Database Mail | Profile "SPC DBA Mail", account sqlalerts@shawmutprovision.com, relay mailrelay.shawmutprovision.com port 25, no login |
| Agent operator | DBA On Call, dba-oncall@shawmutprovision.com |
| Agent alerts | Severity 19 to 25; errors 823, 824, 825; all notify DBA On Call |
| Microsoft extended support ends | 2026-07-14 |

**Sheet: Databases**

| database | size\_GB (data) | log\_GB | recovery\_model | compat\_level | owner | page\_verify | RCSI | Query Store | Service Broker | CDC | TDE | TRUSTWORTHY | full\_text | target\_recovery\_s | what it is |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OrderDesk | 1240 | 160 | FULL | 130 | SHAWMUT\\svc-orderdesk | CHECKSUM | ON | READ\_WRITE | ON | OFF | ON (TDE\_OrderDesk\_2023) | OFF | OFF | 0 | Order entry, customers, AR and credit. Broker carries order confirmations. |
| DockWMS | 480 | 80 | FULL | 110 | wms\_app | TORN\_PAGE\_DETECTION | OFF | OFF | OFF | ON (14 tables) | OFF | OFF | OFF | 0 | Warehouse management, 3 DCs. Vendor database. CDC feeds the data warehouse. |
| RouteTrack | 310 | 40 | FULL | 130 | sa | CHECKSUM | OFF | READ\_WRITE | OFF | OFF | OFF | OFF | OFF | 60 | Routes, stops, driver sync. Two CLR assemblies. |
| PriceBook | 85 | 16 | FULL | 130 | sa | CHECKSUM | OFF | OFF | OFF | OFF | OFF | OFF | ON (ItemSearch) | 60 | Contract and list pricing, item search |
| EDIHub | 140 | 32 | FULL | 120 | SHAWMUT\\svc-ediworker | CHECKSUM | OFF | OFF | OFF | OFF | OFF | ON | OFF | 0 | X12 850 / 855 / 810 in and out. One CLR assembly. |
| ReportStage | 620 | 96 | SIMPLE | 130 | sa | CHECKSUM | OFF | OFF | OFF | OFF | OFF | OFF | OFF | 60 | Staging for reporting, reloaded nightly |
| DBAdmin | 4 | 1 | SIMPLE | 130 | sa | CHECKSUM | OFF | OFF | OFF | OFF | OFF | OFF | OFF | 60 | DBA procedures and logs. Built fresh on every server, not moved. |

**Sheet: Files**

| database | logical\_name | type | filegroup | physical\_name | size\_GB | used\_GB | growth |
|---|---|---|---|---|---|---|---|
| OrderDesk | OrderDesk\_sys | ROWS | PRIMARY | D:\\SQLData\\OrderDesk.mdf | 40 | 22 | 1024 MB |
| OrderDesk | OrderDesk\_data1 | ROWS | DATA | D:\\SQLData\\OrderDesk\_data1.ndf | 300 | 271 | 1024 MB |
| OrderDesk | OrderDesk\_data2 | ROWS | DATA | D:\\SQLData\\OrderDesk\_data2.ndf | 300 | 268 | 1024 MB |
| OrderDesk | OrderDesk\_data3 | ROWS | DATA | D:\\SQLData\\OrderDesk\_data3.ndf | 300 | 272 | 1024 MB |
| OrderDesk | OrderDesk\_data4 | ROWS | DATA | D:\\SQLData\\OrderDesk\_data4.ndf | 300 | 266 | 1024 MB |
| OrderDesk | OrderDesk\_log | LOG |   | L:\\SQLLog\\OrderDesk\_log.ldf | 160 | 11 | 1024 MB |
| DockWMS | WMSPROD\_Data | ROWS | PRIMARY | E:\\SQLData\\WMSPROD\_Data.mdf | 240 | 214 | 10 % |
| DockWMS | WMSPROD\_Data2 | ROWS | PRIMARY | E:\\SQLData\\WMSPROD\_Data2.ndf | 240 | 211 | 10 % |
| DockWMS | WMSPROD\_Log | LOG |   | L:\\SQLLog\\WMSPROD\_Log.ldf | 80 | 6 | 10 % |
| RouteTrack | RouteTrack | ROWS | PRIMARY | E:\\SQLData\\RouteTrack.mdf | 190 | 168 | 1024 MB |
| RouteTrack | RouteTrack\_geo | ROWS | GEO | E:\\SQLData\\RouteTrack\_geo.ndf | 120 | 97 | 1024 MB |
| RouteTrack | RouteTrack\_log | LOG |   | L:\\SQLLog\\RouteTrack\_log.ldf | 40 | 3 | 512 MB |
| PriceBook | PriceBook | ROWS | PRIMARY | E:\\SQLData\\PriceBook.mdf | 85 | 71 | 1024 MB |
| PriceBook | PriceBook\_log | LOG |   | L:\\SQLLog\\PriceBook\_log.ldf | 16 | 1 | 512 MB |
| EDIHub | EDIHub | ROWS | PRIMARY | E:\\SQLData\\EDIHub.mdf | 140 | 118 | 10 % |
| EDIHub | EDIHub\_log | LOG |   | L:\\SQLLog\\EDIHub\_log.ldf | 32 | 2 | 10 % |
| ReportStage | ReportStage\_1 | ROWS | PRIMARY | D:\\SQLData\\ReportStage\_1.mdf | 310 | 262 | 1024 MB |
| ReportStage | ReportStage\_2 | ROWS | PRIMARY | D:\\SQLData\\ReportStage\_2.ndf | 310 | 259 | 1024 MB |
| ReportStage | ReportStage\_log | LOG |   | L:\\SQLLog\\ReportStage\_log.ldf | 96 | 4 | 1024 MB |
| DBAdmin | DBAdmin | ROWS | PRIMARY | E:\\SQLData\\DBAdmin.mdf | 4 | 2 | 256 MB |
| DBAdmin | DBAdmin\_log | LOG |   | L:\\SQLLog\\DBAdmin\_log.ldf | 1 | 0.1 | 256 MB |

**Sheet: sp\_configure**

| name | value\_in\_use | comment |
|---|---|---|
| Ad Hoc Distributed Queries | 0 |   |
| backup checksum default | 0 |   |
| backup compression default | 1 |   |
| clr enabled | 1 | RouteTrack, EDIHub |
| cost threshold for parallelism | 25 |   |
| cross db ownership chaining | 0 |   |
| Database Mail XPs | 1 |   |
| fill factor (%) | 0 |   |
| max degree of parallelism | 4 |   |
| max server memory (MB) | 225280 |   |
| max worker threads | 0 |   |
| min server memory (MB) | 0 |   |
| Ole Automation Procedures | 0 |   |
| optimize for ad hoc workloads | 0 |   |
| priority boost | 0 |   |
| remote admin connections | 0 |   |
| xp\_cmdshell | 1 | was for the fax job |

**Sheet: AgentJobs**

| job | enabled | schedule | avg\_run\_min (last 8 wks) | group | note |
|---|---|---|---|---|---|
| DBA - Full backup (user DBs) | Yes | Fri 21:00 | 232 | Maintenance | To \\\\spc-bkp02\\sql04 |
| DBA - Diff backup (user DBs) | Yes | Daily except Fri, 21:00 | 34 | Maintenance |   |
| DBA - Log backup (user DBs) | Yes | Every 15 min | 2 | Maintenance | On the quarter hour |
| DBA - System DB backup | Yes | Daily 20:30 | 1 | Maintenance |   |
| DBA - CHECKDB | Yes | Sun 01:00 | 290 | Maintenance |   |
| DBA - Index and stats | Yes | Sat 23:00 | 165 | Maintenance |   |
| DBA - Cycle error log and cleanup | Yes | Sun 00:05 | 1 | Maintenance |   |
| syspolicy\_purge\_history | Yes | Daily 02:00 | 1 | System |   |
| cdc.DockWMS\_capture | Yes | At Agent start, continuous |   | CDC | Feeds SPC-DW02 |
| cdc.DockWMS\_cleanup | Yes | Daily 02:00 | 3 | CDC |   |
| EDI - Inbound 850 poll | Yes | Every 5 min | 1 | EDIHub | Picks up whatever is waiting in the AS2 folder |
| EDI - Outbound 855 acks | Yes | Every 10 min | 1 | EDIHub | Sends everything unsent |
| EDI - Outbound 810 invoices | Yes | Daily 22:00 | 8 | EDIHub | Day's invoices to trading partners |
| OD - Credit hold refresh | Yes | Daily 01:30 | 8 | OrderDesk | Order desk needs it before first call |
| OD - Purge abandoned web carts | Yes | Wed 03:30 | 6 | OrderDesk |   |
| OD - Month-end archive | Yes | 1st of month 02:30 | 95 | OrderDesk |   |
| OD - Fax order confirmations | No | Daily 17:00 |   | OrderDesk | Off since Feb 2024, fax line gone |
| PB - Weekly price rollover | Yes | Sat 23:30 | 10 | PriceBook | New week's prices, effective Sunday |
| PB - Supplier cost import | Yes | Mon-Fri 05:30 | 12 | PriceBook | Uses LS\_AS400 |
| RT - Build Monday preload | Yes | Sun 03:00 | 14 | RouteTrack | Loads the Sunday 06:00 crew picks from |
| RT - Route optimizer exchange | Yes | Mon-Fri 19:30 | 18 | RouteTrack | Uses LS\_ROUTING |
| RT - Sync old GPS feed | No | Every 15 min |   | RouteTrack | Replaced by driver app 2025 |
| RS - Load ReportStage | Yes | Daily 04:00 | 75 | ReportStage |   |
| RS - Legacy cube extract | No | Daily 05:45 |   | ReportStage | Off since cube retired |
| WMS - Replenishment preplan | Yes | Daily 05:00 | 9 | DockWMS |   |
| WMS - Slotting recalculation | Yes | Sun 12:00 | 40 | DockWMS |   |

**Sheet: Logins**

| login | type | is\_disabled | server role / permission | last\_seen | note |
|---|---|---|---|---|---|
| sa | SQL | No | sysadmin |   |   |
| ##MS\_PolicyEventProcessingLogin## | SQL | Yes |   |   | system |
| ##MS\_PolicyTsqlExecutionLogin## | SQL | Yes |   |   | system |
| NT AUTHORITY\\SYSTEM | Windows | No |   |   | system |
| NT SERVICE\\MSSQLSERVER | Windows | No | sysadmin |   | system |
| NT SERVICE\\SQLSERVERAGENT | Windows | No | sysadmin |   | system |
| SHAWMUT\\SQL-DBA-Admins | Windows group | No | sysadmin | 2026-06-29 08:58 |   |
| SHAWMUT\\SQL-AppSupport | Windows group | No |   | 2026-06-29 08:41 |   |
| SHAWMUT\\SQL-ReadOnly-Analysts | Windows group | No |   | 2026-06-29 09:03 |   |
| SHAWMUT\\svc-orderdesk | Windows | No |   | 2026-06-29 09:12 |   |
| SHAWMUT\\svc-portal | Windows | No |   | 2026-06-29 09:12 |   |
| SHAWMUT\\svc-routetrack | Windows | No |   | 2026-06-29 09:12 |   |
| SHAWMUT\\svc-pricebook | Windows | No |   | 2026-06-29 09:10 |   |
| SHAWMUT\\svc-ediworker | Windows | No |   | 2026-06-29 09:10 |   |
| SHAWMUT\\svc-rsload | Windows | No | bulkadmin | 2026-06-29 04:00 |   |
| SHAWMUT\\svc-dwextract | Windows | No |   | 2026-06-29 03:15 | reads CDC tables |
| SHAWMUT\\svc-ssrs | Windows | No |   | 2026-06-29 09:06 |   |
| SHAWMUT\\svc-sqlmonitor | Windows | No | VIEW SERVER STATE, VIEW ANY DEFINITION | 2026-06-29 09:12 | permissions, not a role |
| SHAWMUT\\svc-gpsfeed | Windows | Yes |   | 2025-03-14 06:30 |   |
| SHAWMUT\\svc-oldprice | Windows | Yes |   | 2023-11-17 18:02 |   |
| wms\_app | SQL | No | sysadmin | 2026-06-29 09:12 | vendor asked for sysadmin in 2017 |
| wms\_rf | SQL | No |   | 2026-06-29 09:12 | RF handhelds |
| edi\_as2 | SQL | No |   | 2026-06-29 09:10 |   |
| portal\_ro | SQL | No |   | 2026-06-29 09:11 |   |
| lnk\_dw | SQL | No |   | 2026-06-29 03:16 | SPC-DW02 comes in with this |
| lnk\_finance | SQL | No |   | 2026-06-29 06:00 | SPC-SQL07 comes in with this |
| pbi\_gateway | SQL | No |   | 2026-06-29 07:30 |   |
| faxsvc | SQL | Yes |   | 2024-02-09 17:00 |   |
| wmsvendor\_tmp | SQL | Yes |   | 2022-08-03 14:22 |   |
| cube\_ro | SQL | Yes |   | 2025-01-31 05:45 |   |

**Sheet: LinkedServers**

| name | provider | data\_source | catalog | remote login | rpc out | note |
|---|---|---|---|---|---|---|
| LS\_FINANCE | SQLNCLI11 | SPC-SQL07 | GLBridge | lnk\_orders (SQL, in vault) | true | AR posting to GL |
| LS\_DW | SQLNCLI11 | SPC-DW02 | EDW | lnk\_orders (SQL, in vault) | false | Customer segments back to OrderDesk |
| LS\_ROUTING | SQLNCLI11 | SPC-RTE01 | RouteOpt | rt\_exchange (SQL, in vault) | true | Optimizer exchange |
| LS\_AS400 | MSDASQL | DSN=SPC400 |   | SQLREAD (in vault) | false | Supplier cost, via system DSN |
| LS\_OLDPRICE | SQLNCLI11 | SPC-SQL02 | Pricing | svc login | false | SPC-SQL02 was retired Nov 2023. Nothing calls this. |

**Sheet: CLR**

| database | assembly | permission\_set | signed | SHA2\_512 of assembly (from sys.assembly\_files) | used by |
|---|---|---|---|---|---|
| RouteTrack | RouteGeo | SAFE | No | 0xF5E7C9820999E3097B24E086E6E663E24510FB2FAD3B8F2A811CB69D3A94D68A4F5C64C05540DAB7E472D839E4A27D0C81CAF670CF807809DE2A1865F93BFB76 | dbo.fn\_StopDistance, dbo.fn\_InGeofence |
| RouteTrack | HaversineCalc | SAFE | No | 0x2D4B8899834B66A5AD83972020C668946D7DFE624B51F85E7753FE15BB3F4F40CF4F041D1C2219E37AB1CC1D98519B0E46406819C088C112FD05D68FFB6534A4 | dbo.fn\_Haversine |
| EDIHub | Shawmut.EdiX12 | EXTERNAL\_ACCESS | No | 0x7C737F233E585BA2FBBD47ED08452A0FF181E20EE15150D9ECE629374FD81AB987716C2500500823235ADB29881E11B6FBDB5E148EC331F787FE903CE112A3D4 | dbo.usp\_ParseX12, dbo.usp\_WriteX12 |

## SPC-SQL11\_build\_sheet.pdf

[Open the file](inputs/SPC-SQL11_build_sheet.pdf) · PDF, 4 KB

```
INF-7731  SPC-SQL11 build sheet
Page 1
Server build sheet: SPC-SQL11
Shawmut Provision Company, Infrastructure. Build ticket INF-7731. Darnell Daniels, June 30, 2026.
Server
Purpose
Replaces SPC-SQL04 (orders, warehouse, routing, pricing, EDI)
Hardware
Physical, Dell PowerEdge R760, Boston data room, rack C7
CPU
2 sockets, 12 cores each, hyperthreading on. 2 NUMA nodes, 48 logical processors
Memory
512 GB
OS
Windows Server 2022 Standard, patched June 23, 2026. Power plan High performance
Network
2 x 25 GbE teamed. 10.20.8.61. Firewall rules copied from SQL04, including the DMZ web servers
Drives (NTFS, 64 KB allocation unit)
Drive
Usable
For
Folder
C:
400 GB
OS and SQL Server binaries
Default instance folder
F:
2,000 GB
Data: OrderDesk only
F:\SQLData
G:
2,500 GB
Data: the other moved databases, and DBAdmin
G:\SQLData
L:
1,000 GB
All transaction logs except tempdb
L:\SQLLog
T:
500 GB
tempdb data and log, nothing else
T:\TempDB
SQL Server
Version
SQL Server 2022 Enterprise Edition: Core-based Licensing, CU21 (16.0.4215.2)
Instance
Default instance, TCP 1433, mixed authentication
Features
Database Engine, Full-Text Search
Collation
SQL_Latin1_General_CP1_CI_AS
Service accounts
SHAWMUT\svc-sql11 (engine), SHAWMUT\svc-sql11agt (Agent). SPNs registered. Instant file
initialization and lock pages in memory granted
Configuration
As setup left it: 8 tempdb data files of 8 MB (tempdev, temp2 to temp8) and templog, all in T:\TempDB.
No trace flags. sp_configure not yet to standard.
Other software
IBM i Access ODBC driver with system DSN SPC400, tested. MSOLEDBSQL is there from SQL setup.
Backup share
\\spc-bkp02\sql11 (read and write). \\spc-bkp02\sql04 (read). Both granted to the engine account
Encryption
certificate
Backup of TDE_OrderDesk_2023 is in \\spc-bkp02\keys as TDE_OrderDesk_2023.cer and .pvk. Private
key password in the vault under SQL / TDE / OrderDesk 2023
Where it stands
Date
Item
June 27
Rehearsal 2 run on this server
June 29
SQL Server uninstalled and installed clean, so nothing is left from the rehearsal: no databases, logins, certificate,
linked servers, jobs or settings
June 29
DBAdmin database and the standard maintenance jobs deployed (full, diff and log backup, system backup,
CHECKDB, index and stats, cleanup). Jobs point at \\spc-bkp02\sql11 and are disabled
June 30
Handed to Data Platform for SQL configuration. Instance restarts are fine any time before Friday, July 10, 18:00
DNS
orderdb.shawmutprovision.com is a CNAME to SPC-SQL04.shawmutprovision.com with a TTL of 3600 seconds. Infrastructure
makes DNS changes. I can drop the TTL to 300 ahead of the move; give me the date in the runbook.
```
