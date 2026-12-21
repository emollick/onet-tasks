# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG-20418\_Runbook.docx

[Open the file](output/CHG-20418_Runbook.docx) · Word document, 57 KB

Move of six production databases from SQL Server 2016 to SQL Server 2022. For CAB, Tuesday, July 7, 2026, 10:00.

#### 1. The change

| **Change**     | CHG-20418, build ticket INF-7731. Written to DB-STD-07 Rev 5.                                                                                                                    |
|----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **From**       | SPC-SQL04, SQL Server 2016 Enterprise (13.0.6435.1). Microsoft support for this version ends Tuesday, July 14, 2026.                                                             |
| **To**         | SPC-SQL11, SQL Server 2022 Enterprise CU21 (16.0.4215.2), 10.20.8.61                                                                                                             |
| **Databases**  | OrderDesk 1,240 GB, ReportStage 620 GB, DockWMS 480 GB, RouteTrack 310 GB, EDIHub 140 GB, PriceBook 85 GB (data files). DBAdmin is built fresh on every server and is not moved. |
| **Window**     | Saturday, July 11, 19:00 to Sunday, July 12, 06:00. The Sunday crew starts picking at 06:00.                                                                                     |
| **Go / no-go** | **Planned 02:25. Latest 03:45.** Called by Carmen Thibodeaux. See section 6.                                                                                                     |
| **Reopening**  | Planned 03:05 to 03:15                                                                                                                                                           |
| **Rollback**   | 1 hour 45 minutes, as rehearsed. Possible until the maintenance page comes down in step 13, and not after that.                                                                  |

**Method.** The databases are moved by backup and restore. Friday night’s regular full backup and a Saturday afternoon differential are restored on SPC-SQL11 ahead of time and left waiting (NORECOVERY), with log backups added on top. In the window the applications stop, the last log backup is taken WITH NORECOVERY, which also locks SPC-SQL04, and is restored. ReportStage has no log backups, so it is set read-only and moved with a final differential. The databases are then recovered, which upgrades them; settings are applied, everything is checked, and connections are switched by DNS alias and by hand where a server name is written out. Compatibility levels do not change. SPC-SQL04 keeps its data untouched, so going back means recovering it where it stands.

**Timing.** Durations are those of rehearsal 2 (June 27) and the rollback test (June 28). The two faults of rehearsal 2, 25 and 20 minutes, are left out because scripts 06 and 09 deal with their causes before the night. Only step 13 was not rehearsed; its 10 minutes are an allowance.

#### 2. People on the night

| **Name**          | **Role**                    | **Part on the night**                                                    | **Phone**    |
|-------------------|-----------------------------|--------------------------------------------------------------------------|--------------|
| Carmen Thibodeaux | Director, Data Platform     | Calls go or no-go. Sends the three status emails.                        | 617-555-0141 |
| Arjun Murray      | Senior DBA                  | Runs the scripts, on site. Tests 11, 12 and 14.                          | 617-555-0148 |
| Darnell Daniels   | Infrastructure manager      | DNS, server and storage, on site                                         | 617-555-0163 |
| Justin Hudson     | Application support lead    | Stops, starts and tests applications, on site. Has a say in go or no-go. | 617-555-0127 |
| Tammy Drummond    | VP, Distribution Operations | Operations say on go or no-go, by phone                                  | 617-555-0110 |
| Melissa Morrison  | Order desk manager          | Tester, remote from 01:30                                                | 617-555-0119 |
| Linda King        | AR manager                  | Tester, remote from 01:30                                                | 617-555-0132 |
| Joe Yoshida       | EDI coordinator             | Tester, remote from 01:30                                                | 617-555-0155 |
| Debra Mills       | Change manager              | Gets the status emails, on call                                          | 617-555-0104 |

#### 3. Running the scripts

- Unzip CHG-20418_Scripts.zip to C:\CHG-20418 on SPC-SQL11. Work in a PowerShell window on that server, in that folder, signed in as a member of SHAWMUT\SQL-DBA-Admins. Every command below is one line and runs from there, whichever server it connects to.

- The server is in the file name (35_SQL11\_...). Each script checks it first and stops on the wrong one.

- **“Generate” scripts** read SPC-SQL04 and write a second script into the out folder, which then runs on SPC-SQL11. Before you run one, check that its last line is -- END OF GENERATED SCRIPT. If it is not, the file ends with the error.

- **When a script stops,** read the message, fix the cause and run the same command again. Work already done is skipped, or done again without harm. The exceptions say so at the top: script 29, and scripts 30 and 31 once step 3a has begun.

- **Passwords** are in no script and not in this document. Task 5 in section 4 says where each is in the vault.

- From step P1 on, start each window with Start-Transcript so there is a record of the night. Do not use it for task 5, where you type passwords.

- If a step runs more than 15 minutes over, tell Carmen. There are 80 minutes between the planned and the latest go / no-go.

#### 4. Before the window

##### 4.1 Work to be finished first

Setting up SPC-SQL11 can begin as soon as you have this document. The due dates are the latest. No restart of SPC-SQL11 after Friday, July 10, 18:00.

[TABLE]

##### 4.2 Restores ahead of the window

Same times as rehearsal 2. P6 is new: the window starts an hour later than the rehearsal did, so one more round of log backups keeps step 4a as short as it was. P2 may start later if that gives Arjun some sleep: 400 minutes must be over by 14:40, so the latest start is 08:00.

[TABLE]

**Hold point, Saturday 18:50.** Do not start step 1 unless P1 to P6 are done, script 14 has passed, the orderdb TTL is 300, and Justin, Darnell and Arjun are on site. Up to step 3a nothing on SPC-SQL04 has been changed, so stopping before then only means enabling its jobs (script 63) and starting the applications.

#### 5. Cutover

Saturday, July 11 to Sunday, July 12. Step numbers are those of the rehearsal log. Stop and start order, server names to change, and smoke tests are in section 5.1.

[TABLE]

**Checkpoints.** If a step ends later than this, the latest go / no-go can no longer be met, and Carmen decides at that moment: databases recovered (step 5) 21:48; CHECKDB clean (step 7) 01:15; services started (step 10) 02:55; tests done (step 11) 03:45.

**If GO comes late.** The load “RS - Load ReportStage” starts at 04:00 and “WMS - Replenishment preplan” at 05:00. With GO before 03:15 both run by themselves after step 13. With a later GO, the four overnight jobs end after 03:55 and the 04:00 load is missed. Script 42 then starts it by hand and you go straight to script 43; take the maintenance page down only when the load has finished, 75 minutes later. With GO at 03:45 that is 05:40. The preplan runs by itself at 05:00.

##### 5.1 Applications: order, connection, test

The order numbers come from Justin’s list. Nothing has start number 1. Where the server name is orderdb, the DNS change in step 9 is enough.

| **\#** | **Application, server**                    | **Stop** | **Start** | **Server name today** | **Change in step 9**                                                     | **Smoke test**                                                                               | **Tester** |
|--------|--------------------------------------------|----------|-----------|-----------------------|--------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|------------|
| 1      | OrderDesk application, SPC-APP11 and APP12 | 3        | 3         | orderdb               | none (DNS)                                                               | Enter, price and save a 10-line order for test customer 990001. Confirmation email arrives.  | Melissa    |
| 2      | Customer portal, SPC-WEB05 and WEB06       | 1        | 8         | orderdb               | none (DNS)                                                               | Log in as test customer, search “romaine”, submit a cart                                     | Melissa    |
| 3      | AR and credit module, SPC-APP11            | 3        | 3         | orderdb               | none (DNS)                                                               | Post a \$1.00 test payment and see it in GLBridge. Open aging for 990001.                    | Linda      |
| 4      | DockWMS server, SPC-WMS01                  | 5        | 2         | SPC-SQL04             | **System DSN “WMSPROD”** (Justin)                                        | Release a test wave in the TEST zone. Check a row lands in the CDC change table.             | Justin     |
| 5      | RF handheld gateway, SPC-WMS02             | 4        | 4         | SPC-SQL04             | **D:\RFGate\gateway.ini, Server=** (Justin)                              | Scan and confirm one pick on a spare handheld                                                | Justin     |
| 6      | RouteTrack, SPC-APP14                      | 6        | 5         | orderdb               | none (DNS)                                                               | Open Monday’s routes, print one manifest with distances                                      | Justin     |
| 7      | Driver app sync, SPC-APP14                 | 2        | 6         | orderdb               | none (DNS)                                                               | Sync one test phone                                                                          | Justin     |
| 8      | EDI worker and AS2, SPC-EDI01              | 7        | 7         | orderdb               | none (DNS)                                                               | Drop the test 850 in the inbox, see the order in OrderDesk, send the 855 to the test partner | Joe        |
| 9      | PriceBook admin, SPC-APP12                 | 3        | 3         | orderdb               | none (DNS)                                                               | Open contract 44-0172, change nothing, save                                                  | Melissa    |
| 10     | Reporting Services, SPC-RPT01              | 8        | 9         | SPC-SQL04             | **Shared data sources “OrderDesk_Prod” and “ReportStage_Prod”** (Justin) | Run “Daily Fill Rate” for Friday                                                             | Justin     |
| 11     | LS_ORDERS on SPC-SQL07                     |          |           | SPC-SQL04             | **Script 39** (Arjun)                                                    | SELECT TOP 1 from LS_ORDERS.OrderDesk.dbo.Customer                                           | Arjun      |
| 12     | LS_SQL04 on SPC-DW02                       |          |           | SPC-SQL04             | **Script 39** (Arjun). The linked server keeps its name.                 | Run dbo.usp_TestSourceLink                                                                   | Arjun      |
| 13     | Power BI gateway, SPC-RPT02                | 8        | 9         | orderdb               | none (DNS)                                                               | Refresh “Warehouse Daily” once                                                               | Justin     |
| 14     | SQL monitoring, SPC-MON01                  |          |           | both servers          | none, both are registered                                                | SPC-SQL11 shows green                                                                        | Arjun      |

##### 5.2 Status emails to Debra Mills

| **When**     | **Text**                                                                                                                                                                                                                      |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 19:00, start | CHG-20418 has started. Applications are closed. Go / no-go is planned for 02:25 and will be called by 03:45 at the latest.                                                                                                    |
| Go / no-go   | CHG-20418: GO at \[time\]. Overnight jobs are running, and we reopen about 40 minutes from now. / CHG-20418: NO-GO at \[time\], because \[reason\]. We are going back to SPC-SQL04 and expect to reopen at \[time + 1 h 45\]. |
| Close        | CHG-20418 is closed. Systems are open on \[SPC-SQL11 / SPC-SQL04\] since \[time\]. Open points: \[none / list\].                                                                                                              |

#### 6. Go / no-go

| **Who**     | Carmen Thibodeaux calls it, with Tammy Drummond for Distribution Operations (by phone) and Justin Hudson for applications                                            |
|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Planned** | Sunday, July 12, **02:25**                                                                                                                                           |
| **Latest**  | Sunday, July 12, **03:45**. End of window 06:00, less the rehearsed rollback of 1 h 45 min (R1 to R6), less 30 minutes in reserve. No decision by 03:45 means no-go. |

**Go needs all three:**

- Every database ONLINE and clean in CHECKDB on SPC-SQL11. Script 36 with Phase=GO says ALL PASS.

- Every smoke test passed, or the failure accepted by its owner. Note who accepted what.

- No key transaction with a p95 more than 20% above SPC-SQL04. The table gives the limit for each.

| **Key transaction**       | **Database** | **SPC-SQL04 p95, June (ms)** | **Limit, +20% (ms)** | **Rehearsal 2 p95 (ms)** | **Against SPC-SQL04** |
|---------------------------|--------------|------------------------------|----------------------|--------------------------|-----------------------|
| Save order (50 lines)     | OrderDesk    | 1,910                        | 2,292                | 710                      | −63%                  |
| Open customer order guide | OrderDesk    | 1,240                        | 1,488                | 460                      | −63%                  |
| Credit check              | OrderDesk    | 260                          | 312                  | 130                      | −50%                  |
| Portal: submit cart       | OrderDesk    | 2,150                        | 2,580                | 820                      | −62%                  |
| AR aging, one customer    | OrderDesk    | 880                          | 1,056                | 400                      | −55%                  |
| Contract price lookup     | PriceBook    | 120                          | 144                  | 60                       | −50%                  |
| Item search               | PriceBook    | 390                          | 468                  | 425                      | +9%                   |
| Pick wave release         | DockWMS      | 11,800                       | 14,160               | 6,100                    | −48%                  |
| RF: confirm pick          | DockWMS      | 135                          | 162                  | 70                       | −48%                  |
| Receive PO line           | DockWMS      | 240                          | 288                  | 140                      | −42%                  |
| Route manifest            | RouteTrack   | 3,600                        | 4,320                | 1,650                    | −54%                  |
| Parse inbound 850         | EDIHub       | 560                          | 672                  | 310                      | −45%                  |

**Reading it on the night.** Use the same key transaction view on SPC-MON01 that the June figures came from. A smoke test gives only a few calls, too few for a p95. In that case take the slowest call in the output of script 40: if it is under the limit, the condition is met. For a transaction the testers did not touch, the rehearsal figure counts. In rehearsal 2 all twelve were within the limit. Watch item search: it was 9% slower than on SPC-SQL04, the only one that was slower at all.

#### 7. Rollback

For a no-go at any time after step 3a and before the maintenance page comes down in step 13. SPC-SQL04 still has every database as it was at 19:30, so nothing is copied back. **After users have been let in on SPC-SQL11 there is no rollback:** a 2022 database cannot be restored to 2016, and their work would be lost. From then on, problems are fixed on SPC-SQL11.

The first time is for a no-go at 02:25, the second for a no-go at 03:45. At any other time, count from the minute of the decision. Durations are those of the rollback test on June 28.

[TABLE]

SPC-SQL04 then runs on after Microsoft’s support ends on July 14. A new date has to go to CAB.

#### 8. After opening

##### 8.1 Sunday, July 12

| **Time**       | **Owner**     | **What to watch**                                                                                                           |
|----------------|---------------|-----------------------------------------------------------------------------------------------------------------------------|
| From opening   | Arjun         | Log backups every 15 minutes. The first must be there within 15 minutes of opening.                                         |
| 04:00 to 05:15 | Arjun         | RS - Load ReportStage. **First time on SPC-SQL11:** it was not one of the jobs run in rehearsal 2.                          |
| 05:00 to 05:09 | Arjun         | WMS - Replenishment preplan. Also a first run.                                                                              |
| 06:00          | Justin        | Sunday crew starts picking. Be reachable until the first waves are out. SPC-SQL07 also connects at about 06:00 (LS_ORDERS). |
| About 06:03    | Arjun         | Full backup ends, 3 h 38 min after GO as in rehearsal 2. It may still be running at 06:00; that is fine.                    |
| 12:00          | On call       | WMS - Slotting recalculation, first run, about 40 minutes. A differential follows at 21:00.                                 |
| During the day | Linda, Justin | Linda reverses the \$1.00 test payment. Justin cancels the test orders and the test wave.                                   |
| During the day | Arjun         | Delete out\08_SQL11_logins.sql. It holds password hashes.                                                                   |

##### 8.2 The first five business days, Monday, July 13 to Friday, July 17

Arjun, each morning by 09:00. Send Carmen two lines: what was checked, and what stood out.

| **\#**                                                    | **Check**                                                                                                              | **Compare with**                                                                                                                                                                           | **Act when**                                                                                   |
|-----------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|
| **1**                                                     | p95 of the twelve key transactions for the day before, on SPC-MON01                                                    | June p95 of SPC-SQL04, table in section 6                                                                                                                                                  | Any is above its limit                                                                         |
| **2**                                                     | Regressed queries, per database. First the script, then “Regressed Queries” in Management Studio for anything it lists | OrderDesk and RouteTrack: their own Query Store history from SPC-SQL04. The other four had no Query Store there, so the script compares with their first day; for them check 1 counts most | A query is 20% slower and costs real time. Force the old plan if there is one, and tell Carmen |
| sqlcmd -S SPC-SQL11 -E -I -b -i 50_SQL11_daily_checks.sql |                                                                                                                        |                                                                                                                                                                                            |                                                                                                |
| **3**                                                     | Same script: failed jobs, age of backups, CDC delay, failed mail, damaged pages, Query Store READ_WRITE                | The expected result is printed above each list                                                                                                                                             | Anything differs                                                                               |
| **4**                                                     | Error log and Agent log, and the SPC-MON01 alerts                                                                      | Nothing new since the day before                                                                                                                                                           | Login failures, deadlocks, errors of severity 17 and up                                        |

**Jobs that run on SPC-SQL11 for the first time,** to check on their day: PB - Supplier cost import (Monday 05:30, uses LS_AS400); RT - Route optimizer exchange (Monday 19:30, uses LS_ROUTING); OD - Purge abandoned web carts (Wednesday 03:30); DBA - Full backup (Friday 21:00); DBA - Index and stats (Saturday, July 18, 23:00); DBA - CHECKDB (Sunday, July 19, 01:00); OD - Month-end archive (August 1, 02:30).

##### 8.3 Later

| **Date**           | **Owner**      | **What**                                                                                                                                                                                                           |
|--------------------|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Mon July 20        | Darnell        | TTL of orderdb back from 300 to 3600 seconds                                                                                                                                                                       |
| Until Sun July 26  | Arjun, Darnell | SPC-SQL04 stays powered on and locked: five databases RESTORING, ReportStage read-only, jobs disabled. Nobody recovers anything there. Keep the July 10 and 11 backups.                                            |
| From Mon July 27   | Darnell        | SPC-SQL04 to decommissioning under DB-STD-11                                                                                                                                                                       |
| Not before July 26 | Arjun          | Raising compatibility levels is a separate change, from a Query Store baseline. Test first what the assessment names: usp_WaveRelease, usp_CycleCountClose and vw_OpenReceipts in DockWMS, usp_AckMatch in EDIHub. |

#### Appendix A. Settings on SPC-SQL11 and why

##### Instance

| **Setting**                                | **SPC-SQL04** | **SPC-SQL11**                              | **Why**                                                                                       | **Script** |
|--------------------------------------------|---------------|--------------------------------------------|-----------------------------------------------------------------------------------------------|------------|
| max server memory                          | 225,280 MB    | 471,040 MB (460 GB)                        | 512 GB less 10% (51.2 GB, more than 16 GB) is 460.8, rounded down                             | 02         |
| max degree of parallelism                  | 4             | 8                                          | 12 cores in each of 2 NUMA nodes                                                              | 02         |
| cost threshold for parallelism             | 25            | 50                                         | Standard                                                                                      | 02         |
| optimize for ad hoc workloads              | 0             | 1                                          | Standard                                                                                      | 02         |
| backup compression / checksum default      | 1 / 0         | 1 / 1                                      | Standard                                                                                      | 02         |
| remote admin connections                   | 0             | 1                                          | Standard                                                                                      | 02         |
| xp_cmdshell                                | 1             | 0                                          | It was for the fax job, off since February 2024. Rehearsal 2 ran without it.                  | 02         |
| Ole Automation, Ad Hoc Distributed Queries | 0             | 0                                          | Standard                                                                                      | 02         |
| CLR                                        | enabled       | enabled, strict security on                | RouteTrack and EDIHub use it. RouteGeo, HaversineCalc and Shawmut.EdiX12 are trusted by hash. | 02, 06     |
| tempdb                                     |               | 8 × 50 GB data, 1 × 50 GB log, growth 1 GB | T: has 500 GB. 80% is 400 GB for data, 10% is 50 GB for the log.                              | 03         |
| Error logs kept                            |               | 30                                         | Standard                                                                                      | 02         |
| Full-text upgrade option                   |               | Import                                     | As rehearsed, no rebuild of ItemSearch                                                        | 02         |
| Mail, operator, ten alerts                 | as inventory  | same                                       | SPC DBA Mail, DBA On Call, severity 19 to 25 and errors 823 to 825                            | 07         |

##### Trace flags

| **Flag** | **Decision** | **Reason**                                                                                                                                                                                               |
|----------|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1222     | Keep         | Writes deadlock detail to the error log. Still works in 2022.                                                                                                                                            |
| 2371     | Keep         | Lowers the threshold for automatic statistics updates on large tables. Built in from compatibility level 130, but DockWMS stays at 110 and EDIHub at 120, where the flag is still needed.                |
| 3226     | Keep         | Keeps successful backup messages out of the error log. With log backups every 15 minutes it matters.                                                                                                     |
| 4199     | Keep         | Turns on optimizer fixes. It is on for all databases today and still acts in 2022 at levels 110, 120 and 130. Dropping it could change plans on the same night. Look at it again when levels are raised. |
| 1117     | Drop         | Does nothing since 2016. Growing all files together is now a setting of each filegroup, and fixed for tempdb.                                                                                            |
| 1118     | Drop         | Does nothing since 2016. Full extents are the default.                                                                                                                                                   |

##### Databases

| **Database** | **Level (stays)** | **Owner today**       | **Changes in step 6 (script 35)**                                                                                                              | **Kept as it was**                 |
|--------------|-------------------|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|
| OrderDesk    | 130               | SHAWMUT\svc-orderdesk | Owner sa; svc-orderdesk becomes db_owner. Target recovery 0 to 60 s. Log growth to 512 MB.                                                     | Row versioning, Broker, encryption |
| DockWMS      | 110               | wms_app               | Owner sa; wms_app becomes db_owner and **loses sysadmin**. Torn page detection to CHECKSUM. Target recovery to 60 s. Growth from 10% to fixed. | CDC, 14 tables                     |
| RouteTrack   | 130               | sa                    |                                                                                                                                                | CLR, 2 assemblies                  |
| PriceBook    | 130               | sa                    |                                                                                                                                                | Full-text ItemSearch               |
| EDIHub       | 120               | SHAWMUT\svc-ediworker | Owner sa; svc-ediworker becomes db_owner. TRUSTWORTHY off. Target recovery to 60 s. Growth from 10% to fixed.                                  | CLR, 1 assembly                    |
| ReportStage  | 130               | sa                    | READ_ONLY to READ_WRITE. Log growth to 512 MB.                                                                                                 | SIMPLE recovery                    |

All six also get Query Store: READ_WRITE, 4,096 MB, capture AUTO. The three former owners came in as dbo because they owned their database. Once sa is the owner they need a user of their own, or the application cannot log in.

#### Appendix B. What moves and what does not

|                    | **Moves**                                                                                                                                                          | **Does not move**                                                                                                                                                                                            |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Logins**         | 19: three Windows groups, nine service accounts, seven SQL logins, with the same SID and password. svc-rsload keeps bulkadmin, svc-sqlmonitor its two permissions. | Five disabled: svc-gpsfeed, svc-oldprice, faxsvc, wmsvendor_tmp, cube_ro. Their users stay behind in the databases without a login; script 36 lists them as expected. sa and system logins are not scripted. |
| **Linked servers** | LS_FINANCE, LS_DW and LS_ROUTING, now on MSOLEDBSQL. LS_AS400 on MSDASQL as before.                                                                                | LS_OLDPRICE. SPC-SQL02 was retired in November 2023.                                                                                                                                                         |
| **Jobs**           | 13 business jobs, owner sa, created disabled. Two CDC jobs, made new with the old settings.                                                                        | Three disabled: fax confirmations, GPS feed, cube extract. Seven maintenance jobs: SPC-SQL11 has its own.                                                                                                    |

#### Appendix C. Not rehearsed, and assumed

**Different from rehearsal 2:**

- ReportStage is READ_ONLY when its last backup is taken. Tested in task 7.

- The tail is taken WITH NORECOVERY, as the rehearsal log says it should be. Script 31 ends leftover sessions first, because this backup needs the database to itself.

- P6, the last EDI runs in step 1, and the holding folder in step 11. The 850 job reads whatever is in the folder and the 855 job sends everything unsent. Without this, real partner traffic would go through SPC-SQL11 before GO and be repeated or lost in a rollback.

- The 810 invoices are sent only after GO, for the same reason.

- In a rollback, SPC-SQL11 is taken offline (R1) and TRUSTWORTHY in EDIHub is checked (R2).

**Assumed. Arjun to confirm by Thursday, July 9:**

- The maintenance jobs on SPC-SQL11 have the same names as on SPC-SQL04, and DBAdmin there contains IndexOptimize. Script 14 checks both.

- Statistics ran in the same two streams as CHECKDB. The rehearsal log says two streams, not which databases.

- The nightly extract on SPC-DW02 runs at about 03:15. This comes from the last logins of svc-dwextract and lnk_dw.

- SHAWMUT\svc-rsload, last seen at 04:00, belongs to the job RS - Load ReportStage. If it runs through an Agent proxy, the proxy has to be made by hand; the jobs file says so.

- LS_AS400 uses the DSN name SPC400 as its data source, and alerts repeat after 60 seconds at the earliest. Preflight sections B6 and B7 show the real values.

- The four overnight jobs give the right result when run after midnight, as they were in rehearsal 2. Preflight section B3 prints their commands: look for a date taken from GETDATE().

## CHG-20418\_Scripts.zip

[Open the file](output/CHG-20418_Scripts.zip) · ZIP archive, 65 KB

```
README.txt  (2,130 bytes)
00_parse_only.sql  (546 bytes)
01_SQL04_preflight.sql  (13,710 bytes)
02_SQL11_instance_settings.sql  (2,656 bytes)
03_SQL11_tempdb.sql  (2,456 bytes)
04_SQL11_trace_flags.sql  (3,028 bytes)
05_SQL11_tde_certificate.sql  (2,061 bytes)
06_SQL11_trusted_assemblies.sql  (2,425 bytes)
07_SQL11_mail_operator_alerts.sql  (4,080 bytes)
08_SQL04_generate_logins.sql  (11,234 bytes)
09_SQL11_linked_servers.sql  (3,782 bytes)
10_SQL04_generate_jobs.sql  (9,110 bytes)
11_SQL04_generate_cdc_jobs.sql  (2,957 bytes)
12_SQL04_restore_test_backup.sql  (2,452 bytes)
13_SQL11_restore_test.sql  (2,201 bytes)
14_SQL11_verify_setup.sql  (9,964 bytes)
20_SQL04_generate_full_restore.sql  (4,651 bytes)
21_SQL04_differential_backup.sql  (1,582 bytes)
22_SQL04_generate_diff_restore.sql  (4,382 bytes)
23_SQL04_generate_log_restore.sql  (4,933 bytes)
29_EDI_run_one_job.sql  (4,169 bytes)
30_SQL04_close_jobs.sql  (5,452 bytes)
31_SQL04_tail_log_backup.sql  (4,993 bytes)
32_SQL04_reportstage_final_diff.sql  (1,754 bytes)
34_SQL11_recover_databases.sql  (3,463 bytes)
35_SQL11_database_settings.sql  (5,471 bytes)
36_SQL11_verify_databases.sql  (10,415 bytes)
37_SQL11_checkdb.sql  (2,625 bytes)
38_SQL11_statistics.sql  (1,444 bytes)
39_SQL07_DW02_repoint_linked_server.sql  (2,008 bytes)
40_SQL11_slowest_calls.sql  (2,344 bytes)
41_SQL11_start_backups.sql  (3,141 bytes)
42_SQL11_overnight_jobs.sql  (5,947 bytes)
43_SQL11_enable_jobs.sql  (2,153 bytes)
50_SQL11_daily_checks.sql  (6,004 bytes)
61_SQL11_take_out_of_use.sql  (2,785 bytes)
62_SQL04_recover_databases.sql  (3,994 bytes)
63_SQL04_enable_jobs.sql  (3,239 bytes)
64_SQL04_overnight_jobs.sql  (4,704 bytes)
```
